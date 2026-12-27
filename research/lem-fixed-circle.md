---
id: L-FIXED-CIRCLE
status: proved
statement: "For each fixed reflection σ of L-FAREY-REFLECTION and all sufficiently large m, every m-leaf tree within m⁻³ of the best squared height is sorted for σ. Any nontrivial sorting on such a tree would gain at least a constant times m^(−5/2) per moved split in squared height."
requires: [L-FAREY-REFLECTION, L-MIDPOINT-SLOPE, L-RESPONSE, T-ONE-STEP, L-ARM-PRECISION, T-INCIDENT-ORDER, L-MIRROR-FIELDS, L-FAN-MATCH, T-FAN-ORDER, L-FAN-SHIFT, L-SHIELD, L-HIT-CONTRACTION, L-PRICE-TRANSFER, T-TWO-SPLIT-SIZE, T-MIRROR-ORDER]
---

# Sorting at one fixed circle

[Structure](main-structure.md) · [L-FAREY-REFLECTION](lem-farey-reflection.md) · [L-MIDPOINT-SLOPE](lem-midpoint-slope.md) · [L-RESPONSE](lem-boundary-response.md) · [T-MIRROR-ORDER](thm-mirror-order.md)

[T-ONE-STEP](thm-one-step.md) · [T-FAN-ORDER](thm-fan-order.md) · [L-FAN-SHIFT](lem-fan-shift.md) · [L-SHIELD](lem-shielding.md) · [L-HIT-CONTRACTION](lem-hit-contraction.md) · [T-TWO-SPLIT-SIZE](thm-two-split-size.md)

Use $a,c,u,v,\sigma$ from L-FAREY-REFLECTION. All constants
may depend on this reflection. The argument compares the
product of two fields. The individual factors need not
favor the same side, in particular at a global endpoint.

## The bias in the product

Take one exterior interval $J=[0,u]$ or $[v,1]$ of
positive length and let $e$ be its endpoint fixed by
$\sigma$. Thus $e$ is interior to $(0,1)$. For $x\in J$
write $t=|cx-a|\in[1,c-1]$ and $D=|x-e|$. We claim
$$
              \frac{t^4 w(x)}{w(\sigma x)}\ge1+\gamma D       \tag{1}
$$
with $\gamma>0$, where $w$ is the smooth response density.
Indeed the table in [L-MIDPOINT-SLOPE](lem-midpoint-slope.md#absolute-bounds)
gives $(\log w)'\le5.48$. Since the sum of this derivative
at $x$ and $1-x$ exceeds $0.03$, its absolute value is at
most $5.48$. For $t>1$,
$$
 |x-\sigma x|=(t-t^{-1})/c,\qquad
 \frac{4c\log t}{t-t^{-1}}\ge
 \frac{4(c-1)\log(c-1)}{c-2}\ge 8\log 2>5.48 .
$$
For the first bound use the decrease of $s/\sinh s$ at
$s=\log t>0$, and for the second the increase of
$z\log z/(z-1)$ for $z>1$. Now $|x-\sigma x|\ge D$.
This proves (1), with equality at $e$.

## Which leaves can move?

Let $P$ satisfy the hypothesis. Use the scale
$R\asymp\sqrt m$ at a supporting price $\mu$ as in
[T-ONE-STEP](thm-one-step.md#fixed-count-winners). Thus $P$
has the two mesh bounds and $o(1)$ excess in $J_G$.
Fix a finite Farey subdivision of each $J$ and use its
reflection for $\sigma J$. Together with the edge joining
$\sigma0$ to $\sigma1$ these form a base partition. For
example first include all their endpoints and use the
resulting subintervals on the exterior, reflecting those
subintervals back in place of the old interior ones. All
base vertices occur in $P$ for large $R$. Indeed their
ancestor paths are fixed, and no fixed interval can stay
unsplit by the leaf bound. All further sorting is within
paired subtrees of this base.

For each exterior leaf $I$ of $P$ whose image splits in
$P$, record that leaf and **all** the $n_I$ splits inside
its image. We first show that the midpoint $x$ of any
recorded leaf satisfies
$$
              s=\operatorname{dist}(x,\partial J)\gg 1/R.     \tag{2}
$$
At the fixed endpoint $e$ of denominator $q$, a neighbor
of denominator $r$ on the exterior has reflected denominator
$r+c/q$, by (1) of L-FAREY-REFLECTION and the Farey
determinant. If this exterior leaf were recorded, the
interior terminal neighbor would have denominator at least
$r+c/q+q$, contradicting [T-INCIDENT-ORDER](thm-incident-order.md)
even in the case $q=2$.

At the other endpoint $b_0\in\{0,1\}$ of $J$, write
$t_0=|cb_0-a|>1$. Its image has denominator $t_0$.
An exterior neighbor of denominator $r$ maps to one of
denominator $t_0 r-c$. The terminal neighbor denominator
at a fixed vertex $z$ of denominator $q$, divided by $q$,
is
$$
             (\pi^2 w(z)/24)^{1/3}(R/q)^{4/3}
                       +O(R^{2/3})                         \tag{3}
$$
by [L-ARM-PRECISION](lem-arm-precision.md). This holds
also at the global end. By (1) the leading coefficient
at $b_0$ is strictly larger than the one at $\sigma b_0$.
Thus no leaf incident to $b_0$ is recorded.

For other leaves near either endpoint, the side cell
cut off from its incident progression and containing
$I$ must split in the reflected tree, allowing $I$
itself to be the cell. Its denominators differ by the
fixed endpoint denominator, and are both $O(R)$ by
the split bound since the reflection changes them by
bounded factors. The determinant rule gives (2) as in
[T-MIRROR-ORDER](thm-mirror-order.md#the-places-where-we-compare-a-full-change).

## A local comparison at a fixed point

Take the two rows obtained by putting the intersection,
respectively union, in **both** members of every pair of
subtrees. Denote them by $I_0,I_1$. They retain the
mesh bounds with modified constants by (1) of
L-FAREY-REFLECTION. Every intermediate row has those
bounds too. In particular the maximum diameter of a
bottom disk is $M=O(R^{-4/3})$. Use either the Green
function or the weighted harmonic payoff of L-RESPONSE
at the *fixed smooth tip*.

Use the conformal coordinate
$$
             z=\frac{\zeta-e}{1+\beta(\zeta-e)/2},
                   \qquad \beta=c/(ce-a).
$$
Indeed $\sigma\zeta-e=-(\bar\zeta-e)/(1+\beta(\bar\zeta-e))$,
so $\sigma$ becomes $z\mapsto-\bar z$. This chart and its
inverse have bounded derivatives bounded away from zero in
a collar of $J\cup\sigma J$. In this coordinate the bottom
still consists of semicircles. Choose the horizontal sign
so the exterior is positive, writing $X$ for the coordinate
of $x$ and $y$ for height. Write $a_0(X)$ for the smooth
inward derivative in the new coordinate, for the field in
use.

Here is the needed version of [L-MIRROR-FIELDS](lem-mirror-fields.md).
Suppose the domain of a row $A$ contains that of a
reflected row $B$ locally throughout the paired intervals,
where $I_0\subseteq A,B\subseteq I_1$. For each $\epsilon>0$,
on the recorded arc in the exterior coordinate we have
$$
       \frac{U_A(Z,y)}{a_0(X)}
          \ge (1-\epsilon D)\frac{U_B(-Z,y)}{a_0(-X)} .      \tag{4}
$$
This includes inward derivatives at a common arc. We
give the details that allow a general circle in place of
the middle line.

Take a band $|Z-X|\le\kappa s$ with small fixed $\kappa$,
and $Y=s/\log^2 R$. The relative loss of each field from
the smooth one on top is $O(M/Y)=o(1)$ by the
[one-obstacle estimate](lem-shielding.md#one-obstacle),
using the bounded coordinate changes. When $D$ is bounded
below, smooth expansion at the bottom gives (4) with
$\epsilon/2$ throughout the top for small enough $\kappa$.
Indeed the distance to the endpoints of the physical
bottom is $\gg s$ in both charts. Odd reflection and the
positive half-disk Poisson kernel give relative height
error $O((Y/s)^2)$ in the linear term and relative slope
variation $O(\kappa)$. These bounds apply also when
one band approaches a global end.

When $D$ is small we need an error $o(D)$ before varying
the slope across the band. First, on top at either
position,
$$
      0\le (U_A-U_{I_0})/U_{\rm smooth}=o(1/R).             \tag{5}
$$
For this estimate we can use the full difference between
$I_0$ and $I_1$. At $e$ the two reflected incident grids
match up to a fixed translation $c/q^2$ in the outward
coordinates $1/(q^2|\zeta-e|)$ on the real line. By (3)
there are $O(R^{2/3})$ incident changes. For large dyadic
$K$, between inverted positions $K$ and $2K$ there are
$O(R^2 K^{-3/2})$ side changes and they can occur only
for $K\ll R$. Indeed [L-FAN-MATCH](lem-fan-match.md)
compares these two wings of $P$ with $\Delta=0$. To
adjust its alignment by a bounded integer, successive
side trees in one wing can instead be compared by
the same lemma with shift one and $\Delta=0$.
The estimates add over a bounded number of shifts. In
these outward coordinates reflection between opposite
wings preserves the orientation of the side trees.

The [shortening estimate](lem-fan-shift.md#comparing-the-two-fields-at-a-small-height)
used in L-MIRROR-FIELDS bounds the fraction for a changed
leaf with $n$ splits and distance $d$ from the test
point by $O(n/(R^4 d^2))$. Indeed $d\gg Y\gg M$, the
two mesh bounds hold and the chart is regular here.
For the incident contribution take $d\gg Y$. For a
side cell use $d\gg1/(K\log^2 R)$ by horizontal
separation or height. The total, including $O(R^2)$
changes a fixed distance away, is
$$
 O\left(\frac{R^{2/3}}{R^4Y^2}
      +R^{-2}\log^4 R\sum_{K\ll R}^{\rm dyadic}\sqrt K
      +R^{-2}\right)=o(1/R)
$$
by (2). This proves (5) and the same assertion for $B$.

Next $V=U_{\rm smooth}-U_{I_0}$ is $O(M)$ in a fixed
small rectangle above the fixed point, on the domain side.
Use the smooth $O(M)$ bound on nearby obstacles and
sum the one-obstacle bounds on the distant ones. The
bottom graph of $I_0$ in this rectangle is symmetric,
so $|V(Z,y)-V(-Z,y)|\ll M Z$ for $Z>0$. On the graph
this follows from the smooth expansion, on the center
line from equality, on a fixed side from the $O(M)$
bound and on a fixed top by the interior gradient
estimate. Compare both signs with a multiple of $M Z$.
Dividing at height $Y$ costs $O(MD/Y)=o(D)$. Since
the smooth ratio is $1+O(D)$ and $V/U_{\rm smooth}=o(1)$,
subtracting the two losses changes that ratio by $o(D)$.
Together with (5), $D\gg1/R$, and slope variation
$O(\kappa D)$ this gives the top inequality with
$\epsilon/2$ here too.

Finally use [the bottom argument of L-MIRROR-FIELDS](lem-mirror-fields.md#reaching-the-bottom)
on these normalized functions. Its hypotheses are
unchanged. The reflected domain is included, the side
bounds are $O(y)$, the two top values are comparable
to $Y$, and the diameters lie between $R^{-O(1)}$ and
$O(M)$. Thus the side barriers cost at most $R^{-5}y$
on a narrower band. The two lines through locally large
disks absorb this error in $\epsilon D/2$, giving (4)
down to the bottom. The entire recorded arc fits inside
the narrower band since $M=o(s)$. Divide by distance
to a common open arc to get the derivative assertion.

## The two refinements

Take $C$ obtained from $P$ by removing precisely the
recorded interior splits. Compare $C\to P^+$ on the
exterior with $C\to P$ on the interior. The required
inclusion holds before and after on the paired intervals.
All three rows are between $I_0$ and $I_1$.

Apply (4) to the inward Green derivatives before the
change and the weighted payoffs after it. In the
[first-hit integral](lem-hit-contraction.md#multiplying-the-two-factors)
the normal derivative times arclength is invariant.
The product of the two smooth slopes in the original
coordinate is $2w$ by [L-RESPONSE](lem-boundary-response.md#the-density).
In the new chart the exterior-to-interior ratio of
products therefore acquires the factor
$|\sigma'(x)|^{-2}=t^4$, using the absolute derivative
on the line. By (1), for small enough $\epsilon$ the
exterior integrand dominates the interior one by a
factor at least $1+\gamma D/2$.

In units $F=R^4D_{\rm loss}$ of [L-PRICE-TRANSFER](lem-price-transfer.md)
the interior gain on each recorded arc is $\gg n_I$.
Indeed its gain is at least that for refining this
leaf alone by monotonicity of the payoff after opening.
Apply the [full step bound](thm-two-split-size.md#integrating-the-derivative)
and L-PRICE-TRANSFER to each step between the two
mesh-bounded rows. Hence $F(P)-F(P^+)\gg R^{-1}\sum_I n_I$
by (2) if any leaf is recorded. The transfer to squared
height through $C$ costs $O(R^{-2}\sum_I n_I)$ in these
same scaled units. Since $\mu\asymp R^{-4}$, this gives
the claimed gain, larger than the allowed $m^{-3}$ loss.
The sort preserves count, which proves the assertion.
