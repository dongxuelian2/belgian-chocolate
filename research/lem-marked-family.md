---
id: L-MARKED-FAMILY
status: proved
statement: "For the marked passport of L-PASSPORT-DEGREE free the two ordered positions z₁,z₂ over one from the equation z₁z₂=1. The resulting covering of the extra branch value v has meromorphic marked positions on its compactification. At v approaching a label j its valuation tree has shape 2 or 3 of L-TAME-MARKS, with height equal to the local degree over v at the trivalent vertex. The height-zero vertices correspond to the monodromy orbits away from the colliding pair of values."
requires: [L-PASSPORT-DEGREE, L-TAME-MARKS, L-THREE-FIBER-METRIC, L-TREE-SEPARATION, T-PRIME-TEST]
---

# Letting the two distinguished positions move freely

[Fixed orders](main-fixed-order.md) · [L-PASSPORT-DEGREE](lem-passport-degree.md) · [L-TAME-MARKS](lem-tame-marks.md) · [L-THREE-FIBER-METRIC](lem-three-fiber-metric.md) · [L-TREE-SEPARATION](lem-tree-separation.md) · [T-PRIME-TEST](thm-prime-test.md)

Take the same three lists with the same three normalizations
at $u=0,1,\infty$. Replace $u^2-\xi u+1$ by
$(u-z_1)(u-z_2)$, keeping these two simple marks **ordered**.
Do not distinguish the interior marks within any one group
of equal multiplicities. Always require full degree and
distinct marks. The single extra simple turn will have
position $c$ and value $v\notin\{0,1,\infty\}$.

## The covering

Here are details of the usual description by permutations.
For a base value and four ordered loops around the branch
values with product one, take four permutations of the
$d$ sheets, up to simultaneous relabeling. Require product
one, transitivity, the three prescribed cycle lists with
the five specified cycles distinguished and a transposition
for $v$. Include a loop even if its permutation is trivial.
These data count the maps for every fixed $v$. Indeed cut
the punctured target to a simply connected region and glue
the labeled copies across cuts by the permutations. Over
a puncture fill each cycle of length $k$ by the power map
of degree $k$. This gives a connected compact Riemann
surface. Lifting a triangulation and subtracting the total
ramification $2d-2$ gives Euler characteristic two. By
genus-zero uniformization the source is the sphere, and
fixing three of its marks determines a unique coordinate.
Conversely agreement of the permutations and markings
identifies the coverings, including the filled disks.
There are no residual automorphisms since three positions
are fixed individually.

The projection to $v$ is locally invertible. Include the
equations $f(c)=v$, $f'(c)=0$ with $c$ an additional
variable. There are $d+2$ variables and equations. As in
[the fixed-value variation](thm-prime-test.md#ordinary-case),
any kernel vector gives the inverse velocity $-\dot f/f'$
regular at all marks. It is regular at $c$ too since
$\dot f(c)=0$. This holomorphic vector field vanishes at
$0,1,\infty$ and must be zero. Coprimality and normalization
give zero coefficient motion, the marks are then stationary
and $f''(c)\ne0$ gives $\dot c=0$. With the constant finite
fiber count this yields a finite covering.

Compactify it by filling the cycles over $0,1,\infty$ in
the same way. The coordinates are meromorphic on the
resulting possibly disconnected compact surface. In fact
they are algebraic functions of $v$ by the
[deformation argument](lem-tree-separation.md#a-univariate-bound-without-assumptions-on-other-solutions)
over $\mathbb C(v)$. Clear denominators in the equations
and use a power greater than the maximum total degree in
the unknowns. The leading nonzero coefficient in the
deformation argument gives an equation at all but finitely
many base values, which suffices by continuity. An algebraic
coordinate has at most polynomial growth in the inverse
local parameter by the elementary polynomial root bound.
If necessary take a further finite local cover to label
all roots of the grouped factors. This multiplies all
orders by the same integer.

## Orders at a filled point

Use the order valuation of the local Laurent series, and
write $e_v$ for the order of $v-j$ or $1/v$ for $j=\infty$.
All nonzero integers are units. The function $e$ of
L-THREE-FIBER-METRIC vanishes on the tree, by the unbalanced
edge estimate and the exclusion of constant edges. At any
height-zero vertex the actual reduction is separable in
characteristic zero. The branch shapes and reduced lists
are exactly those of L-TAME-MARKS.

More explicitly the height of the projection $c_0$ of
$c$ is $e_v$. Evaluate the three forms at the moving $c$.
For every marked linear factor, its valuation at $c$
equals its valuation at the disk point $c_0$, since the
new ray contains no marks. Hence the valuation spread of
the three values equals $H(c_0)$. Dividing by the denominator
identifies it with $e_v$ and the label of greatest valuation
is $j$. By (3) of L-THREE-FIBER-METRIC and $e=0$, this
point is trivalent. In particular shape 1 is impossible
and $c_0$ is the unique positive vertex $V$. In shape 3
the bounded lengths are precisely $e_v/a$ and $e_v/b$
in the notation there.

## Identifying the two sides

Take the two loops about the other labels, staying away
from a disk about $j$ containing $v$. Their joint orbits
are the height-zero vertices, one in shape 2 and two in
shape 3. To verify this directly, take a local parameter
after any needed extra labeling. In the coordinate centered
and scaled at a height-zero vertex $X$ the maps converge
to the reduced map off the canceled factors. This follows
by convergence of Laurent expansions after the common
scaling of the forms. Such factors are only in the direction
of $V$, which in the reduced map is over $j$. Inverses on
the chosen loops therefore converge branch by branch by
local inversion on finitely many small disks. These give
a transitive set of size $n_X$ for the two loops, because
the reduced map is connected and branched only over the
three labels. If there are two vertices the two sets are
disjoint. Each stays away from the direction of the other
vertex in its own scaled coordinate, and the positive
length separating them means that these two compact
regions are disjoint for small nonzero parameters.
The reduced degrees sum to $d$, accounting for all sheets.

In shape 3 the loop enclosing $j,v$ has the two replacement
cycles of lengths $a,b$ in these orbits, besides the cycles
for the ordinary rays of label $j$. The latter persist
individually, by taking small disjoint disks about their
reduced marks, away from the canceled direction. The
transposition about $v$ must connect the two orbits to
give transitivity. It joins the two replacement cycles
to form the cycle of length $a+b$ over $j$. Thus the
cycle assignments to the two sides and to $V$ are read
from just the four permutations.
