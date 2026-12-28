---
id: L-LOCAL-RATIOS
status: proved
statement: "For positive slopes in a compact range with log spacing ≫1/N, sum weights 1/b over slope ratios from pairs at log distance at most d and reduced fractions a/b with b≤N within log tolerance ρ≤C/N. For 1/N≤d≤C the sum is Oε(N^(1+ε)(1+N²dρ+(Nd)^(3/4)ρ^(1/4)))."
requires: [L-RATIO-PRODUCT]
---

# Local counts of ratios with a varying tolerance

[Structure](main-structure.md) · [L-RATIO-PRODUCT](lem-ratio-product.md)

Let $N\ge2$, and let $X$ consist of the logarithms of the
slopes. Allow constants to depend on the fixed interval, spacing
constant and the fixed $C$ in the statement. Take $\rho>0$ by
increasing it if necessary. All counts use ordered pairs.
We first control the entire sum on a subset of $X$ of cardinality
$M$, without the condition on the distance between the two ends.
We use the path count of L-RATIO-PRODUCT and keep track of the
denominator of the original approximation as well as the product.

## Reduced and unreduced labels

For each dyadic $D\le N$ put
$$
 E_D=\sum_{x,y}\,
 \sum_{\substack{D\le b<2D,\,a\ge1,\ (a,b)=1\\
                 |x-y-\log(a/b)|\le\rho}}\frac1b,
             \qquad H=\max\big(\{M\}\cup\{E_D:D\le N\}\big).
$$
Here and below $x,y$ are in the chosen subset.
Spacing between distinct reduced fractions in this range gives
$$
                  E_D\ll M^2(D^{-1}+D\rho).                 \tag{1}
$$
Take a fixed $C_0$ large enough for all the relevant numerators
and denominators at log tolerances up to $2\rho$.
For both labels in $[D/C_0,C_0D]$ let $Z_D(\rho)$ count all
approximations without coprimality, divided by $D$.
Thus $E_D\le Z_D(\rho)$. We have
$$
 Z_D(2\rho)\le5 Z_D(\rho)
       \ll \log(2N)\big(H+M^2 N\rho\big),\qquad D\le N .     \tag{2}
$$
The first inequality follows by binning $x+\log b$ as in
[L-RATIO-PRODUCT](lem-ratio-product.md#an-energy-that-is-stable-under-doubling-the-tolerance).
For the second, a reduced denominator $b'$ can occur at most
$C_0 D/b'$ times per reduced fraction and pair of endpoints.
Use $H$ on dyadic ranges up to $N$, and (1) on the bounded
number of additional ranges comparable to $N$, with
$M^2/N\ll M$.

## Keeping the original scale

The degree inequality and length-two paths of
[L-RATIO-PRODUCT](lem-ratio-product.md#counting-paths-of-length-two)
give, for arbitrary $\epsilon>0$,
$$
 E_D^2\ll_\epsilon N^\epsilon M
                     \big(H+M^2 N\rho+M^2 D^2\rho\big).     \tag{3}
$$
Indeed count paths in the symmetric unreduced relation defining
$D Z_D$. The lower bound on their number is $D^2 Z_D^2/M$ for
$M>0$. For given ends and given reduced product fraction $A/B$
the number of paths is $O_\epsilon(N^\epsilon D^2/B)$, with
$B\le C_0^2 D^2$. The two products of labels have to be $jA,jB$
for $j\le C_0^2D^2/B$. Use the divisor bound for each and note
that the labels and initial point determine the middle point
up to $O(1)$ choices by spacing and $\rho\ll 1/N$.
The sum of $1/B$ at tolerance $2\rho$ over dyadic ranges up to
$N$ is bounded using (2). On larger ranges $B\asymp F$ the
spacing estimate gives $O(M^2(F^{-1}+F\rho))$, with
$N<F\ll D^2$. Absorb logarithms in the exponent in (3).

For $H=E_D$, combine (1) and (3). With $H_0=M+M^2 N\rho$,
the result is
$$
 H\ll_\epsilon N^\epsilon\left(
 H_0+\sqrt{MH}+
          \min\{M^2/D,M^{3/2}D\sqrt\rho\}\right).
$$
The minimum is at most $M^{7/4}\rho^{1/4}$.
Absorb the square root by $2uv\le u^2+v^2$ with a constant
factor, starting with a smaller positive exponent. This gives
$$
        H\ll_\epsilon N^\epsilon
                     (M+M^2N\rho+M^{7/4}\rho^{1/4}) .       \tag{4}
$$
This also holds for $H=M$.

## Restricting the separation of the slopes

Use intervals of length $3d$ at stride $d$ on the log axis.
Every relevant pair occurs in one of them and each log slope
occurs only a bounded number of times. In each interval
$M\ll Nd$ by spacing, and the sum of $M$ is $O(N)$.
Sum (4) over these intervals and all dyadic denominator
classes, adjusting $\epsilon$. This proves
$$
 \sum_{\substack{x,y\in X\\|x-y|\le d}}
 \ \sum_{\substack{b\le N,\ a\ge1,\ (a,b)=1\\
                    |x-y-\log(a/b)|\le\rho}}\frac1b
 \ll_\epsilon N^{1+\epsilon}
       \big(1+N^2d\rho+(Nd)^{3/4}\rho^{1/4}\big).
$$
