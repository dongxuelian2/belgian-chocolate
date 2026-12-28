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

The higher derivatives are most convenient in the local
coordinate $u=2(t-c)/((c-1)(t+1))$. Divide the first
variation by the even fiber jets at $c$. The resulting
determinants reduce to a matrix with columns $C D\phi^j$
in degrees $k-1$ through $2k-3$. Here $D$ is a product
of positive linear factors. For up to six columns in the
original system all needed signs survive all refinements
of the first 3990 splits. The proof uses a triangular basis
of polynomials in $\phi$ and a transport bound for the first
fourteen coefficients. The verification tests 780 minors.
It also gives a crossing count on the exterior interval
when the height and up to five derivatives agree.

To compare two rows differing by $h$ splits each, restore
both counts on identical remote terminal branches. Their
interaction budget, after multiplication by $m^2$, is
$O(h(h/m)^{2/3})$. Joint comparisons of branches show
that the end regions of length $c\sqrt{h/m}$ cannot contain
most of the changes. The sum of nearest opposite turn
distances on either side is at least a constant times
$(h/m)^{7/6}$. This gives a log displacement bound at
extremal gaps and a polynomial inverse estimate on the
first controller coefficients for fixed run count. A
rank-one perturbation of the box argument transfers
the local inverse bound to two arbitrary corners.

For a different use of the interaction, bisect the interval
with the greatest internal sum over opposite signs. Keep
counts in narrow bins of dyadically varying width around
all previous cuts, balancing neighboring cell lengths.
Sum the inverse-square kernel between bins by its row sums.
This lets one transfer a local comparison to the exterior
of any later member. In particular a disjoint collection of
large comparisons along the whole encoding must have distinct
subset sums of exchange sizes. This reduces the logarithmic
power in the list bound from five to four.

At tolerance $E$ stop the first partition at $D_*\le A m^4 E$.
For a single pair charge both original deficits only once
when making a balanced subcollection of exchanges. This bounds
the total opposite interaction by $O(m^4 E\log(m+1))$. On
a new uniform partition into $K\asymp\log^2(m+1)$ cells
the sum of square roots of the internal interactions is
$O(\sqrt{K m^4 E})$. Bisection and an integer vector count
then remove all log factors in the $(m^4 E)^{1/3}$ term.

To invert the logarithmic equations, separate the one-points
by a regular contour. Write $U=(t^2+T)/(c-t)$ and let $\Pi$
be the product of distinct linear factors on the segment.
The inverse divided by the column multiplicities is the
contour integral of $\Pi^2/(R(R-P))$ times
$U(x_i)U(x_j)/((t-x_i)(t-x_j))$, with normalization $1/(2\pi i)$.
Averaging the contour bounds the entries absolutely, and
their divided differences cost only one logarithm. Inverting
at a small-denominator vertex gives a rectangle with one
terminal wall. A side cell next to that wall at the global
end has harmonic mass of order $m^{-8/3}$, sharp for the
smallest gap. Local counts then give a linear bound in $m$
for the inverse into the relative gap norm.

In the moved problem compare the ratio of two terminal
gains on distant small-denominator branches. Its derivative
in the center has a positive lower bound. The new
restriction is $|x-y|\ll ((h+1)/m)^{2/3}+(mE)^{2/5}$ for
two rows with combined loss $E$ and $h$ changes per side.
Thus ties for first place occur close to both sides of zero
for every large $m$. This limits the use of perturbations.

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
check from scratch passed. All 2048 winning lists agreed
with the first computation. Height endpoints differed by
at most one unit and all intervals were compatible. The
minimum first-3990 gain
exceeds the upper bound from index 4095 onward by 1337822094
units. This gives a new forced prefix independent of the cap.

For the next range through cap 16384 the new chronological
file contains 5119 fractions after a prefix of 4581. The
full charge list at limit 100000 has 15171 entries. The
new prefix checks are running. Separately, evaluating the
residues in floating arithmetic matched the inverse of the
Jacobian on all 196 trees with two through seven leaves,
with maximum identity residual below $6\cdot10^{-11}$.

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

The determinant at seven groups has opposite signs for
the products $D=1$ and $D=(1+u)^7$ already at the prefix
of 3990 splits. This obstructs one extension of the
Chebyshev system. It gives no two trees of equal height.

## Proposed integration

Compare results against the [structure map](../research/main-structure.md)
and the [handover](../docs/HANDOVER.md). Keep provisional results
outside the dependency graph.
Proposed owners are the lemmas on box injection, grouped
openings and the turn jet, and the theorems on controller
crossings, three sign runs and extended finite comparisons.
The analytic and finite improvements leave a single
incomparable exchange at a skipped size unresolved.
The congruence of the multiplicity-weighted logarithmic
Jacobian to the Bézoutian of $C,L$ gives one positive
direction per even-depth split and one negative per odd-depth
split, in addition to the two central directions of opposite
sign. I checked the inertia on 196 trees. Numerical evaluation
of all three determinant formulas using 85 decimal places
gave maximum relative discrepancy below $1.4\cdot10^{-69}$.
The segment marks, with or without the multiplicities of
any one color, have common limiting density proportional to
$\sqrt{(1-t/c)/((1-t^2)(t^2+\alpha^2))}$. The logarithmic
potential $V$ is strictly increasing on the segment.
The coefficient inverse has rate $-V(-1)>\log 2$ per leaf.
This is sensitivity of the whole parameter vector.

Spacing of *local* ratios after tilting all the derivatives
at the center of a time interval controls coincidences on
every interval of length $T^{3/4}$. Thus the number of
certified unique orders on an interval of length
$H\ge M^{7/8}$ is at least of order $H M^{-1/4-\eta}$.
On the other hand the unknown offsets at an individual
switch are still as large as $T^{-1/2}$ up to logarithms.
Just counting the overlaps of those neighborhoods cannot
give a better power for a whole dyadic interval.

Testing every near row at its own insertion price gives
a two-dimensional rounding test. The elementary end
correction has normalized error $O(q^{-4/3})$ there.
For two different prices their extra distance can be
charged to a positive second difference of the optimal
values. The resulting exception bound is summable on a
dyadic interval. Distribution of the inverse residue
jointly with the nonlinear phase forces both wall positions
on most vertices of a growing band. At prime denominators
three differencings and a rational exponential sum also
give many separate insertions and removals. These yield a
power saving $1180/7503$ over a single step for the price
defect. They also give a lower bound for the number of
nearly maximizing rows at that accuracy.

For higher contacts try the logarithm of the exterior
quotient of two maps on the central inverse sheet of the
first one. The discontinuity on the positive cut measures
how far the second map is from being constant on the
radial pair. In logarithmic value coordinates both lips
continue to a strip of width proportional to the endpoint
multiplicity. A double application of the maximum principle
should compare the whole jump to its size at the turn.
For bounded run count the intended bound is independent
of the degree. The difficulty at seven means this would
not follow from the signs of successive Taylor minors.


The jump estimate now works with $L=C r\log(2r)$ and
endpoint multiplicity at least a sufficiently large multiple
of $L$. It gives $O(L^2)$ crossings, including multiplicities,
uniformly near the closed center interval. The trial price
bounds give that hypothesis for all close rivals at zero.

Instead of a growing collection of bisections, mark all
open grid intervals where one fixed row admits a large local
gain for two opposite changes of count. For disjoint marked
intervals the same comparison gives distinct subset sums.
Hence at most $\log_2 m$ points meet every marked interval.
Record the counts in bands at the resulting cuts. This gives
the third power of the logarithm in place of the fourth.

The harmonic profile path procedure still costs the fourth
power when saving memory by recursively guessing the middle
state. For the third power in polynomial space use a different
recursion. On an unmarked interval all balanced local changes
have a loss bounded below by the interaction. Repeatedly
improve either child, bounding the shortfall against the
unknown row by the exterior field integral. To limit the
number of guesses as the resolution reaches order $\log m$,
use the earlier trial as reference and quantize the counts
relative to a guessed field norm. This gives a search between
the mesh ideals handling arbitrary extra prescriptions.

## Interior and complex comparisons

A rectangular sign version of the opening argument also
allows evaluations at shared marks. A second approach uses
the intersection domain and writes its two inclusions with
positive measures. Negative signs in the residue calculation
for an exceptional real movement make the available degree
drop by two. The radial slit creates one additional interval
but the two nonreal marked points already use two degrees.
A local bound on the mass in physical windows controls the
difference between the inclusions. It allows transfer of
complex rational coincidences outside a shrinking tube, by
local injectivity and a separate argument at the turn.
The count still permits one exchange with no additional
coincidences.

## Arithmetic at the reciprocal pair

The three labels give $d+3$ source marks including the
simple zero and the two simple roots of the quadratic.
Over an algebraic closure of the p-adics take the metric tree
of the marks. For the height use the spread of the three
polynomial valuations, and for the derivative use the minimum
valuation of the three logarithmic differentials with the
disk radius included. There is only one extra turn. Summing
by parts bounds the sum of vertex heights after discarding
one vertex. If a reciprocal pair has different valuations
then it creates two mixed ends, with a simple zero in a
third direction. This gives a bound even at wild primes
and proves integrality at primes at least the degree.

Over the complex numbers lift a rectangle with one divider
separating the three values. Its complement upstairs has
at most one annulus, and that annulus cannot contain the
simple zero. This bounds the moduli of all conjugates.
Counting supports by grouping multiplicities in each color
then gives a norm bound far smaller than a quadratic-system
deformation. A proposed tie requires compatible reductions
at every prime above the degree, including the two possible
degenerate shapes. Mere coprimality of the ordinary residual
systems would miss these shapes.

Free the two positions of the reciprocal pair. Counting a
pole on the resulting one-dimensional covering uses a cut
at one ordinary cycle and two smaller rooted triples.
The metric tree proof also applies over complex Laurent
series, giving the two local lengths. Counting bipartite
maps via labeled mobiles gives the uniform base eight for
the sum of the degree bounds, with a strict saving under
the mesh condition. Absent conjugates bound the degree
of a repeated parameter in terms of unused parts of the
pole budgets.

For two through six leaves the finite-field guesses over
the prime 1000003 lift to rational identities by trace
reconstruction. Real sign brackets verify the chamber and
determine the minimal factor in each case. There are
sixty passports on 64 trees and the minimal degrees sum
to 1387. Neither the monodromy nor this test proves that
the real chambers of a general passport lie in a single
orbit, or that the parameter separates that orbit.

## Integration limit

The complete interval replay ends at cap 8192. Among the 2048
new even caps, the closest comparison in log height is at
6876. The unfinished larger run supplies no additional range.
The common prefix of 3990 splits is valid for all even caps
from 8192 on. The short interval result still allows skipped
sizes, where equality of two maximal heights at center zero
remains open.

The arithmetic count through six leaves exhausts 1388 full
solutions including the additional decomposable one. At seven
leaves the two displayed rational maps at parameter minus one
give a collision outside the ordered chambers. No exhaustion
at seven leaves is used. The separate construction at unbounded
degrees shows why recovering all maps merely from the passport
and the parameter cannot prove the proposed uniqueness.
