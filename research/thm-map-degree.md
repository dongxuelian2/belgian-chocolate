---
id: T-MAP-DEGREE
status: proved
statement: "At degree d=m+1≥3 the sum of the pole budgets (1) of T-POLE-DEGREE over all different tree passports is at most 27d⁵·8ᵈ. Restricting to passports represented by trees containing all fractions of denominator at most c√m gives O_c((8−η)ᵈ) for some η(c)>0. This bounds the total degree of the passport products and gives the corresponding comparison precision (3)."
requires: [T-POLE-DEGREE, L-PASSPORT-DEGREE, T-PASSPORT-SEPARATION, T-OPTIMAL-MESH, T-TREE-FACTORS]
---

# Bounding the total algebraic degree by counting planar maps

[Fixed orders](main-fixed-order.md) · [Structure](main-structure.md) · [T-POLE-DEGREE](thm-pole-degree.md) · [L-PASSPORT-DEGREE](lem-passport-degree.md) · [T-PASSPORT-SEPARATION](thm-passport-separation.md) · [T-OPTIMAL-MESH](thm-optimal-mesh.md) · [T-TREE-FACTORS](thm-tree-factors.md)

The quantity counted includes nonreal solutions and other
chambers. We count a passport once even if many trees have
it. We do not multiply its entire degree by the number of
orders of its factors.

## From permutation triples to maps

The rooted triples of T-POLE-DEGREE with $n$ letters encode
connected bipartite maps on the oriented sphere with $n$
edges, labeled vertex colors and a distinguished edge.
Use two permutations for the cyclic orders at the two
colors, one edge per letter. The cycles of the inverse
product describe the faces, with lengths equal to **half**
their degrees. This follows by walking alternately around
vertices of the two colors. The cycle sum $n+2$ gives
Euler characteristic two after the faces are filled.
This construction recovers the permutations up to
relabeling. By cyclic rotation we can count any prescribed
one of the three cycle lists as the face list.

Forget the vertex colors, designating the endpoint of the
distinguished edge of the first color as origin. The coloring
is recovered from distances since the graph is connected.
Consequently a coefficientwise majorant for the rooted
triples is the series $R$ for bipartite planar maps with
a distinguished vertex and edge, including the empty term.
Use [Bouttier, Di Francesco and Guitter, (2.5)](../docs/REFERENCES.md#marked-bipartite-planar-maps)
with nonnegative weights $g_{2k}=w_k z^k$ to get
$$
           R=1+\sum_{k\ge1}\binom{2k-1}{k}w_k z^k R^k .       \tag{1}
$$
A numerical upper solution bounds the sum by iteration
from one, since every nonconstant term on the right has
positive $z$ degree.

At $w_k=1$ take $z=1/8$ and $R=3/2$. This works because
$$
       \sum_{k\ge1}\binom{2k-1}{k} t^k
                       =\tfrac12((1-4t)^{-1/2}-1)
$$
takes value $1/2$ at $t=3/16$. The two nonempty triples
are counted together by $(R-1)^2$. There are three choices
of the common label, at most $(d+3)^5$ ways to choose the
five marks, and each summand in T-POLE-DEGREE is at most
one. The choices determine all passport data. The bound
is therefore at most
$$
                  3(d+3)^5\,8^d/4\le 27d^5\,8^d .
$$

## A strict exponential saving on the mesh family

Fix $c>0$. For every sufficiently large fixed integer $K$
and then for large $m$, at least $a(c)d/K^2$ of the marks
have multiplicity at least $K$, where $a(c)>0$ is independent
of $K$. Indeed take interior reduced fractions of denominator
$q\le c\sqrt m/(K+2)$. There are $\gg c^2m/(K+2)^2$ such
fractions. For example in the square of integer pairs up
to this bound, remove all pairs divisible by any common
integer greater than one. The lost fraction is at most
$\sum_{j\ge2}1/j^2<1$ and use symmetry off the diagonal.
From the creation of each such vertex follow the child
intervals retaining it on one side. The next $K$ insertions
there have denominators at most $(K+1)q$, hence are present.
This gives the claimed incidence count by T-TREE-FACTORS.

At least one color has a third of this many long cycles.
Undoing the joining operation of T-POLE-DEGREE loses at
most one such cycle in the two triples together. Use this
color for faces, summing over all three choices. Double
the weights $w_k$ for $k\ge K$, keeping the other weights
one. Set
$$
                 \epsilon=32(3/4)^K,\qquad z=(1-\epsilon)/8 .
$$
For large $K$ the numerical upper solution $3/2$ still
works. The extra terms at this value sum to at most
$4(3/4)^K$ by the geometric series. The original term
at $k=1$ alone has decreased by $3\epsilon/16$. Hence
the bound on the sum of the pole budgets becomes
$$
         \frac94(d+3)^5\left(\frac8{1-\epsilon}\right)^d
                       2^{1-a(c)d/(3K^2)}.                    \tag{2}
$$
Choose $K$ large and fixed so the exponential base is
strictly below eight, then absorb the polynomial cost.
By T-OPTIMAL-MESH the restriction holds with a common
positive $c$ for every optimizer at large sizes.

## Exact comparisons

Take the precision of T-PASSPORT-SEPARATION with the
smaller of the coefficient and pole estimates for each
tree. The uniform sufficient numbers of bits of absolute
precision for comparing squared thresholds are now
$$
   O(d^{12}\,64^d)\quad\text{for all trees},\qquad
   O_c((64-\eta')^d)\quad\text{on the mesh family}            \tag{3}
$$
for some $\eta'>0$. These use the elementary field-norm
bound with a factor $O(d^2)$ and the product of the two
degree budgets. They remain exponential bounds. A common
irreducible factor at the prescribed center is still
possible under the counting estimates.
