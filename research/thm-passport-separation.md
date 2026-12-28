---
id: T-PASSPORT-SEPARATION
status: proved
statement: "At degree d=m+1≥3 let D₁,D₂ be the bounds (1) of L-PASSPORT-DEGREE for two specified trees. For unequal squared thresholds their difference exceeds 2^(−B) in absolute value with B given by (2). Uniformly one may take O(d⁴·256ᵈ) bits. If the two parameters generate a field of degree n together, (2) holds with n in place of D₁D₂."
requires: [L-PASSPORT-DEGREE, T-HEIGHT-DENOMINATORS, L-HEIGHT-CONJUGATES, T-TREE-FACTORS]
---

# Comparison by degree and absolute values at all places

[Fixed orders](main-fixed-order.md) · [Structure](main-structure.md) · [L-PASSPORT-DEGREE](lem-passport-degree.md) · [T-HEIGHT-DENOMINATORS](thm-height-denominators.md) · [L-HEIGHT-CONJUGATES](lem-height-conjugates.md) · [T-TREE-FACTORS](thm-tree-factors.md)

Set
$$
       A_d=\operatorname{lcm}(1,\ldots,d-1)^{7d},\qquad
       C_d=\lceil\log_2 A_d\rceil+228d+2 .
$$
For any retained solution the parameter $\xi=4\delta^2-2$
has $A_d\xi$ integral over $\mathbb Z$ and all conjugates
satisfy $|\xi|\le 1+\exp(152d)$. Thus for a passport of
bound $D$, with product $\mathcal H$ of degree $s\le D$,
$$
      A_d^s\mathcal H(Z)\in\mathbb Z[Z],\qquad
      \|A_d^s\mathcal H\|_1\le 2^{s C_d}.                    \tag{1}
$$
Indeed the scaled product is a product of linear factors
with algebraic integer coefficients, rational altogether.
Use the product of their coefficient sums and
$\log 2>2/3$. The latter inequality follows by integrating
the strict tangent bound for $1/x$ from one to two.

For two ordered trees with unequal parameters take
$E=\mathbb Q(\xi_1,\xi_2)$ and $n=[E:\mathbb Q]$.
The product over its $n$ embeddings of the images of
$A_d(\xi_1-\xi_2)$ is a nonzero integer. All factors have
modulus below $2^{C_d}$, so for the given embedding
$$
  |\delta_1^2-\delta_2^2|
   \ge \frac{2^{-(n-1)C_d}}{4A_d}
   >2^{-B},\qquad B=2+D_1D_2 C_d .                          \tag{2}
$$
The last bound uses $n\le D_1D_2$ and holds with $n$ replacing
this product. Approximations of the squared thresholds within
$2^{-B-3}$ each decide exact equality by the cutoff $2^{-B-1}$.
One needs only the two ordered words to compute the budget
in (2), with no field computation.

For the uniform estimate, $\log A_d=O(d^2)$. In fact for
$k\ge1$ the ratio of the least common multiples through
$2k$ and $k$ divides $\binom{2k}{k}$. Each new prime power
in $(k,2k]$ contributes its prime in the binomial by the
factorial formula for valuations, with at most one power
per prime in that interval. Sum the logarithmic bounds
over powers of two and round up. Now use
$D_i\le d\,2^{4d-1-A-B'}$ for endpoint orders $A,B'$.

This gives an alternative to the [deformation precision](lem-tree-separation.md#a-uniform-comparison-precision).
For example, a separation smaller than $2^{-b}$ but nonzero
requires a joint field degree greater than $(b-2)/C_d$.
Neither the norm nor an upper bound on the field degree
prevents the difference from vanishing.
