"""Compare every even cap from 4098 to 8192 with adaptive conditional charges."""

from concurrent.futures import ThreadPoolExecutor
from fractions import Fraction
from pathlib import Path

from flint import arb, ctx

from check_even import Bounds, Values, conditional, prefix, sorted_halves
from check_uniform import WORKERS, global_bounds
from height_boxes import BUILD, Trees, bits, compile_solver, require
from reflection_order import check_order
from split_prices import allowed_sizes, comparison


# All indices and sizes here count splits. Use outward log heights in this unit.
UNIT = 10**18
START, FIRST, LAST, CORE, LIMIT = 1860, 2048, 4095, 4581, 28000
WINDOW = 500000
EXAMPLES = {
    4098: 987203166335005528, 5120: 987209807732493243,
    6144: 987214277597670958, 6876: 987216660157810142,
    8192: 987219900487231370,
}


def sequence():
    comparison()
    first = allowed_sizes(LIMIT)
    base = Path(__file__).with_name("even_chain.txt").read_text().split()[:START]
    added = Path(__file__).with_name("even_extension.txt").read_text().split()
    order = list(map(Fraction, base+added))
    require(len(order) == len(set(order)) == 5000 and set(order) <= first.keys(),
            "initial list")
    tail = sorted(first.keys()-set(order), key=lambda v: (first[v], v.denominator, v))
    require(len(first) == 8054, "complete charge list")
    return order+tail


def new_dependencies(values, bounds, cut, trials, extra):
    """Watch up to two nearby omissions in each loose trial. Only affects speed."""
    v, w = values.fractions, values.charges
    added = set()
    for k, mask in trials.items():
        if (bounds.upper[k]-cut[k])*k**3 < 125*10**16:
            continue
        pairs = []
        for i in bits(prefix(k) & ~mask):
            for j in bits(mask & ~prefix(i+1)):
                r = (i+j)*abs(v[i]-v[j])
                if r < 105 and (i, j) not in extra and (r > 24 or w[i] >= w[j]):
                    pairs.append((r, i, j))
        added.update((i, j) for _, i, j in sorted(pairs)[:2])
    return added


def comparison_lists(values, pool, sizes, start, window, *, recurrence=Bounds):
    """Prove the outside test, then backtrack without any enumeration cutoff."""
    extra, cut = set(), {k: values.known[prefix(k)][0]-window for k in sizes}
    for step in range(6):
        data = conditional(values, pool, start=start, threshold=0, extra=extra)
        bounds = recurrence(values, *data, last=sizes.stop-1)
        trials = {k: next(bounds.candidates(k, bounds.upper[k]), prefix(k))
                  for k in sizes if not step or (bounds.upper[k]-cut[k])*k**3 >= 10**17}
        new = values.extend(pool, trials.values())
        for k, mask in trials.items():
            cut[k] = max(cut[k], values.known[mask][0]-window)
        print("round", step, "extra pairs", len(extra), "new trials", new, flush=True)
        added = new_dependencies(values, bounds, cut, trials, extra)
        if not added or step == 5:
            break
        extra.update(added)
        del bounds
    outside = min((cut[k]-bounds.outside_bound(k), k) for k in sizes)
    require(outside[0] > 0, f"outside test at {outside[1]}")
    lists = {k: list(bounds.candidates(k, cut[k])) for k in sizes}
    new = values.extend(pool, (mask for row in lists.values() for mask in row))
    print("outside margin", outside, "comparisons", sum(map(len, lists.values())),
          "largest list", max(map(len, lists.values())), "new boxes", new, flush=True)
    return lists, cut


def decimal_bound(lo, hi, expected):
    g = arb(lo+hi, hi-lo)/(2*UNIT)
    threshold = UNIT/(1+(-2*g).exp()/3).sqrt()
    require(expected < threshold < expected+1, "decimal threshold")


def rank_lists(values, sizes, lists, cut, margin, filename, examples=EXAMPLES):
    winners, gaps, changes = [], [], []
    report = ["cap\tg_lower\tg_upper\tother_upper\tdeleted\tinserted"]
    old = 0
    for k in sizes:
        ranked = sorted(((values.known[mask], mask) for mask in lists[k]), reverse=True)
        (lo, hi), best = ranked[0]
        other = max([cut[k]] + [u for (_, u), _ in ranked[1:]])
        require(lo > other+margin, f"strict maximum at {k}")
        require(sorted_halves(values.fractions[j] for j in bits(best)), "sorted halves")
        cap = 2*(k+1)
        if cap in examples:
            decimal_bound(lo, hi, examples[cap])
        winners.append(best)
        gaps.append((lo-other, k))
        if old & ~best:
            changes.append((cap, (old & ~best).bit_count()))
        # The first line includes the entire winning set.
        report.append(f"{cap}\t{lo}\t{hi}\t{other}\t"
                      f"{values.labels(old & ~best)}\t{values.labels(best & ~old)}")
        old = best

    gap, k = min(gaps)
    ranked = sorted(((values.known[mask], mask) for mask in lists[k]), reverse=True)
    (top, best), (runner, second) = ranked[:2]
    require(runner[0] > max([cut[k]] + [u for (_, u), _ in ranked[2:]]),
            "second place separated")
    upper = top[1]-runner[0]
    require(upper < min(x for x, j in gaps if j != k), "closest level")
    print("closest gap", 2*(k+1), gap, upper, values.labels(best & ~second),
          values.labels(second & ~best), top, runner, flush=True)
    print("nonnested steps", len(changes), max(changes, key=lambda z: z[1]), flush=True)
    check_order(values.fractions, winners)
    (BUILD / filename).write_text("\n".join(report)+"\n", encoding="utf-8")
    print("PASS unique even winners", 2*(sizes.start+1), 2*sizes.stop, len(winners),
          flush=True)


def check_extension(trees, heights, pool):
    global_bounds(trees, [(a//100, (b+99)//100) for a, b in heights])
    values = Values(trees, heights, core=CORE, limit=LIMIT, unit=UNIT)
    # A prefix for every later size, by the same exchange as L-FORCED-PREFIX.
    lower = min(heights[j+1][0]-heights[j][1] for j in range(3990))
    upper = max([values.outside] + values.charges[LAST:CORE])
    require(lower > upper and sorted_halves(values.fractions[:3990]), "forced prefix")
    print("forced prefix", 3990, lower, upper, lower-upper, flush=True)
    sizes = range(FIRST, LAST+1)
    lists, cut = comparison_lists(values, pool, sizes, START, WINDOW)
    rank_lists(values, sizes, lists, cut, 26800, "even-extension.tsv")


def main():
    ctx.prec = 128
    trees = Trees(sequence(), compile_solver(tight=True))
    with ThreadPoolExecutor(max_workers=WORKERS) as pool:
        heights = trees.chain(pool, lambda k, _: print("chain", k, flush=True))
        check_extension(trees, heights, pool)


if __name__ == "__main__":
    main()
