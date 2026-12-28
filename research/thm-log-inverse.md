---
id: T-LOG-INVERSE
status: proved
statement: "At every ordered m-leaf solution the inverse of the endpoint-fixed logarithmic Jacobian has norm O(m²) from maximum residual to relative gap, log scale and relative squared height, and O(m) to just the last two variables. Under both mesh bounds its full norm is O(m). Newton iteration for any such mesh converges from absolute errors c m^(−14/3) in the marks, log scale and squared height, with c depending only on the mesh bounds."
requires: [L-CONTOUR-INVERSE, L-MESH-MARKS, L-TREE-CONDITION, L-STRUCTURED-BOX, T-TREE-FACTORS, T-OPTIMAL-MESH, T-CENTER-UNIFORM]
---

# Polynomial sensitivity of ordered solutions

[Structure](main-structure.md) · [Fixed orders](main-fixed-order.md) · [L-CONTOUR-INVERSE](lem-contour-inverse.md) · [L-MESH-MARKS](lem-mesh-marks.md) · [L-TREE-CONDITION](lem-tree-conditioning.md) · [L-STRUCTURED-BOX](lem-structured-box.md) · [T-TREE-FACTORS](thm-tree-factors.md) · [T-OPTIMAL-MESH](thm-optimal-mesh.md) · [T-CENTER-UNIFORM](thm-center-uniform.md)

Take $m\ge2$ and the $d=m+1$ logarithmic equations of
L-STRUCTURED-BOX. Use the interior positions together with
$\ell$ and $T=\alpha^2$ as unknowns. In each statement below
fix denominators at the exact solution and measure the step by
$$
 \max\left\{\max_{i<d}\frac{|\Delta x_i-\Delta x_{i+1}|}{x_i-x_{i+1}},
                         |\Delta\ell|,\ |\Delta T|/T\right\}.
$$
Both endpoint steps are zero. Take maximum norm on the residual.

## The exact linear correction

Write $U_i=U(x_i)$ and $R_{ij}$ as in L-CONTOUR-INVERSE.
For any right side $y$ let $z_i=\sum_j R_{ij}m_j y_j$.
Use the [endpoint correction](lem-structured-box.md#restoring-the-fixed-endpoints)
$$
 q=-\frac{z_1+z_d}{U_1+U_d},\qquad p=-z_1-qU_1,\qquad
 \Delta x=z+p x+q U,\quad \Delta\ell=p-q,\quad\Delta T=2Tp .
$$
This works exactly by $JU=a$ and $Jx=-a-2T f_{\rm col}$
where $f_{\rm col}$ denotes the column for $T$.
In particular
$$
    |\Delta\ell|+|\Delta T|/T+\|\Delta x\|_\infty
                       \ll\sum_j m_j |y_j| .                 \tag{1}
$$
Here we used $R_{ij}=O(1)$ and $U_i\asymp1$.
For the consecutive slopes of $z$, the bound with the
three-point diameter in (8) of L-CONTOUR-INVERSE gives
$$
 \frac{|z_i-z_{i+1}|}{x_i-x_{i+1}}
 \ll \|y\|_\infty\sum_j m_j
 \left(1+\log\frac{2}{\max(x_i-x_{i+1},|x_i-x_j|)}\right).    \tag{2}
$$
The slopes of the two correcting columns are bounded.

For arbitrary trees this sum is $O(m^2)$ by L-TREE-CONDITION
and $\sum m_j<3d$. For trees satisfying both mesh bounds
use L-MESH-MARKS. The terms $j\ne i$ total $O(m)$.
The single remaining multiplicity is $O(m^{3/4})$ by the
local count at radius tending to zero, and the gap bound
gives a logarithm $O(\log(m+1))$. Thus the full inverse
has norm $O(m)$ for these trees, including all optimizers
and trees within $o(m^{-2})$ of the maximum squared height
at the original center. In fact T-CENTER-UNIFORM also
allows a tree selected at such accuracy at a different
center, still evaluating its logarithmic system at zero.

## Convergence with gaps measured relatively

Write $M$ for the inverse norm at the solution, enlarged
to at least one. On the ball of radius $1/4$ the Lipschitz
bound $32d$ for the Jacobian in the fixed norms follows
by differentiating each log gap as in
[L-STRUCTURED-BOX](lem-structured-box.md#contraction-and-output).
It is uniform in $d$. Indeed all pair gaps vary by at
most a quarter, and the remaining nonlinear terms are
$\log(T+x_i^2)$ with base $T>9$. At distance
$e\le1/(128d M)$ from the solution the inverse norm is
at most $2M$ by the Neumann series. Taylor's formula
bounds the next Newton error by $32d M e^2\le e/4$.
This proves quadratic convergence, with the same bound
available at every subsequent step.

On the mesh family this neighborhood contains the ball
of absolute errors $c m^{-14/3}$ in the interior marks,
$\ell,T$, since $M=O(m)$ and the smallest gap is
$\gg m^{-8/3}$. For example, with such starting values,
exact Newton correction to $p$ binary digits requires
$O(\log(p+2))$ iterations. This last count measures iterations
and assumes starting values in the stated neighborhood.
The theorem neither supplies those values nor gives a
lower bound for the distance between two different heights.
