---
id: L-TIP-SPAN
status: computer-assisted
statement: "Let R contain exactly the first 512 splits of even_chain.txt. At every slit parameter between the balancing parameters of any two refinements of R, every finite refinement has radial turn c<9.9. The radial critical value is below 0.26. In R itself 9.59<c<9.66 and the center coordinate has absolute value below 0.016."
requires: [D-BALANCE, T-TREE, T-TREE-FACTORS, L-TIP, L-SPLIT-PRICE, L-HIGH-SPLIT, L-INTEGER-BOX, L-PROJECTION-MOTION, L-TURN-DISTORTION, L-TREE-GERMS, L-CENTER-KERNEL, L-JET-SEPARATION]
---

# All the tips of refinements of one finite tree

[Structure](main-structure.md) · [D-BALANCE](def-balance.md) · [T-TREE](thm-tree.md) · [T-TREE-FACTORS](thm-tree-factors.md) · [L-TIP](lem-tip-weights.md) · [L-SPLIT-PRICE](lem-split-price.md) · [L-HIGH-SPLIT](lem-high-split.md) · [L-INTEGER-BOX](lem-integer-box.md)

[L-PROJECTION-MOTION](lem-projection-motion.md) · [L-TURN-DISTORTION](lem-turn-distortion.md) · [L-TREE-GERMS](lem-tree-germs.md) · [L-CENTER-KERNEL](lem-center-kernel.md) · [L-JET-SEPARATION](lem-jet-separation.md)

Write $R$ for the first 512 splits in [this order](../scripts/even_chain.txt).
Allow equality in the term *refinement*. For $S\supseteq R$
use the harmonic measures $A_S(h),B_S(h)$ at zero from D-BALANCE
and let $c_S(h)$ be the image of the slit tip in the marked
half-plane. We use upper half-plane coordinates by conjugation.
Write $Z_S(h)=x+iy$ for the point over zero in these coordinates.
Let $\mathcal H$ be the interval swept out between balancing
parameters $h_S$ of finite refinements, including the parameters
themselves. We will need comparisons at parameters other than
the balancing parameter of the tree in question.

## Fixed numerical bounds

The [replay](../scripts/check_mirror.py) uses L-INTEGER-BOX on
$R$ and on the tree $D$ obtained by completing the list to
$U_{7000}$ as in the [even comparison](thm-even-range.md).
It checks the mediants and gives
$$
 0.448828<s_R<0.448829,\qquad 0.446<s_D<0.449055.
$$
From the leaves of $D$ split further while the two denominators
$q,r$ obey $qr(q+r)^2<60000^2$. The sum of the 52426 upper
prices from [the high split bound](lem-high-split.md) is below
$0.0000928$. The required height hypothesis holds by refinement.
On the remaining leaves the sum of $4/(qr)^2$ is below
$0.0001265$. This bounds all further gains, since $8/(qr(q+r)^2)$
is four times the drop in the sum of squared lengths. Compare
any other tree to the common refinement, taking the indicated
splits first. Hence with $\epsilon=0.00045$,
$$
                0\le s_S-s_R<\epsilon\qquad(S\supseteq R).       \tag{1}
$$

At $h_R$ let $f$ be the marked map of $R$ and put $c=c_R(h_R)$.
For a mark $t_i$ of multiplicity $j_i$ let $d_i$ be $j_i$ at
a zero, $-j_i$ at a pole and zero at a one-point. Then
$$
 \frac{f'(t)}{f(t)}=\sum_i\frac{d_i}{t-t_i}
   =-\frac{(t-c)\prod_{f(t_i)=1}(t-t_i)^{j_i-1}}
            {\prod_{f(t_i)\ne1}(t-t_i)} .
$$
The second expression follows from the critical count and
$f(t)\sim p/t$. Comparing second coefficients at infinity gives
$$
 c=\sum_i t_i+\sum_i d_i t_i-\sum_{f(t_i)=1} j_i t_i .
$$
The same replay uses the outward point intervals in this
formula and $f(i\alpha_R)=1$ to check
$$
  9.62<c<9.63,\qquad
  0<f(c)=\prod_i\left(\frac{c-t_i}{|i\alpha_R-t_i|}\right)^{d_i}
      <1/4 .                                                   \tag{2}
$$
The value $v(h)$ of any radial turn at a given $h$ depends
only on $h$, by the two central triangles in T-TREE.

## Variation of the two probabilities

At **every** fixed tip $c_S(h)\ge5$. Indeed include the
two-leaf domain with that tip. In the marked half-planes
the inclusion has the representation
$$
       \Phi(t)=t+\int_{-1}^1\frac{t^2-1}{t-u}\,d\nu(u),
       \qquad \nu\ge0,                                        \tag{3}
$$
by [L-PROJECTION-MOTION](lem-projection-motion.md#representing-the-displacement).
Only the three fixed markings and the shared exterior rays
enter this formula. Evaluate at 5 as in
[L-TURN-DISTORTION](lem-turn-distortion.md).
On shortening the slit let the upper gain be $a$ and
the bank loss $b$. The derivative $da/db$ at a tip is
$(c_S-1)/(c_S+1)$ by the [opened tip calculation](lem-tip-weights.md#the-weights-at-the-tip).
This calculation applies to a fixed finite boundary as well.
By the mean value theorem, $2/3\le a/b\le1$ on every
nontrivial interval. Thus
$$
 s_S=\theta A_S(h)+(1-\theta)B_S(h),
 \qquad 1/2\le\theta\le3/5.                                   \tag{4}
$$

Let $d=s_S-s_R$. At $h_R$ both probabilities for $S$ are
at least $s_R$, so (4) gives $s_R\le A_S(h_R)\le s_R+2d$.
In particular $|A_S(h_R)-A_S(h_S)|\le d$.
For any two parameters the absolute change in $A_R$ is
at most that in $A_S$. To see this, stop at exit with the
longer slit. On the part to be removed, the exit measure
increases under enlargement of the lower domain, and so
does the upper payoff with the shorter slit. Elsewhere
the boundary payoff does not change on shortening the slit.
It follows at each balancing parameter, and then by
monotonicity on $\mathcal H$, that
$$
      |A_R(h)-s_R|\le\epsilon,\qquad
      |B_R(h)-s_R|\le 2\epsilon .                              \tag{5}
$$

At any such $h$ the two probabilities for $S$ dominate
the corresponding ones for $R$. By (1),(4),(5),
$$
   A_S+B_S\le2s_R+3\epsilon,\qquad A_R+B_R\ge2s_R-\epsilon .
                                                               \tag{6}
$$
Indeed if $B_S>A_S$ then $B_S-A_S\le5\epsilon$ by (4)
and $A_S\ge s_R-\epsilon$. If $A_S\ge B_S$ their average
is at most $s_S$. For the second bound use the opposite
directions of change, with $a\le b\le2a$.

## The short reference as the slit moves

All four probabilities lie between $0.447$ and $0.451$
by (4),(5) and (1). Their cotangents after multiplication
by $\pi$ lie between $0.15$ and $0.17$, and the derivative
of $\cot(\pi t)$ has modulus below $3.25$ throughout.
These loose bounds follow for instance by the first three
terms for sine and cosine at $\pi(1/2-t)$. In the ray formulas
of [L-TREE-GERMS](lem-tree-germs.md) the two cotangents
are $(1+x)/y,(1-x)/y$. Thus $5.8<y<6.67$ and, in $R$,
$$
           |x|\le 3.25\cdot3\epsilon/0.30<0.016 .
$$

Use $x$ as parameter in $R$. With $c=c_R(h)$ and
$D=f'''(c)/(2f''(c))$, put
$$
 b_0=\frac{(c-x)^2+y^2}{(c-x)(1-x^2)+(c+x)y^2}.
$$
The [inverse velocity](lem-jet-separation.md#analytic-neighborhoods)
at a fixed value of $f$ is $b_0(t^2-1)/(t-c)$ and
$dc/dx=b_0(2c+(c^2-1)D)$. While $9\le c\le10$ we have
$b_0<1/2$ and $|2c+(c^2-1)D|\le5/2$ by
[the two distortion bounds](lem-center-kernel.md#uniform-bounds-at-the-radial-turn).
Starting at (2), continuation gives $9.59<c<9.66$
throughout. Also
$$
 \left|\frac{d\log v}{dx}\right|
 = b_0(c^2-1)\frac{|f''(c)|}{v}\le\frac32 b_0.
$$
Indeed apply (3) to the two-leaf map $f_0=f\circ\Phi$.
Here $|f_0''(5)|/v=1/24$ and
$\Phi'(5)\ge(c+1)/6$ by [the moment formulas](lem-turn-distortion.md#three-moment-bounds).
Consequently $v(h)<e^{0.012}/4<0.26$.

## Every larger tree

Use (3) now for the inclusion of $R$ into $S$ at the
same $h\in\mathcal H$. Taking imaginary parts gives
$\nu([-1,1])\le y_S/y_R-1$. The cotangent formulas
and (6) give
$$
 \frac{y_S}{y_R}-1
 =\frac{y_S}2\sum_{J=A,B}(\cot(\pi J_R)-\cot(\pi J_S))
 \le\frac{6.67}2\cdot3.25\cdot4\epsilon<0.020 .
$$
Finally $c_S=\Phi(c_R)\le c_R+(c_R+1)\nu([-1,1])<9.9$.
In particular throughout this interval the secant ratio
$a/b$ for any refinement is below $0.817$.
