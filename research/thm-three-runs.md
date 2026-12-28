---
id: T-THREE-RUNS
status: computer-assisted
statement: "For different equal-height trees with three ordinary sign runs, if the intersection has α≥6 and the union has α≤6.8, contact at center zero has order at most two. At equal first derivative the tree taking the two outer runs has strictly larger second derivative, and the oriented controllers agree at exactly one positive argument, simply. The bounds on intersection and union hold for any pair of even winners beyond cap 4096."
requires: [L-GROUP-OPENINGS, L-TURN-JET, T-ONE-CROSSING, L-TREE-GERMS, T-CONTROLLER-CROSSINGS, L-FORCED-PREFIX, T-EVEN-RANGE, T-TREE, T-LIFT-EQUALITY]
---

# A second derivative test for three runs

[Structure](main-structure.md) · [L-GROUP-OPENINGS](lem-group-openings.md) · [L-TURN-JET](lem-turn-jet.md) · [T-ONE-CROSSING](thm-one-crossing.md) · [L-TREE-GERMS](lem-tree-germs.md) · [T-CONTROLLER-CROSSINGS](thm-controller-crossings.md)

[L-FORCED-PREFIX](lem-forced-prefix.md) · [T-EVEN-RANGE](thm-even-range.md) · [T-TREE](thm-tree.md) · [T-LIFT-EQUALITY](thm-lift-equality.md)

Read exclusive splits in ordinary mediant order from either
end. Suppose $P$ takes both outer runs and $Q$ the middle
one. Use the height functions $Y_P(x),Y_Q(x)$ of
[L-TREE-GERMS](lem-tree-germs.md), in which the nonreal
points over one are $x\pm iY(x)$. Assume
$$
 Y_P(0)=Y_Q(0)=y,\qquad
        6\le\alpha(P\cap Q)\le \alpha(P\cup Q)\le6.8 .
$$
If $Y'_P(0)=Y'_Q(0)$ then
$$
              Y''_P(0)>Y''_Q(0).                            \tag{1}
$$
In this case $P$ is strictly better at every sufficiently
small **nonzero** shift of either sign. At the original
center its positive oriented controller is strictly larger
for small positive arguments and strictly smaller for
large ones, with a single simple equality in between.

The height hypotheses apply to all potential pairs of
winners beyond 4096. Their intersection contains the prefix
of length 1860, whose height exceeds 6 by the
[forced-prefix check](lem-forced-prefix.md). Refinement
increases height by [T-TREE](thm-tree.md), and the upper
bound for every finite tree is the
[global check in T-EVEN-RANGE](thm-even-range.md#bounding-every-split-outside-the-first-2600).

## Keeping both height and radial turn fixed

At zero $Y'(0)=y/c$ by the
[turn formula](thm-one-crossing.md#varying-the-center).
Thus the two radial turns agree, say at $c_0$.
Take the three coordinates of [L-GROUP-OPENINGS](lem-group-openings.md)
in increasing segment order, rescaled to unit intervals.
Write $(a,b,d)$ for these coordinates. We connect
$P=(1,0,1)$ to $Q=(0,1,0)$ keeping $y,c_0$ fixed.

For each $b$ the target height lies between the values at
$(0,b,0)$ and $(1,b,1)$. Its level in the $(a,d)$ square
is an arc with $d$ strictly decreasing in $a$, possibly
a single point at the two limiting $b$'s. At fixed height,
shifting attachment from a lower segment turn to a higher
one strictly increases $c$. This is exactly the sign of
[the two-turn velocity](thm-one-crossing.md#the-transport-of-the-radial-turn)
with the other cuts fixed. The same proof applies here.
Stationary cut values remove their poles, and the distortion
estimate only needs inclusion of the two-leaf domain.
Alternatively, in the coordinate of L-TURN-JET the two-turn
velocity has the form (2) below with constant numerator
$P_1$ and only two factors in the denominator. Its residue
at zero times $S_1<0$ gives the turn velocity in that
coordinate, with $r_3=0$. The residue is positive when the
lower turn opens and the higher closes.

Consequently the maximum of $c$ on the arc occurs with
$d=1$ or $a=0$. As $b$ increases, up to the switch between
these two sides the first coordinate decreases and is
replaced by the middle one, giving a strict increase of
$c$. After the switch the third is replaced by the middle,
giving a strict decrease. Both endpoint values are $c_0$.
There is exactly one switch because the height at $(0,b,1)$
increases strictly from below to above $y$. Similarly the
minimum first decreases and then increases, switching from
$a=1$ to $d=0$. All strict statements follow within open
steps and then at their ends by continuity.

Thus for each $0<b<1$ there is exactly one interior point
of the arc with $c=c_0$. The resulting path is continuous
by compactness and uniqueness. Both $a,d$ decrease strictly
along it. For example if $b$ increases and $a$ does not
decrease, $d$ must decrease. Moving from the old point
to the new one at fixed height by increasing $a,b$ and
decreasing $d$ would strictly decrease $c$. One may increase
$a,b$ in succession, since at each intermediate stage the
required $d$ is bracketed by its initial and final values.
The other case is symmetric. The path therefore passes
through finitely many grid pieces. In each open piece it
is smooth by the two-turn derivative sign and the implicit
function theorem. Its tangent has strictly negative first
and third components when parametrized by $b$, by the same
two-turn signs.

## Differentiating the third-order term

Use the coordinate $\eta=(t-c_0)/(t+1)$ and the notation
$F,p,S_j,J,r,\zeta$ of [L-TURN-JET](lem-turn-jet.md).
The turn stays at $\eta=0$. Write $V=-\dot F/F'$ for the
inverse velocity on an open piece, with dot denoting the
path derivative. For the three lower turns $k_1<k_2<k_3$
put $r_i=(1+k_i)/(c_0-k_i)$, so $0<r_1<r_2<r_3<r$. Then
$$
 V(\eta)=\frac{(1-\eta)(1+r\eta)(1+\zeta\eta)(1+\bar\zeta\eta)}
                 {\eta\prod_i(1+r_i\eta)} P_1(\eta),
                     \qquad \deg P_1\le1 .                  \tag{2}
$$
Indeed the four finite zeros are the fixed marks
$\infty,1,\pm iy$ in the old coordinate. The fixed mark
$-1$ becomes infinity, hence the growth is at most linear.
The only possible poles are the four simple turns.

Since $\dot F'(0)=0$, (1) of L-TURN-JET gives
$P_1(\eta)=R(1-S_1\eta)$ for a nonzero $R$. We have
$S_1<-r-1/20$, so $1-S_1\eta<0$ at all three lower
turns $\eta=-1/r_i$. At the first of them the rational
factor before $P_1$ in (2) has positive residue.
This turn closes and thus the residue of $V$ is positive,
by the slit-tip maximum in the
[two-turn calculation](thm-one-crossing.md#the-transport-of-the-radial-turn).
It follows that $R<0$.

Now $\dot F(0)=-R F''(0)$. The logarithm of
$\dot F(\eta)/\dot F(0)$, by (2), has expansion
$$
   - (S_2+S_1^2)\eta^2/2+(S_3-S_1^3)\eta^3/3+O(\eta^4).
$$
Hence
$$
  \dot p=\frac{\dot F'''(0)-2p\dot F''(0)}{2F''(0)}
                      =-R J>0.
$$
The entire path lies in the tested height range by monotonicity.
Continuity at step ends gives $p(P)<p(Q)$.

## Center curvature and controller values

At center zero write $D=f'''(c_0)/(2f''(c_0))$ in the
original segment coordinate. The coordinate change gives
$p=3+(c_0+1)D$. By [the center velocity](lem-tree-germs.md)
the derivative of the radial turn under variation of $x$ is
$$
 c_x=\frac{c_0^2+y^2}{c_0(1+y^2)}
                       \big(2c_0+(c_0^2-1)D\big).
$$
This follows by differentiating $f'(c)=0$, taking the constant
Laurent coefficient of the inverse velocity plus $D$ times
its residue. Thus $c_x(P)<c_x(Q)$. The formula for $Y'$ in
[T-ONE-CROSSING](thm-one-crossing.md) has partial derivative
$-y/c_0^2$ with respect to $c$ at zero. The other terms in
the two second derivatives agree, proving (1).

For $t>1$ the sign of $\dot f(t)$ is the sign of
$R(1-S_1\eta)$ by (2), since $F'(\eta)/\eta<0$ there.
It is negative for $t\ge c_0$ and positive for
$1<t\le 11/10$. Indeed the zero of this linear factor
occurs at $t=(c_0|S_1|-1)/(1+|S_1|)$, which exceeds
$11/10$ by $c_0\ge5$ and $|S_1|>r+1/20$.
For $t<-1$ one has $\eta>1$ and $\dot f(t)>0$.
These signs pass to the differences from $P$ to $Q$.
The [controller formula](thm-controller-crossings.md#back-to-positive-arguments)
for the [oriented maxima](thm-lift-equality.md)
now gives the asserted inequalities. By
[T-CONTROLLER-CROSSINGS](thm-controller-crossings.md)
there is exactly one crossing and it is simple. In fact
its positive argument lies in
$(\sqrt{(c_0+1)/(c_0-1)},\sqrt{21})$.

This leaves open equality of the two heights at the original
center, with different first or second derivatives.
