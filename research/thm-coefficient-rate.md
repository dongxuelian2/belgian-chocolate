---
id: T-COEFFICIENT-RATE
status: proved
statement: "For any sequence of optimal trees, or trees within o(m⁻²) of optimal squared height, equation (5) gives the exact exponential rates of the coefficient Jacobian norm and inverse norm in the segment monomial basis. The inverse rate is strictly above log 2, with its exponent determined at the pole −1. Equation (6) gives the determinant rate. The distinct segment marks and each of the three real fibers counted with multiplicities have the same limiting probability law (1)."
requires: [L-TREE-BEZOUTIAN, T-LOG-INVERSE, L-MESH-MARKS, T-CONSTANT, L-TIP, L-RESPONSE, T-TREE-FACTORS, T-OPTIMAL-MESH, T-CENTER-UNIFORM, T-EIGHT, L-TURN-DISTORTION]
---

# Exponential sensitivity of coefficient equations

[Fixed orders](main-fixed-order.md) · [Order and accuracy](main-asymptotic.md) · [L-TREE-BEZOUTIAN](lem-tree-bezoutian.md) · [T-LOG-INVERSE](thm-log-inverse.md) · [L-MESH-MARKS](lem-mesh-marks.md) · [T-CONSTANT](thm-leading-constant.md) · [L-TIP](lem-tip-weights.md) · [L-RESPONSE](lem-boundary-response.md) · [T-TREE-FACTORS](thm-tree-factors.md) · [T-OPTIMAL-MESH](thm-optimal-mesh.md) · [T-CENTER-UNIFORM](thm-center-uniform.md) · [T-EIGHT](thm-eight.md) · [L-TURN-DISTORTION](lem-turn-distortion.md)

Take any sequence in the statement, at the original center.
Both mesh estimates hold, by T-OPTIMAL-MESH and T-CENTER-UNIFORM.
We use the coefficient Jacobian $M$ and all the notation of
L-TREE-BEZOUTIAN. Norms are the maximum and maximum row sum
norms in the given coordinates. All logarithms are natural.

## A common distribution on the segment

Use the **circular** height $\alpha$ and tip $c$ of L-TIP
in the probability measure
$$
     d\nu(t)=\frac1J\sqrt{\frac{1-t/c}{(1-t^2)(t^2+\alpha^2)}}\,dt,
                \qquad -1<t<1,                               \tag{1}
$$
where $J$ is the integral in T-CONSTANT. Write $\nu_m$ for
mass $1/m$ at each of the $m+1$ marks $x_i$. For each color
separately also take mass $m_i/m$ at its real marks.
All four measures tend weakly to $\nu$.

Indeed the distribution in [T-CONSTANT](thm-leading-constant.md#where-the-splits-concentrate)
applies, since the allowed error in squared height gives
$o(m^{-1})$ error in the threshold. The position on the segment
at any vertex of the partition tends uniformly to the circular
boundary coordinate at that vertex. To see this use
[convergence of exits](lem-tip-weights.md#convergence-to-the-circular-domain)
for the lower arcs. The cumulative masses in physical order
converge uniformly, by weak convergence and continuity of the
limiting distribution function. Inverting the integrated Poisson
density on the segment preserves uniform convergence since the
heights converge and the densities are bounded away from zero.
This proves the assertion for distinct marks by change of
variables in $\sqrt{w(x)}\,dx$ in L-RESPONSE, using
$\lambda=(c+1)/(2c)$ there.

Each split contributes one incidence of each color, at the
three corners of its triangle. Apart from the two base vertices,
the distinct marks are exactly the mediants of the splits.
Only boundedly many possible splits have parent length at least
any fixed $\epsilon>0$, by the denominator product. For the
others the three segment positions differ by at most the
modulus of continuity of the circular coordinate at $\epsilon$
plus $o(1)$. Test against any continuous function and let
$\epsilon$ tend to zero. The endpoint corrections in
T-TREE-FACTORS have vanishing total normalized mass, proving
the other three limits.

## The logarithmic potential

Define the continuous function
$$
              V(z)=\int\log|z-t|\,d\nu(t) .
$$
Continuity even on the segment follows by truncation, since an
interval of length $r$ has mass $O(\sqrt r)$.
For the discrete measures, uniformly at every mark,
$$
 \frac1m\log|\Pi'(x_i)|=V(x_i)+o(1).                         \tag{2}
$$
The same rule holds for any of the color measures with
the term at $x_i$ omitted. Indeed first truncate distances
below $\epsilon$. Weak convergence is uniform for these
translates on a compact set by equicontinuity.
For the omitted terms with $0<|x_j-x_i|\le\epsilon$, integrate
the local mass bound in L-MESH-MARKS against $dr/r$ from
a constant times $m^{-8/3}$ to $\epsilon$. The error from
truncation is
$O(\epsilon^{1/4}+m^{-1/4}\log(m+1))$. Omitting the central
mass for the truncated kernel also costs $o(1)$ for fixed
$\epsilon$.

For the polynomials $p_i(z)=\Pi(z)/(z-x_i)$ we have uniformly
in $i$
$$
 \frac1m\log\|\operatorname{coeff}(p_i)\|_\infty
              =\max_{|z|=1} V(z)+o(1).                     \tag{3}
$$
On the unit circle the maximum modulus and coefficient norms
are within a factor $m+1$ by Fourier inversion and the triangle
inequality. Truncation gives a uniform upper bound as above,
since taking the maximum of the truncated kernel integrals
and then letting the cutoff decrease gives the maximum of $V$.
For the lower bound use any fixed nonreal point of the circle,
then continuity at the two real points.

## The minimum occurs at the pole

We first show $\alpha^2>2c+1$ for the circular data.
The eighth-order value gives $\alpha>4$ by T-EIGHT.
Include the two-leaf domain at the circular tip as in
[L-TURN-DISTORTION](lem-turn-distortion.md#the-two-leaf-coordinate).
Its proof uses the positive half-plane representation with
the common exterior rays. It applies unchanged to this
inclusion, since the image still fixes $-1,1,\infty$ and the
common rays are analytic through the opened tip. Denote its
positive measure by $\sigma$, its mass plus one by $s$, and
the old point by $z_0=x_0+iy_0$. Thus
$$
 c\le6s-1,\qquad \alpha\ge s y_0,\qquad
 y_0^2=6+\sqrt{36-16a}-a^2,\quad a=1-x_0 .
$$
Also $|x_0|\le(s-1)/s$. Indeed at $z_0$ the real part in
the representation is $s x_0$ plus the integral of
$b+(b-x_0)(1-b^2)/|b-z_0|^2$ against $\sigma$. The integrand
has modulus at most $|b|+(1-b^2)/(2y_0)\le1$ as $y_0\ge2$.

For $s\le17/12$ use $\alpha^2>16\ge12s-1$.
For $17/12\le s\le3/2$ we have $a\le4/3$, so
$y_0^2>8$ and $8s^2>12s-1$.
For $s>3/2$ use $a\le2-1/s$ and the chord bound
$y_0^2\ge12-2a-a^2$ to get
$\alpha^2\ge4s^2+6s-1>12s-1$.

Consequently $h(t)=\sqrt{(1-t/c)/(t^2+\alpha^2)}$ is
strictly decreasing on $[-1,1]$. Indeed the sign of its
derivative is opposite to that of $\alpha^2+2ct-t^2$.
For $-1<x<1$ the logarithmic potential of the arcsine
law is constant by the circle mean calculation below. Hence
$$
        V'(x)=\frac1J\int_{-1}^1
        \frac{h(t)-h(x)}{x-t}\frac{dt}{\sqrt{1-t^2}}>0 .
$$
To justify the derivative, subtract $h(x)$ at the evaluation
point with this coefficient held fixed. The residual density
vanishes linearly there, so differentiation holds by domination
outside $|t-x|\le 2|\Delta x|$, with a vanishing contribution
to the difference quotient from that small interval by rescaling.
Thus $\min V$ on the segment equals $V(-1)$.

## Rates for the Jacobian

Let $J_*$ be the endpoint-fixed log Jacobian. Both $J_*$ and
$J_*^{-1}$ have norms bounded by powers of $m$. This follows
respectively by differentiation using the gap bound and by
T-LOG-INVERSE, which also controls absolute changes in position.
By [the evaluation identity](lem-tree-bezoutian.md#three-determinants)
$$
           M=X^{-1}BJ_*,\qquad M^{-1}=J_*^{-1} B^{-1} X.    \tag{4}
$$
The $i$th column of $X^{-1}B$ is the coefficient vector of
$m_i U_i p_i$, by interpolation. The $i$th row of $B^{-1}X$
has norm in the row sum between $1/|B_i|$ and $d/|B_i|$
since $|x_i|\le1$ and it contains the constant term.
The finite-tree $U_i$ are bounded above and away from zero.
The norms in (4) are within polynomial factors of those
with $J_*$ and $J_*^{-1}$ removed. The marks become dense
by (1). Thus (2),(3) give
$$
 \boxed{\quad
 \lim_{m\to\infty}\frac{\log\|M\|}{m}=\max_{|z|=1}V(z)>0,\qquad
 \lim_{m\to\infty}\frac{\log\|M^{-1}\|}{m}
                       =-V(-1)>\log 2 .
 \quad}                                                     \tag{5}
$$
Use $z=i$ for the strict lower bound. For the other bound
the mean of $V(\cos\theta)$ over a period is $-\log 2$.
Indeed for $t=\cos\psi$ factor
$2|\cos\theta-t|=|e^{i\theta}-e^{i\psi}||e^{i\theta}-e^{-i\psi}|$.
Each logarithm on the right has mean zero by the power series
with the constant point first moved to radius $r<1$, then
$r\uparrow1$ by domination near the logarithmic singularity.

Finally
$$
 \lim_{m\to\infty}\frac{\log|\det M|}{m^2}
                       =\tfrac12\int V\,d\nu .             \tag{6}
$$
Indeed $\log\Delta/m^2$ has this limit by summing (2) and
halving. For the resultant evaluate $C$ at all roots of $L$
with multiplicity. The factors $x_i^2+T$ cost only $O(m)$ in
the logarithm. The remaining normalized log product tends to
$\int V\,d\nu$ by the two color limits and (2). Apply (3)
of L-TREE-BEZOUTIAN.

The same inverse exponent already occurs for a perturbation
of the constant coefficient alone, by the row lower bound in
(4). It measures the worst change in the vector of parameters.
A lower bound for a difference of optimal heights does not
follow from this conditioning calculation.
