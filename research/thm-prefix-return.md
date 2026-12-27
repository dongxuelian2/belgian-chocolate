---
id: T-PREFIX-RETURN
status: proved
statement: "For two distinct m-leaf winners read the exclusive splits in cyclic mediant order, with signs + and −. The cumulative sum attains its minimum exactly once around the cycle, and its maximum exactly once. For large m a repeated extremum with h exclusive splits on either side forces at least one squared height loss ≫η m^(−7−η) max(m^(118/255),h m^(8/51)) for every η>0."
requires: [T-FOUR-BLOCKS, T-FOUR-GAP, L-TURN-MONGE, L-SPACED-TURNS, L-CROSSING-GAP, T-INCREMENT, T-OPTIMAL-MESH, T-TREE, L-RIVAL-DISTANCE]
---

# Unique highest and lowest cumulative differences around the circle

[Structure](main-structure.md) · [T-FOUR-BLOCKS](thm-four-blocks.md) · [T-FOUR-GAP](thm-four-gap.md) · [L-TURN-MONGE](lem-turn-monge.md) · [L-SPACED-TURNS](lem-spaced-turns.md) · [L-CROSSING-GAP](lem-crossing-gap.md) · [T-INCREMENT](thm-even-increment.md) · [T-OPTIMAL-MESH](thm-optimal-mesh.md) · [T-TREE](thm-tree.md)

Let $P,Q$ be distinct trees with $m$ leaves. Read their
exclusive splits in increasing order of the mediant,
writing $+$ for $P$ and $-$ for $Q$. **Skip all common
splits.** For the resulting word of length $n$, put
$d_0=0$ and let $d_i$ be the sum of the first $i$ signs,
valued at $1,-1$ respectively. Count the initial and final
point just once since $d_n=d_0$.

For two winners both the minimum and the maximum among
$d_0,\ldots,d_{n-1}$ occur exactly once. Indeed one may
exchange the trees to switch maximum and minimum. Rotate the
word to start just after any minimum. A repeated minimum
must be between two changed base leaves, since the sign
changes there. The assertion is thus equivalent to the
following for **any cyclic starting place**:

> If the two trees maximize $g=\log\alpha$ and every
> $d_i\ge0$, then $d_i>0$ for every nonempty proper prefix.

In fact if there is an intermediate return to zero, for all
large $m$ at least one of the two trees has log height
$\gg m^{-7}$ **below** the maximum, with an absolute
implied constant. As $G=\alpha^2$ is bounded below by a
positive constant, this includes the stated neighborhood
in squared height. A [stronger bound](#using-every-return)
also accounts for the number of changes. In terms of sorted lists of all split
positions starting at the same place, nonnegative prefixes
mean that the first list is coordinatewise at most the
second one.

For example the word $+^r-^s+^t-^u$ with positive
exponents and $r+t=s+u$ is excluded both for $r=s$
and for $r=u$. The first case is [T-FOUR-BLOCKS](thm-four-blocks.md).
The second includes $+--++-$ and follows by cutting at
the other extremum. There is no restriction on the number
of sign runs in the theorem.

We use the same normalized derivatives as in
[T-FOUR-BLOCKS](thm-four-blocks.md). The new issue is
that a group of plus signs may be interlaced with minus
signs. During two simultaneous exchanges we must still have
the correct order of the **moving** turns.

## A cyclic inequality

For four turns in **cyclic** order $a,b,c,d$ put
$$
       \mathcal K=K_{ad}-K_{bd}-K_{ac}+K_{bc}.
$$
It is strictly positive. More precisely, if neither pair
$ab,cd$ wraps across the ends of the linear order, then
$\mathcal K\gg |a-b|\,|c-d|$ by
[the rectangle inequality](lem-turn-monge.md).
This covers both linear orders $abcd$ and $cdab$,
as well as their reversals. If $ab$ wraps, the linear
order is $bcda$ up to reversal. Both $K_{ad}-K_{ac}$
and $K_{bc}-K_{bd}$ are positive and $\gg |c-d|$.
If $cd$ wraps, the order is $dabc$ up to reversal and
the analogous bound is $\gg |a-b|$. These use the two
first derivative signs of L-TURN-MONGE with absolute
derivatives bounded below. Indeed its coefficient bound
for $U_j$ gives a multiple of $(1-kl)/|k-l|^3\gg1$.
Throughout, distances within a pair refer to the ordinary
segment coordinate, with no cyclic identification of the
physical domains or of their endpoint conditions.

## The two parts of the word

Use the common base $I=P\cap Q$ in split sets. A leaf of
$I$ contains changes of only one sign. Each zero between
nonnegative prefix sums occurs after a minus and before a
plus, hence between whole base leaves. Cut at the first
nonempty return to zero, assumed to precede the end.
Call the groups of plus and minus changes up to that cut
$A,B$, and the two groups after it $C,D$. All are nonempty.
Each part has nonnegative prefixes, strictly positive for
proper nonempty prefixes of the first part.

For the quantitative assertion suppose
$$
      \epsilon=\max_{|T|=m}g(T)-\min(g(P),g(Q))\le m^{-6}.
$$
Otherwise the assertion is immediate. We also give the
proof for exact equality at any size, using $\epsilon=0$.
At large sizes the mesh bounds for all full intermediate
trees and the gain bounds for a full step, including in
the presence of other partial openings, follow as in
[L-SPACED-TURNS](lem-spaced-turns.md) and
[L-CROSSING-GAP](lem-crossing-gap.md). They use the
[optimal mesh estimate](thm-optimal-mesh.md) with losses
$o(m^{-2})$. By [T-INCREMENT](thm-even-increment.md)
every tree of smaller size has log height strictly below
$S=g(P)$. At an exact tie this last fact holds at every
size by strict refinement in [T-TREE](thm-tree.md).

For $A,C$ close the changes **from left to right by base
leaf**, removing descendants first within each leaf.
For $B,D$ open from left to right by base leaf, parents first.
Use coordinates in $[0,1]$ increasing with attachment, so
that the path for $A$ or $C$ just described has its coordinate
decreasing. All paths use the left-starting partial cuts of
[L-TURN-MONGE](lem-turn-monge.md). Write $a,b$ for the
first two coordinates and
$$
 F(a,b)=g(a,b,C).
$$
Here the last argument specifies all the changes on the
right. Follow $F(a(b),b)=S$ from $(1,0)$ until $b=1$
or $a=0$, whichever comes first. This continuous path
exists by strict monotonicity. It is smooth with $a'<0$
except at finitely many step ends. In all the lists below,
left to right refers to the order **after** the cyclic cut.
The individual partial cuts still start on the ordinary left
of their own intervals.

**On every open piece the current $A$ leaf precedes the
current $B$ leaf.** Otherwise take the prefix ending at
the current $B$ leaf. The hybrid with all $B$ changes
through this leaf and all $A$ changes after it, keeping
$C$ on the right, contains the current state and has
strictly greater height. Its count is $m$ minus the
strictly positive prefix sum there, a contradiction.
The prefix is proper since the current $A$ leaf lies
later. This is the first use of the count hypothesis.

## The maximum over right prefixes

For every prefix $j$ of whole changed base leaves on
the right that includes a $D$ leaf, let $R_j$ consist
of the $D$ changes in this prefix and the $C$ changes
after it. Include the entire right part, giving $D$.
Write
$$
 H_j(a,b)=g(a,b,R_j),\qquad
 W(b)=\max_j H_j(a(b),b)-S .
$$
Use only whole right configurations in the maximum.
At the start every such tree has at most $m$ leaves,
so $W(0)\le\epsilon$ by the right prefix counts.
At the end $b_1$ we have
$$
                     W(b_1)\ge-C_0\epsilon .                 \tag{1}
$$
Indeed if $b_1=1$ use $D$ and monotonicity from $Q$.
If $b_1<1$, then $a=0$ and $F(0,1)\le S+\epsilon$
since the full $BC$ tree has size $m$. Opening the missing
part of $B$ with $D$ instead of $C$ costs at most a constant
times its gain with $C$. As in
[the trimmed start estimate](thm-four-gap.md#the-start-and-end-of-the-contour),
compare both derivatives to the one with the whole right
part absent. Adding $C$ can only increase it. Adding $D$
increases it by a bounded factor since the first $C$ leaf
and the first $A$ leaf are closed. One of them lies between
any $B,D$ pair in ordinary linear order, so the integrated
kernel bound of L-SPACED-TURNS applies. This proves (1).
In the exact case $b_1=1$, since $BC$ cannot beat $P$.

Fix $b$ on an open piece and an index $j$ attaining the
maximum. Compare $F$ with $H_j$ at fixed $a,b$ by closing
the $C$ changes through $j$ and opening the $D$ changes
through $j$. Leave all later $C$ changes in place.
First raise the height from $S$ to $S+W_+$ by opening
only $D$, where $W_+=\max(W,0)$. This is possible by
monotonicity since the final height is $S+W$.
Next continue with both coordinates, keeping the height
$S+W_+$ until all the indicated $D$ changes are open.
If $W<0$ finish by closing the remaining indicated $C$
changes. Existence and continuity of the contour again
follow from strict monotonicity.

**During the constant-height part the moving $C$ leaf
precedes the moving $D$ leaf.** If the order were reversed,
let $i$ be the prefix ending at this $D$ leaf. All $C$
changes up to $i$ have already closed. The state $R_i$
would be a strict refinement of the current right part,
since at least the current $D$ step is incomplete.
Thus $H_i>S+W_+$, contradicting the definition of $W$.
Using just the two ends of the right exchange in the
definition of $W$ would not justify this implication.

## The derivative of the maximum

Put
$$
 Z_j=\log\frac{H_{j,a}}{H_{j,b}}-\log\frac{F_a}{F_b}.
$$
Along the constant-height part on the right, write $c,d$
for the two current coordinates, increasing with attachment.
The change of the log ratio of left derivatives is
$$
       (K_{ad}-K_{bd}-K_{ac}+K_{bc})\,g_d\,dd>0,             \tag{2}
$$
where $K$ is evaluated at the four current turns.
This is the cyclic inequality, using both preceding order
arguments. The initial opening of $D$ alone may lower
the ratio's logarithm by at most $\int K_{bd}\,dg$.
When $W<0$, the final closing of $C$ alone can now have
either sign. Its loss in the logarithm is bounded by
$\int K_{ac}\,|dg|$ on this last portion.

## Bounds at both ends of the right exchange

In ordinary linear order, **at least one whole changed
base leaf** lies between every $B,D$ pair. The two cyclic
arcs between them contain the first $A$ and the first
$C$ leaf respectively. Likewise the last $B$ and last
$D$ leaf separate every $A,C$ pair. This is true even
when the four groups are interlaced within each part.

We can thus use the kernel and summation estimates
[of L-SPACED-TURNS](lem-spaced-turns.md#distance-and-number-of-steps)
for all such pairs. Here are details of the slight extension
to a separating leaf in **any** state of refinement.
The bound on lengths and the sum of inverse squared distances
use just the old base and the two interacting steps.
For bounded scaled distance $L$ the intervening leaf
has length between a positive constant and $O(1)$ in
scaled units. Its smaller scaled denominator is bounded
below, by the length comparison in that lemma. Its refinement
then has bounded depth and all its final leaves have length
comparable to one. Use the row with this one base leaf
fully refined and all other changes absent, at the same
radial tip. Keep the paths exiting at a central patch of
one of these final leaves. Their mass is $\gg$ the required
bound by L-CROSSING-GAP. In the actual state they either
reach this patch or meet a less refined part of that same
base leaf first. Both exits are between the two turns.
For large $L$ the proof at a point above the middle third
uses the coarser base for a lower bound and is unchanged.
At fixed finite size the same path comparison gives
positive separating mass uniformly on the compact radial
range, enough for a finite bound on both kernels.

For scaled midpoint distances $L_{iv}$ set
$$
 M_i=C_1m^2\max_{v\in D}L_{iv}^{-2}\quad(i\in B),\qquad
 N_r=C_1m^2\max_{v\in C}L_{rv}^{-2}\quad(r\in A).
$$
Here indices refer to individual steps, and the constant
is sufficiently large. Then
$$
 K_{bd}\le M_i,\quad K_{ac}\le N_r,\qquad
 \sum_{i\in B} M_i+\sum_{r\in A} N_r\ll m^2 .                \tag{3}
$$
Indeed the closest step of $D$ to one in $B$ must be
one of the two extreme $D$ steps in **cyclic list order
of their midpoints starting at the chosen cut**, since all
the $D$ positions belong to the complementary arc.
Equivalently, divide the right part at the ordinary endpoint
if it wraps. For each of the at most two resulting linear
intervals take the leftmost and rightmost $D$ positions
there. One of these at most four positions is closest.
Apply the summation bound with each such step fixed.
The argument for $C$ is identical.

At a current $B$ step $i$ and $A$ step $r$, the initial
increase and final decrease are thus covered by
$$
          Z_j\ge -(M_i+N_r)|W| ,
$$
strictly if $W=0$. We also have $H_{j,b}\ll F_b$.
Indeed adding all $D$ changes to $F$ increases this
derivative by a factor bounded by
$\exp(C_2\sum_{v\in D} L_{iv}^{-2})=O(1)$ using the
integral of $K_{bd}\,dg$, the full step gains and
the other sum estimate with $i$ fixed. Closing any $C$
changes can only decrease the derivative.

On compact subarcs of each open left step the maximum
is Lipschitz and its derivative almost everywhere is
that of an active term. Since $a'=-F_b/F_a$, this gives
$$
 W'=H_{j,b}(1-e^{Z_j})\le -H_{j,b}Z_j
                 \le \lambda(b)|W|,\qquad
 \lambda(b)=C_3(M_i+N_r) F_b,\quad \int_0^{b_1}\lambda\ll1 . \tag{4}
$$
In fact $\int F_b\,db$ on any one $B$ step is at most
its full gain with $A$ completely open by supermodularity.
On any one $A$ step use $F_b\,db=F_a\,|da|$ and bound
by the full gain with $B$ open. Thus (3) gives the integral
bound. At fixed finite size the same proof gives a finite
integral. All inequalities through step ends follow by
limits using continuity.

By (4) the positive part of $W$ is at most $C_4\epsilon$
by integrating forward from zero. The negative part is at
most $C_4\epsilon$ by integrating backward from (1).
Indeed on a positive component use the multiplier
$\exp(-\int\lambda)$ and on a negative one use
$\exp(\int\lambda)$. In the exact case this forces $W$
identically zero, impossible since $Z_j>0$ for every
active $j$ at zero. This proves the qualitative assertion.

## A uniform loss

Let $E$ be the portion of the **first** $B$ step from
horizontal position $0.507$ to $0.500$ on its old arc,
in units of the old base length. The left contour includes
it since any omitted part has gain at most $\epsilon$ in $F$
and a patch after this portion still gains $\gg m^{-2}$.
Likewise the constant-height part on the right includes
this portion of the first $D$ step for every active $j$.
The initial increase is at most $C_4\epsilon$, whereas a
patch before that portion, say inside $(0.508,0.510)$,
already gains $\gg m^{-2}$ by L-CROSSING-GAP.

On these portions a patch at $[0.495,0.496]$ separates
each moving tip from every leaf earlier in the ordinary
linear order. It has harmonic mass $\gg m^{-3/2}$, giving
this lower bound on the separation in each nonwrapping
pair. By the cyclic inequality this suffices for a
lower bound $\gg m^{-3}$ on the parenthesis in (2),
including when one of the pairs wraps. The first $D$ portion has integrated
gain $\gg m^{-2}$ by the patch $[0.503,0.504]$ and
positive mixed derivatives, exactly as in
[T-FOUR-GAP](thm-four-gap.md#the-two-portions-of-definite-gain).
Thus (2) contributes at least $c_3 m^{-5}$ to $Z_j$
for $b\in E$, uniformly in the active prefix.
The first $B$ portion has the same gain lower bound with
all other changes absent. Write $V(b)=g_b(0,b,\varnothing)$,
so $H_{j,b}\ge V(b)$ and $\int_E V(b)\,db\gg m^{-2}$.
Consequently
$$
 W'\le \lambda(b)|W|
                           -c_3m^{-5}\mathbf1_E V(b).
$$
Integrate using $|W|\le C_4\epsilon$, (1),(4) and the
initial bound $W(0)\le\epsilon$. This gives
$c_4m^{-7}\le C_5\epsilon$, as asserted.

The result allows a strictly positive excursion, for instance
the word $++--$. The word $+--+$ is also allowed. A comparison at the prescribed
center is still needed for such patterns.

## Using every return

Here is a refinement with the actual distances between opposite
steps. Write $h$ for the number of exclusive splits on either
side. Suppose the minimum repeats. For each $\eta>0$ we have
$$
  G_m-\min(G(P),G(Q))
      \gg_\eta m^{-7-\eta}\max\{m^{118/255},h m^{8/51}\}.      \tag{5}
$$
Exchange $P,Q$ if the maximum repeats. We can assume the
left side is at most $m^{-3}$ since $h\le m$. Up to (4)
the proof above still applies. It uses only that the loss is
$o(m^{-2})$ for the mesh bounds, the comparison with smaller
sizes and the trimming of steps. In particular $|W|\ll\epsilon$
on the entire path.

For each minus step $i$ and plus step $j$ take $\rho_{ij}$ of
[L-RIVAL-DISTANCE](lem-rival-distance.md), interchanging its
tree names. Put $r_i=\min_j\rho_{ij}$ and $U=\sum_{i,j}\rho_{ij}^{-2}$.
Split the word at **every** minimum into successive nonempty
excursions, cyclically numbered $1,\ldots,p$ with $p\ge2$.
Use the orders of the steps specified above inside each
changed leaf, fixed once around the cycle. For excursion $\nu$
let $S_\nu$ be the sum of $r_i$ over its minus steps and
$i_\nu$ its first opening step.

Begin the proof at excursion $\nu$. The first part is exactly
this excursion and the first $D$ step is $i_{\nu+1}$.
During an opening step $i$ on the left and this first $D$
step on the right, the cyclic kernel in (2) is at least
$$
                          c\,r_i r_{i_{\nu+1}} .
$$
Indeed the two within-pair distances have these lower bounds
by L-RIVAL-DISTANCE, uniformly over the closing steps. The
one-distance bound in a wrapping case suffices as well since
all $r_i$ are bounded above.

The constant-height portion on the right has integrated
opening gain $\gg m^{-2}$ on this first $D$ step. The full
step gains at least this much with all $C$ absent, and the
initial trim costs only $O(\epsilon)$ in actual gain. Each
step $i$ on the left likewise has $\int V(b)\,db\gg m^{-2}$
over the portion used. At most the end of its last step
can be omitted, costing at most $\epsilon$ in $F$, hence
also in the gain with all other changes absent. Thus, as
in (4), on step $i$ we have
$$
 W'\le\lambda(b)|W|-c' m^{-2}r_i r_{i_{\nu+1}} V(b).
$$
Integrating as before yields
$\epsilon\gg m^{-4} S_\nu r_{i_{\nu+1}}$ for every $\nu$,
with uniform constants.

The first openings are distinct. Hence
$$
 \frac{h^{3/2}}{\sqrt U}
 \le \sum_\nu S_\nu
 \le \max_\nu(S_\nu r_{i_{\nu+1}})\sum_\nu r_{i_\nu}^{-1}
 \le \max_\nu(S_\nu r_{i_{\nu+1}})\sqrt{h U}.
$$
The outer inequalities use Cauchy–Schwarz as in
[the distance sums](lem-rival-distance.md#sums-for-a-whole-path).
Consequently $\epsilon\gg m^{-4}h/U$. The two bounds on
$U$ there and the positive lower bound on $G$ prove (5).
