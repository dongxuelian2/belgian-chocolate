---
id: T-SHORT-ORDERS
status: proved
statement: "For every η>0 and all sufficiently large M, every interval of length H≥M^(7/8) contained in [M,2M] contains Ωη(H M^(−1/4−η)) distinct sizes m with a unique maximizing ordered tree at cap 2m and a squared-height advantage Ω(M⁻⁴). The single polynomial-bit list of T-MANY-UNIQUE witnesses all these interval bounds simultaneously."
requires: [T-PERIODIC-ORDERS, T-MANY-UNIQUE, T-PRICE-COUNT, T-PERIODIC-WALL, L-SLOPE-PACKING, L-SHORT-CLOCKS, L-PRICE-GAP, T-TREE, T-TREE-FACTORS, T-LIFT-EQUALITY]
---

# Unique even winners in every short interval of sizes

[Structure](main-structure.md) · [Fixed orders](main-fixed-order.md) · [T-PERIODIC-ORDERS](thm-periodic-orders.md) · [T-MANY-UNIQUE](thm-many-unique.md) · [T-PRICE-COUNT](thm-price-count.md) · [T-PERIODIC-WALL](thm-periodic-wall.md) · [L-SLOPE-PACKING](lem-slope-packing.md) · [L-SHORT-CLOCKS](lem-short-clocks.md) · [L-PRICE-GAP](lem-price-gap.md) · [T-TREE](thm-tree.md) · [T-TREE-FACTORS](thm-tree-factors.md) · [T-LIFT-EQUALITY](thm-lift-equality.md)

Keep the same polynomial list, including the repetitions at
each price before the counting step. We improve the range
of intervals for the density bound in T-PERIODIC-ORDERS.
The short interval here is in **leaf count** $m$.

## Locating a price interval

Use the notation of [T-PERIODIC-ORDERS](thm-periodic-orders.md),
this time with
$$
 Q=\lfloor M^{1/8}\rfloor,\quad T=(\sqrt M/Q)^{4/3},\quad
 N=\sqrt T\asymp Q^2,\qquad
 \tau=(R/Q)^{4/3},\quad R=(\Phi'(s_\infty)/\mu)^{1/4}.
$$
For $R\asymp\sqrt M$ the grid rows of T-MANY-UNIQUE have
normalized excess $O(M^{-12})$ in $J_G$. By T-PRICE-COUNT
their sizes satisfy
$$
             m=(B/2) Q^2\tau^{3/2}
                      +O_\epsilon(M^{29/39+\epsilon}).
$$
Given the specified interval, require the main term to lie
in its middle half. This allows a time interval inside
fixed positive multiples of $T$ of length $\asymp TH/M$.
Every grid row there lies strictly inside the original size
interval for large $M$. The price mesh gives time gaps
$O(TM^{-8})$. The permitted time length is at least a fixed
multiple of $T^{3/4}$, since $H\ge M^{7/8}$ and
$T\asymp M^{1/2}$. Use a disjoint family of subintervals
of length $L=c T^{3/4}$ covering at least half the time
length, for a sufficiently small fixed $c>0$.

## Counting changes inside one subinterval

Choose $\gg_\epsilon N^{1-\epsilon}$ vertices of denominator
in $[Q,2Q]$ by L-SLOPE-PACKING, with slopes spaced by
$\gg1/N$. Each vertex makes $\asymp L$ nonzero changes
between consecutive grid rows in the subinterval.
Indeed its two terminal coordinates are each within
$O(1)$ of $\Theta(\lambda\tau)$ by T-PERIODIC-WALL.
They grow by bounded nonnegative integer vectors since the
rows are nested and the time step is small. Both end-to-end
increases are $\asymp L$.

Use the [transition classes](thm-periodic-orders.md#necessary-conditions-for-a-transition)
from the two lattice tests at successive grid points.
The estimate now retained from T-PERIODIC-WALL is
$$
          |\Theta(\lambda\tau)-j-u|
                       \ll N^{-1}\log^7(2T).
$$
There are boundedly many classes for each vertex. The
integer $j$ increases strictly within the class and the
shift $u$ is fixed there. The grid displacement costs
$O(TM^{-8})$, which is absorbed. In particular at a joint
change, moving the time to $\Theta^{-1}(j+u)/\lambda$
preserves the same order of accuracy for the other vertex,
since both derivatives are bounded above and below by
positive constants. Enlarge the subinterval by one at each
end to allow for this move.

If $b_i$ is the number of vertices changing at step $i$,
L-SHORT-CLOCKS applied to each pair of classes gives
$$
        \sum b_i\gg_\epsilon N^{1-\epsilon}L,\qquad
        \sum b_i^2\ll_\epsilon N^{1+\epsilon}L.
$$
Hence at least $\gg_\epsilon N^{1-3\epsilon}L$ steps
strictly increase the size. Their arrival sizes are all
different, also across the chosen subintervals, by
monotonicity on the full list. Use only steps whose two
grid points belong to the same subinterval.

Summing gives $\gg_\epsilon N^{1-3\epsilon}TH/M$ sizes,
which proves the claimed bound by $N\asymp M^{1/4}$.
The gap, uniqueness and exact selection follow directly from
the list construction and L-PRICE-GAP as in T-PERIODIC-ORDERS.
The algorithm need not know the short interval or evaluate
any of the slopes.

The same proof works if the minimum length is any fixed
positive multiple of $M^{7/8}$, with constants depending
on that multiple. At the minimum length the count is
$\gg_\eta M^{5/8-\eta}$. No claim about a prescribed
individual size follows from this count.
