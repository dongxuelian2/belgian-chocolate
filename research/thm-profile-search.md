---
id: T-PROFILE
status: proved
statement: "For a binary cap n≥1 and integer p≥16, a rational interval of width 2^(−p) for δₙ* is computable in poly(log(n+1)) exp(O(p³)) bit operations without enumerating trees. At even caps one can also return a partition with at most n/2 leaves achieving this accuracy. The bound includes all precision costs."
requires: [T-TREE, D-BALANCE, L-SPLIT-UPPER, L-FAREY-SAMPLING, L-EVALUATE, L-CYLINDER, L-PROFILE, T-COMMON]
---

# Dynamic programming at a prescribed precision

[Structure](main-structure.md) · [T-TREE](thm-tree.md) · [D-BALANCE](def-balance.md) · [L-SPLIT-UPPER](lem-split-upper.md) · [L-FAREY-SAMPLING](lem-farey-sampling.md) · [L-EVALUATE](lem-harmonic-evaluation.md) · [L-CYLINDER](lem-cylinder-grid.md) · [L-PROFILE](lem-column-profiles.md) · [T-COMMON](thm-common-selector.md)

This is a second search method, independent of the asymptotic
constant, the ball estimates and exact comparisons of tree
values. It gives **quasipolynomial time in reciprocal error**.
For instance, for absolute error $n^{-A}$ with any fixed $A>0$
the bound is $\exp(O_A(\log^3(n+1)))$ including arithmetic.
The algorithm passes approximate values across each vertical
cut in a cylinder. It takes both probabilities into account before
optimizing the slit.

## Truncations at even cap

For $n=2m$ we maximize $s(P)$ over **at most** $m$ leaves,
equivalent by [D-BALANCE](def-balance.md) to the
[tree formula](thm-tree.md). Fix $p\ge16$. Clip the split set
by retaining just those splits at pairs $q,r$ with
$q+r\le B=2^{100p}$. This is an ideal. By
[L-SPLIT-UPPER](lem-split-upper.md) the total loss is at most

$$
2\cdot10^{20}\sum_{r>B/2}r^{-5/2}
                      \sum_{1\le q\le r}q^{-3/2}
<2^{-4p}.
$$

Indeed one can collapse the omitted splits from the bottom up.
Each ordered pair occurs at most once by
[L-FAREY-SAMPLING](lem-farey-sampling.md). There are at most
$B^2$ leaves at the full cut, so one may use
$\min(m,B^2)$ as the remaining budget even for very large $n$.

Generate all allowable leaf intervals by visiting the nodes down
to and including the full cut. Each has length at least $B^{-2}$,
both endpoints have denominator at most $B$, and the number of
nodes is at most $2B^2$. A sequence of these intervals forming
a partition is automatically a legal tree. Indeed intervals
from this hierarchy are nested or have disjoint interiors.
If the sequence misses the root as a leaf it must tile both
children separately. Induct in each child.

Take the slit height $H$ in the [cylinder](lem-cylinder-grid.md)
on the grid of step $2^{-10p}$ in $[2^{-16},4]$.
Every balanced $h$ belongs to $[2^{-12},1-2^{-12}]$ by
[L-EVALUATE](lem-harmonic-evaluation.md). The associated height
$-\log(h)/\pi$ has a grid neighbor whose $h'=\exp(-\pi H)$
is in the same allowed range for $h$, using the inward side
at an endpoint. Then $|h-h'|\le\pi\,2^{-10p}$. The tip modulus
gives a loss less than $2^{-3p}$ in $\min(A_P,B_P)$.
All other grid heights are safe for lower bounds since
$\min(A_P,B_P)\le s(P)$ at any tip.

## Local tests

At fixed height, try every score $b\in[0,1]$ on the mesh
$2^{-2p}$. In addition to the grid constraints of
[L-CYLINDER](lem-cylinder-grid.md#grid-and-constraints), require
both probabilities at the top site $x=0,y=Y$ to be at least $b$.
The following acceptance convention suffices.

* For completeness accept any system feasible with tolerances
  $e/2,\xi/2$ on the stop and stencil tests and score at least $b$.
* For soundness every acceptance must give values satisfying
  tolerances $e,\xi$ and score at least $b-\xi$.

These tests take $2^{O(p)}$ bit operations for a given region
and given rational data on its interfaces. For an elementary
implementation substitute the fixed values and start all free
variables in the unit cube at zero. Write the tighter inequalities
as $a\cdot x\le c$ with $\|a\|_2\le3$. If none is violated by
more than $\xi/4$, accept. Otherwise subtract $(\xi/40)a$
and clip coordinates to the cube. If a feasible point for the
tighter tests exists, its squared distance decreases by at least
$\xi^2/200$ at each such step, since
$2(\xi/40)(\xi/4)-9(\xi/40)^2>\xi^2/200$.
Reject after more than $200(N+1)/\xi^2$ updates, with $N$ free
coordinates. Here $N=2^{O(p)}$, iterates use a fixed dyadic
mesh, and the data of [L-PROFILE](lem-column-profiles.md)
have polynomial bit length. This proves both properties and
the cost bound including cases with no free variables.

## Matching successive intervals

At an interior vertex $v$ use as states the
[profiles](lem-column-profiles.md#a-partition-independent-list)
for its two columns, the last one strictly to the left of $v$
and the first one at or to its right. A state specifies both
probabilities on both columns. Cuts at distinct vertices do not
share columns since $\tau\ll B^{-2}$.

For an allowable leaf $[v,w]$ with both endpoints interior,
test every pair of states at $v,w$. Own precisely the columns
$v\le x<w$ for this test. Fix the specified states, including
the adjacent column at either side for the neighbor queries.
Test all constraints centered on owned sites by the local rule.
The bottom there uses just this leaf. Sites outside the owned
columns needed by a stencil are always present, by the distance
estimate in L-CYLINDER. Thus compatibility depends only on
the two states and the leaf.

For at least three leaves, fix also the first and last leaves
$[0,v]$ and $[w,1]$, $v<w$, and the states at $v,w$. Treat the
remaining **outside** region as a single strip around the
periodic join. It owns exactly the columns outside $[v,w)$.
Its bottom uses those two leaves and the entire upper arc.
Apply the same test with the slit and the score constraint.
For one or two leaves use the whole cylinder directly.

Now the inner path from $v$ to $w$ is a reachability problem
with a length budget. From each reached state advance along
compatible leaves to their right-hand states, recording the
smallest number of leaves used and a predecessor. Vertices
increase strictly, so one forward pass suffices. Accept if the
outside test succeeds and the path fits after charging the two
outside leaves. This matches all tests at every column exactly
once. All shared numbers were fixed by the states, hence all
local solutions of accepted tests glue to a single array with
the looser tolerances.

Conversely for any allowed partition use the true functions
and select the [approximating profiles](lem-column-profiles.md)
at its cuts. At heights below $\eta/2$ on those columns zeros
satisfy the stop tests and no interior stencil uses them.
Elsewhere each change is at most $\xi/16$, so stencil errors
increase by at most $\xi/8$. By the consistency margin in
L-CYLINDER this gives the tighter tests. The top site at zero
is outside these state columns. Thus any score at most the
smaller true top value is accepted for some path.

## Output and bit count

Take the greatest accepted $b$ over the grids, keeping a
witnessing path. By [soundness](lem-cylinder-grid.md#soundness)
its partition has $s(P)\ge b-\xi-2^{-2p}$. Conversely apply
completeness to a clipped optimum at a neighboring grid height.
The clipping, tip, true top and score rounding losses sum to
less than $3\cdot 2^{-2p}$. Consequently

$$
b-2\cdot 2^{-2p}\le s(P)\le s_m\le b+3\cdot 2^{-2p}.
$$

Intersect this interval with $[0,1/2]$ and apply $\sin(\pi s)$
with rational Taylor bounds to additional error $2^{-2p}$ at
each end. This gives the requested width and a tree attaining
it. All counts except the state lists are polynomial in
$2^p$ and the input bit size. Only a fixed power of the list
size is used, including the choices of the two end leaves,
transition tests and path recovery. Hence the total bit cost
is $\operatorname{poly}(\log(n+1))\exp(O(p^3))$.

For $n=2m+1$ use the preceding even answer whenever
$m\ge10^{52}$ by [the effective plateau](lem-split-upper.md#an-effective-range).
For the bounded remaining orders the [single selector](thm-common-selector.md)
and real elimination give a finite exact algorithm independent
of $p$, followed by polynomial-time bisection of a fixed
isolated algebraic root. There are finitely many such orders,
so this costs a constant plus a polynomial in $p$ uniformly
over that range. This last complexity statement is asymptotic.
The cutoff is large and gives no practical bound on the constant.
At any particular odd order one may first use the
[finite plateau test](thm-fixed-order.md#the-exact-selection).

The algorithm estimates an endpoint to specified absolute
accuracy. The [exact procedure](thm-fixed-order.md) covers
arbitrarily small separations and equality.
