---
id: L-FORCED-PREFIX
status: computer-assisted
statement: "Every tree with at least 2047 splits missing any of the first 1860 entries of even_chain.txt admits a single exchange at the same count increasing log height by at least 130591815 times 10⁻¹⁶. Those 1860 entries include the right reflection of each of their left splits."
requires: [T-SPLIT-INTERACTION, T-EVEN-RANGE, L-CONDITIONAL-CHARGES]
---

# A common prefix at every larger order

[Structure](main-structure.md) · [T-SPLIT-INTERACTION](thm-split-interaction.md) · [T-EVEN-RANGE](thm-even-range.md) · [L-CONDITIONAL-CHARGES](lem-conditional-charges.md)

Let $P_j$ be the first $j$ members of a parent-first listing
of $N$ splits, indexed from zero. Use $g=\log(\alpha/\sqrt3)$.
Suppose that for $b\le k_0\le N$ we have

$$
\begin{aligned}
 g(P_{i+1})-g(P_i)&\ge L &&(0\le i<b),\\
 g(P_{j+1})-g(P_j)&\le U &&(k_0\le j<N)
\end{aligned}
$$

and that **every** unlisted split, whenever available, has
increment at most $U$. Then any tree $S$ with $k\ge k_0$
splits missing a member of $P_b$ can gain at least $L-U$
at fixed count.

Indeed order the selected splits by listing order, followed
by the unlisted ones in any parent-first order. The last one
is terminal. If it is listed, its index $j$ is at least $k$
because of the omission. After deleting it the tree is
contained in $P_j$, so the cost of deletion is at most $U$
by supermodularity. The same bound holds directly if the
last split is unlisted. Now let $i<b$ be the first missing
index. The remaining tree contains $P_i$. Hence the insertion
of $v_i$ is possible and gains at least $L$, again by
supermodularity. The use of the **last** selected split
is essential for the prefix bound on the deletion.

Apply this observation to the [4039-split comparison](thm-even-range.md#bounding-every-split-outside-the-first-2600).
The [check](../scripts/check_even.py) takes $b=1860$,
$k_0=2047$. In units of $10^{-16}$ the minimum of
$l_{i+1}-u_i$ in the first range is $7220951907$.
The maximum of $u_{j+1}-l_j$ in the second range and the
unlisted bound is $7090360092$. Subtraction proves the
claimed margin. The check also tests membership of $1-v$
for each $v<1/2$ in the [prefix](../scripts/even_chain.txt).

In particular every maximizing tree from cap 4096 onward
contains $P_{1860}$. The same check gives
$g(P_{1860})>5/4$ (the lower integer bound is
12735949438078548), so $\alpha(P_{1860})>6$ since
$e^{5/2}>12$ by summing through degree six.
Its splits after that prefix can be
arbitrary subject to the tree rules in this test. It makes
no nesting assumption on successive winners.
