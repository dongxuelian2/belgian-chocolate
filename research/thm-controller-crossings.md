---
id: T-CONTROLLER-CROSSINGS
status: proved
statement: "Let different finite trees have equal balanced height. If their exclusive splits in ordinary mediant order have r sign runs, their two positive oriented controllers agree at most r−2 times on the positive real axis, counting multiplicities. When this bound is attained the tree taking the leftmost run has the smaller controller beyond all agreements. This applies to ties at every even cap."
requires: [L-BOX-INJECTION, L-GROUP-OPENINGS, D-FIBERS, T-TREE-FACTORS, T-LIFT-EQUALITY]
---

# Counting equal values of two controllers

[Structure](main-structure.md) · [L-BOX-INJECTION](lem-box-injection.md) · [L-GROUP-OPENINGS](lem-group-openings.md) · [D-FIBERS](def-three-fibers.md) · [T-TREE-FACTORS](thm-tree-factors.md) · [T-LIFT-EQUALITY](thm-lift-equality.md)

Give the splits only in $P$ one sign and those only in $Q$
the other. Omit the common splits and count runs in the
ordinary interval, without joining its ends. If $\alpha(P)=
\alpha(Q)$ and the trees differ, both signs occur by strict
refinement. Write $r\ge2$ for the number of runs.

At a common height, already $r-1$ prescribed controller
values at different positive arguments would force equality
of the trees. Repetitions are allowed if the corresponding
derivatives up to one less than each multiplicity are prescribed.
The result uses no bound on the degree difference and no
optimality hypothesis.

## Exterior data in the segment coordinate

Start from the intersection in split sets. Each leaf of the
intersection contains changes of only one sign. Thus the
$r$ runs, taken in reverse partition order, give $r$ ordered
groups of [L-GROUP-OPENINGS](lem-group-openings.md).
The base contains the two-leaf tree. The two given trees
are distinct corners of this box.

On $-1<z<1$ set
$$
                h(z)=-f(1/z)/z
$$
using the analytic value at zero. Use $g=\log\alpha$ and
$T=\alpha^2$. At a free opening with segment turn $k$,
divide the derivative column by the positive derivative
of $g$. Its entry for $g$ is 1. The entry for $h(z)$ is
$$
              A(z)+B(z)\frac{k}{1-zk},\qquad B(z)>0.          \tag{1}
$$
Indeed in [the velocity formula](lem-group-openings.md)
use
$$
 \frac{(T-ck)t-T(c+k)}{t-k}=ct+T-\frac{c(t^2+T)}{t-k}.
$$
At $t=1/z$ this gives
$$
 B(z)=-\frac{zc(t^2-1)(t^2+T)}{1+T}\frac{f'(t)}{t-c}.
$$
Both exterior rays give the stated sign. At $z=0$ the
value is $pc/(1+T)$ where $p>0$ is the leading coefficient
in $f(t)=p/t+O(t^{-2})$. The functions $A,B$ are common
to all columns. Their derivatives in $z$ on any fixed
compact subinterval are uniformly bounded on the entire
closed box and $B$ is bounded away from zero. This follows
from the exterior continuity in L-GROUP-OPENINGS, removing
the factor at the simple turn by analytic division.

## All initial minors

Choose $r-1$ sample arguments in $(-1,1)$ in nondecreasing
order, right after the first output $g$. For repeated arguments
use $h,h',h''/2!,\ldots$ there. For any $s$ ordered free
columns the first $s$ rows give a positive determinant.
For distinct arguments $z_1,\ldots,z_{s-1}$ the normalized
determinant equals
$$
 \left(\prod_i B(z_i)\right)
 \frac{\prod_{a<b}(k_b-k_a)\prod_{i<j}(z_j-z_i)}
      {\prod_{i,a}(1-z_i k_a)} .                          \tag{2}
$$
Subtract the first column from the later columns and expand
on the top row. Each remaining difference uses
$(k_a-k_1)/((1-z_i k_a)(1-z_i k_1))$. The Cauchy
determinant gives (2), also obtained by clearing denominators
and extracting the alternating factors. For repeated arguments
take divided differences within each equal block before
coalescing. This cancels exactly the within-block factors
of the second Vandermonde product. The formula for any
initial list of rows uses just that list.

In particular each of these minors bounds a positive
constant times $\prod_{a<b}(k_b-k_a)$. Every other minor
on the same columns is bounded in magnitude by a constant
times this product. Indeed all row functions in (1) and
the required $z$ derivatives have uniformly bounded
$k$ derivatives up to order $r-1$ on $[-1,1]$. Replacing
successive columns by the divided differences on the
initial segments of the column list extracts the product
and leaves bounded entries. Reinstating the derivative
of $g$ multiplies all these minors by the same positive
factor. The [closed-box lemma](lem-box-injection.md) now
gives injectivity of the sampled output map, including
at corners.

## Back to positive arguments

For the oriented triples of [T-TREE-FACTORS](thm-tree-factors.md)
take $z=(s^2-1)/(s^2+1)$ with $s>0$. By
[D-FIBERS](def-three-fibers.md), writing $f_i=f_i(1/z)$
on the right, one has
$$
 \frac{y_P(s)}{x_P(s)}-\frac{y_Q(s)}{x_Q(s)}
  =-\frac{s^2-2\delta s+1}{(s^2+1)(1-f_P)(1-f_Q)}
                                  (h_P(z)-h_Q(z)).
$$
The factor is nonzero even at $s=1$ and $dz/ds>0$.
Thus $r-1$ zeros with multiplicities would give identical
sampled data at the two corners, which is impossible.
[T-LIFT-EQUALITY](thm-lift-equality.md) applies this to
every pair of oriented relaxed even maxima.

Suppose now that there are exactly $r-2$ agreements.
Let $P$ take the leftmost run. Choose those agreements
as the first $r-2$ samples, repeating by multiplicity, and
put the last sample anywhere to their right. The first
$r-1$ outputs, including $g$, then agree. The last
opening coordinate is larger for $P$ by the reversal
of order. The [sign conclusion](lem-box-injection.md#when-just-the-last-output-changes)
therefore gives $h_P>h_Q$ at that last sample. Hence
$y_P/x_P<y_Q/x_Q$ to the right of all agreements.
The ordering reverses at each odd multiplicity and is
preserved at each even multiplicity.

At two runs the controllers are strictly ordered, in
agreement with [the cyclic comparison](thm-cyclic-marks.md).
At three runs there can be at most one agreement and it must
be simple. The stabilization problem leaves these controller
values free, so this test alone permits distinct equal-height
trees.
