---
id: L-RIVAL-DISTANCE
status: proved
statement: "For distinct m-leaf trees within m⁻³ of the best squared height, opposite exclusive steps i,j have turn separation comparable to ρᵢⱼ=dᵢⱼ(eᵢ+dᵢⱼ) in every partial opening, where d is parent midpoint distance and e is nearer end distance. With h steps on either side, ∑ ρᵢⱼ⁻² ≪η m³ min(m^(−8/51+η),h m^(−118/255+η))."
requires: [T-LOCAL-ORDER, T-INCIDENT-ORDER, T-TWO-SPLIT-SIZE, L-SPACED-TURNS, L-CROSSING-GAP, L-TURN-MONGE]
---

# Turn distances between two competing rows

[Structure](main-structure.md) · [T-LOCAL-ORDER](thm-local-order.md) · [T-INCIDENT-ORDER](thm-incident-order.md) · [T-TWO-SPLIT-SIZE](thm-two-split-size.md) · [L-SPACED-TURNS](lem-spaced-turns.md) · [L-CROSSING-GAP](lem-crossing-gap.md) · [L-TURN-MONGE](lem-turn-monge.md)

Let $P,Q$ have $m$ leaves and $G=\alpha^2\ge G_m-m^{-3}$
at the original center. Use sufficiently large $m$ throughout.
Take $i\in P\setminus Q$ and $j\in Q\setminus P$ in split sets.
Write $x_i$ for the midpoint of the parent interval in $[0,1]$,
and put
$$
 d_{ij}=|x_i-x_j|,\quad D_{ij}=m d_{ij},\quad
 e_i=\min(x_i,1-x_i),\quad \rho_{ij}=d_{ij}(e_i+d_{ij}).
$$
We have $\rho_{ji}\asymp\rho_{ij}$ since the end distance
is Lipschitz with constant one.

Consider partial openings of $i,j$ and up to two more
distinct leaves, with the full rows between $P\cap Q$ and
$P\cup Q$. If $k,l$ are the two turns on the segment, then
$$
                 |k-l|\asymp\rho_{ij}
                       \gg m^{-3/2}D_{ij}.                 \tag{1}
$$
All constants are independent of the stages of the cuts.
This includes states used in a four-group exchange.

## A free interval between the two disks

By [(1) of T-LOCAL-ORDER](thm-local-order.md#a-separation-in-the-position-of-opposite-changes)
the scaled distance $D=D_{ij}$ tends uniformly to infinity.
The two steps are under disjoint leaves of the common base.
Their parent intervals have no common endpoint by T-INCIDENT-ORDER.
Both rows and every full intermediate row have the mesh bounds
of T-TWO-SPLIT-SIZE at scale $\sqrt m$.

In units of $\sqrt m$ let $u,w$ be the smaller denominators of
these two parent intervals. They are bounded above. The lengths
in units of $1/m$ are comparable to $u^{-2/3},w^{-2/3}$ by the
weight bounds on these free splits. The two smaller endpoints
are distinct, so the Farey determinant gives
$$
           1/(uw)\le D+O(u^{-2/3}+w^{-2/3}).
$$
The left side dominates a positive multiple of $1/u+1/w$.
Thus both scaled lengths are $O(D^{2/3})$.

For the upper bound on the turn distance use the
[smooth harmonic measure estimate](thm-two-split-size.md#two-positions-on-the-segment).
It also counts any banks between the tips. For the lower bound
use the large-distance proof of
[L-SPACED-TURNS](lem-spaced-turns.md#segment-distance-between-the-turns).
To specify the base in that argument, keep the full steps
already made and close all current partial steps. The middle
third between the two midpoints is clear of their two disks.
At height a sufficiently small fixed multiple of $d_{ij}$ over
this third, the smooth Green function is $\gg\rho_{ij}$.
The relative loss on the disks of this base is $O(D^{-2/3})$
by the dyadic estimate there, using the length bounds just proved.
Opening any of the cuts increases the Green function at fixed
radial tip. First exits below this patch, including any hits on
cuts, give harmonic mass $\gg\rho_{ij}$ between the two tips.
This part of the argument needs no prescribed intervening leaf.
All comparisons use the compact radial range for up to four
cuts in [L-TURN-MONGE](lem-turn-monge.md#more-than-two-cuts).

Finally, if the smaller unscaled denominator for $i$ exceeds one,
that endpoint has distance $\gg m^{-1/2}$ to both ends since
its denominator is $O(\sqrt m)$. So does the midpoint, by the
length bound $O(m^{-2/3})$ of
[L-CROSSING-GAP](lem-crossing-gap.md#mesh-bounds-and-a-partial-opening).
Otherwise the scaled length is comparable to $m^{1/3}$, forcing
$D\gg m^{1/2}$ by the bound $O(D^{2/3})$. In either case
$e_i+d_{ij}\gg m^{-1/2}$, proving (1).

## Sums for a whole path

Suppose $h=|P\setminus Q|=|Q\setminus P|>0$ in split sets.
Write
$$
 U=\sum_{i,j}\rho_{ij}^{-2},\qquad
 r_i=\min_j\rho_{ij},\qquad r=\min_i r_i,\qquad S=\sum_i r_i .
$$
By (1) and the two bounds of T-LOCAL-ORDER, for every $\eta>0$,
$$
 U\ll_\eta m^3\min\{m^{-8/51+\eta},h m^{-118/255+\eta}\}.
                                                               \tag{2}
$$
Since $\sum_i r_i^{-2}\le U$, we have
$$
       r\ge U^{-1/2},\qquad S\ge h^{3/2}U^{-1/2}.             \tag{3}
$$
For the second bound apply Cauchy–Schwarz first to the reciprocals
and then to the lengths and their reciprocals. In particular for
every $0<\beta<59/255$,
$$
 S\gg_\beta h m^{-3/2+\beta},\qquad
 r\gg_\beta h^{-1/2}m^{-3/2+\beta}.
$$
