"""Verify the four-tree pricing obstruction at cap 6876.

The default run recomputes the height enclosures with the native solver.
Use --bounds-only to check the pricing inequality from the stored integers.
T-EVEN-EXTENSION supplies the global upper bound at cap 6876 in both modes.
"""

import argparse
from fractions import Fraction

UNIT = 10**18
# Each entry is the lower endpoint of an interval of width one unit
# for g = log(alpha / sqrt(3)). I and U are intersection and union.
LOW = {
    "I": 1274266639519018284,
    "P": 1274266872971867586,
    "Q": 1274266872971840745,
    "U": 1274267106425993859,
}


def require(condition, message):
    if not condition:
        raise ArithmeticError(message)


def replay():
    import numpy as np
    from flint import arb, ctx
    from check_even_extension import sequence
    from check_mirror import endpoint
    from height_boxes import Trees, compile_solver

    ctx.prec = 128
    order = sequence()
    # Form the four trees by their splits. Each sequence is parent-first.
    shared = order[:3434] + [Fraction(96, 193), Fraction(59, 108)]
    a, b = Fraction(119, 179), Fraction(73, 128)
    rows = {"I": shared, "P": shared + [a], "Q": shared + [b],
            "U": shared + [a, b]}
    require(len(set(shared)) == 3436 and a != b and {a, b}.isdisjoint(shared),
            "two distinct new splits")
    solver = compile_solver(tight=True)
    # The starting guess affects speed. The verifier checks every new tree.
    seed, _ = endpoint(order[:3437], solver)
    delta = {}
    for name, splits in rows.items():
        tree = Trees(splits, solver)
        data = tree.arguments(list(range(tree.n)))
        x = np.interp(data[0], seed.vertices, seed.points)
        sample = tree.guess(data, x, seed.params[0])
        lo, hi = map(int, tree.certify(sample)[-1])
        require(LOW[name] <= lo <= hi <= LOW[name]+1, name + " enclosure")
        print(name, "cap", 2*(len(splits)+1), "g units", lo, hi, flush=True)
        g = arb(lo+hi, hi-lo)/(2*UNIT)
        delta[name] = 1/(1+(-2*g).exp()/3).sqrt()
    require(67310 < 10**20*(delta["P"]-delta["Q"]) < 67316, "threshold gap")
    print("PASS four height enclosures and threshold gap")


def exp_lower(x):
    # Positive Taylor terms give a lower bound for exp(x) when x > 0.
    require(x > 0, "positive exponent")
    term = total = Fraction(1)
    for i in range(1, 19):
        term *= x / i
        total += term
    return total


def check():
    i, p, q, u = (LOW[k] for k in "IPQU")
    require(p > q+1, "separated pair")
    gap = i + u - 2*(p+1)
    require(gap > 0, "strict midpoint inequality in g")
    print("P minus Q in g units", p-q-1, "to", p-q+1)
    print("I plus U minus twice P in g units, at least", gap)

    # For G = 3 exp(2g), Jensen and exp(t) >= 1+t give
    # (G(I)+G(U))/2 - G(P) >= G(P) * gap/UNIT.
    advantage = 3 * exp_lower(Fraction(2*p, UNIT)) * Fraction(gap, UNIT)
    lower = advantage * UNIT
    print("Average excess in G, at least", lower.numerator // lower.denominator,
          "times 10^-18")
    require(advantage > Fraction(48, 10**12), "quantitative pricing gap")

    # I and U have 3437 and 3439 leaves. Subtracting mu times the
    # leaf count preserves the midpoint inequality for every real mu.
    print("PASS pricing gap at cap 6876 given T-EVEN-EXTENSION")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--bounds-only", action="store_true",
                        help="use the stored bounds without recomputing the trees")
    if not parser.parse_args().bounds_only:
        replay()
    check()


if __name__ == "__main__":
    main()
