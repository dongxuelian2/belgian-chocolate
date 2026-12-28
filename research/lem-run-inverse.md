---
id: L-RUN-INVERSE
status: proved
statement: "For two different m-leaf trees within m⁻³ of optimal squared height with h exclusive splits each and r ordinary sign runs, consider their r-group box in increasing segment order. If the initial-minor and inverse hypotheses below hold with constant C, then the output distance in maximum norm is at least c^r h m⁻² (h^(1/6) m^(−7/6))^(r−1), for c>0 depending only on C and all large m. If all earlier output differences are smaller, the last difference has the sign of the last coordinate difference."
requires: [L-BOX-INJECTION, L-GROUP-OPENINGS, L-END-CROWDING, L-RIVAL-DISTANCE, L-SPACED-TURNS, T-TWO-SPLIT-SIZE, L-TURN-MONGE, T-LOCAL-ORDER]
---

# A quantitative inverse at two corners

[Structure](main-structure.md) · [L-BOX-INJECTION](lem-box-injection.md) · [L-GROUP-OPENINGS](lem-group-openings.md) · [L-END-CROWDING](lem-end-crowding.md) · [L-RIVAL-DISTANCE](lem-rival-distance.md)

[L-SPACED-TURNS](lem-spaced-turns.md) · [T-TWO-SPLIT-SIZE](thm-two-split-size.md) · [L-TURN-MONGE](lem-turn-monge.md) · [T-LOCAL-ORDER](thm-local-order.md)

Take distinct $P,Q$ in the family of T-LOCAL-ORDER and
$h=\#(P\setminus Q)=\#(Q\setminus P)$. Form a box as in
L-GROUP-OPENINGS from the $r$ ordinary sign runs of the
exclusive splits. The common base contains the two-leaf
tree for large $m$ by the mesh bounds. Order the coordinates
by increasing segment turn. The last one is the leftmost run
in the partition. Put $g=\log\alpha$.

Let $F$ be a vector of $r$ outputs with the qualitative
hypotheses of L-BOX-INJECTION on this box. For $s$ ordered
free coordinates $J$ divide the derivative columns of the
first $s$ outputs by their respective positive derivatives
$g_j$. Call the normalized square matrix $M$. Use the
following hypothesis on every grid piece, for every such
$J$ and $j\in J$, with segment turns $k_b$:
$$
       \|(M^{-1})_{j,*}\|_1
           \le C^r\prod_{b\in J\setminus\{j\}}
                                   |k_j-k_b|^{-1}.          \tag{1}
$$
We prove
$$
 \|F(P)-F(Q)\|_\infty\ge
      c^r h\,m^{-2}(h^{1/6}m^{-7/6})^{r-1},                 \tag{2}
$$
with the sign rule in the statement.

## Distances from one run to all the others

When coordinate $j$ is in the step of split $i$, use $r_i$
of L-RIVAL-DISTANCE, the minimum of $\rho_{il}$ over all
opposite splits $l$. On the entire free piece,
$$
             |k_j-k_b|\ge c_1 r_i\qquad (b\ne j)             \tag{3}
$$
for any other free coordinate $b$. For opposite groups use
the [lower bound between two turns](lem-rival-distance.md#a-free-interval-between-the-two-disks).
It remains valid independently of the number of other
partial openings. Indeed, first keep the completed steps
and close **all** partial openings, at the same radial tip.
The mesh bounds hold on this base as it lies between
the intersection and the union. The middle-third Green
function estimate in
[L-SPACED-TURNS](lem-spaced-turns.md#segment-distance-between-the-turns)
uses only this base. Opening all the cuts increases the
Green function there. Exits on the bottom over the patch
between the two disks, including on any new banks there,
are still between the indicated tips. The bracketing
between the intersection and union keeps the balancing
tip in the same compact range. Thus the constants are
uniform. For two groups of the same sign there is a
group of the opposite sign between them. Apply the lower
bound to that intermediate group, taking a limit from
an open step if it was fixed at a step end. The positions
of the two retained tips are continuous by the boundary
measure argument in L-GROUP-OPENINGS.

For a free coordinate $j$ define $g_j^0$ to be its log
height derivative with every other coordinate at its
minimum. Then $g_j\ge g_j^0>0$. This uses the positive
mixed derivative of [L-TURN-MONGE](lem-turn-monge.md#more-than-two-cuts).
For any finite number of cuts the proof of that formula
is unchanged. In each of the two varying directions all
other cut values are fixed, so their poles are absent
from the inverse velocity. The two-leaf inclusion in the
distortion argument holds for the full box. At a boundary
where another coordinate changes steps the same monotonicity
follows by first taking limits of increasing differences
of **values**, then differentiating in the retained free
coordinate. The integral of $g_j^0$ over each step is
$\gg m^{-2}$ by [the full gain estimate](thm-two-split-size.md#integrating-the-derivative)
on the two adjacent full rows with mesh bounds.

## Choosing the coordinate in the inverse estimate

For a single coordinate $j$ define the increasing function
$w$ by integrating
$$
                  w' = c_2^r\, r_i^{r-1}g_j^0
$$
on each step $i$ of this coordinate, concatenating the
pieces continuously. The integrals exist by continuity
and monotonicity of the log height through the ends.
On passing back from $M^{-1}$ to the unnormalized
inverse, row $j$ is divided by $g_j$. Since $r_i\le2$,
(1),(3) imply the [inverse hypothesis](lem-box-injection.md#an-inverse-estimate-at-the-boundary)
for a sufficiently small $c_2>0$. Hence both the norm
bound and the signed alternative hold with lower bound
$$
           c_3^r m^{-2}\sum_{i\text{ in run }j}r_i^{r-1}.
$$
Choose the run maximizing this sum. By L-END-CROWDING,
on even just one of the signs we have
$\sum_i r_i\gg(h/m)^{7/6}$. The power mean inequality
gives a sum of $(r-1)$st powers at least
$h(c_4 h^{1/6}m^{-7/6})^{r-1}$. Divide by $r$ to
bound the largest run, absorbing this factor into the
constant to power $r$. This proves (2).
