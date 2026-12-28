---
id: T-ORBIT-COUNT
status: proved
statement: "For a finite collection of passports at fixed d, suppose b_T is any upper bound from L-PASSPORT-DEGREE or T-POLE-DEGREE or T-BOUNDARY-COUNT and n_T nonsingular ordinary solutions over F̅_p are exhibited at one p>d, with pairwise different ξ across the whole collection. Then the degree lost on taking the squarefree part of the product of (2) of L-PASSPORT-DEGREE is at most the sum of b_T−n_T. In particular k distinct tied trees from the collection require a common parameter of degree at most that sum divided by k−1."
requires: [T-PRIME-TEST, L-PASSPORT-DEGREE, T-POLE-DEGREE, T-BOUNDARY-COUNT, T-TREE-FACTORS]
---

# Charging a collision to absent conjugates

[Structure](main-structure.md) · [Fixed orders](main-fixed-order.md) · [T-PRIME-TEST](thm-prime-test.md) · [L-PASSPORT-DEGREE](lem-passport-degree.md) · [T-POLE-DEGREE](thm-pole-degree.md) · [T-BOUNDARY-COUNT](thm-boundary-count.md) · [T-TREE-FACTORS](thm-tree-factors.md)

Take $n_T$ solutions as in the statement, with invertible
coefficient Jacobian. Use a common residue extension and
the lifting argument of T-PRIME-TEST. All lifted parameter
values belong to the characteristic-zero passport products
and are distinct, since their residues are. For the product
$P=\prod_T\mathcal H_T$ this gives
$$
 \sum_T n_T\le \deg\operatorname{rad}P
             \le\deg P\le\sum_T b_T.
$$
Here the radical means the monic squarefree part in
$\mathbb Q[Z]$. The omitted solutions are unconstrained,
in particular they may have either exceptional reduction.
They need not admit nonsingular reductions anywhere at
the prime in use.

If $k\ge2$ ordered trees have the same parameter $\xi$,
they give $k$ distinct solutions and the minimal polynomial
of $\xi$ divides $P$ to at least this power by
L-PASSPORT-DEGREE. Consequently
$$
        (k-1)[\mathbb Q(\xi):\mathbb Q]\le
                          \sum_T(b_T-n_T).                    \tag{1}
$$
Only the passports of the proposed trees need be included.
The same proof applies with $n_T$ distinct characteristic-zero
parameters certified directly, omitting the residue step.

## A refinement with degrees over the residue field

Write $g_T=b_T-n_T$. Suppose $k_T$ of the $k$ trees have
type $T$, and let the common parameter have degree $r$.
If the witness sets are closed under Frobenius, in each
passport it must be possible to select some whole
Frobenius orbits of the witness parameters with total
length $s_T$ satisfying
$$
         s_T\ge\max(0,k_T r-g_T),\qquad \sum_T s_T\le r .
$$
Indeed take all witnesses whose lifted parameter satisfies
the characteristic-zero minimal polynomial. The lifts are
equivariant by uniqueness, or use a common unramified
extension and lift the Frobenius image of its defining
generator as another simple root of its defining polynomial.
Thus the selections are unions of orbits. At most $g_T$
solutions are missing in each type, and the selected lifted
values are distinct. This proves the inequalities.
One can intersect these necessary integer tests at several
primes before any large-precision real comparison.
