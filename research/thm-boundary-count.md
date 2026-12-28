---
id: T-BOUNDARY-COUNT
status: proved
statement: "At d≥3 the number of distinct full complex solutions for the tree passport of L-PASSPORT-DEGREE, without any simplicity or reality condition, is at most B−C−S. Here B is the pole degree in T-POLE-DEGREE, C the separating-edge sum below and S the inversion quotient count. An ordinary contact of order k uses k units in this bound."
requires: [T-POLE-DEGREE, L-PASSPORT-DEGREE, L-MARKED-FAMILY, L-LOCAL-BRANCHES, L-SYMMETRIC-TURN]
---

# Two losses from the pole count

[Structure](main-structure.md) · [Fixed orders](main-fixed-order.md) · [T-POLE-DEGREE](thm-pole-degree.md) · [L-PASSPORT-DEGREE](lem-passport-degree.md) · [L-MARKED-FAMILY](lem-marked-family.md) · [L-LOCAL-BRANCHES](lem-local-branches.md) · [L-SYMMETRIC-TURN](lem-symmetric-turn.md)

Use full degree, all specified multiplicities, nonzero
scale and pairwise distinct marks. Count the solution
in grouped coefficients, so the order of the two simple
positions over one is forgotten. Work on the complex
compactified covering of L-MARKED-FAMILY. Put $F=z_1z_2$.
By L-SYMMETRIC-TURN no component has $F$ identically
one. Thus there are exactly $2B$ zeros of $F-1$ with
multiplicities on the compact covering. Interior points
use two copies for each grouped solution. We now charge
two disjoint classes of filled points against this budget.
Both sums are computed by [finite permutations](../scripts/pole_degrees.py).

## The edge sum C

Use the ordered rooted triples and inserted central cycle
of T-POLE-DEGREE, with its five distinguished cycles.
Replace the membership condition on $X$ by separation of
the two sets
$$
                  \{0,\infty\},\qquad\{1,z_1,z_2\}.
$$
One set must be on $X$, the other outside $X$ including
the central cycle. Sum $1/(2a)$ for these choices, where
$a$ is the node order at $X$.

Indeed on every such edge both $z_i$ approach one in the
normalized chart. The order of $z_i-1$ is at least the
sum of these edge lengths at the given point. To see
this, use the axis joining $0,\infty$ with the attachment
of $1$ at level zero. Both $z_i$ follow the ray towards
$1$ along each such edge before separating. The product
minus one has at least this order as well. Each adjacent
length contributes $1/a$ per nearby sheet by the proof
of T-POLE-DEGREE. Dividing by two gives the asserted sum.

## The inversion count S

Use shape 3 with the following assignments. On $X$
place the two endpoints $0,\infty$ and the two ordered
simple positions over one. Put the simple zero marked
$1$ on $Y$. The joining label is one and its weight
at $X$ is $a$. On $X$ normalize the endpoints and put
the node at $u=1$. Require
$$
                 f_X(1/u)=1/f_X(u),\qquad z_2=1/z_1 .       \tag{1}
$$
The endpoint orders must therefore coincide, say at $h$.
On $Y$ use a rooted triple as in T-POLE-DEGREE, with
node order $b$ over one. Choose its simple zero marked
$1$. The central cycle has weight $a+b$ over one.
Keep precisely the choices giving the required passport.

At a filled point with these data, $F-1$ has order
at least the length on the $X$ side. Indeed take an
outside normalization by three of its four named marks.
In L-LOCAL-BRANCHES the remaining outside mark has
displacement divisible by $q^2$ and the hidden mark
at $1$ has displacement from the node divisible by $q$.
The proof by formal series works verbatim with complex
coefficients and Laurent series over the local parameter,
labeling individual positions on a further cover as
needed. The product in the original normalization is
regular in these positions, with constant term one by
(1). The order of $q$ is the stated length. There is
no edge of the preceding separating type in this case.

Here is an enumeration entirely by permutations. For
the side $X$ of degree $n$ take a three-value map of
degree $n$ on the quotient sphere, counted up to changes
of its source, with the following conditions.

* At zero the orders are one or two.
* Among all points over zero and one exactly two have
  odd order. Distinguish one of these over one, of order
  $a$. Also distinguish a point of order two over one.
* Distinguish a pole of order $h$.

Each pole gives a zero and pole of the same order on
$X$. The distinguished pole gives its two endpoints.
Each even order $2k$ above one gives two marks of order
$k$, the distinguished order two giving the pair.
Each odd order over one gives one mark of unchanged
order, the distinguished odd point giving the node.
The other points over zero give no marks on $X$.
Sum **one** per such quotient choice and rooted choice
on $Y$, including the assignment of its simple zero.
This is $S$.

## Verification of the quotient rule

For (1) take the quotient coordinates
$$
           x=(u+1)^2/(4u),\qquad w=(f_X+1)^2/(4f_X).
$$
Then $w=R(x)$ for a rational map of degree $n$.
Ramification away from $0,1,\infty$ is impossible by
the two degree-two maps and the three-value property.
The source fixed points are $u=1,-1$, mapping over
$w=1$ or $0$. The local degrees of $f_X$ there are
odd, by the two involutions in local sign coordinates.
At a point over $f_X=-1$ this degree must be one.
The power rule gives all the indicated orders of $R$.

Conversely normalize the quotient source so the
distinguished odd point is $x=1$, the other odd point
$x=0$, and the specified pole $x=\infty$. Then
$R(R-1)$ is $x(x-1)$ times a rational square by its
orders everywhere on the sphere. Substitution of
$x=(u+1)^2/(4u)$ therefore gives rational roots of
$$
             f_X^2+(2-4R(x))f_X+1=0 .
$$
They are exchanged under inversion of $u$, since
$x(x-1)$ is not a square before substitution. Choose
the unique root giving a zero at infinity. The power
rule recovers exactly the marks above, and no other
ramification. The chosen order two lifts to two distinct
simple points exchanged by inversion.

The quotient has no automorphism preserving the three
distinguished points. Thus in a rooted count at the
specified pole we divide by $h$ to remove that root.
For the corresponding $X$ we have two orderings of the
pair and $a$ choices of the letter on the node cycle.
They are all different in the marked count, as the
endpoints and node fix its coordinate. Each contributes
$1/(2a)$ after division by two as for the first sum.
This proves the factor one. The argument uses the
cycle-to-map correspondence of L-MARKED-FAMILY, also
valid with just the three branch labels by the same
gluing proof.

The two subtractions give the bound in the statement.
There can be further losses, for instance at a merger
of the two simple positions over one in a map of the
original degree.
