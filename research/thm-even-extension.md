---
id: T-EVEN-EXTENSION
status: computer-assisted
statement: "For each positive even cap through 8192 there is one maximizing ordered tree, and all these winners are sorted under every integral reflection. For 4098 through 8192 the gap in log height exceeds 26800 times 10⁻¹⁸, with first and second places closest at 6876. At every even cap at least 8192 all winners contain the 3990 specified splits."
requires: [T-EVEN-RANGE, T-TREE, T-TREE-FACTORS, T-LIFT-EQUALITY, L-CONDITIONAL-CHARGES, T-SPLIT-INTERACTION, T-SPLIT-UNIVERSE, L-HIGH-SPLIT, L-SPLIT-PRICE, L-FORCED-PREFIX, L-STRUCTURED-BOX, L-INTEGER-BOX, L-FAREY-REFLECTION, L-TURN-WORDS]
---

# Extending the comparison through cap 8192

[Structure](main-structure.md) · [Fixed orders](main-fixed-order.md) · [T-EVEN-RANGE](thm-even-range.md) · [L-CONDITIONAL-CHARGES](lem-conditional-charges.md) · [L-FORCED-PREFIX](lem-forced-prefix.md) · [Verification](../docs/RUNNING.md)

[T-SPLIT-UNIVERSE](thm-split-universe.md) · [L-STRUCTURED-BOX](lem-structured-box.md) · [L-INTEGER-BOX](lem-integer-box.md)

Use [T-TREE](thm-tree.md), [T-TREE-FACTORS](thm-tree-factors.md)
and [T-LIFT-EQUALITY](thm-lift-equality.md) as in the preceding
comparison. Each order uses the full proper class. The assertion
about an ordered tree is equivalent to uniqueness of the relaxed
maximizer up to scaling and reversal. Use $k=m-1$ splits for cap
$2m$ and set $g=\log(\alpha/\sqrt3)$. For $k\le2047$ apply
[T-EVEN-RANGE](thm-even-range.md). Here we cover **every**
$2048\le k\le4095$, independently of one another.

## A list and a bound for every omitted split

Take the first 1860 entries of the
[previous list](../scripts/even_chain.txt) followed by the
[3140 new entries](../scripts/even_extension.txt). Append all
remaining members of $U_{28000}$ from the
[counting rule](thm-split-universe.md#counting-the-remaining-sizes)
in increasing order of first size, then denominator, then mediant.
The [program](../scripts/check_even_extension.py) checks containment,
distinctness and the parent rule. There are 8054 entries indexed
from zero. Write $P_j$ for the first $j$. All integer bounds
in this node are in units of $10^{-18}$ in $g$.

Apply [L-STRUCTURED-BOX](lem-structured-box.md#a-sharper-height-from-the-same-tests)
and the [integer verifier](lem-integer-box.md) to every
nonempty prefix, writing $[l_j,u_j]$ for its outward bounds,
and $l_0=u_0=0$. The same checks apply to all nonprefix trees
used for heights below. The computation checks $s(P_{42})>0.446$
and the ceiling $\alpha<6.8$ for every tree by the argument of
[T-EVEN-RANGE](thm-even-range.md#bounding-every-split-outside-the-first-2600).
The upper bound there for any available split outside the list
now reads
$$
           \Delta g\le\frac{1}{260\cdot28002}
$$
in ordinary real units. Indeed first enlarge the starting tree
by $P_{8054}$ using
[T-SPLIT-INTERACTION](thm-split-interaction.md). The charge from
[L-HIGH-SPLIT](lem-high-split.md) and
[L-SPLIT-PRICE](lem-split-price.md) satisfies the same floor
test with 28000 in place of 7000, and $dg/ds<22$ on that range.

Use $w_j=u_{j+1}-l_j$ and retain a core of length $b=4581$.
After a legal subset of this core, add remaining listed splits
of the competitor in increasing index order, then the unlisted
ones in parent-first order. Thus (3) of L-CONDITIONAL-CHARGES
applies with the integer
$$
 p=\max\left\{\left\lceil\frac{10^{18}}{260\cdot28002}\right\rceil,
                      \max_{4581\le j<8054}w_j\right\}
                      =151622826634 .
$$

## Exact comparison with adaptive omissions

For every $j<b$ watch each earlier nonancestor $i\ge1860$
with $w_i<w_j$ and $(i+j)|v_i-v_j|\le24$, where $v_i$ is
the mediant. For any subset of missing watched splits remove
these splits and their descendants from $P_j$. Charge the
upper height of the resulting tree with $v_j$ added minus
the lower height without $v_j$. This handles simultaneous
omissions using a single pair of trees.

Compute $B(k)$ by the component recurrence of
[L-CONDITIONAL-CHARGES](lem-conditional-charges.md#counting-by-components).
Start with the prefix as a legal trial at each $k$. Try a
legal set of charge $B(k)$ when available. If a charge
bound is loose the program also watches some of the omitted
predecessors of the later selected splits in that trial,
then repeats the calculation. Every extra pair is checked
to consist of an earlier nonancestor and a later split.
Every choice of watched sets gives a valid bound. The
selection rule and number of rounds affect only cost.
In the last round there were 417 watched pairs, 535
nonempty omission cases and 4218 components, the largest
of size six.

Let $C_k$ be the largest witnessed lower bound at that size
minus 500000 units. The minimum of
$$
          C_k-\max_{0\le i<k}\{B(i)+(k-i)p\}
$$
is 12408192511, attained at $k=4095$. Consequently every
competitor at or above $C_k$ is contained in the core.
Backtrack all entries of the recurrence reaching the cutoff,
checking global legality at completion. There is no truncation
of the lists. This gives 2346 comparisons in total, with at
most nine retained trees at any size. For each $k$, the largest
lower endpoint exceeds both $C_k$ and every other retained
upper endpoint by more than 26800 units.

## The closest pair

At cap 6876, the winner takes $119/179$ where the runner-up
takes $73/128$. All other splits agree. Their height bounds are

| Tree | Lower | Upper |
|---|---:|---:|
| Winner | 1274266872971867586 | 1274266872971867587 |
| Second | 1274266872971840745 | 1274266872971840746 |

The lower endpoint of second place exceeds the cutoff and
every remaining upper endpoint. Thus the gap is between
26840 and 26842 units. Its upper bound lies strictly below
the lower gap bounds at all other new sizes. For the
preceding comparison from 88 through 4096 use the bound
$7\cdot10^{-13}$ from T-EVEN-RANGE.

Taking the intersection and union of this closest pair gives
[a four-tree certificate](calc-pricing-6876.md) that no linear
leaf price for squared height selects the winner at cap 6876.

Run `python run.py even-extension` to produce
`build/even-extension.tsv`. Its first line of data gives
the full winning set at 4098. The subsequent lines give
the deletions and insertions. Among the 2047 transitions
within this file, 169 delete at least one previous split.
The [reflection check](../scripts/reflection_order.py)
tests the middle line and 74382 circle comparisons by
[L-FAREY-REFLECTION](lem-farey-reflection.md) and the
[earlier enumeration](thm-even-range.md#checking-all-integral-reflections).
It also checks 20264 consequences of
[L-TURN-WORDS](lem-turn-words.md) directly, with longest
selected word of length 385.

## A common part at all larger sizes

In these same units the verified bounds are
$$
 \min_{0\le i<3990}(l_{i+1}-u_i)=166057344633,\qquad
       \max\big(p,\max_{4095\le j<4581}w_j\big)=164719522539.
$$
By the last-selected and first-missing exchange of
[L-FORCED-PREFIX](lem-forced-prefix.md), any tree with
$k\ge4095$ missing a member of $P_{3990}$ gains at least
1337822094 units at fixed count. The same program verifies
that $P_{3990}$ contains the right reflection of every
one of its left splits. No hypothesis on the rest of the
tree is used.

This last assertion is uniform in the cap. The finite
comparison does not exclude a tie between different
extensions of this prefix beyond cap 8192.
