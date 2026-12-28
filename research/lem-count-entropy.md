---
id: L-COUNT-ENTROPY
status: proved
statement: "Divide [0,1] into K equal cells and fix the count in each cell for a family of finite point sets. For each pair let Dᵢ be the sum of inverse squared distances between opposite differences inside cell i. If ∑ᵢ√Dᵢ≤√(K U) for every pair, the family has size exp(O(U^(1/3))) with an absolute implied constant."
requires: []
---

# Coding all counts from a sum of square roots

[Structure](main-structure.md) · [Fixed orders](main-fixed-order.md) · [Application](thm-sparse-exchanges.md)

Fix a convention on endpoints. The sets can also be multisets if
coincident particles are indistinguishable. For two sets $P,Q$
subtract their common part and use
$$
 D_i=\sum_{x\in(P\setminus Q)_i,\ y\in(Q\setminus P)_i}
                     |x-y|^{-2}.
$$
The sums in the hypothesis can involve different distributions
over the cells for every pair. In particular no estimate on
$\sum_i\max_{P,Q}D_i(P,Q)$ is needed.

After $j$ rounds of simultaneous bisection let $N=K2^j$ be
the number of intervals. In a class with all counts fixed
at this level take one reference $Q$. Encode $P$ at the next
level by the differences from $Q$ of the counts in the left
halves. For each current interval $J$ let $h_J$ count the
points of $P\setminus Q$ in it. The same number occurs in the
opposite direction. Thus the integer vector to encode has
absolute sum at most
$$
 \sum_J h_J
 \le \frac{\sqrt{N/K}}{N}\sum_i\sqrt{D_i}
 \le\sqrt{U/N}.
$$
Indeed $N^2\sum_{J\subset i}h_J^2\le D_i$ in each original cell.
The fixed current counts then give the right counts as well.

For $H=\lfloor\sqrt{U/N}\rfloor$ the number of possible vectors
is at most $\binom{2N+H}{H}$ by separating signs. If $U=0$
all counts agree forever. Otherwise set $R=U^{1/3}$. For
$N\le R$ the logarithm is $O(N(1+\log(R/N)))$ by the bound
$\binom{n}{k}\le(en/k)^k$ with $k=2N$. For $N>R$ it is
$$
 O\!\left(R(R/N)^{1/2}(1+\log(N/R))\right)
$$
by the same bound with $k=H$, using monotonicity of
$t\log(e(1+2N/t))$. It is zero when $H=0$.
Both bounds sum to $O(R)$ on the geometric sequence of levels.
When $N>U$ all further counts are forced, hence all point sets
in a class coincide. This proves the assertion, including
families with no minimum separation specified in advance.

## Sharpness for the abstract count

For $K=1$ place one point at either quarter point of each of
$n$ equal subintervals, independently. For any pair,
$D_1=O(n^3)$ by summing the inverse squares from each changed
point. There are $2^n$ choices. This only tests the abstract
hypothesis, without assuming such a family of optimal trees.
