---
id: T-CENTER-SEARCH
status: proved
statement: "In exp(O(log⁵(m+1))) bit time one can list a single family of m-leaf trees containing every maximizer of the moved height for every real center −1<x<1, even every tree within m⁻⁴ of the maximum at some center. For a rational center, one listed height to p bits costs poly(m,p,input length) bit operations."
requires: [T-CENTER-UNIFORM, L-INDEPENDENT-CHANGES, L-PATH-COUNT, L-CONSTRAINED-PROFILE, T-QUASI-SEARCH, L-INCLUSION, L-SPLIT-UPPER, L-TREE-GERMS, T-PROFILE, L-CYLINDER, L-HARMONIC-BITS, T-TREE-BITS, L-EVALUATE]
---

# A single short list for the entire segment of centers

[Fixed orders](main-fixed-order.md) · [Structure](main-structure.md) · [T-CENTER-UNIFORM](thm-center-uniform.md) · [L-INDEPENDENT-CHANGES](lem-independent-changes.md) · [L-PATH-COUNT](lem-path-count.md) · [L-CONSTRAINED-PROFILE](lem-constrained-profile.md) · [T-QUASI-SEARCH](thm-quasi-search.md) · [L-INCLUSION](lem-inclusion-motion.md) · [L-SPLIT-UPPER](lem-split-upper.md) · [L-TREE-GERMS](lem-tree-germs.md) · [T-PROFILE](thm-profile-search.md) · [L-CYLINDER](lem-cylinder-grid.md) · [L-HARMONIC-BITS](lem-harmonic-bits.md) · [T-TREE-BITS](thm-tree-bits.md) · [L-EVALUATE](lem-harmonic-evaluation.md)

The original center is zero. The following search over
the entire interval will let us compare the **functions**
that can take part in the upper envelope. Write $M_m(x)$
as in T-CENTER-UNIFORM and take $m\ge3$, the smaller
counts having a single tree.

## Two different probability targets

For fixed $-1<x<1$ and trial height $1\le b\le 2^{15}$
use
$$
 a_b=\frac12-\frac1\pi\arctan\frac{1+x}{b},\qquad
 b_b=\frac12-\frac1\pi\arctan\frac{1-x}{b}.
$$
At a tree's true tip these are the two probabilities for
$b=Y_P(x)$. The following estimate is uniform even when
one of the two derivatives in $b$ becomes very small:
$$
 A_P(h)\ge a_b-\epsilon,\quad B_P(h)\ge b_b-\epsilon
 \quad\Longrightarrow\quad Y_P(x)\ge b-2^{36}\epsilon.        \tag{1}
$$
Only $b>Y_P(x)$ needs consideration. In passing from the
true tip to $h$, the probability that decreases has lost
at most $\epsilon$. By [the factor-two comparison](lem-inclusion-motion.md#how-far-can-the-common-tip-be-from-balance)
the other has increased by at most $2\epsilon$.
Thus both target increments are at most $3\epsilon$,
whereas $(a_b+b_b)'\ge 2/(\pi(4+2^{30}))$ in this range.
This proves (1).

Take $k=80+12\lceil\log_2 m\rceil$, $\epsilon_0=2^{-2k}$.
Use the cut, trial slit grid, local tests and states of
[T-PROFILE](thm-profile-search.md) with $p=k$. The
two-leaf tree is mandatory. The true tip of every such
tree lies in the [permitted tip range](lem-harmonic-evaluation.md#a-uniform-range-and-modulus-for-the-tip)
by [L-TREE-GERMS](lem-tree-germs.md).
For the unconstrained search clip at denominator sum
$2^{100k}$, retaining at least two leaves. At the **old**
true tip, the clipping losses in each individual probability
are at most $2^{-4k}$ by the [fixed-tip estimate](lem-split-upper.md#escaping-past-the-larger-child)
and the [same tail sum](thm-profile-search.md#truncations-at-even-cap).
Thus (1) bounds the loss in height by $2^{36-4k}$.

On the $b$ grid of step $\epsilon_0$ replace the two
top-site lower bounds by rational approximations to
$a_b-4\epsilon_0,b_b-4\epsilon_0$ of error at most
$\epsilon_0/2$. For rational $x$ these are ordinary
rational computations in time polynomial in $k$ and
the length of $x$: one can halve the arctangent argument
by the half-angle formula before using its Taylor series.
Use exactly the same tighter and looser acceptance tests.
By [L-CYLINDER](lem-cylinder-grid.md#soundness) an accepted
path satisfies (1) with $\epsilon=7\epsilon_0$. Conversely
each permitted tree has an accepted path for a trial $b$
rounded down from its own height. Use the nearest allowed
tip grid point and the completeness margin of T-PROFILE.
The same statement holds for a clipped tree at a trial
rounded down from its **unclipped** height by the two
fixed-tip losses just proved.

## Enumerating near winners

The greatest accepted score at count at most $m$ gives
an enclosure of width $2^{-k}$ for $M_m(x)$, by strict
refinement and $2^{36}\cdot7\epsilon_0+\epsilon_0<2^{-k}$.
Do the same at $m-1$ with the same $k$. Put $v=2m^{-4}$.
If the first lower endpoint $l_m$ minus the second upper
endpoint is at most $v+2^{36-4k}$, use all trees. This
occurs only at bounded $m$, uniformly in the center, by
[T-CENTER-UNIFORM](thm-center-uniform.md). Otherwise every
tree with $Y_P(x)\ge M_m(x)-v$ is inside the cut, by the
clipping estimate.

Use exact count $m$ with no further clipping and retain
all accepted paths for any tip and $b\ge l_m-v-\epsilon_0$.
The list contains this entire band. Every listed tree has
deficit at most $v+2^{-k}+\epsilon_0+2^{36}\cdot7\epsilon_0$,
which is $O(m^{-4})$. Count the distinct trees exactly as
in [T-QUASI-SEARCH](thm-quasi-search.md#the-actual-list-size).
Indeed [the comparison of two pairs](lem-independent-changes.md#comparing-two-interaction-sums)
is unchanged with $G=Y(x)$: the two mesh bounds and
the same comparison (3) of that proof follow uniformly
from T-CENTER-UNIFORM. The rest of [the path count](lem-path-count.md)
uses just this bound on independent choices. Use
[required or forbidden vertices](lem-constrained-profile.md)
to enumerate the distinct trees, since only the top score
in the outside test has changed.

Finally the velocity in [L-TREE-GERMS](lem-tree-germs.md)
gives $|Y'|\le2^{20}$ everywhere. In the formula
$y(x^2+t+1-2cx)/B(c)$ use $B(c)\ge(c-1)t$, $c\ge5$ and
$2\le y\le2^{15}$. The maximum has the same Lipschitz
bound. Take midpoints of an equal grid of step at most
$2^{-22}m^{-4}$ throughout $[-1,1]$. All the hypotheses
in the statement now follow by the triangle inequality:
any tree within $m^{-4}$ at any center is within $v$ at
a grid point. The grid size is polynomial in $m$. Taking
the union and removing duplicates still takes
$\exp(O(\log^5(m+1)))$ bit operations. One can instead
stream with duplicate tests by rerunning the earlier lists,
using polynomial working space.

## Individual heights at high precision

At rational $x$ use the [slit bisection](thm-tree-bits.md#bisection-without-an-inverse-modulus)
with the sign test for
$$
 (1-x)\cot(\pi A)-(1+x)\cot(\pi B).
$$
Use [L-HARMONIC-BITS](lem-harmonic-bits.md) for the two
probabilities. At the solution both are in $[1/4,1/2]$.
If a probability is certified outside this range it gives
the direction by monotonicity. Otherwise evaluate the
cotangents on $[1/5,4/5]$, allowing overlap for interval
error. The change in the absolute residual from zero is
the sum of the absolute changes of the two weighted terms.
At least one of the weights is at least one. Thus a residual
at most $\eta$ puts one probability within $\eta/\pi$
of its value at the solution and, by the factor-two comparison,
the other within $2\eta/\pi$. Recover $y$ using the sum of
the two unweighted cotangents, equal to $2/y\ge2^{-14}$
at the solution. A fixed number of guard bits therefore
suffices. The same stopping argument by the slit modulus
as in T-TREE-BITS also works. This proves polynomial bit
cost in $m,p$ and the input length of $x$ for a width
$2^{-p}$, uniformly in $x$.
