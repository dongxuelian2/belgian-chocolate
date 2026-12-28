---
id: L-INVERSE-PHASE
status: proved
statement: "For q→∞, 1≪τ→∞ with τ≤q^B for fixed B, the pairs (ā/q, Θ(τF(a/q)) mod 1) over reduced numerators are uniformly distributed up to o(q) in counts, with F=(π²w/24)^(1/3). For primes q and τ≍q^(1721/585), in a fixed interval of inverse residues every strip of width q^(−1/30) about a prescribed line of bounded slope contains Ω(q^(1−1/30)) points, with a uniform bound in the intercept."
requires: [L-ARM-RATIOS, L-RESPONSE, T-PERIODIC-WALL, L-RATIO-PRODUCT, L-CURVED-CLOCKS]
---

# Terminal phases and the inverse of the numerator

[Structure](main-structure.md) · [L-ARM-RATIOS](lem-arm-ratios.md) · [L-RESPONSE](lem-boundary-response.md) · [T-PERIODIC-WALL](thm-periodic-wall.md) · [L-RATIO-PRODUCT](lem-ratio-product.md) · [L-CURVED-CLOCKS](lem-curved-clocks.md) · [Weil bound](../docs/REFERENCES.md#additive-characters-of-rational-functions)

Put $e(x)=\exp(2\pi i x)$,
$F=(\pi^2w/24)^{1/3}$, $Z(x)=\Theta(\tau F(x))$ with
$\Theta$ of T-PERIODIC-WALL. For each $1\le a<q$ coprime
to $q$ let $\bar a$ denote the inverse in $[1,q)$.
For any fixed region $U$ in the unit square with boundary
of area zero, we will prove
$$
 \#\{a:(\bar a/q,\{Z(a/q)\})\in U\}
                    =\varphi(q)|U|+o(q).                    \tag{1}
$$
This assertion uses $q\to\infty$, $\tau\to\infty$,
$\tau\le q^B$, and has absolute error relative to $q$,
even when $\varphi(q)/q$ is small. Here braces mean
fractional part. We also prove the thin strip assertion
(5) below with no restriction on its intercept.

The function $F$ is positive and analytic in the interior
by L-RESPONSE. No positive order derivative vanishes
identically, by [nonalgebraicity](lem-arm-ratios.md#the-density-is-not-an-algebraic-function).
On any fixed compact interior interval, in every fixed
derivative norm,
$$
                      Z=\tau F+O(\tau^{1/4}).
$$

## A difference estimate

We use the following elementary form of differencing.
Take $|u_j|\le1$ supported in an interval of length $O(q)$
and write $S(u)=q^{-1}\sum u_j$,
$\Delta_h u_j=u_{j+h}\overline{u_j}$.
For fixed $r$ and $1\le H_i\le q$,
$$
 |S(u)|\ll_r \sum_{i=1}^r H_i^{-1/2^i}
     +\left(\mathbb E_{1\le h_i\le H_i}
             |S(\Delta_{h_r}\cdots\Delta_{h_1}u)|\right)^{1/2^r}.       \tag{2}
$$
Indeed replace $u$ by the average of its first $H_1$
translates, sum and use Cauchy–Schwarz over the support.
The diagonal costs $O(1/H_1)$ in the square. The other
terms are bounded by a constant times the average absolute
correlation. Iteration and concavity of the roots give (2).

## Fixed frequencies at every denominator

Use frequencies $k,b\in\mathbb Z$, not both zero, in
$$
               u_a=e(k Z(a/q)+b\bar a/q)
$$
on reduced residues and zero elsewhere. It suffices to
prove $S(u)=o(1)$, since continuous periodic approximations
to the indicator from above and below can be approximated
uniformly by trigonometric polynomials. One may use the
squared geometric sums of L-CURVED-CLOCKS as approximate
identities after normalizing their integrals. Boundary
neighborhoods have arbitrarily small area.
It suffices to work in an arbitrary closed interval
inside $(0,1)$, discarding arbitrarily short end intervals.

First suppose $b\ne0$. Fix an integer $r>B$.
Use equal shift bounds $H$ in (2), first fixed.
For each tuple of shifts the $r$th additive difference
of $Z$ is $O_H(q^{-r}\tau)=o(1)$ on the overlap.
To avoid an incomplete sum here, start on
$[\epsilon,1-\epsilon]$, then fill back the missing ends
in the last difference, at cost $O(\epsilon+ rH/q)$.
The complete sum is over those $x$ modulo $q$ where
every $x+s$ is a unit, with phase $P(x)/q$ for the
rational function
$$
 P(x)=b\sum_{S\subseteq\{1,\ldots,r\}}
          (-1)^{r-|S|}\left(x+\sum_{i\in S}h_i\right)^{-1}.
$$
The pole at zero is simple, since all shifts are strictly
positive. We claim this complete sum is $o(q)$.

Indeed it factors by the Chinese remainder theorem,
allowing the numerator at each prime power to be multiplied
by a unit. After normalization every factor has modulus
at most one. On a prime tending to infinity the bound is
$O_r(q_0^{-1/2})$ for prime modulus $q_0$, by
[Polymath, Lemma 4.2](../docs/REFERENCES.md#additive-characters-of-rational-functions).
The same bound will be used for $P$ plus a linear function.
A simple pole precludes the exceptional form $g^{q_0}-g+c$,
and excluding any extra points of cancellation changes the
sum by $O_r(1)$. For a prime power $l^s$, $s\ge2$, average
over translations by multiples of $l^{s-\lfloor s/2\rfloor}$.
Expansion of each reciprocal modulo $l^s$ leaves only
classes where $P'$ vanishes modulo $l^{\lfloor s/2\rfloor}$.
For $l$ tending to infinity their proportion is $O_r(1/l)$
by clearing the denominators, since $P'$ is nonzero.
For fixed $l$ and growing $s$ their proportion tends to
zero too. In fact a nonzero integer polynomial of degree
$D$ cannot have such roots in $D+1$ distinct classes
modulo a fixed $l^j$ for arbitrarily high powers. Otherwise
interpolation at these roots, whose Vandermonde determinant
has bounded valuation, forces all coefficients to be
divisible by unbounded powers of $l$. Now take $j$ large.
This proves the claim by considering a largest prime-power
factor. Send $q$ to infinity in (2), then $\epsilon$ to zero
and $H$ to infinity.

If $b=0$ we have $k\ne0$. Use the same $r$ and now let
$H_i=\lfloor q\tau^{-1/(r+1/2)}\rfloor$. These tend to
infinity and are $o(q)$. Discard small neighborhoods of
the finitely many zeros of $F^{(r+1)}$ on a compact interior
interval. Work on each remaining subinterval. For any fixed
$\eta>0$ discard also the tuples with some $h_i<\eta H_i$,
a fraction $O_r(\eta)$ in (2). For the others the real
phase in the last difference as a function of $a/q$ has
absolute first derivative comparable to
$D_0=\tau^{1/(2r+1)}$ and second derivative $O(D_0)$,
by integrating the derivatives over the shift box.
The integral of its exponential on the overlap is
$O(1/D_0)$ by integration by parts.
The indicator requiring all shifted arguments to be units
is a sum with signs of at most $d(q)^{2^r}$ indicators
of residue classes, by inclusion-exclusion, where $d(q)$
counts divisors. Each has modulus dividing $q$ or is
empty. For each class replacing the normalized sum by
its density times the integral costs $O((1+D_0)/q)$ by
the interval discrepancy of one residue class and summation
by parts. The signed sum of the densities is between zero
and one. Since $D_0\le q^{B/(2r+1)}$ and the divisor count
is $q^{o(1)}$ as in L-RATIO-PRODUCT, the errors tend to
zero. Let $\eta$ and the discarded lengths tend to zero.
This proves (1).

## A power saving on primes

Suppose now $q$ prime, $\tau\asymp q^\beta$ with
$\beta=1721/585$ and put $\theta=17/500$.
Use a fixed nonnegative smooth weight $W$ of positive integral,
bounded by one and supported inside a compact subinterval
on which $F^{(4)},F^{(5)}$ are both bounded away from zero.
For $|k|\le q^\theta$, $b$ modulo $q$, excluding $(0,0)$,
we claim
$$
 \frac1q\left|\sum_{a=1}^{q-1}
               W(a/q)e(kZ(a/q)+b\bar a/q)\right|
                          \ll q^{-\theta}.                   \tag{3}
$$
Apply (2) with three shift bounds
$\lfloor q^{2\theta}\rfloor,\lfloor q^{4\theta}\rfloor,
\lfloor q^{8\theta}\rfloor$. Each explicit term already
satisfies (3). Write $\psi$ for the third additive difference
of $kZ$ in the continuum variable. With
$D_1=|k|\tau h_1 h_2 h_3/q^3$ its first derivative has
size comparable to $D_1$ if $k\ne0$ and is monotone there,
by the fourth and fifth derivatives.

For $b=0$, the derivative in the integer variable therefore
has absolute value comparable to $D_1/q=o(1)$. The first
derivative estimate of L-CURVED-CLOCKS, followed by summation
by parts for the smooth weights, bounds the normalized sum
by $O(1/D_1)$. Its average is
$$
       O(q^{3-\beta-14\theta}\log^3(2q))=O(q^{-8\theta}).
$$
For $b\ne0$, the rational phase of the shifted inverse
residues has a simple pole at zero as before, since the
positive subset sums are smaller than $q$. Complete that
sum with any linear twist modulo $q$, at cost $O(\sqrt q)$.
The smooth weight times $e(\psi)$, extended periodically
outside the support, has Fourier coefficients of absolute
sum $O((1+D_1)^{1/2})$. Indeed its function and derivative
have $L^2$ norms $O(1)$ and $O(1+D_1)$. Use Cauchy–Schwarz
below and above frequency $1+D_1$, inserting the frequency
in the second sum and using Parseval. The final normalized
difference sum is consequently
$$
 O(q^{-1/2}(1+D_1)^{1/2})
  = O\big(q^{-1/2}(1+q^{\beta+15\theta-3})^{1/2}\big)
  = O(q^{-8\theta}),
$$
since $\beta+31\theta<4$. This proves (3).

## Narrow prescribed strips

Let $J$ be any fixed nonempty open subinterval of $(0,1)$,
and $c,d$ real with $|d|$ bounded. For $\delta\asymp q^{-1/30}$
use a smooth nonnegative test
$$
          W(a/q)\chi(t)\sum_{j\in\mathbb Z}
        \omega\left((Z(a/q)-j-c-dt)/\delta\right),
                  \qquad t=\bar a/q,                        \tag{4}
$$
where $\chi,\omega$ are smooth of positive integral supported
in $J$ and $(0,1)$ respectively and bounded by one.
The Fourier coefficients in the phase variable have
magnitudes $\delta|\widehat\omega(k\delta)|$, before the
factor in $t$. The Fourier coefficients of
$\chi(t)e(-kdt)$ in $t$ are $\widehat\chi(b+kd)$ with
absolute sum bounded uniformly in $k,d$ by rapid decay.
The total absolute sum is bounded. Frequencies
$|k|>q^\theta$ or $|b|>q/2$ have absolute sum smaller
than every fixed inverse power by the same decay and
$\theta>1/30$. Thus (3) leaves the constant term of
positive order $\delta$ in the normalized sum, up to
$o(\delta)$. In particular
$$
 \#\{a:\bar a/q\in J,\quad
                  0<\{Z(a/q)-c-d\bar a/q\}<\delta\}
                              \gg q\delta .                  \tag{5}
$$
All these points can be taken in the fixed compact support
interval for $W$. The bound is uniform in the intercept.
