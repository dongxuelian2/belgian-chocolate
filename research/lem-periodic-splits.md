---
id: L-PERIODIC-SPLITS
status: proved
statement: "For coprime a,b>0 let u(a,b) be the switch for the split with parent denominators a,b in the periodic minimum of n(P)+u⁻⁴c(P) on a unit cell. The switch exists and is unique. In L-ALIGNED-ROWS a marked edge with these limiting denominator proportions must be selected below this switch and absent above it. The fourth powers of u(1,1) and u(1,2) are log(2)/π² and log(4/3)/(2π²), respectively."
requires: [L-ALIGNED-ROWS, L-PERIODIC-ROW, L-FAREY-SAMPLING, D-FLAT, L-CONTACT-COST, L-END-CURVATURE, T-TREE, L-FLAT-BOUNDS]
---

# Which split enters a periodic minimum?

[Structure](main-structure.md) · [L-ALIGNED-ROWS](lem-aligned-rows.md) · [L-PERIODIC-ROW](lem-periodic-row.md) · [L-FAREY-SAMPLING](lem-farey-sampling.md) · [D-FLAT](def-flat-capacity.md) · [L-CONTACT-COST](lem-contact-cost.md)

On a unit cell use the [periodic objective](lem-periodic-row.md#periodic-optimization)
$$
                     c(P)+u^4 n(P),                           \tag{1}
$$
where $n$ counts leaves and $c$ is the flat capacity per
period. For positive coprime integers $a,b$ there is exactly
one possible split with these ordered parent denominators
by [subtraction](lem-farey-sampling.md#counting-without-the-base-point).
It is present in every minimum for small $u$ by the leaf
bound of L-PERIODIC-ROW, and absent for large $u$. At two
different prices every cheaper optimum in leaf price contains
every more expensive one in split sets. This follows by
testing union and intersection, with the strictly smaller
leaf price on the union. There is therefore a unique switch
$u(a,b)$. At the switch both statuses occur by finiteness
of the candidate family locally in $u$. Reflection gives
$u(a,b)=u(b,a)$.

## Finite changes on the repeated row

For grid parameters $a,b$ as above, (2) of L-ALIGNED-ROWS
is the ordinary rational grid up to translation. Indeed
take the unimodular pair of columns for the marked edge
in the unit interval and translate its left endpoint to
zero. All integer boundaries of the original grid are
forced, since no integer is strictly inside a finite
Farey edge. We claim the repetition of a minimizer of (1)
satisfies both finite tests (4) of L-ALIGNED-ROWS with
this $u$.

First allow a period of $k$ unit cells. Use the limit of
capacity divided by the number of repetitions, now per
block of $k$ cells. It exists by the same flux argument
as for [one cell](lem-periodic-row.md#flux-and-normalization),
or by subadditivity. Its sum with $u^4$ times the number
of leaves in the block is submodular in split sets, by
passing to limits in the finite comparisons. It is
invariant under cyclic shifts of the block, since moving
the cut changes the long finite rows only at the ends.

Take the $k$ cyclic shifts of any competitor. At every
comparison of an ordinary sorting algorithm with a fixed
list of comparisons, replace the two rows by their union
and intersection. For instance use adjacent comparisons
in $k$ full passes. The sum of costs never increases.
Each split indicator at each position is now sorted,
and the number of ones for a given split of a cell was
the same at every cell position. Thus each output row
has period one. This proves that the repetition of a
one-cell minimum minimizes also at period $k$.

Repeat a proposed finite change every $k$ cells, leaving
long unaltered gaps. In a long finite row, performing
all the additions saves at least the sum of their
individual capacity savings based on the original row.
For deletions the total capacity increase is at most
the sum of the individual increases. Both facts follow
from submodularity. Per block the sum tends to the
single finite-change difference against the infinite
original row, by the [tail bound](lem-aligned-rows.md#cost-of-changing-a-finite-patch)
for changes far from the ends. The count changes add
exactly. A violation of either test would therefore
improve the periodic minimum.

The mesh bounds and the positive lower bound on denominators
allow the last comparison of L-ALIGNED-ROWS. For a physical
limit at parameter $u<u(a,b)$ in (1) of that lemma, compare
with a periodic minimizer at any intermediate parameter.
The physical limit must contain the split. For $u>u(a,b)$
reverse the comparison. There is no assertion at equality.

## The first two switches

[L-END-CURVATURE](lem-end-curvature.md) · [T-TREE](thm-tree.md) · [L-FLAT-BOUNDS](lem-flat-bounds.md)

Let $P_1,P_2,P_4$ be the trees obtained by zero, one and
two rounds of splitting every current leaf at its mediant.
Their capacities are
$$
          \pi^2(c(P_1),c(P_2),c(P_4))=
                  (\log4,\log2,\log(3/2)).                  \tag{2}
$$
Here is a derivation that fixes the normalization. On the
region above a periodic repetition of one of these symmetric
trees use the conformal coordinate $g$ of
[L-END-CURVATURE](lem-end-curvature.md#a-strip-with-a-movable-wall).
The same proof works for each symmetric row. The quotient
boundary is a positive radial graph invariant under conjugation,
and the vertical lines at the integers are preserved. Its
expansion at the top is
$$
                        g(z)=z-i\pi c(P)+o(1)
$$
by the horizontal mean of L-PERIODIC-ROW. On the cell between
the two verticals put $t=\cos(\pi g(z))$, a coordinate onto
the lower half-plane.

Map the initial triangle with vertices $0,1,\infty$ to
the upper half-plane with values $1,\infty,0$ there, and
continue the value map through each added triangle by
[reflection](thm-tree.md#reflecting-the-lower-sides).
At the top this same initial map has the form
$K e^{\pi i z}(1+o(1))$, $K>0$, by reflection in the
vertical sides in the coordinate $e^{\pi i z}$. In that
coordinate the map extends across zero with a simple
zero by local injectivity. It is independent of the row.

In the $t$ coordinate the value map extends to a real
rational function $B_P$ by reflection in the real line.
At each vertex use continuity in the sphere and removability
as in [T-TREE](thm-tree.md#from-a-tree-to-a-rational-map).
Each real mark has multiplicity the number of incident
triangles **inside the cell**, by counting half-plane
sectors. The point at infinity is a simple zero and
$$
             A_P=\lim_{t\to\infty}t B_P(t)
                       = (K/2)\exp(-\pi^2 c(P)).
$$
The first two maps given by these fibers are
$$
                 B_{P_1}=\frac2{t+1},\qquad
                 B_{P_2}=\frac{4t}{(t+1)^2}.
$$
For the second, the endpoint pole and one-point are
double and the middle is a zero. The two half-size arcs
of $P_2$ also give $c(P_2)=c(P_1)/2$ by quadratic scaling
and repetition. Thus $K=16$ and the first two entries of
(2) follow.

For $P_4$ the positions of $1/3,1/2,2/3$ are $A,0,-A$
with $0<A<1$ by symmetry. Their values are $\infty,0,1$,
with multiplicities $1,3,1$. The endpoints have multiplicity
three. Therefore
$$
       B_{P_4}(t)=1-\frac{(t-1)^3(t+A)}{(t+1)^3(t-A)} .
$$
The triple zero gives $A=1/3$, hence $A_{P_4}=16/3$ as
needed.

At the first switch the candidate leaf price is
$c(P_1)-c(P_2)=\log(2)/\pi^2$. A competitor of at least
three leaves cannot tie there, since its capacity is
positive. At the next price take
$$
       \gamma=(c(P_2)-c(P_4))/2=\log(4/3)/(2\pi^2).
$$
At every price there is a least and a greatest minimum
by submodularity. Both are symmetric by reflection.
A nontrivial symmetric tree has an even number of leaves,
and those with two or four leaves are exactly $P_2,P_4$.
By the [area bound](lem-flat-bounds.md#the-capacity-comparison)
applied to repetitions, $c(P)\ge1/(8n(P))$. For $n\ge6$,
$$
                1/(8n)+(n-2)\gamma>\log(2)/\pi^2 .
$$
Indeed the left side increases there and the bound holds
at six using $\log(4/3)>0.28$, $\log2<0.70$ and
$\pi^2>9$. Hence $P_2,P_4$ minimize at $\gamma$, with
the one-leaf row more expensive. Both of the new splits
switch at this price. These are the claimed values of
$u(1,1)^4$ and $u(1,2)^4$.
