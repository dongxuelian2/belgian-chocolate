---
id: T-HEIGHT-JET-GAP
status: computer-assisted
statement: "Let two distinct m-leaf trees within m⁻³ of the best squared height have h exclusive splits each and r≤6 ordinary sign runs. At least one of the first r height data Y(0),…,Y^(r−1)(0) differs by Ω(h^((r+5)/6) m^(−(7r+5)/6)). If the first r−1 differences are sufficiently small on that scale, the last difference for the tree taking the leftmost run has sign (−1)^(r−1) and at least that order of magnitude. This holds for all sufficiently large m."
requires: [L-RUN-INVERSE, T-RUN-JETS, L-TURN-FLAGS, T-EVEN-EXTENSION, T-CONTROLLER-GAP, T-LOCAL-ORDER]
---

# A polynomial separation of the first few height derivatives

[Structure](main-structure.md) · [L-RUN-INVERSE](lem-run-inverse.md) · [T-RUN-JETS](thm-run-jets.md) · [L-TURN-FLAGS](lem-turn-flags.md) · [T-EVEN-EXTENSION](thm-even-extension.md) · [T-CONTROLLER-GAP](thm-controller-gap.md) · [T-LOCAL-ORDER](thm-local-order.md)

Take the two rows $P,Q$ of the statement, with $P$ taking
the leftmost run. They have the uniform mesh bounds by
T-LOCAL-ORDER and hence eventually contain every fixed
finite prefix, in particular the 3990 splits of
T-EVEN-EXTENSION. Apply L-RUN-INVERSE with the outputs
$g,b_0,\ldots,b_{r-2}$ from T-RUN-JETS.

## Uniformity in the size

For $s$ ordered columns of the first $s$ outputs, divide
each by its log height derivative. As proved in
[T-RUN-JETS](thm-run-jets.md#orientation-of-the-quotient-by-even-powers),
the resulting determinant is bounded below by a positive
multiple of the Vandermonde of these $s$ turns. We check
that the constant is absolute here. In (4) of that proof
the determinant from the polynomial numerators after
extracting the Vandermonde has modulus bounded below
by a constant times $|f''(c)|^{s-1}$. The diagonal of
the odd monomial calculation contributes the reciprocal
power, times uniformly positive coordinate derivatives.
All scalar parameters are in the ranges of L-TURN-FLAGS,
and the remaining Taylor determinant has a uniform lower
bound by the finitely many strict interval bounds there.
Indeed the term from the unchanged rows alone gives such
a bound at every choice of nonnegative parameters, with
the change of basis bounded. For the last assertion,
$F''(0)$ is bounded and $v$ and $1-v$ stay away from zero.
One can see this directly from
[the two-leaf inclusion](thm-controller-gap.md#a-disk-at-infinity):
$F''(0)$ is controlled by the second derivative of
$k_0(t-1)^2/(t+1)^3$ at 5 and $\Phi'(5)\ge1$.
Also $v=2k_0/27$, with $k_0$ bounded away from $27/2$
since the two-leaf nonreal point has $|x_0|<1$, $y_0\ge2$
in a compact set and cannot tend to the coalescence at 5.

Conversely the cofactors at any one column $j$ are bounded
above in absolute value by a constant times the Vandermonde
on the remaining turns. Use divided differences as in
T-RUN-JETS. The bounded derivative constants in that
argument are uniform here. In fact after division by
$f''(c)$, all the Taylor data needed in the implicit
midpoint formula are controlled by the first fourteen
coefficients of $\phi$ and the coordinate change in
L-TURN-FLAGS. The segment velocity is rational, with
$c$ separated uniformly from every lower turn.
The cofactor ratios now give (1) of L-RUN-INVERSE,
also when $s=1$.

## Returning to the height function

Put $D=h^{(r+5)/6}m^{-(7r+5)/6}$. By (2) of
L-RUN-INVERSE the listed outputs differ by at least
$c_0 D$ in maximum norm, with the signed alternative
there. The change from those outputs to the height data
and its inverse have bounded first derivatives in the
ranges needed here. In detail, $Y(0)=\exp(g)$ and
$Y'(0)=Y(0)/b_0$ with both factors bounded away from
zero. Each next entry is affine in the next $b_j$ by
[(3) of T-RUN-JETS](thm-run-jets.md#the-local-midpoint-of-a-fiber),
with smooth coefficients in the preceding outputs and
nonzero leading coefficient of sign $(-1)^{j+1}$.
The preceding coefficients lie in a fixed compact set,
and the multiplier is bounded away from zero by the
ranges for $\alpha,c$. Successive subtraction therefore
bounds each initial output difference by a constant times
the maximum of the corresponding height differences.

If all height differences through order $r-2$ have
modulus at most $c_1D$ with $c_1$ sufficiently small,
L-RUN-INVERSE gives $b_{r-2}(P)-b_{r-2}(Q)\ge c_0D$.
Its contribution to the last height difference dominates
the $O(c_1D)$ error from all lower outputs. For $r=2$
use the reciprocal formula directly. This proves the sign
and the stated quantitative conclusion. For example the
two-run scale is $h^{7/6}m^{-19/6}$ and the six-run scale
is $h^{11/6}m^{-47/6}$. These are bounds on a vector
of derivatives, allowing the zeroth entry alone to agree.
