---
id: L-PASSPORT-DEGREE
status: proved
statement: "Fix the two endpoint multiplicities A,B and the unordered lists of interior multiplicities of each color at degree d=m+1≥3. The number of simple complex solutions of the grouped coefficient system is at most the integer D in (1), at most d·2^(4d−1−A−B). Every tree with these data and every conjugate occurs among those solutions. Formula (2) counts multiplicities of heights in one rational polynomial."
requires: [T-TREE-FACTORS, L-TREE-SEPARATION, T-TREE]
---

# One arithmetic count for all orders of the interior marks

[Fixed orders](main-fixed-order.md) · [Structure](main-structure.md) · [T-TREE-FACTORS](thm-tree-factors.md) · [L-TREE-SEPARATION](lem-tree-separation.md) · [T-TREE](thm-tree.md)

## The passport and the variables

Use $u=(t+1)/(t-1)$ and write
$$
       \xi=4\delta^2-2,\qquad
       L=(u^2-\xi u+1)H+(u-1)K .
$$
In these coordinates the zero at infinity has multiplicity
$A$ and the pole at zero has multiplicity $B$. There is also
the simple zero at $1$. The reciprocal pair over the value
one consists of the roots of $u^2-\xi u+1$. The three colors
$0,1,\infty$ correspond to $K,H,L$. For each color $i$ and
multiplicity $j$ let $r_{ij}$ count the interior marks of
this type. These data together with $A,B$ are the passport.
In particular $\sum r_{ij}=d-2$. The three sums $\sum_j j r_{ij}$
are $d-A-1,d-2,d-B$ in that order.

Represent each group by a monic polynomial of degree $r_{ij}$
raised to the power $j$. For color zero and $j=1$, include
the free scale of $K$ by using an arbitrary polynomial of
degree at most $r_{01}$, even when this is just a scalar.
For color one include $\xi$ in its own additional group of
dimension and weight one. For the last color include $u^B$
as a fixed factor. Write $n_g$ for each group dimension and
$j_g$ for its weight. Thus $n_g=r_{ij}$ and $j_g=j$ for
ordinary groups, $n_g=r_{01}+1$ for the scale group, and
$n_g=j_g=1$ for the additional group. Omit empty groups.
Put $N_i=\sum_{g\in i}n_g$, so $\sum N_i=d$. The equations
are the $d$ coefficients below the monic top in the identity.

At the ordered point this is a square system with invertible
derivative by the [simplicity argument](lem-tree-separation.md#simplicity-of-the-selected-point).
The scale change is invertible since the leading coefficient
is nonzero. Passing from the positions to the monic factors
also has invertible derivative since the roots within each
group are distinct. We will use
$$
    D=\prod_i\left(N_i!\prod_{g\in i}
                       \frac{j_g^{n_g}}{n_g!}\right).        \tag{1}
$$

## A direct dimension argument

Let $F$ be the list of the $d$ coefficient equations. In the
nonnegative orthant of exponent vectors write $b_g$ for the
sum in the coordinates of group $g$. Every monomial of every
entry of $F$ lies in
$$
           \mathcal P=\left\{\sum_i\max_{g\in i}
                                b_g/j_g\le1\right\} ,
$$
taking an empty maximum to be zero. In fact each individual
term uses only one color. This last restriction saves the
multinomial coefficient for mixing the three colors.

For any $s$ distinct simple solutions take polynomials
$G_1,\ldots,G_s$ whose evaluations there form the identity,
for instance by interpolation in a separating linear form.
The polynomials
$$
                G_l F_1^{a_1}\cdots F_d^{a_d},
     \qquad 1\le l\le s,\qquad \sum a_i\le h
$$
are linearly independent. Evaluate a relation on the $s$
local branches of $F(X)=y$ near zero. The evaluation matrix
of the $G_l$ stays invertible, so all $s$ polynomials in $y$
vanish identically. Their supports before evaluation lie in
$(h+C)\mathcal P$ with $C$ fixed. Comparing dimensions and
taking Riemann sums gives
$s/d!\le\operatorname{vol}(\mathcal P)$.

To evaluate the volume integrate $\exp(-\sum_i\max b_g/j_g)$
over the orthant. By scaling the sublevel sets this gives
$d!\operatorname{vol}(\mathcal P)$. It factors by color. In
each color the sublevel of size $t$ has volume
$t^{N_i}\prod_{g\in i}j_g^{n_g}/n_g!$, a product of simplices.
This gives exactly (1), including the case of no variables
of a color.

The color factor is a term in the expansion of
$(\sum_{j\ge1} j z^j)^{N_i}$ with its power of $z$ removed,
except for the extra distinction between the two weight-one
groups of color one, costing a factor $r_{11}+1\le d$.
Using $z=1/2$, where the series sums to two, gives
$D\le d\,2^{d+\sum j_g n_g}=d\,2^{4d-1-A-B}$.

## Keeping the arithmetic multiplicities

Keep simple solutions of full degree with all the specified
distinct marks and their exact multiplicities, including the
simple point at $1$ and the two different simple roots of the
quadratic. Require the three fibers disjoint. These are
rational polynomial equalities and nonvanishings. Each such
solution has algebraic coordinates, for instance by the
[deformation argument](lem-tree-separation.md#a-univariate-bound-without-assumptions-on-other-solutions)
applied to each coordinate with the deforming power greater
than the maximum total degree. The finite retained set
$\mathcal S$ is invariant under conjugacy over the rationals.
Hence
$$
              \mathcal H(Z)=\prod_{X\in\mathcal S}
                                 (Z-\xi(X))\in\mathbb Q[Z].
                                                               \tag{2}
$$
Distinct ordered trees yield distinct solutions, since
sorting their factors recovers the entire ordered word.
In particular if $k$ trees in this passport share a height,
its minimal polynomial divides (2) to at least the $k$th
power. Across passports the corresponding minimal polynomial
must divide each of their products. This is a necessary
condition only. A conjugate need not have real ordered
factors, and no assertion of irreducibility or simple
projection to $\xi$ is used.
