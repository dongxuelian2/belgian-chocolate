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
   below uses [independent changes](../research/lem-independent-changes.md),
   [counting leaf lists](../research/lem-path-count.md) and
   [removing duplicate paths](../research/thm-quasi-search.md).
   It does not need the price or spectral estimates.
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
   step is unchanged.
   A [positive proportion of sizes](../research/thm-skipped-orders.md)
   is missed even allowing a small error. Missing a price does
   not imply multiple winners. Check [local inclusion](../research/thm-local-order.md),
   [one crossing](../research/thm-one-crossing.md) and the
   [four-group obstruction](../research/thm-four-gap.md) before
   attempting a tie argument.

## Open question · Printing the exact winning tree

The [exact selector](../research/thm-bit-selector.md)
takes $\exp(O(\log^5(n+1)))$ bit operations for a single
isolated real solution representing all outputs. To print the tree
as ordinary bits the same work suffices up to $O(\log^5(n+1))$
nonadaptive integer signs. Their bit cost still leaves a general
bound of $2^{O(n)}$ in polynomial working space.

Read [the separation estimate](../research/lem-tree-separation.md)
and [the comparison circuits](../research/thm-tree-circuits.md).
One possible next target is separation using only the trees
left after screening. The [interval certificates](../research/thm-center-intervals.md)
cover $(-1,1)$ outside a union of intervals of arbitrarily
small total length. The case of the prescribed
center remains unresolved even for a single exchange of splits.

For a sufficient separation target, consider just the list from
[T-QUASI-SEARCH](../research/thm-quasi-search.md) at $E=O(m^{-4})$.
A certified bound $|G(P)-G(Q)|\ge 2^{-b(m)}$ whenever two listed
values differ, with computable $b(m)=2^{o(m)}$ obtainable in
subexponential time, would suffice by [tree evaluation](../research/thm-tree-bits.md).
Control of the conditioning of each tree's system alone does not
give this pairwise bound.

## Open question · Uniqueness at a prescribed even cap

The [consecutive certificates](../research/thm-even-range.md)
now reach 4096. The next even cap is 4098. To extend this check
use the [conditional charges](../research/lem-conditional-charges.md)
and recheck the upper bound for every split outside the list.
The closest comparison in the range from 88 to 4096 exchanges
$15/56$ and $76/87$ at 3152.
At every cap $2m\ge4096$ keep the
[compulsory prefix](../research/lem-forced-prefix.md) of 1860 splits.
It applies even at sizes skipped by pricing.
At [every even cap](../research/thm-sorted-halves.md), a
winner is determined by the multiset of distances of its
splits from the midpoint. Ties with the same multiset,
including any purely reflected exchange, are excluded.

For large $m$ consider two trees with $G\ge G_m-m^{-3}$.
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
