---
id: L-BOX-INJECTION
status: proved
statement: "A continuous map from a closed d-box to real d-space, C¹ on the relative interiors of all faces of a finite rectangular grid, is injective if on each such piece every minor on s free columns and the first s rows is positive and bounds in magnitude all minors on those columns up to a common finite factor. If the first d−1 outputs coincide at two different points, their coordinate differences alternate strictly in sign, ending with the sign of the last output difference. The inverse estimate (1) holds for a single coordinate with a bounded weighted row in all initial inverse matrices."
requires: []
---

# Global injectivity from ordered derivative columns

[Structure](main-structure.md) · [Brouwer degree](../docs/REFERENCES.md#brouwer-degree)

Let $F$ be as in the statement. Include the full open grid cells
among the pieces under consideration. On each piece use just its
free coordinates in their original order. For each nonempty list
$J$ of $s$ such columns, in increasing order, require
$$
  \det (DF)_{[s],J}>0,\qquad
  |\det (DF)_{I,J}|\le C\det (DF)_{[s],J}
                     \quad (|I|=s),
$$
where $[s]=\{1,\ldots,s\}$ and $C$ works for the entire grid.
Derivatives need only exist tangentially on a proper face.
The positive minors can tend to zero at its edges.

## Changing the outputs

Take $V_{ij}=i^{j-1}$ for $1\le i,j\le d$ and
$H=V\operatorname{diag}(1,\epsilon,\ldots,\epsilon^{d-1})F$.
All minors of $V$ on its first $s$ columns are positive by the
Vandermonde formula. In the determinant on any $s$ rows and
columns $J$ of $DH$, expand by Cauchy–Binet. The term on
the first $s$ intermediate indices has the unique smallest
power $\epsilon^{s(s-1)/2}$. After removing this power and
the positive minor of $DF$, its coefficient is positive, and
all other terms together are bounded by a constant times
$\epsilon$ for $0<\epsilon<1$. Take one sufficiently small
$\epsilon$ for all sizes. In particular the principal minor
on any set of free indices is positive.

## Extending through the faces

Let $\pi$ clamp each coordinate to its original closed interval.
On all of $\mathbb R^d$ put
$$
                    L(x)=H(\pi x)+x-\pi x .
$$
The difference from the identity is bounded. On a full open
cell of the extended grid, columns outside the original box
are coordinate vectors, so the determinant is positive by
expansion on those columns. On every lower dimensional piece
the derivative restricted to its free coordinates and projected
onto the same coordinates is invertible by the same expansion.
This includes free coordinates outside the box.

Every fiber is countable. Its intersection with each relative
open face is discrete there by the inverse function theorem,
and each face has a countable base. The images of the lower
dimensional pieces have measure zero by local Lipschitz continuity
on each piece, using a countable compact exhaustion.

Suppose two distinct points map to $y$. Around them take disjoint
open balls with no preimage of $y$ on either boundary, possible
by countability. In each ball the Brouwer degree at $y$ is
positive. Indeed choose a full open cell point in the ball
arbitrarily close to the given preimage. Its image has an
open neighborhood in the image of the ball. In that neighborhood
take a value off all lower dimensional images and sufficiently
close to $y$ that the segment to $y$ misses the compact boundary
image. All its preimages in the ball are regular of positive
sign, and there is at least one. Apply the
[local count and homotopy rules](../docs/REFERENCES.md#brouwer-degree).

Now a single such regular value sufficiently close to $y$ must
have preimages in both balls. In a large ball containing both,
the degree at this value is one by the straight homotopy to
the identity, since the displacement is bounded. All preimages
have positive sign, a contradiction. This proves injectivity
of $L$, hence of $F$ on the closed box.

## When just the last output changes

Let $x\ne y$ have the same first $d-1$ outputs. Every
coordinate must change. Otherwise restrict to the slice
fixing one common coordinate and apply the proved injectivity
statement to the first $d-1$ outputs on this smaller box.
For $d=1$ the sign assertion is immediate.

Fix any $j$. In the change of outputs retain the first
$d-1$ Vandermonde columns and replace the last column of
$V$ by $(-1)^{d-j}e_j$. The full determinant is positive
by expansion, so the same small-parameter proof gives positive
principal minors on all grid pieces. Adding $\lambda x_j$
to the $j$th transformed output for any $\lambda\ge0$
preserves this property, since each changed principal
determinant gains $\lambda$ times a smaller positive
principal minor. The clamping and degree argument therefore
still gives injectivity. The two transformed values differ
only in coordinate $j$. If
$$
      (-1)^{d-j}(F_d(x)-F_d(y))(x_j-y_j)\le0,
$$
one of these nonnegative additions would make them equal.
This proves the strict alternating signs, including for points
on different grid faces.

## An inverse estimate at the boundary

Let $w$ be a continuous function of coordinate $x_j$ alone,
$C^1$ on each open step. On each grid piece take any ordered
list $J$ of $s$ free columns including $j$ and write
$M=(DF)_{[s],J}$. Assume that
$$
     |w'(x_j)|\ \| (M^{-1})_{j,*} \|_1\le 1
$$
where the row is indexed by the original column label.
Then on the whole box
$$
                 \|F(x)-F(y)\|_\infty
                      \ge |w(x_j)-w(y_j)|.                 \tag{1}
$$

Indeed $F-v w$ for every fixed vector $\|v\|_\infty<1$
still satisfies the hypotheses. Each affected initial
determinant is multiplied by
$1-w'(x_j)(M^{-1})_{j,*}v_{[s]}\ge1-\|v\|_\infty$.
For any other minor on these columns, expansion of the
change at column $j$ uses minors of size $s-1$ with
column $j$ omitted. Each is bounded by a constant times
the corresponding initial minor on those columns. The latter
is the absolute cofactor in the last row of $M$ at column $j$.
After multiplication by $|w'|$ it is bounded by $\det M$
by the inverse hypothesis. This includes size one with
the empty determinant one. Thus the new minor ratios are
bounded. If (1) failed, choosing
$v=(F(x)-F(y))/(w(x_j)-w(y_j))$ would contradict injectivity.

There is a signed version at opposite corners. If the
first $d-1$ differences have modulus strictly below
$|w(x_j)-w(y_j)|$, the last output difference has
the sign of $x_d-y_d$ and modulus at least that
bound. In fact remove the differences from those first
outputs with the same perturbation, setting $v_d=0$.
Apply the sign rule above to the changed map and (1)
to the original one.
