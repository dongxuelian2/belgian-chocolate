---
id: L-CONDITIONAL-CHARGES
status: proved
statement: "For any finite parent-first list, a split can be charged its marginal after deleting any specified absent predecessors and their descendants. The resulting upper bound on log height separates over the components of the dependency graph. A count recurrence bounds all unlisted choices and enumerates all possible winners above any given cutoff."
requires: [T-TREE, T-SPLIT-INTERACTION, L-CHAIN-SCREEN]
---

# Charging a split after specified omissions

[Structure](main-structure.md) · [T-TREE](thm-tree.md) · [T-SPLIT-INTERACTION](thm-split-interaction.md) · [L-CHAIN-SCREEN](lem-chain-screen.md)

Identify a tree with its ancestor-closed set of splits. Write
$g(S)=\log(\alpha(S)/\sqrt3)$, so $g(\varnothing)=0$.
The number of leaves is $|S|+1$. Absolute positions in the
following list are independent of the ordering of the mediants
on the line.

Suppose a parent-first list begins with $v_0,\ldots,v_{b-1}$.
Write $P_j=\{v_i:i<j\}$ for its prefixes. For each $j<b$ fix
a set $E_j\subseteq P_j$ containing no ancestor of $v_j$.
For $A\subseteq E_j$ put
$$
 R_j(A)=P_j\setminus\bigcup_{v\in A}\operatorname{Desc}(v),
 \qquad
 w_j(A)\ge g(R_j(A)\cup\{v_j\})-g(R_j(A)).
$$
Here $\operatorname{Desc}(v)$ includes $v$. Both arguments of
$g$ are legal trees. The numbers $w_j$ may be rounded up.

## An upper bound sensitive to the chosen set

For any legal $S\subseteq P_b$,
$$
 g(S)\le W(S):=\sum_{v_j\in S}w_j(E_j\setminus S).          \tag{1}
$$
In fact for $v_j\in S$ we have $S\cap P_j\subseteq
R_j(E_j\setminus S)$ by closure under ancestors. Apply
[T-SPLIT-INTERACTION](thm-split-interaction.md) to the gain of
$v_j$ at these two bases and sum the gains on the smaller
bases. The gain is strictly smaller if the inclusion is strict,
since $v_j$ is available on both bases and the extra splits
can be made one at a time.

With exact charges, equality in (1) holds precisely when
every base used in this argument equals $S\cap P_j$.
In particular taking every eligible predecessor gives an
identity. Empty $E_j$ gives the original
[chain bound](lem-chain-screen.md). In between, one can account
for the effect of several missing neighbors on a single
increment without summing separate estimates of their effects.

## Counting by components

Connect $v_i$ to $v_j$ by an undirected edge whenever
$v_i\in E_j$. For each connected component $C$ list all
$X\subseteq C$ such that every ancestor in $C$ of each
member of $X$ belongs to $X$. Use
$$
 h_C(X)=\sum_{v_j\in X}w_j(E_j\setminus X).
$$
Every term depends only on $X$. The lists allow missing
ancestors in other components, so they give an upper bound
even before those constraints are checked.

Order the components arbitrarily. Start with $B_0(0)=0$,
using $-\infty$ for impossible counts. For the $i$th component
compute
$$
 B_i(k)=\max_X \big(B_{i-1}(k-|X|)+h_{C_i}(X)\big).         \tag{2}
$$
Induction gives the largest sum over the first $i$ lists
at total count $k$. Let $B(k)$ be the final row.

For each legal tree $S$ with at least one split outside $P_b$,
start with $S\cap P_b$. Suppose the remaining splits can be
added in a parent-first order with each gain at most $p$. The
order can depend on $S$. At a total of $k$ splits this gives
$$
 g(S)\le \max_{0\le i< k}\{B(i)+(k-i)p\}.                   \tag{3}
$$
If this is below a cutoff $L$, every possible tree at or
above $L$ lies in $P_b$. Backtrack (2) starting with $k,L$.
Keep **every** entry $X$ with
$B_{i-1}(k-|X|)\ge L-h_{C_i}(X)$ and pass those residual
arguments to the preceding row. At the end check all ancestor
constraints. By (1) this retains every qualifying tree, including
every equality. Entries at the same count and score must all
be retained in this step even though only one is needed in (2).

The [sparse recurrence](../scripts/sparse_bounds.py) processes
all singleton components first. Sort their charges in decreasing
order, breaking ties arbitrarily. With no cross-component checks
yet, the best sum for $n$ singletons is the sum of the first
$n$ charges. These prefix sums replace all the initial rows
of (2). To backtrack among the first $s$ singletons, discard the
branch if $n>s$ or even this best sum is too small. Otherwise
output the prefix. Every other choice has a unique last selected
index $i$ with $n<i\le s$, counting from one. For each such
index subtract its charge and recurse on $n-1$ out of the first
$i-1$. The upper bound given by its charge plus the best sum for
$n-1$ is nonincreasing in $i$, so one can stop on strict failure.
This gives exactly the same possibilities before the global
ancestor test.

A lower bound from any legal tree of this size can serve as
the cutoff. Decreasing it by $\epsilon>0$ keeps every tree
within $\epsilon$ of the true optimum. Thus a strict comparison
on the returned lists can also certify a gap. See the
[even-order comparison](thm-even-range.md) for an implementation.
