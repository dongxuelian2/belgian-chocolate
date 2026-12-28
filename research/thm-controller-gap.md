---
id: T-CONTROLLER-GAP
status: proved
statement: "Let two m-leaf trees be within m⁻³ of optimal squared height with h exclusive splits each and r ordinary sign runs. Form the positive oriented controllers y/x and their first r−1 Taylor coefficients at s=1. At equal height at least one of these coefficients differs by at least c^r h m⁻² (h^(1/6) m^(−7/6))^(r−1), with absolute c>0 for all large m. Without equal height include the difference of log heights in the comparison."
requires: [L-RUN-INVERSE, T-CONTROLLER-CROSSINGS, L-TURN-DISTORTION, L-PROJECTION-MOTION, L-SPLIT-UPPER, D-FIBERS, T-TREE-FACTORS]
---

# An inverse bound from the controller at one

[Structure](main-structure.md) · [L-RUN-INVERSE](lem-run-inverse.md) · [T-CONTROLLER-CROSSINGS](thm-controller-crossings.md) · [L-TURN-DISTORTION](lem-turn-distortion.md) · [L-PROJECTION-MOTION](lem-projection-motion.md) · [L-SPLIT-UPPER](lem-split-upper.md)

[D-FIBERS](def-three-fibers.md) · [T-TREE-FACTORS](thm-tree-factors.md)

Use the outputs $g=\log\alpha$, followed by the coefficients
of $h(z)=-f(1/z)/z$ at zero through degree $r-2$, in the
box of L-RUN-INVERSE. Here $h(z)$ is a function, whereas
the integer $h$ counts splits. The qualitative hypotheses
are verified in T-CONTROLLER-CROSSINGS. We give bounds
independent of $r$ on the analytic data needed to invert
the normalized derivative matrices.

## A disk at infinity

Use the inclusion of the two-leaf domain at the same tip
into the current domain. The
[two-leaf calculation](lem-turn-distortion.md#the-two-leaf-coordinate)
uses only this inclusion and both ray probabilities being
less than $1/2$, so applies to any number of partial cuts.
In particular
$$
 f(\Phi(t))=k_0\frac{(t-1)^2}{(t+1)^3},\quad
 1<k_0<27/2,\qquad
 \Phi(t)=t+\int_{[-1,1]}\frac{t^2-1}{t-b}\,d\nu(b).
$$
Here $\nu$ is positive by
[L-PROJECTION-MOTION](lem-projection-motion.md), and
$\Phi(x_0+i y_0)=i\alpha$ with $y_0\ge2$. Since
$(t^2-1)/(t-b)=t+b-(1-b^2)/(t-b)$, taking imaginary
parts gives $1+\|\nu\|\le\alpha/2$. This is uniformly
bounded by [the height bound](lem-split-upper.md#an-effective-range)
applied to the union. Thus $c=\Phi(5)$ is uniformly
bounded and $5\le c$.

The function $w\mapsto 1/\Phi(1/w)$ is analytic on a
uniform disk at zero, with bounded coefficients in absolute
value by $C^{j+1}$ in degree $j$, and linear coefficient
$1/(1+\|\nu\|)$ bounded below. Indeed $w\Phi(1/w)$ equals
$1+\|\nu\|+O(w)$ uniformly for $|w|\le 1/2$. The inverse
is analytic and bounded on another uniform disk. For
example compare the linear term with the quadratic error
on a sufficiently small circle and apply Rouché's theorem
after subtracting a small target value. It follows that
$h(z)$ is analytic and bounded on a fixed disk, with
$-h(0)=k_0(1+\|\nu\|)$ bounded below.

## The inverse columns

By [the exterior formula](thm-controller-crossings.md#exterior-data-in-the-segment-coordinate)
the normalized column at turn $k$ consists of 1 followed
by coefficients of
$$
                     A(z)+B(z)k/(1-zk).
$$
Both $A,B$ are analytic and bounded on a uniform disk,
by the displayed bounds and that formula, removing the
apparent singularity at zero. Also $B(0)=-h(0)c/(1+\alpha^2)$
is bounded below, so on a smaller disk $1/B$ has the same
uniform analytic bound. For $s$ initial rows, subtracting
the coefficients of $A$ times the first row and multiplying
the remaining truncated series by $1/B$ transforms the
columns to
$$
                          (1,k,\ldots,k^{s-1})^t .
$$
By Cauchy's inequality the maximum absolute row sum of
this transformation is at most $C^s$. Row $j$ of the
inverse Vandermonde consists of the coefficients of
$\prod_{b\ne j}(X-k_b)/(k_j-k_b)$, whose sum of absolute
values is bounded by $2^{s-1}\prod_{b\ne j}|k_j-k_b|^{-1}$.
This verifies (1) of L-RUN-INVERSE with an absolute
constant. Apply its conclusion (2).

## From exterior coefficients to control gains

Write $K(s)=y(s)/x(s)$, $s(z)=\sqrt{(1+z)/(1-z)}$ near
$z=0$. By D-FIBERS,
$$
 K(s(z))=-a(z,g)\frac{h(z)}{1+z h(z)},\qquad
 a(z,g)=\frac{s(z)^2-2\delta s(z)+1}{s(z)^2+1},
 \qquad h(z)=-\frac{K(s(z))}{a(z,g)+z K(s(z))}.
$$
All denominators are bounded away from zero on a uniform
small disk, using $1-\delta\gg1$ from the fixed upper
height bound. The function $a$ has bounded derivative
in $g$ there. Subtract the last expression for the two
trees. It is a sum of their $K(s(z))$ difference and
their $g$ difference, each multiplied by a uniformly
bounded analytic function on the disk. Through degree
$r-2$, composition with $s(z)$ uses only coefficients
of $K$ at one through that degree. The coefficient norms
of this linear comparison are at most $C^r$, by bounding
$(s(z)-1)^j$ on the circle and applying Cauchy's estimate.
Absorb this factor into the constant in L-RUN-INVERSE.
The conclusion compares ordinary Taylor coefficients, so
a derivative of order $j$ is divided by $j!$.
