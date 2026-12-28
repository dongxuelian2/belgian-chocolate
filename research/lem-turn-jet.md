---
id: L-TURN-JET
status: computer-assisted
statement: "For any state of L-GROUP-OPENINGS with 6≤α≤6.8 the third-order determinant J in (2) exceeds 1/100 for all three lower turns in the open segment. The bound uses only four moments of a positive measure, independently of the tree size."
requires: [L-GROUP-OPENINGS, L-TURN-DISTORTION, L-PROJECTION-MOTION, D-BALANCE]
---

# A third derivative inequality at the radial turn

[Structure](main-structure.md) · [L-GROUP-OPENINGS](lem-group-openings.md) · [L-TURN-DISTORTION](lem-turn-distortion.md) · [L-PROJECTION-MOTION](lem-projection-motion.md) · [D-BALANCE](def-balance.md)

Use $T=\alpha^2$, the radial turn $c$, the map $f$ and
$$
  \eta=\frac{t-c}{t+1},\qquad F(\eta)=f(t),\qquad r=\frac2{c-1},
  \qquad \zeta=\frac{1+i\alpha}{c-i\alpha}.
$$
Define $p,q,l$ by the expansion
$$
 \log\frac{F'(\eta)}{F''(0)\eta}
            =p\eta-q\eta^2/2+l\eta^3/3+O(\eta^4).           \tag{1}
$$
In particular $p=F'''(0)/(2F''(0))$. For $0\le r_i\le r$,
$i=1,2,3$, write
$$
 \begin{aligned}
 S_j&=D_j+(-1)^j+r^j+2\Re(\zeta^j)-\sum_i r_i^j,
       \qquad (D_1,D_2,D_3)=(p,q,l),\\
 J&=S_3-S_1^3+p(S_2+S_1^2).                                \tag{2}
 \end{aligned}
$$
We prove $p>0$, $S_1<-r-1/20$ and $J>1/100$. In the application
$r_i=(1+k_i)/(c-k_i)$ for a lower turn $k_i$.

## Moments from the two-leaf domain

At the same radial tip, include the two-leaf domain in the
current domain. In half-plane coordinates the inclusion
$\Phi$ sends the old turn 5 to $c$, and the old point
$z_0=x_0+i y_0$ to $i\alpha$. We have $|x_0|<1$ by comparing
the two ray probabilities, each below $1/2$ in the larger
domain. Use the [two-leaf formula](lem-turn-distortion.md#the-two-leaf-coordinate)
and the [positive measure representation](lem-projection-motion.md#representing-the-displacement),
$$
 \begin{aligned}
  f(\Phi(s))&=C(s-1)^2/(s+1)^3,\qquad C>0,\\
  y_0^2&=Y(x_0),\qquad Y(x)=6+\sqrt{20+16x}-(1-x)^2,\\
  \Phi(s)&=s+\int_{-1}^1\frac{s^2-1}{s-b}\,d\nu(b),
                              \qquad \nu\ge0.
 \end{aligned}
$$
These arguments require only inclusion and the common upper
arc and radial slit. The number of lower cuts is immaterial.
Put
$$
  R=\frac{1+b}{5-b}\in[0,1/2],\qquad
  d\Lambda=\frac{24}{(c+1)(5-b)}\,d\nu(b),\qquad
  \rho=\int d\Lambda=\frac{c-5}{c+1}.
$$
Write $L$ for the mean of $R$ under $\Lambda/\rho$.
The measure is nonzero since the two-leaf balanced height
is less than 6. Define
$$
   M_j=\int(1/2-R)R^j\,d\Lambda,\qquad
          (u,v,w,h)=(M_0,M_1,M_2,M_3).
$$
Thus $u=\rho(1/2-L)$ and $0\le v\le u L$ by the
second moment inequality.

## A lower bound on the height in terms of two parameters

Write $P=\int d\nu$, $m=P^{-1}\int b\,d\nu$. Taking real
and imaginary parts at $z_0$ gives
$$
 \begin{aligned}
 (1+P)x_0+Pm
   &= -\int (b-x_0)\frac{1-b^2}{|b-z_0|^2}\,d\nu,\\
 \alpha&=(1+P)y_0(1+\delta_0),\qquad
  \delta_0=\frac{1}{1+P}\int\frac{1-b^2}{|b-z_0|^2}\,d\nu .
 \end{aligned}
$$
As $y_0\ge2$ and $\alpha\le34/5$, we have $P\le12/5$.
Also $c\le5+6P$, so $\rho\le P/(1+P)\le12/17$.
Since $|b|+(1-b^2)/(2y_0)\le1$, the real equation gives
$|x_0|\le P/(1+P)$. Set $x_*=-Pm/(1+P)$, so
$x_*-x_0\le(1-x_0)\delta_0$.
On $[-12/17,12/17]$ the increasing concave $Y$ satisfies
$Y\ge6$ and $0<Y'<13/2$, by the left endpoint.
In particular $(1-x)Y'(x)<2Y(x)$. Therefore
$$
 Y(x_*)\le Y(x_0)(1+2\delta_0),\qquad
                 T\ge(1+P)^2Y(x_*).
$$

For $a$ the mean of $(1+R)^{-1}$ under $\Lambda/\rho$,
$$
 P=\frac{3\rho a}{2(1-\rho)},\qquad
 a\ge\frac1{1+L},\qquad m\le5-6a.
$$
Indeed $b=5-6/(1+R)$ and the last bound uses
$\mathbb E(1+R)^{-2}\ge a^2$. As a function of $a$ the
quantity $P(5-6a)/(1+P)$ is decreasing for $a\ge2/3$:
its derivative has the sign of $5-12a-6aP$. Consequently
$$
 \begin{aligned}
 P_0&=\frac{3\rho}{2(1-\rho)(1+L)},\qquad
 x_1=\left(\frac6{1+L}-5\right)\frac{P_0}{1+P_0},\\
 T&\ge T_0=\max\{36,(1+P_0)^2Y(x_1)\}.                    \tag{3}
 \end{aligned}
$$

## The expansion

With $\xi=(s-5)/(s+1)$ the inclusion gives exactly
$$
 \eta=1-\frac{1-\xi}{1+\xi M(\xi)},\qquad
 M(\xi)=\int\frac{1/2-R}{1+R\xi}\,d\Lambda.
$$
In fact the denominator is $6(\Phi(s)+1)/((c+1)(s+1))$.
In this coordinate the derivative of the two-leaf map is
a constant times $\xi(1+\xi/2)$. Thus the series on the
left of (1) is the log of
$(\xi/\eta)(1+\xi/2)(d\xi/d\eta)$ divided by its constant
term, with the normalization taken inside the log.
Expanding to third order using
$M(\xi)=u-v\xi+w\xi^2-h\xi^3+O(\xi^4)$ gives, for $a_0=1+u$,
$$
 \begin{aligned}
 p&=(6u^2+7u+6v+1)/(2a_0^2),\\
 q&=q_0+8w/a_0^3,\\
 l&=l_0+3(9-16u^2-7u-36v)w/(2a_0^5)+15h/a_0^4,\\
 4a_0^4q_0&=1-12u^4-28u^3-19u^2-2u-44v^2-v(24u^2-4u-28),\\
 8a_0^6l_0&=24u^6+84u^5+102u^4+43u^3-3u^2-3u+1\\
  &\quad+336v^3+v^2(264u^2-24u-288)
              +v(72u^4-24u^3-282u^2-204u-18).
 \end{aligned}
$$
Here $u\le6/17$, $v\le\rho/16\le3/68$, so the coefficient
of $w$ in $l$ is positive. Since $p>0$, replacing $q,l$
by $q_0,l_0$ in (2) gives a lower bound.

## The remaining three-dimensional check

First set all $r_i=0$. Put
$$
 X=\frac{1+T}{c^2+T},\qquad Z=r-(2+r)X,\qquad G=1-r-Z.
$$
Then $X=|\zeta|^2$, $Z=2\Re\zeta$, $S_1=p-G$ and the
lower bound for $J$ is
$$
 J_0=l_0+p q_0+G(p-G)^2+p(1+r^2+Z^2-2X)
                    +r^3-1+Z^3-3ZX .
$$
This is quadratic in $X$, with quadratic and linear coefficients
$$
 \begin{aligned}
 B&=-p(r+2)^2-3r^3-9r^2+3r+18,\\
 A&=p^2(r+2)+p(6r^2+8r-10)+9r^3+6r^2-24r+6 .
 \end{aligned}
$$
Use the [interval program](../scripts/check_turn_jet.py) with
$0\le\rho\le12/17$, $0\le L\le1/2$, $v=u L f_1$,
$0\le f_1\le1$. It discards boxes only if (3) exceeds
$(34/5)^2$. At $X_0=(1+T_0)/(c^2+T_0)$ it verifies
$B>0$, $A+2BX_0>0$, $G>p+r+1/20$ and $J_0>1/100$.
Thus all required signs hold for $X\ge X_0$, which covers
the actual $T$. Otherwise the box is bisected and both halves
must pass. Run `python run.py turn-jet` with the
[verification dependencies](../docs/RUNNING.md). The replay
at 90 bits passed 215023 boxes and excluded 3880, at depth
at most 24.

Finally restore the three nonnegative $r_i$. We still have
$r_i+S_1<0$, and
$$
             \partial_{r_i}J=(r_i+S_1)(3(S_1-r_i)-2p)>0.
$$
This proves the assertion on the entire cube.
