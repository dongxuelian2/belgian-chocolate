---
id: L-CONSTRAINED-PROFILE
status: proved
statement: "With k=80+12⌈log₂ m⌉, on the split cut of denominator sum at most 2^(100k), the exact-count m maximum of s subject to prescribed and forbidden splits can be enclosed to width 2⁻ᵏ, or emptiness detected, in exp(O(log³(m+1))) bit time, or in exp(O(log⁴(m+1))) bit time with polynomial space. At any score tolerance v=o(m⁻²) there is a certificate that all trees within v of the full maximum belong to the cut, successful for all large m."
requires: [T-PROFILE, L-CYLINDER, L-PROFILE, T-INCREMENT, T-TREE, L-SPLIT-UPPER, D-BALANCE]
---

# Constrained reachability and certifying the cut

[Fixed orders](main-fixed-order.md) · [T-PROFILE](thm-profile-search.md) · [L-CYLINDER](lem-cylinder-grid.md) · [L-PROFILE](lem-column-profiles.md) · [T-INCREMENT](thm-even-increment.md) · [T-TREE](thm-tree.md) · [L-SPLIT-UPPER](lem-split-upper.md) · [D-BALANCE](def-balance.md)

Let $0\le v=o(m^{-2})$ be rational, allowing polynomial
time in its bit length as an additional factor. Take a
ternary list on the cut (required, forbidden, free).

Use the sole tree when $m=1$. Otherwise write
$$
 s_m=\max_{|P|=m}s(P),\quad G_m=\tan^2(\pi s_m),\quad
 k=80+12\lceil\log_2 m\rceil,\quad \xi_0=2^{-k}.
$$
On the range of all tree scores the derivative of
$s\mapsto G=\tan^2(\pi s)$ is between $1$ and $2^{46}$ by
[the height bounds](lem-split-upper.md#an-effective-range)
and the one-leaf value. We will screen using $s$.

## Required and forbidden splits at a fixed count

Take the full cut $B=2^{100k}$ of
[T-PROFILE](thm-profile-search.md#truncations-at-even-cap).
This is polynomial in $m$, with a large exponent.
For an arbitrary prescription requiring some of its splits
and forbidding others, the maximum $s$ among **exactly** $m$
leaves satisfying these rules within the cut can be enclosed
to width $\xi_0$ in $\exp(O(\log^3(m+1)))$ bit operations by dynamic
programming. Using polynomial space instead costs
$\exp(O(\log^4(m+1)))$ bit operations. The empty case is detected.

Indeed a split is present precisely when its mediant is a
vertex of the final partition. For a required vertex discard
all allowable leaves containing it strictly inside. For a
forbidden vertex discard all leaves with it as either endpoint.
Apply the [same compatibility tests](thm-profile-search.md#matching-successive-intervals)
only to surviving intervals, including the outside pair.
Require exactly $m$ leaves by recording a count in the state.
No clipping is performed within the constrained search.

More explicitly, for a given trial slit and score the two
interface columns at a vertex take their entries from
[L-PROFILE](lem-column-profiles.md). The tests of
[L-CYLINDER](lem-cylinder-grid.md) still glue to a single
permitted array. Every allowed tree still has approximating
states satisfying the tighter tests at a grid tip near its
balanced one. Hence the greatest accepted trial score $b$
gives the same bounds
$$
        b-2\cdot2^{-2k}\le s_{\rm best}\le b+3\cdot2^{-2k}
$$
as in T-PROFILE, even with the truncation error omitted.
In particular nonemptiness gives some acceptance by the
positive one-leaf score and completeness. Any acceptance
itself includes a legal tree, so the empty case is exact.

The forward tables cost $\exp(O(k^3))$ operations in total as
in T-PROFILE, since recording the count gives at most a factor
$m+1$ in the number of states.

To keep polynomial space, decide reachability between two
states over a prescribed number of steps by guessing the
middle state **by exhaustive iteration** and testing the
two halves recursively, stopping at one edge. The path
length is at most $m$. One state can be generated in
polynomial space by the profile construction, and there
are at most $\exp(O(k^3))$ states over all vertices.
The [local test](thm-profile-search.md#local-tests) uses
$2^{O(k)}$ bit operations with polynomial space in $m$.
Thus the recursion has depth $O(\log m)$, with at most
$\exp(O(k^3))$ choices per level, all processed successively.
The outer grids, endpoints and interface states cost just
one further such factor. This gives $\exp(O(k^4))$ bit
operations for the polynomial-space version.

## A certificate for the full cut

First compute unconstrained intervals of width $\xi_0$ for
$s_m,s_{m-1}$ using T-PROFILE before the sine conversion.
Use its at-most budget and clipping error, justified by
[strict refinement](def-balance.md). The polynomial-space
version tries each permitted path length. Write $l_m$
for the first lower endpoint and $u_{m-1}$ for the second
upper endpoint. Test
$$
                l_m-u_{m-1}>v+2^{-4k}.                      \tag{1}
$$
If the test fails, return every $m$-leaf tree. This happens
at only bounded $m$ by [T-INCREMENT](thm-even-increment.md),
and the fallback can be streamed by the ordinary binary
tree recursion.

Otherwise, any $m$-leaf tree with $s(P)\ge s_m-v$ is wholly
inside the cut. If clipping removed any split it would give
a tree with at most $m-1$ leaves and loss at most $2^{-4k}$
in $s$ by T-PROFILE, contradicting (1).
In particular all [maximizing trees](thm-tree.md) are retained.
