---
id: T-RIVAL-GAPS
status: proved
statement: "At size m, suppose two different trees with h exclusive splits each have squared height losses ≤c m^(−19/6) for a sufficiently small fixed c. At each extremal cyclic gap their common marked log roots differ in the direction of T-CYCLIC-MARKS by Ω(h^(7/6) m^(−19/6)). At an exterior extremum the same lower bound holds for the slope difference at zero, and the heights cross exactly once in (−1,1). A repeated cyclic extremum costs Ω(m^(−19/3)) in squared height. All conclusions hold for sufficiently large m."
requires: [L-END-CROWDING, T-CYCLIC-MARKS, T-GLOBAL-CROSSING, T-PREFIX-RETURN, L-RIVAL-DISTANCE]
---

# Quantitative restrictions on the crossing and the cyclic gaps

[Structure](main-structure.md) · [L-END-CROWDING](lem-end-crowding.md) · [T-CYCLIC-MARKS](thm-cyclic-marks.md) · [T-GLOBAL-CROSSING](thm-global-crossing.md) · [T-PREFIX-RETURN](thm-prefix-return.md) · [L-RIVAL-DISTANCE](lem-rival-distance.md)

Use $+$ for $Q\setminus P$ and $-$ for $P\setminus Q$
in mediant order, with $h$ of each. Write $E$ for the
larger loss from the best squared height at size $m$.
We use $S,r_i,r$ of L-RIVAL-DISTANCE and the improved
bounds
$$
           S\gg (h/m)^{7/6},\qquad
           r\gg m^{-7/6}h^{-5/6}
$$
from L-END-CROWDING, valid for $E\le m^{-3}$. In
particular $Sr\gg m^{-7/3}h^{1/3}$.

## At a minimum or maximum

For $E\le c m^{-19/6}$ use
[the path through the best level](thm-cyclic-marks.md#passing-through-the-best-level).
It requires only the weaker $E\le m^{-3}$ and the log
loss is $O(E)$. The error relative to the positive term
in [equation (7)](thm-cyclic-marks.md#quantitative-comparison)
is at most
$$
                      C m^4 E^2/(Sr)\ll c^2 h^{-1/3}.
$$
Choose $c$ sufficiently small. Hence at a nonexterior minimum
gap every common interior mark there satisfies
$$
     \log(A_v(P)/A_v(Q))\gg m^{-2} S\gg h^{7/6}m^{-19/6}.
$$
At an exterior minimum, the relative error for the gain
at one and the height derivative is instead $O(m^2 E/S)$,
also small. Thus $Y'_P(0)-Y'_Q(0)$ has the same positive
lower bound, as does the log ratio of the oriented gains at
one. At a maximum exchange the two names.

At the exterior minimum the ordered pair also has a
unique crossing. Indeed, in
[the one-path formula (3)](thm-global-crossing.md#one-path-for-all-centers)
at center zero the opening integral $W$ is bounded below
by a constant times $m^{-2}S$. The total variation of
the extra height differential is $O(E)$, so its ratio
to $W$ can be made arbitrarily small by decreasing $c$.
The same uniform estimates on $A,E(x)$ there, where
$E(x)$ denotes the log ratio in that formula, give
$$
     \frac{F(x)-F(0)}x\asymp W\quad(0<|x|<1),\qquad
            F'(x)\asymp W\quad(|x|\le a_0)
$$
for an absolute $a_0>0$ and $F=Y_P-Y_Q$. Since
$|F(0)|=O(cW)$, the signs outside the smaller interval
are opposite. The crossing is unique and lies at
$|x_*|\asymp |F(0)|/F'(0)$, allowing $x_*=0$.

## The cost of a repeated extremum

If a minimum repeats, apply
[the estimate for every excursion](thm-prefix-return.md#using-every-return).
For each excursion $\nu$ let $S_\nu$ sum its opening
distances $r_i$, and $i_{\nu+1}$ be the first opening in
the next one. We have
$$
  E\gg m^{-4} S_\nu r_{i_{\nu+1}} .
$$
The $i_{\nu+1}$ are distinct. With
$B_h=\log(2h)+h^{2/3}m^{-1/6}$, sum these estimates after
dividing by $r_{i_{\nu+1}}$ and apply (5) of L-END-CROWDING:
$$
 E\gg m^{-4} S \Big/ \sum_i r_i^{-1}
             \gg m^{-19/3}\frac{h^{1/3}}{\sqrt{B_h}}
             \gg m^{-19/3}.
$$
For a repeated maximum reverse signs. If $E>m^{-3}$
the result already follows from $h\le m$. As before,
a single positive excursion may occur without a repeated
extremum, so the crossing test leaves open a tie at zero.
