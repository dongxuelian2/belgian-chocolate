"""Cross-check the integer tree test against a direct Arb evaluation."""

from bisect import bisect_left
from random import Random

from height_boxes import Trees, compile_solver, read_sequence, require
import numpy as np


def main():
    solver = compile_solver(reference=False)
    t = Trees(read_sequence()[:510], solver)
    marks = [0, t.n-1]
    tests = 0

    def compare(sample):
        nonlocal tests
        a = t.certify(sample)
        b = np.empty_like(a)
        require(solver.certify_reference(*sample.inputs(), b.ctypes.data) == 0,
                "reference certificate")
        require(np.array_equal(a, b), "different rounded enclosures")
        tests += 1

    for j in t.seq:
        i = bisect_left(marks, j)
        marks.insert(i, j)
        sample = t.extend(marks, i)
        t.samples.append(sample)
        if len(marks) <= 32 or len(marks) in (64, 128, 256, 512):
            compare(sample)

    # Test shapes off the prefix list. Keep all ancestors of each retained split.
    rng = Random(143)
    for k in range(16, 144, 4):
        mask = t.ends
        for j in rng.sample(t.seq[:k], k//2):
            mask |= t.up[j]
        data = t.arguments([i for i in range(t.n) if mask & (1 << i)])
        ref = t.samples[len(data[0])-2]
        x = np.interp(data[0], ref.vertices, ref.points)
        compare(t.guess(data, x, ref.params[0]))

    # A bad count or a repeated position must never be certified.
    ref = t.samples[8]
    out = np.empty((len(ref.points)+1, 2), dtype=np.int64)
    ref.count[1] += 1
    require(solver.certify(*ref.inputs(), out.ctypes.data) != 0, "invalid count accepted")
    ref.count[1] -= 1
    ref.points[2] = ref.points[1]
    require(solver.certify(*ref.inputs(), out.ctypes.data) != 0, "closed gap accepted")
    print("PASS integer and Arb enclosures", tests, "trees and two rejection checks")


if __name__ == "__main__":
    main()
