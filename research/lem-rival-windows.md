---
id: L-RIVAL-WINDOWS
status: proved
statement: "For any two m-leaf trees within m⁻³ of optimal squared height put weight on each changed leaf of their intersection equal to the number of additional splits in that leaf. Every physical interval of length L≥m^(−59/108) contains total weight Oη(L m^(1−5/54+η)) by midpoint. Each weight is at most a constant times m times the leaf length."
requires: [T-TRIAL-PRICE, T-SPLIT-INTERACTION, T-LOCAL-ORDER, L-CHANGE-WINDOW, L-ARM-PRECISION, L-PRICE-TRANSFER, L-LOCAL-MARGIN, T-FAN-INTERLACE]
---

# Localizing changes at a fixed count

[Structure](main-structure.md) · [T-TRIAL-PRICE](thm-trial-price.md) · [T-SPLIT-INTERACTION](thm-split-interaction.md) · [T-LOCAL-ORDER](thm-local-order.md) · [L-CHANGE-WINDOW](lem-change-window.md)

[L-ARM-PRECISION](lem-arm-precision.md) · [L-PRICE-TRANSFER](lem-price-transfer.md) · [L-LOCAL-MARGIN](lem-local-margin.md) · [T-FAN-INTERLACE](thm-fan-interlace.md)

Write $I=P\cap Q$ and $U=P\cup Q$ for the two split sets
in the statement. Both have the two mesh bounds since the
individual rows do by T-LOCAL-ORDER. Use the supporting price
of T-TRIAL-PRICE, with $R\asymp\sqrt m$. By supermodularity
the sum of the two normalized price deficits on $I,U$
is no larger than the sum on $P,Q$. Thus both are within
$\epsilon=O(m^{-3/20})$ of the $J_G$ minimum. Here
$3/20<1180/7503$ and the extra $m^{-3}$ loss costs only
$O(m^{-1})$. By L-PRICE-TRANSFER they are within $O(1)$
of the $J_F$ minimum.

We adapt [L-CHANGE-WINDOW](lem-change-window.md) to this
larger $\epsilon$. For a changed leaf of $I$ with small
scaled denominator $p$, the number $n_i$ of further splits
is bounded by
$$
                 n_i\ll p^{-1/3}\log(2/p)
                             +p^{-2/3}\sqrt\epsilon .          \tag{1}
$$
Indeed all further splits retain the small vertex as there.
The two lengths in scaled units differ by
$O(p^{1/3}\log(2/p)+\sqrt\epsilon)$ by L-ARM-PRECISION,
and each terminal step costs a length comparable to
$p^{2/3}$. In particular $n_i$ is at most a constant times
the scaled length and is $O(m^{1/3})$ since $p\ge1/R$.
For $p$ bounded below the bounded count argument of
L-CHANGE-WINDOW applies unchanged.

Take $X=R^2m^{-59/108}\asymp m^{49/108}$ in scaled units.
This lies between $R^{1/2}$ and $R^{78/79}$ at large $m$.
In the [window proof](lem-change-window.md#counting-in-a-window)
the count bounds from L-LOCAL-MARGIN on the cut cells,
partial side intervals and smaller whole side intervals
still apply with the same $J_F$ error. For whole side
intervals in scaled denominator bands $[t,2t]$ above
$t_0=X^{-39/98}$ use the
[general excess estimate](thm-fan-interlace.md#applications-at-one-price)
$O(t^{-2}+(t/p)\epsilon)$ on each run. Summing geometrically
up to the fixed upper bound on $t$ costs
$O(t_0^{-2}+R\epsilon)$. Use (1) on the remaining incident
leaf. Thus the summed mass is
$$
 O_\eta\big(X^{39/49+\eta}+m^{7/20}+m^{1/3}\big)
                           \ll_\eta X^{39/49+\eta} ,
$$
since $39/108>7/20$. Covering any longer window by windows
of this length loses at most a fixed factor in the density.
Finally $X^{-10/49}\asymp m^{-5/54}$. Converting back from
scaled length gives the assertions.
