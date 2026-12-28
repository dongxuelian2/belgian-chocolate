---
id: T-POLE-DEGREE
status: proved
statement: "For any tree passport the integer B from the two rooted permutation triples in (1) is the total pole degree of z₁ on the marked covering of L-MARKED-FAMILY. It bounds the degree of the entire passport product of L-PASSPORT-DEGREE. Thus B may replace D in T-PASSPORT-SEPARATION. The count uses permutations of sizes strictly below the degree of the original map."
requires: [L-MARKED-FAMILY, L-TAME-MARKS, L-PASSPORT-DEGREE, T-PASSPORT-SEPARATION]
---

# A degree budget from two smaller covers

[Fixed orders](main-fixed-order.md) · [Structure](main-structure.md) · [L-MARKED-FAMILY](lem-marked-family.md) · [L-TAME-MARKS](lem-tame-marks.md) · [L-PASSPORT-DEGREE](lem-passport-degree.md) · [T-PASSPORT-SEPARATION](thm-passport-separation.md)

A rooted triple of size $n$ consists of three permutations
with product the identity, acting transitively on $n$
letters, with $n+2$ cycles in all including fixed letters,
and one distinguished letter. Use triples up to simultaneous
relabeling, preserving that letter. The cycles have labels
$0,1,\infty$ in the chosen cyclic order.

## The sum

Use the following finite list, with no polynomial solving.

* Choose a label $j$ and two **ordered** rooted triples
  $X,Y$ of positive sizes summing to $d$. Take $j$ last
  in the cyclic order. In each remove from the cycle lists
  the cycle of label $j$ containing the distinguished letter.
  Denote their respective lengths by $a,b$.
* Keep the remaining cycles on their own sides. Insert one
  central cycle of label $j$ and length $a+b$. Distinguish
  five cycles as the marks at $0,\infty,1,z_1,z_2$ in the
  $u$ coordinate in all ways consistent with the passport,
  including the individual labels and lengths. For example
  the central cycle can serve for the endpoint at infinity
  if $j=0$ and $a+b$ equals its prescribed order.
* Require that membership on side $X$ separate the pair
  $\{\infty,z_1\}$ from the pair $\{0,1\}$. That is, one
  whole pair lies on side $X$, and neither member of the
  other lies there. The central cycle is outside $X$.
  There is no side condition on $z_2$.

Sum over this list, counting each choice once, and put
$$
                            B=\sum \frac1a .                 \tag{1}
$$
No factorial for indistinguishable interior marks is
needed. A permutation of letters preserving a rooted triple
is the identity by transitivity.

## Counting a pole by lengths

A bounded edge of the valuation tree at a filled point
contributes its length to the pole order of $z_1$ exactly
when it separates the two pairs in the rule. In fact on
the axis between $0,\infty$ the projection of $1$ is at
level zero and the projection of $z_1$ at level
$\operatorname{ord} z_1$. The relevant edges are precisely
the intervening ones when the latter is negative. If the
positions were only labeled after further covering, divide
lengths and orders by its local degree.

Each of the pairs contains marks of different labels.
No edge in shape 2 of L-TAME-MARKS separates such pairs.
In shape 3 the length next to $X$ is $e_v/a$ by
L-MARKED-FAMILY, with $e_v$ the local degree of the extra
value map at this filled point. Thus an edge contributes
$1/a$ per nearby sheet of the covering over $v$. If both
edges contribute, they are counted in the two orders.

To verify the enumeration of sheets fix the two loops
away from $j$ and the product of the loops about $j,v$,
taking $v$ last. In shape 3 their actions on the two
orbits give the two triples. The endpoints of the
transposition about $v$ distinguish a letter on each side.
Conversely take their disjoint union and multiply the
last permutation on the right by this transposition.
This joins the two indicated cycles, supplies the permutation
about $j$, and gives the required four permutations when
the transposition is appended. The action is transitive,
the number of cycles over the three labels is $d+3$,
and the construction recovers the two rooted triples with
the specified contributing side. The orbit description
of L-MARKED-FAMILY verifies the assignments of all marks.
This is a bijection including the choice of edge and does
not assume the two triples different. Summing proves that
(1) is the pole degree on the compactified covering.

## Imposing the reciprocal pair

Put $F=z_1 z_2$. A pole of one position cannot occur at
a zero of the other. Indeed the three rays for
$1,z_1,z_2$ would then attach to the axis at three
different vertices with $1$ between. In shape 3 the
middle vertex supports just one ray of weight at least
two, whereas the mark at $1$ is simple. The other shapes
have too few vertices. Thus the pole degree of $F$ is
$2B$ by interchange of the two ordered positions.

Every retained solution in L-PASSPORT-DEGREE accounts for
two points with $F=1$, both on nonconstant components of
$F$. Otherwise varying $v$ would vary the grouped solution
with the product still one, contradicting simplicity.
Locally fixing the product allows the sum to serve as
coordinate of the unordered pair since the roots differ.
In particular a constant solution cannot hide a variation
of the turn or of $v$, both determined by the map.
On each nonconstant component the zeros of $F-1$ counted
with multiplicities have total degree equal to the pole
degree. This proves $\deg\mathcal H\le B$ and hence the
comparison assertion.

The possible loss is important. Some points with $F=1$
can lie on the filled boundary or give a nonsimple solution.
The sum does not assert that the map to the sum $z_1+z_2$
is one-to-one.
