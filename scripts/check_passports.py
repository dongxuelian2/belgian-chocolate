"""P-adic guesses and exact rational checks for the marked tree orbits.

Only the rational factorization, identities and sign tests prove the
claims about the ordered trees. The finite-field seeds are untrusted.
"""

from collections import Counter
from math import comb, gcd
from pathlib import Path
import json

from flint import fmpq, fmpq_poly, fmpz_mod_poly_ctx, fmpz_poly

from pole_degrees import budget_parts, passport
from tree_centers import (D_SCALE, N, certify_center, initial_center, require,
                          trees)

PRIME = 1000003
TOTALS = {2: (2, 0, 0, 2), 3: (5, 0, 1, 4), 4: (33, 0, 2, 31),
          5: (178, 1, 8, 166), 6: (1228, 14, 30, 1184)}
MERGERS = {(2, 6, (1, 2), (2, 2), ()), (3, 4, (1, 1), (4,), (2,))}
COMPOSITE = (4, 3, (1,), (2, 2), (3,))


def equations(data, point, modulus, jacobian=False):
    """Coefficients below the monic top of (u-1)K + QH - L.

    The ring of one coefficient is a polynomial quotient in a second
    variable. Group coefficients come first, then K scale and xi.
    """
    _, b, *parts = data
    d = 2 + sum(map(len, parts))
    require(len(point) == d, "variable count")
    scale, xi = point[-2:]
    zero = scale*0
    one = zero+1
    at = 0
    values = [zero]*d
    matrix = [[zero]*d for _ in values] if jacobian else []

    def product(factors):
        poly = [one]
        for factor in factors:
            result = [zero]*(len(poly)+len(factor)-1)
            for i, s in enumerate(poly):
                for j, t in enumerate(factor):
                    result[i+j] += s*t
            poly = [x % modulus for x in result]
        return poly

    for color, part in enumerate(parts):
        factors = [([-one, one], [one, -xi, one], [zero]*b+[-one])[color]]
        partials = []
        if color == 0 and 1 not in part:
            partials.append((d-2, 1, 0, 1))
            factors.append([scale])
        if color == 1:
            partials.append((d-1, 0, 1, -1))
        for j, count in sorted(Counter(part).items()):
            pos = len(factors)
            leading = one
            if color == 0 and j == 1:
                partials.append((d-2, pos, count, 1))
                leading = scale
            partials.extend((at+i, pos, i, j) for i in range(count))
            factors += [point[at:at+count]+[leading]]*j
            at += count
        for row, x in enumerate(product(factors)[:d]):
            values[row] += x
        if jacobian:
            for column, pos, power, j in partials:
                other = product(factors[:pos]+factors[pos+1:])
                for row, x in enumerate(other):
                    matrix[row+power][column] = x*j
    require(at == d-2, "group dimensions")
    return values, matrix


def inverse(jac, modulus):
    """A unit pivot must work simultaneously in all the residue factors."""
    n = len(jac)
    zero = modulus*0
    a = [row+[zero+int(i == j) for j in range(n)] for i, row in enumerate(jac)]
    for i in range(n):
        for step in range(100):
            if a[i][i].gcd(modulus).is_one():
                break
            for j in range(i+1, n):
                a[i] = [x+(step+2)**(j-i)*y for x, y in zip(a[i], a[j])]
        inv = a[i][i].inverse_mod(modulus)
        a[i] = [x*inv % modulus for x in a[i]]
        for j in range(n):
            if j != i and a[j][i]:
                a[j] = [x - (a[j][i]*y) % modulus for x, y in zip(a[j], a[i])]
    return [row[n:] for row in a]


def reconstruct(coeffs, modulus):
    out = []
    for value in coeffs:
        a, b, c, d = modulus, value % modulus, 0, 1
        while 2*b*b >= modulus:
            k, rem = divmod(a, b)
            a, b, c, d = b, rem, d, c-k*d
        if 2*d*d >= modulus or gcd(b, d) != 1:
            return None
        out.append(fmpq(b, d))
    return fmpq_poly(out)


def traces(point, seed, modulus, q):
    """Newton sums for F and trace interpolation for the numerators G."""
    n = len(seed)-1
    sums = [n]
    for j in range(1, n):
        sums.append((-j*seed[n-j]-sum(seed[n-k]*sums[j-k] for k in range(1, j))) % q)

    def trace(poly):
        return sum(z*int(t) for z, t in zip(sums, poly)) % q

    powers = [point[-1]*0+1]
    for _ in range(n):
        powers.append(powers[-1]*point[-1] % modulus)
    moments = list(map(trace, powers))
    c = [1]
    for j in range(1, n+1):
        total = sum(c[j-k]*moments[k] for k in range(1, j+1))
        c.append((-total*pow(j, -1, q)) % q)
    f = reconstruct(c[::-1], q)
    if f is None:
        return None
    numerators = []
    for coord in point[:-1]:
        v = [trace(coord*t % modulus) for t in powers[:-1]]
        g = reconstruct([sum(c[j-k]*v[k] for k in range(j+1))
                         for j in range(n-1, -1, -1)], q)
        if g is None:
            return None
        numerators.append(g)
    return f, numerators


def identity(data, f, numerators):
    """Check the candidate over Q, independent of how it was generated."""
    common, _, inv = f.xgcd(f.derivative())
    if not common.is_one():
        return False
    point = [g*inv % f for g in numerators] + [fmpq_poly([0, 1]) % f]
    return not any(equations(data, point, f)[0])


def lift(data, row):
    seed, *coords = row
    ring = fmpz_mod_poly_ctx(PRIME)
    modulus = ring(seed)
    point = [ring(v) for v in coords] + [ring([0, 1]) % modulus]
    residual, jac = equations(data, point, modulus, True)
    require(not any(residual) and modulus.is_squarefree(), "modular seed")
    inv = inverse(jac, modulus)
    old = PRIME
    for step in range(2, 65):
        q = old*PRIME
        target = fmpz_mod_poly_ctx(q)
        poly = target(seed)
        point = [target(list(map(int, x))) for x in point]
        residual, _ = equations(data, point, poly)
        rhs = [ring([int(t)//old for t in v]) for v in residual]
        for j, line in enumerate(inv):
            r = sum((x*y for x, y in zip(line, rhs)), modulus*0) % modulus
            point[j] -= target([old*int(z) for z in r])
        old = q
        if step in (2, 4, 6, 8, 12, 16, 24, 32, 48, 64):
            candidate = traces(point, seed, poly, q)
            if candidate and identity(data, *candidate):
                return candidate
    raise ArithmeticError("no exact reconstruction")


def chamber(tree, center, f, numerators):
    """Find an ordered solution by rational sign changes on disjoint intervals."""
    params, score = center[:2]
    start = fmpq(2)-fmpq(score, D_SCALE)
    lo = start-fmpq(2, D_SCALE)
    hi = start+fmpq(1, D_SCALE)
    require(fmpq(8, 5) < lo < hi < 2 and f(lo)*f(hi) < 0, "xi bracket")
    sign = f(lo)
    for _ in range(384):
        mid = (lo+hi)/2
        value = f(mid)
        if not value:
            lo = hi = mid
            break
        if value*sign < 0:
            hi = mid
        else:
            lo = mid
    # A root in this bracket must come from the selected factor.
    # The fixed derivative sign checked below gives uniqueness.
    factors = [p for p, _ in f.numer().factor()[1] if p(lo)*p(hi) <= 0]
    require(len(factors) == 1, "irreducible factor")

    def fixed_sign(g):
        derivative = sum(abs(a)*i*(2**i) for i, a in enumerate(g))
        value = g(lo)
        require(abs(value) > derivative*(hi-lo), "uncertain sign")
        return 1 if value > 0 else -1

    den = f.derivative()
    require(fixed_sign(den)*fixed_sign(numerators[-1]) > 0, "positive K scale")
    cuts = ([-fmpq(2*params[0], N)] +
            [-fmpq(u+v, 2*N) for u, v in zip(params, params[1:])] + [fmpq(0)])
    require(all(x < y for x, y in zip(cuts, cuts[1:])), "root intervals")
    at = 0
    for color, part in enumerate(passport(tree)[2:]):
        for j, count in sorted(Counter(part).items()):
            top = numerators[-1] if color == 0 and j == 1 else den

            def evaluate(x):
                y = top
                for g in reversed(numerators[at:at+count]):
                    y = y*x+g
                return fixed_sign(y)

            slots = [k for k, pair in enumerate(tree[1:-1]) if pair == (color, j)]
            require(len(slots) == count, "all roots assigned")
            for k in slots:
                require(evaluate(cuts[k])*evaluate(cuts[k+1]) < 0, "real root bracket")
            at += count
    return factors[0]


def main():
    previous = {}
    inputs = Path(__file__).with_name("passport_seeds.txt").read_text().splitlines()
    rows = iter(map(json.loads, inputs))
    all_minimal = fmpz_poly([1])
    for m, totals in TOTALS.items():
        cases = trees(m)
        require(len(set(cases)) == len(cases) == comb(2*m-2, m-1)//m, "tree list")
        groups = Counter(map(passport, cases))
        bound, collapsed, symmetric = budget_parts(m+1)
        data = {t: lift(t, next(rows)) for t in groups}
        now, minimal = {}, {}
        for tree in cases:
            center = certify_center((tree, initial_center(tree, previous)))
            t = passport(tree)
            factor = chamber(tree, center, *data[t])
            require(factor == minimal.setdefault(t, factor), "one orbit per passport")
            now[tree] = center[0]
        for t, factor in minimal.items():
            remaining = bound[t]-collapsed[t]-symmetric[t]-int(t in MERGERS)
            require(groups[t] <= factor.degree(), "distinct real chambers")
            require(factor.degree()+int(t == COMPOSITE) == remaining, "all solutions")
            require(factor(2) != 0 and factor(-2) != 0, "distinct one-points")
            require(all_minimal.gcd(factor).degree() == 0, "disjoint orbits")
            all_minimal *= factor
        counts = tuple(sum(row[t] for t in groups)
                       for row in (bound, collapsed, symmetric))
        counts += (sum(f.degree() for f in minimal.values()),)
        require(counts == totals, "orbit totals")
        print("leaves, trees, passports, poles, edges, symmetry, orbit sum",
              m, len(cases), len(groups), *counts, flush=True)
        previous = now
    require(next(rows, None) is None, "unused input")
    require(all_minimal(2) != 0, "no boundary root")
    require(fmpq_poly(all_minimal)(fmpq(2, 3)) != 0, "separate composite")
    print("PASS ordered tree orbits", all_minimal.degree(), "full", all_minimal.degree()+1)


if __name__ == "__main__":
    main()
