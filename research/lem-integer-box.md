---
id: L-INTEGER-BOX
status: proved
statement: "For 3≤d≤16384 the integer inner loop with the Arb endpoint checks in height_boxes.cpp certifies the same inequalities as L-STRUCTURED-BOX. The bounds are independent of the precision or convergence rate of the candidate solver."
requires: [L-STRUCTURED-BOX]
---

# Integer arithmetic for the quadratic part of a tree certificate

[Structure](main-structure.md) · [L-STRUCTURED-BOX](lem-structured-box.md) · [Running guide](../docs/RUNNING.md)

Use the matrices and test thresholds of L-STRUCTURED-BOX.
The [integer loop](../scripts/height_checked.hpp) chooses
$x_i,U_i,V_i$ as signed integers in units of $2^{-122}$.
It checks their bounds, both endpoints, the gaps and the
consecutive slopes of $U$ by integer comparisons. It also
checks the three degree sums and signs. In particular
$\sum m_i=3d-3<2^{16}$. The two scalar centers $T,\ell$ are
exact dyadics constructed in [the native verifier](../scripts/height_boxes.cpp).
All scalar ball operations below use Arb at 128 bits with
outward rounding.

## High products

For integers $a,b$ put
$$
             H(a,b)=\lfloor ab/2^{128}\rfloor .
$$
The [arithmetic routines](../scripts/height_arithmetic.hpp)
first compute this for unsigned 128-bit words. Put $B=2^{64}$,
$a=pB+x$, $b=qB+y$ with all four limbs in $[0,B)$.
Compute
$$
 M=xq+\lfloor xy/B\rfloor,\qquad
 N=yp+(M\bmod B).
$$
Both are below $B^2$ and
$H(a,b)=pq+\lfloor M/B\rfloor+\lfloor N/B\rfloor$.
For signed arguments subtract the unsigned word of the other
factor from the high half for each negative argument, modulo
$2^{128}$. This is the expansion after subtracting $2^{128}$
from each negative argument's unsigned representative. The
signed result is the required floor. The build checks the
two's-complement conversion and arithmetic right shift.

## One tested reciprocal per pair

For $j<i$ let $G=2^{122}(x_j-x_i)$, so
$2^{87}<G\le2^{123}$. Normalize to $D=2^sG$ in
$[2^{127},2^{128})$, where $4\le s\le40$.
Choose an integer $0<w<2^{127}$ by any method. Require
$$
               |H(D,w)-2^{125}|<2^{26}.
$$
In particular $Dw=2^{253}(1+\eta)$ with $|\eta|<2^{-98}$.
The floating reciprocal and Newton step only propose $w$.
The proposed value is checked before use.

For a signed integer $a$, the quotient operation is
$$
 C(a)=\left\lfloor H(a,w)/2^{40-s}\right\rfloor
     =\left\lfloor 2^{85}(a/G)(1+\eta)\right\rfloor .
$$
The second floor absorbs the first one. There are two uses.

* For $a=2^{122}(U_j-U_i)$ or $2^{122}(V_j-V_i)$
  the result in units of $2^{-85}$ must have magnitude
  below 512. Thus the true quotient has magnitude below 513,
  and the absolute error is at most
  $2^{-85}+513\cdot2^{-98}<2^{-84}$.
* For $R_{ij}$ form
  $a=H(2^{122}U_j,2^{122}V_i)-H(2^{122}U_i,2^{122}V_j)$.
  The error in $2^{-116}a$ as an approximation to the
  determinant is less than $2^{-116}$, by subtraction of
  two fractional parts. Use $C(a)$ in units of $2^{-79}$.
  Its magnitude must be below six. Thus the approximate
  determinant divided by the exact gap has magnitude below
  seven. Including the determinant error, the total error
  in the quotient is bounded by
  $2^{-79}+7\cdot2^{-98}+2^{-116+35}<2^{-78}$.

Consequently two units at scale $2^{-79}$ cover one entry
of $R$ and four cover a difference of entries. In the
divided-difference test round the gap **down** to these units
before multiplying it by 100. Each column uses the preceding
entry in the same column, and symmetry supplies the other
direction. Keep the entry adjacent to each diagonal.

Accumulate the off-diagonal terms of $JU,JV$ in difference
form, using the first quotient. Their errors are below
$2^{-68}$ after the multiplicity weights. The off-diagonal
terms in $Ba,Bb$ in the notation of L-STRUCTURED-BOX use
the second quotient, giving errors below $2^{-62}$.
In Arb add the stated errors, include the remaining scalar
terms, compute the diagonal by the prescribed generator
equation, and test **both** generator residuals. Check the
diagonal bound and its two neighboring differences with the
entry errors included.

## Products of gaps and the log residual

A positive mantissa $a$ represents $2^{-128}a$ in $[1/2,1)$
with an additional integer exponent. Each input gap and the
initial one have exact representations. To multiply, take
$H(a,b)$ and shift it left one bit if needed for normalization,
adjusting the exponent. Since $ab\ge2^{254}$, the relative
loss before renormalization is less than $2^{-126}$. This
costs less than $2^{-125}$ in the logarithm. Binary powering
has the same bound per multiplication in the **expanded**
product tree, since squaring doubles the accumulated log error.
Including the two initial ones, the number of multiplications
for one numerator and denominator together is at most
$\sum m_i<2^{16}$. Hence the log ratio error is below
$2^{-109}$. The verifier adds $2^{-107}$. It includes
$T+x_i^2$ and $\ell$ by ball operations and tests the final
bound $2^{-45}/(4000d)$.

## Range of machine operations

The high products and reciprocal construction use unsigned
words for modular arithmetic. Normalized products lose at
most one leading bit. The exponents in the expanded trees
have magnitude at most $128(1+\sum m_i)<2^{24}$.
Signed coordinate differences are smaller than $2^{126}$
in integer units and differences of high determinant products
are below $72\cdot2^{116}$. All before-test quotients fit
since $w<2^{127}$ and the right shift is nonnegative.
The bounds on the quotients give signed sums below
$512\cdot 2^{85+16}$ and $6\cdot 2^{79+16}$.
The two endpoint and adjacent comparisons also fit, since
$3G\le 3\cdot2^{123}$ and the comparisons involving a factor
of 100 use scale $2^{-79}$. Counts and their running sums
are guarded before the quadratic loops.

The [mixed precision iteration](../scripts/height_mixed.hpp)
uses the [structured linear solver](../scripts/height_seed.hpp)
with double precision corrections and recomputed residuals.
The verifier starts over at the resulting centers. Its output
enclosures follow from L-STRUCTURED-BOX regardless of how those
centers were found. The [direct Arb implementation](../scripts/height_boxes.cpp)
remains available for independent checks.
