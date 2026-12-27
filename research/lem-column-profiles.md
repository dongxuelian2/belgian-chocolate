---
id: L-PROFILE
status: proved
statement: "At dyadic height H of O(p) bits and an interior Farey vertex v of denominator at most 2^(100p), the two columns of L-CYLINDER on either side have a common list of exp(O(p³)) rational profiles independent of the rest of the partition. For each completion a profile approximates both true functions within ξ/16 at heights at least η/2."
requires: [L-CYLINDER, D-BALANCE]
---

# Compressing the data across a cut

[Order and accuracy](main-asymptotic.md) · [L-CYLINDER](lem-cylinder-grid.md) · [D-BALANCE](def-balance.md)

Take the [cylinder grid](lem-cylinder-grid.md) at fixed $H,p$ with $H$ dyadic of bit length $O(p)$.
For a vertex $0<v<1$ use columns
$x_-=(\lceil v/\tau\rceil-1)\tau$ and $x_+=x_-+\tau$.
Assume $v$ is a vertex of the completed partition. Both bottom
heights are at most $\sqrt\tau$ and both columns are farther
than $\eta$ from the slit. Above $\eta/2$ all their sites are
in the open domain. The difficulty is that the vertical line
at a vertex can run up a very narrow cusp.

## Reflection inside a hyperbolic ball

Put $P=10^4p$. At $z_0=v+iy$ with $\eta/2\le y\le Y$ set
$$
a(y)=\min(y,2^{-48},v+|y-H|),\qquad r=a(y)/2^{14}.
$$
Each of the two functions $U$ extends harmonically to
$|z-z_0|<r$ with absolute value at most two, agreeing on
the domain portion with $0<x<1$. In particular the radius
does not have to be divided by the requested precision. We
work in the logarithmic coordinate $z$ of L-CYLINDER.

Use the hyperbolic metric $|dz|/\operatorname{Im}z$ of
the upper half-plane. The ball about $z_0$ of hyperbolic
radius $2r/y$ contains the Euclidean disk of radius $r$
and is contained in the one of radius $8r$. For the first
inclusion use the straight segment and $r/(y-r)<2r/y$.
For the second, heights along a shortest path are at most
$y\exp(2r/y)$, so its Euclidean length is at most
$2r\exp(2r/y)$.

Suppose the ball meets a lower semicircle of base length
$\ell$. The endpoint $b$ on the side of $v$ has $|b-v|\le8r$
since $v$ is outside the open base. The height at the meeting
point is at least $y/2$, so the semicircle equation gives
$\ell\ge y^2/(32r)$. For the interior endpoint $b$ of
denominator $q$ the Farey rule gives
$\ell\le1/q\le\min(b,1-b)$. Thus $v,1-v\ge\ell-8r$,
and the ball is clear of the upper arcs and slit. Here we
first consider the lower bases in $[0,1]$. Other translates
cannot meet the ball since $8r<1$.

If there is no such arc, at most one upper arc can meet
the ball. The slit tip is outside since its distance is at
least $(v+|y-H|)/\sqrt 2$. For $y<2^{-18}$, if the slit
meets the ball it passes through it. It separates the
positive-$x$ portion in use from any upper arc there. For
$y\ge2^{-18}$ an upper arc at height at least $y/2$ has
horizontal distance at least $y^2/4$ from the nearer global
end. Thus it cannot meet the ball together with the slit.
In each case there is at most one relevant boundary. Reflect
across its hyperbolic geodesic after subtracting the constant
datum. A reflected point from the opposite side moves closer
to $z_0$, so stays in the ball. This follows by reflecting
the part of the geodesic segment up to its crossing with
the mirror, or by the perpendicular bisector property.
The extended values lie in $[-1,2]$.

In the remaining case all the relevant arcs are lower
semicircles and their datum is zero. The point $z_0$ is
outside all the closed half-disks. Starting anywhere in the
ball, as long as the point is inside an open half-disk,
reflect it across the corresponding arc. There is at most
one choice since the bases have disjoint interiors. Each
reflection strictly decreases the hyperbolic distance to
$z_0$. For endpoints $a/b,c/d$ its formula is
$$
 z\longmapsto\frac{(ad+bc)\bar z-2ac}{2bd\bar z-(ad+bc)} .
$$
The matrix has integral entries and determinant
$-(ad-bc)^2=-1$. The orbit of any fixed point $z$ under
such products has only finitely many points in the closed
ball. Indeed the image height is
$\operatorname{Im}z/|Cz+D|^2$ for bottom row $(C,D)$,
bounding both integers since the height is bounded below.
Bounded image modulus then bounds the top row in the same
way. Strict decrease therefore forces termination.

Use the value at the final point, changing sign once per
reflection. At a point of a final arc assign zero. In a
neighborhood of any starting point all the strict decisions
made before termination persist. If the final point lies
on an arc it is away from every other arc, so the last local
extension is just odd harmonic reflection across that arc.
This proves harmonicity throughout the ball, with absolute
value at most one in this case. The argument includes two
arcs approaching a common cusp arbitrarily closely.

## A partition-independent list

Cover the height interval by pieces with centers $y_j$ for
which $|y-y_j|\le r(y_j)/8$. For example start at $\eta/2$,
advance by $r(y_j)/8$ each time and shorten the last step.
There are $O(p)$ steps. Indeed $a$ is $1$-Lipschitz and
$\int_{\eta/2}^Y dy/a(y)=O(p)$ by bounding its reciprocal
by the sum of the three reciprocals. Here
$v\ge2^{-100p}$ and $Y=10^4p$. All centers and radii have
polynomial bit length by rational arithmetic, using a dyadic
$H$ of bit length $O(p)$. In particular $\tau<r(y_j)/8$.

In each piece use the variable
$w=(z-v-iy_j)/r(y_j)$ on the two columns. Then $|w|\le1/4$.
Use the harmonic expansion

$$
c_0+\sum_{k=1}^{P}(c_k\operatorname{Re} w^k+
                         d_k\operatorname{Im} w^k)
$$

up to an error at most $16\cdot 4^{-P}$ by the disk Poisson
formula. The coefficients have absolute value at most four,
by first taking the expansion on any smaller concentric disk
and passing to the limit. Include all coefficients on the mesh $2^{-P}$
in $[-4,4]$, independently on each piece and for each of the
two probabilities. Clip evaluated numbers to $[0,1]$. The
total pointwise error of the nearest choices is less than
$10\cdot2^{-P}<\xi/16$. For heights below $\eta/2$ specify
zeros on both columns. These sites, when present, are lower
stops and are never neighbors of nonstopped sites. The true
values at such sites are immaterial.

The two arrays so specified constitute one profile. There
are $O(p)$ pieces, $O(p)$ coefficients per piece and $O(p)$
bits per coefficient. This gives a list of $\exp(O(p^3))$
profiles constructible within the same bit bound, even writing
out all $2^{O(p)}$ entries of each profile by rational arithmetic.
Only $v,H,p$ enter this list. The algorithm never has to trace
the reflections.
