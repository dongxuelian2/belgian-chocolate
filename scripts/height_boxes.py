"""Certified log heights and positions of Farey vertices for large trees."""

from bisect import bisect_left
from concurrent.futures import as_completed
import ctypes as ct
from dataclasses import dataclass
from fractions import Fraction
from math import log
import os
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory

from marked_boxes import insert_seed, require, word
import numpy as np

HERE = Path(__file__).resolve().parent
BUILD = HERE.parent / "build"
POSITION = 10**11
HEIGHT = 10**16


def compile_solver(reference=None, *, tight=False):
    BUILD.mkdir(exist_ok=True)
    with TemporaryDirectory(dir=BUILD) as folder:
        dest = Path(folder) / "libheight_boxes.so"
        subprocess.run([os.environ.get("CXX", "g++"), "-std=gnu++17", "-O3", "-march=native", "-fPIC",
                        "-shared", *(["-DCHOCOLATE_TIGHT_HEIGHT"] if tight else []),
                        str(HERE / "height_boxes.cpp"), "-o", str(dest),
                        "-lflint", "-lquadmath"], check=True)
        lib = ct.CDLL(str(dest))
    lib.guess.argtypes = [ct.c_int] + [ct.c_void_p]*4
    lib.certify.argtypes = [ct.c_int] + [ct.c_void_p]*5
    lib.certify_reference.argtypes = lib.certify.argtypes
    if reference is None:
        reference = os.environ.get("CHOCOLATE_REFERENCE") == "1"
    if reference:
        lib.certify = lib.certify_reference
    return lib


def bits(mask):
    """Indices of the set bits of a nonnegative integer, in increasing order."""
    while mask:
        b = mask & -mask
        yield b.bit_length()-1
        mask ^= b


@dataclass
class Sample:
    vertices: np.ndarray
    points: np.ndarray
    params: np.ndarray
    color: np.ndarray
    count: np.ndarray

    def inputs(self):
        return (len(self.points), self.points.ctypes.data, self.params.ctypes.data,
                self.color.ctypes.data, self.count.ctypes.data)


class Trees:
    def __init__(self, sequence, solver):
        self.lib = solver
        self.values = tuple(sorted([Fraction(0), Fraction(1), *sequence]))
        self.n = len(self.values)
        require(3 <= self.n <= 16384 and len(set(self.values)) == self.n, "distinct marks")
        require(self.values[0] == 0 and self.values[-1] == 1, "unit interval")
        idx = {v: i for i, v in enumerate(self.values)}
        self.seq = [idx[v] for v in sequence]
        self.locations = np.array(self.values, dtype=float)
        self.all = (1 << self.n)-1
        self.ends = 1 | (1 << (self.n-1))
        self.parents = [None]*self.n
        self.down = [1 << i for i in range(self.n)]
        self.up = self.down.copy()
        marks = [0, self.n-1]
        for j in self.seq:
            i = bisect_left(marks, j)
            l, r = marks[i-1], marks[i]
            a, b = self.values[l], self.values[r]
            require(self.values[j] == Fraction(a.numerator+b.numerator,
                                               a.denominator+b.denominator), "mediant")
            marks.insert(i, j)
            self.parents[j] = l, r
            self.up[j] |= self.up[l] | self.up[r]
        for j in reversed(self.seq):
            for k in self.parents[j]:
                self.down[k] |= self.down[j]
        self.color = tuple(c for c, m in word(self.values))
        self.samples = [None]

    def arguments(self, marks):
        values = [self.values[j] for j in marks]
        c, m = np.array(word(values), dtype=np.int32).T.copy()
        return self.locations[marks], c, m

    def guess(self, data, seed, t):
        v, c, m = data
        x = np.array(seed, dtype=np.float64, order="C", copy=True)
        p = np.dot(x, m*((c == 1).astype(int) - (c == 2)))
        y = Sample(v, x, np.array([t, log(max(p, 2.))], dtype=np.float64), c, m)
        if self.lib.guess(*y.inputs()) < 0:
            raise ValueError(f"no floating seed at size {len(x)}")
        return y

    def extend(self, marks, i, ref=None):
        data = self.arguments(marks)
        if len(marks) == 3:
            return self.guess(data, [1., .25, -1.], 9.5)
        if ref is None:
            ref = self.samples[-1]
        for scale in (0, 1.08, 1.15, 1.03, 1.01, 1.5, 2.):
            try:
                return self.guess(data, insert_seed(ref.points, i-1, scale), ref.params[0])
            except ValueError:
                continue
        raise ValueError(f"no insertion at {self.values[marks[i]]}")

    def blocks(self, max_block=48):
        """Get starting guesses at sparse prefixes for independent sweeps."""
        a, ref = 0, None
        while a < len(self.seq):
            b = min(a+max(1, min(max_block, a//4)), len(self.seq))
            while True:
                marks = sorted([0, self.n-1] + self.seq[:b])
                if b == a+1:
                    sample = self.extend(marks, bisect_left(marks, self.seq[a]), ref)
                    break
                data = self.arguments(marks)
                x = np.interp(data[0], ref.vertices, ref.points)
                try:
                    sample = self.guess(data, x, ref.params[0])
                    break
                except ValueError:
                    b = (a+b)//2
            yield a, b, ref, sample
            a, ref = b, sample

    def sweep(self, a, b, ref, end):
        """Check every prefix with a < size <= b, including the block end."""
        marks = sorted([0, self.n-1] + self.seq[:a])
        results = []
        for k in range(a+1, b+1):
            if k == b:
                ref = end
            else:
                j = self.seq[k-1]
                i = bisect_left(marks, j)
                marks.insert(i, j)
                ref = self.extend(marks, i, ref)
            bounds = tuple(map(int, self.certify(ref)[-1]))
            results.append((k, ref, bounds))
        return results

    def chain(self, pool, report=None):
        """Certify all prefixes, processing the largest blocks first."""
        heights = [(0, 0)] + [None]*len(self.seq)
        self.samples = [None]*len(heights)
        jobs = [pool.submit(self.sweep, *args) for args in reversed(list(self.blocks()))]
        done = 0
        for job in as_completed(jobs):
            for k, ref, bounds in job.result():
                require(heights[k] is None and len(ref.points) == k+2, "prefix index")
                self.samples[k], heights[k] = ref, bounds
                done += 1
                if report and (done % 200 == 0 or done == len(self.seq)):
                    report(done, bounds)
        require(done == len(self.seq), "all prefixes certified")
        return heights

    def certify(self, ref):
        n = len(ref.points)
        z = np.empty((n+1, 2), dtype=np.int64)
        rc = self.lib.certify(*ref.inputs(), z.ctypes.data)
        require(rc == 0, f"tree certificate at size {n}, error or source line {rc}")
        require(z[0].tolist() == [POSITION]*2 and z[n-1].tolist() == [-POSITION]*2,
                "position scale")
        return z

    def positions(self, mask):
        marks = list(bits(mask))
        require(3 <= len(marks) <= self.n, "tree size")
        data = self.arguments(marks)
        ref = self.samples[len(marks)-2]
        x = np.interp(data[0], ref.vertices, ref.points)
        sample = self.guess(data, x, ref.params[0])
        z = self.certify(sample)
        return {i: (int(a), int(b)) for i, (a, b) in zip(marks, z[:-1])}


def read_sequence():
    return [Fraction(v) for v in (HERE / "height_chain.txt").read_text().split()]
