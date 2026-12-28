---
id: L-OVERLAP-SHIFT
status: proved
statement: "For two equal-height m-leaf contenders within m⁻³ of first place in squared height, (3) and (4) bound the two half-plane inclusions from the intersection. At distance at least m^(−59/108) from the segment in a fixed small collar their displacements are Oη(m^(−59/54+η)). At distance d in the collar the bound O(h/(m²d)) also holds with h exclusive splits per tree."
requires: [L-OVERLAP-MEASURE, L-RIVAL-WINDOWS, T-TWO-SPLIT-SIZE, T-OPTIMAL-MESH, L-SHIELD, L-TREE-GERMS, D-BALANCE]
---

# How far the two inclusions move the same point

[Structure](main-structure.md) · [L-OVERLAP-MEASURE](lem-overlap-measure.md) · [L-RIVAL-WINDOWS](lem-rival-windows.md) · [T-TWO-SPLIT-SIZE](thm-two-split-size.md) · [T-OPTIMAL-MESH](thm-optimal-mesh.md)

[L-SHIELD](lem-shielding.md) · [L-TREE-GERMS](lem-tree-germs.md) · [D-BALANCE](def-balance.md)

Use the notation of L-OVERLAP-MEASURE, with $I=P\cap Q$,
$\Omega_0=\Omega(I,\min(h_P,h_Q))$ and the same assumptions
on $P,Q$ as in the statement. Write $h$ for the number of
exclusive splits each, so there are $2h$ changes from $I$
to the union. The mesh bounds apply throughout this range.
Let $z_*$ be the center coordinate of $\Omega_0$ and
$z_0=-i\alpha$ the common center coordinate in the two
full domains.

## Total measure

All balanced tips here converge to the smooth tip by
[D-BALANCE](def-balance.md), using vanishing mesh and
the fixed-tip comparison as in
[T-TWO-SPLIT-SIZE](thm-two-split-size.md). Use also domains
with any intermediate tree and either of the two tips.
At fixed tip the change of each of the upper and bank
probabilities for one additional split is $O(m^{-2})$ by
[L-SHIELD](lem-shielding.md#the-smaller-child-enters-linearly),
since its $W$ is $O(m^{-2})$. Hence all these center
coordinates are within $O(h/m^2)$ of $z_0$. Indeed compare
to the full tree having that tip through the intersection.
The two ray probabilities $A,B$ give the coordinates
$x-iy$ by $2/y=\cot(\pi A)+\cot(\pi B)$ and
$1+x=y\cot(\pi A)$. These formulas have bounded derivatives
near the limiting pair.

Any radial change interval stays in a fixed compact part
of $(1,\infty)$ and shrinks to the vicinity of the radial
turn in its source chart. Here are details. The extra piece of
slit has length $\Delta\to0$. Its hit probability is
$O(\sqrt\Delta)$ already in the whole disk with the longer
slit. Indeed open by a disk automorphism taking the tip
to zero followed by a square root. The two pieces then lie
on diameter intervals of length $O(\sqrt\Delta)$ and the
pole stays in a compact part of the half-disk. The source
turn stays in a compact part of $(1,\infty)$ by the
bank estimates of L-TREE-GERMS, since the center tends to
the balanced limit. Thus the ray coordinates of the extra
piece stay uniformly close to the turn, by the Poisson
density near it.

By (3) of L-OVERLAP-MEASURE the positive measure for
each inclusion from $\Omega_0$ to one of the domains above
satisfies
$$
      \int\frac{d\mu(u)}{|u^2-1|}\ll h/m^2
                    \ll_\eta m^{-59/54+\eta}.                \tag{1}
$$
Use L-RIVAL-WINDOWS at length one. The estimate applies
also for inclusion between two of the intermediate domains,
with $h$ replaced by their split difference if the tip
stays fixed. This argument uses the fixed-tip change in
the two probabilities, in that case without comparing
to the full tree.

## Allocating the measure to individual leaves

For a changed leaf of $I$ let $J_i$ be its open arc in
the real segment of $\Omega_0$, let $x_i,\ell_i$ be its
midpoint and length in physical coordinates in $[0,1]$,
let $e_i=\min(x_i,1-x_i)$ and use its mass $n_i$ from
L-RIVAL-WINDOWS. We claim for each of the two inclusions
$$
                    \mu(J_i)\ll e_i^2 n_i/m^2 .              \tag{2}
$$
Consider the inclusion where $i$ changes and factor it
through the domain with the final tip and all final
changes except those in $i$. Write $\Phi=\Psi\circ\Theta$
in the three half-plane charts. On $J_i$ the map $\Theta$
is real and increasing with derivative at least $1/2$
by (2) of L-OVERLAP-MEASURE and (1) above. The interval
$\Theta(J_i)$ lies within $O(e_i^2)$ of the corresponding
segment end by the
[corner upper estimate](thm-two-split-size.md#two-positions-on-the-segment).
In detail the whole bottom from that end through the arc
lies within physical distance $O(e_i)$ of the corner.
The larger smooth domain bounds its hit probability by
$O(e_i^2)$ and the Poisson densities on the segment are
bounded below. This applies also to $J_i$ in the source
chart. Now
$$
 \int_{J_i}-\operatorname{Im}\Phi(u)\,du
     \le 2\int_{\Theta(J_i)}-\operatorname{Im}\Psi(w)\,dw.
$$
Apply the fixed-tip version of (1) on the last inclusion
with $n_i$ changes. On its interval $|w^2-1|\ll e_i^2$,
giving (2).

## Measure on an interval of the segment

Let $L_0=m^{-59/108}$. For every segment interval $B$ of
length $L\ge L_0$,
$$
              \mu(B)\ll_\eta L m^{-59/54+\eta}.             \tag{3}
$$
To prove it take the first and last changed leaf arcs
meeting $B$ in the source chart. The intervening portion
of the bottom including both arcs corresponds to a
physical interval of length $D$, and to a segment interval
of length at most $L+O(m^{-2/3})$. Indeed each individual
arc has harmonic measure $O(\ell_i)$ by the smooth chart,
and the mesh is $O(m^{-2/3})$ by T-OPTIMAL-MESH. Put
$e=\max e_i$ on this physical interval, allowing the
maximum over all its points. Then $e\ge D/2$, and
$$
                        e D\ll L .
$$
For $D\le L$ this is immediate. Otherwise the middle
part of the interval contains a subinterval of length
comparable to $D$ at distance comparable to $e$ from
the nearer end. Use the
[Green function patch](thm-two-split-size.md#two-positions-on-the-segment)
to get bottom mass $\gg eD$. For clarity, the same proof
applies below the length $m^{-1/2}$ used there. At height
a fixed small multiple of $D$ the shielding error relative
to the smooth Green function is
$O(m^{-2/3}/D)=o(1)$ by L-SHIELD and disjointness of the
bases. The patch of radius a smaller fixed multiple of
$D$ stays above all the disks. From it a hit on the bottom
over the interval has probability bounded below, by the
rectangle comparison there. The smooth Green function
on the patch is $\gg e D$ by the squared coordinates
(or the regular coordinates away from the ends).
These are precisely the lower estimate's requirements,
also at either fixed tip used here. This proves $eD\ll L$.

Sum (2) using L-RIVAL-WINDOWS on an interval enlarged to
length $\max(D,L_0)$ if necessary. The factor
$e^2\max(D,L_0)$ is $O(L)$, proving (3).

## Displacement near the segment

For $d=\operatorname{dist}(z,[-1,1])$ between zero and a
sufficiently small fixed constant, the two maps satisfy
$$
 |\Phi(z)-z|\ll\frac{h}{m^2 d},\qquad
 |\Phi(z)-z|\ll_\eta m^{-59/54+\eta}
                       \quad\text{if }d\ge L_0 .             \tag{4}
$$
The first bound follows at once from (1) and the radial
separation. For the second use
$|z^2-1|\ll |u^2-1|+|u-z|$ in the integral in
L-OVERLAP-MEASURE. The part with $|u-z|$ is covered by
(1), as is the separated radial portion. For the rest
integrate $|u-z|^{-1}$ against $\mu$ on the segment.
Dyadic distances from $d$ to a constant in (3) cost only
one logarithm, absorbed by decreasing the starting $\eta$.
Both estimates hold on either side by reflection and in
the exterior real portions of this collar.
