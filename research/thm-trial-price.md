---
id: T-TRIAL-PRICE
status: proved
statement: "For every η>0 the defect of Gₘ=max α² at a supporting or computed bracketing price μ is Oη(m^(−2−1180/7503+η)). The upper error in Gⱼ−Gₘ≤μ(j−m) is at most Oη(μ |j−m| m^(−3481/7503+η)) at all j, and the same two-sided bound holds for |j−m|≤m^(767/2501). At each large size m there are at least exp(c m^(767/2501)/log m) distinct m-leaf trees within O(m^(−2−1180/7503)/log m) of Gₘ."
requires: [L-MANY-TRIALS, T-PRICE-DEFECT, L-CHANGE-WINDOW, L-PRICE-SPLICE, T-LOCAL-PRICE, T-SPLIT-INTERACTION, T-TWO-SPLIT-SIZE, T-TREE-BITS, T-TREE]
---

# Repairing a price switch with nearly neutral steps

[Structure](main-structure.md) · [Fixed orders](main-fixed-order.md) · [L-MANY-TRIALS](lem-many-trials.md) · [T-PRICE-DEFECT](thm-price-defect.md) · [L-CHANGE-WINDOW](lem-change-window.md) · [L-PRICE-SPLICE](lem-price-splice.md) · [T-LOCAL-PRICE](thm-local-price.md) · [T-SPLIT-INTERACTION](thm-split-interaction.md) · [T-TWO-SPLIT-SIZE](thm-two-split-size.md) · [T-TREE-BITS](thm-tree-bits.md) · [T-TREE](thm-tree.md)

Take $G(P)=\alpha(P)^2$, $G_m=\max_{|P|=m}G(P)$ and
$V(\mu)=\max_P(G(P)-\mu|P|)$.
Use an exact supporting price or the first computed
bracketing price of T-PRICE-DEFECT. Write
$$
 D(j)=\frac{V(\mu)+\mu j-G_j}{\mu}\ge0,\qquad
 u=\frac{767}{2501},\quad s=\frac{3481}{7503},\quad
 \gamma=\frac{1180}{7503}=\frac{20}{39}u=s-u .
$$
Thus $\gamma>8/51$ and $s>118/255$. The estimates concern
the error relative to $\mu$ at this size. The error in
replacing $\mu$ itself by its leading asymptotic is separate.

## The change of count

At a count match the desired $D(m)$ bound follows immediately.
Otherwise take the two nested bracketing rows at
$R^4=\Phi'(s_\infty)/\mu\asymp m^2$, with normalized excess
$O(m^{-7})$ as in [T-PRICE-DEFECT](thm-price-defect.md#the-resulting-error).
Choose arbitrarily small $\epsilon>0$ and use the scaled
window length
$$
                        X=m^{49u/39-\epsilon}.
$$
This lies between $R^{1/2}$ and $R^{78/79}$ for large $m$.
By L-CHANGE-WINDOW the measure of changes has mass at most
$O_\rho(X^{39/49+\rho})$ in every such window for every
fixed $\rho>0$.

Apply the [cut argument](lem-price-splice.md#finding-a-cut-with-few-changes-on-all-scales)
within $X/2$ of the cut at the required count.
It gives a prefix of the changed leaves in midpoint order
whose count differs from $m$ by $h\ll_\rho X^{39/49+\rho}$,
and on which the mass within distance $d$ of the cut is
$O_\rho(d X^{-10/49+\rho})$ for every $d>0$.
Indeed use the displayed window bound for $d\ge X$,
and discard cuts covered by intervals exceeding the indicated
density for $d<X$ as in that proof. The
[interaction across this cut](lem-price-splice.md#the-cost-across-the-cut)
therefore costs
$$
        O_\rho(X^{-20/49+2\rho}\log m+m^{-10/39+\rho})
$$
in normalized price. The second term uses the global change
count in L-CHANGE-WINDOW for the transfer between prices.
The complementary prefix choice, meaning that only the
other changes are made, cannot beat the priced minimum.
This gives the same upper bound for the normalized excess
of the selected prefix.

Take $\rho$ small enough depending on $\epsilon$ that
$h=o(m^u/\log m)$. By the intermediate-row assertion of
L-MANY-TRIALS we can add or delete the missing count at
cost $O(hm^{-s})$. Hence for every $\eta>0$, on choosing
$\epsilon$ sufficiently small,
$$
                     D(m)\ll_\eta m^{-\gamma+\eta}.           \tag{1}
$$
In the computed bracket this also gives a polynomial-bit
construction. Enumerate the prefixes as in L-PRICE-SPLICE.
For each prefix test all individually legal insertions if
short, all terminal deletions if long. Rank by their
increments in $J_G$ computed to error at most $m^{-3}$ by
T-TREE-BITS and take the cheapest $h$, skipping prefixes
without enough moves. Distinct available leaf insertions
can all be performed together, as can distinct terminal
deletions. Submodularity bounds the cost by the sum of
the individual costs, so ranking to this precision costs
at most an additional $2h m^{-3}$ for the good prefix.
Select a final tree to this same precision in normalized
cost. The upper certificate remains the oracle upper bound
plus $\mu m$ in squared height, as in T-PRICE-DEFECT.
No computation of a phase or of $w$ is needed.

## Adjacent prices

For $j\asymp m$ start from a size-$j$ winner. The individual
row assertion of L-MANY-TRIALS gives, uniformly for positive
$h\le c m^u/\log m$ with a fixed sufficiently small $c$,
$$
                 D(j+h)+D(j-h)-2D(j)\ll h m^{-s}.           \tag{2}
$$
Indeed use $h$ of the cheap insertions in one trial and
$h$ of the cheap deletions in the other. The two linear
terms at the **same end price of this winner** cancel,
and that price is comparable to $\mu$. Use the best tree
at each new count.

For $0<|v|<c m^u/(2\log m)$, double $v$ successively
until its absolute value reaches this bound. Apply (2) at
$j=m+2^i v$ with $h=2^i|v|$ in each doubling. As in
[T-LOCAL-PRICE](thm-local-price.md#from-nonnegativity-to-a-bound-on-both-slopes),
the accumulated error in the quotient by $|v|$ is now
$O(m^{-s}\log m)$. At the end use nonnegativity of $D$.
For all larger $|v|$ use nonnegativity directly. Thus
$$
               D(m+v)-D(m)\ge -O_\eta(|v|m^{-s+\eta})
                     \quad(m+v\ge1) .                       \tag{3}
$$
Here (1) was used with a smaller exponent loss. The reverse
bound follows from (2) at $m$ and (3) at the opposite
offset up to $c m^u/\log m$. For offsets between this cutoff
and $m^u$, use the same prime denominator range in
L-MANY-TRIALS and widen its phase strips by a factor
$\log^2 m$. This gives $\gg m^u\log m$
moves at cost $O(m^{-s}\log^2 m)$ each. To verify this,
take $\gg\log^2 m$ disjoint strips of the original width
inside each of
$$
 [-3D_0\log^2m,-2D_0\log^2m],\quad
 [2D_0\log^2m,3D_0\log^2m],\qquad D_0=Q^{-1/30},
$$
in the coordinate $\theta-c(t)$ of L-MANY-TRIALS.
The count in that proof is uniform in the intercept.
All rounding errors remain $o(D_0)$, the lattice decision
is unchanged, and the extra factor in cost comes from the
larger displacement. Thus (2) with that logarithmic factor
holds throughout $h\le m^u$ and proves the stated two-sided
bound. Returning to $G$ in (3) gives the upper error in
the statement at every size.

## Many different competitors

At an exact winner of size $m$ take
$L=\lfloor c m^u/\log m\rfloor$ designated insertions and
as many deletions from L-MANY-TRIALS, paired arbitrarily.
For any subset of pairs perform both changes in each pair.
They are on disjoint branches, so these give $2^L$
different size-$m$ rows.

Before accounting for interactions of opposite signs, the
upper bound for their total normalized cost is $O(Lm^{-s})$
at the end price, by applying submodularity to each sign.
To include the interactions take the original row and
the row after the chosen exchanges. Their union contains
only the additions to the original, and their intersection
only the deletions. By T-TWO-SPLIT-SIZE the additional cost
is at most
$$
         C\sum_{\rm opposite}(m|x_i-x_j|)^{-2}
                                      \ll L(Q^2/m)^2,
$$
where $x_i$ are parent midpoints in the physical coordinate.
The rows retain the mesh bounds, and all the selected
midpoints are at mutual distances $\gg Q^{-2}$ by
L-MANY-TRIALS. Sum the inverse squares in distance order.
Here $(Q^2/m)^2=o(m^{-s})$, so multiplying by the end price
gives a squared-height deficit $O(m^{-2-\gamma}/\log m)$.
This supplies a lower bound for the number at the stated
accuracy. It does not assert equality of any two scores.
