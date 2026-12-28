---
id: L-LOCAL-BRANCHES
status: proved
statement: "At p>d≥3, in either exceptional shape of L-TAME-MARKS with at least three outside rays at X, all labeled lifts before imposing the reciprocal pair are given by the integral series below. Shape 2 has one parameter q. Shape 3 has parameters q,r with q^a=r^b times a unit. The first two outer motions are (3), and the inner positions have the first terms (4)."
requires: [L-TAME-MARKS, T-PRIME-TEST]
---

# Coordinates near a merger of marks

[Fixed orders](main-fixed-order.md) · [L-TAME-MARKS](lem-tame-marks.md) · [T-PRIME-TEST](thm-prime-test.md)

Work over the integers of a sufficiently large finite
unramified extension of $\mathbb Q_p$, allowing further
extensions for the values of the variables. We label
all rays individually, free the two simple positions
over one, and fix the reduced maps and ray assignments.
At a height-zero vertex $X$ call the actual incident
rays **outside**. The additional mark on the reduced
map pointing towards the trivalent vertex will be
called the node. Take at least three outside rays.

## Coordinates and parameters

Permute the target values to put the node over zero.
Place it at the origin of a coordinate $x$ on the
reduced source at $X$. Put all marks in the finite
plane, avoiding $0,1,\infty$ as values of the map at
the point at infinity. Lift this three-value map with
any three outside positions fixed at prescribed lifts.
This is unique in its residue class. Indeed for degree
$N$ write the map as a scalar times the product of
$(x-x_i)^{m_i}$, with positive orders at zeros and
negative orders at poles. Require value one to the
specified orders at the remaining positions. There
are $N$ equations in the scalar and $N+2-3$ positions.
The coefficients up to each order can be taken by
Taylor expansion with unit denominators. A kernel
vector gives the inverse velocity of T-PRIME-TEST,
regular everywhere since all critical points are
accounted for. It vanishes at the three fixed
positions and is zero. This kills the entire vector.
Successive linear correction gives the lift. Translate
the coordinate to put its node exactly at zero.

Write $n$ for the order there. Use the following signed
weights $M,N'$ and put $C=M/n$.

| Shape | $n$ | $M$ | $N'$ |
|---|---:|---:|---:|
| 2, rays of weights $a,b$ | $a+b$ | $a$ | $b$ |
| 3, weights $a,b$ at the nodes on $X,Y$ | $a$ | $a+b$ | $-b$ |

Thus $M+N'=n$. In shape 2 place the two rays at
$w+(1-C)q,w-Cq$. In shape 3 put the central ray and
the rays from $Y$ at
$$
         w+(1-C)q,\qquad w-Cq+qr y_i,                       \tag{1}
$$
respectively. The reduced coordinate on $Y$ has its
node at infinity. Use the signed orders $m_i$ there
of its finite zeros and poles, of sum $-b$. Normalize
by $\sum m_i y_i=0$ and fix one difference of two
distinct finite marks. The translation and the scale
are uniquely fixed since $b$ and the difference are
units. The lift of the three-value map at $Y$ is
again unique by the same argument with this affine
normalization. In particular there are enough marks
even when its degree is one.

Every actual lift sufficiently specified by these
residues has these coordinates. Fix the three outside
positions at the same lifts by a projective change.
In shape 3 the weighted center of the inner marks is
$w-Cq$. Its distance to the central ray gives $q$,
and the chosen difference then determines $qr$.
The two positive lengths give positive valuations of
$q,r$. In shape 2 just take the difference and the
weighted center.

## The equations in these coordinates

Form the rational function using the signed powers of
the factors just described, with a free scalar. At the
outside one-points impose the full Taylor equations
as before. Their specialization at $q=r=0$ is exactly
the square system on $X$ with node position $w$.
In shape 2 this suffices.

In shape 3 write $D(x)$ for the scalar times the
product over outside zeros and poles. In the $y$
coordinate the rational function becomes
$$
 D(w-Cq+qr y)\, U\,(r y-1)^{a+b}
                  \prod_i(y-y_i)^{m_i},\qquad
                       U=q^a/r^b.                            \tag{2}
$$
This quotient is a unit by the length ratio. First
regard $U$ as an independent unknown and impose the
one-point Taylor equations at the finite marks of
$Y$. At $q=r=0$ they are precisely the square system
on $Y$, with scale $(-1)^{a+b}D(0) U$. The linear
system in the outside and inside variables is block
triangular with both diagonal blocks invertible.
Consequently all unknowns, including $U$, are integral
power series in $q,r$. This follows recursively by
total degree, solving with the same matrix each time.
The series converge for positive valuations and
give the unique solution with those parameters in the
specified residue class by the minimum valuation
argument of T-PRIME-TEST. It remains to impose
$q^a=r^b U(q,r)$. Conversely on this locus the two
sets of equations fit together and account for all
three fibers, with all points distinct for nonzero
parameters of positive valuation.

## The first motions

Normalize by the three fixed outside marks in the
$x$ coordinate. The outside positions and $w$ have
no term of order one in $q$, even with $r$ free.
Indeed the factors near zero have signed sum of
first displacements zero about $w$. The outside
equations to first order are thus homogeneous
with invertible derivative. Their constant terms
in $q$ are the fixed three-value lift independently
of $r$.

For the coefficients of $q^2,q^3$ in the outside
positions the following vector fields give the
motions, up to the polynomials of degree at most
two making them vanish on the normalizing triple.
Here $A,J$ are integral series and $r$ is omitted
in shape 2.
$$
\begin{aligned}
 q^2:\ &\frac{A(r)}x,
        & A(0)&=\frac{C(1-C)}2,\\
 q^3:\ &\frac{J(r)}x+\frac{B(r)}{x^2},
        & B(0)&=\frac{C(1-C)(1-2C)}3 .                     \tag{3}
\end{aligned}
$$
To check this, take the coefficients of the rational
function at those two orders and divide their negatives
by the derivative of the lifted map on $X$. At every
outside mark the resulting field is regular and gives
the position coefficient, by the local power rule.
There are no cross terms from the first order.
It is also regular elsewhere off the node, including
at infinity as a vector field. At the node, in the
quotient of the function by its constant term in $q$,
the highest pole of the coefficient of $q^i$ for
$i=2,3$ is of order at most $i$, with coefficient
$-\sum m h^i/i$ at that order. Here $m$ ranges over
the signed weights in the cluster and $h$ is the
coefficient of $q$ in its position. This is the
expansion of the product using $\sum m h=0$.
The logarithmic derivative of the map on $X$ has
leading term $n/x$. This gives (3), since at $r=0$
the two weighted displacements are $1-C,-C$ with
weights $M,N'$.

In particular both a change of normalization and its
inverse fixing a different outside triple are regular
series when the reduced triple is distinct. In the
original normalization the hidden positions have
first terms
$$
       q(1-C)+O(q^2),\qquad
       q(-C+r y_i)+O(q^2),                                  \tag{4}
$$
with the second expression read as $-Cq+O(q^2)$
for the second ray in shape 2. All the estimates here
are divisibilities in integral power series rings.
