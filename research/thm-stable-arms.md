---
id: T-STABLE-ARMS
status: proved
statement: "Fix η>0 and M^η≤Q=o(√M). At all but o(M) sizes m∈[M,2M], outside o(Q²) reduced vertices of denominator in [Q,2Q] both terminal positions are identical in all rows within m⁻³ of optimal squared height. At every such size m without exceptions in m, the same holds inside a ball of o(Q²) split exchanges around any one of these rows. The full comparison holds at every m also if Q≥M^(13/85+η)."
requires: [L-INVERSE-PHASE, T-ROW-ROUNDING, L-ROW-PRICE, T-LOCAL-PRICE, L-PAIRED-WALLS]
---

# Agreement on both incident lengths

[Structure](main-structure.md) · [L-INVERSE-PHASE](lem-inverse-phase.md) · [T-ROW-ROUNDING](thm-row-rounding.md) · [L-ROW-PRICE](lem-row-price.md) · [T-LOCAL-PRICE](thm-local-price.md) · [L-PAIRED-WALLS](lem-paired-walls.md)

Write $\mathcal A_m$ for all rows of $m$ leaves with squared
height at least $G_m-m^{-3}$. For an interior reduced
vertex $v=a/q$, the terminal positions are the last two
neighbor denominators divided by $q$. They belong to
$t+\mathbb Z$ and $-t+\mathbb Z$, respectively, where
$t=\bar a/q$ by [L-PAIRED-WALLS](lem-paired-walls.md).
In particular agreement fixes the full two incident chains.
The exceptional vertex set below is **one set for the whole
comparison**, independent of the choice of two rows in it.

## A lattice test with a common price

Use $M^\eta\le Q=o(\sqrt M)$, $M\le m\le 2M$ and
$q\in[Q,2Q]$. Use the second line of (1) of T-ROW-ROUNDING
with these choices of a common $s\asymp m^{-2}$.

* For all rows except at $O(M/Q)$ exceptional sizes take
  the price of a reference row and $K=Q$ there.
  The second error is $O(Q^{-1/3})$.
* At **every** size fix any reference row in $\mathcal A_m$,
  again with its own price. Include all other rows in
  $\mathcal A_m$ differing from it by $o(Q^2)$ splits per
  side, with any uniform such bound. The second error is
  $o(1)$ by (4) of L-ROW-PRICE and the pair comparison.
* For $Q\ge M^{13/85+\eta}$ take the supporting price for
  all rows at every size. In this case (1) of T-LOCAL-PRICE
  and (1) of L-ROW-PRICE give a relative price difference
  $O_\epsilon(m^{-118/255+\epsilon})$ using the two neighboring
  sizes and the two end trials. Its effect is
  $O_\epsilon(N_s m^{-118/255+\epsilon})=o(1)$ for sufficiently
  small $\epsilon$, since $N_s\asymp(\sqrt M/Q)^{4/3}$.

In every case the first error tends to zero. The two entries
of the shift involving $\sigma$ are $O(Q^{-2})$ since $w$
is positive and smooth on the closed arc. Write $\theta$
for the fractional part of $\Theta(N_s)$.
After subtracting the integer part from both coordinates,
the pair is therefore an $o(1)$ minimizer over $i,j\in\mathbb Z$
of
$$
        \big((i+t,j-t)^t-\theta\mathbf1\big)^t A
        \big((i+t,j-t)^t-\theta\mathbf1\big).               \tag{1}
$$
All relevant $i,j$ are bounded since $A$ is positive definite.
The uniform error here is in value.

## The exceptional grid positions

For any two different integer vectors in this fixed box,
equality in (1) is a line in $(t,\theta)$. Indeed if the
linear part vanished, $A$ times the difference of the
vectors would be orthogonal to both $(1,-1)$ and $(1,1)$.
Thus disagreement is possible only within $o(1)$ of finitely
many lines.

Apply L-INVERSE-PHASE with $\tau=(R_s/q)^{4/3}$. This tends
to infinity and is bounded by a fixed power of $q$, uniformly
in the comparisons. Use first a fixed small neighborhood of
the lines and then let its width decrease. The number of
possible exceptional numerators is $o(q)$ by (1) of that
lemma. Summing over the denominators gives $o(Q^2)$,
whereas the total number of reduced vertices in this band
is of order $Q^2$ by the totient sum.

This determines both integers on almost the whole specified
band even where the limiting continuous lengths alone have
errors of many integer steps. The result leaves room for an
exchange on the exceptional vertices and for splits outside
the band.
