# Controller order near the unrestricted threshold

[Research map](../main.md) · [Definitions](def-stabilization.md) · [Structure](main-structure.md) · [Fixed-order computation](main-fixed-order.md)

## Target

Determine the loss under an order cap, its leading constant and
the least order needed for a prescribed accuracy. Identify the
limiting distribution of splits and the effect of another degree.

## Current Result

The [two-term expansion](thm-second-term.md) holds at every
large integer cap, with the same constants on both parities.
For the [strict inverse](goal-rate.md#inverse-formulation)
and any fixed $\eta>0$ it gives

$$
\begin{aligned}
\delta^*-\delta_n^*&=\frac{\mathcal C}{n}+
  \frac{\mathcal D}{n^{4/3}}+O_\eta(n^{-3/2+\eta}),\\
N(\varepsilon)&=\frac{\mathcal C}{\varepsilon}+
 \frac{\mathcal D}{\mathcal C^{1/3}\varepsilon^{2/3}}
 +O_\eta(\varepsilon^{-1/2-\eta}),\\
\mathcal C&=\frac{\delta^*}{2}\kappa^2
\left(\int_{-1}^1\sqrt{\frac{1-u/c}{(1-u^2)(u^2+\alpha^2)}}\,du\right)^2 .
\end{aligned}
$$

Here $\alpha=\delta^*/\sqrt{1-(\delta^*)^2}$, $c>1$ is the
[marked slit tip](lem-tip-weights.md), and $\kappa$ is a
[universal integral](def-cell-energy.md) independent of the
plant. The formula has [rational enclosures](lem-constant-evaluation.md)
to arbitrary precision. The [geometric factor](thm-circular-bits.md)
$\delta^* J^2/2$ can be evaluated in time polynomial in the
number of precision bits. The [elementary bounds](lem-flat-bounds.md)
give $3/\pi\le\kappa\le3\sqrt2/\pi$.

Write $B=\kappa\int_0^1\sqrt w$ with $w$ the
[circular response](lem-boundary-response.md). Then
$$
\mathcal D=
  3\pi\cos(\pi s_\infty)(\pi^2/24)^{1/3}B^{4/3}
  \mathcal L(w^{1/3}) < 0 .
$$
The [reduced-fraction finite part](thm-farey-second.md)
has half weights at 0 and 1. Its [strict sign](lem-second-sign.md)
uses the geometry of the smooth domain. The
[normalized coefficient](thm-second-bits.md)
$\mathcal D/\mathcal C^{2/3}$ takes polynomial bit time in
the number of precision bits.

The [marginal law](thm-increment-limit.md) now has a
[quantitative estimate](thm-local-price.md)
$$
m^2(\delta_{2m+2}^*-\delta_{2m}^*)=\mathcal C/2+
 O_\eta(m^{-10/39+\eta}).
$$
The [odd increments](thm-parity.md) vanish for every $m\ge4$.
There is also an independent [analytic proof for large orders](thm-odd-plateau.md).
Near-optimal even trees have a common
[limiting vertex distribution](thm-leading-constant.md#where-the-splits-concentrate).
The [mesh theorem](thm-optimal-mesh.md) locates all possible
splits of exact optimizers between two explicit types of cutoff.
The [local law](thm-rational-law.md) gives the sharp leading
lengths next to all reduced fractions of denominator $o(\sqrt m)$,
including the two endpoints.

## Proof Routes

1. The [finite tree formula](thm-tree.md) reduces each even
   order to a [balanced domain](def-balance.md). The
   [exit estimates](lem-exit-cost.md) and [weighted mesh](lem-farey-mesh.md)
   give the [two-sided rate](goal-rate.md), also recovering the
   [unrestricted threshold](thm-global.md).
2. [Open the slit tip](lem-tip-weights.md) to determine the two
   weights for freezing its position. The cost of a short row
   is then its [half-plane capacity](def-flat-capacity.md)
   times a [response density](lem-boundary-response.md).
3. Introduce a price per split. Use [Farey sampling](lem-farey-sampling.md)
   and a [mesh tail estimate](lem-mesh-tail.md) to compare the
   global minimum to [flat cell minima](def-cell-energy.md).
   The [price theorem](thm-price-limit.md) controls the errors
   in both directions, including the thin ends of the triangle.
4. Two [secant inequalities](thm-leading-constant.md#from-prices-to-a-fixed-budget)
   recover a fixed budget. Perturbing the local price gives the
   distribution. A [uniform counting error](lem-farey-error.md),
   [cell distortion](lem-cell-distortion.md) and [boundary estimates](lem-effective-response.md)
   give the [power saving](thm-power-saving.md).
5. For individual steps use the [upper bound for a split](lem-split-upper.md)
   and [a lower bound by hitting and escaping](thm-even-increment.md).
   Each split gains strictly more in log height on a finer
   tree, even [after rebalancing](thm-split-interaction.md).
   At odd orders use the two [projections](lem-parity-pencil.md)
   in a common tree domain as in the [plateau proof](thm-odd-plateau.md).
6. Compute the [first split gain at the attachment](lem-end-split.md)
   by mapping a scaled corner to a half-plane. Compare small
   budget changes there with [interior block costs](lem-block-margins.md)
   to [identify the marginal price](thm-increment-limit.md).
   [Neighboring arc bounds](lem-shielding.md) then give the
   [two cutoffs](thm-optimal-mesh.md#the-two-ideals) and the
   [two-disk calculation](thm-rational-law.md#the-variation-with-two-disks)
   gives the common rational-point law.

7. For the correction, [telescope exact cell costs](lem-cell-toll.md).
   Isolate the [two touching disks](lem-contact-cost.md) before
   averaging over inverses modulo the small denominator.
   The [first averaged expansion](thm-farey-second.md) identifies
   the finite part. A [Sobolev bound](lem-sobolev-inverse.md) and
   [grouping by the first denominator](lem-fan-block.md) give
   [a sharper remainder](thm-farey-sharp.md).
8. [Localize in the smooth domain](lem-physical-sharp.md),
   [remove the averaging](thm-price-second.md) by concavity,
   and [interpolate the budget](thm-second-term.md#passing-from-a-price-to-exactly-m-leaves)
   by exchanging the two tails at a common vertex. This proves
   the two terms without the finer price estimates.
9. For smaller changes in the budget, use the
   [signed average](lem-signed-price.md) for a
   [count estimate](thm-price-count.md). Bound
   [changes in a short interval](lem-change-window.md),
   then [splice inside a sparse region](lem-price-splice.md).
   The [price defect](thm-price-defect.md) and
   [local price bounds](thm-local-price.md) control single increments.
   The same analysis gives a [flat cell expansion](thm-flat-second.md)
   with separate endpoint contributions.

## Obstructions

Two adjacent disks interact on the scale of their own capacities.
The [sortable sum of squares](lem-flat-bounds.md) bounds the
constant but does not determine it. The cell integral retains
all interactions within each block. Also, differencing a leading
asymptotic with a small power remainder alone cannot justify a
two-sided estimate of individual even increments.

## Next Steps

Can the remainder be reduced below $n^{-3/2}$ on the even
subsequence? This requires controlling inverse sums at shorter
averaging widths or finding a separate contribution at this scale.
The [alternating increments](thm-increment-limit.md#consecutive-differences)
first obstruct a common coefficient at scale $n^{-2}$.
On the segment the distinct marks and the three real
fibers counted with multiplicities all have the
[same limiting density](thm-coefficient-rate.md) for optimal
trees. Its logarithmic potential gives the exponential
rate of the inverse coefficient Jacobian.
