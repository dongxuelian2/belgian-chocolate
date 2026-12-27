---
id: L-REFLECTED-BANK
status: computer-assisted
statement: "At a tip h in the interval of L-TIP-SPAN and from any real w in [h,1), the upper exit probability exceeds 0.817 times the probability of avoiding the slit at exit. This holds for every finite refinement of the reference tree with 512 splits."
requires: [L-TIP-SPAN, T-TREE, D-BALANCE, L-PROJECTION-MOTION, L-JET-SEPARATION, L-INTEGER-BOX]
---

# The payoff on the reflection of the slit

[Structure](main-structure.md) · [L-TIP-SPAN](lem-tip-span.md) · [T-TREE](thm-tree.md) · [D-BALANCE](def-balance.md) · [L-PROJECTION-MOTION](lem-projection-motion.md) · [L-JET-SEPARATION](lem-jet-separation.md) · [L-INTEGER-BOX](lem-integer-box.md)

Let $q=817/1000$. For a point of the physical domain write
$A,B$ for its probabilities of exit at the upper arc and at
the two banks. The payoff $U=A+qB$ has boundary values
$1,q,0$ at the upper arc, the banks and the lower arcs.
Both $A$ and $B$ increase under refinement at fixed tip.
It suffices to prove $U>q$ on the indicated radius for
the reference $R$ of L-TIP-SPAN.

In the two central triangles of T-TREE the reflection
$w\mapsto-\bar w$ swaps the vertices over zero and infinity
and fixes the vertex over one. Its action on the value
is $z\mapsto1/\bar z$, by uniqueness of the triangle map
with three markings. Thus the reflected slit $[h,1)$
has values $r\ge1/v(h)$ on the central seam. Use
$s=\log r$. Since $v(h)<0.26$, it suffices to consider
$s\ge5/4$. In the marked upper half-plane the seam point
$t$ has $f(t)=e^s$ and
$$
        U-q=\frac{\arg(t+1)-q\arg(t-1)}{\pi}.                \tag{1}
$$
All arguments are in $(0,\pi)$. The seam starts at the
point over the disk center when $s=0$.

## A compact part of the seam at the reference tip

At $h_R$ the [verifier](../scripts/check_mirror.py) proves
that the right side of (1) exceeds $0.0008$ for
$5/4\le s\le20$. Here are details of the finite test,
including identification of the inverse branch.

Use the mark intervals, exponents $d_i$ and center
$Z=i\alpha_R$ of L-TIP-SPAN. On the upper half-plane put
$$
 F(t)=\sum_i d_i\big(\log(t-t_i)-\log(Z-t_i)\big).
$$
Then $e^{F}=f$ and $F(Z)=0$. On the central seam $F(t)=s$
by continuity. At $s_j=j/32$, $0\le j\le640$, take any
proposed center $z$ in the upper half-plane. Let $H=\Im z$,
$D=|F'(z)|$, $\tau=10^{-6}$ and use the radius $a$ rounded
up from $1/(20D)$. The tests require
$$
  D>0,\quad a/H<1/4,\quad 1/20\le aD<0.051,\quad
  |F(z)-s_j|<\min(10^{-4},\tau H D/2).
$$
For $|t-z|\le a$ bound the variation of $F'$ by
$$
 \sum_{k=1}^{5}a^k\left|\sum_i\frac{d_i}{(z-t_i)^{k+1}}\right|
 +\frac{\sum_i |d_i|}{H}\frac{(a/H)^6}{1-a/H}<D/4 .
$$
This is the geometric series for each reciprocal.
All inequalities are tested by 128-bit Arb and Acb enclosures.

For $s_j\le s\le s_j+1/32$ the map
$t\mapsto t-(F(t)-s)/F'(z)$ is a contraction into this disk.
Indeed the step at $z$ has length at most
$(10^{-4}+1/32)/D<3a/4$. At $s=s_j$ the solution is within
$\tau H$ of $z$. Check that the first disk contains $Z$ and
each preceding disk contains the entire $\tau H$ disk of
the next center. Uniqueness in each disk and continuity
therefore select the central inverse throughout.

For $40\le j\le640$ the value in (1) at $z$ exceeds
$0.0013$. Moving to the true point changes it by at most
$(1+q)\tau/(\pi(1-\tau))<10^{-6}$. Between consecutive
grid points use linear interpolation. In the logarithm of
the value the two central triangles include
$\Re s>0$, $|\Im s|<\pi$ glued on the real ray.
Thus $U$ is harmonic and between zero and one in each unit
disk centered on the tested interval. Its second real
derivative is bounded by 4 by the second Fourier coefficient
in the Poisson formula. The interpolation error is at most
$4/(8\cdot32^2)$. This proves the claimed lower bound.

## Moving the tip

Continue at fixed $s\ge5/4$ for the reference tree,
using the real part $x$ of its marked center as parameter.
We first check $|t-c|>3$ on this whole path. In the
one-leaf chart at the same tip the map is
$8v(z-1)/(z+1)^2$ with turn 3. At value $r=e^s$ on the
seam write $\rho=v/r<0.075$. Solving the quadratic gives
$$
    z=-1+4\rho+4i\sqrt{\rho(1-\rho)},\quad
    |z+1|=4\sqrt{\rho},\quad |z-1|=2 .
$$
In (3) of L-TIP-SPAN for the inclusion into $R$ the mass
is at most $(c-3)/2$, by evaluation at 3. Since
$|z^2-1|/|z-u|\le 2/\sqrt{1-\rho}<2.1$ for real $u$,
$$
       \Re t\le-0.70+2.1(9.66-3)/2<6.30 .
$$
Here $c>9.59$, as required.

By the [inverse velocity](lem-jet-separation.md#analytic-neighborhoods),
the derivative in $x$ of (1) is
$$
       \frac{b_0}{\pi}\Im\frac{(1-q)t-(1+q)}{t-c}.
$$
Subtract the real constant $1-q$ in the fraction. By
L-TIP-SPAN, $|(1-q)c-(1+q)|<0.063$, $b_0<1/2$, and
$|x|<0.016$. The change from $x=0$ has modulus below
$0.00006$. This preserves strict positivity on the compact
part of the seam.

## The end at the pole

At the pole $t=-1$ the reference has 98 incident sectors,
as checked by the polygon rule. Each sector contributes
the part of one value half-plane with modulus above one.
These parts glue in succession over the two real exterior
rays. Starting at the side on the upper arc use just the
first twelve. In the logarithm of the value, choosing the
angle from that side, they contain the half-strip
$$
          s>0,\qquad 0<\theta<12\pi .
$$
The central seam has $\theta=\pi$. On $\theta=0$ the payoff
is one. On the other two sides it is nonnegative. Subtract
from $1-\theta/(12\pi)$ the harmonic measure of the end
$s=0$ to obtain a lower bound for $U$. At $\theta=\pi$
this measure is
$$
 \frac4\pi\sum_{n\ge1,\ n\ {\rm odd}}
       \frac{\sin(n\pi/12)}n e^{-ns/12}
 \le\frac4\pi\sin(\pi/12)\frac{e^{-s/12}}{1-e^{-s/6}} .
$$
The series is the bounded harmonic extension of the sine
series of the constant one on the end. Uniqueness follows
also by mapping the strip to a half-disk. The last bound is
below $0.07$ for $s\ge20$, so $U\ge11/12-0.07>q$.
This argument works at every tip and completes the comparison.
