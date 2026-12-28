---
id: T-CUT-SEARCH
status: proved
statement: "Between fixed mesh ideals at size m with additional required and forbidden splits, all maximizers at count m of any polynomially bounded score satisfying the two-sided mixed estimate (1) can be included in a list of feasible trees in polynomial space and exp(O(log³(m+1))) time, given polynomial-time score approximation. This also encloses the constrained maximum to p bits in that time times a polynomial in m,p. Constants may depend on the fixed estimates."
requires: [L-BAND-COUNTS, T-SPARSE-EXCHANGES, T-OPTIMAL-MESH]
---

# Searching by the counts on the two sides of a cut

[Fixed orders](main-fixed-order.md) · [L-BAND-COUNTS](lem-band-counts.md) · [T-SPARSE-EXCHANGES](thm-sparse-exchanges.md) · [T-OPTIMAL-MESH](thm-optimal-mesh.md)

We give a search with polynomial space using just the interaction
estimates and separate evaluations of whole trees. The main issue
is that even at a cut with specified counts, the best choice on
one side can depend on the other side. The procedure repeatedly
improves one side at a time. A bound for its loss against a
particular unknown tree suffices for the recursion.

## Hypotheses

Take the mandatory splits $W>C/m^2$ and allowed splits $W\ge c/m^2$
with fixed positive rational $c<C$, using
$W(q,r)=1/(qr(q+r)^2)$ from T-OPTIMAL-MESH.
One can require and forbid additional splits. Keep ancestor-closed
sets between the resulting two ideals. Write $H$ for the sum
of inverse squared distances between **parent midpoints** as in
[T-SPARSE-EXCHANGES](thm-sparse-exchanges.md#local-comparisons).
Our score $f$ is polynomially bounded and, without restricting
the counts in this estimate, satisfies
$$
 c_0 H(P\setminus Q,Q\setminus P)
 \le f(P\cup Q)+f(P\cap Q)-f(P)-f(Q)
 \le C_0 H(P\setminus Q,Q\setminus P).                        \tag{1}
$$
We work for sufficiently large $m$ with fixed positive constants.
Assume evaluation to width $2^{-p}$ in polynomial time in $m,p$
and any input length for the score. In application $f=m^4 F$
with $F$ as in T-SPARSE-EXCHANGES.

We seek all maximizers with **exactly** $m$ leaves, allowing
extra feasible trees. The algorithm has no input describing
a maximizer and needs no lower bound on differences between
unequal scores. It uses sufficiently large fixed constants
depending on the hypotheses. The proof gives a complexity
bound rather than numerical choices of those constants.
Bounded sizes before the estimates apply can use all trees.

## A record for an unknown maximizer

Let $C_*$ be one such maximizer. Use the marked intervals of
[T-SPARSE-EXCHANGES](thm-sparse-exchanges.md#intervals-admitting-two-local-changes)
at zero loss, with the two current ideals, score $f$ already
scaled and exact counts at a large fixed power of two $b_0$.
The argument through (5) there uses only (1) and that legal
local replacements preserve the ideal constraints. Thus it
applies to $C_*$ and every interval whose endpoints belong
to any chosen finite uniform grid. In particular at most
$\log_2 m$ points meet all marked intervals.

Use the coarse step $m^{-2}$ and the fine grid with step
$m^{-2}2^{-K}$ for $K=\lceil 3\log_2(m+1)\rceil$. Apply the
point selection on the fine grid. Record the coarse steps
containing these points. Partition into these individual
steps and the open gaps between them, keeping positive lengths.
Record the cut data and exact counts in $b_0$ bins per band
of each cell as in the
[point record](thm-sparse-exchanges.md#recording-at-most-logarithmically-many-points).
Try every such record. All denominators involved in these cuts
and their first $K$ dyadic subdivisions are polynomial in $m$.

A gap and each of its dyadic descendants down to depth $K$
have fine grid endpoints and contain none of the selected
points in their interiors. For any such interval $J$, let $P$
be obtained from $C_*$ by changing only parents contained in
$\overline J$, with equal counts in each of its $b_0$ bins
per band. Set $d=H(P\setminus C_*,C_*\setminus P)$.
Since $J$ is unmarked, when $d>0$ one has
$$
 f(P\cup C_*)+f(P\cap C_*)-2f(C_*)<(c_0/2)d .
$$
Subtract (1) to get the crucial estimate
$$
                   f(C_*)-f(P)\ge a d,\qquad a=c_0/2.         \tag{2}
$$
It holds also if $d=0$, since the counts then force equality.
No analogous estimate is assumed with an arbitrary exterior.

## Discrete constraints and feasibility

Choose a square integer $k\asymp\log(m+1)$ at least $K+1$ and
large enough to cover all potentially occupied bands per interval.
Indeed the denominators of possible split midpoints and of the
interval boundaries are polynomial in $m$. Use a consistent
half-open dyadic convention inside each cell. Points exactly
at a cut are fixed by the cut data and can be subtracted from
count constraints.

Each cut specifies either a vertex or a leaf containing the
cut strictly. Enforce a vertex by requiring its split, and a
leaf by requiring the path to it and forbidding its split.
Reject inconsistent choices. These tests reduce to required
and forbidden splits in the finite allowed ideal. Close
requirements upwards toward the root and prohibitions downwards.
A free split has its parent entirely within a single closed
cell, as in T-SPARSE-EXCHANGES. The remaining ancestor
conditions separate by cells.

Inside a gap use repeated bisection. All the bins with a
power-of-two resolution are dyadic subintervals relative
to that gap. Thus count ranges already imposed on bins pass
to individual children unless they concern an entire current
interval or contain it, in which case its fixed total can
be used. One can work throughout with counts of the original
split midpoints in dyadic intervals, subtracting any newly
fixed choices. Use the same convention for points on boundaries
throughout this bookkeeping. To test feasibility try all
middle cut data and allocations of the total count to the
children, passing the updated constraints to them independently.
Stop when no split is free. This occurs by depth $K$ and
also in the selected coarse steps from the start, since an
allowed parent has length $\gg m^{-1}$ by $W\le
(\text{parent length})^2/4$. This gives a feasibility test
and an initial legal choice in polynomial space and
$\exp(O(k^2))$ time, with polynomially many trials per
level. All accumulated count ranges below have polynomial
description length. At the initial partition every local
total is fixed by the record and the cut data. Check also
that the overall total is $m-1$ splits.

## Exterior error

Use $q_J,p_J$ of L-BAND-COUNTS. Relative to $C_*$ let
$Z$ list the changed split midpoints strictly outside a
current closed interval $J$, and put $t=p_J(Z)$. Only
comparisons in the correct branch of the proof use these
quantities. In that branch all cut data agree with $C_*$.
For $X$ the differences inside $J$, changing the exterior
from that of $C_*$ changes the gain of this local replacement
by at most
$$
                 C_0 H(X,Z)\ll q_J(X)t .                    \tag{3}
$$
Indeed split both replacements at the local intersections
and apply (1) on the resulting nested rectangles. This is
(3) of T-SPARSE-EXCHANGES followed by (1) of L-BAND-COUNTS.

We describe a recursive procedure for an interval $J$ in
a gap, with its own constraints, count and a fixed exterior.
For a nonempty feasible class it returns one feasible choice.
The guarantee is conditional on the local choice of $C_*$
being permitted, with the same cut data and local total.
Write $f_Z$ for the score evaluated in the given exterior.
For $h$ remaining bisections the returned $P$ will satisfy
$$
 f_Z((C_*)_J)-f_Z(P)
                     \le \lambda_h t^2+\delta_h .            \tag{4}
$$
This compares to inserting the unknown choice into the
**given** exterior, even when that exterior is incorrect.

Choose a power of two $B\asymp k$ with a sufficiently large
constant factor. Use $\tau=2^{-k^2}$ as a numerical tolerance.
We will have, for a fixed $D_0$,
$$
 \lambda_h=D_0 h/B^2\le 1/B,\qquad
 \delta_h=D_0^{h+1}\tau,\qquad 0\le h\le K .                 \tag{5}
$$
Take $D_0$ large first, then the constant in $B$. At a cell
with no free split (4) is immediate.

## The trials at a bisection

Try the cut data, total counts and exact $b_0$ counts of
both children. Try also powers of two $R$ from $\tau$
to $2^{k^2}$. In the proof we follow the data of $C_*$
and a trial with
$$
              t+\sqrt{B\delta_{h-1}}\le R
                           \le 2(t+\sqrt{B\delta_{h-1}}).    \tag{6}
$$
Such a trial exists for large $m$. The distance from any
changed exterior point to $J$ is at least an inverse polynomial,
so $t$ is polynomially bounded.

For each specification of child constraints use the following
procedure, beginning at any feasible pair. Call the recursive
procedure on one child with the other frozen, then on the
other with the first frozen, and repeat. Accept an update
only if the estimated improvement is greater than $\tau/2$,
using error at most $\tau/10$ for the difference. Stop after
a pass with no update. There are at most $\exp(O(k^2))$ calls
in this loop by the score bound and the improvement per update.
The pair on stopping is called a trial pair. Skip infeasible
trials.

Start at resolution $b_0$ with the exact counts. At each
doubling $b\to 2b$ up to $B$, use the current trial pair
as the reference for enumerating all records in (4) of
L-BAND-COUNTS at the new resolution, in each child. Use its
integer vector bound with a large fixed constant specified
by the estimates below. For each record add its constraints
to the previous ones, obtain a new trial pair by the same
loop, and continue along this branch. Among all feasible
final trial pairs return one of greatest estimated score,
within $\tau$ of the best. If a search without a correct
branch yields no such pair, any initially feasible choice
suffices.

## Proof of the recursion

Assume (4) at depth $h-1$. Follow the correct branch at
resolution $b$, so both children's constraints admit the
choices of $C_*$. Let $X_i$ be the differences from $C_*$
in child $i$ of the stopped pair, and $d_i$ their internal
sum over opposite signs as in (2). Write
$$
 q_i=q_{J_i}(X_i),\quad q=(q_1^2+q_2^2)^{1/2},
 \qquad D=d_1+d_2 .
$$
By (5) of L-BAND-COUNTS applied to the records then in force,
$$
                   q\le 2\sqrt{D/b}+2R/b .                  \tag{7}
$$
This holds also for the initial exact counts. Let $t_i$
denote the exterior quantity used by the recursive call
on child $i$, now including the other child's differences.
By (1),(2) of L-BAND-COUNTS and the triangle inequality,
$$
                  (t_1^2+t_2^2)^{1/2}\le t+C_1 q.           \tag{8}
$$
The coefficient one on $t$ is important here.

At the stopped pair, the gain from replacing child $i$ by
its part of $C_*$ is at most
$\lambda_{h-1}t_i^2+\delta_{h-1}+\tau$ by (4) and the
failed update. By (2),(3) it is at least $a d_i-C_2 q_i t_i$.
Sum both inequalities to obtain
$$
 a D\le B^{-1}(t+C_1q)^2+2(\delta_{h-1}+\tau)
                          +C_2 q(t+C_1q).
$$
Insert (6),(7). Terms in $D/b$ are absorbed for sufficiently
large fixed $b_0$, and terms in $\sqrt{D/b}\,R$ are at most
$aD/4+O(R^2/b)$ after including their constants. Hence
$$
                   D\ll R^2/b,\qquad q\ll R/b .             \tag{9}
$$
All constants here are independent of $D_0,B$ under (5).
This proves the bound on the reference needed to enumerate
the next pair of records by L-BAND-COUNTS. In particular
the branch containing $C_*$ reaches resolution $B$.

To compare its final pair to $C_*$ in the given exterior,
sum the two upper bounds on the gains from the failed pass.
Applying the replacements together costs an additional
error at most $C_0 H(X_1,X_2)\ll q^2$ by (1) and (3) of
L-BAND-COUNTS. Thus after selecting a returned pair the
left side of (4) is at most
$$
 \begin{aligned}
 &\lambda_{h-1}(t+C_1q)^2+O(q^2)+2\delta_{h-1}+3\tau\\
 &\qquad\le \lambda_{h-1} t^2+O(R^2/B^2)+O(\delta_{h-1})\\
 &\qquad\le (\lambda_{h-1}+O(B^{-2}))t^2+O(\delta_{h-1}).
 \end{aligned}
$$
Use (9) at $b=B$, $\lambda_{h-1}\le1/B$ and then (6).
This proves (4),(5) with the stated order of choices of
constants. It is only the value guarantee (4) that is passed
up the recursion. The reference estimate (9) was needed on
one branch at each doubling.

## Recovering the maximizer

For each initial record run the same improvement loop over
all gap cells with the other choices frozen, using (4)
for each call. Consider the record of $C_*$. At the final
pass write $X_i,d_i,q_i,t_i$ for the discrepancies and
exterior quantities on the initial cells. The coarse steps
have no changes. By the exact $b_0$ counts and (2) of
L-BAND-COUNTS,
$$
 \sum_i t_i^2\ll\sum_i q_i^2
                         \le (4/b_0)\sum_i d_i.
$$
Apply (2),(3) and the failed-update bound to all gaps.
This gives
$$
 a\sum_i d_i\le O(b_0^{-1})\sum_i d_i+O(k)(\delta_K+\tau).
$$
Choose the fixed $b_0$ large enough also for this estimate.
For all large $m$ the sum of the $d_i$ is less than one.
Any nonempty difference contributes at least one since
both signs occur in its cell and distances are at most one.
Thus this loop recovers $C_*$ itself. The argument works
for each constrained maximizer separately. It makes no
claim that all returned trees maximize.

## Cost

There are $\exp(O(k^3))$ initial records by the count in
T-SPARSE-EXCHANGES. Iterate over them, discarding infeasible
records. At one recursive level the initial specifications
for two children take $O(k^2)$ bits, including their exact
$b_0$ counts. Each doubling costs $O(bk)$ bits for both
children by L-BAND-COUNTS, totaling $O(Bk)=O(k^2)$ over
the doubling sequence. The choices of $R$, feasibility
work and the number of loop steps stay within the same
$\exp(O(k^2))$ bound per level. The recursion depth is
$O(k)$, yielding $\exp(O(k^3))$ bit operations times
a polynomial in the score input length. The input length
factor for evaluations is charged per call, with the number
of updates bounded by the polynomial score bound in $m$.
Trials can be processed successively, keeping polynomial
space for the active calls. Output can be streamed with
repetitions. When no maximizer is possible, feasibility
alone detects the empty case.

To enclose the constrained maximum to $p$ bits take the
maximum of lower and of upper endpoints of enclosures for
the outputs, each of width $2^{-p}$. This adds only a
polynomial factor in $p,m$ and the score input length,
with polynomial working space. No sign test on algebraic
numbers is used for this enclosure.
