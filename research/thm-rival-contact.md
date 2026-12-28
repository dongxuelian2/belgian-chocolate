---
id: T-RIVAL-CONTACT
status: proved
statement: "For all large m any two distinct m-leaf trees within m⁻³ in squared height at center zero satisfy T-RUN-CONTACT, with no restriction on their sign runs r. They have O(r² log²(2r)) intersections with multiplicity throughout a fixed complex neighborhood of [−1,1] and a Taylor separation as in (1) at every real center. In particular the number of intersections is Oη(m^(27652/22509+η)) for every η>0."
requires: [T-RUN-CONTACT, L-EXTERIOR-RATIO, T-CONTROLLER-GAP, T-TRIAL-PRICE, T-TWO-SPLIT-SIZE, T-LOCAL-ORDER, T-TREE-FACTORS]
---

# Applying the central sheet bound to every pair of contenders

[Structure](main-structure.md) · [T-RUN-CONTACT](thm-run-contact.md) · [L-EXTERIOR-RATIO](lem-exterior-ratio.md) · [T-CONTROLLER-GAP](thm-controller-gap.md) · [T-TRIAL-PRICE](thm-trial-price.md) · [T-TWO-SPLIT-SIZE](thm-two-split-size.md) · [T-LOCAL-ORDER](thm-local-order.md) · [T-TREE-FACTORS](thm-tree-factors.md)

Take distinct $P,Q$ of size $m$ in the family of
T-LOCAL-ORDER, including any possible tied winners.
Let $h$ be the number of exclusive splits each, $r$
the number of ordinary runs of equal sign in increasing
mediant order after skipping common splits. Write
$$
    K=r\log(2r),\qquad
    D_h=h m^{-2}(h^{1/6}m^{-7/6})^{r-1}.
$$
For all sufficiently large $m$ there are $O(K^2)$
intersections counted with multiplicity throughout
a fixed neighborhood of the real interval of centers.
At every $x\in[-1,1]$,
$$
   \max_{0\le i\le C K^2}
        \frac{|Y_P^{(i)}(x)-Y_Q^{(i)}(x)|}{i!}
                         \ \ge\ D_h e^{-C K^2}.               \tag{1}
$$
At distance at least $2^{-p}$ from all these complex
intersections the difference of values alone is at least
$D_h\exp(-C K^2(1+p))$, $p\ge1$.

## Comparing the run count with an endpoint multiplicity

Let $\mu$ be a supporting price for $G_m$, $G=\alpha^2$.
Write $\gamma=1180/7503$. Both trees have normalized
excess $(V(\mu)+\mu m-G)/\mu=O_\eta(m^{-\gamma+\eta})$
by T-TRIAL-PRICE, since the allowed extra deficit costs
$O(m^{-1})$ in these units. Substituting the intersection
and union does not change the total count. Consequently
T-TWO-SPLIT-SIZE and the mesh bounds of T-LOCAL-ORDER give
$$
       \sum_{i\in P\setminus Q,\ l\in Q\setminus P}
            |x_i-x_l|^{-2}\ll_\eta m^{-\gamma+\eta}
$$
in the coordinates $x_i$ of parent midpoints scaled by $m$.

Choose one representative from each run. They occur in
the same order by midpoints, since different runs occupy
disjoint leaves or groups of leaves of the intersection.
The $r-1$ consecutive distances have sum at most $m$,
and their inverse squares occur in the displayed sum.
By convexity,
$$
      (r-1)^3/m^2\ll_\eta m^{-\gamma+\eta},\qquad
       r\ll_\eta m^{13826/22509+\eta}.                        \tag{2}
$$
On the other hand the pole order $j$ at $-1$ in either
tree is comparable to $m^{2/3}$. Indeed the last leaf at
vertex one has denominators $a,1$, where
$a(a+1)^2\asymp m^2$ by the mesh bounds on that leaf
and its parent. The $a-1$ incident triangles and two
central sectors give $j=a+1$ by T-TREE-FACTORS.
As the exponent of (2) is strictly less than $2/3$
for small $\eta$, this verifies the pole hypothesis
of T-RUN-CONTACT. Its count and (2) give the asserted
power of $m$.

## Removing the normalization

For $E$ from L-EXTERIOR-RATIO the
[exterior coefficient estimate](thm-controller-gap.md#the-inverse-columns)
before the change to control gains gives
$E\ge c^r D_h$ with $c>0$. Substitute into T-RUN-CONTACT
and absorb $c^r$ to prove (1) and the value estimate.

For each fixed bound on the number of runs, (1) uses only
boundedly many derivatives and separates the functions
by a power of the size. A zero of their difference at
the prescribed center is still possible under these
inequalities.
