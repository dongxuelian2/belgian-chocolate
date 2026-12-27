---
id: T-CENTER-EXCEPTIONS
status: proved
statement: "For the moved centers of L-TREE-GERMS the set of |x|<1 with two degree-d heights closer than exp(−d⁷) has length at most exp(−d²/2) for large d. If the heights are that close at x=0 then their holomorphic continuations coincide somewhere within exp(−d²) of zero. For rational |x|<1 outside the exceptional set, exact selection of the unique highest tree takes exp(O(log⁵(d+1))) times a polynomial in the input length, in bit operations."
requires: [L-TREE-GERMS, L-JET-SEPARATION, T-CENTER-SEARCH, T-TREE-FACTORS, L-TREE-SEPARATION]
---

# How exceptional a close pair of heights must be

[Structure](main-structure.md) · [Fixed orders](main-fixed-order.md) · [L-TREE-GERMS](lem-tree-germs.md) · [L-JET-SEPARATION](lem-jet-separation.md) · [T-CENTER-SEARCH](thm-center-search.md) · [T-TREE-FACTORS](thm-tree-factors.md) · [L-TREE-SEPARATION](lem-tree-separation.md)

We state a consequence for the comparison at center zero
as well as for perturbations of that center. A perturbation
changes the mathematical question. No measure estimate here
discards an exceptional set from the original fixed-center
problem.

## Localization by complex crossings

Take distinct trees of degree $d=m+1$ and
$F=Y_P-Y_Q$ as in L-TREE-GERMS. Fix $|x|\le1$ and put
$r=d^{-3}$. On $|z-x|\le 30r$ the function is holomorphic
and bounded by an absolute $M>1$ for large $d$, and at some
$|z_*-x|\le r$ its modulus is at least $e^{-d^4}$ by
[L-JET-SEPARATION](lem-jet-separation.md).

In $|z-x|<8r$ there are at most $C d^4$ zeros counted
with multiplicity. For instance factor out the disk Blaschke
factors for these zeros in the disk of radius $20r$ centered
at $z_*$. Each factor at $z_*$ has modulus at most $9/20$
and the quotient still has bound $M$ by the maximum principle.
Choose $R\in[5r,7r]$ avoiding zeros on $|z-x|=R$ and now
factor out just the interior zeros in this latter disk.
Write $F=B H$ for the product and the quotient. The function
$\log(M/|H|)$ is nonnegative harmonic and at $z_*$ is at most
$d^4+\log M$. By Harnack it is $O(d^4)$ on
$|z-x|\le r$. There the Blaschke factor of a zero $a$
has modulus at least $|z-a|/(2R)$ by its formula.
Consequently at distance at least $e^{-d^2}$ from every
such zero we have

$$
|F(z)|\ge\exp(-C'd^6)>\exp(-d^7). \tag{1}
$$

At zero this gives an unconditional alternative. Either
the two heights have a polynomial separating precision or
their analytic curves have a **complex** intersection within
$e^{-d^2}$ of zero. No assertion that a nearby intersection
lies on the real axis is necessary.

Cover the real interval by $O(d^3)$ of the inner disks.
For each pair the exceptional points belong to the real
traces of $O(d^7)$ disks of radius $e^{-d^2}$.
There are fewer than $16^d$ ordered pairs by the
[tree count](thm-tree.md). The total length is at most
$e^{-d^2/2}$ for large $d$. In particular almost every
fixed center has polynomial separation for all sufficiently
large degrees, since the union of the exceptions from any
given degree on has length tending to zero.

## The dependence on a requested exceptional length

The same disks give a stronger statement. At distance
at least $2^{-q}$ from their zeros the Blaschke and
Harnack bounds give
$$
              |F(z)|\ge\exp(-C d^4(1+q))                    \tag{2}
$$
on the inner disks. Thus for $q\ge d^2$ and all sufficiently
large $d$ the points in $[-1,1]$ with
$|F|<2^{-d^5(q+1)}$ lie within $2^{-q}$ of a set of
$O(d^7)$ complex zeros. Indeed the number of disks is
$O(d^3)$ and each contributes $O(d^4)$ zeros. In particular
a pair has only $O(d^7)$ real intersections over the whole
segment, with multiplicities. We can also take just pairs
from the [uniform list](thm-center-search.md). Then only
$\exp(O(\log^5(d+1)))$ real centers can admit a tie for
the highest tree. See [the interval construction](thm-center-intervals.md)
for an effective covering.

## Exact selection at rational displacements

Use [T-CENTER-SEARCH](thm-center-search.md) to list all
possible winners at once, in quasipolynomial bit time.
For a single center the list can also be generated and
compared in polynomial working space. Individual heights
have polynomial bit cost as proved there.

Use $p=4d^7$ and accept a winner whenever its lower bound
is above every other upper bound. This is always decisive
outside the stated exception for large $d$. The exact output
is the ordered pattern of [T-TREE-FACTORS](thm-tree-factors.md)
with the nonreal factor changed to $(t-x)^2+y^2$ in the
segment coordinate, and with the branch fixed by continuation
from the balanced tree. To specify this algebraically one may
retain the connected arc of ordered solutions through the
given tree with $c>3$ on the center interval. Local uniqueness
by (1) of L-TREE-GERMS and global existence on the interval
specify a unique graph. Equivalently the ordinary root and
scale equations with these inequalities give a semialgebraic
component selector. At bounded degrees an undecided test can
also use real algebraic elimination on these fixed-size systems.

In particular the same algorithm works at zero **if** no
relevant pair has a complex crossing that close. Otherwise
the [general separation bound](lem-tree-separation.md#a-uniform-comparison-precision)
is still available there. Estimate (1) leaves this last case open.
