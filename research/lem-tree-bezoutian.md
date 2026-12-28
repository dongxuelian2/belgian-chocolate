---
id: L-TREE-BEZOUTIAN
status: proved
statement: "At any ordered m-leaf solution the multiplicity-weighted logarithmic Jacobian DJ on all m+1 marks has positive index one plus the number of even-depth splits and negative index one plus the number of odd-depth splits, taking the root split at depth zero. Equations (2) and (3) give exact absolute determinants for the free, fixed-end and coefficient systems."
requires: [T-TREE, T-TREE-FACTORS, L-STRUCTURED-BOX, L-CONTOUR-INVERSE, T-LOG-INVERSE]
---

# Inertia from the depths of the splits

[Structure](main-structure.md) · [Fixed orders](main-fixed-order.md) · [T-TREE](thm-tree.md) · [T-TREE-FACTORS](thm-tree-factors.md) · [L-STRUCTURED-BOX](lem-structured-box.md) · [L-CONTOUR-INVERSE](lem-contour-inverse.md) · [T-LOG-INVERSE](thm-log-inverse.md)

Use the notation of L-CONTOUR-INVERSE, with $d=m+1\ge3$,
$P=e^\ell K$, $C=(t^2+T)H$, $L=P+C$, $f=P/L$.
In particular $D$ contains the multiplicities, $J$ varies all
$d$ ordered positions, $U_i=(T+x_i^2)/(c-x_i)$, and
$$
 B_i=A_{c_i+1}(x_i)=m_i U_i\Pi'(x_i),\quad
 \Pi=\prod_i(t-x_i),\qquad
 \Delta=\prod_{i<j}(x_i-x_j)>0 .
$$
The three entries $A$ are $P,C,-L$ in cyclic order.
Let $X$ evaluate polynomials in ascending powers of $t$ through
degree $d-1$ at the marks, and write $B$ for the diagonal of
the $B_i$.

## Congruence

Let $\mathcal B$ be the real symmetric coefficient matrix of
$$
         b(z,w)=\frac{C(z)L(w)-L(z)C(w)}{z-w}
$$
in the same powers of the two variables. Then
$$
             X\mathcal B X^t=B J D^{-1} B.                   \tag{1}
$$
Indeed for distinct marks the evaluated entry is
$-B_i B_j\epsilon_{c_i,c_j}/(x_i-x_j)$, as follows by
substitution of the three possible pairs $(C,L)/B_i$,
namely $(1,1),(0,-1),(-1,0)$.
On the diagonal the expression is $C'L-L'C$ at $x_i$.
The log ratio of the two nonvanishing polynomials has
$t$ derivative $J_{ii}$ there. For colors $0,1,2$ the
numerator $C'L-L'C$ is respectively $C'L-L'C$,
$L'P-P'L$, $P'C-C'P$ by $L=P+C$. Thus this entry
equals $B_i^2 J_{ii}$. It vanishes for $m_i>1$, which
justifies the diagonal division by $m_i$ in (1).

Both $DJ$ and $\mathcal B$ therefore have the same inertia.
Evaluate the Hermitian form of $\mathcal B$ at the $d$
points $z_j$ with $f(z_j)=1-i$. They are distinct and
nonreal since all critical values are real, and no two
are conjugates. This invertible evaluation gives
$$
       b(z_j,\bar z_k)=
       \frac{2i L(z_j)\overline{L(z_k)}}{z_j-\bar z_k}.
$$
On the upper points the matrix is positive definite by
the integral of the independent exponentials
$e^{is z_j}$ against their conjugates for $0<s<\infty$.
On the lower points it is negative definite by reflection.
The two dimensions add to $d$, proving the inertia claim
in terms of the half-planes.

In the [triangle construction](thm-tree.md#the-two-central-triangles)
the preimages of $1-i$ in the upper source half-plane
correspond by conjugation to the triangles over the upper
value half-plane in the lower source half-plane. There
is the upper central triangle, then the root split and
all other splits at even depth. Each crossing of a side
changes the half-plane of values. The radial slit lies
over real values and leaves the count unchanged.
The lower preimages correspond to the lower central
triangle and the odd-depth splits. This gives the asserted
indices and in particular the sign of $\det J$.

## Three determinants

Let $\mathcal R=|\operatorname{Res}(C,L)|$, the absolute
product of $L$ at all roots of the monic $C$, with
multiplicities. We have $|\det\mathcal B|=\mathcal R$.
For simple roots of $C$ use evaluation on both sides,
now without conjugation, to get the diagonal
$C'(z_j)L(z_j)$. The product of the derivatives cancels
the squared Vandermonde up to sign. Continuity in the
coefficients gives the general identity. Taking determinants
in (1) and using $\prod_i|B_i|=\Delta^2\prod_i(m_i U_i)$ gives
$$
 |\det J|=\frac{\mathcal R}{\Delta^2\prod_i(m_i U_i^2)} .
                                                               \tag{2}
$$
For $J_*$ use the interior positions and $\ell,T$ with
the ends fixed, in that order. For $M$ use the same columns
but take the coefficients of $P+C-L$ through degree $d-1$
as the residual. Then
$$
 |\det J_*|=\frac{U_1+U_d}{2T}|\det J|,\qquad
 |\det M|=\frac{(U_1+U_d)\mathcal R}
                    {2T\Delta\prod_i U_i}.                  \tag{3}
$$
In fact the last two columns of $J^{-1}J_*$ are
$U$ and $-(x+U)/(2T)$ by T-LOG-INVERSE. The other columns
are the interior coordinate vectors. This gives the first
formula. For the second use
$$
                           XM=B J_*.                         \tag{4}
$$
The log residual times $B_i$ differentiates the polynomial
sum at the $i$th mark. Its evaluation point contributes
nothing because the sum vanishes identically at the solution.
This also explains why no simple-root assumption is necessary
for the coefficient comparison.
