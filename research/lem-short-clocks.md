---
id: L-SHORT-CLOCKS
status: proved
statement: "In the setting of L-CURVED-CLOCKS with N=√T and log spacing ≫1/N, restrict times τ to any interval of length L=T^(3/4) in [cT,CT]. For each ordered pair of slopes λ,μ allow arbitrary shifts u,v. The number of pairs and integers j with τ=Θ⁻¹(j+u)/λ in that interval and Θ(μτ) within log⁷(2T)/N times a fixed constant of an integer plus v is Oε(N^(1+ε)L)."
requires: [L-CURVED-CLOCKS, L-LOCAL-RATIOS]
---

# Coincidences on a short time interval

[Structure](main-structure.md) · [L-CURVED-CLOCKS](lem-curved-clocks.md) · [L-LOCAL-RATIOS](lem-local-ratios.md)

Use $\Theta(x)=x-a x^{1/4}+b x^{-1/4}$ with $a>0$,
and $L=N^{3/2}$, $T=N^2$. Fixed multiples of $L$ work as well.
Let $I$ be the time interval, $\tau_0$ its midpoint.
The logarithmic loss in the tolerance is harmless. We shall bound
the Fourier sums up to $N$ and use only $c_1N/\log^7(2T)$
frequencies in the final kernel. Constants may depend on the
fixed bounds on time and slopes.

## Ratios of the derivatives at the middle

For a pair of different slopes $\lambda,\mu$ set
$$
 g(\lambda)=\lambda\Theta'(\lambda\tau_0),\qquad
 \xi=g(\mu)/g(\lambda),\qquad F(x)=\Theta((\mu/\lambda)\Theta^{-1}(x)).
$$
The transformed slopes $g$ are in a compact positive interval
with log spacing $\gg1/N$ since $g'=1+O(T^{-3/4})$.
Work with $|\xi-1|\asymp d$ in dyadic ranges $1/N\le d\ll1$,
including a bounded constant enlargement of the first range.
This is also the order of $|\mu/\lambda-1|$.
On $x=\Theta(\lambda\tau)$ for $\tau\in I$,
$$
              |F''(x)|\asymp d N^{-7/2},\qquad
              |F'(x)-\xi|\ll d N^{-2}.                      \tag{1}
$$
Indeed use (3) of [L-CURVED-CLOCKS](lem-curved-clocks.md#the-small-second-derivative)
and integrate from $\tau_0$ in the $x$ coordinate over
length $O(L)$. Monotonicity of $F'$ follows as well.

Write $S_h=\sum_j e^{2\pi i hF(j+u)}$ for the indicated range
$j+u\in\Theta(\lambda I)$, $1\le h\le N$. We shall prove
$$
              \sum_{\lambda,\mu}\sum_{h\le N}|S_h|
                          \ll_\epsilon N^{2+\epsilon}L .      \tag{2}
$$
The diagonal contributes $O(N^2 L)$ trivially.
For each other pair use the nearest integer to $h\xi$
divided by $h$, reduced to $l/k$. All the numerators are
positive when this distance in ratio is small enough.
Put
$$
               V_0=C_2\max\{dN^{-2},N^{-5/2}\},
$$
with $C_2$ a sufficiently large fixed constant.

## Near and far rational approximations

When $|\xi-l/k|\le V_0$, the second derivative estimate
in [L-CURVED-CLOCKS](lem-curved-clocks.md#the-small-second-derivative)
gives $|S_h|\ll\min(L,N^{7/4}/\sqrt{hd})$.
Here the whole derivative range of $hF$ has length $o(1)$
by (1). Summing on multiples of $k$ gives at most
$$
          C\,\frac{NL}{k}\min(1,N^{-1/4}/\sqrt d).
$$
By L-LOCAL-RATIOS the sum of $1/k$ over these pairs and
reduced labels is bounded by
$$
 E(V)=C_\epsilon N^{1+\epsilon}
       \big(1+N^2dV+(Nd)^{3/4}V^{1/4}\big)                  \tag{3}
$$
at $V=V_0$, allowing fixed constants for the log tolerances.
For $d\ge N^{-1/2}$ the parentheses are $O(1+N^{1/4}d)$,
and for smaller $d$ they are bounded. This proves (2) on
this range, allowing again for the final sum over dyadic $d$.

For $V<|\xi-l/k|\le 2V$, $V\ge V_0$, the first derivative
estimate gives $O(1/(hV))$ by (1) and the nearest-integer
choice. For $V\le1/N$ use (3) at $2V$, obtaining
$O(E(2V)\log(2N)/V)$ after summing on multiples.
The quotient $E(2V)/V$ is decreasing, and
$$
              \frac1{V_0NL}\ll\min(1,N^{-1/2}/d).
$$
Thus these bounds also suffice. For distances above $1/N$
simply sum $O(N/h)$ per pair, including if $l=0$.
The result $O(N^3\log(2N))$ is smaller than required.
Decrease the starting exponent to absorb all logarithms,
which proves (2).

Now majorize the desired proximity to $v$ by a constant
times the normalized squared geometric sum in
[L-CURVED-CLOCKS](lem-curved-clocks.md#the-sum-over-ratios)
with $\lfloor c_1 N/\log^7(2T)\rfloor$ terms.
The constant frequency costs $O(NL\log^7(2T))$.
All the others cost (2) times $O(\log^7(2T)/N)$.
This proves the assertion since $\epsilon$ is arbitrary.
Neither shift has been restricted.
