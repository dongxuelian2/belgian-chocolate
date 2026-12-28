---
id: T-SPACE-SEARCH
status: proved
statement: "At any rational center in (−1,1), for F=Y or Y² and rational E≥0 with E=o(m⁻²), a single polynomial-space algorithm includes all trees within E of the maximum in a list without duplicates. Bit time is exp(O(log³(m+1)+(m⁴E)^(1/3))) times a polynomial in the input length. This also gives the all-centers list and the fixed-cap threshold enclosure in polynomial space with the cubed logarithm in the time bound."
requires: [T-CUT-SEARCH, T-SPARSE-EXCHANGES, T-CENTER-UNIFORM, T-TWO-SPLIT-SIZE, T-CENTER-SEARCH, T-QUASI-SEARCH, T-TREE-BITS, T-TREE]
---

# Polynomial space at the smaller list bound

[Fixed orders](main-fixed-order.md) · [T-CUT-SEARCH](thm-cut-search.md) · [T-SPARSE-EXCHANGES](thm-sparse-exchanges.md) · [T-CENTER-UNIFORM](thm-center-uniform.md) · [T-TWO-SPLIT-SIZE](thm-two-split-size.md) · [T-CENTER-SEARCH](thm-center-search.md) · [T-QUASI-SEARCH](thm-quasi-search.md) · [T-TREE-BITS](thm-tree-bits.md) · [T-TREE](thm-tree.md)

The [profile search](thm-quasi-search.md) has an explicit
cutoff and can certify its own coverage of the desired band.
Here we give a different algorithm with the same time bound
and polynomial working space together. It uses sufficiently
large fixed constants from the mesh and interaction estimates,
without specifying their numerical values.

## A uniform pair of mesh ideals

For $F=Y,Y^2$ write $F_m$ for its maximum over the $m$-leaf
trees, at a common center in $(-1,1)$. By T-CENTER-UNIFORM
there are fixed rational bounds $0<c<C$ and $\eta>0$
such that all rows with
$$
                      F_m-F(P)\le\eta m^{-2}
$$
lie between the two ideals of T-CUT-SEARCH, for all sufficiently
large $m$. Indeed if no such bounds exist, take successive
violations at increasing $m$ with $C=j$, $c=\eta=1/j$.
They give a sequence of losses $o(m^{-2})$ violating at least
one of the two uniform mesh estimates.

Use all trees before the fixed cutoff in size or when
$E+4m^{-8}>\eta m^{-2}$. The latter happens only at bounded
$m$ along each allowed sequence. Otherwise every tree in
the required band lies between the two ideals. There (1) of
T-CUT-SEARCH for $f=m^4F$ holds by T-TWO-SPLIT-SIZE and
T-CENTER-UNIFORM. This applies also on adding required
and forbidden splits, even when their constrained maximum
is far from the original one. The polynomial score bound
is uniform, and
[one height](thm-center-search.md#individual-heights-at-high-precision)
can be enclosed to arbitrary width with polynomial bit cost,
so the required evaluator is available.

## A prefix test

Use T-CUT-SEARCH to compute $F_m$ in an interval of width
$m^{-8}$, with lower endpoint $l$. Enumerate membership
of the allowed splits in a fixed order. For a tested prefix
apply the same procedure with those decisions imposed.
Discard an empty class. Compute an upper endpoint $u$
for its best $F$ at count $m$, again at width $m^{-8}$.
Continue when
$$
                              u\ge l-E .
$$
Every required tree survives along its path. Every successful
test admits a completion within $E+2m^{-8}$ of $F_m$,
even if later tests on that completion fail. At a given
depth, distinct prefixes have disjoint completions.
By T-SPARSE-EXCHANGES the number of successful tests per
depth is at most
$$
                 \exp\!\big(O(\log^3(m+1)+(m^4E)^{1/3})\big).
$$
There are polynomially many levels and at most two
children per successful test. A depth-first traversal thus
emits distinct trees within the stated time in bit operations,
up to a polynomial factor in the input length, with
polynomial space. In particular this cost uses no decision
on zero versus a very small algebraic gap.

## Two consequences

At center zero and $E=0$, apply T-TREE-BITS to the output
trees and combine their lower and upper endpoints as in
[T-QUASI-SEARCH](thm-quasi-search.md#consequences).
By T-TREE this gives a width $2^{-p}$ enclosure of the
threshold and a tree attaining at least the lower endpoint,
in $\exp(O(\log^3(m+1)))\operatorname{poly}(m,p)$ bit
time and polynomial space.

For all centers use the polynomial grid from
[T-CENTER-SEARCH](thm-center-search.md#enumerating-near-winners)
with $F=Y$ and $E=2m^{-4}$ at each center. Retain a tree
only the first time by rerunning any earlier lists.
This still takes $\exp(O(\log^3(m+1)))$ bit operations and
polynomial space. It includes every tree within $m^{-4}$
of first place at any center in the open interval.
