---
id: L-SYMMETRIC-TURN
status: proved
statement: "In residue characteristic p>2d or characteristic zero the product of the two free positions minus one has order at most d−1 at an ordinary zero. The same bound holds in the parameter s=q² at a shape 2 merger of equal weights at u=−1 with the three normalizing marks outside, if the two positions are either both outside or the merging pair."
requires: [L-LOCAL-BRANCHES, T-PRIME-TEST]
---

# Contact with inversion

[Fixed orders](main-fixed-order.md) · [L-LOCAL-BRANCHES](lem-local-branches.md) · [T-PRIME-TEST](thm-prime-test.md)

Here the three normalizing marks are $0,1,\infty$ in the
$u$ coordinate of T-PRIME-TEST. We compute orders over
an algebraically closed field of the indicated characteristic
in the family with the two positions $z_1,z_2$ over one
free. In characteristic zero the formal calculations
of L-LOCAL-BRANCHES apply unchanged. Write
$$
       t=(u+1)/(u-1),\qquad t_i=(z_i+1)/(z_i-1),
       \qquad S=t_1+t_2 .
$$
A product $z_1z_2=1$ corresponds to $S=0$, with a unit
factor near the positions considered. Inversion becomes
$t\mapsto-t$. In particular infinity is the simple zero
of the map in this coordinate.

## A parameter at the turn

In the ordinary case take as parameter $s$ the change
in the fourth branch value. To see that this is a local
coordinate, adjoin the turn and require the specified
value and zero derivative there. The resulting equations
are square, freeing the two simple positions and fixing
three source marks. At fixed fourth value the inverse
velocity of T-PRIME-TEST has no pole at the turn either.
The three fixed positions force it to vanish. This kills
the mark and scale motions, and the nonzero second
derivative kills the turn motion. Formal linear correction
gives the unique series with the given residual map.
If the turn is away from $t=0$ then $S$ has a simple
zero, by the velocity calculation of T-PRIME-TEST.
We may assume it starts at zero.

In shape 2 write $a$ for the common merging weight
and use $s=q^2$ from L-LOCAL-BRANCHES. The exchange
$q\mapsto-q$ interchanges the two marks by uniqueness.
The map, outside positions and sum $S$ thus have series
in $s$. Fix the three normalizations throughout, so
the two positions that merge at zero in the $t$ chart
have difference $q$ times a unit. Locally permute the
target to send their common label to zero and take
the $a$-th root $g$ of this new map as a power series
in $s,t$. Indeed one takes the monic quadratic of those
two positions times an $a$-th root of a unit, allowed
by the characteristic. At $(s,t)=(0,0)$,
$$
            g_t=0,\qquad g_{tt}\ne0,\qquad g_s\ne0 .
$$
The last assertion follows from the product of the two
positions, since their sum is $O(q^2)$ and their
difference has order one in $q$. There is a unique
critical point $t=c(s)$ of $g$ starting at zero. It
gives the extra turn over the Laurent series field,
since $g(s,c(s))$ has order one in $s$. In the ordinary
case use the map itself for $g$, with the same three
derivative properties.

The inverse velocity is unchanged by the target changes.
In either case it has zeros at the three fixed marks
$t=-1,1,\infty$ and at most a simple pole at $c(s)$
by the ramification count and the local factor rule.
Consequently
$$
       -g_s/g_t = B(s)\frac{t^2-1}{t-c(s)} .                \tag{1}
$$
The residue at $c(s)$ is a unit by the derivative
properties, so $B$ too is a power series unit.

## Odd coefficients

Suppose $S$ vanishes to order at least $d$.
Evaluating the velocity on the two marks and adding
gives
$$
 \left(S'/B-S-2c\right)(t_1-c)(t_2-c)
                       =(c^2-1)(S-2c).
$$
The coefficient on $2c$ after collecting these terms
is a unit at $s=0$, since $t_1(0)=-t_2(0)$ and
$t_i(0)\ne\pm1$. It follows that $c$ vanishes to order
at least $d-1$, and at least $d$ if the two positions
merge, since the product on the left then vanishes.
All symmetric expressions here are in $s$ even for
the merging pair.

If $s^l$ divides $c$ for $l=d-1$ or $d$, (1) gives
$$
          g_t\equiv \frac{t}{B(1-t^2)}\,g_s\pmod{s^l}.
$$
Inductively the coefficient of $t^{2i+1}$ in $g$ is
divisible by $s^{l-i}$ for $0\le i<l$. Indeed compare
coefficients of $t^{2i}$, using one $s$ derivative
on preceding odd coefficients and dividing by $2i+1$.
All those integers are units. Thus $g(0,t)-g(0,-t)$
vanishes to order at least $2l+1$ at zero. This also
holds for equality of the two values of the original
map $f_0$, in a regular target coordinate, since the
target changes back by a power and a projective map.

The homogeneous determinant comparing $f_0(t)$ with
$f_0(-t)$ has degree $2d$. For the merging pair the
order at zero alone is too high. Otherwise there are
also zeros at the two distinct nonzero $t_i(0)$ over
one. In both cases the determinant vanishes identically.
This would make $f_0$ invariant under the involution,
contradicting its simple zero at infinity. This proves
the bound, including exclusion of a component on
which the product stays one.
