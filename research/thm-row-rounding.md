---
id: T-ROW-ROUNDING
status: proved
statement: "At any size m, for every tree within m⁻³ of optimal squared height, its own end price gives the universal periodic lattice test (1) at all interior vertices of small scaled denominator p, with error O(p^(1/6) log(2/p)+q^(−4/3)). For each K≥1, outside O(M/K) sizes in [M,2M], the same price works for every such row with the second error multiplied by K. In particular the terminal positions on each side span at most one step whenever C K^(3/4)≤q≤c√M there."
requires: [L-ROW-PRICE, T-PERIODIC-WALL, T-ONE-STEP, L-PRICE-TRANSFER, T-PRICE-DEFECT, L-ARM-PRECISION, L-FAN-WINDOW, T-OPTIMAL-MESH, T-SPLIT-INTERACTION, T-LOCAL-PRICE]
---

# A common rounding test at almost every size

[Structure](main-structure.md) · [L-ROW-PRICE](lem-row-price.md) · [T-PERIODIC-WALL](thm-periodic-wall.md) · [T-ONE-STEP](thm-one-step.md) · [L-PRICE-TRANSFER](lem-price-transfer.md) · [T-PRICE-DEFECT](thm-price-defect.md) · [L-ARM-PRECISION](lem-arm-precision.md) · [L-FAN-WINDOW](lem-fan-window.md) · [T-OPTIMAL-MESH](thm-optimal-mesh.md) · [T-SPLIT-INTERACTION](thm-split-interaction.md)

[T-LOCAL-PRICE](thm-local-price.md)

Let $P\in\mathcal A_m$ and use its end price $\pi_P$ as in
L-ROW-PRICE. At any price $s\asymp m^{-2}$ write
$$
 R_s=(\Phi'(s_\infty)/s)^{1/4},\quad p_s=q/R_s,\quad
 N_s=(\pi^2w(v)/24)^{1/3}p_s^{-4/3},\qquad
 r_s=\Theta(N_s)\mathbf1+(-\sigma,\sigma)^t .
$$
Here $v$ is an interior reduced vertex of denominator $q$ and
$\Theta,\sigma,A$ are exactly as in T-PERIODIC-WALL.
Write $J_s$ **in this proof** for the objective
$(G_\infty-G)/s+|P|$ using squared height, and $k$ for
the terminal pair of $P$ at $v$. Use sufficiently small
$p_s$ and sufficiently large $m$ throughout.
For a bounded integer vector $h$ write $\Delta_h$ for the
change from $k$ to $k+h$ in the original exterior, keeping
the new short side intervals unsplit.

We claim, with $s=\pi_P$ and $p=p_s$,
$$
 \begin{aligned}
 N_s\Delta_h J_s
   &= h^t A(k-r_s)+\tfrac12 h^t A h+
                       O(p^{1/6}\log(2/p)),\\
 h^t A(k-r_s)+\tfrac12 h^t A h
   &\ge -O(p^{1/6}\log(2/p)+q^{-4/3}).                       \tag{1}
 \end{aligned}
$$
Constants may depend on the fixed bound for $h$.
In particular $k-r_s=O(1)$ using both signs of the two
coordinate vectors. Thus $k$ minimizes
$(k-r_s)^tA(k-r_s)$ on the two translated integer grids
up to the same order of error. Indeed $A$ is positive
definite and a nearest lattice vector in this metric
has bounded distance to $r_s$. It suffices to test that
one bounded change.

## Transfer from a supporting price

First work at a supporting or first computed bracketing
price $\mu$ as in T-PRICE-DEFECT. Use $N=N_\mu$ and
$p=p_\mu$ in this part. Take an exact maximizing row
at this price and let $k^0$ denote its terminal pair.
Both this row and $P$ have the mesh bounds and bounded
excess at this scale. Their union and intersection do
as well, by T-SPLIT-INTERACTION and the mesh bounds.
From [the fixed-size bound](thm-one-step.md#fixed-count-winners)
and T-PERIODIC-WALL we have
$$
 |k^0-r_\mu|\ll1,\qquad
 |k-k^0|\ll 1+N m^{-23/50}.                                  \tag{2}
$$
For the second estimate one can use the proof of (4) there
with just the retest bound for the fixed-size tree and
exact price optimality for the other, as follows.
If the largest coordinate distance $l$ is at least two,
exchange $\lfloor l/2\rfloor$ steps on that coordinate.
By the same exterior and strict Hessian bounds the combined
change is at most $-c l^2/N$. Only the fixed-size tree can
improve, by at most $O(l m^{-23/50})$ in the scaled cost
by T-LOCAL-PRICE as used there. Thus $l\ll N m^{-23/50}$.
All positions in the rectangle are $N+o(N)$ as $p\to0$ by
L-ARM-PRECISION before using this sharper bound.

In the exterior of the exact priced row interpolate the
fixed-tip objective on that rectangle, enlarged for bounded
steps. The Hessian estimate of
[T-ONE-STEP](thm-one-step.md#a-strict-diagonal-bound)
there gives
$$
  N\nabla^2 J_F=A+O\big(p\log^2(2/p)+m^{-23/50}\big).
$$
Indeed the holomorphic remainder in that proof has the
first error after two Cauchy estimates. The isolated model
has bounded third derivatives in normalized coordinates,
and by (2) its arguments divided by $N$ differ from one
by $O(N^{-3/4}+m^{-23/50})$. Integrate the Hessian across
the parallelogram spanned by $h$ and $k-k^0$. The total
error in the formula for $N\Delta_h$ is
$$
 O\big((1+Nm^{-23/50})(p\log^2(2/p)+m^{-23/50})\big)
                      =O(p^{1/6}\log(2/p)).
$$
Here $N\asymp p^{-4/3}$ and $p\gg m^{-1/2}$.

The change of exterior in a bounded difference costs
$O(Np^{3/2}\log(2/p))$ by
[the exterior estimate](thm-one-step.md#exterior-changes-are-smaller-than-a-unit-curvature).
Its proof sandwiches the exteriors using their intersection
and union and applies L-FAN-WINDOW to the nonincident changes.
It works also at the bounded extensions of the rectangle,
since these do not alter the list of nonincident changes.
The transfer from $J_F$ to $J_\mu$ costs $O(N/R_\mu^2)$
at either end by L-PRICE-TRANSFER. Hence the first equation of
(1) holds at $\mu$, using T-PERIODIC-WALL at $k^0$ and adding
$h^t A(k-k^0)$.

## Changing the price in the test

Write $s=\pi_P=\mu(1+z)$, so $|z|\ll m^{-23/50}$ by
L-ROW-PRICE. We have
$$
 N_s=N(1+z)^{-1/3},\qquad
 r_s=r_\mu-\tfrac13 Nz\mathbf1+
                    O(Nz^2+N^{1/4}|z|).
$$
Also
$$
 N_s\Delta_h J_s=(1+z)^{-4/3}
       (N\Delta_h J_\mu+Nz\,h^t\mathbf1).
$$
Since $A\mathbf1=3\mathbf1$, these equations and (2) give
the first line of (1). Indeed the new errors are
$O(Nz^2+N^{1/4}|z|+|z|)=O(p^{1/6})$. Now use
(3) of L-ROW-PRICE and $N_s m^{-2/3}\asymp q^{-4/3}$
to get the second line. We will use also the first line
at any $s$ satisfying $|s/\mu-1|\ll m^{-23/50}$, which is
all that the change of price required.

## One test for many rows

For each $m$ choose the price of any one reference row
in $\mathcal A_m$. The second line of (1) holds at that
price for every other row with $q^{-4/3}$ replaced by
$K_m q^{-4/3}$ by (5) of L-ROW-PRICE, since the derivative
of $\Theta$ is bounded. For a pair with $d$ exclusive
splits each one may instead use $(1+d)^{2/3}q^{-4/3}$ by
(4) there. For the full set the number of exceptions to
$K_m\le K$ in $[M,2M]$ is $O(M/K)$.

When $K_m\le K$, take $q\ge C K^{3/4}$ and $q\le c\sqrt M$,
with $C$ sufficiently large and $c$ sufficiently small.
For $h=\pm e_i$ the common test gives
$|(A(k-r_s))_i|\le A_{ii}/2+\epsilon$ with $\epsilon$ as
small as desired. If two positions differ by $l$ in maximum
norm, the corresponding difference in this component at
an index of maximal displacement is at least $3l$, since
$A_{ii}-|A_{ij}|=3$. But $A_{ii}+2\epsilon<6$.
Thus $l\le1$ throughout this range. This conclusion uses
only a common test on the two integer grids and permits
both choices near a boundary between lattice minima.
