---
id: L-TURN-FLAGS
status: computer-assisted
statement: "At each balanced refinement, including partial attachments, of the 3990-split prefix of T-EVEN-EXTENSION, the Taylor matrix in (2) has strictly positive determinant for 2≤k≤6 and every choice of k nonnegative parameters. The parameters need not be separated."
requires: [T-EVEN-EXTENSION, L-GROUP-OPENINGS, L-INTEGER-BOX, L-STRUCTURED-BOX, T-TREE-FACTORS, L-HIGH-SPLIT, L-SPLIT-PRICE, T-SPLIT-INTERACTION]
---

# Taylor determinants at the exterior turn

[Structure](main-structure.md) · [T-EVEN-EXTENSION](thm-even-extension.md) · [L-GROUP-OPENINGS](lem-group-openings.md) · [L-INTEGER-BOX](lem-integer-box.md) · [L-STRUCTURED-BOX](lem-structured-box.md) · [T-TREE-FACTORS](thm-tree-factors.md)

[L-HIGH-SPLIT](lem-high-split.md) · [L-SPLIT-PRICE](lem-split-price.md) · [T-SPLIT-INTERACTION](thm-split-interaction.md) · [Verification](../scripts/check_turn_flags.py)

Start at the prefix $P_{3990}$ from T-EVEN-EXTENSION. Allow
any finite refinement, including the intermediate states of
[L-GROUP-OPENINGS](lem-group-openings.md). Write $f$ for its
map, $T=\alpha^2$, $c>1$ for its radial turn and $v=f(c)$.
Use a coordinate $u$ local to this proof, normalized by
$$
 r=\frac{2}{c-1},\qquad
 u=r\,\frac{t-c}{t+1},\qquad
 Z=\frac{1+i\alpha}{r(c-i\alpha)},\qquad F(u)=f(t).
$$
The four fixed or prescribed marks $\infty,1,\pm i\alpha$ have
images $r,-1,-1/Z,-1/\bar Z$. Define
$$
 \begin{aligned}
 P(u)&=(1-u/r)(1+u)(1+Zu)(1+\bar Zu),\\
 \phi(u)&=\frac{2(F(u)-v)}{F''(0)},\qquad
 C(u)=\frac{F''(0)u}{P(u)F'(u)},\\
 U(u)&=\frac{F(u)}v,\qquad V(u)=\frac{1-F(u)}{1-v}.
 \end{aligned}                                               \tag{1}
$$
Thus $\phi=u^2+O(u^3)$ and $C(0)=U(0)=V(0)=1$.

For $2\le k\le6$ put $m=k-1$. For **all** $\lambda_i\ge0$
put $D(u)=\prod_{i=1}^k(1+\lambda_i u)$. We claim
$$
 \det\left([u^{m+i}]D(u)C(u)\phi(u)^j\right)_{0\le i,j<m}>0.    \tag{2}
$$
The range of $k$ is important. The proof does not presume
a sign for larger determinants.

## The minors to check

First take rows $0,\ldots,2m-1$ of the Taylor columns
$C,C\phi,\ldots,C\phi^{m-1}$. A maximal minor on ordered
rows $i_0<\cdots<i_{m-1}$ vanishes if $i_j<2j$ for any $j$,
by the orders of the columns. We check that every other such
minor is positive. Multiplication by $1+\lambda_i u$ acts on
these rows by a lower bidiagonal matrix with diagonal 1 and
subdiagonal $\lambda_i$. Its minors are nonnegative, since
any contributing permutation preserves order. By Cauchy–Binet
the minors remain nonnegative, and a positive minor stays
positive by the term with the same rows. Rows $m$ through
$2m-1$ satisfy $i_j\ge2j$, proving (2).

For numerical conditioning use the first $m$ columns of
$$
             C,\quad CU,\quad CUV,\quad CUV\phi,\quad CUV\phi^2 .
                                                               \tag{3}
$$
In fact $U=1+a\phi$ and $V=1+b\phi$ with
$a=F''(0)/(2v)<0$ and $b=-F''(0)/(2(1-v))>0$. Thus the
change of basis is triangular with first diagonal entry 1,
then $a$, then $ab$ throughout. The required sign for (3)
is $(-1)^{k-2}$. This basis cancels the closest poles
in the later columns.

## Length of every refinement path

Use $\tau=\log(\alpha/\alpha(P_{3990}))$ as increasing
parameter. To reach a given partial state, first make the
completed attachments, then open the partial ones in turn,
leaving the earlier cuts fixed. Completing every cut can
only increase height.

The [program](../scripts/check_turn_flags.py) certifies
$0\le\tau<9/5000$. It reconstructs the same 8054 splits as
in T-EVEN-EXTENSION and checks the two trees at 3990 and
8054 directly by the structured inverse test. The larger
tree has balanced measure above $0.446$. Further refine
each leaf of denominator pair $q,r'$ as long as
$q r'(q+r')^2<360000^2$. Add the 332979 upper charges from
[L-HIGH-SPLIT](lem-high-split.md) to that measure and
add $4\sum (qr')^{-2}$ over the final leaves. This last
term bounds every further gain since the bound
$8/(qr'(q+r')^2)$ of [L-SPLIT-PRICE](lem-split-price.md)
equals four times the drop of the sum of squared lengths.
Comparison to the common refinement gives $s<0.449142$
for every tree. Conversion by $\alpha=\tan(\pi s)$ gives
the stated length bound.

## Motion of the Taylor columns

Use subscripts on series for coefficients, dot for the
derivative in $\tau$ at fixed $u$, and $d=3\phi_3/2$.
On an open attachment let $l\in(-1,1)$ be the moving
segment turn. Define
$$
 \begin{aligned}
 K&=\frac{(1+l)(c-1)}{2(c-l)},&
 A&=\frac{-4l(c^2+T)}{(c^2-1)(1+T)(c-l)},\\
 H&=-\frac{(c^2-1)c(T+l^2)}{(1+T)(c-l)^3},&
 \Lambda&=1+(1-K)\left(\frac1{1+Kr}+2\Re\frac Z{Z-K}\right).
 \end{aligned}
$$
Write $W=-\dot F/F'$ and $\mathcal D=\partial_\tau+W\partial_u$.
Then
$$
 \begin{aligned}
 W&=(1+u)\left(\frac A u-A(1+d)+\frac{Hu}{1+Ku}\right),\\
 \dot c&=\frac{c(c^2-1)(T+l^2)}{(1+T)(c-l)^2}
   +\frac{A(c^2-1)^2}4\left(\frac{2c}{c^2-1}
                              +\frac{rd-3}{c+1}\right),\\
 \dot T&=2T.                                                 \tag{4}
 \end{aligned}
$$
Indeed transform the velocity $W_t$ of L-GROUP-OPENINGS
by $W=u_t W_t+u_c\dot c$, with the subscript on $W_t$
indicating the original coordinate. The transformed
residues at $0,-1/K$ are $A,(1-K)H/K^3$ since each
residue is multiplied by the squared coordinate derivative.
There are no further poles, growth is at most linear and
$W(-1)=0$. Its constant Laurent coefficient is $-Ad$ from
$\dot F'(0)=0$. In the old coordinate the constant term
plus the residue times $f'''(c)/(2f''(c))=(rd-3)/(c+1)$
gives $\dot c$. These identities give (4).

For $Y=C,CU,CUV$ put $B=\mathcal D\log Y$. All three
satisfy
$$
 \begin{aligned}
 \dot\phi&=2A-\kappa\phi-W\phi',\qquad
           \kappa=-[u^2]W\phi',\\
 \dot Y&=BY-WY',\\
 B_{-1}&=A Y_1,\qquad B_0=2A Y_2+(-Ad-A Y_1)Y_1,\\
 B_j&=H(-K)^{j-1}\big((j+2)(1-K)-\Lambda\big)
                                      \quad(j\ge1).           \tag{5}
 \end{aligned}
$$
For the first line use $\mathcal D F=0$ and
$\dot v=-AF''(0)$. For the other lines $B$ differs from
$W/u+W'-\mathcal D\log P$ by a constant in $u$ since
$\mathcal D\log F'=-W'$. The double pole cancels.
The two lowest coefficients are forced by $\dot Y$ regular
with zero constant term. Each root $e$ of $P$ moves by $W(e)$,
so its factor contributes
$(W(u)-W(e))/(u-e)-W(e)/e$ to $\mathcal D\log P$.
For $j\ge1$ its coefficient is
$H(1-K)(-K)^{j-1}/(1+Ke)$. Summing gives (5).
Endpoint limits $K=0,1$ are harmless in the final formulas.

## An a priori bound on the uncomputed coefficients

Impose temporary closed bounds
$$
 9.6\le c\le9.8,\quad 38\le T\le39,\quad
 2\le\phi_3\le3,\quad 1\le\phi_4\le4,\quad
 1\le Y_1\le3,\quad |Y_2|\le15 .                            \tag{6}
$$
The program checks them strictly at the start. Until their
first exit, every series $\phi,Y$ satisfies
$$
     |[u^j]\text{series}|<10^{10}(5e^{16\tau})^j
                              \le10^{10}6^j .                \tag{7}
$$

To verify the initial bound, write $x_i$ for the segment marks,
$n_i$ for their multiplicities and
$z_i=(1+x_i)/(r(c-x_i))\in[0,1]$. With indicators for the
colors of T-TREE-FACTORS put
$$
 a_i=n_i({\bf1}_K-{\bf1}_L),\quad b_i=n_i({\bf1}_H-{\bf1}_L),
       \quad e_i=n_i-1-2n_i{\bf1}_L .
$$
By the simple zero at infinity, the prescribed one-points
and the critical count,
$$
 \begin{aligned}
 U&=(1-u/r)\prod_i(1+z_i u)^{a_i},\\
 V&=(1+Zu)(1+\bar Zu)\prod_i(1+z_i u)^{b_i},\\
 F'(u)/(u F''(0))&=\prod_i(1+z_i u)^{e_i}.
 \end{aligned}
$$
The program uses $c=\sum_i x_i(1+n_i(2{\bf1}_K-1))$
from comparing the second coefficients of $f'/f$, as in
[the radial turn formula](lem-tip-span.md#fixed-numerical-bounds).
It checks that each of the three moment sums of order
$j=1,\ldots,20$, for example $\sum_i e_i z_i^j$, is of
absolute value less than 20. Higher sums have modulus
below 20000 by the multiplicity sums. Thus the log of each
product on $|u|\le1/5$, starting at zero, has modulus at most
$20\sum_{j\ge1}5^{-j}/j+20000\sum_{j>20}5^{-j}<5$.
The remaining factors have $1/r\le4.4$ and $|Z|<3$.
Consequently all four series have modulus below $10^{10}$
there, using (1) and integrating $F'/F''(0)$ for $\phi$.
Cauchy's bound gives (7) at the start.

For propagation put $b_*=5e^{16\tau}\le6$. Under (6)
we have $|A|<0.02, |H|<1.6, |\Lambda|\le4$, using $\Re Z<0$.
Hence $|W_0|\le0.09$, $|W_1|\le1.71$ and $|W_i|\le1.6$
for $i\ge2$. Formula (5) gives
$|\kappa|\le5$, $|B_{-1}|\le0.06$, $|B_0|\le1.1$ and
$|B_i|\le1.6(i+6)$ for $i\ge1$. While the bound (7)
holds weakly, the absolute coefficient of degree $j\ge3$
of $W Y'$ or $W\phi'$, divided by $10^{10} b_*^j$, is at
most
$$
 0.72(j+2)+0.54(j+1)+1.71j+1.6j/(b_*-1)\le3.37j+2 .
$$
The corresponding contribution of $B Y$ is at most
$0.36+1.1+1.6\sum_{i\ge1}(i+6)5^{-i}<5$. Thus the scaled
derivative is bounded by $3.37j+7<16j$. Degrees below
three already satisfy (7) by (6) and normalization.

For any given finite sequence of steps only finitely
many indices can approach the barrier. On $|u|\le0.21$
all the series are regular, since the segment and lower
turns have $u\le-1$, the critical point at zero is simple
and the other zeros of $P$ are outside. They are bounded
there uniformly along the given compact path by the exterior
continuity in L-GROUP-OPENINGS. Cauchy's bound there grows
more slowly than $5^j$. The strict derivative inequality
therefore rules out a first contact, also at step ends
by integration and continuity.

## Finite interval verification

The [script](../scripts/check_turn_flags.py) uses 110-bit
Arb intervals. It computes the first 52 coefficients at the
prefix by the three products above. Start with (6),(7) for
the whole path up to the first possible exit. Enclose (4),(5)
by dividing $[-1,1]$ for $l$ into two equal parts while the
requested order is at least 22, then 128 equal parts.
Only the derivative ranges are taken over the union.
Each iteration drops two orders, adds the product of
$[0,9/5000]$ and the derivative bounds to the initial
coefficients, and intersects with the preceding enclosure.
Every step encloses all times, since the integrated
coefficient changes are bounded by time times these same
derivative intervals. At order 14 the enclosures are strictly
inside (6), ruling out a first exit. For the determinant
checks the final derivative bounds are integrated from zero
using each of four equal time subintervals for the elapsed
time.

For each interval the program checks the $2+5+14+42+132$
potentially nonzero minors of (3). For an interval matrix
$M$ it tests the midpoint determinant sign and encloses
$E=|M_{\rm mid}^{-1}M-I|$ entrywise. Some power at most
12 of the nonnegative upper matrix has maximum row sum
below one. Thus all matrices on the line from the midpoint
to any member are nonsingular and have the tested sign.
All 780 checks pass. This proves (2) for arbitrary refinements.
