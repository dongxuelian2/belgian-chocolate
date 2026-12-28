---
id: L-BAND-COUNTS
status: proved
statement: "Band masses and the square integral of the exterior inverse-square field satisfy (1) to (3). At resolution b the quantized count record (4) bounds the band mass of a difference by O(√(d/b)+R/b). Given a reference with band mass O(R/b) for that difference and k distance bands, all required records at resolution 2b cost O(bk) bits."
requires: [L-CUT-COUNTS]
---

# Refining approximate counts near a boundary

[Fixed orders](main-fixed-order.md) · [L-CUT-COUNTS](lem-cut-counts.md)

Use a bounded open interval $I$ and its two sets of
[distance bands](lem-cut-counts.md). A band $A$ of length
$r_A$ has distances between $r_A$ and $2r_A$ from the
nearer endpoint, allowing a fixed convention at equality.
Write $d_I(y)=\operatorname{dist}(y,\partial I)$ for
$y\in I$. For a finite list $X$ inside and a finite list
$Z$ strictly outside the closed interval put
$$
 q_I(X)^2=\sum_A\frac{(\#X_A)^2}{r_A^2},
 \qquad
 p_I(Z)^2=\int_I d_I(y)
             \left(\sum_{z\in Z}|y-z|^{-2}\right)^2\,dy.
$$
Here $X_A$ denotes restriction to the band. These two
quantities are used only for estimates. No quadrature
is needed in the algorithm.

## Exterior effects

Write $H(X,Z)=\sum_{x\in X,z\in Z}|x-z|^{-2}$. Then
$$
 \begin{aligned}
 H(X,Z)&\le C q_I(X)p_I(Z),\\
 \sum_j p_{I_j}(Z)^2&\le p_I(Z)^2
      &&\text{for disjoint open subintervals }I_j\subset I .
 \end{aligned}                                               \tag{1}
$$
Indeed the exterior sum varies by at most a factor four
on a band. Apply Cauchy–Schwarz with weights $r_A$.
The second inequality uses $d_{I_j}\le d_I$.
The triangle inequality for $p_I$ under concatenation of
lists follows from that of the integral norm.

For disjoint open intervals $I_i$ and lists $X_i$ inside
them one has
$$
 \sum_i p_{I_i}\!\left(\bigcup_{j\ne i}X_j\right)^2
                                  \le C\sum_i q_{I_i}(X_i)^2 .       \tag{2}
$$
In fact the matrix from L-CUT-COUNTS on the bands themselves
has entries $r_A r_B/\operatorname{dist}(A,B)^2$ for different
intervals, and zero otherwise. It is symmetric with bounded
row sums by the same integral comparison there at $b=1$.
Its product with the vector of counts divided by band lengths
dominates on each band $A$ the supremum of the exterior sum
times $r_A$. The squared vector norm thus bounds the left
side up to a constant. In particular
$$
 \sum_{i<j} H(X_i,X_j)\ll \sum_i q_{I_i}(X_i)^2 .             \tag{3}
$$
If needed first take finitely many bands and pass to the
limit by positivity.

## Counts in shorter intervals

Let $k$ be an upper bound on the number of bands that can
contain differences. Subdivide each of these bands into
$b$ equal bins $D$, taking $b$ a power of two. For a point
set $P$ let $n_D(P)$ be its count in $D$. For $R>0$ record
$$
 \left\lfloor n_D(P)/s_A\right\rfloor,\qquad
 s_A=\frac{r_A R}{b^2\sqrt k}
                 \quad(D\subset A).                        \tag{4}
$$
Take $k$ to be a square by rounding up. Thus rational $R$
and rational endpoints give rational tests, even if
$s_A<1$ and the count is effectively exact. Two sets
$P,Q$ with equal records have
$$
 q_I(P\triangle Q)
     \le 2\sqrt{d/b}+R/b,\qquad
 d=H(P\setminus Q,Q\setminus P).                            \tag{5}
$$
In a bin with $u,v$ differences in the two directions,
the portion $2\min(u,v)$ contributes at most $2\sqrt{d/b}$
to the norm over all bands. Indeed
$\sum_D uv b^2/r_A^2\le d$ and one uses Cauchy–Schwarz
on each group of $b$ bins. The remaining counts in $A$
sum to at most $b s_A$, giving at most $R/b$ in the
same norm. Exact counts at resolution $b$ give (5) with
the last term omitted.

Suppose a reference $Q$ satisfies $q_I(P\triangle Q)\le C_1R/b$.
To recover a list containing the record for $P$ at resolution
$2b$ and the same $R$, compute the record of $Q$ at $2b$.
The sum of absolute differences of the recorded integers
is at most
$$
  2bk+\frac{4b^2\sqrt k}{R}
           \sum_A \frac{\#(P\triangle Q)_A}{r_A}
         \le (2+4C_1)bk .
$$
Thus $O_{C_1}(bk)$ bits suffice for the choice of the
new record. Enumerate signed integer vectors of that
absolute sum or less by listing positive and negative
parts as weak compositions. This gives $\exp(O_{C_1}(bk))$
trials, with polynomial space in $b,k$ and the input
lengths. Each trial specifies just integer count ranges.
No closeness to the target is required of references
used in branches other than the successful one.
