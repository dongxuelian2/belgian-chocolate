---
id: F-SEVEN-PASSPORTS
status: proved
statement: "Two distinct tree passports with seven leaves have simple full solutions at the same ξ=−1. One map is decomposable and the other has monodromy S₈. Neither is ordered."
requires: [L-PASSPORT-DEGREE, T-TREE-FACTORS, T-PRIME-TEST]
---

# A shared parameter at seven leaves

[Structure](main-structure.md) · [L-PASSPORT-DEGREE](lem-passport-degree.md) · [T-TREE-FACTORS](thm-tree-factors.md) · [T-PRIME-TEST](thm-prime-test.md)

Take $d=8$, $Q=u^2+u+1$ and $f=(u-1)K/L$. The two rows below
both satisfy $L=QH+(u-1)K$ by expansion.

| Row | $K$ | $H$ | $L$ |
|---|---|---|---|
| I | $(-2u-1)(u+1)^3$ | $(u^2-u-1)^3$ | $u^6(u^2-2u-2)$ |
| II | $(u+2)^4$ | $(u+1)^2(u-2)^4$ | $u^5(u^3-5u^2+4u+12)$ |

In each row the product $(u-1)QKHL$ has squarefree part of
degree ten, as one checks by taking a gcd with its derivative.
This gives all ten distinct finite marks, including zero.
The remaining zero at infinity has order three. The passports are
$$
 (3,6,(1,3),(3,3),(1,1)),\qquad
 (3,5,(4),(2,4),(1,1,1)).
$$
These occur on trees. Write $2$ for color $\infty$ and number
the polygon vertices from zero, retaining the original numbers
when removing ears. The counts precede the two endpoint
corrections of T-TREE-FACTORS.

| Row | Colors | Triangle counts | Remove ears in order |
|---|---|---|---|
| I | 02102102 | 21331314 | 1, 4, 6, 5, 3 |
| II | 02120212 | 21414123 | 1, 3, 5, 6, 4 |

Each removal deletes a count of one and decreases its two
neighbors by one. The last three counts are all one and the
three vertices of each triangle have distinct colors.

Differentiating $f$ gives the extra simple critical point
$c=-2$ in I and $c=-5$ in II. Both are outside the three
marked fibers. Thus $c\ne-1$ and the ordinary velocity argument
of T-PRIME-TEST in characteristic zero proves simplicity.

In I, setting $w=u^2/(u+1)$ gives
$f=(1-2w)/(w^3(w-2))$. In II the transitive monodromy contains
a five-cycle from the poles. A system of two or four equal
blocks would have to be fixed block by block by this element,
yet no block could contain its five moved letters. Hence the
group is primitive. It contains a transposition from the extra
turn. The graph of conjugates of that transposition is connected
since its components form an invariant partition. Its edges
therefore generate $S_8$.

In both rows $H$ has a positive root, contrary to the ordered
factor condition. This collision concerns the full complex
systems only. The [exhaustion through six leaves](thm-tree-orbits.md)
does not extend to an assertion of distinctness for all full
solutions at seven leaves. No enumeration at seven leaves is
needed for this example.
