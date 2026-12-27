---
id: L-SMALL-CIRCLES
status: proved
statement: "There is an absolute c₀ such that at every order each maximizing ordered tree is sorted for every reflection of L-FAREY-REFLECTION with c≥c₀."
requires: [L-FAREY-REFLECTION, T-OPTIMAL-MESH, T-FAN-ORDER, L-FAN-POLARIZATION, L-SHIELD, L-MIRROR-FIELDS, D-BALANCE, T-TREE]
---

# Sorting at all sufficiently small circles

[Structure](main-structure.md) · [L-FAREY-REFLECTION](lem-farey-reflection.md) · [T-OPTIMAL-MESH](thm-optimal-mesh.md) · [T-FAN-ORDER](thm-fan-order.md) · [L-FAN-POLARIZATION](lem-fan-polarization.md)

[D-BALANCE](def-balance.md) · [L-SHIELD](lem-shielding.md) · [L-MIRROR-FIELDS](lem-mirror-fields.md)

Suppose there are violations on maximizing trees $P$ with
$c\to\infty$. Use $p=a/c$, $u,v,\sigma,P^+$ from
L-FAREY-REFLECTION. Its exact comparison allows us to
assume $p$ is present. Hence $m\to\infty$. Write
$R=\sqrt m$ and use integer denominators $q,r$ in
$$
                 W(q,r)=1/(qr(q+r)^2).
$$
The mesh bounds give $W\ge c_1 R^{-4}$ on splits and
$W\le C_1 R^{-4}$ on leaves, hence also on every absent
split by descent. All constants in the proof are uniform
along the sequence, unless a parameter is explicitly fixed.

## Circles at the two global ends

If $a=1$, change to $z=1/\bar\zeta$. The involution is
vertical reflection $z\mapsto c-\bar z$. The side trees
on the branch retaining zero occupy unit intervals
$[j,j+1]$ with original denominators $j,j+1$, $j\ge1$.
An exterior split lies in such a cell, possibly in the
exterior half of a central cell. Indeed the only other
split intervals are incident to zero, hence not exterior.
The opposite cell has index $j'=c-1-j$.

For $j<j'$ and $j$ large use [T-FAN-ORDER](thm-fan-order.md).
The presence of a split in the later cell ensures both
cells occur. For bounded $j$ the ratio of corresponding
denominators tends uniformly to infinity, by their
nonnegative column combinations, so the mesh bounds
forbid a violation. If $j=j'$ the same
[polarization](thm-fan-order.md#the-coordinate-and-the-reflected-change)
sorts the central cell itself. More explicitly, apply that
proof to $j-1,j+1$, whose axis is still $c/2$. A nonempty
central cell has $j=O(R)$ by the split bound, so both
neighbors occur since the terminal denominator is
$\asymp R^{4/3}$ by the mesh bounds. The proof sorts
all paired cells in its rectangle, including the two
parts of a cell centered on its axis. Any violation
there gives strict gain. The other global end,
$c-a=1$, uses $z=1/(1-\zeta)$ and the same argument on
the branch retaining one.

## The annulus of possible changes

Now $a,c-a>1$. Each of their squares is one modulo $c$,
so $d=\min(a,c-a)\ge\sqrt{c+1}$. At $p$ the two parents
have denominators $a,c-a$. Consequently
$$
 c^{7/2}\ll a(c-a)c^2\ll R^4,\qquad
 c\ll R^{8/7},\qquad c R^{-4/3}=o(1).                    \tag{1}
$$
Use $z=c\zeta-a$. In this coordinate $\sigma z=1/\bar z$.
An exterior interval added by sorting had been absent.
If its two endpoint moduli are $t_1,t_2\ge1$, its
reflected split was present and has weight
$$
 W(t_1q,t_2r)\le W(q,r)/\max(t_1,t_2).
$$
Thus both moduli are bounded by an absolute constant
$K_0$. All changes take place in
$K_0^{-1}\le |z|\le K_0$, including the arcs and
triangles because the relevant half-disks are over
intervals on one ray. The new row still has the two
mesh bounds. Added splits have weight at least that of
their partners. A newly exposed leaf is a deleted split
whose exterior partner was absent, so its weight is at
most $C_1 R^{-4}$.

Fix a sufficiently large constant $K>4K_0+10$.
The closed annulus $1/(3K)\le |z|\le3K$ in the upper
half-plane lies over an interior part of the bottom.
The distance of its center from either end in these
units is at least $d\to\infty$. All bottom diameters in
these units are $O(cR^{-4/3})=o(1)$ by (1). The paired
domain description in L-FAREY-REFLECTION holds in this
annulus. Indeed the unpaired disk over the parents of
$p$ has endpoints $-1/a,1/(c-a)$ in this coordinate,
and the outer root edge is far above it. In particular
throughout $K/2<|z|<2K$ the original exterior domain
contains the reflection of the original interior, and
the same holds for the new row. Neither graph changes
in these bands.

## Comparing the fields at the free edges

Keep the old balanced tip $h$. Use either old harmonic
measure or the new positive Green function with pole
zero in the physical disk. Denote this field, expressed
in $z$, by $U$. Let $A>0$ be the inward derivative at
$p$ of the corresponding smooth field at this tip,
in the original $\zeta$ coordinate, divided by $c$.
Uniformly in the indicated annulus, for
$y=\operatorname{Im} z\ge cR^{-4/3}\log R$,
$$
                         U(z)=(1+o(1))A y .                \tag{2}
$$
At every lower height there is the upper bound
$U\le(1+o(1))Ay$ with zero extension. For the smooth
field this follows by the positive harmonic expansion
in a half-disk of radius comparable to $d$ in the new
units, as in the [interior estimate](thm-fan-order.md#three-fields-above-the-row).
The old tips tend to circular balance by
[D-BALANCE](def-balance.md#balance-and-comparison) and
the mesh bound. For the fractional loss at height $y$
sum the [single obstacle estimates](lem-shielding.md#one-obstacle)
as in T-FAN-ORDER, which includes each individual label.
The sum is $O(cR^{-4/3}/y)$ since one power of each
diameter is bounded by the maximum and the other is
integrated over disjoint bases against the reciprocal
squared distance. The upper bound uses domain inclusion.

In particular, on $|z|=K$ at heights
$y\ge Y=1/\log^2 R$, the exterior field strictly exceeds
the reflected field, since the latter is bounded above by
$(1+o(1))A y/K^2$. We also need the weak inequality all
the way to the bottom. Here are the details near $K$
on the real axis. Near $-K$ use the opposite horizontal
orientation.

On $|\operatorname{Re}z-K|\le K/8$, $0<y\le Y$, put
$f=U(z)/A$, $g=K^2U(1/\bar z)/A$. By (2), $f\ge Y/2$
and $Y/2\le g\le 2Y$ on top, and $g\le 2y$ everywhere
for large $R$. On the reflected interior domain the
function $W=g/4-f$ is harmonic and nonpositive at top
and bottom. The two side barriers
$$
            2Y e^{-\pi l/(2Y)}\sin(\pi y/(2Y))
$$
with $l$ the distances to the sides give $W\le R^{-5}y$
on the middle three quarters for large $R$.

Apply the [vertical line comparison](lem-mirror-fields.md#reaching-the-bottom)
there. For precision, the reflected graph consists of
semicircles of diameters $O_K(cR^{-4/3})=o(Y)$ and at least
$R^{-O(1)}$ since the original denominators are
$O(R^{4/3})$ and the change of scale here is bounded
in terms of $K$ after multiplying by $c$. Choose a line
in each side band $K/24<|\operatorname{Re}z-K|<K/12$
through the center of a disk of radius $h_1$ with all
graph heights within horizontal distance $Y$ at most
$2h_1$. Starting in the middle of the band, a failure
moves the center by $O(Y)$ and more than doubles the
radius. At most $O(\log R)$ moves are needed.
On each line
$$
                 g\gg y-h_1,\qquad W\ll R^{-5}(y-h_1)
                    \qquad (h_1<y\le Y).
$$
The first bound is the rectangle comparison above $2h_1$
followed by the tangent-disk estimate in L-MIRROR-FIELDS.
For the second, below $3h_1/2$ use the logarithmic barrier
on the annulus of radii $h_1,2h_1$ about that disk.
Thus $g/8-f\le0$ on the two lines and by the maximum
principle between them. As $K^2>8$ this proves
$U(z)\ge U(1/\bar z)$ along the rest of the circular
edge, including points outside the reflected domain.

## Applying polarization

Use $\log z=X+i\theta$, $0<\theta<\pi$, inside
$|\log|z||<\log K$. Reflection interchanges $X,-X$
and fixes $\theta$. Near each of the two real rays the
lower arcs give a continuous graph in $X$. Indeed an arc
of base $0<l<r$ satisfies
$\cos\theta=(|z|^2+lr)/(|z|(l+r))$, with the analogous
formula from the negative ray. The region between the
two graphs is connected since they stay near opposite
edges. Both graphs have zero data. Choose $K$ away
from the finitely many cut endpoints and tangencies,
or vary it slightly within the same fixed compact range.

The [rectangle comparison](lem-fan-polarization.md) applies
also with two zero graphs and only the two vertical edges
free. In its proof the two maximum principles use zero
data on either graph. The strictly gained open piece
gives a positive inward derivative of the difference on
the open exterior free edge. In the Green integral pair
this edge with the interior one, using strict ordering
near $\theta=\pi/2$. The same transverse cut argument
applies at all four ends. Hence if there was any change,
both old probabilities strictly increase at the fixed
tip. Rebalancing and the [tree formula](thm-tree.md)
contradict optimality. This rules out the proposed
sequence, proving the absolute cutoff assertion.
