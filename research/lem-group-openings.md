---
id: L-GROUP-OPENINGS
status: proved
statement: "Starting at a tree containing the two-leaf tree, vary any finite number of disjoint ordered groups of lower attachments independently. The height and exterior map are continuous on the closed box and smooth on all open grid faces. In a free opening with turn k, the inverse velocity per unit log height is given by (1)."
requires: [D-BALANCE, T-TREE, L-VARIATION, T-SPLIT-INTERACTION, T-TREE-FACTORS]
---

# Moving several ordered groups of triangles

[Structure](main-structure.md) · [D-BALANCE](def-balance.md) · [T-TREE](thm-tree.md) · [L-VARIATION](lem-variation.md) · [T-SPLIT-INTERACTION](thm-split-interaction.md) · [T-TREE-FACTORS](thm-tree-factors.md)

Each group consists of a forest under some leaves of the
initial tree. The groups use disjoint sets of leaves, ordered
from **right to left** in the partition, hence from left to
right on the real segment. Within one group order the splits
parent first. On successive unit intervals in its coordinate
open one triangle at a time, by the
[left-starting cut](thm-split-interaction.md#two-cuts).
For example, for the positive cut value $\xi$ there take
$1/(1+\xi)$ as the fraction of this step completed.
The other groups vary independently. Each piece of the grid
has one moving tip in each free coordinate, on different
sides with distinct initial vertices.

Use the balanced radial tip, put $g=\log\alpha$, $T=\alpha^2$,
and let $c>1$ be the radial turn. Write $f$ for the rational
map in the segment coordinate. For an opening with turn
$k\in(-1,1)$ the derivative of $g$ is positive, and
$$
 -\frac{\partial f(t)}{f'(t)\,\partial g}
  = \frac{(t^2-1)((T-ck)t-T(c+k))}
          {(1+T)(t-c)(t-k)} .                              \tag{1}
$$
Here the derivative uses one free coordinate, keeping the
other cuts fixed. All turns of the free coordinates are
strictly ordered in the group order.

## The closed box

The [balancing argument](def-balance.md#balance-and-comparison)
and the [two-cut construction](thm-split-interaction.md#two-cuts)
apply verbatim to finitely many sides. A change of each tip
can affect exit only via a shrinking neighborhood of its
limit. Take the finite union of these neighborhoods. At
deletion retain the component containing zero. This gives
continuity of the balanced tip and the harmonic measures.
Shortening a cut strictly increases both target probabilities
at a fixed radial tip. Rebalancing preserves strict improvement.
Throughout the box $\alpha>3$ by the
[two-leaf bound](thm-tree-factors.md#why-there-is-exactly-one-solution-above-the-cutoff).

Reflection as in [T-TREE](thm-tree.md#from-a-tree-to-a-rational-map)
gives a rational map with exactly the open tips and $c$ as
its simple critical points off the three fibers. At a grid
face use the tree with the completed steps and omit deleted
triangles. Each cut is followed on both banks. Its sector
count at the initial vertex uses separate boundary copies.
The two segments outside the marks remain the upper arc
and the radial banks. In particular $f'<0$ to the left
of $-1$, and $f'(t)/(t-c)<0$ to the right of 1, with
the removable value at $c$.

For clarity, $f$ and all its derivatives converge locally
uniformly off the segment at face transitions. For a fixed
box, pass to a subsequence with fixed degree, converging
real marks and fixed multiplicities. The leading numerator
coefficient is determined by $f(i\alpha)=1$, so it also
converges to a finite nonzero value. The limit is rational
and can lose factors only on the segment. Every fixed open
subarc of the upper arc has convergent harmonic measure, so
the corresponding boundary position of each of its interior
points on $(-\infty,-1)$ converges by the Poisson formula.
The value map on this arc is fixed. Thus the limit and the
map of the limiting domain agree at infinitely many points
of that ray. This proves the assertion including at infinity
in its local coordinate. The radial turn also converges by
the harmonic measure of one bank.

## The free coordinates

With $j\ge1$ free cuts, the $j+1$ simple turns off the fibers
and the two fixed endpoints give dimension $j+1$ before
imposing the nonreal conditions by the
[jet calculation](lem-variation.md#local-constraints).
The two equations at $i\alpha$ have full rank, leaving
dimension $j$ when $\alpha$ varies. An inverse velocity
$-\dot f/f'$ grows at most linearly, vanishes at $1,-1$
and can have simple poles only at moving critical values.
If all lower values are fixed it is a multiple of
$(t^2-1)/(t-c)$, whose real part at $i\alpha$ is nonzero.
As the velocity there is $i\dot\alpha$, this forces zero.
The independent cut values therefore give smooth local
coordinates by the inverse function theorem. Continuity
of the marked positions on the open piece follows from
the same boundary measures, now including each separate
bank.

For one moving cut a stationary $g$ would give four zeros
$\pm1,\pm i\alpha$ with at most two poles and linear growth.
This is impossible for a nonzero velocity. Monotonicity
then gives the strict derivative sign. Per unit $dg$ the
value at $i\alpha$ must be $i\alpha$. Solving for the
linear numerator after removing the factors $t^2-1$ and
the two possible simple poles gives (1).
