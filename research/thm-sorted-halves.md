---
id: T-SORTED-HALVES
status: computer-assisted
statement: "At every even cap every maximizing ordered tree contains 1−v whenever it contains a split v<1/2. More generally, on any tree containing the first 512 splits of even_chain.txt, sorting the two halves by reflection strictly increases balanced height if it changes the tree. No two distinct winners at any one count can have the same multiset of distances of their splits from 1/2."
requires: [T-TREE, D-BALANCE, L-FAN-POLARIZATION, L-TIP-SPAN, L-REFLECTED-BANK, L-FORCED-PREFIX, T-EVEN-RANGE, T-ONE-CROSSING]
---

# Strict improvement by sorting the two halves

[Structure](main-structure.md) · [T-TREE](thm-tree.md) · [D-BALANCE](def-balance.md) · [L-FAN-POLARIZATION](lem-fan-polarization.md) · [L-TIP-SPAN](lem-tip-span.md) · [L-REFLECTED-BANK](lem-reflected-bank.md) · [L-FORCED-PREFIX](lem-forced-prefix.md) · [T-EVEN-RANGE](thm-even-range.md)

Identify splits by their mediants. Pair each $v<1/2$ with
$1-v$ and retain the number selected in each pair, moving
each single selection to the right. This puts the intersection
of the two half-trees on the left and their union on the right,
using reflection to identify the halves. Denote the result
by $P^+$. It is a tree, since reflection respects parentage
under the root split and both union and intersection preserve
closure under ancestors. It has exactly the original size.
We prove
$$
 R\subseteq P,\quad P^+\ne P
       \quad\Longrightarrow\quad s(P^+)>s(P),                 \tag{1}
$$
where $R$ is the [512-split reference](lem-tip-span.md).
The [finite test](../scripts/check_mirror.py) checks $R^+=R$,
so $P^+$ also contains $R$.

## The comparison with the slit present

Fix $h=h_P$ and $0\le q\le0.817$. Use payoff one on the
upper arc, $q$ on the slit and zero on the lower arcs.
We show that its value at zero strictly increases under
sorting. In the physical disk let $\sigma w=-\bar w$.
This reflection preserves the upper arc and interchanges
paired lower arcs. As in [the rectangle argument](lem-fan-polarization.md),
fold both halves onto the right. Use $u,v$ for the old
right and reflected left payoffs, $U,V$ for the new ones.
Extend by zero beyond the lower arcs. In the open right
half the domain of $U$ is the union of the domains of
$u,v$, and that of $V$ is their intersection. Indeed each
split enlarges the domain over its parent interval, and
comparison of the graphs follows recursively on the children.
The reflected slit is present only in the left copies.

On this reflected slit $v=V=q$ and $U>q$, by
[L-REFLECTED-BANK](lem-reflected-bank.md) in $P^+$.
The latter inequality follows for all the stated $q$ since
the upper probability exceeds $0.817$ times the probability
of avoiding the slit. This is the additional boundary
comparison needed for the full physical domain.

Let $a$ be the supremum of $(\max(u,v)-U)_+$ on the folded
domain, and $b$ that of $(u+v-U-V)_+$. On the axis the two
old values agree, as do the two new ones. Thus the first
deficit there is bounded by $b/2$. Apply the maximum
principle to $u-U$ and $v-U$ on their respective old
domains. Their boundary values off the axis are nonpositive
at the upper and lower arcs and, for $v-U$, on the slit.
It follows that $a\le b/2$.

On the common domain the second difference extends evenly
and harmonically across the axis, by adding each function
to its reflection. At its lower boundary one old payoff
and $V$ vanish. On the reflected slit the difference is
$u-U$. Thus it is at most $a$ on these boundaries, and it
vanishes on the upper arc. Off the common domain the same
bound follows immediately. Hence $b\le a$. In these applications
finitely many endpoints may be omitted for bounded functions,
by adding arbitrarily small positive logarithmic barriers.
Consequently
$$
               U\ge\max(u,v),\qquad U+V\ge u+v .
$$

If the tree changes, the right gains an open piece across
an old lower arc, so $U-u$ is strictly positive inside
the old right half by the strong maximum principle. In
particular it is positive on the open reflected slit.
Thus $U+V-u-v$ cannot vanish at the origin. Otherwise its
nonnegative harmonic extension across the axis would be
identically zero on the connected common domain, contradicting
its limit $U-u$ on the slit. This proves strict improvement
at the center.

## Rebalancing and excluding ties

By [L-TIP-SPAN](lem-tip-span.md), between $h$ and $h_{P^+}$
the upper change in $P^+$ divided in absolute value by the
bank change is some $q\in[0,0.817]$. Use this $q$ above,
or zero if the parameters coincide. At the origin
$$
 (1+q)s(P^+)=A_{P^+}(h)+qB_{P^+}(h)
      >A_P(h)+qB_P(h)=(1+q)s(P).
$$
This proves (1). Each changed split leaves the left half or
enters the right half. By [T-ONE-CROSSING](thm-one-crossing.md)
the strict height comparison also holds at every moved
center $0\le x<1$.

For caps at least 4096 the [forced prefix](lem-forced-prefix.md)
includes $R$ in every winner. At lower caps the membership
check is part of [T-EVEN-RANGE](thm-even-range.md), including
the initial chain and the empty tree. This proves the
assertion at **every** cap $2m$. The multiset of distances
from $1/2$ now reconstructs the winner among trees with
that multiset. A distance occurring just once selects the
right member, a repeated distance selects both, and zero
selects the root. In particular two winners cannot differ by
one or several reflected exchanges. Exchanges between
different distances remain possible in this test.
