---
id: L-HEIGHT-FLOW
status: proved
statement: "All height functions of L-TREE-GERMS extend holomorphically and remain uniformly bounded in a fixed complex neighborhood of [−1,1], independent of degree. For incomparable trees the difference there is O(C^r E) with r,E from L-EXTERIOR-RATIO. On a fixed disk at zero, smallness of that difference controls the jump of the normalized logarithm between the two radial inverse branches as in (4)."
requires: [L-EXTERIOR-RATIO, L-TREE-GERMS, L-TURN-DISTORTION, L-JET-SEPARATION, L-GROUP-OPENINGS]
---

# Moving the center by transporting one contour

[Structure](main-structure.md) · [L-EXTERIOR-RATIO](lem-exterior-ratio.md) · [L-TREE-GERMS](lem-tree-germs.md) · [L-TURN-DISTORTION](lem-turn-distortion.md) · [L-JET-SEPARATION](lem-jet-separation.md) · [L-GROUP-OPENINGS](lem-group-openings.md)

For a tree with at least two leaves write $f_x$ for the map at
center $x$, $Y=Y(x)$, $c=c(x)$ for its radial turn, and
$v=f_x(c)$. Write $b=b(x)$ for the positive coefficient
in the inverse velocity in L-TREE-GERMS. We prove that in
a fixed open complex neighborhood of the closed real segment
of centers,
$$
         |Y|+|c|+|b|\le C,\qquad
         |Y_P-Y_Q|\le C^r E                                  \tag{1}
$$
for incomparable trees in the second estimate. Here $E$ uses
only the data at center zero from L-EXTERIOR-RATIO.
The constants and the neighborhood are independent of the
trees. All quantities involving only one tree are defined
before taking the difference.

## A closed system in a fixed neighborhood

On the real interval $c\ge5$ and $c,b,Y$ stay in compact
positive ranges, with $v$ bounded away from zero and one.
Also $-f_x''(c)\asymp1$. Indeed the
[two-leaf inclusion](lem-turn-distortion.md#the-two-leaf-coordinate)
has $f_x(\Phi(t))=k(t-1)^2/(t+1)^3$, $k=27v/2$.
Its derivative $\Phi'(5)$ lies between one and
$(c-1)/4$. The formulas extend to both end centers
by continuity.

Use a fixed positively oriented smooth Jordan contour
$\Gamma$ tightly enclosing $[-1,1]$ in the **source plane**.
From center zero transport $u\in\Gamma$ to $Z(x,u)$ by
$$
     \partial_x Z=b(Z^2-1)/(Z-c),\qquad Z(0,u)=u .
$$
This flow on the real segment of source points fixes both
endpoints and maps the segment onto itself. On a fixed
neighborhood there is a uniform Lipschitz bound for the
velocity. Take $\Gamma$ sufficiently close to the segment
that the transported contour remains in its unit neighborhood
for all real $|x|\le1$, by the differential inequality
for distance to a transported segment point. Uniqueness of
the flow gives a Jordan contour still enclosing the entire
segment. In particular it stays separated from $c$.

We have $f_x(Z(x,u))=f_0(u)$. Since $f'_x$ is holomorphic
outside the contour and vanishes at infinity, exterior
Cauchy integration gives, for $j=2,3$,
$$
  D_j=-\frac{(j-1)!}{2\pi i}
               \int_\Gamma\frac{f'_0(u)}{(Z(x,u)-c)^j}\,du
                    = f_x^{(j)}(c).                         \tag{2}
$$
This expression uses no differentiation of the unknown
contour. Complete the system by the
[turn motion](lem-jet-separation.md#analytic-neighborhoods)
and the nonreal marking
$$
 c'=b\left(2c+(c^2-1)D_3/(2D_2)\right),\qquad
 1+iY'= b\,\frac{(x+iY)^2-1}{x+iY-c}.                       \tag{3}
$$
In the latter equation use real and imaginary parts first
to solve for $b,Y'$, then complexify the rational expressions.
The real part of the factor multiplying $b$ is bounded
away from zero by L-TREE-GERMS.

Regard $Z$ as a continuous function on $\Gamma$ with the
supremum norm. The initial $f'_0$ is uniformly bounded
there by L-EXTERIOR-RATIO and Cauchy estimates. Thus (2)
and the system have uniformly bounded analytic right sides
and uniformly bounded first derivatives on a fixed ball
about **every** real state, by the separations just proved.
Picard iteration on a fixed small complex disk at each
real center is a contraction. Indeed integration multiplies
the bound and the Lipschitz constant by at most the radius,
which we choose to stay inside the ball with contraction
factor at most $1/2$. The solutions agree on overlaps by
their real restrictions. This proves the first bound of (1).

On a fixed neighborhood of $\Gamma$ the difference of
$f_0$ for the two trees is $O(C^r E)$ by L-EXTERIOR-RATIO.
Use the bound for the individual functions if the log
difference estimate exceeds one. The same follows for
$f'_0$ on $\Gamma$. These estimates apply also near
the whole real range of $c$. The initial turns therefore
differ by $O(C^r E)$, using the simple zero of $f_0'$
and the uniform second derivative bound at the turn.
In detail, on a small circle of radius $s$ about either
turn we have $|f'_0|\gg s$ by the uniform higher derivative
bounds there. Use Rouché's theorem with $s$ a sufficiently
large multiple of the error when it is small. The only
zero there of $t\mapsto f'_{Q,0}(t)$ must be the second
tree's radial turn, by the critical
count. Larger errors are covered by the compact range.
The initial $Y$ difference is $O(E)$. On the real interval
apply the Lipschitz differential inequality, including
the difference of the data $f'_0$ in (2), and then the
contraction estimate on each complex disk. This gives
the second inequality of (1). Equivalently work first
with errors small enough to stay within the fixed balls
and use the single-tree bound for all larger errors.

## Reading the difference on the two radial branches

Take $f=f_{P,0}$, $g=f_{Q,0}$, $v=f(c_P(0))$.
Write $H$ for (1) of L-EXTERIOR-RATIO. For small complex
$w$ let $t_+(w),t_-(w)$ be the two local inverses of $f$
at value $v+w^2$, analytic in $w$ and meeting at $c_P(0)$.
There is a fixed small $\rho>0$ within the neighborhood
in (1), which can be reduced by any fixed factor. Suppose
$$
     \max_{|x|\le\rho}|Y_P(x)-Y_Q(x)|\le E\eta ,
$$
where $E\eta$ is sufficiently small. Then on a fixed disk
$|w|<s_0$,
$$
 \begin{aligned}
   |H(t_+(w))-H(t_-(w))|&\le C\eta,\\
   |H(iY_P(0))|+|H(-iY_P(0))|&\le C\eta .                    \tag{4}
 \end{aligned}
$$
All disk radii here are independent of the degrees. Local
inverse disks are uniform by the simple turn estimate and
the compact analytic bounds, factoring out the double zero
before taking a square root.

Indeed by Cauchy's estimate the first derivatives of the
heights differ by $O(E\eta)$ on a smaller disk, and then
so do $b,c$ themselves in value by the inverse formulas
of [L-TREE-GERMS](lem-tree-germs.md#the-velocity-and-the-critical-involution).
Use the same characteristic equation there, starting at
center zero and source point $t_0$ near $c_P(0)$,
$$
           dX/dt=(t-c(X))/(b(X)(t^2-1)),\qquad X(t_0)=0 .
$$
The right side has bounded derivatives and is small on
small fixed disks. The intersection with $t=c(X(t))$
is transverse and found by a uniform contraction since
$|c'X'|<1/2$ there. The resulting two functions
$\sigma_P(t_0),\sigma_Q(t_0)$ giving $X$ at intersection
differ by $O(E\eta)$, by subtraction of the two integral
equations and of the fixed point equations. For $t_\pm$
the two values of $\sigma_P$ are equal by L-TREE-GERMS.
The value of $g$ is $v_Q(\sigma_Q(t_0))$ where
$v'_Q=-b(c^2-1)D_2$ is uniformly bounded by (2),(3).
Thus $g(t_+)-g(t_-)=O(E\eta)$. The maps have values in
a fixed small disk separated from zero on these branches.
The logs agree in their choice of branch at $w=0$.
This proves the first line of (4).

For the second, the log used in (1) of L-EXTERIOR-RATIO
at $t=i\alpha$ equals $\log\alpha+i\pi/2$ up to a common
multiple of $2\pi i$. That multiple is constant by continuous
transport on the connected box of L-GROUP-OPENINGS, since
$f(i\alpha)=1$. Now the real heights differ by $O(E\eta)$
and the individual logs have uniformly bounded derivatives
near the short segment between these nonreal points.
Divide by $E$ and take conjugates as well.
