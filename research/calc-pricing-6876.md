---
id: C-PRICING-6876
status: computer-assisted
statement: "At cap 6876 the unique 3438-leaf winner P is skipped by every linear leaf price for squared height G=α². For every real μ at least one of its two neighbors I,U below beats G(P)−3438μ by more than 4.8×10⁻¹¹ after pricing."
requires: [T-EVEN-EXTENSION, T-TREE, L-STRUCTURED-BOX, L-INTEGER-BOX]
---

# A unique winner skipped by every price at cap 6876

[Structure](main-structure.md) · [T-EVEN-EXTENSION](thm-even-extension.md) · [T-TREE](thm-tree.md) · [L-STRUCTURED-BOX](lem-structured-box.md) · [L-INTEGER-BOX](lem-integer-box.md) · [Verification](../docs/RUNNING.md#pricing-at-cap-6876)

For a tree $T$ write $|T|$ for its leaf count and use
$g(T)=\log(\alpha(T)/\sqrt3)$, $G(T)=3e^{2g(T)}$ and
$H_\mu(T)=G(T)-\mu|T|$. A price selects a tree if it
maximizes $H_\mu$ over all leaf counts. At $|T|=3438$ the
fixed-count winner is unique, yet no price selects it.

## Four trees

Use the [split order](thm-even-extension.md#a-list-and-a-bound-for-every-omitted-split)
of T-EVEN-EXTENSION. Take its first 3434 entries and add
$96/193$ and $59/108$ to form $I$. Write $a=119/179$ and
$b=73/128$. The [four-tree check](../scripts/check_6876.py)
verifies the parent rule and encloses $10^{18}g$ by
L-STRUCTURED-BOX and L-INTEGER-BOX.

| Split set | Leaves | Cap | Lower | Upper |
|---|---:|---:|---:|---:|
| $I$ | 3437 | 6874 | 1274266639519018284 | 1274266639519018285 |
| $P=I\cup\{a\}$ | 3438 | 6876 | 1274266872971867586 | 1274266872971867587 |
| $Q=I\cup\{b\}$ | 3438 | 6876 | 1274266872971840745 | 1274266872971840746 |
| $U=I\cup\{a,b\}$ | 3439 | 6878 | 1274267106425993859 | 1274267106425993860 |

The [global comparison](thm-even-extension.md#the-closest-pair)
puts the maximum in the interval for $P$ and separates every
other tree by more than 26800 units. Since the interval has
width one, $P$ is that winner. The recorded exchange identifies
$Q$ as the runner-up. Converting the two intervals by
$\delta(T)=(1+e^{-2g(T)}/3)^{-1/2}$ from T-TREE gives
$$
  6.7310\cdot10^{-16}<\delta(P)-\delta(Q)<6.7316\cdot10^{-16}.
$$

## A uniform gap after pricing

Taking lower endpoints for $I,U$ and the upper endpoint for $P$ gives
$$
 d=g(I)+g(U)-2g(P)\ \ge\ 1276969\cdot10^{-18}.
$$
Since $|I|+|U|=2|P|$, for every real $\mu$ we have
$$
\begin{aligned}
 \max\{H_\mu(I),H_\mu(U)\}-H_\mu(P)
 &\ge \frac{G(I)+G(U)}2-G(P)\\
 &\ge \sqrt{G(I)G(U)}-G(P)\\
 &=G(P)(e^d-1)\ge G(P)d>4.8\cdot10^{-11}.
\end{aligned}
$$
For the last inequality the script bounds $G(P)$ below by
$3\sum_{j=0}^{18}(2l)^j/j!$ with $l=1274266872971867586/10^{18}$.
All omitted terms are positive. The argument needs only feasible
trees at the two neighboring counts. It gives an explicit instance
of the [skipped sizes](thm-skipped-orders.md) at a known cap.
