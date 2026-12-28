# The Belgian chocolate problem at fixed order

For the plant

$$
P_\delta(s)=\frac{s^2-1}{s^2-2\delta s+1},\qquad 0<\delta<1,
$$

how large can $\delta$ be for a stable minimum-phase controller
of order at most $n$? The numerator is arbitrary subject to
properness. Write $\delta_n^*$ for the supremum and $\delta^*$
for its limit.

**[Fixed-order guide](research/main-fixed-order.md)** · [Research map](main.md) · [Conventions](research/def-stabilization.md) · [Threshold table](research/index-thresholds.md) · [Bibliography](docs/REFERENCES.md)

## The last improving odd order is seven

For the full proper controller class, the [parity theorem](research/thm-parity.md)
gives

$$
\delta_1^*<\delta_2^*<\cdots<\delta_8^*,\qquad
\delta_{2m-1}^*<\delta_{2m}^*=\delta_{2m+1}^*\quad(m\ge4).
$$

Thus 8 and 9 have the same threshold, as do 10 and 11 and
every subsequent even–odd pair. From cap nine, every relaxed
odd maximum comes from a preceding even maximum by allowing
a common quasi-stable factor of degree at most one.
The proof combines analytic estimates with [certified finite
comparisons](docs/RUNNING.md). The [handover](docs/HANDOVER.md)
gives a review route.

## Determining the answer at a given order

Strict feasibility holds precisely on
[$(0,\delta_n^*)$](research/lem-closure.md). For every $n\ge8$
put $m=\lfloor n/2\rfloor$. Take the maximum over
[ordered trees with $m$ leaves](research/thm-tree.md).
Each has a [unique ordered algebraic solution](research/thm-tree-factors.md)
above the cutoff. The [small-order table](research/index-thresholds.md)
specifies the earlier answers. The independent
[common selector](research/thm-common-selector.md) uses three
real root lists and a linear test at every cap.
The strict perturbation gives a controller for every smaller
positive parameter.

The [fixed-order procedure](research/thm-fixed-order.md)
admits [polynomial bit approximations](research/thm-trial-price.md)
of error $O_\gamma(n^{-2-\gamma})$ for every $0<\gamma<1180/7503$.
For width $2^{-p}$ there is a [dynamic program](research/thm-profile-search.md)
using $\operatorname{poly}(\log(n+1))\exp(O(p^3))$ bit operations.
The [quasipolynomial enumeration](research/thm-quasi-search.md)
uses $\exp(O(\log^3(n+1)))\operatorname{poly}(n,p)$ bit operations.
It also lists all possible winners, allowing extra candidates.
A [second algorithm](research/thm-space-search.md) attains this
time bound with polynomial working space.

The [exact selector](research/thm-bit-selector.md) writes
a quadratic system with a single nonsingular real solution
in a specified box in $\exp(O(\log^3(n+1)))$ bit time.
Its coordinates include the threshold, a normalized extremizer,
the first winning tree and the number of winners. Printing the
tree as ordinary bits still involves up to
$O(\log^3(n+1))$ [integer-circuit signs](research/thm-tree-circuits.md).
The [general bound including signs](research/thm-circuit-search.md)
is $2^{O(n)}$ bit operations in polynomial space.

## Structure and parity

* At every even cap the [Charles–Boston factor family](research/conj-configuration.md)
  attains the endpoint in the quasi-stable class.
  [All relaxed maxima](research/thm-lift-equality.md) have that
  form up to scaling and reversal. A [colored polygon](research/thm-tree-factors.md)
  gives one ordered algebraic system per tree. Every tree gives
  a [strict local maximum](research/thm-linear-stability.md).
* The [four exceptional odd caps](research/thm-exceptional-odd.md)
  each have a unique relaxed maximizer up to scaling and reversal.
  They are precisely the orders where the
  [displayed factor family fails](research/fail-odd-display.md).
* To prove the ties one must also rule out primitive maximizers
  **at equality**. The [first six ties](research/thm-odd-nineteen.md)
  follow by bounding the [motion of the roots](research/lem-odd-displacement.md).
  For [21 to 85](research/thm-chain-ties.md) split charges and
  [pruning a triangle](research/thm-pruned-angles.md) control
  the denominator angles. For [all higher odd caps](research/thm-high-ties.md)
  a [necessary height gap](research/thm-height-gap.md) reduces
  the problem to [a finite set of splits](research/thm-split-universe.md).
  [Joint bounds on the angles](research/lem-angle-envelopes.md)
  exclude all surviving families.
* At [every even order through 8192](research/thm-even-extension.md)
  the relaxed maximizer is unique up to scaling and reversal.
  At [many larger even orders](research/thm-periodic-orders.md) one can
  print the unique winning tree in polynomial bit time, including
  all comparisons. For each $\eta>0$, the algorithm certifies
  $\Omega_\eta(M^{3/4-\eta})$ distinct sizes $m$ in every sufficiently
  large $[M,2M]$. Every subinterval of length $H\ge M^{7/8}$
  [contains at least](research/thm-short-orders.md) a constant
  times $HM^{-1/4-\eta}$ of those sizes.
  At [every even cap](research/thm-sorted-halves.md)
  each split to the left of the midpoint is also present in
  reflection on the right. Two winners would have to differ
  in their multisets of distances from the midpoint.
  At all sufficiently large orders the
  [wider child at every fork](research/thm-reflection-order.md)
  contains the reflected narrower child. The
  [three rules on split addresses](research/lem-turn-words.md)
  express all these reflection comparisons. Possible ties must
  have [unique cyclic extrema](research/thm-prefix-return.md),
  and all their differences must lie in a shrinking relative
  band around a [common split threshold](research/thm-split-threshold.md).
  If the differences form $r$ sign runs in mediant order, the
  [two controllers agree](research/thm-controller-crossings.md)
  at most $r-2$ times on the positive real axis. At large sizes
  [complex agreements](research/thm-complex-agreements.md)
  away from the real segment use the same bound after the
  two prescribed agreements are removed. For $r\le6$
  their [height functions](research/thm-run-jets.md) have
  contact of order at most $r-1$ at the prescribed center.
  At large sizes and without a bound on $r$ they have
  [at most $O(r^2\log^2(2r))$ intersections](research/thm-rival-contact.md)
  with multiplicity over the entire interval of centers.
  For fixed $r$ and large $m$, tied winners differ by at least
  an inverse power of $m$ in one of the [first $r-1$ Taylor
  coefficients of the controller at $s=1$](research/thm-controller-gap.md).
  Even for [one exchange](research/lem-remote-repair.md) the parent
  midpoints must be at least a constant times $m^{-2/3}$ apart.
  Uniqueness at every even order is open.

## Exact asymptotics

With $N(\varepsilon)$ the least sufficient order for a strict
parameter above $\delta^*-\varepsilon$, the
[second term](research/thm-second-term.md) is the same on
both parities. For each $\eta>0$,

$$
\begin{aligned}
\delta^*-\delta_n^*
 &= \mathcal C/n+\mathcal D/n^{4/3}+O_\eta(n^{-3/2+\eta}),\\
N(\varepsilon)
 &= \mathcal C/\varepsilon+
    \mathcal D\mathcal C^{-1/3}\varepsilon^{-2/3}
     +O_\eta(\varepsilon^{-1/2-\eta}).
\end{aligned}
$$

The coefficient $\mathcal D$ is [strictly negative](research/lem-second-sign.md).
The [finite part over reduced fractions](research/thm-farey-second.md)
has half weight at both endpoints. The ratio
$\mathcal D/\mathcal C^{2/3}$ admits
[polynomial bit evaluation](research/thm-second-bits.md).

The [formula for $\mathcal C$](research/main-asymptotic.md)
combines a universal half-plane capacity integral with the geometry
of the [unrestricted domain](research/thm-global.md). It admits
[certified evaluation](research/lem-constant-evaluation.md) independently
of the finite thresholds. The [geometric factor](research/thm-circular-bits.md)
takes polynomial bit time in the requested number of bits.
The [adjacent even increment](research/thm-local-price.md)
is $\mathcal C/(2m^2)+O_\eta(m^{-2-10/39+\eta})$.
There is a [sharp local length law](research/thm-rational-law.md)
at rational vertices of optimal trees.

## Finite results and checks

[Order six](research/conj-six.md) has threshold the largest real
root of $16d^6-16d^4+1=0$, about $0.962973955961027$.
The [comparison through order twenty](research/thm-even-twenty.md)
gives a unique winning tree at each even order in that range,
with [improvements at twelve and twenty](research/con-improvements.md).
In particular $0.9808727246213234<\delta_{20}^*<0.9808727246213235$.
[At order 22](research/thm-twenty-one.md) the winning tree is again
unique, with $0.98148774141431063097<\delta_{22}^*<0.98148774141431063098$.
A [chain comparison](research/thm-chain-ties.md) gives the unique
winning tree at every even order through 86. For example,
$0.985787153982702759<\delta_{86}^*<0.985787153982702760$.
[Conditional split charges](research/lem-conditional-charges.md)
extend the [comparison through 4096](research/thm-even-range.md)
and [through 8192](research/thm-even-extension.md).
The first failure of [greedy refinement](research/fail-greedy.md)
is at cap 164. The optimum deletes $13/15$ and inserts $5/13,5/14$
in the winner at 162. At [cap 6876](research/calc-pricing-6876.md)
the unique winner loses to a tree at cap 6874 or 6878 for every
linear leaf price on squared height. At the upper end of the comparison,
$0.987219900487231370<\delta_{8192}^*<0.987219900487231371$.

The [running guide](docs/RUNNING.md) describes the lightweight
checks below and the dependencies for `python run.py all`, which
also replays the parity and uniqueness comparisons.
See [AGENTS.md](AGENTS.md) for the research workflow.

~~~sh
python3 run.py check
~~~
