---
id: L-MESH-MARKS
status: proved
statement: "Under both mesh bounds of T-OPTIMAL-MESH at scale √m, the smallest consecutive gap between the ordered real marks of the balanced segment map is Θ(m^(−8/3)). For any segment interval of length r≤2 the total multiplicity of its marks is O(m(r^(1/4)+m^(−1/4))). In particular ∑ⱼ mⱼ log(2/|xᵢ−xⱼ|)=O(m) uniformly in i when j=i is omitted."
requires: [T-OPTIMAL-MESH, L-CROSSING-GAP, T-TWO-SPLIT-SIZE, L-SHIELD, T-TREE, T-TREE-FACTORS, D-BALANCE, L-SPLIT-UPPER]
---

# The smallest separation of the real marks

[Structure](main-structure.md) · [Fixed orders](main-fixed-order.md) · [T-OPTIMAL-MESH](thm-optimal-mesh.md) · [L-CROSSING-GAP](lem-crossing-gap.md) · [T-TWO-SPLIT-SIZE](thm-two-split-size.md) · [L-SHIELD](lem-shielding.md) · [T-TREE](thm-tree.md) · [T-TREE-FACTORS](thm-tree-factors.md) · [D-BALANCE](def-balance.md) · [L-SPLIT-UPPER](lem-split-upper.md)

Let $R=\sqrt m$. Suppose $W(q,r)=1/(qr(q+r)^2)$ is
$O(R^{-4})$ on leaves and $\gg R^{-4}$ on splits.
All constants can depend on these two bounds. Work in the
physical coordinate $\zeta$ of D-BALANCE. We call a leaf's
lower semicircle its arc. The Poisson density at the marked
pole in the segment plane is bounded above and below on
$[-1,1]$ by the uniform bounds on $\alpha$. Thus each
consecutive gap is comparable to the harmonic measure of
the corresponding arc in the physical domain. The slit tips
tend to the circular one as in T-TWO-SPLIT-SIZE.

## An incident chain

Call $G$ the Green function with pole at the disk center.
For any leaf of length $l$ and end distance $e$ with
$W\asymp R^{-4}$, its mass and the value of $G$ at
height $l$ above its midpoint are both $\gg l(e+l)$ by
[the patch estimate](lem-crossing-gap.md#mesh-bounds-and-a-partial-opening).
Since $l\gg R^{-2}$ this already suffices for the lower
gap bound on such leaves.

For any remaining leaf, go to the split creating it.
If it retains the smaller denominator, its weight is
comparable to that of its parent, which suffices again.
Otherwise it is the side cell cut off on an incident
chain at a vertex $v$ of denominator $q$. In one of the
two orientations the parent has denominators $q,qj$ and
the leaf has $qj,q(j+1)$, with $j\ge1$. Interchange left
and right throughout if needed. For bounded $j$ the same
weight comparison suffices. Take $j$ larger than a fixed
constant. Use $K$ for the final neighboring denominator
on this chain divided by $q$. Then
$$
 K\ge j+1,\qquad
 K\asymp (R/q)^{4/3},\qquad
 l=\frac1{q^2 K}
$$
where $l$ now denotes the length of the terminal leaf at
$v$. Indeed the terminal weight is comparable to that
of the preceding split and hence to $R^{-4}$, and $q\ge1$.
Also $qj\gg R$ by the side leaf bound.

In coordinates on the right of $v$ put
$$
              \zeta=v+\frac1{q^2\bar z},\qquad z=s+iy .
$$
This change of coordinate also preserves harmonicity.
The terminal arc is the vertical $s=K$, and the side
leaf in question has diameter $[j,j+1]$. Every other
side cell on this chain is contained in its own interval
of length one in the $z$ coordinate, with boundary arcs
no higher than $1/2$, regardless of subdivision. In
particular the rectangle
$$
             j/4<s<K,\qquad 1<y<2K                         \tag{1}
$$
lies inside the domain. Indeed the side intervals going
back from $j$ continue in steps of one down to a position
at most one, by successive subtraction of $q$. In the
physical plane (1) is over the lower portion of the strip,
within $4/(q^2 j)=O(1/R)$ of $v$, and does not reach
another side of the logarithmic chart. For a chain on
the left take the horizontally reflected coordinates.

The point above the terminal midpoint used in the patch
estimate is now $z=K(2/5+4i/5)$. Thus $G\gg l^2$ there.
Harnack's inequality on disks of radius comparable to
$K$ gives this same lower bound on the middle third of
the line $y=K$ in (1). In the rectangle below that line,
with bottom $y=1$, compare with the harmonic function with
zero data on the bottom and the two vertical sides and a
fixed smooth nonzero nonnegative bump on that middle third
at the top. At $z=j+1/2+2i$ its value is $\gg K^{-2}$.

Here is one justification of the last estimate. Rescale
the width to one. The heights range in a compact positive
interval, and one can use the same bump in this unit
coordinate. For top data supported away from the ends,
the value below half-height is bounded below by a constant
times $y'\min(s',1-s')$ in rescaled coordinates measured
from the bottom left. On the middle horizontal line this
follows by positivity and the strictly positive inward
derivatives at its ends. Uniformity follows by compactness,
using the uniformly convergent sine series there with its
first derivatives. Now compare below that line with a
multiple of $\sin(\pi s')\sinh(\pi y')$. Both distances
at the indicated point are $\gg 1/K$.

Consequently $G\gg l^2/K^2$ there. A patch of the unit
arc below has mass at least a constant times this lower
bound. For example compare in a fixed rectangle over the
middle half of $[j,j+1]$ with bottom on the semicircle and
top at height two. Harnack gives the bound on a fixed
middle subinterval of the top. The solution with that
lower boundary datum on this subinterval and zero elsewhere
has strictly positive inward derivative on the middle of
the arc. Integrate and use the Green formula for harmonic
measure. This gives a mass
$$
           \gg l^2/K^2=(qK)^{-4}\gg R^{-16/3}.              \tag{2}
$$

## A matching example in every row

Use the chain starting at zero, so $q=1$, $K\asymp R^{4/3}$.
Its last side cell $[K-1,K]$ in the inverted coordinate
is unsplit since its own weight is $O(K^{-4})=o(R^{-4})$.
Near the bottom of $s=K$, in the box
$K/2<s<K$, $0<y<K/2$, the smooth Green upper bound of
[L-SHIELD](lem-shielding.md#uniform-estimates-on-the-closed-arc)
gives $G\ll K^{-2}$ by the squared corner coordinate.
Here one may compare with the smooth domain at the same
slit tip. The actual Green function vanishes at the wall
and at all bottom arcs. Compare it with the solution on
the full box with data $C K^{-2}$ on the top and left,
zero on the right and bottom. This majorizes it also in
the presence of the bottom arcs. Within distance three
of the bottom right corner this gives $G\ll K^{-4}$.
Indeed after rescaling, the solution extends by odd
reflection across both sides there and vanishes to
second order.

To bound the whole side arc including its endpoints,
use a smooth nonnegative cutoff equal to one in the unit
disk around $K$ and supported in the disk of radius two.
Apply the Green formula on the side of the wall containing
the cell. Equivalently extend $G$ by zero across the bottom
and the wall in this neighborhood. Its distributional
Laplacian is the positive exit measure times the fixed
normalization constant. This follows also by Green's identity
with the cutoff, since the pole is outside the neighborhood.
Only this local branch of the domain is used. The integral
of $G$ against the cutoff Laplacian is $O(K^{-4})$. Thus
the upper bound matches (2). Since $R^{16/3}=m^{8/3}$ this
proves the gap assertion.

## Local counts including multiplicity

For any segment interval of length $r$ the physical interval
between its extreme marks has length
$$
                          L\ll\sqrt r+R^{-1}.                \tag{3}
$$
Indeed if this length exceeds a fixed multiple of $R^{-1}$,
use the [lower mass estimate](thm-two-split-size.md#two-positions-on-the-segment)
on the middle third, with end distance at least a constant
times the length. The intervening bottom then has harmonic
measure $\gg L^2$.

Increase $L$ to at least $1/R$, staying in $[0,1]$.
A vertex contributes one incidence for every triangle
involving it, up to three additional endpoint corrections
in total. Count all triangles with smaller parent denominator
$q\le hR$, where $h=L^{3/4}$. For any fixed $q$, there are
$O(q)$ possible vertices, and on either side the other
denominator increases in steps of $q$ to at most
$C R^{4/3}q^{-1/3}$ by the split lower bound. This gives
$O(R^2 h^{2/3})$ triangles on summing over $q$. All
remaining triangles have parent lengths at most $(hR)^{-2}$,
and their distinct mediants have denominators $O(Rh^{-1/3})$.
If a vertex of such a triangle belongs to our interval,
its mediant belongs to the interval enlarged at each end
by $(hR)^{-2}$. By the determinant bound there are at most
$$
                O(1+R^2 h^{-2/3}(L+(hR)^{-2}))
$$
such mediants. To avoid the enlargement term one can use
the following sharper count. Triangles whose mediants lie
in the interval already number $O(1+R^2 h^{-2/3}L)$.
For any other triangle meeting it, its split parent contains
one of the two interval ends. The parents containing a
given point strictly form a chain, and at each given
endpoint at most two such paths are needed if equality
is allowed. Among the remaining triangles each such path
has at most $O(h^{-4/3})$ steps, since the larger denominator
increases by at least $hR$ per step. Thus the total number
of incidences is
$$
  O(1+R^2 h^{2/3}+R^2 h^{-2/3}L+h^{-4/3})
                      =O(R^2\sqrt L).
$$
Use (3) to finish. Finally sum the counts at radii $2^{-j}$
about $x_i$, omitting $i$ and stopping after $O(\log m)$
terms by (2). This bounds the stated logarithmic sum by
$O(m)$ since $m^{-1/4}\log m=O(1)$.
