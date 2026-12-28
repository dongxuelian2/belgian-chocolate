---
id: T-HEIGHT-DENOMINATORS
status: proved
statement: "For degree d=m+1≥3 every value ξ=4δ²−2 of a tree, and every root of (2) of L-PASSPORT-DEGREE, becomes an algebraic integer after multiplication by lcm(1,…,d−1)^(7d). In particular every prime divisor of the leading coefficient of its primitive minimal polynomial is strictly less than d."
requires: [L-THREE-FIBER-METRIC, L-PASSPORT-DEGREE, T-TREE-FACTORS]
---

# Denominators of the reciprocal-pair parameter

[Fixed orders](main-fixed-order.md) · [Structure](main-structure.md) · [L-THREE-FIBER-METRIC](lem-three-fiber-metric.md) · [L-PASSPORT-DEGREE](lem-passport-degree.md) · [T-TREE-FACTORS](thm-tree-factors.md)

Take a retained solution of L-PASSPORT-DEGREE in the
$u$ coordinate. Only the following information is needed.

* There are $d+3$ distinct marks over the three values.
* At $0,\infty$ the labels are respectively pole and zero.
* At $1$ there is a **simple** zero.
* Two marks of label one are $\lambda,\lambda^{-1}$,
  with $\lambda+\lambda^{-1}=\xi$.

Apply any embedding into the algebraic closure of $\mathbb Q_p$.
Use $v(p)=1$ and put $L_p=\lfloor\log_p(d-1)\rfloor$.
If $v(\xi)<0$, choose the ordering with
$v(\lambda)=-v(\xi)=l>0$. We prove
$$
                             l\le 7d L_p .                    \tag{1}
$$

## Two mixed directions

Use the tree and functions $H,e$ of L-THREE-FIBER-METRIC.
On the axis from zero to infinity the three positions of
levels $l,0,-l$ are branch vertices $U,O,V$, from the
attachments of $\lambda,1,\lambda^{-1}$. Every interior
edge of either path from $O$ to $U,V$ has marks of more
than one label on **both** sides.

No $n_X$ of (4) there or anywhere else equals $d$. Indeed
at such an $X$ every direction would contain marks of just
one label, since the weights in each direction have their
minimum repeated and that minimum would be zero. For this
to happen $X$ must lie both on the path between $0,\lambda$
and on the path between $\infty,\lambda^{-1}$. Those paths
are disjoint. Consequently the branch height sum after
one deletion is at most $3d L_p$ by (5) of that lemma.

## Constant edges

If $H$ is constant along an original edge, the three
direction weights on each side are equal, by affinity of
the individual valuations and their repeated minimum.
Conversely these equalities give constancy. Call such
edges balanced for this proof. They do not include rays
to single marks. On every connected group of balanced
edges we claim
$$
                              0\le e\le L_p .                 \tag{2}
$$
At a vertex also incident to an unbalanced edge take a
nonzero weight difference in its direction. Its absolute
value is at most $d-1$, since a balanced direction already
contains at least one unit of **each** color. The Laurent
estimate in L-THREE-FIBER-METRIC gives (2) at this vertex.

At an internal point with all directions balanced the
sum of outgoing slopes of $e$ equals
$\operatorname{valence}-2-{\bf1}_{c_0}$ by (2) of that
lemma, even at $H=0$ since the three slopes in a direction
coincide. All slopes on balanced edges are nonzero integers
after subdivision at $c_0$, by the vanishing Laurent constant.
An internal maximum would require the sum to be at most
minus the valence, impossible even at a bivalent $c_0$.
This proves (2). On each original balanced edge $e$ is
monotone, since at the only possible internal corner
its slope changes by just one. Hence the edge has length
at most $L_p$.

## Using the simple point

Among the two paths $OU,OV$ at least one has sum of
vertex heights at most $3d L_p$. Indeed, if a largest
copy can be removed outside one of the paths, or if $O$
itself has more than one largest copy, this follows at
once. The only possible difficulty is a strict maximum
at a trivalent $O$. In that case $H(O)>0$ and both outgoing
slopes to $U,V$ are at most $-1$, by affinity and the
heights at the next branch points. The slope in the
third direction is at least two, since $\Delta H=0$ there.
It cannot reach a further branch vertex since that vertex
would be higher. This direction must therefore be the
single ray to $1$, whose slope is one. This rules out the
difficulty.

On the selected path the length of every nonconstant edge
is at most the sum of the heights at its two ends, by the
nonzero integral slope. There are at most $d$ bounded
edges in the whole tree since it has $d+3$ rays. Thus
$$
                    l\le 2\cdot3d L_p+dL_p
$$
as required.

## Integrality

The prime exponents of $\operatorname{lcm}(1,\ldots,d-1)$
are $L_p$. By (1) every conjugate of the scaled parameter
has nonnegative valuation above every prime. The monic
minimal polynomial of the scaled parameter therefore has
rational coefficients integral at every prime, hence
integer coefficients. Substituting the scaling factor
times the variable and taking the primitive part gives
the leading-coefficient claim.

This restriction concerns $\xi$, not arbitrary branch values
of a four-point covering. The argument at $O$ would allow
a long central separation for a multiple mark in place of
the prescribed simple zero.
