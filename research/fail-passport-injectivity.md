---
id: F-PASSPORT-INJECTIVITY
status: proved
statement: "For arbitrarily large degrees d a single passport realized by a tree has at least exp(c√d) distinct simple full complex solutions with one and the same ξ=(1+√5)/2, for an absolute c>0. All the exhibited maps are decomposable and none is an ordered tree solution. Thus even the passport product for one realizable type need not be squarefree."
requires: [L-PASSPORT-DEGREE, T-TREE-FACTORS, L-MARKED-FAMILY, T-PRIME-TEST, L-TREE-GERMS]
---

# Repeated parameters in a single passport

[Structure](main-structure.md) · [Fixed orders](main-fixed-order.md) · [L-PASSPORT-DEGREE](lem-passport-degree.md) · [T-TREE-FACTORS](thm-tree-factors.md) · [L-MARKED-FAMILY](lem-marked-family.md) · [T-PRIME-TEST](thm-prime-test.md) · [L-TREE-GERMS](lem-tree-germs.md)

A possible arithmetic strategy is to drop the real
ordering, keep all simple solutions and try to show
that any one height recovers the grouped coefficients.
Here we give an infinite obstruction even with the
unordered data required to come from an actual tree.

## The inner map

Take $\phi=(1+\sqrt5)/2$ and
$$
         h(u)=\phi(u-1)/u^3 .
$$
Its three one-points are the roots of
$(u^2-\phi u+1)(u+\phi)$. Its only extra turn is
$u=3/2$ of value $v=4\phi/27$. For odd $k\ge1$ put
$$
    P_k(x)=\big(1-T_k(1-2x)\big)/2,\qquad h_k=P_k\circ h,
      \qquad D=3k ,
$$
where $T_k(\cos t)=\cos(kt)$. The cosine recurrence
gives a polynomial over the rationals. The two endpoints
are simple and fixed, and each fiber over zero and one
has $(k-1)/2$ further double points. This follows by
taking $t=i\pi/k$ for integers $0\le i\le k$ and using
the quadratic extrema of cosine. These fibers and the
order $k$ pole account for all ramification.

The numbers $v_k=P_k(v)$ are pairwise distinct and
avoid zero and one. Indeed the other embedding sends
$v$ to a negative number $v'$. Write $1-2v'=\cosh t$
for $t>0$. Then $P_k(v')=(1-\cosh(kt))/2$ strictly
decreases and stays negative. The three fibers of
$h_k$ therefore have the following orders.

* The zero at infinity has order two, the zero at
  $1$ is simple, and there are $(D-3)/2$ double zeros.
* Over one there are the same three simple points as
  for $h$ and $(D-3)/2$ double points.
* There is just the pole at zero of order $D$.

## Many outer maps of one type

For a positive integer $s$ put $j=2s$, $e=4j+1$.
We need at least $2^s$ distinct rational functions $G$
with three branch labels, simple zero at $0$, simple
one-point at $1$ and pole of order $2j+1$ at infinity.
The full lists of orders at zero, one and infinity are
$$
       (1^{j+1},3^j),\qquad (1,4^j),\qquad (2^j,2j+1),       \tag{1}
$$
where exponents indicate repetitions.

Use bipartite plane graphs. Rotations at the black and
white vertices give permutations of edges with those
vertex degrees as cycle lengths. The inverse product
counts faces by half their boundary lengths, since a
step traverses two successive edge sides. Use the
orientation convention for both rotations coming from
the oriented sphere. Connectedness gives transitivity.
By the gluing argument of L-MARKED-FAMILY this gives
three-value maps with these lists. The inverse construction
recovers the graph from the permutations by gluing the
rotations, so inequivalent marked graphs give distinct
maps on normalizing the three chosen points. Mark a
black leaf at zero, the unique white leaf at one and the
large face at infinity.

Construct a chain from the white leaf to the marked
black leaf. Every piece has an incoming edge to a
black vertex and an outgoing edge from a white vertex.
Join consecutive pieces by a single bridge serving
both purposes. Use the following two pieces, with
unmentioned connections in the outside face.

* A single piece consists of a black and a white vertex
  joined by two parallel edges. Inside this two-sided
  face join a new black leaf to the white vertex. The
  incoming and outgoing bridges are incident to the
  original two vertices.
* A double piece starts with a square $b,w,b',w'$
  in cyclic order, with $b,b'$ black. Double the edge
  $bw$ on the exterior. In the new two-sided face attach
  a black leaf to $w$. Attach another black leaf to
  $w'$ on the outside. Place the incoming bridge at
  $b'$ and the outgoing one at $w'$ on the outside.

For each of $s$ choices take either two consecutive
single pieces or one double piece. They can be joined
without crossings since all bridges use the outer
face. Every nonleaf black degree is three and every
nonleaf white degree is four. There are $j$ bounded
faces of boundary length four, counting a leaf edge
on a face twice. There are $4j+1$ edges by the black
degrees, leaving outside length $4j+2$. This proves
(1). Removing the bridges and reading along the chain
from the white leaf distinguishes the successive
pieces by their two or four nonleaf vertices. Counting
each double as two slots recovers all $s$ choices.

## Keeping the fourth value away from the labels

Take the first $2(e+2)$ positive odd $k$. Each $G$
has $e+2$ distinct points over the three labels by
(1), so at most $e+2$ choices of $k$ give $G(v_k)$
in these labels. By averaging, one $k$ works for
at least $2^{s-1}$ maps. For this fixed $k$ use
$$
                      f=G\circ h_k,\qquad d=eD .
$$
They are different since $h_k$ is surjective. The
distinguished pair is unchanged and all additional
orders are obtained by ordinary pullback. Each $f$
has just the extra simple turn at $3/2$, since all
critical values of $G$ are labels and $G$ is regular
at $v_k$. The five specified rays retain their required
labels and the pole order at zero is $(2j+1)D$.
The coefficient solutions are simple by the ordinary
velocity proof of T-PRIME-TEST in characteristic zero,
since $3/2\ne-1$. Distinct maps yield different grouped
solutions.

## Realizability of the common lists

Begin a fan at the endpoint of color $\infty$, with
$(2j+1)D-2$ triangles. Starting at the endpoint of
color zero the other neighbors alternate colors one
and zero, ending at color one. Hence there are
$D-3$ intermediate neighbors followed by $jD$ pairs
of intermediate neighbors of colors one and zero,
then the last neighbor. All intermediate neighbors
initially have two triangles.

For each of the specified $jD$ pairs attach a triangle
to its boundary edge, with new vertex of color $\infty$.
Attach one more across the edge joining the member of
color one to that new vertex. This leaves the original
pair with orders four and three and adds a vertex of
color $\infty$ of order two and one of color zero of
order one. The first $D-3$ intermediate neighbors
keep their double orders and the last neighbor keeps
its single order. With the two endpoint corrections
of T-TREE-FACTORS these are exactly the orders of the
composition. In fact each additional black or white
point or pole of (1) contributes $D$ copies of its
order, while $h_k$ supplies the unchanged orders and
the corrected pole. This polygon is a tree by dual
recursion from its base.

Finally $d=O(s^2)$ and tends to infinity. Each of the
exhibited maps has a nontrivial intermediate covering,
so its monodromy preserves blocks of size $D$ in the
generic fiber. This excludes an ordered solution by the
full symmetric monodromy of L-TREE-GERMS. The repeated
height is therefore an obstruction to a test on all
complex solutions and gives no tie of ordered winners.
