# Resuming the fixed-order problem

[PR 1](https://github.com/dongxuelian2/belgian-chocolate/pull/1) · [Research map](../main.md) · [Verification guide](RUNNING.md) · [Workflow](../AGENTS.md)

The proofs are written in English. The classification of every
order uses both analytic arguments and finite certificates.
PR 1 is merged. Check the diff and open PRs before integrating
further work. Start a fresh research note
under [drafts](../drafts/README.md) for new arguments.

## Even-order checkpoint

The branch `proof/even-extrema` starts at `bed8c8a`. Work from the
branch tip to include the extensions. The new material consists of
written arguments. The lightweight checks below do not independently
verify these proofs. The three original targets have different outcomes.

| Target | Current result | First outstanding step |
|---|---|---|
| Second term of $\delta^*-\delta_n^*$ | [T-SECOND-TERM](../research/thm-second-term.md) gives $\mathcal C/n+\mathcal D/n^{4/3}+O_\eta(n^{-3/2+\eta})$ for every $\eta>0$, with $\mathcal D<0$ on both parities. It also gives the inverse expansion. | For review, check the half weights at both endpoints and the passage from a priced minimum to an exact leaf count. |
| Subexponential bit complexity | [T-BIT-SELECTOR](../research/thm-bit-selector.md) gives a quasipolynomial bit bound with all answers represented by one isolated real solution. | Include the integer sign costs when printing the winning tree as a binary word. |
| Unique optimal configuration at every even order | [T-PERIODIC-ORDERS](../research/thm-periodic-orders.md) certifies $\Omega_\eta(M^{3/4-\eta})$ distinct sizes $m\in[M,2M]$ in polynomial bit time for every sufficiently large $M$. | Exclude a tie at the original center for a prescribed size missed by every price. |

Here $n=2m$ for the tree question, $m$ counts leaves and
$G(P)=\alpha(P)^2$ is squared height. Uniqueness refers to the
ordered tree, or equivalently to the relaxed maximizer up to
scaling and reversal. The counting algorithm takes $M$ and
returns a list of certified sizes. It need not cover a particular
input $m$. Read the [fixed-order table](../research/main-fixed-order.md#current-result)
before comparing running times.

## Where to start

Start with the [parity theorem](../research/thm-parity.md).
The last improving odd order is seven. The theorem classifies
all relaxed maximizing triples at every cap. The
[threshold table](../research/index-thresholds.md) specifies the
individual winners through cap 87. At larger caps the
[fixed-order guide](../research/main-fixed-order.md) gives exact
selection and approximation methods for the even representative.
The [structure guide](../research/main-structure.md) describes
the analytic and computational parts of the proof.

Use the [full class](../research/def-stabilization.md) with
arbitrary proper real numerator and an order **cap**. Keep
strict and relaxed feasibility separate. In the odd problem
$n=2m+1$, the preceding even cap is $2m$, the candidate
polygon has $M=m+1$ leaves and $d=m+2$ vertices. Reading
in increasing segment coordinate $t$ reverses polygon order.
The odd and even rows of a pencil are the ends $r=0,\infty$
in $r=\eta/(1-\eta)$. They are at the same parameter.

## What can be used

| Task | Entry point and scope |
|---|---|
| Select an exact threshold | For $n\ge8$ take the best [ordered tree](../research/thm-tree.md) with $\lfloor n/2\rfloor$ leaves. Use the [low-order selectors](../research/index-thresholds.md#orders-one-through-nine) earlier. [T-COMMON](../research/thm-common-selector.md) is independent of the parity comparison. |
| Reconstruct a controller | Use the [polygon rule](../research/thm-tree-factors.md), [exceptional odd triples](../research/thm-exceptional-odd.md) and [equality cases](../research/thm-parity.md#all-equality-cases). [L-CLOSURE](../research/lem-closure.md) gives strict full-degree witnesses below the threshold. |
| Determine the first-order constant | [T-CONSTANT](../research/thm-leading-constant.md), [power saving](../research/thm-power-saving.md), [adjacent even increments](../research/thm-increment-limit.md) and [evaluation](../research/lem-constant-evaluation.md). The formula is independent of the finite thresholds. |
| Determine the second term | [T-SECOND-TERM](../research/thm-second-term.md) and [T-SECOND-BITS](../research/thm-second-bits.md). The coefficient is strictly negative on both parities. |
| Find a unique winning tree | [T-PERIODIC-ORDERS](../research/thm-periodic-orders.md) gives $\Omega_\eta(M^{3/4-\eta})$ for each $\eta>0$ in the count of certified sizes $m\in[M,2M]$. Every price winner is unique at its size by [L-PRICE-GAP](../research/lem-price-gap.md). |
| Avoid listing all ordered trees | [T-SEARCH](../research/thm-tree-search.md) screens the split sets. [T-CIRCUIT-SEARCH](../research/thm-circuit-search.md) gives a subexponential count of integer operations and signs. [T-PROFILE](../research/thm-profile-search.md) avoids tree lists at prescribed accuracy. |
| Check the parity proof | The [verification guide](RUNNING.md) lists dependencies and expected results for every range. The full replay computes all required enclosures from scratch. |

## Reviewing the classification

1. At an even cap [T-LIFT-EQUALITY](../research/thm-lift-equality.md)
   gives strict improvement and recovers all relaxed maxima.
   At 1, 3, 5 and 7 use [equality in the prefix bounds](../research/thm-exceptional-odd.md).
   Check the bounds on root parameters before assuming full degree.
2. At higher odd caps a [nonprimitive maximum](../research/thm-odd-structure.md#the-corrected-specification)
   reduces to the preceding even cap with at most one degree
   to spare. The key is excluding a primitive maximum **also in a tie**.
   The projections must disagree on a [prescribed length](../research/lem-parity-pencil.md#an-exact-sign-displacement).
   From 9 to 19 use [joint displacement](../research/thm-odd-nineteen.md),
   including inserted ears and two-slot edges.
3. From 21 onward use the [coefficient hull](../research/thm-coefficient-simplex.md)
   with the [limiting vertices](../research/thm-cancellation-edges.md#limiting-vertices)
   at the preceding height. Retain all factors before cancellation.
   [Pruning](../research/thm-pruned-angles.md) bounds each angle
   extreme. The [first chain](../research/thm-chain-ties.md)
   resolves 21 through 85 and identifies the even winners through 86.
4. From 87 onward the [height gap](../research/thm-height-gap.md)
   forces a minimum gain for *every* terminal split. Combining it
   with the [split price](../research/lem-high-split.md) bounds all
   possible vertices by [a finite list](../research/thm-split-universe.md).
   The tail $m\ge120000$ uses a direct estimate. The smaller
   sizes use integer counts and [certified tree values](../research/lem-structured-box.md).
5. For a subset of that list bound its height by the sum of
   [charges from any chain](../research/thm-split-interaction.md#a-bound-from-any-chain).
   This leaves 704 possible sizes. [Angle envelopes](../research/lem-angle-envelopes.md)
   and [branching on optional vertices](../research/thm-high-ties.md)
   exclude every remaining direction. This part needs no list
   of optimal even trees. Uniqueness at every even order remains open.

The [eventual plateau](../research/thm-odd-plateau.md) and its
[equality cases](../research/thm-odd-equality.md) have separate
analytic proofs independent of the finite certificates.

## Reviewing the even-order extensions

1. For the second term compare the [two flat contact costs](../research/lem-contact-cost.md)
   with the [physical corner](../research/lem-physical-sharp.md).
   Check the [subtraction at small denominators](../research/thm-farey-second.md),
   the [spectral input](../research/lem-inverse-average.md) and its
   [Sobolev form](../research/lem-sobolev-inverse.md). Use
   [T-PRICE-SECOND](../research/thm-price-second.md) and
   [T-SECOND-TERM](../research/thm-second-term.md) for the unsmoothed
   minimum and the prescribed budget. This proof is independent
   of the quantitative search and the finite parity checks.
2. The [count estimate](../research/thm-price-count.md) and
   [splice](../research/lem-price-splice.md) yield the
   [price defect](../research/thm-price-defect.md).
   Adding a [quadratic count penalty](../research/lem-block-modulus.md)
   gives the [first smaller lists](../research/thm-block-search.md).
   Use [cyclic extrema](../research/thm-prefix-return.md), the
   [rank bound](../research/lem-prefix-rank.md) and
   [constrained profile searches](../research/thm-prefix-search.md)
   for an alternative list proof. The quasipolynomial bound
   below uses [simultaneous exchanges](../research/thm-sparse-exchanges.md),
   [coding count differences](../research/lem-count-entropy.md) and
   [removing duplicate paths](../research/thm-quasi-search.md).
   It does not need the price or spectral estimates.
   The [space bound](../research/thm-space-search.md) uses a
   [recursive search](../research/thm-cut-search.md) with
   [band counts](../research/lem-band-counts.md) at increasing
   resolution, separately from the harmonic profiles.
3. For uniqueness start with the [price list](../research/thm-many-unique.md).
   The [short-window count](../research/thm-window-orders.md) gives
   the intermediate exponent $11/15-\eta$. The strongest count
   uses the [periodic average](../research/lem-periodic-average.md),
   [moment expansion](../research/lem-periodic-moments.md),
   [two wall positions](../research/thm-periodic-wall.md) and
   [simultaneous returns](../research/lem-curved-clocks.md).
   In [T-PERIODIC-ORDERS](../research/thm-periodic-orders.md)
   check the error at $Q=\lfloor M^{1/8}\log^{-4}(2M)\rfloor$
   against the spacing $Q^{-2}$. The algorithm from the first
   step is unchanged. A [short interval calculation](../research/thm-short-orders.md)
   gives the same density in every interval of length at least
   $M^{7/8}$ by using ratios of derivatives at its middle.
   The [row price](../research/lem-row-price.md) gives a separate
   [test of both incident positions](../research/thm-stable-arms.md).
   A [positive proportion of sizes](../research/thm-skipped-orders.md)
   is missed even allowing a small error. Missing a price does
   not imply multiple winners. Check [local inclusion](../research/thm-local-order.md),
   [one crossing](../research/thm-one-crossing.md) and the
   [four-group obstruction](../research/thm-four-gap.md) before
   attempting a tie argument.

## Open question · Printing the exact winning tree

The [exact selector](../research/thm-bit-selector.md)
takes $\exp(O(\log^3(n+1)))$ bit operations for a single
isolated real solution representing all outputs. To print the tree
as ordinary bits the same work suffices up to $O(\log^3(n+1))$
nonadaptive integer signs. Their bit cost still leaves a general
bound of $2^{O(n)}$ in polynomial working space.
The [count of candidates](../research/thm-sparse-exchanges.md)
uses at most $\log_2 m$ points per tree to meet every grid
interval with the specified pair of large local gains.

Read [the separation estimate](../research/lem-tree-separation.md)
and [the comparison circuits](../research/thm-tree-circuits.md).
One possible next target is separation using only the trees
left after screening. The [interval certificates](../research/thm-center-intervals.md)
cover $(-1,1)$ outside a union of intervals of arbitrarily
small total length. The case of the prescribed
center remains unresolved even for a single exchange of splits.
For each sufficiently large $m$ there are actual
[ties for first place](../research/thm-center-spacing.md)
on both sides of zero at distances $O(m^{-2/3})$.

For a sufficient separation target, consider just the list from
[T-QUASI-SEARCH](../research/thm-quasi-search.md) at $E=O(m^{-4})$.
A certified bound $|G(P)-G(Q)|\ge 2^{-b(m)}$ whenever two listed
values differ, with computable $b(m)=2^{o(m)}$ obtainable in
subexponential time, would suffice by [tree evaluation](../research/thm-tree-bits.md).
The [logarithmic equations](../research/thm-log-inverse.md)
have inverse norm $O(m)$ on the mesh family by the
[inverse formula](../research/lem-contour-inverse.md) and
[mark separation](../research/lem-mesh-marks.md). Control of
each system alone does not give this pairwise bound.

## Open question · Uniqueness at a prescribed even cap

The [consecutive certificates](../research/thm-even-extension.md)
now reach 8192. The next even cap is 8194. To extend this check
use the [conditional charges](../research/lem-conditional-charges.md)
and recheck the upper bound for every split outside the list.
The closest comparison in the range from 88 to 4096 exchanges
$15/56$ and $76/87$ at 3152. From 4098 through 8192 the
closest pair exchanges $119/179$ and $73/128$ at 6876.
At every cap $2m\ge4096$ keep the
[compulsory prefix](../research/lem-forced-prefix.md) of 1860 splits.
The [larger prefix](../research/thm-even-extension.md#a-common-part-at-all-larger-sizes)
of 3990 splits applies from cap 8192 onward. Both apply even
at sizes skipped by pricing.
At [every even cap](../research/thm-sorted-halves.md), a
winner is determined by the multiset of distances of its
splits from the midpoint. Ties with the same multiset,
including any purely reflected exchange, are excluded.

For any surviving pair with $r$ sign runs the
[controller comparison](../research/thm-controller-crossings.md)
gives at most $r-2$ positive agreements with multiplicities.
This number also bounds a [joint count](../research/thm-overlap-zeros.md)
including stationary common marks between opposite runs.
For large $m$ it includes additional nonreal equalities of
the rational maps [outside a thin tube](../research/thm-complex-agreements.md).
With three runs a hypothetical contact at zero has
[order at most two](../research/thm-three-runs.md).
Through six runs its [order is at most $r-1$](../research/thm-run-jets.md).
At equality in this last bound a small negative shift selects the
leftmost run and a small positive shift the rightmost run, within
the pair. A strict order of the controllers is compatible with
the two free gains.

The [arithmetic comparison](../research/thm-passport-separation.md)
bounds the required precision by the two multiplicity lists.
At degree $d$ the parameter $4\delta^2-2$ has no denominator
prime $\ge d$. A [prime test](../research/thm-prime-test.md)
can exclude a proposed tie, but one must include the possible
three-value maps in the exceptional reductions. The degree
and denominator bounds alone allow common factors.
The [pole count](../research/thm-pole-degree.md) is the sharper
degree test. Through six leaves the [grouped coefficients](../research/thm-tree-orbits.md)
are generated by the parameter. One must still distinguish
different conjugate roots when several ordered words have
the same passport.

For fixed $r$ and large $m$ the
[Taylor coefficients of a controller](../research/thm-controller-gap.md)
through degree $r-2$ at one separate ties by a power of $m$.
The [height jet bound](../research/thm-height-jet-gap.md)
for $r\le6$ also controls almost equal lower derivatives.
The [central inverse sheet](../research/lem-central-sheet.md)
gives a different bound for
[unrestricted run count](../research/thm-rival-contact.md).
For a pair in the $m^{-3}$ neighborhood at zero, at large
sizes, the contact bound and even the number of intersections
throughout a fixed neighborhood of the real interval are
$O(r^2\log^2(2r))$. An isolated crossing at zero is compatible
with all these conclusions.
For pairs differing by $h$ exchanges, the
[log root displacements](../research/thm-rival-gaps.md)
at the two extremal gaps are of magnitude at least
$c h^{7/6}m^{-19/6}$. These estimates allow equality
of the heights themselves.

For large $m$ consider two trees with $G\ge G_m-m^{-3}$.
[Restoring both counts](../research/lem-remote-repair.md)
on common branches shows that if $h=1$, the two parent
midpoints must be at least $c m^{-2/3}$ apart.
At general $h$ the [branch comparisons](../research/thm-rival-fans.md)
also give [bounds on changes near 0 and 1](../research/lem-end-crowding.md).
[Incident order](../research/thm-incident-order.md) rules out
opposite changes with a shared endpoint of the parent intervals.
[Mirror order](../research/thm-mirror-order.md) forces each reflected
left split into the right half of the same tree. Between two trees
the reflection conclusion applies outside the stated central interval.
For exact winners at sufficiently large sizes,
[integral reflections](../research/thm-reflection-order.md)
also determine the allocation of the incident splits from
their total at every vertex. For the quantifiers, combine
[small circles](../research/lem-small-circles.md) with the
finitely many [fixed circles](../research/lem-fixed-circle.md)
left over. The threshold is not explicit. The finite search
checks every reflection independently. The
[equivalent address rules](../research/lem-turn-words.md)
give both orientations of inclusion along each side.
They still leave incomparable pairs of splits.

For the scale of any such exchange see
[the common split threshold](../research/thm-split-threshold.md).
Two different positions or counts can be compared by
[aligning their parent columns](../research/lem-aligned-rows.md).
At a rational limiting ratio this gives the
[switch of a periodic problem](../research/lem-periodic-splits.md).
On either side of the relative boundary band the choice is
forced even at a skipped count. Inside the band this comparison
does not determine the sign of a height difference.

Start with two distinct winners differing by one removed split
and one added split at separate vertices. The
[one-crossing theorem](../research/thm-one-crossing.md) and
[slope estimate](../research/lem-crossing-gap.md) control the
crossing but allow its location to be zero. For larger differences
check the [cyclic prefix criterion](../research/thm-prefix-return.md)
and [turn separations](../research/lem-rival-distance.md).
For ordered lists the [ordered-prefix argument](../research/thm-prefix-crossing.md)
gives a positive slope difference. The
[global test](../research/thm-global-crossing.md) gives a single
crossing even for interlaced changes. At equality the two
[positive controllers](../research/thm-cyclic-marks.md) are
strictly ordered on the positive real axis. The problem leaves
their values free. When the ordinary prefixes have both signs,
common marked roots in the two extremal gaps move oppositely.
A general proof must also handle unordered prefixes and any
finite range excluded by eventual estimates. Do not assume
[nested winners](../research/fail-greedy.md) or that the
[price list reaches every size](../research/thm-skipped-orders.md).

## Checks and local experiments

Run from the repository root.

~~~sh
git status --short --branch
python3 run.py check
git diff --check origin/main
~~~

The lightweight check covers links, headers, dependencies,
the arithmetic at six and seven, the mixed derivative and
scalar inequalities used in the parity proof.
For the complete parity calculation follow the
[full replay instructions](RUNNING.md#infinite-range-and-full-replay).
A successful run checks the finite inequalities. The analytic
reductions require mathematical review.

Keep new experiments separate from trusted dependencies.
Record exact arithmetic and the domain checked in the owning
node before using a finite conclusion in another proof.
