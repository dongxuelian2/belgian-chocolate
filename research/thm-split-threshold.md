---
id: T-SPLIT-THRESHOLD
status: proved
statement: "There is a positive continuous symmetric function S on [0,1] such that every m-leaf maximizer, and every tree within m⁻³ in squared height, selects splits uniformly below qr(q+r)²/(w(x)S(q/(q+r)))=(2m/B)² and omits those uniformly above, with relative uncertainty o(1). Here x is the mediant and B is the leading price coefficient. Every disagreement lies in this common band of o(m) splits. At rational ratios S is given by periodic switch prices."
requires: [L-ALIGNED-ROWS, L-PERIODIC-SPLITS, L-ARM-PRECISION, L-PRICE-TRANSFER, T-PRICE-DEFECT, T-LOCAL-ORDER, T-OPTIMAL-MESH, T-CONSTANT, L-RESPONSE, L-FAREY-SAMPLING]
---

# A common limiting threshold for every split

[Structure](main-structure.md) · [L-ALIGNED-ROWS](lem-aligned-rows.md) · [L-PERIODIC-SPLITS](lem-periodic-splits.md) · [L-ARM-PRECISION](lem-arm-precision.md) · [L-PRICE-TRANSFER](lem-price-transfer.md)

[T-PRICE-DEFECT](thm-price-defect.md) · [T-LOCAL-ORDER](thm-local-order.md) · [T-OPTIMAL-MESH](thm-optimal-mesh.md) · [T-CONSTANT](thm-leading-constant.md) · [L-RESPONSE](lem-boundary-response.md) · [L-FAREY-SAMPLING](lem-farey-sampling.md)

Write $B=\kappa\int_0^1\sqrt w$ as in T-CONSTANT. For a
possible split let $q,r$ be its left and right parent
denominators and $x$ its mediant. There is a continuous
function $S:[0,1]\to(0,\infty)$ with $S(t)=S(1-t)$.
Put
$$
      t=\frac{q}{q+r},\qquad
      D(q,r)=\frac{qr(q+r)^2}{w(x)S(t)} .
$$
For every $\epsilon>0$ and all sufficiently large $m$,
**every** $m$-leaf tree within $m^{-3}$ of the best squared
height obeys the following rules, simultaneously at all splits.
$$
\begin{array}{ll}
 D(q,r)<(1-\epsilon)(2m/B)^2 &\Longrightarrow\quad
                                      \text{selected},\\
 D(q,r)>(1+\epsilon)(2m/B)^2 &\Longrightarrow\quad
                                      \text{absent}.
\end{array}                                                    \tag{1}
$$
A split below an unselected ancestor is counted as absent.
In particular any two opposite changes between tied winners
have $D$ values with ratio $1+o(1)$, without a hypothesis on
their positions or on the number of other changes.

For coprime $a,b>0$, the [periodic switch](lem-periodic-splits.md)
determines the function by
$$
            S\left(\frac{a}{a+b}\right)=ab(a+b)^2 u(a,b)^4 .
                                                               \tag{2}
$$
Three values are
$$
     S(0)=\frac{\pi^2}{24},\qquad
     S(1/3)=\frac{9\log(4/3)}{\pi^2},\qquad
     S(1/2)=\frac{4\log 2}{\pi^2}.
$$
In particular the shape factor cannot be replaced by a
constant, even in the limit.

## A boundary between two closed sets

First work at scale $R\to\infty$ under the hypotheses of
L-ALIGNED-ROWS. Take as coordinates
$$
                   (t,\lambda),\qquad
               \lambda=\frac{qr(q+r)^2}{R^4 w(x)}.
$$
We use two sets of limit points, from selected and from
absent splits, in $[0,1]\times(0,\infty)$. Initially take
only exact minimizers of $J_G$. They have uniform mesh
bounds by [L-PRICE-TRANSFER](lem-price-transfer.md). The
two sets are relatively closed by diagonal selection. They
cover the strip. Indeed choose any sequence of coprime
positive $q,r$ with sum tending to infinity and ratio
$q/(q+r)$ tending to the desired $t$, for instance with
prime sum. Take the corresponding Farey edges and choose
$R$ at each edge to give the desired $\lambda$. This tends
to infinity by the bounds on $w$, and at least one status
occurs along a subsequence.

The mesh bounds give an absolute upper bound on $\lambda$
for a selected split and a positive lower bound for an
absent one. For the latter, use the covering leaf and
decrease of $W$ down the tree. At any fixed $0<t<1$ the
limit with coordinate $\lambda$ has
$$
 \frac{(q,r)}{R w(x)^{1/4}}\longrightarrow
     \left(\frac{\lambda}{t(1-t)}\right)^{1/4}(t,1-t).
$$
By L-ALIGNED-ROWS an absent limit cannot have a smaller
$\lambda$ than a selected limit. Thus the two closed
fibers are intervals meeting in exactly one point,
denoted by $S(t)$. Comparing with these same exact
sequences proves the same implications for **any**
sequence satisfying the mesh bounds and $J_G$ excess
$o(1)$. Reversing the local coordinates in the comparison
gives symmetry. Using $a,b$ instead of $t,1-t$ as the
limiting pair gives (2) by L-PERIODIC-SPLITS.

## The two ends of the range of ratios

Suppose $t\to0$ and $\lambda$ stays in a compact positive
range. Then $z=q/R\to0$ and $r/R\asymp z^{-1/3}$.
The left endpoint $v$ is present by the mesh bounds,
including when it is zero. The incident branch on its
right has final neighbor denominator $r_*$. By
[L-ARM-PRECISION](lem-arm-precision.md), on any of the
sequences in question,
$$
      \frac{R^2}{qr_*}=
       \left(\frac{24}{\pi^2 w(v)}\right)^{1/3}
                               z^{-2/3}(1+o(1)).
$$
Equivalently $qr_*^3/(R^4w(v))\to\pi^2/24$.
The marked split occurs exactly when $r<r_*$ on the
progression of neighbors. Since $q/r\to0$ and $x-v\to0$,
selection implies $\limsup\lambda\le\pi^2/24$ and absence
implies $\liminf\lambda\ge\pi^2/24$. At $t\to1$ use the
right endpoint. This also identifies the unique common
point of the two closed fibers at each end.

The graph of $S$ is now the intersection of the two closed
sets and lies in a compact positive range of ordinates.
This proves continuity on the closed interval. It also
proves uniformity of the threshold rule with $R^4$ on the
right of (1). A violating sequence has $\lambda$ bounded
above and away from zero by the mesh bounds and the fixed
relative discrepancy. A converging subsequence contradicts
the corresponding limit comparison.

## Prescribing the count

For the trees in (1) take a supporting price for $G_m$.
The [support scale and defect](thm-price-defect.md) give
$R^4\sim(2m/B)^2$ and $J_G$ excess $o(1)$, including the
additional $m^{-3}/\mu=O(m^{-1})$ for near winners.
The two mesh bounds hold throughout this family as in
[T-LOCAL-ORDER](thm-local-order.md). This proves (1).

For completeness the boundary band in (1), narrowed with
$m$ sufficiently slowly, contains $o(m)$ **potential**
splits in the entire tree. In fact the count of edges
with $D(q,r)\le R^4$, divided by $R^2$, tends to
$$
       \frac{3}{\pi^2}\int_0^1\sqrt{w(x)}\,dx
                       \int_0^1\sqrt{\frac{S(t)}{t(1-t)}}\,dt. \tag{3}
$$
To see this, on compact positive ranges of $(q/R,r/R)$
use [Farey sampling](lem-farey-sampling.md) with the base
point and density $6/\pi^2$. Finitely many open triangles
$\max(q,r)<hR<q+r$ cover any such compact range in scaled
coordinates. Use the cutoff $\lfloor hR\rfloor$ on each,
partitioning the range at their boundaries, and replace
the left endpoint by the mediant at a uniform $o(1)$ cost
in position. Write $(q/R,r/R)=(st,s(1-t))$. The area
element is $s\,ds\,dt$ and the upper radial boundary is
$s^4=w(x)S(t)/(t(1-t))$. It has measure zero by slicing.
For $q\le\eta R$ we need only $r\ll R^{4/3}q^{-1/3}$,
giving $O(\eta^{2/3}R^2)$ pairs, and similarly for small
$r$. Outside these two tails the possible pairs stay in
a compact positive range. This proves (3).

Applying this count on the two sides of (1) and letting
$\epsilon$ tend to zero gives the band assertion. Since
the actual number selected is $m-1$, it also gives
$$
                \kappa=\frac6{\pi^2}
                       \int_0^1\sqrt{\frac{S(t)}{t(1-t)}}\,dt .
$$
The boundary rule does not decide which splits in the
shrinking band to take. In particular a single exchange
in that band still requires a strict comparison.
