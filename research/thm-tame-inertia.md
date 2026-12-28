---
id: T-TAME-INERTIA
status: proved
statement: "At p>2d the local field of a tree of degree d≥3 with all marks individually adjoined has ramification index at most 3d, prime to p. Over the field of an ordered root λ the grouped coefficients are unramified except possibly in shape 3, where the relative index divides b/gcd(a,b) with the sides specified below. All such marked fields together at degree d are tamely ramified at p with inertia exponent dividing lcm(1,…,3d)."
requires: [L-LOCAL-BRANCHES, L-SYMMETRIC-TURN, T-PRIME-TEST, L-TAME-MARKS]
---

# Ramification at primes above twice the degree

[Structure](main-structure.md) · [Fixed orders](main-fixed-order.md) · [L-LOCAL-BRANCHES](lem-local-branches.md) · [L-SYMMETRIC-TURN](lem-symmetric-turn.md) · [T-PRIME-TEST](thm-prime-test.md) · [L-TAME-MARKS](lem-tame-marks.md)

Take any embedding in $\overline{\mathbb Q}_p$. Include the
positions of all marks and the scalar, with $u=0,1,\infty$
fixed, in the local field $E$. Write $z=\bar\xi$ and
$\lambda+\lambda^{-1}=\xi$. The five named rays are
$0,1,\infty,\lambda,\lambda^{-1}$.

In the exceptional shapes choose $X$ as follows. For
$z\ne2$ take the meeting of $0,1,\infty$. For $z=2$
take the vertex with four directions specified in
T-PRIME-TEST, calling it $X$ here. In shape 3 write $a$
for the node order on $X$ and $b$ for that on the
other side $Y$. Put $g=\gcd(a,b)$, $A=a/g$, $B=b/g$.
Call a named ray hidden when it is not incident to $X$.

| Reduction | Absolute index | Index over $\mathbb Q_p(\lambda)$ |
|---|---:|---:|
| Ordinary | at most $d-1$ | $1$ |
| Shape 2 | at most $2(d-1)$ | $1$ or $2$ |
| Shape 3, at least one hidden | divides $B$ | divides $B$ |
| Shape 3, none hidden | divides $2B$ or $3B$ | divides $B$ |

The relative factor of two in shape 2 is possible only
for two unnamed, equally weighted merging rays, and
disappears on passing to grouped coefficients. If
two named rays are incident to $Y$, the relative
index is one as well. In particular at $z=-2$ this
covers every shape 3 reduction. When $z\ne\pm2$ one
may replace $\mathbb Q_p(\lambda)$ by $\mathbb Q_p(\xi)$
without changing the relative index, by simple root
lifting. The table also holds for any full algebraic
solution in characteristic zero with the specified distinct marks and orders.

## Local counting

Work in a finite Galois field containing the data,
enlarging the unramified base to include all required
residue lifts. This does not change the indices.
We count the distinct images of a tuple under the
inertia group, or under inertia fixing the indicated
subfield for a relative index. This gives the index
by the usual local field degree formula. Indeed lifting
the nonzero residue classes as roots of unity gives
the maximal unramified part. Over that part the powers
of a uniformizer below the ramification index are a
basis by distinct valuations modulo the base value
group and successive residue approximation. The same
description in intermediate fields gives the orbit count.

Here are details on counting roots in a parameter disk.
If an integral series has first unit coefficient at
degree $k$, at most $k$ distinct arguments of positive
valuation give zero. Division by $T-\alpha$ for such
a root uses convergent tails of the coefficients and
lowers the residual order by one. Similarly, at a fixed
positive valuation $l$, substitute $T=\beta Z$ with
$v(\beta)=l$, divide out the minimum coefficient valuation,
and reduce. The result is a polynomial. In each nonzero
residue class the number of roots is at most its
multiplicity in that polynomial, by the same division
applied to series with coefficients tending to zero.

In the ordinary case lift the residual family using the
fourth value as in L-SYMMETRIC-TURN. One may take the
difference from any fixed unramified lift of this value.
The invertible linear system gives integral series by
the same recursion as in L-LOCAL-BRANCHES. The product
condition has first unit coefficient in degree at most
$d-1$ by L-SYMMETRIC-TURN. T-PRIME-TEST gives the
relative assertion.

## The distinguished directions

For $z\ne\pm2$ there are five different directions at
$X$, so at most one named ray is hidden. For $z=-2$
both members of the pair are hidden together. For
$z=2$ both $0,\infty$ are hidden together. In the
last two cases the remaining three named rays are
outside. These assertions follow from T-PRIME-TEST
and the single direction towards the trivalent vertex.
The last case requires shape 3 since the two labels
differ. In the preceding case, if the shape is 3
then both members of the pair lie on $Y$ since they
are simple.

Use the integral series of L-LOCAL-BRANCHES. In shape 3
replace $r$ by $R=r U(q,r)^{1/b}$ using a lift of a
residual unit root. This change has an integral inverse
near the origin by its unit derivative. Now $R^b=q^a$.
On a fixed branch write
$$
               q=T^B,\qquad R=\zeta T^A.                    \tag{1}
$$
Indeed $R^B/q^A$ is a $g$-th root of unity. Choose
$\zeta$ with $\zeta^B$ equal to it, and recover $T$
by integer powers of $q$ and $R/\zeta$ since $A,B$
are coprime. Inertia preserves the branch and these
unit choices. All the normalized parameters are
determined by the labeled coordinates over unramified
constants, and determine those coordinates in return.
Thus the inertia orbit of $T$ counts the index. Inside
a residue class of the ratio $T'/T$, the first
nonconstant term of any observed coordinate of the form
$T^i$ times a series unit, $p\nmid i$, distinguishes
the parameters. This follows by divided differences
when $T'/T$ reduces to one. We will use the character
$$
                 \sigma\longmapsto
                    \overline{\sigma(T)/T}                  \tag{2}
$$
of inertia. It is multiplicative since inertia fixes
residues. In shape 2 just use $T=q$.

## At least one hidden mark

Suppose first there is one hidden ray. The product
condition has unit linear term in $q$ at $r=0$.
Indeed (4) of L-LOCAL-BRANCHES moves just that ray to
first order and its displacement is nonzero. With the
other four rays fixed the derivative of the normalized
product is nonzero. For a member of the pair or the mark
at one this is immediate. For a change of the mark at
zero by $h$ the normalizing map is $(u-h)/(1-h)$,
giving derivative $2-z$. For a change at infinity use
inversion. All changes between coordinates with distinct
normalizations have unit derivative at the mark in
local parameters.

For $z=-2$ in shape 3 the two hidden rays have the
same nonzero first displacement $-C$ in the node
coordinate at $r=0$, so their product again has
nonzero derivative. For $z=2$ normalize the outside
triple $1,\lambda,\lambda^{-1}$ to $\infty,1,-1$
in that order. The reciprocal condition on the free
family is then that the two remaining positions sum
to zero. In fact inversion in the original coordinate
is the unique involution fixing the first position
and exchanging the next two, and it must interchange
the two remaining positions. The node reduces to zero
in the new chart by the four directions in T-PRIME-TEST.
The coefficient of the sum is a unit times $-2C$
or $1-2C$ by (4). Both are units since
$C=(a+b)/a$ and $a+2b\le2d<p$.

Each of these equations has constant term independent
of $r$ and remaining part $q$ times a unit. In shape 2
the root is unramified. In shape 3, (1) implies that
(2) takes values in the $B$-th roots of unity, and
its kernel fixes $T$ by the unit leading term.
This proves the stated absolute divisibility.
If both hidden rays lie on $Y$, fix the ordered
configuration of the five positions, as happens over
$\mathbb Q_p(\lambda)$. In an outside triple normalization
the hidden difference is $qr$ times a unit. Thus
(2) has order dividing $A+B$ as well as $B$, giving
the improved relative assertion.

The omitted hidden case is $z=-2$ in shape 2. The
merging pair has weights one. Apply L-SYMMETRIC-TURN
in $q^2$ for an absolute bound of $2(d-1)$ in $q$.
The ordered hidden difference is $q$ times a unit
in an outside normalization, giving relative index one.

## All five outside

Normalize three of the five and observe the remaining
two. In the residue field the motions of these last
two from the vector fields $1/x,1/x^2$ in (3) of
L-LOCAL-BRANCHES, after subtracting the projective
fields fixing the triple, are independent. A vanishing
combination after that normalization would have five
zeros and a numerator of degree at most four in the
finite chart. We can use the two normalized positions
as coordinates, and take integral linear combinations
of their differences from the three-value lift on $X$.
In particular one such observation starts with $q^2$
times a unit, since $C(1-C)/2$ is a unit. If
$1-2C$ is a unit, we can take another starting with
$q^3$ times a unit. To see the exact divisibility,
annihilate the normalized $1/x$ motion over the
unramified ring, which works for **all** $r$ in (3).

When the five positions are fixed, these two leading
powers force (2) to have order dividing $B$ in shape 3,
and to be trivial in shape 2. Its kernel fixes $T$ by
the first observation since $2B<p$ in shape 3. Here
$1-2C$ can fail to be a unit only in shape 2 with
equal weights. Then every outside observation is
even in $q$ and the first one fixes $q^2$ by its unit
derivative. The ordered interior marks could at this
point still be interchanged. We address this distinction
below.

For the absolute index use the normalized product minus
one. Its derivative on the simple pole motion vanishes
modulo $p$ exactly when the node reduces to $u=-1$,
by the calculation with the normalized field
$u(u-1)/(u-c)$ in T-PRIME-TEST, now with $c$ the node.
If it vanishes and $1-2C$ is a unit, the derivative
on the double pole motion is nonzero by the independence
just proved. In shape 2 this gives order two or three
in $q$. In the equal weight case use order two if the
derivative is nonzero and L-SYMMETRIC-TURN in $q^2$
otherwise.

In shape 3 a nonzero simple pole derivative gives
$T^{2B}$ times a unit after subtraction of the constant,
hence index dividing $2B$. For a vanishing derivative
modulo $p$ the full equation in (1) has the form
$$
          c_0+c_2 T^{2B} V(T)+T^{3B} W(T)=0,                \tag{3}
$$
where $V,W$ are units, $c_0,c_2$ are unramified constants
and $c_2$ is divisible by $p$. Indeed the entire
$q^2$ term factors through the fixed simple pole motion.
For a positive root valuation the reduced polynomial
of minimum terms has support in $\{0,2B,3B\}$. With
two terms the possible ratios (2) have order dividing
$2B,3B$ or $B$, and nonzero roots are simple since
$p>2d$. With three terms equality of valuations at
$2B$ and $3B$ gives $Bv(T)=v(c_2)$ integral, so (2)
has order dividing $B$. Each nonzero root has
multiplicity at most two, by differentiating the
polynomial in $Z^B$. The kernel of (2) gives at most
two images of $T$. Its stabilizer index in inertia
therefore divides $2B$.

## Markings and the splitting field

The index of a field of coefficients need not be the
same as that of all individually labeled marks. The
two equal merging weights in shape 2 with all named
rays outside illustrate this issue. The outside data
determine the **unordered** pair, while adjoining the
difference of its positions can still cost a square
root. In this case the relative bound for individual
labels is two.

For the compositum take the inertia action on all
conjugates. Each orbit length is prime to $p$ and
at most $3d$. On a finite Galois extension the subgroup
of inertia acting trivially on the residue of the ratio
of a uniformizer with its image is a $p$-group. Indeed
filter by the first order of the change of the uniformizer.
Starting at the second power each successive quotient
embeds additively in the residue field, and the filtration
terminates since inertia fixes the unramified base.
The subgroup is normal in inertia. Its orbits inside
any one inertia orbit therefore have equal size and
must be singletons. It fixes the compositum, so inertia
on it is cyclic, coming from a finite subgroup of the
multiplicative residue field. Its exponent divides
$\operatorname{lcm}(1,\ldots,3d)$ by the orbit lengths.

The table gives necessary local restrictions on a tie.
An absolute index of the common parameter must divide
the indices allowed by **both** descriptions. The result
does not force the two reductions to have the same
residual map.
