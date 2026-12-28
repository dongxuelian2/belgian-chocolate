# Question and scope

Does every even cap $2m$ in [the full proper problem](../research/def-stabilization.md)
have just one normalized, positively oriented relaxed maximizer?
By [T-TREE](../research/thm-tree.md),
[T-TREE-FACTORS](../research/thm-tree-factors.md) and
[T-LIFT-EQUALITY](../research/thm-lift-equality.md) it suffices to
exclude equality at the largest balanced height of two distinct
ordered trees with $m$ leaves. Use the original center zero.
The starting point is main at `6b0333b`.

## Derivations and tentative claims

For a tree of degree $d=m+1$, use $P/R=f$, $R-P=(t^2+T)S$,
$T=\alpha^2$. The pair of distinguished one-points has midpoint
zero. The shared markings are $1,-1,\infty,i\alpha,-i\alpha$.
The remaining critical point $c$ is real and lies in $(1,\infty)$.

For $r$ alternating ordinary runs, independently attach the splits
in each run. The exterior observations $-f(1/z)/z$ have normalized
derivatives of the form $A(z)+B(z)k/(1-zk)$ with $B(z)>0$. The
initial minors are Cauchy determinants. To get a global statement
even at collapsed attachments, first mix the outputs by a scaled
Vandermonde matrix. Extend through each face by clamping and
adding back the excess. The resulting proper map has local degrees
of the same sign even at grid points. This gives at most $r-2$
controller agreements at equal height, counted with multiplicity.

For three runs, if the turns as well as heights agree, move
along the common level of the two quantities. This leaves a
linear numerator in the inverse velocity and the derivative
of the next turn coefficient has a definite sign. A three
parameter interval test with positive moments of the two-leaf
inclusion suffices at heights from 6 through 6.8. This range
contains the entire opening box for any possible ties beyond
the old table.

## Proof in progress

[T-GLOBAL-CROSSING](../research/thm-global-crossing.md) allows
a transverse equality at zero. A proof by comparing two ordered
lists must use information beyond transversality and also address
changes whose prefixes have both signs.

## Computations

Start from the conditional upper charges in
[T-EVEN-RANGE](../research/thm-even-range.md). Keep numerical
exploration, exact enclosures and analytic deductions separate.

Use units of $10^{-18}$. The residual-weighted estimate
$32\sum_i m_i|F_i|$ for relative error in the squared height
uses the same test as the old structured inverse calculation.
Both native variants agree with the direct reference on the
66 test problems. For caps 4098 through 8192, the complete
list at limit 28000 has 8054 splits. Reordering a prefix by
pooling nearby inverted charges and tightening the upper
bound after further omissions gives a tractable recurrence.
Only the explicit parent-first order and the integer bounds
are needed in the proof. At 6876 the top two trees differ
by 119/179 versus 73/128. The log gap in the stated units
lies in [26840,26842]. All the cuts, including those for
unlisted splits, have been checked. An additional replay
orders the singleton components by charge. The separate
check from scratch is running. The minimum first-3990 gain
exceeds the upper bound from index 4095 onward by 1337822094
units. This gives a new forced prefix independent of the cap.

## Failed routes and counterexamples

[Skipping sizes](../research/thm-skipped-orders.md) obstructs the
single-price argument. [Failure of greedy refinement](../research/fail-greedy.md)
obstructs a nested induction.

Allowing the center to move changes the extremal height. A
nonzero derivative difference at a common value only isolates
a crossing. A nonzero second derivative difference can even
leave a tie with just one winner on both sides. The equations
in unordered multiplicity classes also contain cancellation
components. For example, at four leaves and multiplicities
$j_0=2,j_1=5$, with interior powers $(2),(1,2),()$ in
$K,H,L$, the characteristic polynomial in $4\delta^2-2$
contains the old factor $(x^2-x-1)^5$. Starting a charge
list only from the asymptotic
weight can leave an accumulated slack of the same order as
a full split. Ignoring all the resulting inversions is unsafe.

## Proposed integration

Compare results against the [structure map](../research/main-structure.md)
and the [handover](../docs/HANDOVER.md). Keep provisional results
outside the dependency graph.
Proposed owners are the lemmas on box injection, grouped
openings and the turn jet, and the theorems on controller
crossings, three sign runs and extended finite comparisons.
The analytic and finite improvements leave a single
incomparable exchange at a skipped size unresolved.
