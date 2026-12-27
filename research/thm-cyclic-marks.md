---
id: T-CYCLIC-MARKS
status: proved
statement: "For two different m-leaf winners, put + on splits only in Q and − on splits only in P. At each common interior vertex in the gap of the cyclic minimum, A_v(P)>A_v(Q). At an exterior minimum the oriented controller of P is strictly larger on the positive real axis. At the maximum the inequalities reverse. For h splits exclusive to each tree, the corresponding log differences of A_v, or of the gain at one for an exterior cut, are ≫ᵦ h m^(−7/2+b) for 0<b<59/255 at large m, also at every extremal gap within m^(−7/2+b) of the best squared height."
requires: [T-TREE-FACTORS, T-LIFT-EQUALITY, D-FIBERS, T-PREFIX-RETURN, T-PREFIX-CROSSING, T-ONE-CROSSING, T-SPLIT-INTERACTION, L-RIVAL-DISTANCE, T-TWO-SPLIT-SIZE, L-CROSSING-GAP, L-TREE-GERMS, L-TURN-MONGE]
---

# Ordering common roots at the two cyclic extrema

[Structure](main-structure.md) · [T-TREE-FACTORS](thm-tree-factors.md) · [T-PREFIX-RETURN](thm-prefix-return.md) · [T-PREFIX-CROSSING](thm-prefix-crossing.md)

Keep the original center throughout. Write $I=P\cap Q$ in split
sets. List the $2h$ exclusive splits in increasing mediant order.
Write $+$ for $Q\setminus P$ and $-$ for $P\setminus Q$, taking
values $1,-1$. Call the open arc between successive exclusive
positions a gap, identifying the end of the list with its beginning.
The prefix sum is constant on each gap. The gap crossing the ends
of the ordinary interval is the **exterior gap**.

For two distinct winners the minimum and maximum each occur in a
single gap by T-PREFIX-RETURN. A transition between signs lies
between changed leaves of $I$. In particular a nonexterior extremal
gap contains a common vertex. For any common interior vertex $v$ use
its position $t_v$ on the segment and write
$$
        A_v=\frac{1+t_v}{1-t_v},\qquad
        f(t)=\frac p t+O(t^{-2})\quad(t\to\infty).
$$
The root in the [ordered product](thm-tree-factors.md#the-rule)
is $-A_v$. For every common interior vertex in the minimum gap,
$$
                     A_v(P)>A_v(Q).                         \tag{1}
$$
If this gap is exterior we also have $p(P)>p(Q)$.
At the maximum all the inequalities reverse. In particular
if the ordinary prefix sums take **both signs**, two common
interior vertices have strict displacements in opposite directions.
This case does not require any comparison of the radial turns.

## The sign on a moving pair

Cut the list at a minimum. Close the changes of $Q$ and open those
of $P$ in the resulting order by changed leaf of $I$, descendants
first for closing and parents first for opening. Use coordinates
$a,b$ increasing with attachment on the two lists, and
$g(a,b)=\log\alpha$. The path goes from $Q$ to $P$, so $a$
decreases and $b$ increases. The partial cuts themselves start on
the ordinary left of each side as in
[T-SPLIT-INTERACTION](thm-split-interaction.md).
For a tie follow the common level in this rectangle.

On each open piece the closing leaf precedes the opening leaf
**from the chosen cut**. Indeed if the closing leaf came later,
open all the $P$ changes through the opening leaf and keep all
the $Q$ changes after it. This tree strictly enlarges the current
state. Its number of leaves is $m$ minus the prefix sum through
the opening leaf, a contradiction as in T-PREFIX-CROSSING.
The same argument applies from a cyclic cut since the groups
lie under disjoint whole leaves.

Write $k$ for the opening turn, $l$ for the closing turn, $c>1$
for the radial turn and $T=\alpha^2$. In a differential along
the level path put $dG=g_b\,db>0$, the contribution from
opening alone. The inverse velocity at the point $t$ is
$$
 -\frac{df(t)}{f'(t)}
 =\frac{c(l-k)}{1+T}\,
     \frac{(1-t^2)(T+t^2)}{(c-t)(t-k)(t-l)}\,dG .             \tag{2}
$$
For instance subtract the two
[single-opening fields](thm-split-interaction.md#differentiating-one-gain),
using $dr=-dg/(1+T)$ in that notation. This also gives the
[common-height formula](thm-one-crossing.md#a-path-at-a-common-height)
of [T-ONE-CROSSING](thm-one-crossing.md) with the sign appropriate to either order.

A common vertex keeps its fiber value. At a slit starting at
the vertex use the original copy incident on the old domain.
It precedes the two banks and the new boundary in ordinary
partition order. On an open step the position moves by the
inverse velocity, also at a multiple mark by factoring its
local power. These original copies continue through the step
ends by boundary harmonic measures, just as in
[T-SPLIT-INTERACTION](thm-split-interaction.md#two-cuts).

Substitute $t=t_v$ in (2) and divide by $1-t_v^2$. This gives
$$
  d\big(\tfrac12\log A_v\big)=
     \frac{c(T+t_v^2)}{(1+T)(c-t_v)}
      \frac{l-k}{(t_v-k)(t_v-l)}\,dG .                       \tag{3}
$$
If the moving pair does not cross the ordinary ends then
$k<l$ since $t$ decreases in partition order. The vertex is
outside the pair. If the pair crosses the ends, $k>l$ and
the vertex is strictly between the turns. In both cases the
right side is positive. At an exterior minimum there is no
wrap. Taking the coefficient at infinity in (2) gives
$$
                    d\log p=\frac{c(l-k)}{1+T}\,dG>0.        \tag{4}
$$
Continuity and integration on the open pieces prove the
assertions. For a maximum exchange $Q$ and $P$.

## A consequence for the original controllers

Suppose the minimum is exterior and the two trees are tied
winners. The positively oriented controllers then satisfy
$$
             \frac{y_P(s)}{x_P(s)}>\frac{y_Q(s)}{x_Q(s)}
                        \qquad\text{for every real }s>0.
$$
This includes two different best trees that replace just
one split, with $P$ taking the one on the right.

Indeed at each open step $k<l$. On $t>1$ the ratio
$f'(t)/(t-c)$ is strictly negative, including at $c$ by
continuity, since the only turn there is a simple maximum.
On $t<-1$ the derivative is negative. Both assertions follow
from the critical points of the partial map and $p>0$.
Thus (2) gives $df(t)>0$ on $t>1$ and $df(t)<0$ on $t<-1$.
At step ends the values on these rays continue by the
boundary correspondence, cancelling any collapsed factors
on the segment. For $s>0$ with $s\ne1$, use
[D-FIBERS](def-three-fibers.md) and
[T-LIFT-EQUALITY](thm-lift-equality.md) at the two ends
of the path to obtain
$$
   \frac{y(s)}{x(s)}=
     \frac{s^2-2\delta s+1}{s^2-1}\,\frac{f(t)}{1-f(t)},
           \qquad t=\frac{s^2+1}{s^2-1}.
$$
The threshold is the same at both ends and $f<1$ on both
rays. The first factor changes sign with the choice of ray,
giving the strict assertion on both. At $s=1$ use
$y(1)/x(1)=(1-\delta)p$ and (4).

## Passing through the best level

Suppose now that $G_m-\alpha^2\le m^{-3}$ for each tree
and $m$ is sufficiently large. Write
$$
 g_*=\tfrac12\log G_m,\qquad
 \epsilon=\max\{g_*-g(P),g_*-g(Q)\}.
$$
Choose **any** minimum gap. We allow repeated minima.
Use $r_i,r,S$ of [L-RIVAL-DISTANCE](lem-rival-distance.md),
with $i$ running over the $h$ opening steps of $P$.
Along the path we will have $|k-l|\gg r_i$ at each step $i$.
Write the path coordinates on $[0,1]^2$, so $Q=(1,0)$
and $P=(0,1)$.

We construct a path that rises to $g_*$ in the first pair
of steps, stays there, then descends to the final height
in the last pair. We need the order of the moving leaves
even if a proper prefix has sum zero. The previous hybrid
argument gives it on the entire middle portion by the
choice of $g_*$. On the initial and final portions it holds
because the first changed leaf closes and the last opens.

Here are details of the two ends. Every full opening with the
other coordinates fixed at whole steps gains between
$c_0 m^{-2}$ and $C_0m^{-2}$ in $g$ by
[T-TWO-SPLIT-SIZE](thm-two-split-size.md).
Also
$$
 0\le g(1,b)-g(1,0)-g(0,b)+g(0,0)=o(m^{-2})                 \tag{5}
$$
uniformly in $b$. Indeed the expression increases up to
$b=1$ by [positive mixed derivatives](thm-split-interaction.md#sign-and-integration).
At that corner the rectangular difference of $G=\alpha^2$
is $O(m^{-2}\sum D_{ij}^{-2})=o(m^{-2})$ by T-TWO-SPLIT-SIZE
and [the distance estimates](lem-rival-distance.md#sums-for-a-whole-path).
For $g=\tfrac12\log G$ the upper bound follows by concavity.
In detail, compare the two increments of $\tfrac12\log G$,
decreasing the larger base to the smaller one and using a
bounded derivative on the remaining difference in lengths.
The same estimates hold with $a,b$ interchanged.

Set $L=c_0m^{-2}/8$. Up to the point $b_0$ with
$J(b_0)=L$ for $J(b)=g(0,b)-g(0,0)$, follow
$$
 g(a(b),b)=g(Q)+\lambda J(b),\qquad
 \lambda=(g_*-g(Q))/L=O(m^2\epsilon).
$$
This lies in the first opening step. The left side minus
$\lambda J$ increases strictly in both variables by positive
interaction since $\lambda<1$. At $a=1$ it reaches at least
the required value. Completing the first closing step at this
$b$ gives less than the required value. Indeed even with
$a=1$ the gain from opening is at most $L+o(m^{-2})$
by (5), and the cost of the first closing is at least
$c_0m^{-2}$ by comparison with $b=0$. Thus the path is
continuous and strictly decreasing in $a$ as $b$ increases.
In fact the change in $g(a,0)$ up to $b_0$ is at most
$L+o(m^{-2})$ by the same comparison.

Run this construction backwards from $P$, exchanging the
roles of the coordinates. The two portions are disjoint
and correctly ordered, even for $h=1$, since each consumes
at most $L+o(m^{-2})$ of either coordinate measured by
the gains with the other coordinate absent. Their inner ends
lie on $g=g_*$. Strict monotonicity and continuity join
these ends by the required middle path, smooth off step ends.
No uniqueness of the extremal gap was used.

## Quantitative comparison

On the initial portion the contribution of closing to $dg$
is $-dG+\lambda\,dJ$, where $dG=g_b\,db$ as before and
$0\le dJ\le dG$. At the final portion use the time reversal
of this computation. Thus the two contributions have comparable
magnitudes, and on both end portions
$$
                |dg|\ll m^2\epsilon\,dG,\qquad
                \int_{\rm ends}dG\ll m^{-2}.                \tag{6}
$$
The last bound follows also by comparison with a full step
with all opposite changes present. On every opening step
$i$ the integral of $dG$ is at least $c_0m^{-2}$ by
comparison with all opposite changes absent.

For a common vertex in the chosen gap put
$A=|t_v-k|$, $B=|t_v-l|$ and $D=|k-l|$. The term from
(3) is positive and $\gg D\,dG/(AB)$. By the
[single-opening field](thm-split-interaction.md#differentiating-one-gain)
the additional term is bounded by $C|dg|/B$ in absolute value.
Uniform bounds for the other parameters are given in
[L-TURN-MONGE](lem-turn-monge.md) and
[L-TREE-GERMS](lem-tree-germs.md). To handle a cut beginning
at the vertex, use
$$
              \frac1B\le\frac1{\sqrt{AB}}+\frac{D}{AB}.
$$
Indeed $A\le\sqrt{AB}+D$ by the triangle inequality.
The second term can be absorbed since $m^2\epsilon=o(1)$.
For the first use $2uv\le u^2+v^2$ with a sufficiently
small multiple of $\sqrt{D/(AB)}$ for $u$. This leaves
a positive multiple of $D\,dG/(AB)$ at a cost at most
$C(m^2\epsilon)^2\,dG/D$ on the end portions. Using
$A,B\le2$, (6) and $D\gg r_i$ gives
$$
            \log\frac{A_v(P)}{A_v(Q)}
               \ge c_1 S m^{-2}-C_1 m^2\epsilon^2/r.         \tag{7}
$$
Integrate first on compact subintervals of each open piece.
The negative part is integrable by this estimate, and the
marked positions are continuous through the finitely many
step ends.

At an exterior minimum the additional term in (4) is
$O(|dg|)$ by the same field evaluated at infinity. Also for
the constant-height part of the differential, the
[turn inequality](thm-one-crossing.md#the-transport-of-the-radial-turn)
gives $-dc\gg D\,dG$. The correction in $dc$ is $O(|dg|)$
by the [single-opening estimate](lem-crossing-gap.md).
Consequently each of
$$
                 \log\frac{p(P)}{p(Q)},\qquad c(Q)-c(P)
$$
is at least $c_2 S m^{-2}-C_2\epsilon$. This bound with
adjusted constants also holds for the log ratio of the
gains at $s=1$ and for $Y'_P(0)-Y'_Q(0)$. Indeed the
correction from $\log(1-\delta)$ is $O(\epsilon)$ by the
bounded height range, and $Y'(0)=Y(0)/c$.

Now fix $0<b_0<b_1<59/255$. For squared losses at most
$m^{-7/2+b_0}$ we have $\epsilon\ll m^{-7/2+b_0}$.
By [L-RIVAL-DISTANCE](lem-rival-distance.md#sums-for-a-whole-path)
we have $S\gg h m^{-3/2+b_1}$ and
$r\gg h^{-1/2}m^{-3/2+b_1}$. Thus the relative cost
in (7) is
$$
                O\big(h^{-1/2}m^{-2(b_1-b_0)}\big)=o(1).
$$
All the positive differences just obtained are
$\gg_{b_0}h m^{-7/2+b_0}$. At a maximum exchange the trees.

Fixing the gain at any one positive argument would exclude
an ordered tie. That gain is free in the full problem.
Likewise the displacements at an interior cut distinguish
parameters that can vary among admissible maps. The comparison
alone does not exclude equal heights.
