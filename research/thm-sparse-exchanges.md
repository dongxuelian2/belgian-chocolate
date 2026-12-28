---
id: T-SPARSE-EXCHANGES
status: proved
statement: "For the height Y or Y² at any one center in (−1,1), all m-leaf trees within E=o(m⁻²) of the maximum number at most exp(O(log³(m+1)+(m⁴E)^(1/3))), uniformly. For each tree at most log₂ m points meet all open grid intervals admitting the local changes in (4) with sufficiently large interaction."
requires: [L-CUT-COUNTS, L-COUNT-ENTROPY, T-CENTER-UNIFORM, T-TWO-SPLIT-SIZE, T-OPTIMAL-MESH, D-BALANCE]
---

# A logarithmic set of points meeting all large local changes

[Structure](main-structure.md) · [Fixed orders](main-fixed-order.md) · [L-CUT-COUNTS](lem-cut-counts.md) · [L-COUNT-ENTROPY](lem-count-entropy.md) · [T-CENTER-UNIFORM](thm-center-uniform.md) · [T-TWO-SPLIT-SIZE](thm-two-split-size.md) · [T-OPTIMAL-MESH](thm-optimal-mesh.md) · [D-BALANCE](def-balance.md)

Fix the center and use $F=Y$ or $Y^2$ throughout. The
argument is uniform in the center, including zero where
$Y^2=\alpha^2$. Put $F_m=\max_{|P|=m} F(P)$, counting
leaves, and let $\mathcal A$ be the family with
$F(P)\ge F_m-E$ and $m$ leaves. Use large $m$ and
$0\le E=o(m^{-2})$. We prove
$$
   \log |\mathcal A|\ll
        \log^3(m+1)+(m^4E)^{1/3}.                 \tag{1}
$$
Only the comparison of heights on recombined trees needs
analysis. The counting argument does not require the choices
on disjoint intervals to be independently realizable inside
$\mathcal A$.

## Local comparisons

Write trees as sets of splits. By T-CENTER-UNIFORM all
members have the two mesh bounds of T-OPTIMAL-MESH at
scale $\sqrt m$. They lie between common lower and upper
ideals with the same bounds up to constants. In fact a split
has $W\ge c/m^2$ and every split with $W>C/m^2$ is required,
by decrease of $W$ down the tree. This also verifies the mesh
bounds for every legal tree between their intersection and
union, regardless of its count.

For a split $e$ let $x_e$ be the midpoint of its parent
interval in $[0,1]$. For disjoint sets of differences write
$$
   H(A,B)=\sum_{e\in A,\ f\in B}|x_e-x_f|^{-2}.
$$
By [T-TWO-SPLIT-SIZE](thm-two-split-size.md) at $R=\sqrt m$
and [T-CENTER-UNIFORM](thm-center-uniform.md), in this range
$$
 c_0 H(P\setminus Q,Q\setminus P)
 \ \le\
 m^4\big(F(P\cup Q)+F(P\cap Q)-F(P)-F(Q)\big)
 \ \le\ C_0 H(P\setminus Q,Q\setminus P).                  \tag{2}
$$
In passing from scaled to ordinary distances there is a
second factor $R^4$. All mixed comparisons below are between
legal trees in this range.

A useful consequence concerns two separate regions where
the local split sets can be switched independently, also
allowing their local intersections and unions. The change
in the gain of replacing $A$ by $A'$ in the first region
when $B$ is replaced by $B'$ in the other has modulus at most
$$
                C_0 m^{-4} H(A\triangle A',B\triangle B').    \tag{3}
$$
Split each replacement at the local intersection. On the
resulting at most four nested rectangles apply (2), keeping
all further regions fixed. Each pair in (3) is counted once.

## Intervals admitting two local changes

Fix a row $C\in\mathcal A$. Put $U=m^4 E$ and
$\ell=\log(2m)$. Use the grid of multiples of $m^{-2}$
in $[0,1]$. Call an open interval $I$ with grid endpoints
**marked for $C$** if it has the following witness.

There is an $m$-leaf tree $R$ between the two mesh ideals
such that every split in $C\triangle R$ has its whole
parent interval in $\overline I$. The counts of splits
by midpoint in every distance bin of [L-CUT-COUNTS](lem-cut-counts.md)
on $I$ agree for $C,R$, with a large fixed $b$. Write
$$
 h_I=\#(C\setminus R)=\#(R\setminus C),\qquad
 d_I=H(C\setminus R,R\setminus C).
$$
Require $d_I>AU$ for a sufficiently large fixed $A$, and
$$
 m^4\big(F(C\cup R)+F(C\cap R)-2F(C)\big)
                      \ge (c_0/2)d_I.                       \tag{4}
$$
The two new choices have $h_I$ more and $h_I$ fewer
splits respectively. The witness need not lie in
$\mathcal A$.

Take any pairwise disjoint marked intervals, one witness
for each. We claim all subset sums of their $h_I$ are
different. Otherwise cancel common indices, obtaining
signs $\sigma_I=\pm1$ on a nonempty subfamily $S$ with
$\sum_{I\in S}\sigma_I h_I=0$. Starting with two copies
of $C$, in the first use the local unions at positive
signs and intersections at negative signs. In the second
reverse the assignments. Both final trees have $m$ leaves.
The replacements can be combined since the changed parents
are in the respective closed intervals and have positive
length. No changed splits from different intervals can be
comparable in the ancestor order.

Write $X_I=C\triangle R$ for each witness. By (3) successive
replacements in the two trees together lose at most
$$
 2 C_0\sum_{\{I,J\}\subset S} H(X_I,X_J)
                  \ll b^{-1}\sum_{I\in S} d_I               \tag{5}
$$
in units of $m^{-4}$ relative to adding the two gains
in (4) separately for each interval. The last bound is
(2) of L-CUT-COUNTS, which permits arbitrary disjoint
intervals and a different pair in each. Take $b$ large
enough that at least $(c_0/4)\sum_{I\in S}d_I$ remains.
For $A>8/c_0$ this is greater than $2U$, impossible by
the choice of $C$. The subset sums are distinct, as
claimed. They range from zero to at most $m-1$ since
the deletions are disjoint subsets of $C$.

## Recording at most logarithmically many points

There are at most $\log_2 m$ pairwise disjoint marked
intervals for $C$. Consequently at most this many points
meet **all** its marked intervals. To see this, choose an
interval with earliest right endpoint among those left.
Place a point in the middle of the grid step just before
that endpoint and remove all intervals containing the
point. All remaining intervals begin at or after the
chosen right endpoint. Iterate, obtaining disjoint
chosen intervals. This uses the common finite grid.

Encode $C$ by recording the chosen grid steps. Treat
each chosen step as one cell, using the intervening gaps
and the two end gaps as the other cells. Omit any
zero lengths. At each interior cut record whether it
is a vertex of the tree, and if not, the open Farey
leaf containing it. In each cell record the counts of
split midpoints in all distance bins as above.

There are $O(\ell)$ cells. The cut data and each grid
position take $O(\ell)$ bits since all denominators are
polynomial in $m$ by the mesh bounds. There are only
$O(\ell)$ potentially occupied bands per cell since every
nonzero distance from a split midpoint to a grid point
is at least an inverse polynomial. With fixed $b$ each
cell therefore costs $O(\ell^2)$ bits, or $O(\ell^3)$
in all. This is a bound on the size of a code. Its use
does not require an efficient algorithm for finding
the marked intervals.

Take any two rows $C,P$ with the same record. Every
differing split has its parent contained in a single
closed cell. Indeed a cut strictly inside that parent
forces the split if the cut is a common vertex. For
a cut in a common open leaf the split is either present
in both or absent in both, by nesting of Farey intervals.
Thus all differences have midpoints in open cells, and
the local choices can be combined independently at the
same count, also allowing local unions and intersections
when the count may change. No difference lies in a
chosen grid step, since changed parents have length
$\gg 1/m$ by the lower bound on $W$ and
$W\le(\text{parent length})^2/4$.

For each cell put
$$
 \begin{split}
 d_I&=H((C\setminus P)_I,(P\setminus C)_I),\\
 X_I&=(C\triangle P)_I,\qquad
 B_I=\sum_{J\ne I}H(X_I,X_J).
 \end{split}
$$
Use subscripts for restriction by split midpoint.
Take $R$ equal to $C$ except for using the local choice
of $P$ on $I$. Replacing the choice of $C$ by that of
$P$ in the exterior of $P$ gains at least $-E$, since
the tree before that change has count $m$ and $P$ belongs
to $\mathcal A$. By (3) transferring to the exterior of
$C$ gives
$$
             m^4(F(R)-F(C))\ge -U-C_0 B_I.                  \tag{6}
$$
Adding (2) gives the left hand side of (4) at least
$c_0 d_I-U-C_0 B_I$. No open gap cell is marked since
it avoids all the chosen points. Hence, including
the grid steps where $d_I=0$,
$$
                   d_I\ll U+B_I.                            \tag{7}
$$
The implied constant is independent of $b$. Sum over
the cells, use (2) of L-CUT-COUNTS to absorb the sum of
$B_I$ for sufficiently large $b$, and obtain
$$
 H(C\setminus P,P\setminus C)\le\sum_I(d_I+B_I)
                               \ll U\ell .                  \tag{8}
$$
If $U=0$, one record already determines the tree.

## Distributing the residual error

For $U>0$ use a **new** uniform partition into
$K=\lceil\ell^2\rceil$ cells. Keep the previous record
and add the cut data and distance-bin counts for this
partition. No refinement relation is needed. These extra
records cost
$$
 O\big(K\ell+K\log^2(2+U\ell)\big)
                      =O(\ell^3+U^{1/3})                    \tag{9}
$$
bits. Indeed use a common reference in each previous
class. By (8) there are only $O(\sqrt{U\ell})$ changes
in either direction, so even a large count needs only
$O(\log(2+U\ell))$ bits as a difference from the reference.
Stop the bands at either end with a single terminal bin
of length less than $1/(1+C_5\sqrt{U\ell})$ for a large
absolute $C_5$. This takes $O(\log(2+U\ell))$ bands.
Equal counts on the terminal bin force identical choices
there since a single opposite pair there would violate
(8). Thus counts agree also in the full infinite list
of bins. The cut data cost $O(\ell)$ bits per cut as
before. For the last equality of (9) one may separate
$U\le\ell^{12}$ and $U>\ell^{12}$.

Take two members of this new class. Use $d_I,B_I,X_I$
now for the uniform partition, $r_I=\#X_I/2$ and
$v_i=\sqrt{d_I}$ for cell number $i$. Whenever a set $S$
of varying cells admits signs with $\sum_{I\in S}\pm r_I=0$,
$$
          c_0\sum_{I\in S}d_I
                     \le 2U+C_2\sum_{I\in S} B_I.            \tag{10}
$$
In the two original trees replace the local choices on $S$
by their union and intersection in the order given by
the signs. Compare the two gains on each cell using the
exterior of the first tree for both, at cost at most
$C_0 B_I$ by (3). Now (2) applies. In making the moves
successively the two exteriors change only by subsets of
the same difference lists, costing at most a further
$2C_0 B_I$ per cell. The final counts are correct, so
their total gain is at most $2U$ in the same units.
Here the loss allowance is paid just once for the pair.

In any family of varying cells take a largest subcollection
admitting such signs, allowing the empty one. Among those
left the positive $r_I$ have distinct subset sums, since
a collision after deleting shared indices would enlarge
the subcollection. Their sum is less than $m$, so at
most $\log_2 m$ are left.

The pointwise estimate we need is
$$
              B_I\le (C_3/b)v_i\sum_{j\ne i}
                                    \frac{v_j}{|i-j|^2}.    \tag{11}
$$
For neighbors apply the row-sum argument of L-CUT-COUNTS
to just the two cells, first dividing their two lists of
bin counts by $v_i$ and $v_j$ respectively. Their squared
norms in (1) there are now bounded by four. For cells at
index distance at least two, their physical separation
is at least $|i-j|/(2K)$ and the list sizes are
$O(v_i/(K\sqrt b))$, $O(v_j/(K\sqrt b))$ by that same
inequality and Cauchy–Schwarz. Zero entries have empty
lists and cause no division.

Among the varying cells take those with
$C_2 B_I\le c_0 d_I/2$. Apply (10) to a largest signed
subcollection of these cells. On that subcollection the
sum of $v_i^2$ is $O(U)$, hence the sum of $v_i$ is
$O(\sqrt{KU})$. There are at most $\log_2 m$ cells of
this family left. By (8) their $v_i$ sum to
$O(\sqrt{\ell\, U\ell})=O(\sqrt{KU})$ as well.
On every other varying cell divide (11) by $v_i$ and use
the reversed test. Summing and using the convergent
inverse-square series, their total is at most
$(C_4/b)\sum_j v_j$. A final fixed enlargement of $b$
therefore gives
$$
                        \sum_i v_i\ll\sqrt{KU}.              \tag{12}
$$
All choices of $b$ above can be made at the start.

Use [L-COUNT-ENTROPY](lem-count-entropy.md) on the sets
of split midpoints. Common points on cuts can be omitted.
Distinct Farey parents have distinct midpoints. Indeed
the midpoint of $[a/q,c/r]$ is $(ar+cq)/(2qr)$ in
lowest terms since $cq-ar=1$. Its reduced denominator
determines the parent length $1/(qr)$, hence both
endpoints. Thus (12) gives $\exp(O(U^{1/3}))$ possible
trees in each final subclass. Combining both stages of
count records gives (1).

The proof restricts the number of trees that can be
simultaneously close to the maximum. In particular the
subset-sum condition permits an isolated pair with a
single exchange.
