---
id: T-EVEN-RANGE
status: computer-assisted
statement: "At every positive even cap through 4096 there is one maximizing ordered tree. At caps 88 through 4096 all log-height gaps from the winner exceed 7 times 10⁻¹³, with first and second places closest at cap 3152. Every winner in this range is sorted about the middle line and for all circles of L-FAREY-REFLECTION."
requires: [T-TREE, T-TREE-FACTORS, T-LIFT-EQUALITY, T-EVEN-TWENTY, T-CHAIN-TIES, L-CONDITIONAL-CHARGES, T-SPLIT-INTERACTION, L-SPLIT-PRICE, L-HIGH-SPLIT, T-SPLIT-UNIVERSE, L-STRUCTURED-BOX, L-INTEGER-BOX, L-FAREY-REFLECTION]
---

# A comparison at every even order through 4096

[Structure](main-structure.md) · [Thresholds](index-thresholds.md) · [Verification](../docs/RUNNING.md)

At cap $2m$ use $k=m-1$ splits. For each fixed size, maximizing
$g=\log(\alpha/\sqrt3)$ is equivalent to maximizing the threshold
by [T-TREE](thm-tree.md). One winning ordered tree gives exactly
one oriented monic relaxed maximizer by
[T-TREE-FACTORS](thm-tree-factors.md) and
[T-LIFT-EQUALITY](thm-lift-equality.md). The statement concerns
the full proper class, up to scaling and reversal.

The cases through order 20 use [T-EVEN-TWENTY](thm-even-twenty.md).
The [preceding chain](thm-chain-ties.md) covers 22 through 86.
For the other 2005 sizes, $43\le k\le2047$, we apply
[L-CONDITIONAL-CHARGES](lem-conditional-charges.md). Each size is
compared independently. In particular the optimum at the next
size need not be a refinement of the current one.

## Bounding every split outside the first 2600

Begin with the parent-first [list](../scripts/even_chain.txt) of
2600 splits. Using the [counting rule](thm-split-universe.md),
generate $U_{7000}$. Check that it contains the list and append
all remaining entries by increasing first possible size, breaking
ties by denominator and then by position. This gives $N=4039$
splits. Check each mediant. Index the splits from zero and let
$P_j$ consist of the first $j$. Replay the height checks using
[L-STRUCTURED-BOX](lem-structured-box.md) with the
[integer error bounds](lem-integer-box.md) for each prefix.
They give $s(P_{42})>0.446$ and $dg/ds<22$ over the whole
range. We need a bound for *arbitrary* even competitors here.
The primitive odd hypothesis of T-SPLIT-UNIVERSE is unnecessary
for these two estimates or for its count of fractions.

Let $v$ be a split outside the list. If it is available on a
tree $S$, it remains available on $S\cup P_N$. Its gain in $g$
can only increase by [T-SPLIT-INTERACTION](thm-split-interaction.md).
On this larger tree we can apply the high-level charge $p_v$
in the [counting proof](thm-split-universe.md#counting-the-remaining-sizes)
since the final balanced measure exceeds $0.446$. This uses
[L-SPLIT-PRICE](lem-split-price.md) and
[L-HIGH-SPLIT](lem-high-split.md). The verified equality
$U_{7000}=P_N$ implies
$$
 \lfloor 1/(22\cdot260 p_v)\rfloor-1>7000,
 \qquad \Delta_v g\le22p_v\le 1/(260\cdot7002).
$$
This includes all descendants beyond the counting traversal,
where the global bound alone suffices.

Measure $g$ in units $10^{-16}$, writing $[l_j,u_j]$ for the
outward integer enclosure of $g(P_j)$ in these units.
For $2600\le j<N$ the charge $w_j=u_{j+1}-l_j$ suffices
**in chronological order**. Indeed start with the intersection
with $P_{2600}$, add the other listed splits of the tree in
order, then add unlisted splits. At step $j$ the current base
is contained in $P_j$. This proves (3) of L-CONDITIONAL-CHARGES
with
$$
 p=\max\left(\left\lceil\frac{10^{16}}{260\cdot7002}\right\rceil,
                     \max_{2600\le j<N}w_j\right).
$$
Only this order of addition is needed for (3).

## The remaining comparisons

For $0\le j<2600$ start with the same prefix charges $w_j$.
In $E_j$ put every earlier nonancestor $v_i$ satisfying
$$
 w_j\ge 5500000000,\qquad w_i<w_j,\qquad (i+j)|v_i-v_j|\le24
$$
in rational Farey coordinates. These choices affect the cost of
verification only. For every nonempty subset of $E_j$ compute
the conditional charge using the upper endpoint for the child
and the lower endpoint for its base. All trees used in these
differences and in the final comparisons pass the same ordered
ball test as the prefixes.

At count $k$, try a legal set with charge $B(k)$ if available
and also the prefix $P_k$. Use the larger lower endpoint $L_k$.
Check (3) strictly below $L_k-H$ and enumerate the core
sets with score at least that cutoff. For each size take the
largest lower endpoint among the survivors. For the remaining
trees use the larger of the cutoff and all other surviving
upper endpoints. Check that the difference strictly exceeds
the required margin.

| Split counts | Window $H$ | Required margin |
|---|---:|---:|
| $43$ through $1023$ | 500000 | 400000 |
| $1024$ through $2047$ | 50000 | 7000 |

The [program](../scripts/check_even.py) also compares the
two highest intervals at the size of the smallest certified
margin, both through 2048 and through 4096. It checks that
the lower endpoint for second place exceeds the cutoff and
all other surviving upper endpoints except the winner's.
It verifies that the gap is less than the lower margin at
every other size in the indicated range.

## Results and exact selectors

The [replay](../docs/RUNNING.md#even-winners-through-4096)
gives $p=5750397268$ in the stated units. The 275 watched
pairs require 394 conditional differences and 705 additional
tree enclosures beyond the prefixes. There are 2341 components,
158 with at least two vertices and none with more than ten.
The trials use 650 further enclosures and the final comparisons
402. In total 2455 sets clear the cutoffs, at most 43 per size.

At each of the closest comparisons the two trees differ in
a single exchange. Here are the outward intervals in the same
units, with the winner first.

| Cap | Exclusive split | Lower bound | Upper bound |
|---:|---|---:|---:|
| 1224 | $19/35$ | 12706927640058266 | 12706927640058551 |
| 1224 | $4/35$ | 12706927639589745 | 12706927639590030 |
| 3152 | $76/87$ | 12733332575336871 | 12733332575337157 |
| 3152 | $15/56$ | 12733332575329563 | 12733332575329848 |

Thus the closest gap through 2048 is between $468236$ and
$468806$ units at 1224. Through 4096 it is between $7023$
and $7594$ units at 3152. In each winning set of splits the
program also checks that $v<1/2$ implies $1-v$ belongs to
the set, including the earlier winners through 86.

To reconstruct the exact winner start with the first 42 splits
of [the earlier chain](../scripts/split_chain.txt). Apply the
deletions and insertions in the successive rows of the generated
file `build/even-winners.tsv` as set changes. Sort the resulting
mediants with zero and one and use the
[ordered system](thm-tree-factors.md#the-rule) with its unique
solution above the cutoff. The two endpoints for $g$ in the
file enclose the height of this algebraic selector.

## Checking all integral reflections

[The reflection test](../scripts/reflection_order.py) checks
(1) of [the simultaneous comparison](thm-reflection-order.md)
directly on the winners. It uses no asymptotic cutoff and
does not discard any competitors.

For a selected split recover the Farey parents $l/q,h/r$
by modular inversion. If this is the inner interval of a pair
in [L-FAREY-REFLECTION](lem-farey-reflection.md), both parents
are on the same side of $a/c$, strictly away from that center
and at distance at most $1/c$. Thus $1/(qr)<1/c$. For each
$3\le c<qr$ the only possibilities for $a$ are
$\lfloor cl/q\rfloor$ and $\lceil ch/r\rceil$. Test the
divisibility, both endpoint positions and the condition that
the image lies in $[0,1]$. The reflected mediant is then the
required exterior split. For each pair check inclusion of
the sets of sizes at which the two splits occur, preserving
all separate runs if a split is deleted and later restored.

The same program reads the [turn words](lem-turn-words.md)
by subtraction on the numerator and its complement in
the denominator. It verifies closure under all three rules
directly, with 9102 distinct pairs of addresses to check.
The longest selected word has length 242.

## When the best single refinement first fails

There are 112 steps at which the new optimum omits a split in
the old one. The first is from cap 162 to 164. In fact the
first nine insertions in the earlier chain give exactly the
[winning words through twenty](thm-even-twenty.md#winning-systems)
by the polygon rule. The remaining winners through cap 162
are the successive prefixes of that same chain, by T-CHAIN-TIES
and the checks above. At each such step the unique global winner
is a child of the preceding tree and must be its unique best child.

At 164 the unique winner deletes $13/15$ and adds $5/13,5/14$
to the preceding optimum. This proves the global optimality of
the [alternative in the greedy comparison](fail-greedy.md#witness-and-comparison).
Even a single deletion need not suffice. From 1136 to 1138 the
deletions are $38/41,39/47,16/49$ and the insertions are
$31/40,39/49,29/37,32/41$.

The proof imposes neither nesting nor attainment of a leaf price.
It provides no uniform lower bound for a gap at larger orders.
