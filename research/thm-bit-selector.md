---
id: T-BIT-SELECTOR
status: proved
statement: "At cap 2m, exp(O(log⁵(m+1))) deterministic bit operations give a square integer quadratic system with a unique real zero in a given rational box, nonsingular there. Its output coordinates specify the threshold, the first winning tree, a normalized extremizer and the number of winners. To print the first winning tree and test uniqueness it suffices to take O(log⁵(m+1)) nonadaptive integer-circuit signs after the same bit work."
requires: [T-QUASI-SEARCH, T-TREE-CIRCUITS, T-TREE-BITS, L-TREE-CONDITION, T-TREE-FACTORS, D-FIBERS, T-TREE, T-LIFT-EQUALITY]
---

# A single isolated solution and a short list of signs

[Fixed orders](main-fixed-order.md) · [T-QUASI-SEARCH](thm-quasi-search.md) · [T-TREE-CIRCUITS](thm-tree-circuits.md) · [T-TREE-BITS](thm-tree-bits.md) · [L-TREE-CONDITION](lem-tree-conditioning.md) · [T-TREE-FACTORS](thm-tree-factors.md) · [D-FIBERS](def-three-fibers.md) · [T-TREE](thm-tree.md) · [T-LIFT-EQUALITY](thm-lift-equality.md)

There are two output conventions here.

* With exact numbers represented by coordinates of a unique
  nonsingular real zero in a specified rational box, we can
  select one maximizer in quasipolynomial bit time. Even the
  discrete outputs, including the tree bits, have this same
  representation. There are no residual maximizations,
  quantified comparisons or tests on the roots in the output.
* To output the winning tree **as ordinary bits** the procedure
  below reduces the remaining decisions to a polylogarithmic number
  of simultaneous integer signs. We do not charge unit bit
  cost for those signs.

The selection block of the system has only rational coordinates.
The sole algebraic tree block has polynomial dimension, independent
of the length of the candidate list. All box endpoints can be given
with polynomially many bits per coordinate. One can even arrange
that the solution is in the middle half of each box interval.
This assertion about the position of the solution provides no
lower bound on the smallest singular value of the system.

## The list and its strict tests

Use the [quasipolynomial enumeration](thm-quasi-search.md) at $2m$. Sort the
distinct candidates by their preorder bit strings. Write $N$ for
their number and put
$$
 L=\lceil\log_2(N+1)\rceil,\qquad
 C_m=\exp(O(\log^5(m+1))).
$$
The number $N$, any fixed power of it and polynomial factors
in $m$ are covered by $C_m$. The list contains every winning
tree by [T-TREE](thm-tree.md). At $m=1$ take the explicit solution
of [T-TREE-FACTORS](thm-tree-factors.md). Below $m\ge2$.

For each ordered pair of different indices $i,j$ take the strict
comparison circuit of [T-TREE-CIRCUITS](thm-tree-circuits.md#separating-the-signs).
Its output $X_{ij}$ is positive if $i$ wins strictly against $j$,
negative in every other case. In particular it is nonzero even
in a tie, by the strict margins at the two offset tests there.
A common $B=2^s$, $s=O(m)$ can be computed in binary in polynomial
time so that **every** gate in each integer circuit has magnitude
at most $2^B$. Use the explicit grid bounds of that theorem, with
enlargement to the next power of two. All initial integers can
be built from zero and one.

## Rational approximation to a discrete test

Here is a direct arithmetic construction. Start at $x=X_{ij}$,
$h=B$, so $1\le |x|\le2^h$. While $h\ge2$ put
$$
 x\ \longleftarrow\ 2^{-h/2}(x+2^h/x)/2,\qquad
 h\ \longleftarrow\ h/2 .                                  \tag{1}
$$
The new magnitude is between $1$ and
$(2^{h/2}+2^{-h/2})/2\le2^{h/2}$ in terms of the old $h$,
by the arithmetic-geometric mean and the two endpoints.
The sign is unchanged. There are $s$ steps.
At the end $1\le |x|\le2$. Next iterate $x\leftarrow(x+1/x)/2$.
The error $e=|x|-1$ becomes $e^2/(2|x|)$, hence is at most
$2^{1-2^k}$ after $k$ steps. Finish with
$$
 r_{ij}=\frac12\left(1+\frac{2x}{1+x^2}\right).
$$
In $O(\log(L+2))$ final steps we thus obtain numbers in $[0,1]$
approximating $[X_{ij}>0]$ with error at most
$\epsilon=2^{-10L-12}$. No sign has been tested.

Products of these rational gates give
$$
 w_i=\prod_{j\ne i}(1-r_{ji}),\qquad
 p_i=\prod_{j<i} r_{ij}\prod_{j>i}(1-r_{ji}).
$$
At exact Boolean inputs the first is the indicator that $i$ is
a winner, the second that $i$ is the **first** winner.
Each product differs from its exact Boolean value by at most
$N\epsilon$, by telescoping. Thus
$$
 W=\sum_i w_i,\qquad
 P_a=\sum_{\substack{i:\ \text{bit }a\\\text{of }i\text{ is }1}}p_i
              \quad(0\le a<L)
$$
are within $N^2\epsilon<1/16$ of the number of winners and of
the individual bits of the first winning index, respectively.
The signs of $P_a-1/2$ and $W-3/2$ recover the ordinary index
and test for a tie. The latter test concerns all ordered maximizers
by [the lifting classification](thm-lift-equality.md), with the
usual orientation and scale convention.

These are $L+1$ nonadaptive integer signs. Keep a rational
gate as two division-free integer gates with positive denominator.
For a reciprocal of $a/b$ use $ab/a^2$. Powers of two in (1)
are produced by squaring. The new integer bit lengths remain
$2^{O(m)}$. Each step of (1) or of the final iteration increases
bit lengths by at most a constant factor plus $O(B)$, and there
are $O(m)$ steps. In products and sums over disjoint sublists
the lengths add up to an extra constant per binary operation.
The overall extra factor is polynomial in $N$.
The circuits are constructed in $C_m$ bit time.

## Encoding every decision in a rational box

For a gate in an input integer circuit of value $X$, use a
variable $u=2^{-B}X$. Construct $q=2^{-B}$ from $1/2$ by
$s$ squarings. Addition and subtraction are unchanged, one
is represented by $q$, and a product gate has equation
$q u=u_1u_2$. For (1) use $u=2^{-h}x$ at each stage, so the
next variable satisfies
$$
 2u u_{\rm next}=u^2+2^{-h}.
$$
The needed powers already occur in constructing $q$.
All variables so far have magnitude at most one.
At $h=1$ use $x=2u$ to continue. Each subsequent rational
operation has a nonzero denominator and bounded arguments.
Replace every gate by its defining equation, clearing the
one division locally. If a product of three variables is
needed introduce an intermediate product. All these equations
are triangular, with nonzero diagonal derivatives.

To round, for example, $w_i$ to its true indicator $b_i$ use
two equations and a box:
$$
 b_i^2=b_i,\qquad y_i=(2b_i-1)(2w_i-1),\qquad
 -1\le b_i\le2,\qquad 1/2\le y_i\le3/2 .                    \tag{2}
$$
Exactly one Boolean choice works, with $7/8\le y_i\le1$.
The diagonal entries are $2b_i-1$ and $1$. Apply the same
rule to $p_i$, writing $e_i$ for the exact first-winner flag.
All the variables in this block are rational. The output
$\sum b_i$ counts the winners, and the sums of $e_i$ times
the listed preorder bits give the exact binary coordinates of
a single winning tree. The choice is enforced by the equations
and the rational box alone.


## Just one algebraic tree block

For every candidate use the square quadratic tree system
$G_i(z)=0$ of [L-TREE-CONDITION](lem-tree-conditioning.md#keeping-the-equations-quadratic).
Order the unknowns as the $d-2$ interior positions in order,
$p,T$ and the running products, $d=m+1$ and $T=\alpha^2$.
Product lengths $d-1,d,d-2$ are common to all trees.
The different choices of factors only change the coefficients
of the equations. Hence all these systems have the same shape
after padding by zero terms, and the same polynomial dimension.

Put $M=2^{20000d^2}$ and $\rho=1/(16M^2)$.
By [T-TREE-BITS](thm-tree-bits.md) and the
[initialization argument](thm-tree-circuits.md#initialization)
compute a dyadic center $z_i$ within $\rho/4$ of the chosen
solution $z_i^*$ of each system, in maximum norm. That solution
is the only one in $\|z-z_i\|\le\rho$. Indeed the segment
from it to any other zero there would have length
$\|v\|\le5\rho/4$, and the inverse and Lipschitz bounds give
$\|v\|\le M^2\|v\|^2$, impossible for $v\ne0$.

Use a single vector $u\in[-1,1]^{\dim z}$ and impose
$$
 z=\sum_i e_i z_i+\rho u,\qquad
 \sum_i e_i G_i(z)=0 .                                     \tag{3}
$$
The cubic expressions reduce to quadratics by first computing
the monomials in $z$. The equations defining $z$ and these
monomials are triangular. On eliminating them and using (2),
the Jacobian of the remaining equations in $u$ is exactly
$\rho DG_i(z_i^*)$ for the winning index, so it is nonsingular.
There is just one solution in the box, with $\|u\|\le1/4$.

Use $T$ to recover the positive $\delta$ by an extra product
variable and $(1+T)\delta^2=T$, taking for instance
$1/2\le\delta\le3/2$. Then apply the
[inverse coefficient transformations](def-three-fibers.md#equivalence)
and [normalization at one](thm-tree-bits.md#well-conditioned-reconstruction-in-the-segment-coordinate)
as triangular equations. This gives every coefficient of the
normalized maximizing triple, with nonzero diagonal derivatives.
Unspecified gate boxes can be symmetric with radii at least
twice the displayed bounds, using $2^{O(d^2)}$ for the algebraic
gates by those coefficient estimates, enlarged by a factor
polynomial in $N$ for sums. In (2) the Boolean values lie in
the middle half. The same holds for $\delta$ since
$\sqrt3/2\le\delta<1$. Clear dyadic coefficients one equation
at a time. Sizes, writing time and box encodings satisfy the
asserted bounds. In particular the bit algorithm writes one
isolated root description and requires no real oracle to do so.

The rational block can contain divisions by numbers of size
$2^{-2^{O(m)}}$. A large distance to the box faces does not
resolve this conditioning problem. In the convention where
one must print the selected ordered tree, computing the
$L+1$ signs above in subexponential **bit** time remains open.
