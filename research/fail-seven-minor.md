---
id: F-SEVEN-MINOR
status: computer-assisted
statement: "At the 3990-split reference tree the determinant (2) in L-TURN-FLAGS for k=7 is negative at seven zero parameters and positive at seven unit parameters. Even on strictly increasing parameters inside (0,1) it takes both signs."
requires: [L-TURN-FLAGS]
---

# A limit of the Taylor determinant test

[Structure](main-structure.md) · [L-TURN-FLAGS](lem-turn-flags.md) · [Program](../scripts/check_turn_flags.py)

Keep the very same reference tree and the verified initial
series used in L-TURN-FLAGS. At $k=7$, $m=6$ the extra
column for the stable basis (3) is $CUV\phi^3$. The
change of basis has diagonal $1,a,ab,ab,ab,ab$ with
$a<0<b$, hence negative determinant.

The function `seventh` tests rows 6 through 11 of this
six-column matrix with $D=1$ and with $D=(1+u)^7$.
For the latter it multiplies seven times by $1+u$ using
the preceding row from before each multiplication.
The [midpoint and error test](lem-turn-flags.md#finite-interval-verification)
certifies signs $+,-$ in that order. Undoing the basis
change gives the stated signs. All entries are continuous
in the seven parameters, so the signs persist on nearby
strictly increasing tuples in $(0,1)$.

This rules out the unrestricted parameter inequality at
seven groups. It gives no pair of equal-height trees.
Even realizability of a specified tuple by seven moving
tips on a given tree would require additional information.
