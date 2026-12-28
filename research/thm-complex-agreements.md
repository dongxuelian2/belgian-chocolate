---
id: T-COMPLEX-AGREEMENTS
status: proved
statement: "If two different m-leaf trees within m⁻³ of optimal squared height tie at zero, then for all large m their rational difference has at most r−2 nonreal zeros outside the tube (1) after removal of one zero at each of ±iα. These zeros, counted with multiplicities, share that bound with all positive controller agreements and the exceptional root movements in T-OVERLAP-ZEROS."
requires: [L-OVERLAP-SHIFT, T-OVERLAP-ZEROS, L-OVERLAP-MEASURE, L-EXTERIOR-RATIO, T-CONTROLLER-GAP, L-TREE-GERMS, T-TREE]
---

# Rational coincidences away from a shrinking segment neighborhood

[Structure](main-structure.md) · [L-OVERLAP-SHIFT](lem-overlap-shift.md) · [T-OVERLAP-ZEROS](thm-overlap-zeros.md) · [L-OVERLAP-MEASURE](lem-overlap-measure.md)

[L-EXTERIOR-RATIO](lem-exterior-ratio.md) · [T-CONTROLLER-GAP](thm-controller-gap.md) · [L-TREE-GERMS](lem-tree-germs.md) · [T-TREE](thm-tree.md)

Take $P,Q$ as in the statement, with $h$ exclusive splits
each, $r$ ordinary runs and common height $\alpha$.
Fix $\eta>0$. For $t\in\mathbb C$ put
$d(t)=\operatorname{dist}(t,[-1,1])$. Use the tube
$$
 d(t)<\min\big\{m^{-59/108+\eta},
                      C (h\log m/m^2)^{1/3}\big\}             \tag{1}
$$
with a sufficiently large absolute $C$.
Count all nonreal zeros of
$$
                 \frac{f_P(t)-f_Q(t)}{t^2+\alpha^2}
$$
outside this tube with multiplicities. Their number can
replace $N$ on the left of
[(1) of T-OVERLAP-ZEROS](thm-overlap-zeros.md). In particular
a two-run tie, including a single exchange, allows no such
zeros. A real controller agreement uses some of the same
allowance, even if the corresponding real argument in the
segment coordinates is arbitrarily close to an endpoint.

## A disk of local injectivity

We first obtain a uniform estimate for a single tree
in this range. For $0<d=d(t)$ sufficiently small,
$$
                  |f''(t)/f'(t)|\ll d^{-2}\log(2/d).        \tag{2}
$$
On fixed compact subsets off the segment $tf(t)$ and
its reciprocal are bounded by
[L-EXTERIOR-RATIO](lem-exterior-ratio.md#bounds-for-a-single-map).
Here and below one can take subsequential limits on the
exterior. They have a simple zero at infinity with leading
coefficient bounded away from zero by the
[disk at infinity](thm-controller-gap.md#a-disk-at-infinity).
They have exactly one critical point, the limit of the
radial turns along a further subsequence. This follows
from compactness of the turns in $(1,\infty)$ by
L-TREE-GERMS and locally uniform convergence of the derivatives.
Away from the turn the derivatives cannot acquire zeros
by Hurwitz's theorem, and the simple zero stays simple
by counting on a small circle.

Use a disk of small fixed radius tangent to the segment
at the nearest point to $t$, centered in the direction
of $t$ from that point. It misses the turn and all three
fibers. At its center $f$ and $f'/f$ have moduli bounded
above and below by positive constants by the compactness
just proved. The [disk estimate of Ahlfors](../docs/REFERENCES.md#schottky-estimate)
for $f$ and $1/f$ gives $|\log |f(t)||\ll1/d$.
The gradient estimate for this harmonic logarithm on a
disk of radius $d/2$ gives $|f'/f|\ll d^{-2}$.

On the tangent disk reduced in radius by $d/2$, the
harmonic function $\log|f'/f|$ is bounded above by
$C_1\log(2/d)$. Subtract it from this upper bound and
use Harnack from the disk center to the disk of radius
$d/4$ about $t$. This bounds its absolute value there
by $O(d^{-1}\log(2/d))$. Its gradient at $t$ is
$O(d^{-2}\log(2/d))$, proving (2) by the logarithmic
derivative identity. Consequently $f$ is injective on
the disk of radius $c_1d^2/\log(2/d)$ at $t$ for a fixed
small $c_1>0$. Indeed integrate (2) so that $f'$ divided
by its central value has positive real part throughout,
then integrate on each line segment.

## Passing to the same inverse branch

Use $\Phi_P,\Phi_Q$ from the common domain and let $f_0$
denote its value map, so
$$
               f_P\circ\Phi_P=f_0=f_Q\circ\Phi_Q.
$$
First take a lower half-plane $t$ in the small collar
where (2) applies, outside (1). On the disk of one third
the preceding injectivity radius both inclusions differ
from the identity by less than one fourth of the disk radius.
In fact use (4) of L-OVERLAP-SHIFT with a smaller positive
exponent than $\eta$, or its bound $O(h/(m^2 d))$ with
$C$ large in (1). On this disk distances are comparable
to $d$, and $\log(2/d)=O(\log m)$. Reflection is valid
if the disk meets an exterior part of the real line.

By Rouché there is a preimage $z$ in this disk under
$\Phi_P$. It is in the lower half-plane by the reflection
and half-plane properties. Then $\Phi_Q(z)$ and
$t=\Phi_P(z)$ are inside the injectivity disk of $f_Q$.
Thus $f_P(t)=f_Q(t)$ implies $\Phi_P(z)=\Phi_Q(z)$.
The multiplicities agree by local inversion.

## Compact regions and the radial turn

We give the details outside the collar, where both charts
approach the identity except possibly near the turning
point. Take any sequence with $m\to\infty$, interchanging
the two trees so $P$ has the longer slit or the same one.
Pass to limits of their maps as above. By (1) of
L-OVERLAP-SHIFT and the representation of L-OVERLAP-MEASURE,
$\Phi_P$ converges to the identity locally uniformly on
the entire exterior, with reflection and in the coordinate
at infinity. Both inclusions converge to the identity
in the open lower half-plane. Hence the two limits of
the rational maps coincide and $f_0$ has that same limit
on the exterior. Write $c_*$ for its unique critical
point. The additional radial interval, if present,
converges to $c_*$ by the tip estimate in L-OVERLAP-SHIFT.
Here the source turn tends to $c_*$ also directly from
$f_0=f_P\circ\Phi_P$ and reflection at the source turn.
Consequently $\Phi_Q$ likewise converges to the identity
on exterior compact sets avoiding $c_*$.

For a sequence of lower half-plane coincidences tending
to an exterior point different from $c_*$, including
infinity, the same local inversion as above now applies
in a fixed disk in local coordinates. For a sequence
tending to $c_*$ take a fixed small disk about $c_*$
on which the second derivative of the limiting map has
strictly negative real part, by the simple real maximum.
The maps $f_Q$ are injective on its open lower half for
all large indices. In fact their derivatives have positive
imaginary part there by vertical integration from the
diameter. Use line segments again.

For these last coincidences take $z=\Phi_P^{-1}(t)$ near
$c_*$ as above. To see that $\Phi_Q(z)$ is in the chosen
disk, the limiting map differs from its central value
on the boundary of the disk by a fixed positive distance,
after decreasing the radius if needed. Thus on a smaller
fixed disk around $c_*$ the values of $f_0$ avoid all
values of $f_Q$ on the first boundary. At a fixed point
of the smaller lower half-disk the image by $\Phi_Q$
lies inside the first disk by convergence. It cannot
leave throughout the smaller lower half-disk by continuity
and the composition identity. This proves the claim and
gives the same agreement and multiplicity conclusion.

Subsequences therefore exclude all exceptions for large
$m$. Each lower half-plane zero counted comes from a
different zero of the inclusion difference with the same
multiplicity, and reflection gives the upper half-plane
count. At $\pm i\alpha$ the removed zeros correspond exactly
to the two forced zeros of T-OVERLAP-ZEROS. Apply that
theorem to finish.
