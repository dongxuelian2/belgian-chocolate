---
id: L-END-CROWDING
status: proved
statement: "Let two m-leaf trees within m⁻³ of the maximum squared height differ by h splits each. The number of exclusive parent midpoints within A/√m of an end is O(h^(2/3)+A²+A h^(2/3) m^(−1/6)) for A≥1. For the turn distances of L-RIVAL-DISTANCE, the sum S of nearest opposite distances on either side is Ω((h/m)^(7/6)), with minimum Ω(m^(−7/6) h^(−5/6))."
requires: [T-RIVAL-FANS, L-REMOTE-REPAIR, L-RIVAL-DISTANCE, T-LOCAL-ORDER, T-SPLIT-THRESHOLD]
---

# How many exchanges can use the ends of the partition?

[Structure](main-structure.md) · [T-RIVAL-FANS](thm-rival-fans.md) · [L-REMOTE-REPAIR](lem-remote-repair.md) · [L-RIVAL-DISTANCE](lem-rival-distance.md) · [T-LOCAL-ORDER](thm-local-order.md) · [T-SPLIT-THRESHOLD](thm-split-threshold.md)

Use two distinct rows in T-LOCAL-ORDER, with $h$ exclusive
splits on each side. Let $x_i$ be the midpoint of split
$i$ in physical coordinates and $e_i=\min(x_i,1-x_i)$.
At large $m$ write $\gamma=(h/m)^{2/3}=o(1)$.
For every $A\ge1$ we claim
$$
 \#\{i\text{ exclusive}:e_i\le A/\sqrt m\}
        \ll h^{2/3}+A^2+A\sqrt m\,\gamma .                  \tag{1}
$$
Moreover the first term is only needed for splits incident
to an end.

Indeed use the progression retaining zero. Its exclusive
incident steps number $O(h^{2/3})$ by (2) of T-RIVAL-FANS.
Every other split at this end is inside one of the cells
$[1/(j+1),1/j]$. For $x_i\le A/\sqrt m$ this requires
$j\ge\sqrt m/A-1$, whereas a split in the cell requires
$j\ll\sqrt m$ by the mesh bounds. Take $A\le\sqrt h$,
since otherwise (1) follows at once. Then the lower bound
tends to infinity. All these cells with splits are present
on both progressions by the early stop property in
T-RIVAL-FANS, or directly since the terminal neighboring
denominator at zero is comparable to $m^{2/3}$. On each
dyadic band $K\le j\le2K$, (5) of T-RIVAL-FANS with $q=1$
gives cost $O((1+K\gamma)m/K^2)$. Summing the geometric
bounds proves (1) there. The same argument applies at one.

## Nearest opposite distances

Take $i$ of one sign and $j$ of the other. Use
$$
 d_{ij}=|x_i-x_j|,\qquad \rho_{ij}=d_{ij}(e_i+d_{ij}),
     \qquad r_i=\min_j \rho_{ij},\quad S=\sum_i r_i,
     \qquad \Delta_i=m\min_j d_{ij}.
$$
The same $j$ minimizes both expressions for each $i$.
By (4) of L-REMOTE-REPAIR,
$$
                   \sum_i\Delta_i^{-2}\ll m^{-2/3}h^{5/3}.  \tag{2}
$$
Also $e_i+d_{ij}\gg m^{-1/2}$ by L-RIVAL-DISTANCE.
It follows that
$$
          \min_i r_i\gg m^{-7/6}h^{-5/6}.                   \tag{3}
$$
For all sufficiently large $h$ at least $h/2$ indices of
the chosen sign have $e_i\gg\sqrt{h/m}$. In fact take
$A=c\sqrt h$ in (1) with $c$ a small positive constant.
The last term is $c h(h/m)^{1/6}=o(h)$. For bounded
$h$, use the bound on $e_i+d_{ij}$ instead.
On this set of at least $h/2$ indices, (2) and
Cauchy–Schwarz give $\sum\Delta_i\gg m^{1/3}h^{2/3}$,
first summing the reciprocals and then the distances.
Consequently
$$
                      S\gg(h/m)^{7/6}.                      \tag{4}
$$

For later use put $B_h=\log(2h)+h^{2/3}m^{-1/6}$. Then
$$
             \sum_i r_i^{-1}\ll m^{7/6}h^{5/6}\sqrt{B_h}.    \tag{5}
$$
For nonincident splits, $e_i\gg m^{-1/2}$ by L-RIVAL-DISTANCE.
In dyadic bands of $\sqrt m\,e_i$ from a positive constant
up to $\sqrt h$, use (1) without the incident term. The
sum of $1/(m e_i^2)$ is $O(\log(2h)+\sqrt m\,\gamma)$,
and the contribution farther away is bounded since there
are only $h$ indices. Apply Cauchy–Schwarz with (2) to
$\sum m/(\Delta_i e_i)$. For incident splits the proof of
[L-RIVAL-DISTANCE](lem-rival-distance.md#a-free-interval-between-the-two-disks)
gives $\Delta_i\gg\sqrt m$ and $r_i\gg1/m$, costing
$O(mh^{2/3})$. This proves (5). All the estimates hold
for either choice of the starting sign.
