---
id: T-EXACT-BITS
status: proved
statement: "At cap n the exact threshold and a relaxed extremizer can be selected in 2^O(n) bit operations, with exp(O(n^(767/768) log n)) candidate trees. For width 2^(−p) the latter bound times poly(n,p) suffices, or independently poly(log(n+1)) exp(O(p³)). One tree to p bits costs poly(n,p)."
requires: [T-FIXED, T-POWER, T-PROFILE, T-TREE-BITS, L-TREE-SEPARATION, L-SPLIT-UPPER, T-COMMON, T-ODD-EQUALITY]
---

# Precision cost of the fixed-order procedure

[Fixed orders](main-fixed-order.md) · [T-FIXED](thm-fixed-order.md) · [T-POWER](thm-power-saving.md) · [T-PROFILE](thm-profile-search.md) · [T-TREE-BITS](thm-tree-bits.md) · [L-TREE-SEPARATION](lem-tree-separation.md) · [L-SPLIT-UPPER](lem-split-upper.md) · [T-COMMON](thm-common-selector.md) · [T-ODD-EQUALITY](thm-odd-equality.md)

We measure bit operations, including precision. An exact
answer can be a uniquely selected real algebraic system, with
one winning tree specified when the tree rule applies. The
procedure selects an actual maximizer even in the presence
of ties. It need not expand the answer into a minimal polynomial.

## Two bounds with a prescribed accuracy

Write $C_n=\exp(O(n^{767/768}\log(n+1)))$. For the even
orders run the [screen](thm-fixed-order.md#the-exact-selection)
with the [power bound](thm-power-saving.md#error-in-the-finite-search).
Generate its $C_n$ candidate trees and apply
[T-TREE-BITS](thm-tree-bits.md) to each. The maximum of their
lower bounds and the maximum of their upper bounds enclose
$\delta_n^*$ with the same precision. A winner by lower
bound realizes the requested accuracy. The eliminated trees
cost no evaluations. This proves a bit bound
$C_n\operatorname{poly}(n,p)$ for width $2^{-p}$.

For odd $n=2m+1$, at $m\ge10^{52}$ use the
[explicit plateau range](lem-split-upper.md#an-effective-range).
The same reduction works at any earlier order passing the
test of [T-FIXED](thm-fixed-order.md). All other orders admit
the direct [common selector](thm-common-selector.md), with
ordinary real elimination and root isolation followed by
refinement to $p$ bits. At bounded orders that costs polynomial
time in $p$ since only a fixed finite set of algebraic numbers
is needed. For example after isolating each by a square-free
polynomial, use bisection with rational sign tests. This is a
uniform asymptotic bound with a very large absolute constant
for these exceptional orders.

At small precision or for large binary input one can instead
use [T-PROFILE](thm-profile-search.md). The two algorithms can
also be run in alternating steps until one finishes. This gives
the smaller of the bounds

$$
C_n\operatorname{poly}(n,p),\qquad
\operatorname{poly}(\log(n+1))\exp(O(p^3))
$$

up to a constant factor, increasing $p$ to at least 16 when
necessary. They serve different ranges of the two inputs.

## Resolving equality

Use the same candidate generation. For $m$-leaf trees take
an integer $b$ such that $R\le 2^b$, from the
[separation bound](lem-tree-separation.md#a-uniform-comparison-precision).
We can take $b=2^{O(m)}$ by evaluating the bit-length upper
bound in that proof. Enclose the values of $\delta$ to
width $2^{-b-5}$ and square after intersecting with $[0,1]$.
The resulting intervals for $T=\delta^2$ have width at most
$2^{-b-4}$. At any common point of two such intervals their
true values must coincide. Disjoint intervals give the order.
This compares all returned values exactly, including ties.

The evaluations take $\operatorname{poly}(m,b)=2^{O(m)}$
bit operations per tree. Hence the total bit bound is $2^{O(n)}$.
The ordered systems of the winners give exact algebraic
descriptions of the witnesses. In the plateau range the same
witnesses work and [T-ODD-EQUALITY](thm-odd-equality.md)
describes the possible common factors. The bounded odd cases
use the same direct step as before. Alternatively the separate
[computer-assisted parity theorem](thm-parity.md) reduces every
$n\ge8$ to one even search and provides formulas for the
remaining odd orders.

The potentially exponential precision here comes from a
worst-case upper bound on the height and degree. During the
comparison one only uses the **number of bits** inferred
from those bounds. It is unnecessary to enumerate the
monomials of the deformation, the conjugates of the selected
roots or the excluded ordered trees. The exact bit bound is
singly exponential. Whether the whole search has subexponential
bit cost remains open.

For an alternative implementation see [T-CIRCUIT-SEARCH](thm-circuit-search.md).
It uses [short integer circuits](thm-tree-circuits.md) and
can keep the working storage polynomial within the same
bit-time bound.
