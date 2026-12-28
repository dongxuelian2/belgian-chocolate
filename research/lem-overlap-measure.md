---
id: L-OVERLAP-MEASURE
status: proved
statement: "In the half-plane chart of the intersection of two tree domains the two inclusions have representations (1). The difference after division by z²−1 is a Cauchy transform, with one sign on each changed leaf and at most one additional sign interval on the radial banks. A common height gives a conjugate pair of zeros. Formula (3) controls the variation of each measure."
requires: [D-BALANCE, T-TREE, L-TREE-GERMS]
---

# A signed measure on the boundary of the intersection

[Structure](main-structure.md) · [D-BALANCE](def-balance.md) · [T-TREE](thm-tree.md) · [L-TREE-GERMS](lem-tree-germs.md)

Use the domains of D-BALANCE with the marked charts of
[T-TREE](thm-tree.md#from-a-tree-to-a-rational-map) into the
lower half-plane $\mathbb H_-$. The tip need not be balanced.
In each chart $\infty,-1,1$ correspond to the same three
boundary labels, and the disk center has coordinate $z_*$ in
the open half-plane. Let $f$ denote the rational value map in
these coordinates, with one radial turn $c>1$.

## One inclusion

For two nested such domains use the map $\Phi$ from the
smaller chart to the larger induced by inclusion. Thus $\Phi$
maps $\mathbb H_-$ to itself and sends the three markings to
themselves. Write $f_0,f_1$ for the respective value maps.
In the common region the value chart is the same by reflection
in T-TREE, so $f_1(\Phi(z))=f_0(z)$.

On the real axis $\operatorname{Im}\Phi\le0$. It is strictly
negative just on the open arcs that became interior in the
larger domain. These are the parent arcs of the changed
leaves in $(-1,1)$, and, if the slit is shorter in the
larger domain, one interval $(a,b)$ with $1<a<c<b<\infty$.
This interval follows the two banks of the removed part
through the old tip. At $a,b$ both images equal the new
turn. All these assertions refer to the separate boundary
copies on the banks. They follow from the Jordan boundary
description after opening the slit. In particular $\Phi$
is continuous at every finite real point.

Put $d\mu(u)=-\operatorname{Im}\Phi(u)\,du/\pi$. With
$a_\infty>0$ and $b_\infty$ real one has
$$
 \begin{aligned}
 \Phi(z)&=a_\infty z+b_\infty+
                          \int\frac{d\mu(u)}{u-z},\\
 \frac{\Phi(z)-z}{z^2-1}
       &=\int\frac{d\mu(u)}{(u^2-1)(u-z)}.                 \tag{1}
 \end{aligned}
$$
For the first formula, the map extends by reflection at
infinity since the domains coincide there on the marked
boundary neighborhood. In local coordinates the map and
its inverse extend, giving a simple pole with positive
leading coefficient. Subtract the linear part and use the
half-plane Poisson formula for the bounded imaginary part.
The real additive constant is fixed at infinity.
The integrals at $1,-1$ converge absolutely. Near either
endpoint take a limit on the adjacent exterior ray, where
the integrand from the neighboring part of the support has
constant sign, and use monotone convergence there. The
continuous boundary values are finite. Now subtract the
affine interpolant at $-1,1$ to obtain the second formula.
In particular
$$
 a_\infty=1+\int \frac{d\mu(u)}{u^2-1},\qquad
 \Phi'(x)\ge a_\infty
      \quad\text{off the closed support on the real line}.  \tag{2}
$$

Suppose the smaller center coordinate $z_*$ stays in a compact
part of $\mathbb H_-$ and any added radial interval lies in
a fixed compact subset of $(1,\infty)$. Then
$$
        \int \frac{d\mu(u)}{|u^2-1|}
                         \ll |\Phi(z_*)-z_*| .               \tag{3}
$$
Indeed choose $u_0$ strictly between 1 and the lower bound
for the radial interval. Take the real linear combination of
real and imaginary parts sending $(u-z_*)^{-1}$ to
$(u-u_0)/|u-z_*|^2$. Its coefficients are bounded and the
result on the support has modulus bounded below and the
sign of $u^2-1$. Use (1).

## Two domains

For trees $P,Q$ with tips $h_P,h_Q$, put $I=P\cap Q$
in split sets. Their domain intersection is exactly
$\Omega(I,\min(h_P,h_Q))$ by the radial graphs.
Take this smaller chart and call its two inclusions
$\Phi_P,\Phi_Q$. Every changed leaf of $I$ gains triangles
in only one of the two domains. In
$$
 H(z)=\frac{\Phi_P(z)-\Phi_Q(z)}{z^2-1}
     =\int\frac{d\nu(u)}{u-z},\qquad
 d\nu=\frac{d\mu_P-d\mu_Q}{u^2-1},                          \tag{4}
$$
the density on that leaf has strict sign $-\epsilon_j$,
where $\epsilon_j=+1$ for a change in $P$ and $-1$ for
a change in $Q$. It is zero off the changes except for
the possible radial interval, where only the inclusion
into the shorter slit contributes. We use (4) also in
the upper half-plane by analytic reflection. At a common
interior vertex $v$ of the smaller chart the integral
converges absolutely even when the density is nonzero on
both neighboring intervals. Indeed each inclusion there
is either regular or has a positive power modulus of
continuity by factoring the local powers in
$f_1(\Phi)=f_0$. The same argument applies at the ends
of the radial interval.

For balanced trees at equal height both inclusions send
$z_*$ to $-i\alpha$. Thus $H$ vanishes at $z_*,\bar z_*$.
Any further nonreal zero on this same inverse branch also
gives a coincidence of rational values. Reversing this
implication for rational coincidences needs a separate
argument since each value typically has many sheets.
