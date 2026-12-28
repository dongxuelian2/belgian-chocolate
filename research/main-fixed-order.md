# Selecting a threshold at an arbitrary cap

[Research map](../main.md) · [Structure](main-structure.md) · [Asymptotics](main-asymptotic.md) · [Thresholds](index-thresholds.md)

## Target

Given a positive integer $n$, determine $\delta_n^*$ and the
whole strict feasible set for [all proper numerators](def-stabilization.md).
Produce a limiting controller and a strict one at each smaller
positive parameter. Avoid exponential enumeration of ordered
trees and of boundary root patterns.

## Current Result

By the [parity classification](thm-parity.md) the same
$m$-leaf tree problem solves both caps $2m$ and $2m+1$
for $m\ge4$. Use the [four exceptional cases](thm-exceptional-odd.md)
for the smaller odd caps. This route includes a finite
computer-assisted proof of the parity reduction.

The [uniform procedure](thm-fixed-order.md) gives an exact
algebraic selector, recovers a relaxed witness and decides
strict feasibility by $\delta<\delta_n^*$. An independent
version for either parity uses a [single pair of stages](thm-common-selector.md).
Choose the three real root lists, then solve a linear residue
test. At fixed $d=\lceil n/2\rceil+1$ the even order allows one
additional support point in each row. Common entries, roots
at zero, missing degrees and both gain signs are covered.

Below $0<\gamma<1180/7503$ is fixed and
$C(n)=\exp(O(\log^3(n+1)))$ denotes a bit bound,
with constants allowed to vary between uses.

| Requested output | Bound |
|---|---|
| Exact description at any cap | [One polynomial system](thm-common-selector.md#size-and-interpretation) with $O(n^2)$ arithmetic gates and no pattern list |
| Additive error $O(n^{-2-\gamma})$ | [Polynomial bit time in $n$](thm-trial-price.md), including a tree |
| Certified width $2^{-p}$ | [Dynamic programming](thm-profile-search.md) in $\operatorname{poly}(\log(n+1))\exp(O(p^3))$ bit operations |
| One tree and its normalized controller to $p$ bits | [Polynomial bit time in $n,p$](thm-tree-bits.md) |
| Certified width $2^{-p}$ at high precision | [Quasipolynomial enumeration](thm-quasi-search.md) in $C(n)\operatorname{poly}(n,p)$ bit time |
| All winning trees, possibly with extra candidates | [Quasipolynomial enumeration](thm-quasi-search.md) in $C(n)$ bit time and polynomial space |
| Exact threshold, normalized extremizer, first winning tree and tie count as coordinates of a unique isolated solution | [One nonsingular quadratic system in a rational box](thm-bit-selector.md) in $C(n)$ bit time |
| Winning tree as ordinary bits and a uniqueness test | $C(n)$ bit time plus [at most $O(\log^3(n+1))$ nonadaptive integer-circuit signs](thm-bit-selector.md#rational-approximation-to-a-discrete-test) |
| Winning tree as ordinary bits, including sign costs | [Singly exponential bit bound](thm-exact-bits.md#resolving-equality) $2^{O(n)}$, also achievable in [polynomial space](thm-circuit-search.md#polynomial-space-and-singly-exponential-bit-time) |

For every $\eta>0$, a [polynomial bit algorithm](thm-periodic-orders.md)
finds $\Omega_\eta(M^{3/4-\eta})$ distinct sizes $m$ in each sufficiently
large $[M,2M]$ and prints the unique winner for each of them.
Every [short interval](thm-short-orders.md) of length
$H\ge M^{7/8}$ inside it has $\Omega_\eta(HM^{-1/4-\eta})$
entries of that list.
The [skipped sizes](thm-skipped-orders.md) explain a limitation
of this procedure.

The [cost convention](thm-fixed-order.md#cost-conventions)
distinguishes representing the exact answer, comparing algebraic
numbers and approximating to a requested width. The first row
is a description size. It gives no polynomial running time for
quantifier elimination.

## Proof Routes

1. [Compactness and a strict perturbation](lem-closure.md)
   identify the endpoint and recover an actual proper controller
   at every smaller parameter. For the endpoint use the
   [parity selector](thm-common-selector.md) directly or the
   [colored polygon](thm-tree-factors.md) at even orders.
2. The [threshold table](index-thresholds.md) identifies
   the even winners through 86. The
   [conditional split comparison](thm-even-range.md) gives
   the next 2005 winners through 4096. The [extended list](thm-even-extension.md)
   gives the following 2048 winners through 8192. For any larger order one
   needs only the even cap $2\lfloor n/2\rfloor$.
   The [height gap and angle bounds](thm-high-ties.md)
   exclude all primitive odd maxima. The independent
   [rational gap test](thm-fixed-order.md#the-exact-selection)
   and the general selector remain available without the
   finite parity calculation.
3. To screen the even candidates, minimize a
   [priced submodular cost](lem-priced-oracle.md) at neighboring
   prices. The [price limit](thm-price-limit.md) controls the
   leaf counts of the union and intersection with an actual
   maximizer. This gives [computable radii](thm-tree-search.md#a-certified-radius-at-a-retained-tip)
   in the space of split sets and [subexponential size](thm-tree-search.md#counting-the-remaining-ordered-systems)
   for the remaining lists. With the [sharper count](thm-price-count.md)
   one [single ball](thm-one-ball.md) suffices. A
   [quadratic penalty on block counts](lem-block-modulus.md)
   preserves submodularity and yields the smaller
   [family of lists](thm-block-search.md) covering a wider band.
4. For a specified width one can bypass the lists altogether.
   Use [local linear constraints](lem-cylinder-grid.md) for the
   two probabilities on a cylinder. Along each vertical cut,
   [reflection or decay in a cusp](lem-column-profiles.md)
   gives a short description of the transmitted values.
   [Match successive intervals](thm-profile-search.md#matching-successive-intervals)
   by reachability, retaining the least number of leaves.
   [Counts near each cut](lem-cut-counts.md) bound the effect
   of exterior choices. Use [simultaneous exchanges](thm-sparse-exchanges.md)
   and [successive count differences](lem-count-entropy.md) to
   bound the number of trees, then [enumerate them](thm-quasi-search.md)
   with no duplicates. To keep polynomial space as well, refine
   [approximate counts](lem-band-counts.md) and
   [improve each side of a cut](thm-cut-search.md) to get a
   [different prefix test](thm-space-search.md).
   An alternative uses [independent changes](lem-independent-changes.md)
   to [count the leaf lists](lem-path-count.md) at fixed path endpoints.
   This step uses the [profile test with fixed splits](lem-constrained-profile.md),
   which also gives a [separate list bound](thm-prefix-search.md) via
   [cyclic extrema](thm-prefix-return.md) and
   [matrix rank](lem-prefix-rank.md).
5. For high precision on an individual tree, [truncate the
   channels](lem-cusp-cover.md) and [fit local harmonic
   polynomials](lem-harmonic-bits.md). Their overlap estimates
   control the error by the maximum principle. Recover the
   [real marks and coefficients](thm-tree-bits.md) from the
   separate exit probabilities. For the logarithmic equations,
   an [inverse by residues](lem-contour-inverse.md) and the
   [sharp mark spacing](lem-mesh-marks.md) give a
   [linear conditioning bound](thm-log-inverse.md) on the
   mesh family. A [Bézoutian identity](lem-tree-bezoutian.md)
   gives the determinant and inertia from the split depths.
   The [coefficient equations](thm-coefficient-rate.md)
   amplify errors exponentially even at optimal trees.
   A [quadratic polynomial
   system and deformation](lem-tree-separation.md) give a
   sufficient precision even for certifying equality.
   For a smaller explicit budget group the roots by
   [multiplicity and color](lem-passport-degree.md).
   A [valuation identity](lem-three-fiber-metric.md) bounds
   the [denominators](thm-height-denominators.md), while a lifted
   graph bounds the [complex conjugates](lem-height-conjugates.md).
   The [norm test](thm-passport-separation.md) takes at most
   $O(d^4\,256^d)$ bits of precision and less when the two
   multiplicity lists give smaller degree bounds. At $p>d$
   the [three possible reductions](lem-tame-marks.md) yield
   a [test over finite fields](thm-prime-test.md).
   The [two local parameters](lem-local-branches.md) at a split
   and [contact with inversion](lem-symmetric-turn.md) give a
   [linear bound on ramification](thm-tame-inertia.md) at $p>2d$.
   The [marked family](lem-marked-family.md) counts
   [poles by permutations](thm-pole-degree.md). Counting
   [zeros at the boundary](thm-boundary-count.md) subtracts
   two explicit sums from this budget. Counting
   the [planar maps](thm-map-degree.md) gives the uniform
   improvement $O(d^{12}\,64^d)$ bits with a strictly
   smaller exponential base on the mesh family.
   [Absent conjugates](thm-orbit-count.md) bound the
   degree of a possible tie, with [exact orbit counts](thm-tree-orbits.md)
   through six leaves. The [primitive count](thm-primitive-count.md)
   omits [repeated factors from compositions](fail-passport-injectivity.md).
6. For exact comparisons use the [conditioning bound](lem-tree-conditioning.md)
   to start a [simultaneous iteration](thm-tree-circuits.md)
   for the ordered solution and its inverse Jacobian.
   The [integer search](thm-circuit-search.md) separates the
   cost of constructing circuits from the bit cost of signs.

7. To encode the answer exactly, use the
   [rational approximants and Boolean equations](thm-bit-selector.md)
   to force the first winning index. Activate only its algebraic
   system. The entire output has a unique real solution in the box.

## Obstructions

Submodularity at fixed price does not directly impose a fixed
leaf count. Balancing two probabilities also changes the tip.
Even the exact best single refinement [fails by 82 leaves](fail-greedy.md),
so no chain of nested optima suffices. The ball proof retains
all necessary ties. The dynamic program handles narrow cusps
and changing boundary labels by separate estimates.

## Next Steps

Can the [precision bound](thm-map-degree.md#exact-comparisons)
be reduced to $2^{o(n)}$ bits for the screened candidates?
That would give a subexponential bit bound for the full exact
selection. A direct comparison from triangulations could also
bypass worst-case algebraic separation. The
[common list for all centers](thm-center-search.md) and
[interval certificates](thm-center-intervals.md) give the
winning words in quasipolynomial time outside rational
intervals of total length at most $2^{-p}$ in $(-1,1)$,
with a polynomial factor in $p$. For every sufficiently
large $m$, [tie centers](thm-center-spacing.md) come
within $O(m^{-2/3})$ of every center. Each pair of contenders
at zero has [at most $O(r^2\log^2(2r))$ intersections](thm-rival-contact.md)
in a fixed complex neighborhood of the center interval, where
$r$ counts ordinary sign runs. Can one certify separation
at the prescribed center zero itself?
