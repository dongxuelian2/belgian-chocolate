---
id: L-REMOTE-REPAIR
status: proved
statement: "For trees A,B satisfying the mesh bounds at √m with m−a,m+a leaves and at most 2d=o(m) exclusive splits in total, G(A)+G(B)≤2Gₘ+O(m⁻² a(d/m)^(2/3)), G=α². For two different m-leaf trees within m⁻³ of optimal G, with h exclusive splits on each side, the sum of inverse squared distances in units 1/m over opposite pairs is O(m^(−2/3) h^(5/3)). In particular two competing single refinements have parent midpoints at distance Ω(m^(−2/3)) in [0,1]."
requires: [T-TWO-SPLIT-SIZE, T-OPTIMAL-MESH, T-INCREMENT, L-PINNED-ARMS, L-PRICE-SPLICE, T-SPLIT-INTERACTION, T-SPLIT-THRESHOLD]
---

# Repairing both counts away from the changes

[Structure](main-structure.md) · [T-TWO-SPLIT-SIZE](thm-two-split-size.md) · [T-OPTIMAL-MESH](thm-optimal-mesh.md) · [T-INCREMENT](thm-even-increment.md) · [T-SPLIT-THRESHOLD](thm-split-threshold.md)

[L-PINNED-ARMS](lem-pinned-arms.md) · [L-PRICE-SPLICE](lem-price-splice.md) · [T-SPLIT-INTERACTION](thm-split-interaction.md)

Write $G=\alpha^2$ and $G_m=\max_{|P|=m}G(P)$ where size
counts leaves. For every split $i$ write $x_i$ for the
physical midpoint of its parent interval and put
$D_{ij}=m|x_i-x_j|$. Suppose $A,B$ satisfy the two mesh
bounds at $R=\sqrt m$ and have $m-a,m+a$ leaves. Use
$I=A\cap B$, $U=A\cup B$ in split sets and assume that
$U\setminus I$ has at most $2d=o(m)$ splits with $d$
an integer. We prove
$$
    G(A)+G(B)-2G_m\ll m^{-2}a(d/m)^{2/3}.                  \tag{1}
$$
The case $a=0$ is immediate, so take $1\le a\le d$.
The mesh bounds hold throughout $[I,U]$ by monotonicity
of the split weight. We take $m$ sufficiently large.

## A common set of incident steps

Take $3d$ distinct reduced interior rationals of denominator
in $[C\sqrt d/2,C\sqrt d]$. A fixed $C$ suffices by the
totient sum, enlarging it to cover small $d$. Their mutual
distances are at least $1/(C^2d)$. Discard all those within
$1/(4C^2d)$ of the midpoint of any split in $U\setminus I$.
At most $2d$ are discarded. Choose $d$
of the remaining vertices, denoted $v_i$.

By the [early stops](lem-pinned-arms.md#one-local-comparison),
all chosen vertices occur in $I$ and the right incident
progressions can be stopped at the same places for both
rows. The stopped portions are disjoint and have unsplit
side leaves. At denominator $q\asymp\sqrt d$ their physical
lengths are $O(m^{-1}(q/\sqrt m)^{-2/3})=
O(m^{-2/3}d^{-1/3})=o(1/d)$. The two rows consequently
have identical incident tails at each of these vertices.
Write $f_i$ for the last split of this right tail, $e_i$
for the next available one. Removal of $f_i$ and insertion
of $e_i$ are legal individually in either row. All resulting
rows retain the mesh bounds with fixed changed constants.
In particular, for every $j\in U\setminus I$,
$$
             \sum_i D_{j f_i}^{-2}\ll (d/m)^2 .            \tag{2}
$$
Indeed the midpoints of the $f_i$ are separated from each
other and from $x_j$ by $\gg1/d$. Sum the inverse squares
in order of distance. Take the set $Z$ of $a$ indices $i$
with least sums over $j$ in (2). Averaging gives
$$
      \sum_{i\in Z,\,j\in U\setminus I}D_{j f_i}^{-2}
                             \ll a(d/m)^2.
$$

## Comparing the two simultaneous repairs

Write $A^+=A\cup\{e_i\}_{i\in Z}$ and
$B^-=B\setminus\{f_i\}_{i\in Z}$.
These are legal and both have size $m$. By supermodularity,
$$
\begin{aligned}
 G(B)+G(A)-G(B^-)-G(A^+)
 &\le\sum_{i\in Z}\{G(U)-G(U-f_i)-G(I+e_i)+G(I)\}.
\end{aligned}                                                \tag{3}
$$
Indeed each deleted marginal is at most that at the full
union, and each added marginal at least that at the
intersection.
For the removal term at $U$, apply T-TWO-SPLIT-SIZE to
$I$ and $U-f_i$, whose union is $U$ and intersection
$I-f_i$. It gives
$$
 G(U)-G(U-f_i)-G(I)+G(I-f_i)
        \ll m^{-2}\sum_{j\in U\setminus I} D_{j f_i}^{-2}.
$$
The [centered trial](lem-price-splice.md#distributing-the-remaining-integer-error)
at $I$ gives
$$
 2G(I)-G(I-f_i)-G(I+e_i)
         \ll m^{-2}(q_i/\sqrt m)^{4/3}.
$$
This estimate uses only the mesh bounds. The linear count
terms cancel and the price at $R=\sqrt m$ is a constant
times $m^{-2}$. Adding the last two displays and using
(2) bounds (3) by
$$
      O\left(m^{-2} a\big((d/m)^2+(d/m)^{2/3}\big)\right).
$$
Optimality at the common count gives
$G(B^-)+G(A^+)\le 2G_m$. This proves (1).

## The interaction of two near winners

Suppose $P,Q$ have size $m$ and both scores are at least
$G_m-m^{-3}$. Put $h=|P\setminus Q|=|Q\setminus P|>0$
counting splits. Both trees have the mesh bounds by
[T-OPTIMAL-MESH](thm-optimal-mesh.md) since the deficits
are $o(m^{-2})$ in the single steps of
[T-INCREMENT](thm-even-increment.md). Also $h=o(m)$ by
[T-SPLIT-THRESHOLD](thm-split-threshold.md). Apply (1) to
the intersection and union with $a=d=h$. Now
$2G_m\le G(P)+G(Q)+2m^{-3}$. Apply T-TWO-SPLIT-SIZE to
$P,Q$ and absorb the scaled error $2/m$ to obtain
$$
 \sum_{i\in P\setminus Q,\ j\in Q\setminus P}D_{ij}^{-2}
                      \ll m^{-2/3}h^{5/3}.                  \tag{4}
$$

In particular at $h=1$ one has $D_{ij}\gg m^{1/3}$.
There is no logarithmic loss. The argument does not
require a supporting price for either row.
