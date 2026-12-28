# Fixed-order thresholds and witnesses

[Research map](../main.md) · [Definitions](def-stabilization.md) · [Configurations](main-structure.md)

These are suprema over **all** proper numerators. Each decimal
is rounded for orientation. Follow the proof links for the exact
selectors, inequalities and witnesses. In every row
$F_n=(0,\delta_n^*)$ by [L-CLOSURE](lem-closure.md).

By the [parity theorem](thm-parity.md) the thresholds increase
strictly up to eight. Every subsequent even–odd pair shares
its even threshold. The [four exceptional odd triples](thm-exceptional-odd.md)
are unique up to common scale and reversal.

## Orders one through nine

| Cap $n$ | Exact $\delta_n^*$ | Approximation | Witness degrees $(x,y,z)$ | Proof |
|---:|---|---:|---|---|
| 1 | $\cos(\pi/4)$ | 0.70710678 | $(1,0,3)$ | [T-SMALL](thm-small.md) |
| 2 | $\cos(\pi/6)$ | 0.86602540 | $(2,0,4)$ | [T-SMALL](thm-small.md) |
| 3 | $\cos(\pi/8)$ | 0.92387953 | $(3,0,5)$ | [T-SMALL](thm-small.md) |
| 4 | $\cos(\pi/10)$ | 0.95105652 | $(4,0,6)$ | [T-SMALL](thm-small.md) |
| 5 | $\sqrt{2P+1}/2$ | 0.95212894 | $(5,2,7)$ | [T-FIVE](thm-five.md) |
| 6 | $d$ | 0.96297396 | $(6,2,8)$ | [C-SIX](con-order-six.md) and [Q-SIX](conj-six.md) |
| 7 | $\sqrt{3+h}/2$ | 0.96316318 | $(7,2,9)$ | [T-SEVEN](thm-seven.md) |
| 8 | $\sqrt{2+p+1/(3p)}/2$ | 0.97028831 | $(8,2,10)$ | [T-EIGHT](thm-eight.md) |
| 9 | $\delta_8^*$ | 0.97028831 | $(8,2,10)$ | [T-NINE](thm-nine.md) |

- $P$ is the root of $2P^3+P^2-4P-1=0$ in $(13/10,4/3)$.
- $d$ is the largest real root of $16d^6-16d^4+1=0$.
- $h$ is the tangency parameter isolated in [L-SEVEN-SIGN](lem-seven-sign.md).
- $p$ is the root of $3p^3+3p^2-8p-6=0$ in $(31/20,39/25)$.

The degrees are those of one quasi-stable witness at the endpoint.
The perturbation to strict stability at smaller parameters can raise
the numerator degree to $n$. The first four constants coincide with
the constant-numerator values in [Ji, Wang and Yu](../docs/REFERENCES.md#jwy),
§6. The proofs here include arbitrary numerator degrees.

## Orders ten through twenty-two

The [even comparison](thm-even-twenty.md), the
[odd displacement proof](thm-odd-nineteen.md) and the
[comparison at 21 and 22](thm-twenty-one.md) give the same
threshold for both orders on each paired row. The listed
witness works unchanged at both caps. At an odd cap here
one may multiply it by any common quasi-stable polynomial
of degree one. For a separate proof of the first pair see
[order eleven](thm-eleven.md).
For an exact selector take the indicated [ordered factors](thm-tree-factors.md)
with exponent $q$ at zero in $L$ and $\alpha\ge3$.
The order of letters is the decreasing order of the positive root
parameters. The proof includes both signs of the gain.

| Cap | Ordered factors | $q$ | Approximation | Witness degrees $(x,y,z)$ |
|---:|---|---:|---:|---|
| 10, 11 | L1H3K2H1 | 5 | 0.97449930 | $(10,4,12)$ |
| 12, 13 | H1L2H3K2H1 | 5 | 0.97647435 | $(12,4,14)$ |
| 14, 15 | H1L2H3K2H2K1 | 6 | 0.97838377 | $(14,6,16)$ |
| 16, 17 | H1L2H3K2H2K2H1 | 7 | 0.97943845 | $(16,8,18)$ |
| 18, 19 | L1H2L2H3K2H2K2H1 | 7 | 0.98023453 | $(18,8,20)$ |
| 20, 21 | L1H2L2H3K2H2K2H2K1 | 8 | 0.98087272 | $(20,10,22)$ |
| 22 | L1H2L2H4L1K3H2K2H2K1 | 8 | 0.98148774 | $(22,12,24)$ |

At twelve and twenty the [witness certificates](con-improvements.md)
give narrower rational intervals. The [comparison with the preprint](fail-reported-optima.md)
explains the changed entries.

## Orders 22 through 87

For each $11\le j\le43$ the [winning prefix](thm-chain-ties.md)
at $2j$ consists of the first $j-1$ entries of the
[mediant list](../scripts/split_chain.txt). Apply the
[polygon rule](thm-tree-factors.md) to recover the exact
selector and relaxed factors. Each odd order $2j+1$ with
$j\le43$ in this range has the same threshold as $2j$.
The [high-order proof](thm-high-ties.md) supplies the tie at 87.
For example the [replay](../docs/RUNNING.md) gives

$$
0.985526115966552693<\delta_{72}^*<0.985526115966552694,
\qquad 0.985787153982702759<\delta_{86}^*<0.985787153982702760.
$$

## Orders 88 through 4097

The [extended comparison](thm-even-range.md) gives the
unique ordered tree for each even cap in this range.
Use the [replay](../docs/RUNNING.md#even-winners-through-4096)
for the exact changes from the preceding tree. With
$g=\log(\alpha/\sqrt3)$ the threshold is
$(1+e^{-2g}/3)^{-1/2}$. Substitution of the outward bounds gives

| Cap | Strict lower bound | Strict upper bound |
|---:|---:|---:|
| 88 | 0.985819602060682 | 0.985819602060683 |
| 164 | 0.986460088820319 | 0.986460088820321 |
| 1224 | 0.987126717937265 | 0.987126717937266 |
| 2048 | 0.987170198636787 | 0.987170198636788 |
| 3152 | 0.987193225419002 | 0.987193225419003 |
| 4096 | 0.987203150061484 | 0.987203150061485 |

At 164 the [alternative to the greedy path](fail-greedy.md#witness-and-comparison)
is the unique maximizer. Each intervening odd cap and cap
4097 have the same threshold as the preceding even cap by
[the high-order plateau](thm-high-ties.md).

## Orders 4098 through 8193

The [next comparison](thm-even-extension.md) proves uniqueness
at each even cap in this range. The
[new file](../docs/RUNNING.md#even-winners-from-4098-through-8192)
uses units of $10^{-18}$ in $g$. The same substitution gives

| Cap | Strict lower bound | Strict upper bound |
|---:|---:|---:|
| 4098 | 0.987203166335005528 | 0.987203166335005529 |
| 5120 | 0.987209807732493243 | 0.987209807732493244 |
| 6144 | 0.987214277597670958 | 0.987214277597670959 |
| 6876 | 0.987216660157810142 | 0.987216660157810143 |
| 8192 | 0.987219900487231370 | 0.987219900487231371 |

Each odd cap in the range has the preceding even threshold by
[the same plateau](thm-high-ties.md).

## Arbitrary orders

For any $n\ge8$, set $m=\lfloor n/2\rfloor$. The
[fixed-order procedure](thm-fixed-order.md) for $2m$ gives the
exact answer at $n$. All [maximizing trees](thm-tree.md)
give relaxed extremizers at both caps. At the odd cap allow
also a common linear factor with nonpositive real root.

The [first six plateaus](thm-odd-nineteen.md),
[comparisons through 85](thm-chain-ties.md) and
[all higher plateaus](thm-high-ties.md) exhaust the odd
orders from nine. The separate [common selector](thm-common-selector.md)
applies without this reduction.
