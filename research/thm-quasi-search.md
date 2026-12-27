---
id: T-QUASI-SEARCH
status: proved
statement: "All m-leaf trees within E of the maximum squared height, 0≤E≤m⁻³ rational, can be listed with possible extra trees in exp(O(log⁵(m+1)+(m⁴ E)^(1/3)log³(m+1))) bit time times a polynomial in the input length, using polynomial space. In particular for E=O(m⁻⁴) the count and listing time are quasipolynomial. A certified threshold interval of width 2⁻ᵖ with an attaining tree takes exp(O(log⁵(m+1))) poly(m,p) bit operations."
requires: [L-PATH-COUNT, L-CONSTRAINED-PROFILE, T-PROFILE, L-PROFILE, L-CYLINDER, T-INCREMENT, T-TREE, L-SPLIT-UPPER, T-TREE-BITS]
---

# Quasipolynomial enumeration of all possible winners

[Fixed orders](main-fixed-order.md) · [Structure](main-structure.md) · [L-PATH-COUNT](lem-path-count.md) · [L-CONSTRAINED-PROFILE](lem-constrained-profile.md) · [T-PROFILE](thm-profile-search.md) · [L-PROFILE](lem-column-profiles.md) · [L-CYLINDER](lem-cylinder-grid.md) · [T-INCREMENT](thm-even-increment.md) · [T-TREE](thm-tree.md) · [L-SPLIT-UPPER](lem-split-upper.md) · [T-TREE-BITS](thm-tree-bits.md)

The number of paths in a graph of harmonic profiles might
be exponential because even one tree can have many certificates.
We first count the different trees at nearly optimal scores.
We then enumerate them by prescribing splits. Only the
constrained profile procedure of L-CONSTRAINED-PROFILE is needed
here. In particular this proof of the list size is independent
of cyclic ordering, the second term and the price estimates.

Use $s_m,G_m$ for the maximum of $s(P)$ and of
$G(P)=\tan^2(\pi s(P))$ on $m$ leaves. The latter is the
squared height. Put $\ell=\log(m+1)$ and
$$
          Q(m,E)=\exp\!\big(O(\ell^5+(m^4 E)^{1/3}\ell^3)\big).
$$
We give a bit algorithm for $0\le E\le m^{-3}$ rational.
Input reading and rational handling can add a polynomial
factor in the length of $E$. Set
$$
 k=80+12\lceil\log_2 m\rceil,\quad \xi_0=2^{-k},\quad
 v=E+2^{-60}m^{-8},\qquad B=2^{100k}.
$$
As in [L-CONSTRAINED-PROFILE](lem-constrained-profile.md), the derivative of
$G$ in $s$ is between $1$ and $2^{46}$ on the tree range.
The sole tree handles $m=1$.

## A uniform list cutoff

Use the [clipping certificate](lem-constrained-profile.md#a-certificate-for-the-full-cut)
with this $v$. Thus $l_m$ and $u_{m-1}$ are certified lower
and upper endpoints for $s_m,s_{m-1}$ at width $\xi_0$.
Require
$$
                 l_m-u_{m-1}>v+2^{-4k}.                     \tag{1}
$$
Failure occurs at only bounded $m$, uniformly in the allowed
$E$, by [T-INCREMENT](thm-even-increment.md). On failure use
all trees. Otherwise every tree within $v$ of $s_m$ lies in
the polynomial cut with split denominator sum at most $B$.
Every permitted leaf has length at least $B^{-2}$.

For the count it is useful to choose the exact list by an
acceptance rule. Use [T-PROFILE](thm-profile-search.md) with
precision parameter $k$, exact count $m$ and no clipping inside
the cut. Permit **all** its trial tips and all grid scores $b$
satisfying
$$
                   b\ge l_m-v-4\cdot 2^{-2k}.               \tag{2}
$$
Retain a tree if it has an accepted path for some such
trial, including the outside test. By
[completeness and soundness](thm-profile-search.md#output-and-bit-count),
applied separately to each tree, this list
contains every tree with $s(P)\ge s_m-v$ and includes
only trees with
$$
       s(P)\ge s_m-v-\xi_0-6\cdot 2^{-2k}.
$$
For completeness approximate the given tree's own tip and
round the smaller of its two true top values down to the
grid. Soundness uses the top constraint of
[L-CYLINDER](lem-cylinder-grid.md). In particular **every**
tree within $E$ of $G_m$ is present. For all listed trees
we have
$$
      0\le G_m-G(P)\le 2^{46}(v+\xi_0+6\cdot2^{-2k})
                       =:\epsilon=o(m^{-2}).                \tag{3}
$$
At $E=0$ this is less than $m^{-8}$.

## The actual list size

Fix a trial tip, a trial score as in (2), the first and last
leaves, and the two boundary states of the inner path.
Require the outside test to pass. At most two leaves can
be treated directly. For larger counts the remaining problem
is a path with prescribed ends and exactly $m-2$ edges in
the graph of [compatible successive intervals](thm-profile-search.md#matching-successive-intervals).
The number of states summed over all interior vertices is
$\exp(O(k^3))$ by [L-PROFILE](lem-column-profiles.md).
There are also only $\exp(O(k^3))$ choices of all fixed
data, including the outside states.

All the paths in this graph with the given ends and count
satisfy (3). Thus [L-PATH-COUNT](lem-path-count.md) with
minimum length $B^{-2}$ bounds their number of different
completed trees by
$$
 \exp\!\left(O\big((\ell^2+(m^4\epsilon)^{1/3})\ell^3\big)\right)
                  =Q(m,E).
$$
Summing over the fixed data is within the same bound.
This uses the spatial size of a leaf **only for counting**.
There is no enumeration of codes from that proof.

## Printing with no duplicate trees

Order all possible splits in the polynomial cut. At every
prefix of decisions on their membership, test whether a
path is still possible under (2) and these decisions,
using the [required and forbidden vertex test](lem-constrained-profile.md#required-and-forbidden-splits-at-a-fixed-count).
For this existence test one can use exactly the same fixed
rational local acceptance rule as in the graph for counting.
The constraints on splits only remove edges or outside
choices, so **every** successful test has a completion in
the list just counted. The tests use $\exp(O(k^4))$ bit
time each and polynomial space by the middle-state recursion
there.

Proceed depth first, pruning unsuccessful tests. At one
depth the different successful prefixes have disjoint
sets of completing trees. The depth is polynomial in $m$,
each successful test has at most two children to test and
a complete word gives just one tree. Thus the total number
of tests is polynomial in $m$ times the number of trees.
This proves the bit bound $Q(m,E)$ and polynomial space,
without a time charge for visiting all paths of one tree.

## Consequences

* At $E=0$, or even $E=Cm^{-4}$ for fixed $C$, the
  candidate count is $\exp(O(\log^5(m+1)))$. At $E=m^{-3}$
  it is $\exp(O(m^{1/3}\log^3(m+1)))$. In particular the
  number of exact ties satisfies the first bound at **every**
  size.
* Take $E=0$. Enclose each listed threshold to width
  $2^{-p}$ by [T-TREE-BITS](thm-tree-bits.md). Take
  the maxima of the lower and of the upper endpoints, and
  a tree attaining the maximum lower endpoint. By
  [T-TREE](thm-tree.md) this gives the required enclosure
  and tree in $\exp(O(\log^5(m+1)))\operatorname{poly}(m,p)$
  bit operations. The same method can screen to any finer
  tolerance in the same time including this precision factor.
* For exact output as one isolated real solution see
  [T-BIT-SELECTOR](thm-bit-selector.md). Merely reducing the
  number of candidates does not bound the precision needed
  to compare unequal algebraic heights.
