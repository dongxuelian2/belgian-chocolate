---
id: L-EXTERIOR-RATIO
status: proved
statement: "For two incomparable trees with r ordinary sign runs, divide the analytic log of their exterior map quotient by E, the maximum difference of log heights and of the first r−1 exterior coefficients at infinity. Then E>0 and the quotient logarithm after division is bounded by (C/δ)^(Cr), where δ is the distance to the segment truncated at one. The bound is independent of both degrees."
requires: [L-BOX-INJECTION, L-GROUP-OPENINGS, T-CONTROLLER-CROSSINGS, T-CONTROLLER-GAP, L-TURN-DISTORTION, L-TREE-GERMS]
---

# Normalizing a map difference by its exterior coefficients

[Structure](main-structure.md) · [L-BOX-INJECTION](lem-box-injection.md) · [L-GROUP-OPENINGS](lem-group-openings.md) · [T-CONTROLLER-CROSSINGS](thm-controller-crossings.md) · [T-CONTROLLER-GAP](thm-controller-gap.md) · [L-TURN-DISTORTION](lem-turn-distortion.md) · [L-TREE-GERMS](lem-tree-germs.md)

Use the center zero and the box of ordered groups for two
incomparable trees $P,Q$ of any sizes. Use $r\ge2$ ordinary
sign runs and the notation of T-CONTROLLER-CROSSINGS,
$$
  g=\log\alpha,\qquad h(z)=-f(1/z)/z,\qquad
  F=(g,[z^0]h,\ldots,[z^{r-2}]h),\qquad
  E=\|F(P)-F(Q)\|_\infty .
$$
Then $0<E\le C^r$. In fact the initial minors for these
outputs were proved positive there, so apply L-BOX-INJECTION.
The upper estimate follows from the
[uniform disk at infinity](thm-controller-gap.md#a-disk-at-infinity).

For $t$ on the sphere off $[-1,1]$ take
$\delta(t)=\min(1,\operatorname{dist}(t,[-1,1]))$, equal
to one at infinity. The map $t f(t)$ is regular and
nonzero on this simply connected exterior, with positive
value at infinity. Use its real logarithm there to set
the branch. We claim that
$$
   H(t)=\frac{\log(t f_P(t))-\log(t f_Q(t))}{E},
        \qquad |H(t)|\le (C/\delta(t))^{Cr}.                 \tag{1}
$$
All constants in this node are absolute.

## Bounds for a single map

For full or partial openings on the box, on the same
exterior we have
$$
        |f'(t)/f(t)|\ll \delta(t)^{-C}
$$
at finite points, with $O(1/|t|)$ near infinity.
Also $t f(t)$ and its reciprocal are bounded on each
fixed compact subset, uniformly over the boxes.
The estimates at infinity follow from the same disk as
above and the positive lower bound on $-h(0)$ there.

Here are details of the extension towards the segment.
On a disk of radius $a$ where $f$ omits $0,1,\infty$,
at the middle one has
$$
   |f'/f|\le C a^{-1}(1+|\log |f||).                        \tag{2}
$$
For a direct proof write $d_b(z)$ for the chordal distance
from $z$ to $b$, normalized to have maximum one. Use
$$
 \rho(z)=\frac1{1+|z|^2}
       \prod_{b=0,1,\infty}\frac1{d_b(z)(10-\log d_b(z))}.
$$
Away from the three values,
$\Delta\log d_b=-2/(1+|z|^2)^2$. Thus
$\Delta\log\rho$ is at least
$$
 (1+|z|^2)^{-2}+
 \sum_b\frac{|\nabla\log d_b|^2}{(10-\log d_b)^2}
 \ \ge\ c_0\rho^2 .
$$
The last inequality follows near each puncture from its
own term, using $1/z$ at infinity, and elsewhere by
compactness. Compare $\rho(f)|f'|$ on a concentric disk
of radius $a'<a$ with $2a'/(\sqrt{c_0}((a')^2-|s|^2))$
in the centered coordinate $s$. At an interior maximum
of the ratio greater than one, the Laplacian of the log
ratio would be strictly positive. The ratio vanishes at
the rim and at critical points. Let $a'\uparrow a$ and
use the lower bound on $\rho$ given by its expression
near zero and infinity to obtain (2).

On the exterior $f$ takes the value one only at
$\pm i\alpha$, with $\alpha>3$ uniformly bounded above.
On any bounded annulus $2\le |t|\le C_1$ outside fixed
small disks around those two points, connect to a point
of the disk at infinity by paths of bounded length
staying a fixed distance from all three fibers. Integrate
(2) for $1+|\log |f||$ to get uniform bounds. Inside the
small disks use harmonicity of $\log |f|$ and the maximum
principle, then interior derivative bounds on smaller
disks. This proves the compact estimates there. For
$|t|\le2$ move out normally from the closest point of
the segment along the ray through $t$ until reaching
$|t|=2$. The distance to the segment increases at unit
speed. In (2) we can take $a$ a fixed small multiple of
the truncated distance, giving a cost $O(1+\log(1/\delta))$
for the change in $\log(1+|\log |f||)$. This proves the
claimed power bound and the remaining compact estimates.

## Interpolating a derivative on any subset of the turns

On an open grid piece divide each free derivative column by
its strictly positive $g$ derivative. The row for
$\log(t f(t))$ becomes
$$
                -\frac{f'(t)}{f(t)} V_k(t),
$$
with $V_k$ from [(1) of L-GROUP-OPENINGS](lem-group-openings.md#moving-several-ordered-groups-of-triangles).
As a function of the segment turn $k$ this is a constant
plus a simple fraction with possible pole at $t$.
The divided difference on $j+1$ points of $[-1,1]$
is bounded by $(C/\delta(t))^{C+j}$, including $j=0$.
Indeed on bounded sets use the explicit fraction and
the single-map bound. At $c$ the apparent pole is removed
by dividing $f'/f$ by $t-c$, with a uniform bound from
Cauchy's formula. Near infinity use the displayed
expansion of the columns in T-CONTROLLER-CROSSINGS,
divided by $h$. The bounds also follow directly by
differentiating $1/(t-k)$ and dividing by $j!$.

Fix any $s$ ordered free columns. Their normalized
first $s$ rows can be transformed to evaluations of
$1,k,\ldots,k^{s-1}$ by a row operation of norm at
most $C^s$, by the
[series division](thm-controller-gap.md#the-inverse-columns)
there. The Newton interpolation polynomial for the
additional row on these $s$ points has coefficient
one-norm at most $(C/\delta(t))^{Cr}$, since each
factor $k-k_i$ costs at most two. Thus on this subset
its row is a linear combination of the first $s$ rows
with at most this one-norm, enlarging $C$. Restoring
column factors makes no difference.

## A scalar estimate at arbitrary points of the box

For clarity let $W$ be any real component of the extra
output and let $B$ bound the preceding combination norm
on every subset. Then
$$
                  |W(P)-W(Q)|\le B E.
$$
Indeed for any real column $a$ of norm
$\|a\|_\infty<1/B$, the map $F-aW$ still has positive
initial minors. On each set of columns the new initial
determinant is the old one times $1-\ell a_{[s]}>0$,
where $\ell$ is the row of combination coefficients.
Other minors are bounded by a finite multiple of the
old initial determinant by expanding in the added row
and using the same combination. These are precisely
the hypotheses of L-BOX-INJECTION. If the estimate
failed, $a=(F(P)-F(Q))/(W(P)-W(Q))$ would contradict
injectivity. Apply this to the real and imaginary parts,
whose branches are continuous by the normalization and
L-GROUP-OPENINGS. This proves (1).
