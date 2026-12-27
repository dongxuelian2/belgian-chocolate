---
id: T-GLOBAL-CROSSING
status: proved
statement: "If two distinct ordered m-leaf trees Q≤P as in T-PREFIX-CROSSING both maximize at x₀∈(−1,1), the difference F=Y_P−Y_Q has that single zero in (−1,1), with F(x)/(x−x₀) comparable to F′(x₀)>0. For 0<β<59/255 and large m any two such ordered trees within m^(−7/2+β) of the best squared height at zero have exactly one crossing in (−1,1), with slope difference ≫ᵦ |P∖Q| m^(−7/2+β) in split counts."
requires: [T-PREFIX-CROSSING, T-CYCLIC-MARKS, T-ONE-CROSSING, L-CROSSING-GAP, T-CENTER-UNIFORM, L-CENTER-KERNEL, L-RIVAL-DISTANCE]
---

# A global crossing test for interlaced ordered trees

[Structure](main-structure.md) · [T-PREFIX-CROSSING](thm-prefix-crossing.md) · [T-CYCLIC-MARKS](thm-cyclic-marks.md) · [T-ONE-CROSSING](thm-one-crossing.md) · [L-CROSSING-GAP](lem-crossing-gap.md) · [T-CENTER-UNIFORM](thm-center-uniform.md) · [L-CENTER-KERNEL](lem-center-kernel.md) · [L-RIVAL-DISTANCE](lem-rival-distance.md)

Sort the splits by mediant. Assume every entry for $Q$ is at
most the corresponding entry for $P$, and $P\ne Q$. Put
$F(x)=Y_P(x)-Y_Q(x)$, with $-1<x<1$. We use one path of
partial attachments, chosen at a reference center $x_0$.
At another center test the same cut values along that path.
The path need not be a level curve at the new center.

## A ratio of two marginal gains

Fix a state with two open cuts. Write $a,b$ for their
attachment parameters, $l,k$ for the corresponding turns
with $k<l$, and $c$ for the radial turn. Thus $b$ opens
on the right. All three quantities $x,a,b$ are local
coordinates by the [cut calculation](thm-one-crossing.md#a-path-at-a-common-height).
At fixed cuts the height $y=Y(x,a,b)$ satisfies
$$
 Y_x=H(x,y,c)=
 \frac{y(x^2+y^2+1-2cx)}
 {(c-x)(1-x^2)+(c+x)y^2}.
$$
We claim, uniformly on the entire interval,
$$
 \partial_x\log\frac{Y_b}{Y_a}\asymp l-k,\qquad
                 |\partial_x\log Y_a|\ll1.                  \tag{1}
$$
In fact the common $H_y$ cancels on subtraction, giving
$$
       \partial_x\log\frac{Y_b}{Y_a}
           = H_c\left(\frac{c_b}{Y_b}-\frac{c_a}{Y_a}\right).
$$
By [T-ONE-CROSSING](thm-one-crossing.md#varying-the-center)
and the [uniform bounds](lem-center-kernel.md#uniform-bounds-at-the-radial-turn),
$-H_c\asymp1$ and $|H_y|\ll1$. The parenthesis is the
velocity of $c$ when $b$ contributes one unit of height
and $a$ contributes minus one. The inverse velocity in that
direction is
$$
 \frac{(l-k)B_*}{y|Z^2-1|^2}
     \frac{(t^2-1)((t-x)^2+y^2)}
          {(t-c)(t-k)(t-l)},\qquad
 Z=x+iy,\quad B_*=(c-x)(1-x^2)+(c+x)y^2 ,
$$
by the [residue comparison](lem-crossing-gap.md#integrating-the-turn-inequality).
Its residue at $c$ is comparable to $l-k$. By the
[turn inequality](thm-one-crossing.md#the-transport-of-the-radial-turn)
the velocity of $c$ divided by this residue is negative,
bounded and bounded away from zero. This proves the first
comparison. For the second, the
[single-opening formula](lem-crossing-gap.md#uniform-comparison-as-the-center-varies)
gives $|c_a/Y_a|\ll1$, since the parameters there remain
uniformly bounded, $B_*\gg1$ and $c-l\ge4$ over the whole
interval by L-CENTER-KERNEL. This proves (1).

## One path for all centers

Suppose first that both trees maximize at $x_0$. Follow the
common level from $Q$ to $P$ as in T-PREFIX-CROSSING. The
opening at $k$ and the closing at $l$ have $k<l$ on every
open portion. For each state along this path write
$$
 \delta_0=l(x_0)-k(x_0),\quad
 A(x)=\frac{Y_a(x)}{Y_a(x_0)},\quad
 E(x)=\log\frac{Y_b(x)/Y_a(x)}{Y_b(x_0)/Y_a(x_0)}.
$$
Here and below the derivatives in an attachment parameter
are taken with the other cut fixed. By
[T-CENTER-UNIFORM](thm-center-uniform.md#termwise-comparison)
the distance $l-k$ is comparable to $\delta_0$ at every
center. By (1)
$$
       A\asymp1,\qquad |A'|\ll1,\qquad E'\asymp\delta_0.
                                                               \tag{2}
$$
In differentials along the path put $dM=Y_b(x_0)\,db>0$
and $dN=dY(x_0)$. At any $x$ the same motion gives
$$
         dY(x)=A(x)\big((e^{E(x)}-1)dM+dN\big).              \tag{3}
$$
On this level $dN=0$. The mass of $dM$ is finite. Indeed the
opening derivative is at most the one with the other list
fully open by positivity of the mixed height derivative in
L-CENTER-KERNEL. Its integral on that edge is finite by
continuity and monotonicity, piecewise over the finite lists.

As $E(x_0)=0$ and $0<\delta_0\le2$, (2) gives
$$
 \frac{F(x)}{x-x_0}\asymp W,\qquad
 W=\int\delta_0\,dM>0,\qquad x\ne x_0.                     \tag{4}
$$
Integrate on compact subintervals of open steps and use the
continuity at step ends. The comparison includes the sign.
Letting $x\to x_0$ also gives $F'(x_0)\asymp W$. Thus the
crossing excludes even a second **nonmaximal** equality.

## Near the best height at zero

Now take $x_0=0$ and suppose both squared losses are at most
$m^{-7/2+\beta}$ with $0<\beta<59/255$. Follow the path
[through the best level](thm-cyclic-marks.md#passing-through-the-best-level)
for the exterior minimum. This gives $k<l$ even if the minimum
repeats. Again use (2) and (3), with $dM,dN$ in height units.
If $h$ is the number of exclusive splits in either tree and
$\beta<\beta_1<59/255$, then
$$
 \int |dN|\ll m^{-7/2+\beta}=o(W),\qquad
 W\gg_{\beta_1}h m^{-7/2+\beta_1}.
$$
The first integral uses just the two monotone ends, since
the middle has constant height. For the second bound use
the full gain $\gg m^{-2}$ on each opening in T-CYCLIC-MARKS
and the sum of the minimum turn distances in L-RIVAL-DISTANCE.
Conversion from log height to height costs a bounded factor.

The contribution of $(A(x)-1)dN$ is $o(|x|W)$ uniformly,
so (4) now reads
$$
      \frac{F(x)-F(0)}x\asymp W\qquad (0<|x|<1).            \tag{5}
$$
Also $F'(x)\asymp W$ on $|x|\le a_0$ for an absolute
$a_0>0$. Indeed
$$
 \partial_x\{A(e^E-1)\}=A e^E E'+A'(e^E-1)
$$
has first term comparable to $\delta_0$ and error
$O(|x|\delta_0)$ by (2). The derivative of the integral
against $dN$ costs $o(W)$. The bounds give integrable
majorants, justifying differentiation under the integral.

Since $|F(0)|=o(W)$, (5) fixes the sign outside $[-a_0,a_0]$,
and the strict derivative inside gives a unique root $x_*$.
We obtain the two-sided estimate
$$
          |x_*|\asymp \frac{|F(0)|}{F'(0)} .
$$
The case $F(0)=0$ gives $x_*=0$ itself. The proof does
not exclude that value.
