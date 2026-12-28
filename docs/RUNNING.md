# Verification guide

[Research map](../main.md) · [Workflow](../AGENTS.md)

Run from the repository root with Python 3.10 or later. The lightweight checks, `early` and `twenty-one` use the standard library. All checks run offline once their dependencies are installed.

| Command | Coverage |
|---|---|
| `python3 run.py check` | Run the five lightweight checks listed below. |
| `python3 run.py map` | Check the [map](../scripts/check_map.py), local Markdown links, simple heading anchors, topic sections, four-field headers, direct dependency links, unique IDs and acyclicity. |
| `python3 run.py six` | Check the [root brackets and polynomial identity](../scripts/check_six.py) from [C-SIX](../research/con-order-six.md). |
| `python3 run.py seven` | Check the [tangency bracket and sign tables](../research/lem-seven-sign.md) with [rational interpolation](../scripts/check_seven.py). |
| `python3 run.py split` | Expand the two [mixed derivative numerators](../research/thm-split-interaction.md#sign-and-integration) exactly by [finite differences](../scripts/check_split.py). Expect 230 and 276 positive coefficients, with all others zero. |
| `python3 run.py estimates` | Replay [scalar inequalities](../scripts/check_estimates.py) for the [angle weights](../research/lem-angle-weight.md), [height gap](../research/thm-height-gap.md) and [split prices](../research/lem-high-split.md) with rational series bounds. |

For the six [odd plateaus from 9 to 19](../research/thm-odd-nineteen.md)
run `python3 run.py early`. The [integer replay](../scripts/check_early.py)
regenerates the full even levels through ten leaves, checks the
required axes and paired marks, and ends with
`PASS odd caps 9 through 19 52 143 51 25 9732`.

The extended command `python3 run.py twenty-one` certifies
[orders 21 and 22](../research/thm-twenty-one.md) from scratch. It runs
the [tree comparisons](../scripts/tree_centers.py) through 11 leaves
using up to eight workers, then the [vertex tests](../scripts/check_twenty_one.py).
It ends with `PASS caps 21 and 22`, 16,796 trees at the last level,
440 ordinary vertices and 20 unreduced ear limits.

The separate [chain comparison](../research/thm-chain-ties.md)
requires NumPy and python-flint. One tested environment uses
Python 3.13, NumPy 2.5.5 and python-flint 0.9.0.

~~~sh
python3 -m venv .venv
.venv/bin/python -m pip install numpy python-flint
.venv/bin/python run.py parity
~~~

The [program](../scripts/check_parity.py) uses up to eight workers.
It checks 194 prefix charges, then one row for each $10\le m\le42$
in worker completion order. The final line is
`PASS m=10 to 42 with totals 15816 7077 40035 146`.
NumPy supplies guesses. [The acceptance tests](../scripts/marked_boxes.py)
use real ball arithmetic, including the matrix inverse. The proof
explains the screen, the contraction test and the treatment of
cancellation limits.

## Infinite range and full replay

The [high-order calculation](../research/thm-high-ties.md)
uses the same Python packages, a 64-bit Linux environment,
GNU C++17 with libquadmath and the FLINT development files
with Arb support. The tested native libraries are GCC 16.2
and FLINT 3.6. The compiler must find `flint/arb.h` and
link `-lflint -lquadmath`. The Python wheel alone does not
provide these development files. Set `CXX` to select the
compiler executable and `CHOCOLATE_WORKERS` to change the
default of up to twelve simultaneous native checks.

~~~sh
.venv/bin/python run.py uniform
~~~

The [driver](../scripts/check_uniform.py) compiles a temporary
shared library in `build/` and reads the entire
[split order](../scripts/height_chain.txt). It recomputes the
[set of 2389 fractions](../research/thm-split-universe.md)
and its count bound up to 119999. The higher tail is analytic.
To repeat just this count, use
`.venv/bin/python scripts/split_prices.py`. The uniform check
also verifies the height conversion bound and the chain
prefixes. For the remaining families it computes the
[angle envelopes](../research/lem-angle-envelopes.md),
including both directions and every necessary branch.
There are 704 surviving sizes after the first screening.
For the grouped calculation see the [totals by batch](../research/thm-high-ties.md#replay-totals).
The final two lines are

~~~text
PASS angular bounds 704 15234 13222 47993831739 11
PASS all odd caps from 87
~~~

The [mixed precision iteration](../scripts/height_mixed.hpp)
finds centers and two columns with the
[structured solver](../scripts/height_seed.hpp). The
[native test](../scripts/height_boxes.cpp) verifies the
[contraction and inverse bounds](../research/lem-structured-box.md)
with [integer error bounds](../research/lem-integer-box.md)
in the pair loop and Arb enclosures in each row. Candidate
selection and the final angular inequalities use integer arithmetic.
The program does not read previous outputs or local search data.

Run `.venv/bin/python run.py native` for a
[cross-check](../scripts/check_native.py) of all output intervals
on 66 trees through 512 vertices at each of the two height
precisions, plus two malformed inputs.
This is a regression test. The proof of the error bounds is
independent of the sample. Set `CHOCOLATE_REFERENCE=1` for the
`even`, `even-extension` or `uniform` command to use binary128 refinement and
direct Arb evaluation of all pairs instead.

## Even winners through 4096

With the same compiler and packages run
`.venv/bin/python run.py even` for the
[comparison from 88 through 4096](../research/thm-even-range.md).
This checks the [2600 initial splits](../scripts/even_chain.txt),
recomputes the rest of the size-7000 list, bounds the height
ceiling and certifies 4039 prefixes. The [program](../scripts/check_even.py) then bounds
all competitors using [conditional charges](../research/lem-conditional-charges.md).
Expect the following lines after the prefix checks.

~~~text
forced prefix 1860 7220951907 7090360092 130591815
conditional increments 275 394 705
components 2341 158 10 outside charge 5750397268
tree comparisons 650 402 2455 43
closest gap 1224 468236 468806 19/35 4/35 (12706927640058266, 12706927640058551) (12706927639589745, 12706927639590030)
closest gap 3152 7023 7594 76/87 15/56 (12733332575336871, 12733332575337157) (12733332575329563, 12733332575329848)
nonnested steps 112 (164, 1) (1138, 3)
integral reflections 2048 2047 27933
turn words 2047 242 9102
PASS unique even winners 88 4096 2005
~~~

[The circle test](../scripts/reflection_order.py) covers the
2048 winning sets, 2047 distinct selected splits and 27933
implications between paired splits. It separately checks 9102
implications under the [three rules](../research/lem-turn-words.md)
for the 2047 split addresses, of maximum length 242.
The output `build/even-winners.tsv` gives the cap, lower and
upper endpoints of the winning log height, the upper bound on
all other log heights, and the deleted and inserted mediants
relative to the previous winner. A dash denotes the empty set.
All three height columns use $10^{-16}$ as the unit for
$g=\log(\alpha/\sqrt3)$. Start with the first 42 entries of
[the earlier list](../scripts/split_chain.txt) at cap 86.
The even and high odd comparisons each build and certify
their own ordered list.

## Even winners from 4098 through 8192

With the same dependencies run
`.venv/bin/python run.py even-extension`. The
[comparison](../research/thm-even-extension.md) starts from the
first 1860 earlier splits and the
[new list](../scripts/even_extension.txt). It reconstructs all
8054 prefixes, certifies the outside bound, checks conditional
charges and compares all survivors. Allow several hours for
this replay. The number of threads is set by `CHOCOLATE_WORKERS`.
No files from the earlier runs are required.

~~~text
forced prefix 3990 166057344633 164719522539 1337822094
closest gap 6876 26840 26842 119/179 73/128 (1274266872971867586, 1274266872971867587) (1274266872971840745, 1274266872971840746)
nonnested steps 169 (6854, 3)
integral reflections 2048 4095 74382
turn words 4095 385 20264
PASS unique even winners 4098 8192 2048
~~~

The height columns in `build/even-extension.tsv` use units
of $10^{-18}$ in $g$. The first row contains all winning splits
at 4098. Later rows specify changes relative to the previous row.

## Pricing at cap 6876

Run `python3 run.py pricing-6876` with the dependencies for
`even-extension`. The [checker](../scripts/check_6876.py) rebuilds
the [four trees](../research/calc-pricing-6876.md), certifies their
log heights and checks the threshold gap between the two trees
at cap 6876. It needs no previously generated files. The global
upper bound at 6876 comes from [the full even comparison](../research/thm-even-extension.md#the-closest-pair).

To check just the pricing inequality from the four stored intervals,
run `python3 scripts/check_6876.py --bounds-only` with the standard
library. Both modes end with

~~~text
P minus Q in g units 26840 to 26842
I plus U minus twice P in g units, at least 1276969
Average excess in G, at least 48990937 times 10^-18
PASS pricing gap at cap 6876 given T-EVEN-EXTENSION
~~~

## Arithmetic orbits

Run `python run.py passports` with `python-flint`. The
[checker](../scripts/check_passports.py) reads
[finite-field seeds](../scripts/passport_seeds.txt) and verifies
rational polynomial identities and the ordered real chambers for
all trees with two through six leaves. The separate
[permutation enumeration](../scripts/pole_degrees.py) supplies
pole degrees and the two boundary counts. Combined with the
explicit maps in the proof these exhaust all full solutions.
Expect the five rows of
[T-TREE-ORBITS](../research/thm-tree-orbits.md) followed by
`PASS ordered tree orbits 1387 full 1388`. No Sage installation or
previous height calculation is needed for replay.

## The third derivative inequality

Run `.venv/bin/python run.py turn-jet` with Python and
python-flint. This independent interval calculation uses three
parameters for the [turn bound](../research/lem-turn-jet.md).
Every box is excluded by the height restriction or satisfies
all four strict inequalities. The domain covers the full range
from 6 through 6.8 regardless of tree size.

~~~text
PASS three-cut jet 215023 excluded 3880 depth 24
~~~

## Contact through six runs

Run `.venv/bin/python run.py turn-flags` with the same dependencies
as for the even winners. This [calculation](../scripts/check_turn_flags.py)
certifies the reference trees of sizes 3990 and 8054, bounds
the remaining gain over all refinements and encloses the
[Taylor determinants](../research/lem-turn-flags.md) on four
time intervals. It does not read any generated winner tables.

~~~text
PASS tighter ceiling 332979 further splits
PASS turn flags 780 minors through six groups
PASS opposite signs at seven groups
~~~

## Reflection at every order

With the same dependencies run
`.venv/bin/python run.py mirror` for the
[reference comparison](../scripts/check_mirror.py).
It certifies two trees, with 512 and 4039 splits, checks the
[upper tail and radial turn](../research/lem-tip-span.md),
and follows the central inverse on the
[reflected radius](../research/lem-reflected-bank.md).

~~~text
PASS reference ceiling 52426 finite prices
PASS reference turn, value and pole 98
PASS seam continuation 641 disks and 601 lower bounds
~~~

The [sorting theorem](../research/thm-sorted-halves.md) also
uses the earlier winners and the forced prefix from the
`even` check.

## Complete replay

Run **all** checks, including the independent 21/22 replay,
from a clean checkout with the same dependencies by using

~~~sh
.venv/bin/python run.py all
~~~

## Interpreting the checks

A successful lightweight run prints `PASS research map` with file counts, `PASS order six: root isolation and boundary identity`, `PASS order seven`, `PASS split interaction` and `PASS scalar estimates`. A failed check exits with a nonzero status. The map checker covers the repository's inline relative link convention. It reads the metadata format specified in [AGENTS.md](../AGENTS.md).

## Scope of the arithmetic check

Exact rational comparisons enclose $d$ between 0.962973955961026 and 0.962973955961028. The script checks the derivative sign conditions used to select the roots. It verifies two symbolic identities using integer evaluations at $d=0,\ldots,6$ with $A=2d^2-1$. Each coefficient has degree at most three in $A$ and hence at most six in $d$. Seven exact evaluations determine each coefficient.

The strict perturbation is justified analytically in [C-SIX](../research/con-order-six.md). The arithmetic check covers the known lower-bound construction. The [upper bound](../research/conj-six.md) is a separate written proof.

## Reviewing the written proofs

The map check validates links and dependencies. It does not verify mathematical inferences. For the [general classification](../research/main-structure.md#proof-routes), check the two endpoints in the segment coordinate, the dimension of the variation space and the order of multiplication in the cusp calculation. For the [rate](../research/goal-rate.md), check both directions of the finite-tree construction and the estimates at a common slit tip.

The [seventh-order sign table](../research/lem-seven-sign.md) gives rational coefficient comparisons after the displayed substitutions. The [twentieth-order enclosure](../research/con-twenty.md) gives the full center, derivative columns and minor recurrence for an independent arithmetic replay. The twentieth-order enclosure is independent of the launcher. Neither calculation is needed for the even-cap structural theorem.

## Computer-assisted comparisons

The comparisons at [orders ten and twelve](../research/thm-ten-twelve.md)
and [all even orders through twenty](../research/thm-even-twenty.md)
use the original recurrences in their proofs. Both use the
[relative gap test](../research/lem-tree-box.md). The smaller proof
lists the centers and integer checks for all 56 cases. The larger
one gives a deterministic rational recurrence, starting at $8/5$,
and the stopping checks for all 6,917 ordered trees of sizes two
through ten. Round down only at the stated steps, including for
negative entries. The last two tables give intermediate checks by
size. Each step has at most nine unknowns. The arithmetic uses
no floating point assumption.

For an independent replay it suffices to check the final centers by
any exact method. Verify every polygon count and the full Catalan
case count. Recompute the signed vertex ratios and the logarithmic
Jacobian using [the product rule](../research/index-tree-boxes.md#reproducing-a-row).
Bound the inverse norm by exact elimination or a rational approximate
inverse with a certified error. Compare the two smallest values of
$D$ after allowing for the box corrections. A center with small
residual alone does not certify a comparison.

The [first odd plateau](../research/thm-nine.md) uses the
size-five table, then four determinant systems. Check
the exact divisions, all discriminant degrees, the signs after
the interval transformation and the two gcds in the cubic field.
Each step includes instructions for reproduction in the proof.
For the [independent eleven-cap determinant route](../research/thm-eleven.md)
check the [ranges](../research/lem-eleven-ranges.md), then
the [Bernstein signs](../research/lem-eleven-signs.md) and
the phase exclusions at the three remaining boxes.

The [common calculation for the odd orders from nine to nineteen](../research/thm-odd-nineteen.md)
starts from the same even centers. Check the preceding threshold
against every row to recover 52 trees. For the chosen colors use
the last slot before the target in the specified direction. This
can be in a neighboring run. There are 143 ordinary axes,
51 limits by ear insertion and 25 samples with two open gaps.
For the latter check **both** the prescribed position and the
other target in the split list. The smallest difference between
distinct group positions in a full-degree certificate exceeds
$10^{-12}$. The maximum ceiling in the last table is 9732.
The `early` check independently reconstructs those results on a finer grid.

For the [greedy counterexample](../research/fail-greedy.md)
compare all 3,321 one-step refinements of the successive
prefixes and the two alternative refinements. Use the second
test of [L-TREE-BOX](../research/lem-tree-box.md#a-second-test-through-82-leaves)
and include the center error when comparing the inequalities.
The nine-cap and greedy checks are separate from the launcher.

## Reviewing the asymptotic and complexity arguments

The [asymptotic guide](../research/main-asymptotic.md) separates
the price limit from the marginal result. In the latter, check
the contribution of paths hitting two different blocks and
the normalization of the Green flux on the shrinking semicircle.
For the [fixed-order procedure](../research/main-fixed-order.md),
distinguish description size, generation of candidates, precision
cost and the cost of comparing two exact algebraic selectors.
For [high precision](../research/thm-exact-bits.md), check the
discarded channel probabilities, continuation across each
individual slit bank, the overlap errors and the bound on the
harmonic measure of the top edge. For [separation](../research/lem-tree-separation.md),
check the triangular coefficient system and the highest power
of the deformation parameter's reciprocal in the characteristic
polynomial. Only the precision bound is needed at run time.

For the [integer comparison](../research/thm-tree-circuits.md)
check the initial [inverse bound](../research/lem-tree-conditioning.md),
the order of the two updates and the tie margin. In the
[space calculation](../research/thm-circuit-search.md) check
the carry direction, the sign of a negative residue class
after reconstruction and the separate zero test.

For the [bottom level](../research/thm-closed-simplex.md)
distinguish a common linear factor at an old mark from one
strictly inside an old leaf. The [endpoint argument](../research/lem-pencil-ends.md)
needs a separate case when a fixed entry is the extra
singleton of an enlarged run. In the [residue identities](../research/thm-pencil-residues.md)
the two nonreal poles use two possibly different values
$h(i\alpha)$ and $l(i\alpha)$. Retain their contribution to $N$.

The algorithms in these proofs are mathematical constructions.
The launcher implements none of the proposed search algorithms.

Keep generated files in `build/`. For a new check, document the command, exact input domain, expected output, exclusions and the statement it supports.
