---
id: T-RUN-JETS
status: computer-assisted
statement: "Let two different trees contain the 3990 compulsory splits of T-EVEN-EXTENSION and have equal height at the original center. If their exclusive splits form r≤6 ordinary sign runs, the height functions have contact of order at most r−1. At order exactly r−1 the tree taking the leftmost run is strictly better for small negative shifts, and the tree taking the rightmost run for small positive shifts. This covers any pair of even winners with at most six runs, at any cap."
requires: [T-EVEN-EXTENSION, L-GROUP-OPENINGS, L-TURN-FLAGS, L-BOX-INJECTION, L-TREE-GERMS, T-ONE-CROSSING, T-TREE]
---

# Signed contact at the prescribed center through six runs

[Structure](main-structure.md) · [T-EVEN-EXTENSION](thm-even-extension.md) · [L-GROUP-OPENINGS](lem-group-openings.md) · [L-TURN-FLAGS](lem-turn-flags.md) · [L-BOX-INJECTION](lem-box-injection.md) · [L-TREE-GERMS](lem-tree-germs.md) · [T-ONE-CROSSING](thm-one-crossing.md) · [T-TREE](thm-tree.md)

Let $P,Q$ have equal height at center zero. In increasing
mediant order write $+$ for splits only in $P$ and $-$ for
those only in $Q$, skipping shared splits. Count the ordinary
runs $r$, with no wrapping at the ends. By strict refinement
$r\ge2$. Choose the names so the first sign is $+$.
For $r\le6$, assuming both trees contain $P_{3990}$,
we prove
$$
 \begin{gathered}
 Y_P^{(i)}(0)=Y_Q^{(i)}(0)\quad(0\le i\le r-2)\\
 \Longrightarrow\quad
       (-1)^{r-1}\left(Y_P^{(r-1)}(0)-Y_Q^{(r-1)}(0)\right)>0 .
                                                               \tag{1}
 \end{gathered}
$$
Every putative tied pair of even winners satisfies the
prefix assumption by T-EVEN-EXTENSION, which settles all
smaller caps as well. No large-size threshold is implicit.
This is a restriction on a possible tie and does not
exclude equality at zero.

## The local midpoint of a fiber

At a simple radial turn $c$ of the segment map $f$, define
$b(z)$ near zero by
$$
 f(b(z)+z)=f(b(z)-z),\qquad b(0)=c,\qquad
                b(z)=\sum_{j\ge0} b_j z^{2j}.
$$
After dividing by $2z$ the equation at zero is $f'(b)=0$
with derivative $f''(c)<0$. This proves analyticity, uniqueness
and evenness. Its coefficients are smooth functions of the
Taylor data of $f$.

To compare with center motion in L-TREE-GERMS, use for each
tree the radial turn $c(x)$ and write the inverse velocity as
$$
    W_x(t)=\rho(x)\frac{t^2-1}{t-c(x)}
       =\rho(x)(t+c(x))+\frac{\gamma(x)}{t-c(x)},\qquad
     \rho>0,\quad\gamma=\rho(c^2-1)>0.
$$
At each $x$ the midpoint series for $f_x$ obeys
$$
 \partial_x b(z)=\tfrac12(1-b'(z))W_x(b(z)+z)
                 +\tfrac12(1+b'(z))W_x(b(z)-z).              \tag{2}
$$
Indeed the two points in a fiber move with these two
velocities when their common value is fixed. Their mean
and half-difference then give (2) by the chain rule.
Writing $h=b(z)-c=O(z^2)$, the pole term in (2) is
$\gamma(h+zb'(z))/(h^2-z^2)$. Consequently
$$
     \partial_x b_j=-(2j+3)\gamma\, b_{j+1}
                 +R_j(x,Y,b_0,\ldots,b_j),                  \tag{3}
$$
with $R_j$ smooth. The coefficients $\rho,\gamma$ themselves
depend only on $x,Y,c$. Also $\partial_xY$ is a smooth
function of those three variables with partial derivative
$-Y/c^2$ in $c$ at zero, by the
[center equation](thm-one-crossing.md#varying-the-center).
It follows inductively that at a common $Y(0)$, agreement
of $Y^{(1)},\ldots,Y^{(j)}$ at zero is equivalent to
agreement of $b_0,\ldots,b_{j-1}$. When these agree, the
difference of $Y^{(j+1)}$ has the sign of $(-1)^{j+1}$
times the difference of $b_j$. At $j=0$ use $Y'=Y/c$
directly. For $j\ge1$ the highest coefficient enters
linearly by (3), with multiplier
$(-Y/c^2)\prod_{i=0}^{j-1}(-(2i+3)\gamma)$.

## Ordered derivative columns

Open the $r$ runs independently from the common intersection
as in L-GROUP-OPENINGS, in **increasing segment order**, the
reverse of mediant order. Use the $r$ outputs
$$
                     \log\alpha,\quad b_0,\ldots,b_{r-2}.
$$
They are continuous on the closed box and smooth on open
grid faces. Divide each free derivative column by its
strictly positive log-height derivative. The normalized
column depends smoothly on the moving segment turn $l$,
including at $l=\pm1$, by the inverse velocity formula
evaluated near $c$ and the implicit definition of $b$.

Select any $2\le k\le r$ free columns with
$l_1<\cdots<l_k$ and take the first $k$ outputs. Put
$m=k-1$. Subtract the first column from each of the others,
then expand on the first row. Use the coordinate $u$ of
[L-TURN-FLAGS](lem-turn-flags.md) **frozen at the current
map** for these differentials. In particular the motion
of $c$ has not been subtracted. With $C,\phi$ from that
lemma, put
$$
 \lambda_i=\frac{1+l_i}{r_0(c-l_i)},\qquad
 r_0=\frac2{c-1},\qquad D(u)=\prod_i(1+\lambda_i u).
$$
For the difference in column $i>1$ the resulting variation
of the map is
$$
 \dot F_i(u)=-q_i\,
    \frac{\prod_{a\ne 1,i}(1+\lambda_a u)}{C(u)D(u)},
                 \qquad q_i>0.                               \tag{4}
$$
Indeed the difference of the two inverse velocities in
the segment coordinate equals
$$
 -\frac{c(t^2-1)(t^2+T)(l_i-l_1)}
        {(1+T)(t-c)(t-l_i)(t-l_1)} .
$$
Multiply by $-f'(t)$ and substitute
$t=(c+u/r_0)/(1-u/r_0)$. The sign in (4) uses
$F''(0)<0$. The ratio $q_i/(l_i-l_1)$ is a positive smooth
function even for coincident turns, bounded above and below
on the given closed box. For example evaluation at zero
gives $-f''(c)c(c^2-1)(c^2+T)/((1+T)(c-l_i)(c-l_1))$
for that ratio.

## Orientation of the quotient by even powers

Use series modulo $u^{2m}$. For a variation $\dot F$,
the first $m$ variations of $b_j$ annihilate
$1,\phi,\ldots,\phi^{m-1}$, since each takes equal values
on the two branches. On the odd monomials
$u,u^3,\ldots,u^{2m-1}$ these functionals have lower
triangular matrix with positive diagonal. Indeed
$$
 \dot b(z)=-\frac{\dot f(b(z)+z)-\dot f(b(z)-z)}
                        {f'(b(z)+z)-f'(b(z)-z)}.
$$
An odd monomial $u^{2j+1}$ gives leading coefficient
$-u_t(c)^{2j+1}/f''(c)>0$ at $z^{2j}$. Higher order terms
beyond the truncation have no effect.

Multiply series by $C D$, a triangular map of determinant
one. In the original row order $0,\ldots,2m-1$ the matrix
whose first $m$ columns are $C D\phi^j$ and whose last
$m$ columns are $1,u,\ldots,u^{m-1}$ has determinant
$(-1)^{m^2}$ times the positive determinant in L-TURN-FLAGS.
In contrast the matrix of the even powers $\phi^j$ followed
by the odd monomials has determinant $(-1)^{m(m-1)/2}$
by interleaving their leading degrees. Thus the linear
map taking the low polynomial numerator of $\dot F$ over
$C D$ to $\dot b_0,\ldots,\dot b_{m-1}$ has determinant
of sign $(-1)^{m(m+1)/2}$.

The $m$ numerators in (4) also have determinant sign
$(-1)^{m(m+1)/2}$ in increasing degree. After removing
the factors $-q_i$ the determinant is
$$
               \prod_{2\le i<j\le k}(\lambda_i-\lambda_j).
$$
This follows by alternation and the total degree, or by
evaluation at $-1/\lambda_i$ and continuity. Thus the
normalized initial minor is **positive**. Its ratio to
$\prod_{i<j}(l_j-l_i)$ is bounded away from zero on this
box. In fact the factors $q_i$ account for the pairs
with index 1, the map from $l$ to $\lambda$ has derivative
bounded below and the determinant (2) of L-TURN-FLAGS is
strictly positive even at coincident parameters.
The first row alone is identically one.

All other minors on those columns are bounded by a
constant times the same Vandermonde by successive divided
differences in $l$. The required finitely many derivatives
are bounded since the columns depend only on a finite
number of exterior derivatives and the rational velocity
near $c$. Restoring the positive column factors multiplies
all the minors in question by the same factor.

## The two corners

Apply the [last-output assertion](lem-box-injection.md#when-just-the-last-output-changes).
If the first $r-1$ outputs agree, the difference of
$b_{r-2}$ has the sign of the difference of the last
coordinate. That coordinate is precisely the leftmost
run taken by $P$. Hence $b_{r-2}(P)>b_{r-2}(Q)$, which
proves (1) by (3). Taylor expansion gives the stated
selection on the two sides. In particular at any maximal
contact the sign is fixed even if the two trees have
different numbers of changes in the individual runs.
