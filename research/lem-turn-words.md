---
id: L-TURN-WORDS
status: proved
statement: "For any finite split tree, sorting about the middle line and all integral circles of L-FAREY-REFLECTION is equivalent to closure of its turn words under three replacements, 1 to 0, deletion of 0, and 010 to 11, anywhere in a word. Thus on either incident progression every earlier side tree contains the later one in both orientations. Equal counts force identical symmetric trees."
requires: [L-FAREY-REFLECTION, T-REFLECTION-ORDER, D-BALANCE]
---

# Three rules for a split address

[Structure](main-structure.md) · [L-FAREY-REFLECTION](lem-farey-reflection.md) · [T-REFLECTION-ORDER](thm-reflection-order.md) · [D-BALANCE](def-balance.md)

Label the root split by the empty word. At an interval with
denominators $a\le b$ write $0$ for the child retaining $a$
and $1$ for the child retaining $b$. When $a=b=1$ call the
right child $0$. The sorted endpoint pairs after these steps are
$$
           (a,a+b),\qquad (b,a+b).
$$
An equivalent code uses the ordinary directions left and right.
Start with a fictitious right step. Write $0$ for repeating the
last direction and $1$ for changing it. Indeed after a step the
retained denominator is strictly smaller than the new one.

For an arbitrary finite tree the following are equivalent.

* Its split set is sorted to the right at $1/2$ and to the
  exterior at every integral circle of L-FAREY-REFLECTION.
* In any selected word, with an arbitrary prefix and suffix,
  each of the following substitutions gives another selected word.
  $$
           1\longrightarrow 0,\qquad
           0\longrightarrow\varnothing,\qquad
           010\longrightarrow 11.                           \tag{1}
  $$

The empty string on the right of the second rule means deletion
of just that letter. In particular every subsequence of a selected
word is selected. Deletion and lowering letters alone lose a
comparison. For instance $010$ forces $11$ although it contains
only one change of direction.

## From the circles to the rules

At a common fork the preferred child contains the reflection
of the other by the [comparison across a vertex](thm-reflection-order.md#across-the-two-sides-of-a-vertex).
This changes a $1$ to a $0$ and preserves all subsequent
letters, because all subsequent directions are reversed together.

At a prefix $X$ follow the branch retaining the smaller endpoint,
using the favored endpoint at the root. The side cells have
addresses $X0^i1$ for $i=0,1,\ldots$ as long as the branch
continues. Order each cell from the smaller to the larger of its
own two denominators. The [comparison along the side](thm-reflection-order.md#along-a-single-side)
puts the later cell inside the earlier one **after reflection**.
The two smaller endpoints occupy corresponding sides, so this
reflection complements the first letter inside the cell and
keeps all subsequent letters. In particular
$X010Y$ forces $X11Y$ for every suffix $Y$.

In fact the earlier cell contains the later one also in the
original orientation. For a nonempty internal word starting
with $0$, reflect and then lower the resulting first $1$.
For one starting with $1$, lower that letter first and then
reflect. The empty word is covered by reflection alone.
This proves deletion of any zero before the next $1$.
For a final run of zeros it follows from ancestry. The same
two inclusions show that **two** side trees of equal count
are identical and symmetric.

## From the rules to all circles

The first rule gives the middle line, including the choice of
orientation. Fix one of the other reflections $\sigma$.
Use the [dual tree of ideal triangles](lem-farey-reflection.md#paired-triangles)
with root $O$ above the base $[0,1]$. A split word labels the
triangle just under its interval. In an exterior and interior
pair call these triangles $U,V=\sigma U$ respectively. We
must obtain the word of $U$ from that of $V$.

Let $O=F_0,\ldots,F_d=\sigma O$ be the path between the two
roots. Reflection reverses the path. The two triangles of the
pair are off this path, attached at $F_i,F_j$ with $j=d-i$
and $1\le i\le j$. Indeed the exterior base cannot contain
the split $a/c$ of L-FAREY-REFLECTION. The two branches at
$O$ outside $[0,1]$ are excluded. The exterior attaches on
the $O$ side of the middle or at the middle itself, by the
separation of the two sides in that lemma.

If $i=j$, the path edges at $F_i$ are exchanged. The remaining
edge is fixed with endpoints swapped, and the triangle on
its far side is fixed as well. Distinct paired triangles
below it diverge at its two children. The exterior child
retains the smaller base denominator. Otherwise the
corresponding descendant endpoints would have weakly smaller
denominators in the interior, with at least one strictly
smaller, contrary to the denominator multiplier
$|cx-a|\ge1$ on the exterior base. Here the two child
intervals have the same new denominator and unequal retained
denominators, and descendants use corresponding nonnegative
column sums. Thus the first rule suffices.

Suppose $i<j$. Work after the common word for $F_i$.
The next letter of $U$ is $b$, the departure from the path.
For $V$ we read
$$
             (1-b)\,D
$$
through its departure from $F_j$, where $D$ has length $j-i$.
We claim **$D$ contains a one**. Otherwise the path edges
from $F_i$ to $F_j$ and the departing edge at $F_j$ all
retain the same vertex $e$ of the first edge. When there
are at least two path edges between these attachments,
their common endpoint is fixed by $\sigma$. With just one
edge, the reflection interchanges its two incident triangles
and fixes that edge pointwise. In either case the departing
edge at $F_i$ omits $e$, since the first path step retained
it. Its image at $F_j$ must omit it too, a contradiction.

If the addresses end at these departures, keep a one and
lower it if necessary. Otherwise the next two letters, one
in each address, are complementary. Indeed at $F_i$ the
endpoint on the departure edge inherited from the incoming
edge maps to the endpoint at $F_j$ on the edge **towards**
$F_d$. This is the other endpoint from the one inherited
from $F_{j-1}$. After the next choice all remaining bits
agree since both paths are then oriented away from the
connecting path. It remains to obtain
$$
             b\,t\quad\text{from}\quad (1-b)\,D\,(1-t).
$$
For $b=0$ keep the first letter and a one of $D$, lowering
as needed. For $b=1,t=0$ keep a one of $D$ and the last
letter, lowering the latter. For $b=t=1$ keep $010$ and
apply the last rule. Arbitrary discarded letters can first
be changed to zero. This proves the converse.

## Scope

The equivalence has no size restriction. By T-REFLECTION-ORDER
it applies to all maximizing trees for sufficiently large $m$.
The [finite comparison](thm-even-range.md#checking-all-integral-reflections)
checks the hypothesis separately through cap 4096. In either
range the two opposite parts of a difference of winners must
be incomparable under the transitive closure of (1).
