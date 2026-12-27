---
id: T-PREFIX-CROSSING
status: proved
statement: "For two distinct m-leaf maximizers at the same center −1<x<1, if every ordered split of the first lies weakly to the left of its counterpart in the second, the second height has strictly larger derivative there. For two such ordered trees within m⁻⁸ of optimal squared height at zero, at large m the height curves cross exactly once in |x|≤c m⁻², transversely with slope difference ≫m^(−7/2)."
requires: [T-PREFIX-RETURN, T-ONE-CROSSING, L-CROSSING-GAP, T-INCREMENT, L-TREE-GERMS, T-TREE]
---

# Slopes for prefix-ordered competitors

[Structure](main-structure.md) · [T-PREFIX-RETURN](thm-prefix-return.md) · [T-ONE-CROSSING](thm-one-crossing.md) · [L-CROSSING-GAP](lem-crossing-gap.md) · [T-INCREMENT](thm-even-increment.md) · [L-TREE-GERMS](lem-tree-germs.md) · [T-TREE](thm-tree.md)

Read the split positions of $Q$ and $P$ in the usual
linear order of their mediants, starting at the left endpoint.
Assume the two trees have the same size and are distinct.
Suppose the ordered list for $Q$ is coordinatewise at most
the list for $P$. Equivalently every prefix has at least as
many $Q$ as $P$ splits. This allows interlaced exclusive
sets, for instance $+++--+--$ with $+$ for $Q$.

The [global crossing theorem](thm-global-crossing.md)
extends this comparison by following the same path at all
other centers, including centers where neither tree is best.

## At any common maximum

Suppose both heights at a fixed $-1<x<1$ are maximal at
their size. Use the common base as in
[T-PREFIX-RETURN](thm-prefix-return.md). Close the changes
of $Q$ from left to right by base leaf, with descendants
first inside each leaf. Open those of $P$ also from left
to right, with parents first. Follow the common level from
$Q$ to $P$ in the resulting rectangle, exactly as in
[T-ONE-CROSSING](thm-one-crossing.md).

On every open portion the closing leaf is before the
opening leaf. Otherwise take the full hybrid with all
$P$ changes through the opening leaf and all $Q$ changes
after it. This strictly enlarges the current domain
at fixed tip, so strictly raises the balanced height.
Its size is at most $m$ by the prefix inequality. This
contradicts maximality and strict improvement by refinement
at this center. Thus the two moving turns have the order
required in [the turn velocity inequality](thm-one-crossing.md#a-path-at-a-common-height)
on every portion, even though the two lists can interlace.
We get
$$
                   c(P)<c(Q),\qquad Y'_P(x)>Y'_Q(x).
$$

## Close competitors at the original center

Suppose both $G=\alpha^2$ deficits at zero are at most
$m^{-8}$. For all sufficiently large $m$, the prefix
surplus for $Q$ is strictly positive at every nonempty
proper prefix of the exclusive word by
[T-PREFIX-RETURN](thm-prefix-return.md). By
[T-INCREMENT](thm-even-increment.md), strict improvement
for smaller trees and the uniform derivative bound in
[L-TREE-GERMS](lem-tree-germs.md), there is an absolute
$a>0$ such that throughout $|x|\le a m^{-2}$ every tree
with fewer leaves has height strictly below **both** curves.
For the one-leaf comparison one can first refine it.

In this interval, wherever the difference of the heights
is at most $m^{-4}$ in magnitude, use the level of the lower
one. Trim the higher end as in
[L-CROSSING-GAP](lem-crossing-gap.md#integrating-the-turn-inequality).
For the left changes this means advancing a little in the
first closing step when necessary. For the right changes
it means stopping a little early in the last opening step.
The same full-hybrid contradiction applies since in the
case of a reversed pair the prefix ends at a **proper**
position of the exclusive word, so the hybrid has strictly
fewer leaves.

In particular the old patch just before the middle of
the first right opening separates the two tips in the
segment coordinate for the entire portion used in that
lemma. To bound the integrated gain from below, close
all the $Q$ changes when comparing partial gains at zero,
regardless of their positions. The estimates there apply
unchanged, giving
$$
             c(Q)-c(P)\gg m^{-7/2},\qquad
             Y'_P(x)-Y'_Q(x)\gg m^{-7/2}.
$$
In particular every crossing in this interval is upwards.
Start at zero and move toward the side where the difference
decreases in magnitude. It vanishes within
$$
      O\big(m^{7/2}|\alpha(P)-\alpha(Q)|\big)=O(m^{-9/2}),
$$
well inside the interval. The crossing is unique there.

Thus for these pairs a tiny gap at zero locates a *real*
crossing, including the possibility of a crossing at zero
itself. The argument does not order the derivatives for
pairs that require rotating the word before applying a
nonnegative prefix condition.
