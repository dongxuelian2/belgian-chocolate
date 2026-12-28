---
id: L-CUT-COUNTS
status: proved
statement: "Consider a partition into intervals with adjacent length ratios between 1/2 and 2. On each half of each interval, divide every dyadic distance band from the endpoint into b equal bins. For a pair of rows with identical counts per bin, let Dᵢ be the sum of inverse squared distances of opposite differences within interval i. The interaction of the differences in i with all exterior differences is O(maxⱼ Dⱼ/b). The total between intervals is O(∑ Dᵢ/b), even without the length condition and with a different pair per interval."
requires: []
---

# Counting in distance bands at a cut

[Structure](main-structure.md) · [Fixed orders](main-fixed-order.md) · [Application](thm-sparse-exchanges.md)

Use finitely many disjoint intervals with positive lengths.
Endpoints can touch. In interval $I$ of length $L$, in the
half adjacent to each end take the bands of distances
$$
                  L2^{-j-1}<d\le L2^{-j},\qquad j\ge1.
$$
Allocate the midpoint just once and split each band into $b$
equal bins. Use any consistent assignment of points on the
bin boundaries. Points counted here lie in the open interval.

In $I$ take two finite sets with the same count in **each**
bin. For a bin $A$ write $a_A$ for the count in the first
set missing in the second. The reverse count is also $a_A$.
Let
$$
 D_I=\sum_{e\in +,\ f\in -}|x_e-x_f|^{-2}
$$
over the positive and negative differences in $I$.
One can also count labelled points at the same location
provided no opposite differences coincide. For $X_I$ the
unsigned list of differences, with $n_A=2a_A$ points in
bin $A$, we have
$$
                 \sum_{A\subset I} n_A^2/|A|^2\le 4D_I.     \tag{1}
$$
Indeed all opposite pairs within $A$ are counted. Below
one can enlarge $X_I$ by using a bounded number of such
lists together. In that case use the sum of their $D_I$'s
and a constant depending only on the number of lists in (1).

## Summing between disjoint intervals

For bins $A,B$ from different intervals put
$$
                 M_{AB}=\frac{|A||B|}{\operatorname{dist}(A,B)^2}.
$$
Set the other entries to zero. Write $d_A$ for the distance
of $A$ to its own interval's boundary, so $d_A\ge b|A|$.
Both bin lengths are at most $\operatorname{dist}(A,B)/b$
when $M_{AB}>0$. Consequently for any point $u$ of $A$,
$$
 \sum_B M_{AB}
 \le 9 |A|\int_{|v-u|\ge d_A}\frac{dv}{|v-u|^2}
 \le 18/b .
$$
Apply $2xy\le x^2+y^2$ to the symmetric sum with entries
$n_A/|A|$. By (1),
$$
 \sum_{I\ne J}\ \sum_{e\in X_I,\ f\in X_J}|x_e-x_f|^{-2}
                 \ll b^{-1}\sum_I D_I .                    \tag{2}
$$
In particular this works for different pairs on the various
intervals. No conditions on their relative lengths are needed.

## Around one interval

Now suppose the intervals partition $[0,1]$ and the lengths
of neighbors are within a factor of two. Put $D_*=\max_I D_I$.
For each $I$ of length $L$,
$$
  \sum_{J\ne I}\ \sum_{e\in X_I,\ f\in X_J}|x_e-x_f|^{-2}
                 \ll D_*/b .                               \tag{3}
$$
For the two adjacent intervals apply (2) just on these and $I$.
All remaining intervals are separated by at least $L/2$.
The number of changes in an end portion of length $r\le L$
of $I$ is $O(r\sqrt{D_I/b})$. In fact the bins meeting that
portion have total length $O(r)$ and maximum length $O(r/b)$.
Use (1) and Cauchy–Schwarz. The same estimate with $D_*$
therefore bounds the total number at distance at most $r$
outside $I$, on either side and for any $r>0$. Sum over
whole intervals there and at most one end portion on each side.
For distances from $I$ between $r$ and $2r$, with $r\ge L/2$,
the cost is thus $O((D_*/b)L/r)$. Summing geometrically gives (3).

In particular the singular kernel admits this estimate even
when two sets of differences come arbitrarily close across
a cut. Only integer counts and pair distances enter the proof.
