---
id: T-CENTER-SPACING
status: proved
statement: "Let P,Q be any m-leaf trees with losses E₁,E₂ in squared height at centers x,y in (−1,1), respectively, and h splits exclusive to each. Then |x−y|≪((h+1)/m)^(2/3)+(m(E₁+E₂))^(2/5). Every interval of centers of length C m^(−2/3) contains a tie for the maximum for large m, with one absolute C. In particular there are Ω(m^(2/3)) distinct tie centers and at least as many distinct winning rows up to constant factors."
requires: [L-MOVING-ARMS, T-CENTER-UNIFORM, T-TWO-SPLIT-SIZE, T-OPTIMAL-MESH, L-FLAT-BOUNDS, L-SPLIT-PRICE, L-PINNED-ARMS, L-TREE-GERMS]
---

# How far can the center move without changing the winner?

[Structure](main-structure.md) · [Fixed orders](main-fixed-order.md) · [L-MOVING-ARMS](lem-moving-arms.md) · [T-CENTER-UNIFORM](thm-center-uniform.md) · [T-TWO-SPLIT-SIZE](thm-two-split-size.md)

[T-OPTIMAL-MESH](thm-optimal-mesh.md) · [L-FLAT-BOUNDS](lem-flat-bounds.md) · [L-SPLIT-PRICE](lem-split-price.md) · [L-PINNED-ARMS](lem-pinned-arms.md) · [L-TREE-GERMS](lem-tree-germs.md)

For $G_P(x)=Y_P(x)^2$ let $E_P(x)$ be the difference from
the best value at that center with the same leaf count $m$.
Write $E=E_P(x)+E_Q(y)$ and $h=\#(P\setminus Q)$ in splits.
We prove, uniformly,
$$
    |x-y|\ll ((h+1)/m)^{2/3}+(m E)^{2/5}.                   \tag{1}
$$
This gives, for example, a lower bound $c m^{-1}|x-y|^{5/2}$
on the combined loss of using one row at both centers
when $|x-y|\ge C m^{-2/3}$.

## Moving a row inside the two mesh bounds

Every $m$-leaf row of loss $E_0$ at its center can be
changed to one satisfying the two mesh bounds at $\sqrt m$
without increasing the loss, by $O(m^2 E_0)$ single
exchanges. We can assume $m$ large.

Indeed a terminal split with the smallest selected weight
$W$ has $W\ll m^{-2}$ by
[the sorted count](lem-flat-bounds.md#sorting-the-gains).
Its removal costs $O(W)$ by
[L-SPLIT-PRICE](lem-split-price.md) and T-CENTER-UNIFORM.
In the coarsened partition, a leaf with the greatest
weight $W'$ has $W'\gg m^{-2}$ by the same count and
the ancestor rule. Its gain is $\gg W'$ by
[the maximal-weight comparison](thm-center-uniform.md#increment-and-mesh-bounds).
The proof there applies for sufficiently fine meshes.
For the remaining meshes the maximizing weight is bounded
below, since a leaf of length bounded below has bounded
denominators. A finite set of maximizing leaves then suffices,
and the gain at each is bounded below by its positive gain
at zero with just its ancestors present, up to a uniform
factor by T-CENTER-UNIFORM.

The greatest leaf weight cannot decrease under coarsening.
Thus if the smallest selected weight is below $c/m^2$
or the greatest leaf weight exceeds $C/m^2$, with $c$
small and $C$ large, removal followed by insertion as
above gains at least $c_0/m^2$. Repeat until both
conditions fail. This proves the claim.

It suffices now to prove (1) under the two mesh bounds.
The repaired rows have at most $h+O(m^2 E)$ differences
on either side and their losses are no larger. For
$mE\le1$ use $(mE)^{2/3}\le(mE)^{2/5}$, and otherwise
(1) is immediate.

## Two groups of tests

Take an integer $N$ with $h+1\le N\le c_1m$ for sufficiently
small $c_1$. Use the two intervals $[1/8,1/4]$ and
$[3/4,7/8]$. There are at least $4N$ reduced fractions in
each of denominators between $B\sqrt N/2$ and $B\sqrt N$,
for an absolute large $B$. This follows by counting coprime
pairs by Möbius inversion. For cutoff $D$ the count in
an interval of length $l$ is
$3lD^2/\pi^2+O(D\log(2D))$, by summing
$lq+O(1)$ before imposing coprimality.
These vertices have spacing at least $1/(B^2 N)$.
Discard those within $1/(4B^2N)$ of any exclusive parent
midpoint of the two rows. At most $2h$ vertices are lost.

Choose $N$ remaining vertices in each group, called
left and right. They have $z=q/\sqrt m\asymp\sqrt{N/m}$.
The common [early stops](lem-pinned-arms.md#one-local-comparison)
on their right branches cover lengths $O(m^{-2/3}N^{-1/3})$,
smaller than $1/(8B^2N)$ by the choice of $c_1$.
Thus both rows have the **same** last and next split at
each test site. All test sites can be used simultaneously.

For a row $P$, write $A_L(P,t),A_R(P,t)$ for the sums of
the $N$ gains $a_v(t)$ of L-MOVING-ARMS in the two groups.
Write $D_L,D_R$ for the corresponding deletion costs $d_v$.
All four sums are comparable to $Nm^{-2}$, and
$$
  D_i(P,t)\le(1+C(N/m)^{2/3})A_i(P,t),\qquad
  \frac{d}{dt}\log\frac{A_R(P,t)}{A_L(P,t)}\asymp1.         \tag{2}
$$
For the second estimate use the pairwise comparison in
L-MOVING-ARMS, averaged with the product of the two
normalized gain weights at $t$.

## Fixed-count inequalities

At $x$ remove the last steps on the left and add the next
ones on the right. The deletion loss is at most $D_L$
and the addition gain in the original row at least $A_R$,
by supermodularity. The correction for performing both
moves together is $O(N^2m^{-4})$, by
[T-TWO-SPLIT-SIZE](thm-two-split-size.md) and
[T-CENTER-UNIFORM](thm-center-uniform.md) at the separated
sites. Explicitly compare $P$ and the new row, whose
intersection and union with $P$ implement the deletions
and additions separately. Their mesh bounds still hold.
The new row has count $m$, so
$$
            A_R(P,x)-D_L(P,x)
                       \le E_P(x)+O(N^2m^{-4}).
$$
Use the reverse test too, interchanging the groups.
By (2) and the two-sided size bounds,
$$
 \left|\log\frac{A_R(P,x)}{A_L(P,x)}\right|
       \ll (N/m)^{2/3}+m^2 E_P(x)/N .                       \tag{3}
$$
The same holds for $Q$ at $y$.

## Transferring the test to the other row

At any fixed $t$, compare the next-step gain on $P$ and
$Q$ by first using their intersection in split sets.
For a next step $e$ it is available even in the intersection.
Its marginal difference between that base and $P$ is
a supermodularity difference for $P$ and the intersection
with $e$ added. The same comparison applies to $Q$. Thus
$$
 |a_e(P,t)-a_e(Q,t)|
     \ll m^{-4}\sum_{j\in P\triangle Q}|x_e-x_j|^{-2},
$$
where $x_e,x_j$ are parent midpoints. For a fixed $j$
the inverse-square sum over test sites is $O(N^2)$ by
spacing and the exclusions around $x_j$. Hence
$$
  |A_i(P,t)-A_i(Q,t)|\ll m^{-4}h N^2.
$$
The corresponding logarithmic error is $O((N/m)^2)$.
Use this at $t=y$ in (3) for $Q$, then integrate the
second inequality of (2) for $P$ from $x$ to $y$. We obtain
$$
             |x-y|\ll (N/m)^{2/3}+m^2 E/N .
$$
Take $N=\max(h+1,\lceil m(mE)^{3/5}\rceil)$.
If this exceeds $c_1m$ the proposed bound (1) is trivial.
Otherwise this proves (1).

## Ties near every center

The set of centers at which any one row maximizes has
diameter at most $C_2 m^{-2/3}$. In an interval without
a tie the winning row is locally constant by finiteness
and continuity, hence constant. Every interval of length
$2C_2m^{-2/3}$ inside $(-1,1)$ must therefore contain a tie.
There are $\gg m^{2/3}$ such disjoint intervals and at
least this order of magnitude of distinct winning rows,
by testing points more than $C_2 m^{-2/3}$ apart.
The ties at fixed size form a finite set by L-TREE-GERMS.

In particular for **each** sufficiently large $m$ there
is a strictly positive tie center $O(m^{-2/3})$ and also
a strictly negative one of that magnitude or smaller.
Only a tie at exactly zero would disprove uniqueness at
the original even cap. Perturbing the center can encounter
ties for first place arbitrarily close to it.
