---
id: F-GREEDY
status: computer-assisted
statement: "Starting at one leaf, always taking the single split of greatest balanced gain is unambiguous through 82 leaves and is suboptimal at 82. Thus no nested chain of maximizing trees exists through cap 164. The calculations also give δ₇₂*>0.98552611596 and δ₁₆₄*>0.98646008882."
requires: [T-TREE, T-TREE-FACTORS, L-TREE-BOX, L-CLOSURE]
---

# Why one best split at a time fails

[Structure](main-structure.md) · [T-TREE](thm-tree.md) · [T-TREE-FACTORS](thm-tree-factors.md) · [L-TREE-BOX](lem-tree-box.md) · [L-CLOSURE](lem-closure.md)

Start with one leaf. At every step try **all** one-leaf
refinements of the current tree and take the one with greatest
$s(P)$, equivalently least $D=4(1-\delta(P)^2)$ by the
[tree formula](thm-tree.md). Through 82 leaves there is a
unique choice at every step. At 82 leaves modifying just
the last two steps beats this rule.

Consequently no chain from the root can be optimal at **every**
size through 82. Such a chain would have to follow the unique
best child at each step. In particular no fixed priority list
of splits with nested optimal prefixes can solve every cap.
The [separate global comparison](thm-even-range.md#when-the-best-single-refinement-first-fails)
shows that 82 is the first failure and that the alternative
below is the unique winner there.

## Witness and comparison

Here are the successive inserted mediants, starting at size two.
Read each line from left to right.

~~~text
1/2 2/3 1/3 3/4 1/4 4/5 5/6 1/5 6/7 3/5
2/5 1/6 7/8 8/9 1/7 9/10 10/11 5/7 1/8 4/7
3/7 11/12 1/9 2/7 12/13 5/8 13/14 1/10 5/9 3/8
4/9 14/15 7/9 1/11 15/16 16/17 1/12 7/10 17/18 2/9
1/13 6/11 5/11 18/19 9/11 19/20 1/14 7/11 8/11 3/10
20/21 1/15 21/22 4/11 7/13 6/13 22/23 1/16 3/11 9/13
23/24 11/13 2/11 1/17 10/13 24/25 7/12 8/15 25/26 1/18
7/15 9/14 5/12 4/13 8/13 26/27 11/14 1/19 27/28 13/15
28/29
~~~

At the common prefix of size 80 replace $13/15,28/29$ by
$5/13,5/14$. The following entries are
$\lfloor 10^{18}D(0)\rfloor$ at the rational centers below.
In each case the error from center to solution is less than
$10^{-12}$ by the [second test](lem-tree-box.md#a-second-test-through-82-leaves).

| Size | Original path | Alternative |
|---:|---:|---:|
| 36 | 114953098991523731 | |
| 80 | 107729956203566167 | |
| 81 | 107658119672600700 | 107664084458829753 |
| 82 | 107587376668624271 | 107585972658427955 |

Thus the alternative is worse at 81 but wins by more than
$10^{-6}$ in $D$ at 82. The original tree at 36 and alternative
at 82 give respectively $\delta_{72}^*>0.98552611596$ and
$\delta_{164}^*>0.98646008882$ by squaring the bounds.
The [polygon rule](thm-tree-factors.md) specifies the corresponding
exact quasi-stable witnesses. [L-CLOSURE](lem-closure.md)
gives strict feasibility at the indicated rational parameters.

## Reproducing the integer calculation

Use [the equations and norms](lem-tree-box.md) and the
[polygon counts](thm-tree-factors.md#the-rule). Here $n=m-1$
is the number of interior vertices of the current child.
Letters $c_j=0,1,2$ stand for $K,H,L$, with multiplicities
$h_j$ and power $q$ at zero in $L$. Use scales

$$
S=10^{32},\qquad M=10^6,\qquad W=10^{24},
\qquad [z]=\lfloor Wz\rfloor/W .
$$

Every floor rounds toward minus infinity. Store decreasing
integer centers $X$ in units $1/S$. Start size two with $8S/5$.
At each subsequent insertion use the parent's final center
and the following seed. For an interior insertion between two
parameters insert the floor of their average. At the left end
prepend $\lfloor 3X_1/2\rfloor$ if $X_1\le8S$, otherwise use
the vector $F(X)$ below. At the right end append
$\lfloor2X_{\rm last}/3\rfloor$ if $25X_{\rm last}\ge3S$,
otherwise use $I(F(I(X)))$.

* $I$ reverses the order and replaces each $v$ by
  $\lfloor S^2/v\rfloor$.
* For $F$, put $x=X_1$, $w=\lfloor\sqrt{Sx}\rfloor$.
  Pair the vectors $(x,X)$ and $(X,X_{\rm last})$ componentwise.
  For each pair $(a,z)$ return
  $\max(a,z+\lfloor w\max(0,10z-x)/(9x)\rfloor)$.

### Ratios and derivative matrix

Put $A_j=X_j/S$, $A_{n+1}=0$, $g_j=A_j-A_{j+1}$.
Check $g_j>0$, $A_1<10^4$, $0<D<4$ and $R_i>0$.
Use exact rational values for $D,k,R_i$ from L-TREE-BOX.
To make an integer matrix $T$ approximating $M J$ use

$$
d_j=\left[\frac{h_j(-1,1,0)_{c_j}}{A_j}\right],
\qquad e_j=\left[\frac{h_j(0,-1,1)_{c_j}}{1+A_j}\right],
$$

indexing from zero in the triples. For row $i$ put
$\sigma(k)=(0,1,-1)_{k\bmod 3}$,
$s_k=\sigma(k-c_i)$ and $Q_i=(1+A_i)^2-DA_i$. Form

$$
\begin{aligned}
V_{ij}&=\left[\frac{s_{c_j}h_j}{A_j-A_i}\right]\quad(j\ne i),\\
V_{ii}&=\left[\frac{s_0}{1+A_i}\right]+
 \left[\frac{s_1(2(1+A_i)-D)}{Q_i}\right]+
 \left[\frac{q s_2}{A_i}\right]-\sum_{j\ne i}V_{ij},\\
b_i&=[-s_1 A_iD/Q_i],\\
T_{ij}&=\left\lfloor M g_j
 \sum_{l\le j}(V_{il}+s_0d_l+[b_i e_l])\right\rfloor .
\end{aligned}
$$

With all roundings removed the last line divided by $M$ is
exactly $J_{ij}$. Indeed $d_j,e_j$ are the logarithmic
derivatives of $k,D$ in the independent position variables,
and $b_i$ is the derivative contribution from $\log D$.
Changing relative gap $j$ moves just the first $j$ positions
with velocity $g_j$.

At a final center check $D<0.39$. Here the exact $|b_i|<1$
and $|e_j|\le82$ before rounding. Each rounded position derivative
in the sum has error at most $300/W$, including the $n+2$
possible terms in the diagonal. Consequently
$\|J-T/M\|_\infty\le 2n/M$ after cumulative summation, multiplication
by $g_j<10^4$ and the final floor.

### Inverse and steps

Make an approximate inverse by starting with $(T\mid M\,\mathrm{Id})$.
At column $j$ in order, bring a row of largest absolute pivot
among rows $j$ to $n$ to row $j$, breaking ties by smallest
current index. For nonzero pivot $v$ replace the whole pivot
row by the componentwise floor of $M$ times that row divided
by $v$. Subtract from every other row the componentwise floor
of its current column-$j$ entry times the new pivot row divided
by $M$. Write $B$ for the final right block.

Stop if $E=\max|R_i-1|\le10^{-19}$, checking
$D<0.39$ and

$$
\|B\|_\infty\le1000 M,\qquad
2(\|BT-M^2\mathrm{Id}\|_\infty+2n\|B\|_\infty)<M^2 .
$$

These give $\|I-(B/M)J\|_\infty<1/2$ and hence
$\|J^{-1}\|_\infty\le2000$ by the geometric series.
Otherwise form the column $a_i=\lfloor-2S(R_i-1)/(R_i+1)\rfloor$,
$z=\lfloor Ba/M\rfloor$, $d=\max(S,2\max|z_j|)$.
Replace the integer gaps $Sg_j$ by
$\lfloor Sg_j(d+z_j)/d\rfloor$ and recover $X$ by tail sums.
Recompute at this center.

### Finite checks

For each $m=2,\ldots,82$ run the test at all $m-1$ children
of the indicated prefix. Keep the smallest center value of
$D$ and check the displayed mediant. Repeat separately on the
two alternative steps. The original path gives the following
intermediate checks. The last column sums updates for all
children at that size.

| Size | Least $\lfloor 10^{18}D(0)\rfloor$ | Updates |
|---:|---:|---:|
| 10 | 151554792375765873 | 65 |
| 20 | 125884800950420231 | 141 |
| 30 | 117831313713611123 | 255 |
| 40 | 113692940979725859 | 374 |
| 50 | 111329319282655924 | 525 |
| 60 | 109748125278026129 | 677 |
| 70 | 108620845195063468 | 867 |
| 80 | 107729956203566167 | 1103 |
| 81 | 107658119672600700 | 1120 |
| 82 | 107587376668624271 | 1143 |

All 3,321 children pass in 37,342 updates, at most 32 each.
The maxima of $\lceil S E\rceil$, $\|B\|_\infty$ and
$\|BT-M^2\mathrm{Id}\|_\infty$ at termination are respectively
$9985048267221$, $49433074$ and $99529428113$. The least
difference between the two smallest **floored** entries at any
size $m\ge3$ is $45960782930$ at $m=28$. It exceeds the combined
rounding and box errors. The two alternative checks pass in 14
and 18 updates and give the entries of the comparison table.
No conclusion about an untested tree is used.
