---
id: T-CENTER-INTERVALS
status: proved
statement: "Given m and p≥1 one can mark rational intervals of total length ≤2⁻ᵖ in (−1,1) and print the unique m-leaf winning tree on every complementary interval, in exp(O(log⁵(m+1))) poly(m,p) bit time. The number of centers with any tie for the highest tree is exp(O(log⁵(m+1))) at most. The marked set may contain zero."
requires: [T-CENTER-SEARCH, T-CENTER-EXCEPTIONS, L-JET-SEPARATION, L-TREE-GERMS, L-CENTER-KERNEL, T-TREE]
---

# Certifying uniqueness and the actual winning words on intervals

[Structure](main-structure.md) · [Fixed orders](main-fixed-order.md) · [T-CENTER-SEARCH](thm-center-search.md) · [T-CENTER-EXCEPTIONS](thm-center-exceptions.md) · [L-JET-SEPARATION](lem-jet-separation.md) · [L-TREE-GERMS](lem-tree-germs.md) · [L-CENTER-KERNEL](lem-center-kernel.md) · [T-TREE](thm-tree.md)

We give rational certificates of the **ordinary preorder bits**
of the winning tree simultaneously on intervals of the center
variable. The algorithm may leave intervals of prescribed
small total length undecided. In particular it does not
assume that there are no ties at the original center.

Take the [single list](thm-center-search.md) for the entire
segment, removing duplicates. Use degree $d=m+1$ and write
$C_m=\exp(O(\log^5(m+1)))$, permitting the constant to change
between uses. There are at most $C_m$ pairs in the list.
By [the intersection bound](thm-center-exceptions.md#the-dependence-on-a-requested-exceptional-length)
they have $O(C_m d^7)$ real intersections in total.
At bounded degrees use analyticity and distinctness from
[L-TREE-GERMS](lem-tree-germs.md). Since every possible
winner is in the list this proves the bound on the number
of ties **as a count of centers**. The two smallest counts
are immediate. For the effective construction use $d\ge3$.

## An explicit disk for interpolation

We record conservative constants so that the tests do not
need an unspecified cutoff in the degree. Set $w=1/c$ and
denote the real positions of the fiber marks by $a$.
With $e_a$ as in [the differential system](lem-jet-separation.md#analytic-neighborhoods)
put
$$
 L=1-x^2+y^2+wx(x^2+y^2-1),\qquad
 b_0=\frac{(1-wx)^2+(wy)^2}{L}.
$$
The equations there give
$$
\begin{aligned}
 y'&=y\,[w(x^2+y^2+1)-2x]/L,\\
 a'&=b_0(1-a^2)/(1-wa),\\
 w'&=-b_0\left(2+(1-w^2)\sum_a e_a/(1-wa)\right).
\end{aligned}
$$
For real $|x|\le1$ we have $2\le y\le2^{15}$, $0<w\le1/5$,
$|a|\le1$ and $L\ge 16/5$ by
[L-CENTER-KERNEL](lem-center-kernel.md). In the complex
polydisk of radius $2^{-50}$ about such a state, including
the time coordinate, $|1-wa|\ge1/2$ and $|L|>1$ by the
triangle inequality. For instance all first derivatives
of $L$ have magnitude $<2^{40}$ there. All right sides
have modulus $<2^{60}d$ by $\sum |e_a|\le6d$.
On the concentric half polydisk their derivative norm
for the maximum norm is at most $2^{112}d$ by the Cauchy
formula in a unit direction. On the time disk of radius
$$
                           r_0=2^{-130}/d
$$
the integral iteration from the real initial state thus
maps the half polydisk of functions into itself and is
a contraction. It gives a holomorphic extension there
with $|Y|\le2^{16}$. The large constants are used only
to specify an unconditional finite procedure.

## Rational polynomial comparisons

Take $q=2p+d^2$, $H=d^5(q+1)+10$ and $\epsilon=2^{-H}$.
Partition $[-1,1]$ into equal intervals of length at most
$r_0/16$, using the least possible number of intervals.
For each pair let $F=Y_P-Y_Q$. On each interval compute
a rational polynomial $P_0$ of degree at most $n=H+40$
with
$$
                       |F-P_0|\le\epsilon.                   \tag{1}
$$
Indeed take $n+1$ equally spaced interior nodes dividing
the interval into $n+2$ equal pieces. For exact data the
real interpolation remainder and the Cauchy derivative
bound give error at most $2^{17}16^{-(n+1)}$. The Lagrange
basis polynomials have modulus at most $(n+2)^n$ there
by the product formula. Enclose each data value to error
$\epsilon/(4(n+1)(n+2)^n)$ by T-CENTER-SEARCH. This proves
(1) with rational arithmetic in time polynomial in $d,H$.
The coefficients also have polynomial bit length by the
displayed products, even using the product of denominators
in additions.

On an interval with midpoint $z$ and radius $r$ certify the
sign by testing
$$
 |P_0(z)|>4\epsilon,\qquad
     \sum_{j=1}^n |P_0^{(j)}(z)|r^j/j!\le |P_0(z)|/2 .      \tag{2}
$$
Continue to use the same polynomial on all subintervals.
Where (2) holds the sign of $F$ is the sign of $P_0(z)$
on the entire closed interval. Otherwise bisect, stopping
at length at most $2^{-q}$ and marking unresolved intervals.

## Why the number of tests is small

For large $d$ failure of the first test places $z$ within
$2^{-q}$ of one of $O(d^7)$ complex zeros of $F$, by (1)
and [the exceptional-disk estimate](thm-center-exceptions.md#the-dependence-on-a-requested-exceptional-length).
At any fixed depth with subinterval length $\ge 2^{-q-1}$,
only a bounded number of midpoints per zero are possible.
The lower bound on length holds through the stopping depth
when the starting intervals exceed the target length.

When only the second test fails, $P_0$ has a complex zero
at distance at most $4nr$ from $z$. Otherwise factor over
the complex numbers and expand at $z$. The sum in (2) is
at most $|P_0(z)|((1+1/(4n))^n-1)<|P_0(z)|/2$. Thus at
each depth of this starting interval only $O(n^2+1)$
midpoints can fail in this way. No roots have to be found.
Charging child tests to their failing parent proves a bound
polynomial in $d,q$ for this pair. The same bound holds for
the number of marked intervals.

Merge the marked sets over all pairs. Their total length is
at most $C_m\operatorname{poly}(d,q)2^{-q}\le2^{-p}$ for all
sufficiently large $d$, uniformly in $p$. Check this last
inequality directly using the actual rational interval lengths.
If it fails, **double $q$** and repeat the construction.
For each of the finitely many bounded degrees the same
argument applies eventually in $q$: the functions of each
pair differ analytically on a neighborhood of the compact
interval and have only finitely many zeros there, of orders
at most $(d-1)^2+1$ by L-TREE-GERMS. Outside the disks of
radius $2^{-q}$ about these zeros the modulus is bounded
below by $c(d)2^{-q((d-1)^2+1)}$, using local factorization
and a positive minimum off fixed neighborhoods. Thus the
first test has the same counting bound for all sufficiently
large $q$ at these degrees. Only boundedly many initial
pairs $(d,p)$ can need repetition. This proves the claimed
uniform bit bound.

On each complementary interval every pair has a known
strict order. Use a rational sample in the sign certificates
to print the winning preorder word. Only the marked intervals
can contain an unresolved center. In fact one may discard
a marked interval if its uncertain pairs cannot take the
highest position, though this is unnecessary for the bound.

In particular for centers with reduced denominators at most
$2^b$, taking $p=2b+1$ leaves at most
$C_m\operatorname{poly}(m,b)$ possible exceptions. Each
marked interval contains at most one such rational by the
determinant bound. This corollary does not exclude zero
from the list of exceptional rationals.
