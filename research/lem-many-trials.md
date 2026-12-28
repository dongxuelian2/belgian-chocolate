---
id: L-MANY-TRIALS
status: proved
statement: "Put u=767/2501 and s=3481/7503. At every sufficiently large size m, any row of squared deficit at most m⁻³ has Ω(m^u/log m) independent terminal insertions and as many deletions with gains or losses within relative O(m^(−s)) of its end price. For any two nested rows of comparable size within O(1/m) normalized excess at the same price, every intermediate row has as many insertions and deletions costing at most O(m^(−s)) each in normalized price."
requires: [L-INVERSE-PHASE, T-PERIODIC-WALL, T-ROW-ROUNDING, L-ROW-PRICE, L-PAIRED-WALLS, L-PINNED-ARMS, T-SPLIT-INTERACTION, T-OPTIMAL-MESH, L-PRICE-TRANSFER]
---

# Many one-step trials at nearly the same price

[Structure](main-structure.md) · [L-INVERSE-PHASE](lem-inverse-phase.md) · [T-PERIODIC-WALL](thm-periodic-wall.md) · [T-ROW-ROUNDING](thm-row-rounding.md) · [L-ROW-PRICE](lem-row-price.md) · [L-PAIRED-WALLS](lem-paired-walls.md) · [L-PINNED-ARMS](lem-pinned-arms.md) · [T-SPLIT-INTERACTION](thm-split-interaction.md) · [T-OPTIMAL-MESH](thm-optimal-mesh.md) · [L-PRICE-TRANSFER](lem-price-transfer.md)

Use a leaf price $\mu\asymp m^{-2}$, $G=\alpha^2$ and
$J=(G_\infty-G)/\mu+|P|$, with $R^4=\Phi'(s_\infty)/\mu$.
In the first assertion use a row $P\in\mathcal A_m$ and
$\mu=\pi_P$ from L-ROW-PRICE. In the second take two
nested rows of sizes comparable to $m$ with $J$ excess
$O(1/m)$ at this common price. They satisfy both mesh
bounds by T-OPTIMAL-MESH since their squared-height
deficits at their respective sizes are $O(m^{-3})$.
We will find many disjoint terminal branches where exactly
one step on the right has small cost. The insertions
and deletions use different branches. All the designated
changes are individually legal and can be made in any
combination.

## A strip where the cheaper single step changes

Take
$$
 Q=m^{390/2501},\quad D=Q^{-1/30},\quad T=(R/Q)^{4/3}.
$$
Thus $T\asymp Q^{1721/585}$,
$Q^2D=m^u$ and $D/T\asymp m^{-s}$ with $u,s$ in the
statement. Consider prime denominators $Q\le q\le C_0Q$
for a sufficiently large fixed $C_0$. Put $v=a/q$,
$t=\bar a/q$, and use
$$
          1/5<t<1/4,\qquad
          c(t)=\frac14+\frac{\pi^2}{8}\left(\frac14-t\right).
$$
Let $N=(\pi^2 w(v)/24)^{1/3}(R/q)^{4/3}$ and
$\theta=\{\Theta(N)\}$ as in T-PERIODIC-WALL.
By (5) of L-INVERSE-PHASE there are $\gg qD$ choices
of numerator in each of the two strips
$$
         -3D<\theta-c(t)<-2D,\qquad
           2D<\theta-c(t)<3D.                                \tag{1}
$$
The intercepts in that lemma can vary with $Q$.
All these vertices may be taken on a fixed closed
interior interval. The weights and their derivatives
are bounded there and $N\asymp T$.

For the two translated grids subtract $\lfloor\Theta(N)\rfloor$
from both positions and write the resulting coordinates
as $x_1=i+t,x_2=j-t$. With $b=(x_1+x_2)/2$,
$d=(x_2-x_1)/2$, the half quadratic cost ignoring the
$O(q^{-2})$ shift is
$$
          3(b-\theta)^2+\frac{3\pi^2}{8}d^2.
$$
For $b$ integral the best $d$ is $-t$, and for
$b$ half-integral but not integral it is $1/2-t$.
In these strips the corresponding best means are $0$ and
$1/2$. All other choices have a fixed extra cost relative
to the best in their class, uniformly on the stated
$t$ interval. The signed cost at $(t,1-t)$ minus the
one at $(t,-t)$ is exactly $3(c(t)-\theta)$.

For an individual row at its end price, (1) of T-ROW-ROUNDING
makes the actual pair an approximate minimum with error
$$
 O\big((q/R)^{1/6}\log(2R/q)+q^{-4/3}\big)=o(D).
$$
For the two priced rows use T-PERIODIC-WALL instead, with
error $O(T^{-1/2}\log^7(2T)+T/m+q^{-2})=o(D)$.
In either application the true position is boundedly
far from the target, and both price tests allow all
bounded trials in that range. Thus the first strip forces
$(t,-t)$, the second $(t,1-t)$. In the first the right
insertion costs $O(D/T)$ in $J$ and in the second the
right deletion costs $O(D/T)$, by the same formulas
for the actual differences.

## Counting and using the trials

For completeness there are $\gg Q/\log Q$ primes in this
denominator range. Write $\vartheta(x)=\sum_{l\le x,\ l\ {\rm prime}}
\log l$. Primes in $(n,2n]$ divide $\binom{2n}n$, so summing
on powers of two gives $\vartheta(x)\ll x$. Conversely
$\log\binom{2n}n\ge 2n\log 2-\log(2n+1)$, and each prime
contributes at most one $\log l$ per power $l^j\le 2n$ by
the factorial formula. The powers above the first cost
$O(\sqrt n\log n)$ in all, so $\vartheta(x)\gg x$.
Subtract the two bounds with $C_0$ sufficiently large.

The total in each strip is therefore $\gg m^u/\log m$.
The early stops of L-PINNED-ARMS separate these terminal
branches, since $q/R\to0$. Explicitly the stop lengths
are $O(m^{-2/3}Q^{-2/3})=o(Q^{-2})$ in physical units,
whereas the vertices are separated by $\gg Q^{-2}$.
The steps near the terminals leave unsplit side intervals.

In the two-row case both rows have the same terminal
positions on each chosen branch. Every intermediate row
in split sets has those same positions and the same
legality of the designated steps. For insertion its
$J$ increment is at most the increment on the smaller
row by submodularity, and for deletion it is at most
that on the larger row. This gives the claimed upper
bounds. In either application a set of insertions, or
a set of deletions, costs at most the sum of its separate
increments by the same inequality.
