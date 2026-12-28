---
id: L-MOVING-ARMS
status: proved
statement: "On a row with the two mesh bounds at √m, at a rational vertex in [1/8,7/8] with small z=q/√m, let a(x),d(x) be the gain from advancing its right terminal neighbor one step and the cost of retreating one step, in Y(x)². Both are comparable to m⁻² and d/a≤1+Cz^(4/3) uniformly in −1<x<1. For two such vertices at distance at least 1/4, the derivative in x of log(a_right/a_left) is bounded above and below by positive constants."
requires: [L-PINNED-ARMS, L-PRICE-SPLICE, T-TWO-SPLIT-SIZE, T-CENTER-UNIFORM, T-GLOBAL-CROSSING, L-CENTER-KERNEL, L-TURN-DISTORTION, L-PROJECTION-MOTION, L-GROUP-OPENINGS, T-ONE-CROSSING]
---

# The gain of a terminal step as the center moves

[Structure](main-structure.md) · [L-PINNED-ARMS](lem-pinned-arms.md) · [L-PRICE-SPLICE](lem-price-splice.md) · [T-TWO-SPLIT-SIZE](thm-two-split-size.md) · [T-CENTER-UNIFORM](thm-center-uniform.md) · [T-GLOBAL-CROSSING](thm-global-crossing.md)

[L-CENTER-KERNEL](lem-center-kernel.md) · [L-TURN-DISTORTION](lem-turn-distortion.md) · [L-PROJECTION-MOTION](lem-projection-motion.md) · [L-GROUP-OPENINGS](lem-group-openings.md) · [T-ONE-CROSSING](thm-one-crossing.md)

Use $G_P(x)=Y_P(x)^2$ with the same cuts and fixed marking
conventions for every $-1<x<1$. All constants below can depend
on the two fixed mesh bounds, and $m$ is large.
Use the [early stops](lem-pinned-arms.md#one-local-comparison).
For a reduced vertex $v$ in the stated interval, with
$z=q/\sqrt m$ sufficiently small, both changes are available
and independent at different vertices. Write $e$ for the
next split, $f$ for the last, so
$$
 a_v(x)=G_{P+e}(x)-G_P(x),\qquad
 d_v(x)=G_P(x)-G_{P-f}(x).
$$
Their parent lengths are $\asymp m^{-1} z^{-2/3}\ll m^{-2/3}$
and the weights are $\asymp m^{-2}$. All intermediate
full rows obey the two bounds with adjusted constants.
Thus both gains are $\asymp m^{-2}$ uniformly by
[the full gain bounds](thm-two-split-size.md#integrating-the-derivative)
and T-CENTER-UNIFORM.

## Logarithmic derivatives of the individual openings

At a free opening with lower turn $k$, use $u$ for its
increasing cut parameter independent of $x$, $y=Y(x)$,
$g=\log y$, $c$ for the radial turn and $D=f'''(c)/(2f''(c))$
for the jet of the current rational map, here denoted by $f$.
Write $Y_x=H(x,y,c)$ as in
[T-GLOBAL-CROSSING](thm-global-crossing.md#a-ratio-of-two-marginal-gains).
Then
$$
  \partial_x\log G_u
      =\frac{H}{y}+H_y+\frac{H_c}{y}c_g
      =:L(x,y,c,D,k).                                      \tag{1}
$$
Indeed $c_g$ uses $g$ as time in this opening with
$x$ fixed. Formula (3) of
[L-CENTER-KERNEL](lem-center-kernel.md#differentiating-at-a-lower-turn)
shows that the right hand side and its first partial
derivatives are bounded on the indicated ranges, including
$-1\le k\le1$. In particular there is no lower-turn
denominator tending to zero.

At fixed $x$ the three parameters $y,c,D$ change by
$O(m^{-2})$ during either full step. The first two
claims follow from the gain bounds and the same formula
for $c_g$. Here are details for the third. By the
[two-leaf inclusion](lem-turn-distortion.md#the-two-leaf-coordinate)
and [its integral representation](lem-projection-motion.md#representing-the-displacement),
$$
       f(\Phi(t))=k_0(t-1)^2/(t+1)^3,\quad c=\Phi(5),
 \qquad \Phi(t)=t+\int_{[-1,1]}\frac{t^2-1}{t-b}\,d\nu(b).
$$
The measure is positive, $\Phi'(5)\ge1$ and $1<k_0<27/2$.
Taking imaginary parts at the two-leaf point of height
at least 2 gives $1+\|\nu\|\le y/2$, uniformly bounded.
It follows by differentiation at 5 that $|f''(c)|$
is bounded below and all jets used here through order
five are bounded. In the identity $f_g=-V f'$ the
[single-opening velocity](lem-center-kernel.md#differentiating-at-a-lower-turn)
has just a simple pole at $c$ there, with uniformly bounded
Laurent coefficients through order three. The pole cancels.
Thus the partial derivatives in $g$ of $f''$ and $f'''$
at $c$ are bounded, and so are the total derivatives by
the bound on $c_g$. This gives the claim for $D$. These
comparisons pass through step ends by the exterior continuity
of [L-GROUP-OPENINGS](lem-group-openings.md#the-closed-box).
At a fixed moved center its proof is unchanged, with
$f(x+iy)=1$ specifying the leading coefficient and
the ray probabilities of T-ONE-CROSSING specifying the
marking.

## Localizing two consecutive turns

The turns of the preceding and following steps at $v$,
at any two partial stages and the same $x$, differ by
$O(m^{-2/3})$. We verify this without a bound on the
velocity of a cut tip at its own collapse.

Choose a common marked vertex to the left of $v$ at
distance between $B m^{-2/3}$ and $2B m^{-2/3}$, with
a sufficiently large fixed $B$. Such a vertex exists
by the mesh bound on leaf lengths. Its segment position
$t$ satisfies
$$
                         |t-k|\asymp_B m^{-2/3}               \tag{2}
$$
in either step. At $x=0$ use the harmonic measure argument
of [T-TWO-SPLIT-SIZE](thm-two-split-size.md#two-positions-on-the-segment).
For the upper bound the intervening bottom, including
cut banks, is in a physical neighborhood of this order.
For the lower bound take a patch over the middle third,
at height a small fixed multiple of $B m^{-2/3}$. The
smooth Green function is $\gg Bm^{-2/3}$ there and the
relative shielding error for the closed base is at most
$C m^{-2/3}/(B m^{-2/3})$, since the largest leaf is
$O(m^{-2/3})$. Choose $B$ to make this less than $1/2$.
The disk and diameter exit argument there now gives
harmonic mass $\gg Bm^{-2/3}$ strictly between the mark
and the turn. The same patch works under opening since
the new pieces are over the short interval at $v$.
This is the large-distance argument with the constant
in the shielding estimate fixed directly. To pass to
all $x$ use the uniformly Lipschitz center velocity of
[T-CENTER-UNIFORM](thm-center-uniform.md#termwise-comparison)
for both $t$ and $k$.

At fixed $x$ the marked vertex moves with the single-opening
velocity, of magnitude $O(1+|t-k|^{-1})$ per unit $g$.
By (2) its total travel through the two steps is $O(m^{-4/3})$,
using continuity at the joint row. This proves the claimed
turn comparison. For steps at vertices separated by at least
$1/4$, at a common state the turns are separated by a fixed
positive amount, by the same patch argument at fixed interior
scale and the center velocity.

## Integrating over a full step

The logarithmic derivative of the full gain is the average
of (1) weighted by $G_u\,du$. Differentiation under this
integral is justified by the bounded logarithmic derivative,
which compares the integrand in a neighborhood of any $x$
to an integrable multiple of its value there. By the two
comparisons above,
$$
              \left|\partial_x\log(d_v/a_v)\right|
                                      \ll m^{-2/3}.          \tag{3}
$$
At zero, (6) in
[L-PRICE-SPLICE](lem-price-splice.md#distributing-the-remaining-integer-error)
gives $d_v(0)-a_v(0)\ll m^{-2} z^{4/3}$. That second
difference estimate uses only the mesh bounds, with
$R=\sqrt m$. Since $m^{-2/3}\le z^{4/3}$, (3) proves
the stated upper bound on $d_v/a_v$.

Finally take one upcoming step each at a left and right
vertex separated by at least $1/4$. At any two stages
consider the state where both are in progress. Relative
to their states as separate openings, $y,c,D$ change by
$O(m^{-2})$ by the single-step estimates, since the
other step's gain is bracketed by its full endpoint
gains on the two bases by T-CENTER-UNIFORM.
Each existing turn also moves by $O(m^{-2})$ under the
other opening by the velocity with separated poles.
At the common state the right minus left difference
of (1) is bounded above and below by positive constants
by (1) of T-GLOBAL-CROSSING. The factors $2y$ for the
squared height cancel in the ratio there. The same
bounds hold with adjusted constants for the two separate
states. Averaging over their stages gives
$$
                  \partial_x\log(a_{\rm right}/a_{\rm left})
                           \asymp 1 ,
$$
as required.
