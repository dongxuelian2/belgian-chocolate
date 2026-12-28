---
id: L-CONTOUR-INVERSE
status: proved
statement: "At the ordered solution of any m-leaf tree, m≥2, the unconstrained logarithmic Jacobian J of L-STRUCTURED-BOX is invertible. Its inverse times the inverse multiplicity diagonal has the contour representation (4), entries O(1), and divided differences between rows at positions x,y bounded by O(1+log(2/|x−y|)), uniformly even for repeated fiber roots."
requires: [L-STRUCTURED-BOX, T-TREE-FACTORS, D-FIBERS, L-TURN-DISTORTION, T-CONTROLLER-GAP]
---

# An exact inverse by separating the one-points

[Structure](main-structure.md) · [Fixed orders](main-fixed-order.md) · [L-STRUCTURED-BOX](lem-structured-box.md) · [T-TREE-FACTORS](thm-tree-factors.md) · [D-FIBERS](def-three-fibers.md) · [L-TURN-DISTORTION](lem-turn-distortion.md) · [T-CONTROLLER-GAP](thm-controller-gap.md)

Use the logarithmic equations of L-STRUCTURED-BOX for arbitrary
$d=m+1\ge3$, without the numerical tests there. Write
$$
 Q=t^2+T,\quad P=e^\ell K,\quad C=QH,\quad L=P+C,\quad
 f=P/L,\qquad \Pi=\prod_i(t-x_i).
$$
The product $\Pi$ includes each segment mark **once**.
Let $D=\operatorname{diag}(m_i)$ be the multiplicity diagonal.
Hold $\ell,T$ fixed and vary **all** $x_i$, including the two
ends, in the definition of the Jacobian $J$.

## Recovering the velocity

Put $U(t)=Q(t)/(c-t)$, where $c$ is the unique additional
critical point. The fiber multiplicities, the turn at $c$
and the leading term at infinity give
$$
 \frac{f'}{f(1-f)}=\frac{L}{U\Pi}.                            \tag{1}
$$
Indeed the left side is the logarithmic derivative of $P/C$.
It has simple poles at the roots of $P,C$, zeros of order
$m_i-1$ at the poles of $f$, a simple zero at $c$, and
leading term $-1/t$. With $A_0=P,A_1=C,A_2=-L$, (1) gives
$$
                A_{c_i+1}(x_i)=m_i U(x_i)\Pi'(x_i)           \tag{2}
$$
using cyclic subscripts and color $c_i$. At zeros and ones
use residues $m_i,-m_i$ respectively. At a pole use
$f'/[f(1-f)]\sim m_i L/(P(t-x_i))$.

Let $y=J\dot x$. Differentiate the three products independently
and put $W=\dot P+Q\dot H-\dot L$, of degree at most $d-1$.
In differentiating the residual at $x_i$, the factor of
its own color vanishes identically at the moving mark. Also
the sum of all three products has zero derivative in $t$
at the solution. Thus $W(x_i)=y_i A_{c_i+1}(x_i)$, giving
$$
                   W/\Pi=\sum_j\frac{m_jU(x_j)y_j}{t-x_j}.
$$
Consider the rational function $w=-\dot f/(U f')$ obtained
from $f=P/L$. It tends to zero at infinity since the leading
term of $f$ is fixed. It is regular at the turn and at all
zeros and poles of $f$, with value $\dot x_i/U(x_i)$ at the
latter marks by factoring the moving root. By (1),
$$
 w+A\,W/\Pi=\frac{\Pi}{L}
                 \left(\frac{\dot H}{H}-\frac{\dot P}P\right),
 \qquad
 A=\frac{\Pi^2}{LC}
    =\frac{f^2(1-f)}{U^2(f')^2}.                             \tag{3}
$$
In particular $w+A W/\Pi$ is regular at every root of $C$,
including the nonreal pair. At a segment one-point the value
is again $\dot x_i/U(x_i)$ by (2), this time using the
residue $-m_i\dot x_i$ of $\dot H/H$.

Integrate counterclockwise around all roots of $C$ and no
roots of $P,L$. For the moment any such contour $\Gamma$
with winding numbers one and zero will do. Then
$$
 \boxed{\quad
 (J^{-1}D^{-1})_{ij}=R_{ij}=
 \frac{U(x_i)U(x_j)}{2\pi i}
      \int_\Gamma\frac{A(z)}{(z-x_i)(z-x_j)}\,dz .
 \quad}                                                     \tag{4}
$$
In fact integrate $A(W/\Pi)/(z-x_i)$. The contribution of
$-w/(z-x_i)$ is $w(x_i)$ for $x_i$ outside, zero for $x_i$
inside, by summing the residues outside and at infinity.
For the right side of (3) divided by $z-x_i$ the contribution
is zero outside and its undivided value at $x_i$ inside.
These two cases recover $\dot x_i/U(x_i)$, proving
$\dot x=RDy$. This gives a left inverse and so proves
invertibility as well. The calculation also applies at
$i=j$.

One of the two inverse columns in L-STRUCTURED-BOX is now
explicit. For $a_i=\epsilon_{c_i,0}$ we have
$$
                          J^{-1}a=(U(x_i))_i .               \tag{5}
$$
For a verification vary $\ell$ at speed $-1$ and solve the
homogeneous total residual equation using $\dot x=J^{-1}a$.
Now $W=0$, still by interpolation, with $\dot P$ including
the leading change. The function $w$ in (3) is regular
everywhere finite and tends to one at infinity. Its values
give (5).

## Uniform integral estimates

Take the oriented boundary $\Gamma_s$ of $|1-f|<s$ for
$1/4\le s\le1/3$. These are regular contours. Indeed by
[the two-leaf coordinate](lem-turn-distortion.md#the-two-leaf-coordinate),
$f(c)=2k/27$ with $k=2x_0+3+r_0<6$. Thus the full
annulus of values stays a fixed distance from all
critical values and the three special values.
Moreover $c$ is uniformly bounded, $c\ge5$, and the
preimage of this annulus lies in a fixed disk, by
[the uniform chart at infinity](thm-controller-gap.md#a-disk-at-infinity).
The positive $U$ on the segment is bounded above and away
from zero, with bounded derivative.

Write $S=\{x_i\}_i\cup\{i\alpha,-i\alpha\}$. On this preimage
there is a univalent inverse branch on a fixed disk around
$f(z)$, since the disk misses all branch values. Its image
omits $S$ and infinity. Consequently
$$
                    1/|f'(z)|\ll\operatorname{dist}(z,S) .   \tag{6}
$$
For completeness, the disk estimate is the one-quarter theorem.
For an injective normalized $h(\zeta)=\zeta+a_2\zeta^2+\cdots$
on the unit disk, $1/\sqrt{h(1/w^2)}=w-a_2/(2w)+\cdots$
is injective outside the unit disk by oddness and injectivity
of $h$. For any such exterior map $w+\sum_{n\ge1}b_n w^{-n}$,
the area enclosed by its image of $|w|=r>1$ is
$\pi(r^2-\sum n|b_n|^2r^{-2n})$, by integrating
$\bar z\,dz/(2i)$. Letting $r$ decrease to one gives
$|a_2|\le2$. For an omitted finite value $a$ apply this
also to $h/(1-h/a)$ to obtain $|1/a|\le4$. Rescaling proves
(6).

Average the absolute integral in (4) over $s$. By local
change of variables, arclength times $ds$ becomes
$|f'(z)|$ times area in the source. By (3),(6), the resulting
bound for the unscaled integral is a constant times
$$
 \int_{|z|\le C_0}
   \frac{\operatorname{dist}(z,S)}
   {|z^2+T|^2\,|z-x_i|\,|z-x_j|}\,d\operatorname{area}(z).
                                                               \tag{7}
$$
Near either nonreal point this has only an inverse-distance
singularity, uniformly since $\alpha>3$. Off those disks
use $\operatorname{dist}(z,S)\le|z-x_j|$ and integrate the
remaining inverse distance. This gives $R_{ij}=O(1)$.

For a divided difference in $x_i,x_l$, first take out the
smooth factors $U$. Inside the integral the difference of
the simple fractions introduces just the extra denominator
$|z-x_l|$ in (7). It stays harmless near the nonreal pair.
Off those disks we must integrate
$1/(|z-x_i||z-x_l|)$. Each disk of radius $|x_i-x_l|/2$
costs $O(1)$, and on their complement use the sum of the
two inverse squares. This gives
$$
 \frac{|R_{ij}-R_{lj}|}{|x_i-x_l|}
        \ll 1+\log\frac2{|x_i-x_l|}.                         \tag{8}
$$
Alternatively cancel the factor $|z-x_i|$ in (7) with
the extra denominator present. The same proof replaces
$|x_i-x_l|$ on the right of (8) by the diameter of
$\{x_i,x_l,x_j\}$, cancelling the distance to the third
point. No separation estimate for complex conjugates
of the algebraic solution is involved.
