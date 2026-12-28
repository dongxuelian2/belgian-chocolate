---
id: L-STRUCTURED-BOX
status: proved
statement: "For any Farey tree with 3≤d≤16384 distinct vertices, the residual and divided-difference tests below certify the ordered solution of T-TREE-FACTORS within relative gap and relative squared-height error 2⁻⁴⁵. They require O(d²) arithmetic operations and O(d) working storage."
requires: [T-TREE-FACTORS, D-FIBERS]
---

# Certifying a tree by two approximate inverse columns

[Structure](main-structure.md) · [T-TREE-FACTORS](thm-tree-factors.md) · [D-FIBERS](def-three-fibers.md)

Let $x_1=1>x_2>\cdots>x_d=-1$ in increasing Farey order,
with colors $c_i=0,1,2$ for $K,H,L$ and corrected
multiplicities $m_i$ from the [polygon rule](thm-tree-factors.md#the-rule).
Use monic products of the real linear factors in the segment
coordinate. Their degrees are $d-1,d-2,d$. For $T>9$ put

$$
A_0=e^\ell K,\qquad A_1=(t^2+T)H,\qquad A_2=-L,\qquad
F_i=\log\left|\frac{A_{c_i+1}(x_i)}{A_{c_i-1}(x_i)}\right|
$$

with cyclic indices. Check that the two signs in every
ratio are opposite by the ordered multiplicities. At a zero
of $F$ the sum of the three polynomials vanishes at $d$
distinct points, so vanishes identically by its degree
bound $d-1$. This recovers the unique ordered tree solution
by [T-TREE-FACTORS](thm-tree-factors.md). The unknowns
are the interior positions, $\ell$ and $T=\alpha^2$.

## The unconstrained derivative

For the moment differentiate with respect to **all** $d$
positions. Let $\epsilon_{ij}$ equal $1$ for $j=i+1$ modulo
three, $-1$ for $j=i-1$ and zero otherwise. Put
$a_i=\epsilon_{c_i,0}$, $b_i=\epsilon_{c_i,1}$,
$D=\operatorname{diag}(m_i)$, $X=\operatorname{diag}(x_i)$.
The derivative $J$ has entries

$$
J_{ij}=-\frac{\epsilon_{c_i,c_j}m_j}{x_i-x_j}\quad (i\ne j),
\qquad J_{ii}=-\sum_{j\ne i}J_{ij}+\frac{2b_ix_i}{T+x_i^2}.
$$

Thus $DJ$ is symmetric and

$$
[X,J]=(ba^t-ab^t)D,\qquad Jx=-a-2T f,\qquad f_i=\frac{b_i}{T+x_i^2}.
$$

The second formula follows by summing the three fiber degrees.
The two parameter columns of the constrained derivative are $a,f$.

## Tests at the center

Write $g$ for the smallest consecutive gap. Require
$g>2^{-35}$, $9+2^{-30}<T<60$ and $r=2^{-45}$.
Take arbitrary real columns $U,V$. Put $B=RD$ with

$$
R_{ij}=\frac{U_iV_j-V_iU_j}{x_i-x_j}\qquad(i\ne j).
$$

Choose each diagonal entry to enforce $(Ba)_i=U_i$ if
$a_i\ne0$ and $(Bb)_i=V_i$ otherwise. Check the following
bounds in absolute value, using maximum norms for vectors.

* $U_1,U_d>1$, and all entries of $U,V,R$ have modulus less than 6.
* Consecutive divided differences with respect to $x$ have
  modulus less than 3 for $U$ and less than 100 in each
  column of $R$, including differences using the diagonal.
* $JU-a,JV-b,Ba-U,Bb-V$ have norms below $e=2^{-58}$.
* $\|F\|_\infty<r/(4000d)$.

Here is how two columns control the full inverse. With
$E=JB-I$, symmetry of $DRD$ gives

$$
[X,E]=\big[(JU-a)V^t-(JV-b)U^t
           -a(Bb-V)^t+b(Ba-U)^t\big]D .
$$

The off-diagonal absolute row sums of $E$ are therefore
at most $42de/g$, using $\sum m_i<3d$. Moreover
$\|Ea\|_\infty,\|Eb\|_\infty\le (6d/g+2)e$ from
$\|J\|_\infty\le6d/g+1$. At each index one of $a_i,b_i$
has absolute value one, so the diagonal entries cost at
most the latter bound plus the off-diagonal sum. Thus

$$
\|E\|_\infty\le (90d/g+2)e .
$$

## Restoring the fixed endpoints

For a right side $y$ of norm at most one set

$$
z=By,\quad q=-\frac{z_1+z_d}{U_1+U_d},\quad p=-z_1-qU_1,
\qquad
\Delta x=z+px+qU,\quad\Delta\ell=p-q,\quad\Delta T=2Tp .
$$

Both end corrections vanish. The derivative applied to this
step differs from $y$ by $Ey+q(JU-a)$. Since
$\|z\|_\infty,|q|\le18d$ and $|p|\le126d$, the norm of
this error is at most $(90d/g+2+18d)e<1/2$.

Use the following norm on all steps, with denominators fixed
at the center,

$$
\max\left\{\max_{i<d}\frac{|\Delta x_i-\Delta x_{i+1}|}{x_i-x_{i+1}},
                 |\Delta\ell|,\ |\Delta T|/T\right\}.
$$

The constructed step has norm at most $480d$ since consecutive
slopes of $z$ are bounded by $300d$. The Neumann series on the
right side proves that the square constrained derivative has
inverse of norm less than $1000d$ into this norm.

## Contraction and output

On the ball of radius $1/4$, gaps stay positive. Every pair of
position increments differs by at most the step norm times
the corresponding center gap by telescoping. Individual
increments are bounded by the step norm by using the nearer
endpoint. Thus the second derivative of a single log gap
applied to two unit steps is bounded by $16/9$. For
$\log(T+x_i^2)$ the bound is at most
$2/(3T/4)+(T+2)^2/(3T/4)^2<4$ using the center $T$.
Consequently $32d$ bounds the Lipschitz constant of the
constrained derivative. The iteration subtracting the inverse
at the center times the current residual contracts the radius
$r$ ball into itself, since its initial step has norm below
$r/4$ and $1000d\cdot32d\,r<1/2$. The zero has $T>9$.

At the stated limits $(90d/g+2+18d)e<0.176$ and
$1000d\cdot32d\,r\le0.244141$. The earlier tests with
$d\le2400$, $g>2^{-29}$ and $e=2^{-50}$ also satisfy both
strict bounds of $1/2$.

The [reference verifier](../scripts/height_boxes.cpp) evaluates these
inequalities in 128-bit Arb balls. It streams the lower triangle
of $R$, checking both directions of consecutive differences by
symmetry, then both neighbors of each diagonal entry. The
products for $F$ are accumulated before taking logs.
The [floating solver](../scripts/height_seed.hpp) supplies
only candidate centers and columns. The test starts again
from dyadic values independently of the method used to find them. The [driver](../scripts/height_boxes.py) uses
outward integer bounds on $10^{11}x_i$ and
$10^{16}\log(T/3)/2$ after adding the proved errors.
The [integer inner loop](lem-integer-box.md) verifies the same
inequalities with explicit error allowances in the quadratic sums.

## A sharper height from the same tests

For the stated tests with $e=2^{-58}$ let
$D_0=\sum_i m_i |F_i|$ at the center. The relative error of $T$
is at most $32 D_0$. This uses the computed residuals and requires
only one additional sum. The uniform radius $r$ still bounds the
errors in the positions.

Indeed use $\|y\|_D=\sum_i m_i |y_i|$ for right sides.
For $i\ne j$ the commutator formula gives
$|E_{ij}|\le 14e m_j/g$. Hence
$\sum_{i\ne j}m_i |E_{ij}|/m_j\le42de/g$ for each column.
The earlier diagonal bound $(48d/g+2)e$ is unchanged.
For $\|y\|_D\le1$ the same step has
$\|z\|_\infty\le6$, $|q|\le6$ and
$$
 |p|=\left|\frac{U_1z_d-U_dz_1}{U_1+U_d}\right|\le6.
$$
Thus the right side error has $D$-norm at most
$(90d/g+2+18d)e<1/2$. The slopes of $z$ are bounded by
100, giving a step norm at most $100+6+3\cdot6=124$ and
relative $T$ step at most 12. The Neumann series gives
inverse bounds 248 and 24 respectively.

Write $s\le r$ for the norm of the actual displacement to the
zero already proved to exist. The Taylor remainder has
$D$-norm at most $48d^2s^2$ by the single-row second derivative
bound $32d$. Set $W=D_0+48d^2s^2$. Then $s\le248W$, so
$$
 W\le D_0+48\cdot248\,d^2r W\le D_0+0.091W.
$$
The claimed relative error follows from $24W\le32D_0$.
With the tight height option both verifiers pad $T$ by this
relative bound and return outward integer bounds on
$10^{18}\log(T/3)/2$.
