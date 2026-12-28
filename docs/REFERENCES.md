# Literature on the Belgian chocolate problem

[Research map](../main.md) · [Order six](../research/main-six.md) · [Configuration table](../research/index-candidates.md)

For a first pass, read Charles and Boston §§5–7 alongside Ji, Wang and Yu §6. The former tabulate boundary configurations. The latter compare numerator classes. For the unrestricted endpoint, read the disk formulation before the harmonic-measure arguments.

## Blondel

Vincent Blondel (1994). [Simultaneous Stabilization of Linear Systems](https://doi.org/10.1007/3-540-19862-8). Lecture Notes in Control and Information Sciences 191, Springer. See pp. 149–150 for the original challenge at $\delta=0.9$. The generalized problem lets the parameter vary.

## Burke et al.

J. V. Burke, D. Henrion, A. S. Lewis and M. L. Overton (2006). [Stabilization via Nonsmooth, Nonconvex Optimization](https://doi.org/10.1109/TAC.2006.884944). IEEE Transactions on Automatic Control 51(11), 1760–1769. [Author PDF](https://cs.nyu.edu/~overton/papers/pdffiles/choc.pdf). Useful for the geometry of multiple active roots and the interpretation of local optimization.

## Chang and Sahinidis

Y. Chang and N. V. Sahinidis (2007). [Global optimization in stabilizing controller design](https://doi.org/10.1007/s10898-006-9092-2). Journal of Global Optimization 38, 509–526. Branch-and-reduce methods and numerical solutions at prescribed degrees. Compare their root clusters with the limiting configurations below.

## He et al.

G. He, L. Wang and W. Yu (2008). [French Champagne and Belgian Chocolate Problems in Simultaneous Stabilization of Linear Systems](https://doi.org/10.3182/20080706-5-KR-1001.00191). IFAC Proceedings Volumes 41(2), 1105–1110. See §2.3 and Appendix C for fixed-degree questions. Track numerator degree when using their continued-fraction bounds.

## BE

W. Bergweiler and A. Eremenko (2013). [Gol'dberg's constants](https://doi.org/10.1007/s11854-013-0012-3). Journal d'Analyse Mathématique 119, 365–402. [Preprint](https://arxiv.org/abs/1111.2296). Sections 10–11 connect simultaneous stabilization to prescribed zeros and one-points in the disk. Theorem 11.1 gives a historical upper bound.

## CB

Z. Charles and N. Boston (2018). [Exploiting algebraic structure in global optimization and the Belgian chocolate problem](https://doi.org/10.1007/s10898-018-0659-5). Journal of Global Optimization 72, 241–254. [Preprint](https://arxiv.org/abs/1708.08114).

- Theorem 3.5 and §6 explain how to move from a quasi-stable witness to strict feasibility at smaller parameters under a degree cap.
- We use [arXiv v1](https://arxiv.org/pdf/1708.08114v1) for the equation numbers and lists. Equations (5.2)–(5.4) and Figure 1 define and tabulate [root multiplicity patterns](../research/index-candidates.md). At degree twenty the worked polynomials on p. 8 and Figure 1 on p. 10 differ in the factors of the output. See the [comparison](../research/fail-twenty-row.md) and the [enclosure for Theorem 5.1](../research/con-twenty.md).
- The [improved witnesses](../research/con-improvements.md) and [finite comparison](../research/thm-even-twenty.md) are local results. The reported patterns are optimal at the listed even caps except twelve and twenty. The paper presents search results, without claiming global optimality of the individual entries.
- Conjecture 7.1 on p. 14 motivates [the even-cap theorem](../research/conj-configuration.md). The paragraph following (5.4) on p. 9 gives a root restriction with two exceptions. The cubic of §4 uses a broader specification. The [odd-cap obstruction](../research/fail-odd-display.md) addresses the §5 restriction, and the [sharp odd count](../research/thm-odd-structure.md) motivates a replacement.

## Cheng

X. Cheng (2026). [Certified Lower Bound for the Belgian Chocolate Problem](https://github.com/chengxuandi/belgian-chocolate-certified-lower-bound/tree/362cf25a04ebd0468b05153008ba72dca7f09ef6). Technical note and verification code. The reported rational witness at $\delta=1969263222086617/2000000000000000$ has degrees $(72,72,74)$. Its two exact checkers provide a useful reference for certificate design.

## Liu

M. Liu (2026). [An Analytical Solution to the Generalized Belgian Chocolate Problem](https://doi.org/10.5281/zenodo.24108157). Zenodo preprint, record 24108157. The [companion Lean development](https://github.com/Panda-China666/belgian-chocolate-lean) states the analytic hypotheses used in its formal theorem. The slit-domain balance equation yields an unrestricted threshold with reported numerical value approximately 0.987237027. Compare normalizations of the harmonic measures before transferring formulas.

## JWY

X. Ji, L. Wang and W. Yu (2026). [The Exact Stabilizability Threshold for the Belgian Chocolate Problem](https://arxiv.org/abs/2611.38786v1). Preprint, arXiv:2611.38786v1.

- Theorems 1.1 and 2.1 establish the unrestricted endpoint and the critical disk interpolants.
- Section 3 describes the balanced slit and the exponential cusp coordinate. The [finite lower arcs](../research/def-balance.md) retain the upper arc and replace the lower semicircle with a boundary determined by the degree.
- Proposition 4.2 uses two annuli to mark a lift for disk parameters at most $1/10$. The [one-annulus calculation](../research/lem-cusp.md) keeps the general cusp column in the outer trace and proves the version needed here through $\sqrt{17}-4$. An additional two-cusp estimate through $\sqrt{10}-3$ suffices for comparing ordered trees. The subsequent [face argument](../research/lem-face.md) uses rationality and the bound on critical points.
- Example 6.1 separates constant and variable numerators at order six. It also gives the exact [order-six construction](../research/con-order-six.md).
- Theorem 6.2 classifies sharpness of the continued-fraction bound for **constant** numerators. In this repository $\delta_n^*$ covers all proper numerators. Check the scope whenever reading the same symbol in §6.

## Half-plane capacity

S. P. Lalley, G. F. Lawler and H. Narayanan (2009). [A Geometric Interpretation of Half-Plane Capacity](https://arxiv.org/abs/0909.0488). See [the opening definition](https://www.math.uchicago.edu/~lawler/LLN.pdf) for the Brownian normalization in the upper half-plane. [D-FLAT](../research/def-flat-capacity.md) gives the proofs needed here for semicircular obstacles.

## Integer circuits

E. Allender, P. Bürgisser, J. Kjeldgaard-Pedersen and P. Bro Miltersen (2009). [On the Complexity of Numerical Analysis](https://doi.org/10.1137/070697926), SIAM Journal on Computing. See [the author version](https://www.cs.rutgers.edu/~allender/papers/slp.pdf), §2 and Theorem 1.4, for division-free straight-line programs and the counting hierarchy bound on their positivity problem. The [tree comparison circuits](../research/thm-tree-circuits.md) and [space bound](../research/thm-circuit-search.md) have direct proofs here. Only the counting hierarchy corollary uses the external upper bound.

## Submodular minimization

A. Schrijver (2000). [A Combinatorial Algorithm Minimizing Submodular Functions in Strongly Polynomial Time](https://doi.org/10.1006/jctb.2000.1989). Journal of Combinatorial Theory, Series B 80, 346–355. [Author archive](https://ir.cwi.nl/pub/2108/2108D.pdf). We use the minimization theorem for a real-valued submodular function on a finite power set with a value oracle. It bounds the number of oracle calls and arithmetic operations. Costs of providing the values and performing exact real comparisons require separate analysis.

## Modular inverses

V. Blomer, M. S. Risager and I. E. Shparlinski (2025).
[Triple sums of Kloosterman sums and the discrepancy of modular inverses](https://doi.org/10.1112/jlms.70291).
Journal of the London Mathematical Society 112(3), e70291.
We use [arXiv:2411.17823v3](https://arxiv.org/pdf/2411.17823v3),
§4.3, Lemma 4.3 and the kernels in (4.3)–(4.4). These give the
level-one Kuznetsov formula for either sign and the spectral large
sieve on a unit interval, including the continuous spectrum. The
[estimate for translated functions](../research/lem-inverse-average.md)
below uses both inputs with a smooth modulus cutoff. It is a
separate deduction for cell energies depending on the modulus.

## Rational points near a surface

J.-J. Huang (2020). [The density of rational points near hypersurfaces](https://arxiv.org/abs/1711.01390v4).
Duke Mathematical Journal 169, 2045–2077.
We use [arXiv:1711.01390v4](https://arxiv.org/pdf/1711.01390v4),
Theorem 1 with (1.1) and (1.11), for smooth surface patches
in three dimensions with nonzero Gaussian curvature. In
[the slope packing estimate](../research/lem-slope-packing.md)
the distance is $O(Q^{-2})$ and the common denominator is at
most $2Q$. The section checks curvature and recovers the
two fractions from a single projective point. The
[product argument](../research/lem-ratio-product.md) for
approximate rational ratios is separate.

## Brouwer degree

P. Benevieri, M. Furi, M. P. Pera and M. Spadini (2023).
[An introduction to topological degree in Euclidean spaces](https://arxiv.org/abs/2304.06463v1).
The [box argument](../research/lem-box-injection.md) uses the
normalization and homotopy rules and the signed count at regular
preimages in Theorems 3.9 and 3.15 of this version.

## Additive characters of rational functions

D. H. J. Polymath (2014).
[New equidistribution estimates of Zhang type](https://arxiv.org/pdf/1402.0811v3).
Algebra & Number Theory 8, 2067–2199.
The [joint phase count](../research/lem-inverse-phase.md) uses
Lemma 4.2 of this version, the Weil bound for a complete
additive character sum of a rational function over a prime
field. The nonconstant phases used there have a simple pole,
excluding the exceptional form in (4.1) of that paper.

## Schottky estimate

Lars V. Ahlfors (1973, AMS reprint 2010).
[Conformal Invariants. Topics in Geometric Function Theory](https://www.math.stonybrook.edu/~bishop/classes/math638.F20/Ahlfors-Conformal-Invariants.pdf#page=30).
The [local injectivity estimate](../research/thm-complex-agreements.md)
uses Theorem 1-13, inequality (1-26), on a tangent disk.
For a holomorphic map omitting zero and one the upper bound
for the logarithm of the modulus is
$(7+\log^+|f(0)|)(1+|z|)/(1-|z|)$ in unit disk coordinates.

## Marked bipartite planar maps

J. Bouttier, P. Di Francesco and E. Guitter (2004).
[Planar maps as labeled mobiles](https://arxiv.org/pdf/math/0405099v3#page=13),
arXiv:math/0405099v3. Section 2, in particular the bijection
of Sections 2.1–2.3 and the generating function (2.5) in
Section 2.4. The [aggregate degree estimate](../research/thm-map-degree.md)
uses their maps with a designated vertex and edge, giving
weight $g_{2k}$ to a face of degree $2k$. The passage from
marked covers to a pair of such maps and the exponential
tilt on the long cycles are local arguments.
