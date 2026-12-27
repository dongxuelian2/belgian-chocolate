---
id: L-FAREY-REFLECTION
status: proved
statement: "Let c≥3, 0<a<c and c divide a²−1. The reflection σ in |cζ−a|=1 pairs each Farey interval I⊂[0,1] on its exterior with an interior interval σI. Moving every single selection in these pairs to the exterior preserves trees and counts. If a/c is absent or terminal, any nontrivial such sorting strictly increases balanced height at every order."
requires: [D-BALANCE, T-TREE, L-FAN-POLARIZATION]
---

# A reflection for each integral circle

[Structure](main-structure.md) · [D-BALANCE](def-balance.md) · [T-TREE](thm-tree.md) · [L-FAN-POLARIZATION](lem-fan-polarization.md)

Work in the upper half-plane of the logarithmic coordinate
$\zeta$, before taking $-\exp(\pi i\zeta)$. Write
$$
 b=(a^2-1)/c,\qquad
 \sigma\zeta=\frac{a\bar\zeta-b}{c\bar\zeta-a},\qquad
 p=a/c,\quad u=(a-1)/c,\quad v=(a+1)/c.
$$
Thus $c\sigma\zeta-a=1/\overline{(c\zeta-a)}$. A split is
labeled by its parent interval, or equivalently by its
mediant. Call $I$ exterior when $I\subset[0,u]$ or
$I\subset[v,1]$. An interval here and below has positive
length. In each pair $I,\sigma I$ put the union of the two
selection indicators on $I$ and their intersection on
$\sigma I$. Keep the other splits unchanged. Write $P^+$
for the result on a tree $P$.

## Paired triangles

The matrix of $\sigma$ is integral of determinant $-1$.
It preserves Farey adjacency. A rational $x$ with primitive
column of denominator $d$ maps to one of denominator
$$
                       d\,|cx-a|.                         \tag{1}
$$
On either exterior interval the sign of $cx-a$ is constant,
so the rule commutes with addition of columns after fixing
the signs. In particular each paired split maps to the
paired mediant. The images of $0,1$ are $b/a,(a-b)/(c-a)$.
These are the parents of $p$.

For clarity, take the dual tree of the ideal Farey triangles,
rooted at $O$ with vertices $0,1,\infty$. Each of the three
branches grows by attaching the triangle across its exposed
edge. The branch under the edge $[0,1]$ is precisely the
binary tree of splits in [T-TREE](thm-tree.md#reflecting-the-lower-sides).
The other two are copies by permuting the vertices of $O$
with integral fractional linear maps. This constructs the
tessellation, since at depth $k$ below $[0,1]$ the maximum
base length is at most $1/(k+1)$ by addition of denominators.
The two triangles on a given edge are determined by addition
and subtraction of primitive columns. Thus $\sigma$ acts on
this tree, exchanging $O$ and the triangle $O'$ of $p$.

The path from $O$ to $O'$ reverses. An ancestor-closed set
with $O$ adjoined occupies an initial part of the path. Its
indicators are already sorted towards $O$. In fact the
reflection axis cuts the path at its middle. To see the
geometry, an open triangle meeting the axis is fixed, since
its image has overlapping interior. An open edge crossing
the axis is likewise fixed as an edge. If the axis itself
is an edge it separates two exchanged components. Otherwise
the fixed triangles form a connected subtree separating
the two sides. In either case the path goes from the
exterior side to the interior side through that separator.

Off the path, the parent direction towards $O$ is also
the direction towards $O'$, so reflection respects the
parent relation there. Exchanged branches can be sorted
by union and intersection. This preserves closure also
at their attachments, since the path is already sorted
and all fixed triangles keep their indicators. The two
branches at $O$ outside the binary tree have their images
beyond $O'$. Leave these two pairs of branches untouched.
If a selection occurs beyond $O'$, the entire path was
and remains present.

These are exactly the stated moves. Indeed a triangle
on the exterior side under $[0,1]$ which is off the path
has its base in one of the two exterior intervals. Its
base cannot span $p$, since then the split is an ancestor
of $p$. Nor can its vertices lie strictly on both sides
of the circle, since then it would meet the axis. The
converse follows from the half-disks on the exterior bases.
Consequently $P^+$ is a tree with the same number of
splits. Throughout the paired triangles its open domain
is the union on the exterior and the intersection on the
interior. This holds across the open seams too, by closure
under parents. On the path the same description holds
by the initial segment property.

## When the reflected domain fits

Suppose $p$ is absent or is a terminal split, meaning it
has no selected descendant other than itself. Fix any
radial tip $h$. The part of the old domain inside the
circle reflects into the **lower central triangle and
its binary branch**, since no occupied triangles lie
beyond $O'$. The same holds for the new one. On the two
vertical edges of that central triangle the reflected
interior payoffs have zero boundary data wherever they
reach the edges. Indeed their preimages are exposed
edges at $O'$ in the terminal case. In the absent case
the reflected domains stop no later than the base of $O$.

Use either upper or bank probability as the harmonic
payoff. Denote the old and new exterior functions by
$f,F$ and the reflected interior ones by $g,G$. The
exterior includes the rest of the physical disk domain,
in particular the pole at zero. Use zero extensions
through the lower boundaries, and set $g=G=0$ outside
the paired chart. On the exterior the new domain
contains the old domain and the reflection of the
old interior. In the paired chart the new reflected
interior is the intersection.

Apply the [folding argument](lem-fan-polarization.md#the-dirichlet-problem-in-the-rectangle).
Let $A$ be the supremum of $(\max(f,g)-F)_+$ and $B$
that of $(f+g-F-G)_+$. Along the axis the first deficit
is at most $B/2$. The maximum principle for $f-F$ on
the old exterior and for $g-F$ on the reflected old
interior gives $A\le B/2$. The reflected functions
vanish at the chart edges, so no exterior boundary data
are needed for $g-F$ there. On the common part the
second difference continues evenly and harmonically
through the axis. Its boundary values are at most $A$,
including at the chart edges where it reduces to $f-F$.
Elsewhere the same bound is immediate. Thus $B\le A$.
Finitely many exceptional boundary points do not affect
these comparisons for bounded functions, by logarithmic
barriers.

If the sorting moves a split, the exterior gains an
open piece across a formerly exposed arc. The old
exterior is connected to the pole, since in the lower
strip its bottom is just the higher of the old graph
and the circle. The strong maximum principle now gives
$F>f$ at the pole. This holds separately for each
payoff at the old tip. [Balance](def-balance.md#balance-and-comparison)
gives $s(P^+)>s(P)$.

If $p$ has descendants, the reflected region can cross
the vertical edges. The zero data in this proof are no
longer available.
