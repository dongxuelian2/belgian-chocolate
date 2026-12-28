---
id: L-THREE-FIBER-METRIC
status: proved
statement: "For a degree d rational function in characteristic zero with d+3 different marks over 0,1,∞, use the p-adic distance tree of the marks. The sum of the branch heights H of (1), repeated with weights valence minus two, after removing a largest copy is at most 3d times the maximum of e on the positive-mass vertices X of (4). On each such vertex e≤floor(log_p n_X) with positive integral n_X summing to d."
requires: []
---

# A valuation identity for three fibers and one extra turn

Work over the algebraic closure of $\mathbb Q_p$, using
$v(p)=1$. The same proof applies to Laurent series with
complex coefficients and the order valuation. In that case
replace the bounds on $e(X)$ at positive vertices by zero,
since every nonzero integer is a unit. Let $f$ have degree $d$ and suppose the three fibers
over $0,1,\infty$ together contain $d+3$ distinct points.
Give each point its fiber label and local degree. There is
one simple critical point $c$ outside the fibers, since their
total ramification is $3d-(d+3)=2d-3$. Here the total $2d-2$
also follows by counting the divisor of $df$ with the pole
orders corrected. Choose a coordinate $u$ with a mark at
infinity. Use relatively prime forms of degree $d$ and
dehomogenize them so $f=F_0/F_\infty$, $1-f=F_1/F_\infty$.

## A finite tree with rays

Draw a ray for each finite mark $a$, parametrized by
$-\infty<r<\infty$. Identify the positions at level $r$
for $a,b$ if $r\le v(a-b)$. The common end at $-\infty$
is the ray to infinity. Length is change in $r$ in absolute
value. The ultrametric inequality gives a tree, with all
original vertices of valence at least three. Each open edge
separates two nonempty sets of marks. The ray from infinity
towards $c$ leaves this tree at a point $c_0$, which may
subdivide one edge.

At $(a,r)$ evaluate a polynomial by
$$
       w\left(\sum b_j(u-a)^j\right)=\min_j(v(b_j)+jr).
$$
This is unchanged by replacing $a$ by an identified center,
by the binomial formula in both directions. It is additive
on products, by taking the least index achieving each minimum
in a product, and extends to rational functions. Put
$$
 \begin{split}
 H&=\max_i w(F_i)-\min_i w(F_i),\\
 e_i&=r+w\left(\frac{(F_j/F_k)'}{F_j/F_k}\right),
      \qquad\{i,j,k\}=\{0,1,\infty\},\\
 e&=\min_i e_i .                                             \tag{1}
 \end{split}
$$
All are continuous and piecewise affine. We have $e_i\ge0$
by differentiating polynomials and using the quotient rule.
The three differences $e_i-w(F_i)$ are identical by the
numerator of the quotient rule. Two of the $w(F_i)$ always
attain the minimum since $F_0+F_1=F_\infty$. Along an original
edge these valuations are affine, so a pair agrees throughout
at the minimum, and $H$ itself is affine. The $e_i$ and $e$
are affine there after subdivision at $c_0$, as also follows
from the divisor calculation below.

## The slopes

For an outgoing direction let $M_i$ be the total weight of
marks of color $i$ beyond it and $N$ the number of distinct
marks there of all colors. Write $\chi=1$ if $c_0$ is
strictly in that direction and zero otherwise. The slope
of $e_i$ is
$$
                        1+M_i-N+\chi .                        \tag{2}
$$
Indeed the logarithmic differential has simple poles at
marks of the other two colors, zeros of order weight minus
one at color $i$, and a simple zero at $c$. Towards a smaller
disk the slope equals one plus the sum of the differential
orders in that direction, by evaluating the linear factors.
The same rule holds towards infinity since the total order
is $-2$. At $c_0$ itself no direction in the tree counts $c$.

Write $\Delta$ for the sum of outgoing slopes. At every
point with $H>0$ the minimizing pair in (1) is locally fixed.
Summing (2) therefore gives
$$
               \Delta e=\operatorname{valence}-2
                                      -{\bf1}_{c_0}.          \tag{3}
$$
Here $\sum N=d+3$ and $\sum M_i=d$ for each $i$, summed over
directions. At $H=0$ a direction has weights
$(w,w,w)$ or a permutation of $(w+h,w,w)$ for $h>0$,
since the slopes of the differences of $w(F_i)$ are
differences of weights. Its slope for $H$ is $h$ in the
latter case. Thus
$$
          \Delta H=3n_X,\qquad
          n_X=d-\sum_{\text{directions}}\min_i M_i             \tag{4}
$$
at a point $X$ with $H=0$. At $H>0$ this sum of slopes
vanishes. The positive $n_X$ sum to $d$ by truncating the
rays, along which the final slopes of $H$ sum to $3d$.
Only branch vertices can have positive $n_X$.

Two elementary estimates on an open edge will be useful.
Use the coordinate $z=u-a$ on the annulus of radii on the
edge. In the Laurent series of
$z(F_j/F_k)'/(F_j/F_k)$ the constant coefficient is the
weight difference $M_j-M_k$ on the smaller disk side.
Indeed each simple fraction $z/(z-b)$ contributes one or
zero according as the pole is inside or outside. The two
geometric expansions converge at every interior radius,
and the valuation of the sum is the minimum over the
Laurent coefficients with their radius terms. This follows
also by multiplication by the finite product of denominators,
each with a unique minimizing term there.

* A nonzero difference therefore gives $e\le v(M_j-M_k)$,
  including at the ends by continuity. At any positive
  vertex in (4), some direction has difference $h$ with
  $1\le h\le n_X$, since the excesses for each fixed color
  sum to $n_X$. In particular $e(X)\le\lfloor\log_p n_X\rfloor$.
* When all weights are equal, the three constant coefficients
  vanish. None of the three valuations can be constant on an
  open subinterval, since locally the minimum uses only
  finitely many terms, all of nonzero slope. This applies
  to $e$ as well.

## Truncating the height

Take $H_R=\min(H,R)$ for $R>0$. Far out on each ray $H_R$
and $e$ are constant, the latter by the nonzero residue
at a mark. Truncate there. On this finite metric tree
$$
                   \sum H_R\Delta e=\sum e\Delta H_R .
$$
This is just summation over the linear pieces, both sides
giving minus the sum of length times the product of the
two slopes. The only positive contributions to $\Delta H_R$
are in (4), with all new corners nonpositive. Thus by (3)
$$
 \sum_{V}(\operatorname{valence}(V)-2)H_R(V)-H_R(c_0)
             \le 3\sum_{X:n_X>0} n_X e(X).                    \tag{5}
$$
Use for $R$ the largest branch height, with nothing to
prove if it is zero. Since $H_R(c_0)\le R$, deleting one
largest copy gives the claimed bound.

In particular the argument uses the single extra critical
point exactly once. Dropping that term from (3) would
incorrectly bound the largest height as well. No good
reduction hypothesis on the cover or on its marked points
is required.
