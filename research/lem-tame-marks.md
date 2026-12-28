---
id: L-TAME-MARKS
status: proved
statement: "At p>d or with complex Laurent series and the order valuation, the valuation tree of the d+3 marks of L-THREE-FIBER-METRIC has precisely one of the three shapes below. If it has more than one branch vertex, reduction at each vertex of height zero gives a three-branch-value map with the specified merged or divided multiplicities. The unique vertex of positive height is trivalent."
requires: [L-THREE-FIBER-METRIC, T-HEIGHT-DENOMINATORS]
---

# Three possible shapes above large primes

[Fixed orders](main-fixed-order.md) · [L-THREE-FIBER-METRIC](lem-three-fiber-metric.md) · [T-HEIGHT-DENOMINATORS](thm-height-denominators.md)

Use the metric tree and notation of L-THREE-FIBER-METRIC.
Take $p>d$ or use the order valuation of complex Laurent
series, with residue field $\mathbb C$. In the latter case
all nonzero weight differences are units and the same
proof applies, omitting the comparisons with $p$. Work with the original branch vertices, without
subdividing at the projection of the extra turn. A ray is
specified by its fiber label and multiplicity.

1. There is a single vertex. All marks have separate
   reductions in coordinates at that vertex.
2. There is one vertex $X$ of height zero and a trivalent
   vertex $V$ of positive height. At $V$ are two rays of
   the same label $j$, of weights $a,b$. The list at $X$
   retains all other rays and replaces these two by one
   mark of label $j$ and weight $a+b$.
3. There are two vertices $X,Y$ of height zero with a
   trivalent vertex $V$ between them. The single ray at
   $V$ has some label $j$ and weight $a+b$, with $a,b>0$.
   At $X$ take its incident rays and one further mark of
   label $j$ and weight $a$. At $Y$ do the same with weight
   $b$. The two resulting degrees are positive and sum to $d$.

In cases 2 and 3 the reduced lists come from rational maps
over the residue field ramified only over $0,1,\infty$.
In case 3 the two bounded lengths have ratio $b/a$.

## The shape

On every unbalanced edge $e=0$, by a nonzero Laurent
coefficient of weight difference at most $d$. There are
no balanced edges by the [constant edge argument](thm-height-denominators.md#constant-edges),
which uses only the three fiber counts for that part.
Consequently the right hand side of (5) of
L-THREE-FIBER-METRIC vanishes. At least one vertex has
height zero by (4). There is at most one vertex of positive
height, and then it is trivalent. No two height-zero vertices
are adjacent, by affinity and the exclusion of balanced edges.

At a positive vertex $V$, let $j$ be the color achieving
the unique largest valuation of the three forms. Into an
incident ray the slope of $H$ is positive and equals the
multiplicity there. The ray must have label $j$ by the
constant pair of minimizing colors. Into an adjacent
height-zero vertex the slope is strictly negative.
The sum of these slopes is zero. Thus $V$ has one or two
rays and this gives precisely the stated shapes and
length ratio. In particular these assertions need no
choice of a stable model of the cover.

## The actual reduction

At a height-zero vertex put $z=(u-a)/b$ with $a$ a center
and $v(b)$ the level of the vertex. After a common scaling
the three homogeneous forms have integral coefficients and
all three have nonzero reductions. In fact their minimum
coefficient valuations are equal by $H=0$. Each linear
factor, scaled to have at least one unit coefficient, reduces
to the point of $\mathbb P^1$ representing its direction
at the vertex. This includes the direction to infinity.
Thus in any one direction the common factor to cancel has
order $\min_i M_i$. The three residual orders are zero or
a permutation of $(h,0,0)$, by (4) of L-THREE-FIBER-METRIC.
Here $h$ is the outward slope of $H$. Every incident
direction has $h>0$. In particular the reduced degree is
$n_X$ there and the incident directions give exactly
the reduced marks. The slopes computed at $V$ give the
replacement weights in cases 2 and 3. For case 3, the
excess on the $X$ side has weight $a$ at $X$, the analogous
weight at $Y$ is $b$, and $a+b$ is the weight at $V$.
This proves the list rule.

Every reduced map has degree $n\le d<p$, so is separable
and all its local degrees are prime to $p$. A degree $n$
map with $s$ distinct marks over the three values has total
ramification $3n-s$ there and $2n-2$ in all, by counting
the derivative as in characteristic zero. Thus $s\ge n+2$.
In case 2 there are exactly $d+2$ reduced marks. In case 3
their combined number is $d+4$, so both lower bounds are
equalities. This proves the three-value assertion.
