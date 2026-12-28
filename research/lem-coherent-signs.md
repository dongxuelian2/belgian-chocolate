---
id: L-COHERENT-SIGNS
status: proved
statement: "For the rectangular observation maps below, equal first outputs at two opposite corners imply that all other observed difference signs, including zeros and prescribed vanishing jets, are realized on their reference Cauchy matrix by one vector with exactly the corner signs. Interior sample positions may move, with no uniform separation required between a sample and a turn."
requires: [L-BOX-INJECTION]
---

# Signs from a rectangular array of observations

[Structure](main-structure.md) · [L-BOX-INJECTION](lem-box-injection.md)

Let $F$ be continuous on a closed $r$-box and $C^1$ on
all relative open faces of a finite rectangular grid as in
L-BOX-INJECTION. Write $g$ for its first output. Divide each
free derivative column $j$ by $g_j=\partial_j g$, assumed
positive. In the free column order suppose there are strictly
increasing numbers $k_j\in(-1,1)$ and the resulting array
has the following rows.

* The first row is 1.
* Each interior observation $i$ has row
  $a_i+b_i/(t_i-k_j)$, with $b_i>0$. The $t_i$ lie
  in $(-1,1)$ in strict order, uniformly separated from
  **each other**. Their interleaving with the free column
  positions is always the restriction of one fixed strict
  order, including on the lower dimensional pieces.
* At each of finitely many distinct exterior parameters
  $z\in(-1,1)$ take a block with orders $q=0,\ldots,l_z-1$.
  Its row of order $q$ is
  $$
       a_{z,q}+\sum_{p=0}^q b_{z,q,p}
                        \frac{k_j^{p+1}}{(1-z k_j)^{p+1}},
       \qquad b_{z,q,q}>0 .
  $$

All coefficients are common to the columns at that point,
bounded on the grid pieces, with the positive leading
coefficients bounded below by a positive constant.
Assume that on a closed nontrivial subinterval of one open
step of some coordinate $j_0$, $g_{j_0}$ and all
$|k_{j_0}-k_j|$ for other free columns are bounded below by
a positive constant, independently of all the other coordinates.

For the **reference matrix** $A$ use any fixed positions in
$(-1,1)$ in the prescribed strict order, denoted $u_j,v_i$
in place of $k_j,t_i$. Keep the first row, take the interior
rows $1/(v_i-u_j)$ and at each $z$ take just
$u_j^{q+1}/(1-z u_j)^{q+1}$.

## Conclusion

Take opposite corners $x,y$ with $g(x)=g(y)$.
Use a block with $l_z>1$ only when **all** its output
differences vanish. Then there are real $\lambda_j$ with
$$
 \operatorname{sgn}\lambda_j=\operatorname{sgn}(x_j-y_j),
 \qquad
 \operatorname{sgn}(A\lambda)=\operatorname{sgn}(F(x)-F(y))
                                                               \tag{1}
$$
entry by entry, including sign zero. In particular the
$\lambda_j$ sum to zero. Their magnitudes are not prescribed.

## Minor comparisons

For $s$ ordered free columns $J$ and selected interior
rows $I$ set
$$
 D(J,I)=\prod_{a<b\in J}(k_b-k_a)
          \prod_{i\in I,\ j\in J}|t_i-k_j|^{-1},
$$
where the first product uses all ordered pairs $a<b$
in $J$. Call a row selection initial in the exterior
blocks when it takes an initial segment in each block
(possibly empty). For a square minor using the first row
and initial in the exterior blocks, the normalized determinant
has the same strict sign as the reference determinant and
magnitude comparable to $D(J,I)$.

Indeed remove the constant parts and the lower terms in
each exterior block by row operations, factoring out
positive leading coefficients. With just order zero at each
exterior parameter, subtract the first column from all later
columns and expand along the row of ones. The differences
have numerators $k_j-k_{\min J}$ and denominators given
by the two factors $t_i-k$ or $1-zk$. The remaining Cauchy
determinant gives the magnitude
$$
 D(J,I)\,
 \frac{\prod_{i<i'} |t_i-t_{i'}|
       \prod_{z<z'} |z-z'|\,\prod_{i,z}(1-zt_i)}
      {\prod_{z,j}(1-zk_j)} .
$$
The sign before taking absolute values depends only on
the specified orders. To take higher exterior rows,
use divided differences before coalescing distinct parameters
within each block. This removes the within-block parameter
differences and gives exactly the indicated powers, since
they are the normalized derivatives of $k/(1-zk)$.
All factors remaining besides $D$ stay bounded above and
away from zero.

For any other row selection of this size with interior
list $I$ the determinant is $O(D(J,I))$. Multiply each
column by $\prod_{i\in I}(t_i-k_j)$. The entries are now
functions of $k_j$ with bounded derivatives through order
$s-1$. Taking divided differences of successive initial
lists of columns gives the estimate. In case all $s$
rows are interior there is the more precise formula
$$
 \left(\prod_{i\in I} b_i\right)
       \det\left(\frac1{t_i-k_j}\right)_{I,J}
        + O\left(\sum_{i\in I}D(J,I\setminus\{i\})\right).
                                                               \tag{2}
$$
Expand in the constant parts. The first term has magnitude
comparable to $D(J,I)$ and the sign of the pure reference
minor, by the Cauchy formula.

These estimates and the strict signs of the first-row
initial minors persist under a sufficiently small arbitrary
perturbation of the normalized column $j_0$ on the specified
subinterval. In (2) allow also an error of at most half the
magnitude of its first term. Indeed every cofactor in this
column is $O(D(J,I))$ by the general upper bound on one
fewer columns. Missing column differences are bounded below
by hypothesis, and removing inverse factors costs at most
a fixed power of two. This proof does not divide by any
lower bound for $|t_i-k_j|$.

## A square map with nonnegative principal minors

Append a coordinate for each output whose difference is
nonzero. Add that coordinate to its output, giving an
extended map $\widehat F$. Append the corresponding unit
columns to $A$ to give $\widehat A$. In the new coordinates
take corner differences equal to the negatives of the
respective output differences. Thus the extended corners
$\widehat x,\widehat y$ agree in $\widehat F$, and each
coordinate difference is still nonzero.

There is a fixed positive diagonal matrix $W$ on the
output space such that
$$
                    H=\widehat A^t W\widehat F
$$
has nonnegative principal minors on every set of free
indices. The property persists under the small column
perturbations just described. To prove it, use weights
$M$ for the first row, 1 for interior rows and $\epsilon^q$
for exterior rows of order $q$. Expand a principal minor
by Cauchy–Binet and factor out the positive $g_j$ for
the chosen original columns. Every nonzero term must use
the rows of the chosen unit columns. Remove those rows
and columns, with identical expansion signs on both
sides. Their weights are a common positive factor.
This removes no first row or part of any block of length
greater than one. With no original columns left the assertion
is immediate. With more columns than remaining rows the
determinant is zero.

Otherwise let $J$ be the remaining columns. Among terms
using the first row, fix an interior list $I$ and how
many rows are taken from each exterior block. The initial
choice in each block gives the unique lowest power of
$\epsilon$. Its two determinants have matching signs
and their product is bounded below by a positive constant
times $D(J,I)$. All higher terms have the corresponding
upper bound. Take a fixed sufficiently small $\epsilon>0$.
Each such sum, after its weights, now bounds a positive
constant times $M D(J,I)$ from below. A term without the
first row but with an exterior row is dominated by the
preceding estimates by replacing one exterior row by
the first row and choosing initial segments. If all
the rows are interior, (2) leaves only possible negative
terms dominated by the estimates using the first row in
place of one interior row. Taking $M$ sufficiently large
works for all choices, by finiteness. This argument includes
the allowed perturbations.

## The corner signs

Write $\sigma$ for the coordinate signs of $\widehat x-\widehat y$.
There cannot be a vector $v$ with $\widehat A^t v$ of
strict signs $\sigma$. Otherwise take a monotone $C^1$
function $w$ of coordinate $j_0$ alone, with nonzero derivative
somewhere and derivative supported in its specified subinterval.
Choose its overall sign so $w(x)-w(y)>0$. Subtract
$\rho W^{-1}v w$ from $\widehat F$ for sufficiently small
$\rho>0$. This gives an allowed perturbation since $g_{j_0}$
is bounded below on the support of $w'$. For the resulting
square map the output differences now have strict signs
$-\sigma$. Add a positive diagonal linear map making the
two outputs agree exactly. Every free principal minor is
now strictly positive by expansion in the diagonal entries.
The [clamping and degree argument](lem-box-injection.md#extending-through-the-faces)
uses just this last condition on the grid pieces, so gives
injectivity, a contradiction.

The convex hull of the columns of $\widehat A$ multiplied
by their respective signs $\sigma$ therefore contains zero.
Otherwise its closest point to zero gives the excluded $v$.
This gives a nonnegative nontrivial dependence. Every set
of columns numbering at most the number of rows is independent.
For the unit columns retain their own rows, and for any
remaining columns take the first row and enough interior
and initial exterior rows, using the nonzero determinant
above. Hence the support of the dependence spans the whole
output space. Add small positive coefficients on any missing
columns and adjust coefficients on a basis in the support
to restore the dependence. All coefficients can thus be
made positive. Restoring the signs and reading the original
columns gives (1), as each appended column has sign opposite
to its prescribed output difference.
