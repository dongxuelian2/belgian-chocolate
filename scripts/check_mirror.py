"""Verify a fixed reference domain for reflection at all higher orders."""

from fractions import Fraction

from flint import acb, arb, ctx
import numpy as np

from check_even import sequence, sorted_halves
from check_uniform import balanced
from height_boxes import HEIGHT, POSITION, Trees, compile_solver, require
from split_prices import ball, children, price


def endpoint(seq, solver):
    t = Trees(seq, solver)
    sample = None
    for _, _, _, sample in t.blocks(max_block=len(seq)):
        pass
    return sample, t.certify(sample)


def ceiling(seq, solver, low):
    """Sum high prices on an initial refinement, then telescope 8W."""
    _, bounds = endpoint(seq, solver)
    upper = balanced(int(bounds[-1, 1]))
    require(upper < arb(449055)/10**6 and balanced(int(bounds[-1, 0])) > arb(446)/1000,
            "long reference height")
    vertices = sorted([Fraction(0), Fraction(1)] + seq)
    todo = list(zip(vertices, vertices[1:]))
    finite, tail, count = arb(0), arb(0), 0
    while todo:
        a, b = todo.pop()
        q, r = a.denominator, b.denominator
        if q*r*(q+r)**2 >= 60000**2:
            tail += arb(4)/(q*r)**2
        else:
            finite += ball(price(a, b))
            count += 1
            todo.extend(children(a, b))
    require(finite < arb(928)/10**7 and tail < arb(1265)/10**7, "two tail bounds")
    require(upper+finite+tail-low < arb(45)/100000, "full height excess")
    print("PASS reference ceiling", count, "finite prices", flush=True)


def setup(sample, bounds):
    """Get real mark, turn and critical-value intervals at the reference tip."""
    points = [arb(int(a+b), int(b-a))/(2*POSITION) for a, b in bounds[:-1]]
    a, b = map(int, bounds[-1])
    alpha = arb(3).sqrt()*(arb(a+b, b-a)/(2*HEIGHT)).exp()
    center = acb(0, alpha)
    m, color = sample.count, sample.color
    weights = m*((color == 0).astype(int) - (color == 2))
    factors = [(p, int(w)) for p, w in zip(points, weights) if w]
    c = sum(p*int(e) for p, e in zip(points, 1+m*(2*(color == 0)-1)))
    const = sum(w*(center-p).log() for p, w in factors)
    value = (sum(w*(c-p).log() for p, w in factors)-const.real).exp()
    require(arb(962)/100 < c < arb(963)/100 and 0 < value < arb(1)/4, "radial turn")
    require(color[-1] == 2 and m[-1] >= 12, "sectors at the pole")
    print("PASS reference turn, value and pole", m[-1], flush=True)
    return weights, center, factors, const


def guesses(points, weights, alpha):
    """Untrusted centers of disks on the seam. The argument stays in (0,pi)."""
    z = complex(0, float(alpha))
    base = np.dot(np.log(z-points), weights)
    for k in range(641):
        for _ in range(8):
            error = np.dot(np.log(z-points), weights)-base-k/32
            if abs(error) < 1.e-11:
                break
            z -= error/np.dot(1/(z-points), weights)
        yield acb(z)


def seam(sample, bounds):
    weights, center, factors, const = setup(sample, bounds)
    total = sum(abs(w) for _, w in factors)
    tol = arb(1)/10**6
    last, radius = None, None
    tested = 0
    for k, z in enumerate(guesses(sample.points, weights, center.imag)):
        h = z.imag
        require(h > 0 and z.is_finite(), "upper center")
        logs = acb(0)
        d = [acb(0)]*6
        for p, w in factors:
            a = z-p
            logs += w*a.log()
            inv = 1/a
            term = inv*w
            for i in range(len(d)):
                d[i] += term
                term *= inv
        error = abs(logs-const-arb(k)/32)
        scale = abs(d[0])
        require(scale > 0, "nonzero derivative")
        r = (arb(1)/20/scale).upper()
        ratio = r/h
        require(ratio < arb(1)/4 and r*scale < arb(51)/1000, "analytic disk")
        if k:
            require(abs(z-last)+tol*h < radius, "consecutive disks")
        else:
            require(abs(center-z) < r, "initial branch")
        variation = (sum(abs(d[i])*r**i for i in range(1, len(d))) +
                     total/h*ratio**len(d)/(1-ratio))
        require(variation < scale/4, "derivative variation")
        require(error < tol*h*scale/2 and error < arb(1)/10000, "log residual")
        if k >= 40:
            value = ((z+1).arg()-arb(817)/1000*(z-1).arg())/arb.pi()
            require(value > arb(13)/10000, "reflected bank comparison")
            tested += 1
        last, radius = z, r
    require(tested == 601, "whole seam grid")
    print("PASS seam continuation 641 disks and 601 lower bounds", flush=True)


def main():
    ctx.prec = 128
    seq = sequence()
    solver = compile_solver()
    require(sorted_halves(seq[:512]), "reflection in the short reference")
    sample, bounds = endpoint(seq[:512], solver)
    low, high = map(balanced, map(int, bounds[-1]))
    require(arb(448828)/10**6 < low <= high < arb(448829)/10**6, "reference level")
    ceiling(seq, solver, low)
    seam(sample, bounds)


if __name__ == "__main__":
    main()
