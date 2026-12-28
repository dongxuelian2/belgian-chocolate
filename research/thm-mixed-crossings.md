---
id: T-MIXED-CROSSINGS
status: computer-assisted
statement: "Suppose two different trees containing the prefix of 3990 splits have equal height and equal first j height derivatives at zero, 1≤j≤5. Put r equal to their ordinary sign run count and c equal to their common radial turn. Their oriented controllers have at most r−j−2 agreements for 0<s≤√((c+1)/(c−1)), counted with multiplicities in the interior and counting the endpoint at most once. At equality the tree taking the leftmost run has controller difference of sign (−1)^(r−1) for small positive s. All possible pairs of tied even winners satisfy the prefix condition."
requires: [T-EVEN-EXTENSION, T-RUN-JETS, L-TURN-FLAGS, T-CONTROLLER-CROSSINGS, L-GROUP-OPENINGS, L-BOX-INJECTION]
---

# Counting controller agreements together with height derivatives

[Structure](main-structure.md) · [T-EVEN-EXTENSION](thm-even-extension.md) · [T-RUN-JETS](thm-run-jets.md) · [L-TURN-FLAGS](lem-turn-flags.md) · [T-CONTROLLER-CROSSINGS](thm-controller-crossings.md) · [L-GROUP-OPENINGS](lem-group-openings.md) · [L-BOX-INJECTION](lem-box-injection.md)

Use the notation of [T-RUN-JETS](thm-run-jets.md), with $P$
taking the leftmost run and $Q$ the other sign. At any $r$
the first $j$ agreed derivatives give common midpoint data
$b_0=c,b_1,\ldots,b_{j-1}$. We must have $r\ge j+2$ by
that theorem. Use the exterior function $h(z)=-f(1/z)/z$
and the increasing variable $z=(s^2-1)/(s^2+1)$ from
[T-CONTROLLER-CROSSINGS](thm-controller-crossings.md).

At the two trees, take any $a=r-j-1$ ordered sample
arguments in $-1<z\le 1/c$. Use successive Taylor
coefficients in $z$ at repetitions, permitting $1/c$
only once. In the box of L-GROUP-OPENINGS let all of
these samples move with the turn by fixing
$$
              e=\frac{2}{c-1}\frac{1-cz}{1+z}.
$$
Use the common $c$ of the two trees to determine $e$.
At every intermediate state this gives a sample in the
same moving range and in the same order. In the derivative
columns of a moving sample, the additional term is a
multiple of the row for $c$. It therefore drops out of
any determinant already containing this row. The use of
$h$ includes $z=0$, where evaluation is by continuation.

We show that the following output list has the properties
of L-BOX-INJECTION in increasing segment order:
$$
      g,\quad b_0,\ldots,b_{j-1},\quad
            (-1)^j h(z_1),\ldots,(-1)^j h(z_a).              \tag{1}
$$
Here and below the repeated entries denote Taylor
coefficients as above. Initial minors up to size $j+1$
are treated in T-RUN-JETS. In a longer initial list
continue to write $a$ for the number of samples retained.
Move all samples to just after $g$ and remove their
signs. The two determinant signs cancel.

## Evaluation and the Taylor quotient

Write $m=a+j$. Select $m+1$ ordered columns, normalize,
subtract the first and expand on row $g$. The remaining
variations have the form
$$
             \dot F(u)=\frac{p(u)}{C(u)D(u)},
             \qquad \deg p<m
$$
of [equation (4)](thm-run-jets.md#ordered-derivative-columns).
Their numerator determinant in increasing degree has sign
$(-1)^{m(m+1)/2}$ and modulus comparable to the Vandermonde
of the turns on this box. This step is valid at every
finite $m$. The restriction to five midpoint rows enters
only below.

For distinct samples $e_1>\cdots>e_a>0$ their rows act
on $p$ by evaluation at $e_i$ times the strictly negative
factor $-1/(z_i C(e_i)D(e_i))$. Indeed $C$ is positive
for $0\le e_i<2/(c-1)$ and negative for $e_i>2/(c-1)$,
by its definition and the signs of $f'$ on the two rays.
The factor is finite and strictly negative also at $z_i=0$
since $F$ has a simple zero at $2/(c-1)$ and $P(u)$ in
L-TURN-FLAGS has a simple zero there. At $e_i=0$ the
factor is $-c$.

Use the polynomial basis
$$
 1,u,\ldots,u^{a-1},\quad E,uE,\ldots,u^{j-1}E,
             \qquad E(u)=\prod_{i=1}^a(e_i-u).
$$
Its determinant in the monomial basis is $(-1)^{aj}$.
The sample rows on the first $a$ columns have determinant
of sign $(-1)^{a(a+1)/2}$ by the decreasing order of
the $e_i$. They vanish on the other columns.
On these remaining columns, apply the
[quotient by even powers](thm-run-jets.md#orientation-of-the-quotient-by-even-powers)
to $C D/E$ instead of $C D$. The sign from the $j$
midpoint rows is $(-1)^{j(j+1)/2}$, provided that
$$
 \det\left([u^{j+i}]\frac{C D}{E}\phi^h\right)_{0\le i,h<j}
                         >0.                                \tag{2}
$$
In the formula for the magnitude this determinant is
multiplied by $E(0)^{2j}$ and a strictly positive
factor independent of $E$. Indeed multiplication by
$C D/E$ on all $2j$ rows has determinant $E(0)^{-2j}$,
and the odd monomial and even power bases are unchanged.

For (2), the first $2j$ coefficients of $C\phi^h$ have
the maximal minor signs of [L-TURN-FLAGS](lem-turn-flags.md).
This uses $j\le5$. Multiplication by $D$ preserves those
signs for **any** number of factors by the same bidiagonal
argument. Multiplication by $(1-u/e_i)^{-1}$ also preserves
them. Its matrix has entries $e_i^{l-k}[k\ge l]$ on row $k$
and column $l$ numbered from zero. Up to positive row and
column factors this is the matrix of lower triangular ones.
Subtracting successive rows in each selected submatrix
shows that all minors are zero or one before these factors.
The contribution with unchanged rows is positive, proving
(2).

For a sample at $e_a=0$ take the limit from above.
Leave the last geometric factor to the end, extracting
the constant $E(0)^{-1}$ from $C D/E$. In the geometric
matrix on rows $j,\ldots,2j-1$ use columns
$0,j+1,\ldots,2j-1$. This minor is $e_a^{-j}$ by the
triangular form. The corresponding minor before this
factor is strictly positive, since the selected indices
satisfy $i_h\ge2h$ and all earlier factors preserve
positivity. Hence the factor $E(0)^{2j}$ times the
determinant (2) has a positive lower limit. In fact the
constant contributes $E(0)^{-j}$, and
$E(0)^j e_a^{-j}$ is independent of $e_a$. Continuity
in the original polynomial basis thus gives a strict
sign at the endpoint too. For repeated interior samples
take divided differences in $z$ before taking limits.
The evaluation block retains strict sign because
$de/dz<0$ everywhere in the range, and the other block
uses the product $E$ with repetitions.

Combining all signs gives a positive initial determinant,
since
$$
 \tfrac12 m(m+1)+aj+\tfrac12 a(a+1)+\tfrac12 j(j+1)
                      \equiv 0\pmod 2 .
$$
The lower bounds after factoring out the turn Vandermonde
are uniform by compactness, including coincident turn
parameters in the factored formulas. All other minors
have the same upper bound up to a constant by divided
differences in the turns as in T-RUN-JETS. Terms from
moving the samples are bounded as well. This proves
the assertion about (1).

## Applying the sign rule

The two corners cannot agree at all $a$ samples by
injectivity. Thus there are at most $a-1$ agreements
with the stated counting convention. If there are exactly
$a-1$, put all those samples first and one strictly
smaller sample last. Multiply the last output by the
additional factor $(-1)^{a-1}$, accounting for the
permutation in the full determinant. Earlier minors are
unchanged. By the last-output rule of L-BOX-INJECTION,
$h_P-h_Q$ at this new sample has sign
$(-1)^{j+a-1}=(-1)^{r-2}$. The sign reverses for the
controller difference, as asserted.

For example, at maximal contact with $r\le6$ the
controllers have **no** agreement in the stated interval.
This restriction still allows two different values of
the controller at every prescribed positive argument.
