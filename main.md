# Fixed-order stabilization · Research map

Start with the [definitions](research/def-stabilization.md).
The [compactness lemma](research/lem-closure.md) proves that each
strict feasible set is an open interval and specifies how to
handle limits at a degree cap. The
[odd-part projection](research/lem-odd-part.md) is shared by all
the routes below. The [fixed-order guide](research/main-fixed-order.md)
gives a direct route to an exact answer at any cap.
By the [parity theorem](research/thm-parity.md), the last odd
improvement is at seven. From eight on, $2m$ and $2m+1$
share a threshold and the same maximizing trees.
The [handover](docs/HANDOVER.md) records the current boundaries
of the results and the next checks.

| Target | Result | Further question |
|---|---|---|
| [All fixed orders](research/main-fixed-order.md) | [One selector for both parities](research/thm-common-selector.md), [quasipolynomial enumeration](research/thm-quasi-search.md) and [a quasipolynomial bit algorithm for an isolated solution](research/thm-bit-selector.md) | Can one print a winning tree in subexponential bit time including [integer signs](research/thm-tree-circuits.md)? |
| [Charles–Boston configurations](research/main-structure.md) | [The even factor family](research/conj-configuration.md), [the four exceptional odd caps](research/thm-exceptional-odd.md) and [unique even winners through 8192](research/thm-even-extension.md) | Is the maximizing ordered tree unique also at every larger [skipped size](research/thm-skipped-orders.md)? |
| [Order six](research/main-six.md) | [Exact lower](research/con-order-six.md) and [upper](research/conj-six.md) bounds for the full class and a [linear distance bound](research/thm-linear-stability.md) | What is the sharp constant for the distance to the two limits? |
| [Order versus accuracy](research/main-asymptotic.md) | [Two-term expansion and inverse](research/thm-second-term.md), [sign of the correction](research/lem-second-sign.md) and [adjacent increments with an error bound](research/thm-local-price.md) | What happens at scale $n^{-3/2}$? |

## Reading the results

- For a self-contained short calculation, follow the
  [sixth-order route](research/main-six.md). The other low orders are
  in the [threshold index](research/index-thresholds.md).
- For the even theorem follow the
  [four proof steps](research/main-structure.md#proof-routes).
  That proof uses neither the odd-order calculations at five and
  seven nor the subsequent rate analysis.
- For both parities start with [the complete classification](research/thm-parity.md).
  The [finite reduction](research/thm-split-universe.md) and
  [angular comparison](research/thm-high-ties.md) cover the
  range beyond the table. Use the [replay guide](docs/RUNNING.md)
  for the computer-assisted steps.
- For the [all-caps correction](research/thm-all-caps.md), compare
  the [rank bound](research/lem-boundary-rank.md) with the
  [odd-case lower bound](research/thm-odd-structure.md). Alternatively
  test a single projected map by [linear inequalities](research/thm-odd-lift.md).
- For the leading term follow the [price proof](research/thm-price-limit.md)
  and the [passage to a fixed budget](research/thm-leading-constant.md).
  For the correction read the [finite part](research/thm-farey-second.md),
  [physical price expansion](research/thm-price-second.md) and
  [proof at fixed order](research/thm-second-term.md).
- For uniqueness, the [conditional split bounds](research/lem-conditional-charges.md)
  give a [consecutive range](research/thm-even-extension.md) even after
  the first failure of greedy refinement. At large orders see the
  [price gap](research/lem-price-gap.md),
  [periodic count](research/thm-periodic-orders.md),
  [incident splits](research/thm-incident-order.md),
  [reflection at every fork](research/thm-reflection-order.md),
  [the limiting cost of an individual split](research/thm-split-threshold.md),
  [cyclic comparison](research/thm-prefix-return.md),
  [common roots](research/thm-cyclic-marks.md) and
  [crossings for ordered lists](research/thm-global-crossing.md).
- For the [reported configurations](research/index-candidates.md),
  distinguish the multiplicity lists, actual witnesses and optimality.
  At cap twenty the [worked example](research/con-twenty.md) and
  [Figure 1](research/fail-twenty-row.md) use different lists.
  [Two new witnesses](research/con-improvements.md) improve the
  old entries at twelve and twenty. The [exhaustive comparison](research/thm-even-twenty.md)
  is a separate computer-assisted result.

## Literature by task

- [Charles and Boston](docs/REFERENCES.md#cb), §§5–7, give the
  specification and original quantifiers.
- [Ji, Wang and Yu](docs/REFERENCES.md#jwy), §6, compare numerator
  classes. Their §§3–4 give the balanced domain and monodromy
  argument used as starting points for the finite-order analysis.
- For the disk and unrestricted problem also see
  [Bergweiler and Eremenko](docs/REFERENCES.md#be) and
  [Liu](docs/REFERENCES.md#liu).

[Full bibliography](docs/REFERENCES.md) · [Research workflow](AGENTS.md) · [PR draft template](drafts/README.md) · [Checks and coverage](docs/RUNNING.md)
