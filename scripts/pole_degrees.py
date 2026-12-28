"""Compute the pole degree and the losses of T-BOUNDARY-COUNT."""

from collections import Counter
from fractions import Fraction
from functools import cache
from itertools import permutations
from math import factorial, prod

from tree_centers import require, trees


def passport(word):
    return (word[0][1]+1, word[-1][1]+2) + tuple(
        tuple(sorted(r for c, r in word[1:-1] if c == color))
        for color in range(3))


def partitions(n, start=1):
    if not n:
        yield ()
    for a in range(start, n+1):
        for rest in partitions(n-a, a):
            yield (a,) + rest


def cycles(x):
    seen, sizes = set(), []
    for i in range(len(x)):
        if i in seen:
            continue
        j, size = i, 0
        while j not in seen:
            seen.add(j)
            j, size = x[j], size+1
        sizes.append(size)
    return sizes[0], tuple(sorted(sizes))


def transitive(x, y):
    seen, todo = {0}, [0]
    for i in todo:
        for j in (x[i], y[i]):
            if j not in seen:
                todo.append(j)
                seen.add(j)
    return len(seen) == len(x)


@cache
def rooted(n):
    """Fix the root letter 0 and a representative for the first permutation.

    Record each of the three possible choices for the joining label.
    The cycle length containing the root is unaffected by inversion.
    """
    counts = [Counter() for _ in range(3)]
    for a in range(1, n+1):
        for rest in partitions(n-a):
            sizes = (a,) + rest
            x = []
            for length in sizes:
                first = len(x)
                x.extend(range(first+1, first+length))
                x.append(first)
            centralizer = prod(k**r * factorial(r) for k, r in Counter(rest).items())
            labeled = [Counter() for _ in range(3)]
            for y in permutations(range(n)):
                if not transitive(x, y):
                    continue
                b, second = cycles(y)
                c, third = cycles([x[i] for i in y])
                if len(second)+len(third)+len(sizes) != n+2:
                    continue
                for j, length in enumerate((a, b, c)):
                    labeled[j][length, (tuple(sorted(sizes)), second, third)] += 1
            for total, group in zip(counts, labeled):
                for t, value in group.items():
                    require(value % centralizer == 0, "free relabeling")
                    total[t] += value // centralizer
    return counts


def without(seq, k):
    i = seq.index(k)
    return seq[:i] + seq[i+1:]


def place(p, q, weight, out, collapsed):
    """The joint cycle is on the complement side of the edge being counted."""
    lists = [tuple(sorted(x+y)) for x, y in zip(p, q)]
    if lists[1].count(1) < 2 or 1 not in lists[0]:
        return
    for left, right in ((p, q), (q, p)):
        # Poles have infinity and z1 separated from zero and the simple zero.
        ways = left[1].count(1) * right[0].count(1) * (lists[1].count(1)-1)
        # Forced zeros have both endpoints on one side and the other
        # three marks on the other. The simple pair is unordered here.
        lost = right[0].count(1)*right[1].count(1)*(right[1].count(1)-1)//2
        for a in left[0]:
            if a < 2:
                continue
            for poles, count, store in ((right[2], ways, out), (left[2], lost, collapsed)):
                if count:
                    for b in poles:
                        if b < 3:
                            continue
                        term = (a, b, without(without(lists[0], 1), a),
                                without(without(lists[1], 1), 1), without(lists[2], b))
                        store[term] += weight * count


def symmetric(d):
    """Count symmetric first sides by the quotient of inversion."""
    out = Counter()
    for n in range(3, d):
        for (h, (z, o, poles)), first in rooted(n)[2].items():
            if h < 3 or max(z) > 2 or 2 not in o:
                continue
            odd = [k for k in o if k % 2]
            if not odd or len(odd)+z.count(1) != 2:
                continue
            # Mark an odd point over one and an order two point over one.
            # Forget the root on the specified pole.
            lifts, rest = divmod(first*len(odd)*o.count(2), h)
            require(rest == 0, "three labeled points on the quotient")
            part = without(poles, h)
            ones = tuple(k//2 for k in o if k % 2 == 0 for _ in range(2)) + tuple(odd)
            ones = without(without(ones, 1), 1)
            for a in odd:
                for (b, y), second in rooted(d-n)[1].items():
                    nz = y[0].count(1)
                    if nz:
                        term = (h, h, tuple(sorted(part+without(y[0], 1))),
                                tuple(sorted(without(ones, a)+without(y[1], b)+(a+b,))),
                                tuple(sorted(part+y[2])))
                        out[term] += Fraction(lifts*second*nz, len(odd))
    require(all(n.denominator == 1 for n in out.values()), "integral symmetric count")
    return out


def budget_parts(d):
    """Pole degree and forced losses for endpoint orders at least 2,3."""
    out, collapsed = Counter(), Counter()
    for n in range(1, d):
        for j in range(3):
            for (a, x), first in rooted(n)[j].items():
                p = list(x)
                p[j] = without(p[j], a)
                for (b, y), second in rooted(d-n)[j].items():
                    q = list(y)
                    q[j] = without(q[j], b) + (a+b,)
                    place(p, q, Fraction(first * second, a), out, collapsed)
    require(all(v.denominator == 1 for v in out.values()), "integral pole degrees")
    require(all(v.denominator == 1 for v in collapsed.values()), "integral edge count")
    return out, collapsed, symmetric(d)


def budgets(d):
    pole, _, _ = budget_parts(d)
    return {t: int(v) for t, v in pole.items()}


if __name__ == "__main__":
    for m in range(2, 8):
        bound, collapsed, pairs = budget_parts(m+1)
        groups = Counter(map(passport, trees(m)))
        require(all(bound[t] >= size for t, size in groups.items()), "tree count")
        print(m, len(groups), *(sum(row[t] for t in groups)
                               for row in (bound, collapsed, pairs)), sum(bound.values()))
