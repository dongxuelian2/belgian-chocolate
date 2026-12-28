---
id: L-ROW-PRICE
status: proved
statement: "For each size-m row within m⁻³ of the maximum squared height Gₘ, price a leaf by the next insertion at the global left end. Every bounded change at an interior vertex of small scaled denominator costs at least −O(m⁻²ᐟ³) in units of this price. The relative spread of row prices is O((h/m)^(2/3)) for pairs differing by h splits each. It is O(Kₘ m⁻²ᐟ³) over all such rows, with ∑_{M≤m≤2M} Kₘ=O(M) and Kₘ≥1."
requires: [L-REMOTE-REPAIR, L-PRICE-SPLICE, T-LOCAL-PRICE, T-PRICE-DEFECT, T-TWO-SPLIT-SIZE, T-OPTIMAL-MESH, T-INCREMENT, T-SPLIT-THRESHOLD, L-PINNED-ARMS]
---

# Pricing one row by an insertion at its end

[Structure](main-structure.md) · [L-REMOTE-REPAIR](lem-remote-repair.md) · [L-PRICE-SPLICE](lem-price-splice.md) · [T-LOCAL-PRICE](thm-local-price.md) · [T-PRICE-DEFECT](thm-price-defect.md) · [T-TWO-SPLIT-SIZE](thm-two-split-size.md) · [T-OPTIMAL-MESH](thm-optimal-mesh.md) · [T-INCREMENT](thm-even-increment.md) · [T-SPLIT-THRESHOLD](thm-split-threshold.md) · [L-PINNED-ARMS](lem-pinned-arms.md)

Use $G=\alpha^2$, $G_m=\max_{|P|=m}G(P)$ and write
$\mathcal A_m=\{P: |P|=m,\ G(P)\ge G_m-m^{-3}\}$.
Every row in this set satisfies both mesh bounds at $\sqrt m$
as in L-REMOTE-REPAIR. Assume $m$ sufficiently large.
Write $\pi_P$ for the gain in $G$ from the next terminal
split at $0/1$. Define $d_m=G_{m+1}-G_m$.
Take a supporting or first computed bracketing price $\mu$
as in T-PRICE-DEFECT. In particular $\mu\asymp m^{-2}$.

## The two global ends

At either end write $a,b$ for the gain from one insertion
and the loss from one deletion. Both are $\asymp m^{-2}$ by
T-TWO-SPLIT-SIZE. The [centered cost bound](lem-price-splice.md#distributing-the-remaining-integer-error)
from the mesh estimates gives
$$
                       b-a\ll m^{-2}m^{-2/3}
$$
as an upper bound. This holds also after any fixed number of
terminal changes. In fact $|b-a|\ll m^{-2}m^{-2/3}$ by the
same Cauchy bound on the absolute centered difference, with
the price transfer error smaller.

Take an insertion at one end and a deletion at the other.
Both are legal by the common early stops in L-PINNED-ARMS.
The difference between the simultaneous gain and the sum
of individual gains is $O(m^{-4})$ by T-TWO-SPLIT-SIZE,
since the changes stay a fixed distance apart. Optimality
to within $m^{-3}$ gives $a_{\rm left}\le b_{\rm right}+O(m^{-3})$
and likewise with left and right exchanged.
Thus all four one-step quantities differ from $\pi_P$ by
$O(m^{-2}m^{-2/3})$. The absolute centered bound along
each end branch gives the same conclusion for the costs
per step of a bounded number of consecutive steps.
In particular
$$
 d_{m-1}-O(m^{-2}m^{-2/3})\le \pi_P\le d_m+m^{-3}.          \tag{1}
$$
The first inequality uses deletion, the second insertion.
Also
$$
                  \pi_P/\mu=1+O(m^{-23/50})                 \tag{2}
$$
by (3) of [T-LOCAL-PRICE](thm-local-price.md#from-nonnegativity-to-a-bound-on-both-slopes)
for both neighboring sizes, since $23/50<118/255$.

For an interior vertex of sufficiently small scaled denominator
take any bounded change of the two terminal positions.
Use the same early stops, with all new side intervals unsplit.
Undo the count change at the more distant global end, at
distance at least $1/2$ from the vertex. The total number of
steps is bounded. Again the interaction with this correction
is $O(m^{-4})$, by telescoping individual changes. Thus
the original trial $P'$ satisfies
$$
 |P'|-|P|-\frac{G(P')-G(P)}{\pi_P}\ \ge -O(m^{-2/3}).        \tag{3}
$$
All constants in a bounded trial may depend on its step bound.

## Comparing different rows

Let $P,Q\in\mathcal A_m$ have $h\ge1$ exclusive splits each.
Use insertion at zero in $P$ and deletion at zero in $Q$.
The resulting rows have sizes $m+1,m-1$, with at most
$2h+2=o(m)$ exclusive splits in total by T-SPLIT-THRESHOLD.
They retain the mesh bounds. By L-REMOTE-REPAIR the sum of
their squared heights exceeds $2G_m$ by at most
$O(m^{-2}((h+1)/m)^{2/3})$. Replacing the deletion loss by
$\pi_Q$ and then exchanging $P,Q$ gives
$$
                  |\pi_P/\pi_Q-1|\ll(h/m)^{2/3}.             \tag{4}
$$
There is also a bound from (1), simultaneously for all pairs.
Set
$$
 K_m=1+m^{8/3}\max(d_m-d_{m-1},0).
$$
Then
$$
 \sup_{P,Q\in\mathcal A_m}|\pi_P/\pi_Q-1|
       \ll m^{-2/3}K_m,\qquad
                  \sum_{M\le m\le2M}K_m\ll M .              \tag{5}
$$
For the sum, (1) gives $d_{m-1}-d_m\ll m^{-8/3}$ as
an upper bound at **every** size. The positive increments
of $d_m$ on the interval therefore sum to at most
$O(M^{-5/3})+O(M^{-2})$ by telescoping, using (1),(2)
to bound the endpoint values. This proves (5).

The insertion price is attached to a particular row.
The estimates do not assert that this row is optimal at
that price if its size constraint is removed.
