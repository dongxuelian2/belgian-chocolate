"""Certify the unique even winners using conditional split charges."""

from concurrent.futures import ThreadPoolExecutor
from fractions import Fraction
from pathlib import Path

from flint import ctx

from check_uniform import WORKERS, global_bounds
from height_boxes import BUILD, HEIGHT, Trees, bits, compile_solver, require
import numpy as np
from reflection_order import check_order
from split_prices import allowed_sizes, comparison

# Counts here are numbers of splits. Cap 2m has m - 1 splits.
FIRST, LAST, CORE, LIMIT = 43, 2047, 2600, 7000
# Last split count, comparison window and required strict margin in height units.
RANGES = [(1023, 500000, 400000), (LAST, 50000, 7000)]


def sequence():
    comparison()
    first = allowed_sizes(LIMIT)
    core = list(map(Fraction, Path(__file__).with_name("even_chain.txt").read_text().split()))
    require(len(core) == len(set(core)) == CORE and set(core) <= first.keys(), "core")
    tail = sorted(first.keys()-set(core), key=lambda v: (first[v], v.denominator, v))
    require(len(first) == 4039, "complete charge list")
    return core + tail


def prefix(k):
    return (1 << k) - 1


def sorted_halves(fractions):
    splits = set(fractions)
    return all(1-v in splits for v in splits if 2*v < 1)


def forced_prefix(values, heights):
    # Delete the final selected split and insert the first missing one.
    require(heights[1860][0] > 5*HEIGHT//4, "forced log height")
    bound = max(values.outside, *values.charges[2047:CORE])
    cost = min(b[0]-a[1] for a, b in zip(heights[:1860], heights[1:]))
    require(cost-bound > 130000000, "forced prefix margin")
    require(sorted_halves(values.fractions[:1860]), "sorted prefix")
    print("forced prefix", 1860, cost, bound, cost-bound, flush=True)


class Values:
    """Use chronological indices in bit sets and Farey order for the solver."""

    def __init__(self, trees, heights, *, core=CORE, limit=LIMIT, unit=HEIGHT):
        self.t = trees
        self.seq = trees.seq[:core]
        self.fractions = [trees.values[v] for v in self.seq]
        require(len(trees.seq)+1 == len(heights) and len(self.seq) == core, "chain size")
        self.known = {prefix(k): pair for k, pair in enumerate(heights[:core+1])}
        rank = {v: j for j, v in enumerate(self.seq)}
        vertices = sum(1 << v for v in self.seq)

        def chronological(mask):
            return sum(1 << rank[v] for v in bits(mask & vertices))

        self.up = [chronological(trees.up[v]) for v in self.seq]
        self.down = [chronological(trees.down[v]) for v in self.seq]
        self.charges = [b[1]-a[0] for a, b in zip(heights, heights[1:])]
        require(min(self.charges) > 0, "positive increments")
        # Every unlisted split has gain at most 1/(260 * (limit+2)).
        den = 260 * (limit+2)
        self.outside = max([(unit+den-1)//den] + self.charges[core:])

    def legal(self, mask):
        # All initial consecutive selections have their ancestors already.
        after = mask & (mask+1)
        return all(self.up[j] & ~mask == 0 for j in bits(after))

    def compute(self, mask):
        require(self.legal(mask), "all parents present")
        t = self.t
        marks = sorted([0, t.n-1] + [self.seq[j] for j in bits(mask)])
        ref = t.samples[len(marks)-2]
        data = t.arguments(marks)
        x = np.interp(data[0], ref.vertices, ref.points)
        sample = t.guess(data, x, ref.params[0])
        return tuple(map(int, t.certify(sample)[-1]))

    def extend(self, pool, masks):
        new = sorted(set(masks).difference(self.known), key=int.bit_count, reverse=True)
        self.known.update(zip(new, pool.map(self.compute, new)))
        return len(new)

    def labels(self, mask):
        return " ".join(str(self.fractions[j]) for j in bits(mask)) or "-"


def conditional(values, pool, *, start=0, threshold=5500000000, radius=24, extra=()):
    """Bound a later increment after deleting specified earlier splits."""
    w, v = values.charges, values.fractions
    watched = []
    # This choice affects sharpness only. All omitted interactions remain
    # covered by supermodularity. Indices start at zero.
    for j in range(len(v)):
        watched.append(sum(1 << i for i in range(start, j)
                           if w[j] >= threshold and w[i] < w[j] and not (values.up[j] & (1 << i))
                           and (i+j)*abs(v[i]-v[j]) <= radius))
    for i, j in extra:
        require(0 <= i < j < len(v) and not (values.up[j] & (1 << i)),
                "eligible additional dependency")
        watched[j] |= 1 << i
    queries = {}
    for j, earlier in enumerate(watched):
        missing = earlier
        while missing:
            base = prefix(j)
            for i in bits(missing):
                base &= ~values.down[i]
            queries[j, missing] = base, base | (1 << j)
            missing = (missing-1) & earlier
    count = values.extend(pool, (x for pair in queries.values() for x in pair))
    charge = {(j, 0): w[j] for j in range(len(v))}
    for key, (base, child) in queries.items():
        charge[key] = values.known[child][1] - values.known[base][0]
    print("conditional increments", sum(s.bit_count() for s in watched),
          len(queries), count, flush=True)
    return watched, charge


def components(watched):
    neighbors = watched.copy()
    for j, earlier in enumerate(watched):
        for i in bits(earlier):
            neighbors[i] |= 1 << j
    todo = prefix(len(watched))
    while todo:
        part, queue = 0, todo & -todo
        while queue:
            bit = queue & -queue
            part |= bit
            queue = (queue | neighbors[bit.bit_length()-1]) & ~part
        todo &= ~part
        yield part


def profiles(values, watched, charge):
    """All choices in one component, sorted by count then by upper bound."""
    for part in components(watched):
        cols = [[] for _ in range(part.bit_count()+1)]
        mask = part
        while True:
            if all(values.up[j] & part & ~mask == 0 for j in bits(mask)):
                cost = sum(charge[j, watched[j] & ~mask] for j in bits(mask))
                cols[mask.bit_count()].append((cost, mask))
            if not mask:
                break
            mask = (mask-1) & part
        require(all(cols), "each component count realizable")
        yield [sorted(col, reverse=True) for col in cols]


class Bounds:
    def __init__(self, values, watched, charge, *, last=LAST):
        self.values = values
        self.groups = list(profiles(values, watched, charge))
        self.rows = [[0]]
        for group in self.groups:
            prev = self.rows[-1]
            row = []
            for k in range(min(last+1, len(prev)+len(group)-1)):
                first = max(0, k+1-len(prev))
                upper = min(k, len(group)-1)
                row.append(max(prev[k-a]+group[a][0][0] for a in range(first, upper+1)))
            self.rows.append(row)
        self.upper = self.rows[-1]
        sizes = [len(g)-1 for g in self.groups]
        print("components", len(sizes), sum(n > 1 for n in sizes), max(sizes),
              "outside charge", values.outside, flush=True)

    def candidates(self, k, cutoff):
        """Enumerate every legal core set whose upper charge reaches cutoff."""
        stack = [(len(self.groups), k, cutoff, 0)]
        while stack:
            i, n, need, mask = stack.pop()
            if i == 0:
                require(n == 0 and need <= 0 and mask.bit_count() == k, "complete set")
                if self.values.legal(mask):
                    yield mask
                continue
            prev = self.rows[i-1]
            for a, col in enumerate(self.groups[i-1]):
                r = n-a
                if r < 0:
                    break
                if r >= len(prev):
                    continue
                for score, entry in col:
                    if prev[r]+score < need:
                        break
                    stack.append((i-1, r, need-score, mask | entry))

    def outside_bound(self, k):
        return max(self.upper[i]+(k-i)*self.values.outside for i in range(k))


def check_even(trees, heights, pool):
    values = Values(trees, heights)
    forced_prefix(values, heights)
    bounds = Bounds(values, *conditional(values, pool))
    sizes = range(FIRST, LAST+1)
    # Each trial only gives a lower bound. A prefix is always available.
    trials = {k: next(bounds.candidates(k, bounds.upper[k]), prefix(k)) for k in sizes}
    n_trial = values.extend(pool, trials.values())
    lower = {k: max(values.known[trials[k]][0], heights[k][0]) for k in sizes}
    lists, cut, gap = {}, {}, {}
    start = FIRST
    for stop, window, margin in RANGES:
        for k in range(start, stop+1):
            gap[k], cut[k] = margin, lower[k]-window
            require(bounds.outside_bound(k) < cut[k], f"outside comparison at {k}")
            lists[k] = list(bounds.candidates(k, cut[k]))
        start = stop+1
    require(list(lists) == list(sizes), "all counts compared")
    n_more = values.extend(pool, (s for row in lists.values() for s in row))
    print("tree comparisons", n_trial, n_more, sum(map(len, lists.values())),
          max(map(len, lists.values())), flush=True)

    old = prefix(FIRST-1)
    initial = Path(__file__).with_name("split_chain.txt").read_text().split()
    initial = list(map(Fraction, initial))
    require(set(initial[:FIRST-1]) == set(values.fractions[:FIRST-1]),
            "starting winner matches the previous certificate")
    require(all(sorted_halves(initial[:k]) for k in range(FIRST)), "earlier reflections")
    rank = {v: j for j, v in enumerate(values.fractions)}
    winners = [sum(1 << rank[v] for v in initial[:k]) for k in range(FIRST)]
    changes, margins = [], []
    report = ["cap\tg_lower\tg_upper\tother_upper\tdeleted\tinserted"]
    for k in sizes:
        ranked = sorted(((values.known[s], s) for s in lists[k]), reverse=True)
        (low, high), winner = ranked[0]
        winners.append(winner)
        require(low >= lower[k], "cutoff witnessed")
        other = max([cut[k]] + [u for (_, u), _ in ranked[1:]])
        require(low > other+gap[k], f"unique winner at {k} splits")
        cap = 2*(k+1)
        require(sorted_halves(values.fractions[j] for j in bits(winner)),
                f"left-to-right inclusion at cap {cap}")
        if cap <= 164:
            expected = (initial[:k] if cap < 164 else
                        initial[:79]+[Fraction(5, 13), Fraction(5, 14)])
            require({values.fractions[j] for j in bits(winner)} == set(expected),
                    f"comparison with the greedy path at cap {cap}")
        margins.append((low-other, cap))
        if old & ~winner:
            changes.append((cap, (old & ~winner).bit_count()))
        report.append(f"{cap}\t{low}\t{high}\t{other}\t"
                      f"{values.labels(old & ~winner)}\t{values.labels(winner & ~old)}")
        old = winner

    # Identify the closest pair through each of the stated endpoints.
    for stop, window, _ in RANGES:
        block = margins[:stop-FIRST+1]
        margin, cap = min(block)
        k = cap//2-1
        pairs = sorted(((values.known[s], s) for s in lists[k]), reverse=True)
        (first, winner), (second, runner) = pairs[:2]
        require(second[0] > max([cut[k]] + [u for (_, u), _ in pairs[2:]]),
                "unique second place")
        upper_gap = first[1]-second[0]
        require(upper_gap < min(m for m, n in block if n != cap), "closest level")
        require(upper_gap < window, "second place in the comparison")
        print("closest gap", cap, margin, upper_gap, values.labels(winner & ~runner),
              values.labels(runner & ~winner), first, second, flush=True)
    print("nonnested steps", len(changes), changes[0], max(changes, key=lambda z: z[1]),
          flush=True)
    check_order(values.fractions, winners)
    (BUILD / "even-winners.tsv").write_text("\n".join(report)+"\n", encoding="utf-8")
    print("PASS unique even winners", 2*(FIRST+1), 2*(LAST+1), len(report)-1, flush=True)


def main():
    ctx.prec = 128
    trees = Trees(sequence(), compile_solver())
    with ThreadPoolExecutor(max_workers=WORKERS) as pool:
        heights = trees.chain(pool, lambda k, _: print("chain", k, flush=True))
        global_bounds(trees, heights)
        check_even(trees, heights, pool)


if __name__ == "__main__":
    main()
