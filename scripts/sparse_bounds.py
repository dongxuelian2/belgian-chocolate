"""Exact count bounds with a separate row for isolated vertices."""

from functools import cache

from check_even import bits, components
from height_boxes import require


def profile(values, part, watched, charge):
    """Store each choice only until the last test or cost that needs it."""
    costs = [(j, (1 << j) | watched[j]) for j in bits(part)]
    tests = [(1 << j, 1 << i) for j in bits(part) for i in bits(part & values.up[j])]
    require(all(scope & ~part == 0 for _, scope in costs), "complete dependency block")

    def plan(order):
        rank = {j: i for i, j in enumerate(order)}
        finishes = [[] for _ in order]
        checks = [[] for _ in order]
        live = [0]*(len(order)+1)
        for j, scope in costs:
            last = max(rank[k] for k in bits(scope))
            finishes[last].append(j)
            live[last] |= scope
        for child, parent in tests:
            last = max(rank[child.bit_length()-1], rank[parent.bit_length()-1])
            checks[last].append((child, parent))
            live[last] |= child | parent
        for i in reversed(range(len(order))):
            live[i] = (live[i] | live[i+1]) & ~(1 << order[i])
        return live, order, finishes, checks

    chronological = list(bits(part))
    orders = [chronological]
    if len(chronological) > 4 and hasattr(values, "fractions"):
        physical = sorted(chronological, key=values.fractions.__getitem__)
        orders += [physical, physical[::-1], chronological[::-1]]
    live, order, finishes, checks = min(
        map(plan, orders), key=lambda p: sum(1 << x.bit_count() for x in p[0]))

    @cache
    def build(i, state):
        if i == len(order):
            return (0,), ()
        best = [None]*(len(order)-i+1)
        moves = []
        for bit in (0, 1 << order[i]):
            chosen = state | bit
            if any(chosen & a and not chosen & b for a, b in checks[i]):
                continue
            gain = sum(charge[j, watched[j] & ~chosen] for j in finishes[i]
                       if chosen & (1 << j))
            rest = build(i+1, chosen & live[i+1])
            moves.append((bit, gain, rest))
            for k, val in enumerate(rest[0], int(bool(bit))):
                if val is not None and (best[k] is None or best[k] < val+gain):
                    best[k] = val+gain
        return tuple(best), tuple(moves)

    result = build(0, 0)
    build.cache_clear()
    require(None not in result[0], "each component count realizable")
    return result


def options(group, n, need):
    """All local masks attaining a specified count and lower cutoff."""
    stack = [(group, n, need, 0, 0)]
    while stack:
        (best, moves), n, gap, mask, score = stack.pop()
        if n < 0 or n >= len(best) or best[n] is None or best[n] < gap:
            continue
        if not moves:
            require(n == 0 and len(best) == 1, "terminal state")
            yield score, mask
        for bit, gain, rest in moves:
            stack.append((rest, n-int(bool(bit)), gap-gain, mask | bit, score+gain))


class SparseBounds:
    def __init__(self, values, watched, charge, *, last):
        self.values = values
        self.groups, self.single = [], []
        for part in components(watched):
            if part.bit_count() == 1:
                self.single.append((charge[part.bit_length()-1, 0], part))
            else:
                self.groups.append(profile(values, part, watched, charge))

        # At fixed count the best choice among all singletons is a prefix.
        # These masks are in decreasing weight order, not chronological order.
        self.single.sort(reverse=True)
        self.masks = [0]
        best = [0]
        for cost, mask in self.single:
            best.append(best[-1]+cost)
            self.masks.append(self.masks[-1] | mask)
        self.rows = [best]
        for group, _ in self.groups:
            prev = self.rows[-1]
            row = []
            for k in range(min(last+1, len(prev)+len(group)-1)):
                first = max(0, k+1-len(prev))
                upper = min(k, len(group)-1)
                row.append(max(prev[k-a]+group[a] for a in range(first, upper+1)))
            self.rows.append(row)
        self.upper = self.rows[-1]
        self.outside = []
        p = values.outside
        for k in range(last):
            before = self.outside[-1] if self.outside else 0
            self.outside.append(max(before, self.upper[k])+p)
        sizes = [len(g)-1 for g, _ in self.groups]
        print("components", len(self.single)+len(sizes), len(sizes), max(sizes, default=1),
              "outside charge", p, flush=True)

    def outside_bound(self, k):
        require(1 <= k <= len(self.outside), "outside index")
        return self.outside[k-1]

    def selections(self, n, need, mask):
        """All singleton selections. A nonprefix choice has a last index j >= n."""
        best = self.rows[0]
        stack = [(len(self.single), n, need, mask)]
        while stack:
            size, n, need, mask = stack.pop()
            if n > size or best[n] < need:
                continue
            yield mask | self.masks[n]
            if n:
                for j in range(n, size):
                    score, entry = self.single[j]
                    if score+best[n-1] < need:
                        break
                    stack.append((j, n-1, need-score, mask | entry))

    def candidates(self, k, cutoff):
        stack = [(len(self.groups), k, cutoff, 0)]
        while stack:
            i, n, need, mask = stack.pop()
            if i == 0:
                for choice in self.selections(n, need, mask):
                    require(choice.bit_count() == k, "complete selection")
                    if self.values.legal(choice):
                        yield choice
                continue
            prev = self.rows[i-1]
            group = self.groups[i-1]
            for a, best in enumerate(group[0]):
                r = n-a
                if r < 0:
                    break
                if r >= len(prev) or best+prev[r] < need:
                    continue
                for score, entry in options(group, a, need-prev[r]):
                    stack.append((i-1, r, need-score, mask | entry))
