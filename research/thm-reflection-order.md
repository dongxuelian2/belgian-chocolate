---
id: T-REFLECTION-ORDER
status: proved
statement: "For all sufficiently large m, every maximizing m-leaf tree is simultaneously sorted for all the circles in L-FAREY-REFLECTION. At every fork the child at the smaller parent denominator contains the other child in reflection, with the right child favored at the root. At every vertex the incident splits form a prefix in order of the other denominator, right first at a tie. This determines the allocation from the total even at vertices of arbitrarily large denominator."
requires: [L-FAREY-REFLECTION, L-FIXED-CIRCLE, L-SMALL-CIRCLES, T-MIRROR-ORDER, T-FAN-ORDER, T-INCIDENT-ORDER]
---

# A common order at every fork

[Structure](main-structure.md) · [L-FAREY-REFLECTION](lem-farey-reflection.md) · [L-FIXED-CIRCLE](lem-fixed-circle.md) · [L-SMALL-CIRCLES](lem-small-circles.md) · [T-MIRROR-ORDER](thm-mirror-order.md)

For positive integers $a<c$ with $c\ge3$ and $c\mid a^2-1$,
let $\sigma$ be reflection in $|c\zeta-a|=1$. For all sufficiently
large $m$, every maximizing ordered tree $P$ satisfies
$$
     \sigma I\text{ split in }P\quad\Longrightarrow\quad
     I\text{ split in }P                                  \tag{1}
$$
for every Farey interval $I\subset[0,1]$ with $|cx-a|\ge1$
on $I$. In fact L-SMALL-CIRCLES handles all but finitely
many circles independently of $m$. Take the maximum of
the finitely many remaining thresholds in L-FIXED-CIRCLE.
The line $x=1/2$, with the right side favored, is covered
by T-MIRROR-ORDER.

## Across the two sides of a vertex

Take a reduced interior vertex $z=p/q$. Let $L<z<B$
be any two Farey neighbors of $z$, one on each side,
with respective denominators $l,r$. The determinant
rule gives $pl\equiv1$, $pr\equiv-1$ modulo $q$.
Suppose first that $l<r$. Put
$$
        h=r-l,\qquad c=qh,\qquad a=ph+1.
$$
Then $a^2-1=ph(ph+2)$ is divisible by $c$. Also
$c\ge3$, since for $q=2$ the difference is even.
We have $a<c$ since $(q-p)h$ is a positive integer
congruent to $2$ modulo $q$ and hence is at least two.
The left endpoint of this axis is $z$. By the
[denominator rule](lem-farey-reflection.md#paired-triangles)
the reflection sends $L$ to the neighbor on the right
of denominator $l+c/q=r$, hence to $B$. Thus
$$
    [z,B]\text{ split}\quad\Longrightarrow\quad
      [L,z]\text{ split},                                 \tag{2}
$$
and the same implication holds throughout their two
subtrees, pairing descendants by reflection. When $l>r$,
reverse the coordinates in this construction. The
conjugated circle has the same $c$ and numerator
$c-a$ in place of $a$, so (1) still applies. This
uses no symmetry of the original boundary conditions.
Equal denominators are possible only at $q=2$.
Use the line comparison there.

At the creation of $z$, its two parents are just such
a pair. Consequently the subtree of the wider child
contains the reflection of the narrower child's entire
subtree. At equal widths the right child contains the
reflected left one.

The two progressions of other denominators start with
the parent denominators and advance by $q$. On either
side every selected term forces all preceding ones by
ancestry. By (2) their union is a prefix in increasing
order, right first at equality. This gives the
[allocation rule](thm-incident-order.md) at **all**
denominators simultaneously for exact winners. In
particular the terminal neighbor denominators differ
by less than $q$ except that at $1/2$ the right one
can exceed the left one by two. A global end has
only one progression.

## Along a single side

The comparison of [side trees](thm-fan-order.md)
also holds from the very first cell. On the right
of $p/q$ the cell at other denominator $r$ runs between
the neighbors of denominators $r,r+q$. These are at
distances $1/(qr)$ and $1/(q(r+q))$ from the vertex.
This includes $p/q=0/1$. For two such cells with
$r<r'$ take
$$
           h=r+r'+q,\qquad c=qh,\qquad a=ph+1 .
$$
Again $ph\equiv-2\pmod q$, $c\ge3$ and $0<a<c$.
The other endpoint of the axis is $z+2/(qh)$, between
the two cells since $r'\ge r+q$. The earlier cell
is exterior. Reflection replaces the denominator $b$
of either of its endpoints by $h-b$, so pairs it
with the later cell, reversing orientation. Thus
$T_r\supseteq T_{r'}^*$ whenever both cells occur.
The left side follows by coordinate reversal as above.
Combining this with the ordering inside each cell gives
inclusion also **without** reflection. See the
[equivalent rules on words](lem-turn-words.md).

## Consequences for possible ties

For any one circle, knowing the number of selections in
every pair and the unpaired selections now determines
the entire winner among trees with those data. Moreover,
if a split in one winner is missing in another, every
split forcing it by (1), (2) or ancestry must be missing
in the second. The two directions of a difference can
never be comparable by **any chain** of these implications.
This still allows exchanges between unrelated intervals.
The threshold for the simultaneous assertion is not
explicit. At a single circle with the split $a/c$ absent
or terminal, L-FAREY-REFLECTION needs no size threshold.
