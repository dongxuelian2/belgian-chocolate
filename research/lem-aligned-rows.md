---
id: L-ALIGNED-ROWS
status: proved
statement: "Take rows under the two scaled mesh bounds, of excess o(1) for J_G at R tending to infinity. Align arbitrary Farey intervals of parent denominators q,r and mediant x for which (q,r)/(R w(x)^(1/4)) tends to u(a,b), with a,b,u positive. On the common limiting grid for a,b, every row obtained at a smaller u refines every row obtained at a larger u. In particular absence of the marked split at the smaller u and presence at the larger u are impossible. Either grid can be reflected."
requires: [D-BALANCE, D-FLAT, T-OPTIMAL-MESH, L-RESPONSE, L-PRICE-TRANSFER, L-CONTACT-COST, L-RELATIVE-HITS, L-ARM-PRECISION]
---

# Comparing two decisions at the same limiting ratio

[Structure](main-structure.md) · [D-BALANCE](def-balance.md) · [D-FLAT](def-flat-capacity.md) · [T-OPTIMAL-MESH](thm-optimal-mesh.md) · [L-RESPONSE](lem-boundary-response.md)

[L-PRICE-TRANSFER](lem-price-transfer.md) · [L-CONTACT-COST](lem-contact-cost.md) · [L-RELATIVE-HITS](lem-relative-hits.md) · [L-ARM-PRECISION](lem-arm-precision.md)

Use $G=\tan^2(\pi s)$ and the cost
$$
 J_G(P)=\frac{G_\infty-G(P)}{\mu}+|P|,\qquad
           R^4=\Phi'(s_\infty)/\mu,\quad \Phi(s)=\tan^2(\pi s).
$$
The two sequences to be compared can have different sizes,
prices and locations. On each, assume $R\to\infty$, excess
$J_G-\min J_G=o(1)$ and both mesh bounds. Thus in denominators
divided by $R$, $W(p,r)=1/(pr(p+r)^2)$ is bounded above on
leaves and bounded below by a positive constant on splits.

Mark any interval of the full Farey tree, whether or not
reached by the row. Write $v,v'$ for its two endpoints,
$q,r$ for their respective denominators and $x$ for its
mediant. We allow either orientation. Fix $a,b>0$ and suppose
$$
             \frac{(q,r)}{R w(x)^{1/4}}\longrightarrow u(a,b),
                     \qquad 0<u<\infty .                     \tag{1}
$$
Here $w$ is the [positive response density](lem-boundary-response.md#the-density).
Use the local scale $H=u R w(x)^{1/4}$. Measure distances
from $v$ towards $v'$ in units $H^{-2}$ and divide
denominators by $H$. The two mesh bounds still hold, with
possibly different fixed constants.

## The common grid

Label a rational by its primitive integer coefficients
$(i,j)$ in the basis of the two endpoint columns, using
positive denominator. The determinant of this basis is a
unit. Its limiting scaled denominator and coordinate are
$$
             d=ia+jb>0,\qquad z=\frac{j}{a d}.                \tag{2}
$$
Indeed these formulas are exact before passage to the limit
with $a,b$ replaced by $q/H,r/H$. The orientation has
already been chosen in the coordinate. The marked edge
runs from 0 to $1/(ab)$. Adjacent columns have determinant
of magnitude one. Their sum gives the mediant.

On a bounded window there are only finitely many possible
leaf labels, uniformly along the sequence. To see this,
let a leaf have length $l$, midpoint $y$ and smaller
denominator $p$ in the new units. The leaf bound gives
$l\ll p^{-2/3}$. By the determinant inequality the
endpoint of denominator $p$ is either $v$ or at distance
at least $1/((q/H)p)$ from zero. Hence
$$
                l\ll (1+|y|+l)^{2/3},\qquad
                l\ll (1+|y|)^{2/3}.                         \tag{3}
$$
Thus leaves meeting a bounded window have bounded endpoints
and their denominators are bounded below. Both global ends
tend to infinity in distance since $v$ has denominator
comparable to $R$ and is interior.

If an endpoint in the window had scaled denominator
$D\to\infty$, its creating split would have smaller
parent denominator $p\ll D^{-3}$ by the split bound.
That parent lies at distance $1/(pD)$ from the endpoint
and at least $1/((q/H)p)$ from zero, which is impossible.
The bounded denominators and coordinates bound $j$ and
then $i$ in (2).

Pass to a subsequence successively on bounded windows.
The limiting leaves form a locally finite row on the whole
line. Every fixed finite group of its leaves is present
with the same labels eventually. Distinct finite labels
remain distinct by their determinants. All finite Farey
edges in (2) occur as potential edges in the original grid
for large indices, since the orientation and positive
denominators persist and their endpoints are then inside
the unit interval. In particular the leaves in two limits
on this grid do not cross. If one leaf is split by the
other row, its whole subdivision is a finite tree. These
statements also follow by transferring any finite test
of the labels to one ordinary Farey tree.

## Cost of changing a finite patch

For a finite collection of disjoint leaves and prescribed
finite subdivisions let $\Delta$ denote the decrease in
flat capacity upon doing all the subdivisions. Include
the exterior leaves up to distance $L$ and take $L\to\infty$.
This defines a difference without assigning a finite
capacity to the infinite row. For a change of $h$ splits
we have the tests
$$
 \begin{array}{ll}
       \Delta\le u^4 h &\text{when adding them to the limit row},\\
       \Delta\ge u^4 h &\text{when deleting them from the limit row}.
 \end{array}                                                   \tag{4}
$$
In the second line $\Delta$ is still the capacity of the
coarse configuration minus that of the fine one.

Here are the error estimates justifying (4). In a bounded
patch all changes are legal on the corresponding original
rows. They keep the mesh bounds with fixed enlarged constants,
since the finitely many scaled denominators converge to
positive numbers. By the [price transfer](lem-price-transfer.md#a-difference-estimate)
the error in using the scaled fixed-tip loss for such a
test is $O(h/R^2)$. To remove the distant disks from the
comparison, the difference in savings is bounded by the
mass hitting a changed old disk and a distant disk. This
follows by writing both savings as indicators for losing
an old hit, using the larger of the two local disk sets.
For either the physical or flat problem the
[pair estimate](lem-contact-cost.md#contacts-and-all-the-other-disks)
bounds this error by a constant for the patch times
$$
                \sum_{|y|>L}\frac{l^2}{|y|^2}
                             \ll L^{-1/3}.                   \tag{5}
$$
Indeed on a dyadic band of radius $D$ the total length is
$O(D)$ by disjointness and (3), and the maximum length
is $O(D^{2/3})$. This is uniform before taking limits.
It also proves existence of the flat difference and its
continuity under eventual agreement on bounded windows
with the same tail estimate.

For fixed $L$ the remaining block has physical length
$O_L(H^{-2})$ at distance $\gg R^{-1}$ from the global
ends. By [L-RELATIVE-HITS](lem-relative-hits.md) the
scaled fixed-tip difference is the flat difference in
the new units times
$$
                      R^4 w(x)/H^4=u^{-4}
$$
up to $o(1)$. Enlarge the measuring block to include
$x$ if necessary. Flat capacities of these finite rows
converge by [continuity](def-flat-capacity.md).
Take $L$ avoiding the limiting midpoints and then let it
increase. Since the original priced excess tends to zero,
the two signs of the test give (4).

## An absence on the cheaper row

Take limits $A,B$ on the same grid with $u_A<u_B$.
Index the leaves of $A$ which are subdivided in $B$ by
$i\in D$. Write $y_i,l_i,h_i$ for the midpoint, length
and number of splits added there. We will show $D$ empty.

First, the $l_i$ are bounded. Otherwise along a sequence
in $D$ the smaller endpoint denominator $p$ tends to
zero by $l_i\le p^{-2}$. The corresponding incident
leaves in the two limits have lengths
$$
      l_A p^{2/3}=(24/\pi^2)^{1/3}u_A^{4/3}+o(1),\qquad
      l_B p^{2/3}=(24/\pi^2)^{1/3}u_B^{4/3}+o(1).             \tag{6}
$$
To justify the use of [L-ARM-PRECISION](lem-arm-precision.md),
for each successive pair take original rows far enough out
that the finite labels, lengths and denominators agree up
to relative errors tending to zero, and the physical points
are within $o(1)$ of their respective marked mediants.
This is possible for each finite window separately. In
the original estimate the product of the length in $R^2$
units and the scaled denominator to power $2/3$ tends to
$(24/(\pi^2w))^{1/3}$ at the corresponding vertex.
Changing to $H$ multiplies the product by $(H/R)^{4/3}$.
Continuity and positivity of $w$ give (6). It contradicts
$l_B<l_A$.

The split bound on $B$ gives $l_i\gg1$ since
$W\le l_i^2/4$ in the common units. Hence the $y_i$ are
uniformly separated. Also $h_i\ll1$ since $l_i$ is bounded
above and below and the split bound forces both denominators
to stay in a compact positive range. Indeed their product
is $1/l_i$ and their sum is bounded. The same bound on
the sum at a descendant split, together with addition of
denominators, bounds the depth.

## Two cuts through the differences

For any finite $S\subset D$ add the indicated subdivisions
to $A$ or delete them from $B$. Use (4) for both rows.
With $h=\sum_{i\in S}h_i$, the savings satisfy
$$
 \begin{split}
 (u_B^4-u_A^4)h
    &\le \Delta_B(S)-\Delta_A(S)\\
    &\ll \sum_{i\in S,\ j\in D\setminus S}|y_i-y_j|^{-2}.
 \end{split}                                                   \tag{7}
$$
For the upper bound first coarsen $B$ on $D\setminus S$.
The saving for $S$ can decrease by at most the mass hitting
old disks of both groups. The pair bound gives the stated
sum since the lengths are bounded. First coarsen finitely
many intervals and then use (5). The resulting background
outside $S$ has obstacles containing those of $A$, since
all the disagreements in the other direction remain.
That can only decrease the saving, by the same hit
description or submodularity. This proves (7).

Take $S$ given by $|y_i|\le L$. By separation, a point
at distance $d$ from the nearer end contributes at most
$O(1/(1+d))$ to the sum over the outside. Thus (7)
first gives $O(\log(2L))$ points inside. Next average
the cut radius uniformly in $[L,2L]$. Pairs in
$[-3L,3L]$ have probability at most $|y_i-y_j|/L$ of
separation. Their total expected cost is
$O(\log^2(2L)/L)$ by the first count and minimum spacing.
Points beyond $3L$ in absolute value cost $O(1/L)$ per
inside point by spacing. The average therefore tends
to zero. A single fixed member of $D$ would keep the
left side of (7) bounded below, a contradiction.

Consequently $A$ refines $B$ on the whole line. A split
present in the second sequence but absent in the first
would be contained in a leaf of $A$ subdivided by $B$,
as is seen on the bounded window of the marked edge.
This proves the assertion.

The last two sections also apply to rows satisfying
(3) and (4) directly on the grid with the mesh bounds,
provided (6) holds whenever required. On a grid with a
positive lower bound for $d$ no long-leaf argument is
needed. This will apply to [periodic rows](lem-periodic-splits.md).
