---
id: T-RUN-CONTACT
status: proved
statement: "If two incomparable trees have r ordinary sign runs and one pole at −1 has order ≥C r log(2r), their height functions have at most C r² log²(2r) intersections counted with multiplicities in a fixed complex neighborhood of [−1,1]. At each real center through that many Taylor orders at least one coefficient differs by ≥E exp(−C r² log²(2r)), with E from L-EXTERIOR-RATIO."
requires: [L-EXTERIOR-RATIO, L-HEIGHT-FLOW, L-CENTRAL-SHEET, L-TREE-GERMS]
---

# A contact bound in terms of the changes of sign

[Structure](main-structure.md) · [L-EXTERIOR-RATIO](lem-exterior-ratio.md) · [L-HEIGHT-FLOW](lem-height-flow.md) · [L-CENTRAL-SHEET](lem-central-sheet.md) · [L-TREE-GERMS](lem-tree-germs.md)

Take the two trees at center zero and keep the notation
$r,E,F,H$ of L-EXTERIOR-RATIO. Write
$$
                K=r\log(2r),\qquad W=(Y_P-Y_Q)/E .
$$
There are absolute constants $C_0,C_1,d>0$ such that if
the pole of $f_P$ or $f_Q$ at $-1$ has order at least
$C_0 K$, then the following hold.

* There are at most $C_1 K^2$ zeros of $W$ within distance
  $d$ of $[-1,1]$, counting multiplicity.
* At **every** $x\in[-1,1]$ we have
  $$
       \max_{0\le i\le C_1 K^2}|W^{(i)}(x)/i!|
                                       \ge e^{-C_1 K^2}.     \tag{1}
  $$
* At any real center at distance at least $2^{-p}$ from
  those zeros, $p\ge1$, one has
  $|W(x)|\ge\exp(-C_1 K^2(1+p))$.

There is no upper limit on $r$. In particular the degree
can grow arbitrarily with $r$ fixed without increasing the
contact bound. We do not prescribe the sign at the last
derivative. The upper bound permits a simple zero at the
original center.

## Recovering a difference at the original center

Suppose $P$ has the indicated pole. In a fixed small disk
about zero we claim
$$
                    \max_{|x|\le\rho}|W(x)|\ge e^{-C_2 K^2}. \tag{2}
$$
The radius may be any sufficiently small fixed number,
allowing the constants to depend on it. Choose $L=A_1 K$
with $A_1$ large enough for L-CENTRAL-SHEET, and take $C_0$
large enough for the second condition there. If (2) fails,
apply [(4) of L-HEIGHT-FLOW](lem-height-flow.md#reading-the-difference-on-the-two-radial-branches)
with $\eta=e^{-C_2 K^2}$ and use $E\le C^r$.
Taking $C_2$ sufficiently large gives the jump and point
bounds of L-CENTRAL-SHEET. Its conclusion bounds $H$
by $e^{-L/3}$ on a fixed disk at infinity.

In that disk $h_P(z)/h_Q(z)=\exp(E H(1/z))$, where
$h(z)=-f(1/z)/z$. The individual functions are uniformly
bounded on a fixed smaller disk. Cauchy's estimate now
bounds the differences of the coefficients through
degree $r-2$ by $C_3^r E e^{-L/3}$. This is less than
$E/2$ for $A_1$ sufficiently large. The difference of
$\log Y(0)$ is at most $E\eta$ by the lower height bound.
These are all the entries defining $E$, a contradiction.
This proves (2).

## Uniform control along the interval

Choose $\rho<1/2$ fixed with the disks of radius $40\rho$
at all real centers inside the neighborhood in
L-HEIGHT-FLOW. Thus $|W|\le C^r$ on these disks.
From (2) the maximum on every disk of radius $\rho$
at a real center is at least $e^{-C_4 K^2}$. Indeed take
a chain of real centers at steps at most $\rho$. The
disk of radius $2\rho$ at each new center contains the
preceding small disk. Use the three-circles inequality
at the new center with radii $\rho,2\rho,4\rho$.
Only a bounded number of steps is needed.

In the disk of radius $\rho$ about $x$, the tail of the
Taylor series of $W$ above degree $N$ has norm at most
$C^r\,2^{-N}$ by the bound on the double disk. Taking
$N$ a sufficiently large constant times $K^2$ and using
$\sum_{i\ge0}\rho^i\le2$ proves (1).

For the zeros, take a point $z_*$ of maximum modulus on
the closed small disk, and apply the disk Blaschke factors
for all zeros in $|z-x|\le 8\rho$, in the disk of radius
$20\rho$ at $z_*$. Each has modulus at most $9/20$ at
$z_*$, and the quotient still has modulus at most $C^r$.
The maximum lower bound therefore gives $O(K^2)$ zeros
on the indicated disk. A bounded cover gives the stated
count, say for $d=2\rho$.

For the last assertion center a disk at $x$ of radius
between $3\rho/2$ and $2\rho$ with no boundary zeros.
Divide out the Blaschke factors of all its zeros.
For the zero-free quotient $V$, the nonnegative harmonic
function $\log(C^r/|V|)$ is $O(K^2)$ at $z_*$ and hence
at $x$ by Harnack's inequality. Each removed factor at
$x$ has modulus at least $2^{-p}/(2\rho)$ under the
distance condition. This gives the result.
