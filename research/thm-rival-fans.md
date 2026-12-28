---
id: T-RIVAL-FANS
status: proved
statement: "Let two m-leaf trees be within m⁻³ of the best squared height, with h exclusive splits each. At any vertex of denominator q≤c√m, the terminal position on either side differs by at most 1+C h^(2/3) q^(−4/3). On either incident progression, the later side tree in one row is included in the earlier in the other whenever their initial denominators are r and r+Tq, r≥Cq, T≥1 and T≥C(r/q)(h/m)^(2/3). In particular if h≤c m^(1/4), this inclusion holds for T=1 at every such vertex."
requires: [L-REMOTE-REPAIR, T-ONE-STEP, T-FAN-INTERLACE, L-FAN-SHIFT, L-PRICE-TRANSFER, T-LOCAL-ORDER, T-PRICE-DEFECT, T-SPLIT-THRESHOLD]
---

# Joint tests on branches of two competing trees

[Structure](main-structure.md) · [L-REMOTE-REPAIR](lem-remote-repair.md) · [T-ONE-STEP](thm-one-step.md) · [T-FAN-INTERLACE](thm-fan-interlace.md) · [L-FAN-SHIFT](lem-fan-shift.md)

[L-PRICE-TRANSFER](lem-price-transfer.md) · [T-LOCAL-ORDER](thm-local-order.md) · [T-PRICE-DEFECT](thm-price-defect.md) · [T-SPLIT-THRESHOLD](thm-split-threshold.md)

Let $P,Q$ be in the family of T-LOCAL-ORDER. Use any supporting
price there and write $\mu\asymp m^{-2}$, $R\asymp\sqrt m$
for its price and scale. Both rows have the mesh bounds
and scaled $J_G$ excess $\epsilon=o(1)$ by T-PRICE-DEFECT.
Use $h=\#(P\setminus Q)=\#(Q\setminus P)=o(m)$ by
T-SPLIT-THRESHOLD. The case $h=0$ is included.

## A joint cost bound

Remove $a$ splits from one row and add $a$ to the other
where $1\le a=o(m)$, retaining the mesh bounds with fixed
changed constants. Assume both operations are legal. The
resulting rows differ by at most $2(h+a)$ splits in total.
Their costs satisfy
$$
 J_G(P')+J_G(Q')-J_G(P)-J_G(Q)
        \ \ge -C a\left(\frac{h+a}{m}\right)^{2/3}.          \tag{1}
$$
Apply [L-REMOTE-REPAIR](lem-remote-repair.md) with $d=h+a$,
using comparability of $R$ and $\sqrt m$. The counts cancel
and the original summed deficit after division by $\mu$ is
$O(1/m)$, absorbed by the bound. By L-PRICE-TRANSFER,
(1) also holds with $J_F$ at cost $O(a/m)$, again absorbed.

## How far the terminal positions can move

Use the [fixed-count comparison](thm-one-step.md#fixed-count-winners)
at a vertex of denominator $q$ with $p=q/R$ sufficiently small.
Let $b$ be the largest absolute difference of terminal
positions there, in integer steps, and suppose $b\ge2$.
On the side attaining this spread, add $a=\lfloor b/2\rfloor$
steps in the shorter row and remove $a$ in the longer one.
These steps all lie past the common early stop, and $b\le h$.

By (2),(3) of T-ONE-STEP and the parallelogram comparison
on the two original exteriors, the sum of the $J_F$ costs
decreases by at least $c b^2 p^{4/3}$. That lower bound
uses the common price for the field estimates, before any
fixed-count bound on the two cost changes. It holds also
at the ends with just one side. By (1),
$$
             b\ll p^{-4/3}(h/m)^{2/3}
                         \ll h^{2/3}q^{-4/3}.              \tag{2}
$$
In particular $b\le1$ when $C\sqrt h\le q\le c\sqrt m$
for suitable fixed $C,c$.

## Retesting translated cells

Let $p=q/R$, $K$ large, $t=Kp\le C_0$ as in
[L-FAN-SHIFT](lem-fan-shift.md). The side tree at other
denominator $r$ is denoted by $P_j$, $j=r/q$, and all side
trees use the same orientation. Use $d_j(T;P,Q)$ for
$\#(Q_{j+T}\setminus P_j)$, including descendants. The
[sparsity estimate (5)](thm-fan-interlace.md#a-sparse-set-of-defects-for-translation-by-one)
already gives
$$
 H=\sum_{K/2\le j\le3K}d_j(1;P,Q)
     =o(\sqrt K\,t^{-2})=o(m K^{-3/2}),                    \tag{3}
$$
since $\sqrt K\,t^{-2}=R^2/(q^2 K^{3/2})$. This holds for
each ordered pair of the two rows, including a row compared
to itself. It uses only $\epsilon=o(1)$.

In the final [retests of L-FAN-SHIFT](lem-fan-shift.md#retests-at-the-two-rows)
test a set $S$ of missing leaves with total mass $a\le H$.
For $1\le T\le K/8$ the two trials are $P+S$ and $Q-S$
with the latter using the translated positions. The comparison
of the two fields and the pair error there are unchanged.
The final two priced inequalities can be replaced by
$$
\begin{aligned}
 F(P)-F(P+S)-F(Q-S)+F(Q)
          &\le C a ((h+a)/m)^{2/3},\\
 F(Q-S)-F(Q)&\ge a-\epsilon-O(a/R^2)\ge a/2
                                                 \quad(a\ge1).
\end{aligned}
$$
The first is (1) since the changes are legal, preserve the
sum of counts and retain the mesh bounds. The second is
the original single inequality. Consequently, denoting
the scaled midpoints by $x_i$ and missing masses by $n_i$
as in L-FAN-SHIFT, we have
$$
 \frac{Ta}{K}\ll a ((h+a)/m)^{2/3}+
             \sum_{i\in S,\, l\notin S}\frac{n_i n_l}{|x_i-x_l|^2}.
                                                               \tag{4}
$$

First take $P=Q$, so $h=0$, and $T=1$. Choose the two
cuts as in the proof following (5) of T-FAN-INTERLACE.
For all tested leaves between them the pair sum is
$O(a(Ht^2/K)^2)=o(a/K)$. Also $(a/m)^{2/3}=o(1/K)$
by (3). Hence (4) forces $a=0$. A bounded cover gives
$P_{j+1}\subseteq P_j$ throughout the band. The argument
applies to each row individually.

Now put $\gamma=(h/m)^{2/3}$. To compare the two rows
take $T=\max(1,\lceil C_1K\gamma\rceil)$ with $C_1$ a
sufficiently large fixed constant. For large $K,m$,
$T\le K/8$. The individual inclusions give
$d_j(T;P,Q)\le d_j(1;P,Q)$ on the enlarged band. Thus
its total missing mass is at most $H$. Choose cuts by
the same argument for these missing leaves. The pair sum
is again $o(a/K)$. Since $((h+a)/m)^{2/3}\le\gamma+
(a/m)^{2/3}$, (4) forces $a=0$ by the choice of $C_1$.
Covering the band and using the individual inclusions
for all greater shifts proves the stated claim. If the
later side tree starts beyond $C_0 R$ it has no splits for
$C_0$ sufficiently large by the mesh bounds. This also
handles arbitrarily long shifts where both side trees exist.
The arguments for large $K$ are uniform, by applying them
along any sequence of violations with $K\to\infty$.

Since a nonempty later side tree requires $r/q\ll\sqrt m$,
$h\le c m^{1/4}$ for small enough $c$ suffices for the
unit shift. The general inequality (4) needed simultaneous
changes at the two rows. A bound for arbitrary one-sided
changes of count with this accuracy has not been assumed.

## Counts in a band

For $K\le j\le2K$ denote by $U_j,I_j$ the union and
intersection of the two side trees in split sets. With
$T=O(1+K\gamma)$ chosen as above, we have
$U_{j+T}\subseteq I_j$. Therefore
$$
 \sum_{K\le j\le2K}\#(U_j\setminus I_j)
                      \ll (1+K\gamma)t^{-2}.               \tag{5}
$$
Sum $\#U_j-\#U_{j+T}$ and use the $O(t^{-2})$ cell count
of [T-FAN-INTERLACE](thm-fan-interlace.md#applications-at-one-price).
