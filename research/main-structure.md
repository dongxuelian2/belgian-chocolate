# Algebraic configurations at fixed order

[Research map](../main.md) · [Thresholds and witnesses](index-thresholds.md) · [Candidate table](index-candidates.md)

## Target

Does the factor family of [Charles and Boston](../docs/REFERENCES.md#cb)
always contain a quasi-stable optimum under the full degree cap?
At an even cap is the normalized, oriented maximizer unique?

## Current Result

The [full classification](thm-parity.md) gives the exact answer.
The factor family contains an optimum at **every cap except
1, 3, 5 and 7**. At those four orders the
[positive maximizer](thm-exceptional-odd.md) is unique up to
scale. At [even caps](conj-configuration.md) every relaxed
maximum has the specified form up to scaling and reversal.

Every even cap strictly improves on the preceding odd one.
For every $m\ge4$ the odd cap $2m+1$ has exactly the threshold
of $2m$. Its relaxed maximizers are precisely the preceding
ones with a common nonzero quasi-stable factor of degree at most
one. This is a computer-assisted theorem in the full proper class.
The [eventual plateau](thm-odd-plateau.md) and its
[equality cases](thm-odd-equality.md) also have independent
analytic proofs.

Uniqueness of the ordered winner holds [through 4096](thm-even-range.md)
and, for every $\eta>0$, at [a further $\Omega_\eta(M^{3/4-\eta})$ sizes](thm-periodic-orders.md)
$m$ in every sufficiently large interval $[M,2M]$.
Every size reached by a maximizing price for squared height
has [a single winner with a gap](lem-price-gap.md). A
[positive proportion](thm-skipped-orders.md) of sizes is
missed by all such prices.
At large sizes all possible disagreements lie on the same
[limiting split boundary](thm-split-threshold.md). It depends
on the ratio of the parent denominators as well as the location
and size of the split. It leaves the choice at the boundary open.

## Proof Routes

Read the following steps in order for the even-cap proof.

1. [Compactness and reversal](lem-closure.md) handle gain signs and
   missing leading terms. [Projection](lem-odd-part.md) takes the
   odd parts of $x,a_\delta(-s)y,a_\delta(-s)z$. This gives a
   real-rooted problem of roughly half the degree.
2. [Segment maps](def-three-fibers.md) record degree loss as points
   at an endpoint. [Infinitesimal variation](lem-variation.md)
   leaves at most one critical point outside the three marked fibers.
3. [A trace estimate](lem-cusp.md) and [the outer face](lem-face.md)
   locate the nonreal one-point when $\alpha\ge4$. The elementary
   [eighth-order analysis](thm-eight.md) supplies this cutoff.
   [T-SEGMENT-MAX](thm-segment-max.md) handles the smaller caps
   separately and forces full degree and the two endpoint values.
4. [Reconstruct the specified triple](conj-configuration.md).
   [Recovering the discarded parts](thm-lift-equality.md) classifies
   every limiting triple and gives $\delta_{2m-1}^*<\delta_{2m}^*$.

For computation, use the [fixed-order guide](main-fixed-order.md).
Before screening, the [tree formula](thm-tree.md) and its
[polygon rule](thm-tree-factors.md) give at most
$\frac1m\binom{2m-2}{m-1}$ ordered systems at cap $2m$.
The rule [distinguishes the two degree-twenty lists](fail-twenty-row.md)
in the Charles–Boston preprint. Each tree gives a distinct
[strict local maximum](thm-linear-stability.md) in the normalized
relaxed class. The distance to the set of global maxima is comparable
to the parameter gap at each fixed even cap.

For even caps through twenty the
[computer-assisted comparison](thm-even-twenty.md) gives a unique
maximizing tree. The [next comparison](thm-twenty-one.md) gives
uniqueness at twenty-two. A [split chain](thm-chain-ties.md)
extends uniqueness through 86. [Charging a split after specified
omissions](lem-conditional-charges.md) extends the comparison
[through 4096](thm-even-range.md), including 112 steps where
the new winner drops at least one previous split. A
[fixed set of 1860 splits](lem-forced-prefix.md) occurs in
every winning tree from cap 4096 onward.
This includes a reference tree on which the
[range of possible tips](lem-tip-span.md) and the
[payoff on a reflected slit](lem-reflected-bank.md)
can be bounded explicitly. As a result, [every winner at
every even order](thm-sorted-halves.md) contains the reflection
of every one of its left splits on the right.
The two smaller calculations use a [relative error test](lem-tree-box.md)
for each candidate. The [smaller cases](thm-ten-twelve.md) also
have explicit [tables of centers](index-tree-boxes.md).
The [improvements at twelve and twenty](con-improvements.md)
have direct contraction certificates independent of the exhaustive
comparison. [Neither old pattern](fail-reported-optima.md) can be
rescued by reordering its factors.

For odd caps, first [classify equality at 1, 3, 5 and 7](thm-exceptional-odd.md)
by the saturated coefficient inequalities. At all higher odd
orders assume a primitive maximum, including a possible tie.
The following arguments restrict and then exclude it.

- The [cross product](lem-boundary-rank.md) bounds the kernel
  dimension for any fixed boundary factors. Three
  [parity minors](thm-odd-structure.md) give the opposite root
  bound. Together they yield a square determinant system for
  all primitive odd maxima.
- For a given segment map of full degree, the
  [linear lifting test](thm-odd-lift.md) characterizes when the
  preceding odd cap suffices. Its number of unknowns is the
  number of critical points outside the three fibers.
- The [pencil of projections](lem-parity-pencil.md) has a
  fixed sign disagreement. A [superlevel component](lem-superlevel-tree.md)
  determines the common tree. [Cancellation](lem-pencil-cancellation.md)
  forces an even multiple. Otherwise [one moving root per run](lem-moving-root.md)
  and [signed stationarity](thm-odd-tree.md) fix the multiplicities.
- Under this hypothesis [neither end projection
  cancels](lem-pencil-ends.md). The [inverse velocity identities](thm-pencil-residues.md)
  combine all the stationarity conditions into one affine
  function and a rational function with positive real residues.
  The [quadratic projections](lem-ordered-slopes.md) give an
  ordering of the ratios at every interior fixed position.
- Above the preceding even level the whole component is a
  [cone on a simplex](thm-component-simplex.md). On the face
  fixing the endpoints the [joint mark bound](lem-mark-frontier.md)
  controls the displacement of several roots at once. Use the
  [displacement test](lem-odd-displacement.md) and
  [ear limits](lem-ear-insertion.md) for a common proof of the
  [first six ties](thm-odd-nineteen.md). Independent determinant
  proofs are available at [nine](thm-nine.md) and
  [eleven](thm-eleven.md). The latter uses
  [one-gap bounds](lem-one-gap.md) on the fixed clusters.
- At fixed level the [convex hull of the coefficient pairs](thm-coefficient-simplex.md)
  is an affine simplex. At the preceding even threshold keep
  the pairs before cancellation. The [degree-loss segments](thm-cancellation-edges.md)
  are disjoint edges of both the coefficient hull and the
  [closed topological simplex](thm-closed-simplex.md). The
  [phase test](lem-phase-hull.md) uses the limiting vertices
  to exclude a whole tree at once, as [at order 21](thm-twenty-one.md).
  From this order on the [angle extremes](thm-ear-angles.md)
  occur among the end losses and the slots facing ears.
  This uses the [bank bound](lem-bank-bound.md) and the
  [weight of the real one-points](lem-angle-weight.md).
  [Pruning each ear](thm-pruned-angles.md) bounds both
  extremes. A [chain of charges](lem-chain-screen.md) from
  [interacting splits](thm-split-interaction.md) and a
  [uniform split bound](lem-split-price.md) excludes whole
  families before the angle test. The [finite comparison](thm-chain-ties.md)
  covers every odd cap from 21 through 85.
- For [all odd caps from 87](thm-high-ties.md) use the
  [inclusion in a tree domain](lem-component-domain.md).
  Its [Cauchy transform](lem-projection-motion.md) controls
  both projections away from two short exceptional sets.
  Local inversion on a slit value plane gives the
  [necessary height gap](thm-height-gap.md). In particular
  each terminal split must have appreciable gain.
  An [upper bound on this gain](lem-high-split.md) gives
  [2389 possible splits](thm-split-universe.md), including
  their ancestors. Use a [structured inverse test](lem-structured-box.md)
  for the tree equations and [bounds on whole families](lem-angle-envelopes.md)
  to complete the angle comparison. The [replay](../docs/RUNNING.md)
  needs no list of high-order winners.

For uniqueness beyond the table, there are four further routes.

- [Strict interaction](thm-split-interaction.md) forces a
  [gap at a fixed price](lem-price-gap.md). Track one
  [end branch](thm-many-unique.md), then [several rational
  vertices](thm-unique-orders.md). For a first improvement use
  [changes of the side trees](lem-fan-transport.md) and
  [the marginal kernel](lem-wall-kernel.md) for a
  [quadratic approximation in time](lem-window-quadratic.md).
  Count [nearly simultaneous changes](lem-ratio-lattice.md)
  to obtain the [short-interval bound](thm-window-orders.md).
  The stronger [count on the entire price range](thm-periodic-orders.md)
  uses [periodic cells](lem-periodic-row.md), a
  [local field comparison](lem-cell-field.md) and
  [averaging over cells](lem-periodic-average.md). The
  [first three moments](lem-periodic-moments.md) give a
  [common nonlinear correction](thm-periodic-wall.md).
  Its curvature controls [simultaneous transitions](lem-curved-clocks.md).
  The [paired rounding calculation](lem-paired-walls.md)
  also gives the [lower bound on skipped sizes](thm-skipped-orders.md).
  A separate [comparison on a common local grid](lem-aligned-rows.md)
  gives a [continuous threshold for individual splits](thm-split-threshold.md).
  Its values at rational ratios are given by
  [periodic switches](lem-periodic-splits.md), including
  explicit formulas for the first two.
- Within a single tree, [polarization](lem-fan-polarization.md)
  orders [successive side trees after reflection](thm-fan-order.md).
  For two trees use [translation](lem-fan-shift.md) for
  [interlacing](thm-fan-interlace.md), and
  [mixed split estimates](thm-two-split-size.md) for
  [local inclusion](thm-local-order.md). The
  [one-step bound](thm-one-step.md) controls the integer
  lengths of the two arms at small rational vertices.
  The [two leading sine coefficients](lem-fan-moments.md)
  give the [favored center](lem-wall-center.md) for a fixed
  total. The [strict derivative at the middle](lem-midpoint-slope.md)
  then fixes the [order at every vertex](thm-incident-order.md),
  including an exact allocation rule for $q\le c\sqrt m$.
  Comparing the [fields at reflected points](lem-mirror-fields.md)
  gives [inclusion of the reflected left half in the right](thm-mirror-order.md)
  with a surplus of $\Omega(m)$ right splits for large $m$.
  For exact winners at all sufficiently large sizes the
  [same ordering at every fork](thm-reflection-order.md)
  gives the allocation of incident splits at **all** denominators.
  The argument uses [integral circle reflections](lem-farey-reflection.md),
  [small circles](lem-small-circles.md) and the
  [comparison at a fixed circle](lem-fixed-circle.md).
  Equivalently the [turn words](lem-turn-words.md) are closed
  under replacing $1$ by $0$, deleting $0$ and replacing
  $010$ by $11$. The side trees are nested in both orientations.
- [Move the center](lem-tree-germs.md). A permutation
  argument and [separation of jets](lem-jet-separation.md)
  control the [exceptional set](thm-center-exceptions.md).
  An [interaction formula](lem-center-kernel.md) and
  [uniform estimates](thm-center-uniform.md) give a
  [common list](thm-center-search.md) and
  [interval certificates](thm-center-intervals.md).
  If one difference is entirely to the right of the other,
  there is [at most one crossing](thm-one-crossing.md)
  with [a quantitative slope bound](lem-crossing-gap.md).
- At the original center use the [mixed derivative](lem-turn-monge.md)
  to [exchange four groups](thm-four-blocks.md). The balanced
  alternating pattern there is impossible even for
  [sufficiently close competitors](thm-four-gap.md). More generally
  [the highest and lowest prefix differences](thm-prefix-return.md)
  each occur just once around the cycle of exclusive splits. A
  repeated extremum costs a power of the size by the
  [distances between opposite turns](lem-rival-distance.md).
  This [limits the number of ties](lem-prefix-rank.md) and gives
  [a unique nearby crossing](thm-prefix-crossing.md) when
  the sorted lists are coordinatewise ordered.
  At the two extremal gaps the
  [common marked roots](thm-cyclic-marks.md) move in opposite
  directions. At an exterior extremum the comparison orders the
  gains at every positive argument. The [ratio of two opening
  derivatives](thm-global-crossing.md) extends the single crossing
  to the entire center interval for ordered winners, including
  interlaced changes. The stronger
  [quasipolynomial bound on all ties](thm-quasi-search.md)
  follows from a [separate interaction comparison](lem-independent-changes.md).

## Obstructions

The unrestricted theorem gives no fixed-degree extremizer.
Projection alone can lose both properness and the monic normalization.
The two endpoint values in step 3 resolve these issues.
A proof that the family contains an optimum does not certify a
particular [reported configuration](index-candidates.md).

## Next Steps

Beyond 4096, at a skipped size, can the single crossing for two ordered
lists occur **at zero** for two winners? Even one exchange of
splits incomparable by the reflection rules gives this question.
At large sizes both splits must be in the same shrinking band
of [normalized costs](thm-split-threshold.md).
The cyclic criterion
still permits even the two consecutive positive and two consecutive
negative steps of $++--$. The [failure of greedy refinement](fail-greedy.md)
precludes assuming a nested sequence of winners.
