---
id: T-OVERLAP-ZEROS
status: proved
statement: "For distinct equal-height trees with r runs, (1) bounds the sum of controller agreements, costs of exceptional common root movements and all nonreal zeros of the inclusion difference beyond its forced conjugate pair by r−2. The costs include stationary and reversed movements in the transition gaps."
requires: [L-OVERLAP-MEASURE, T-TREE, T-CONTROLLER-CROSSINGS, T-JOINT-SIGNS]
---

# Counting zeros on both sides of the boundary

[Structure](main-structure.md) · [L-OVERLAP-MEASURE](lem-overlap-measure.md) · [T-TREE](thm-tree.md) · [T-CONTROLLER-CROSSINGS](thm-controller-crossings.md) · [T-JOINT-SIGNS](thm-joint-signs.md)

For distinct equal-height trees take $H,\nu,z_*$ of
[L-OVERLAP-MEASURE](lem-overlap-measure.md#two-domains).
Count the nonreal zeros of $H$ in **both** half-planes with
multiplicity, subtracting one at each of $z_*,\bar z_*$.
Call this count $N$. Write $e$ for the number of agreements
of the oriented controllers at positive real arguments
with multiplicity. Use the changed leaves in increasing
segment order, their signs $\epsilon_j$ and the $r$ runs
as in T-JOINT-SIGNS.

In each gap $j$ between successive leaves of opposite
sign let $n_j$ count common interior vertices whose
segment positions coincide. Let $b_j$ be one if some
common interior vertex there is stationary or moves in
the wrong direction, meaning
$\epsilon_j(t_i(Q)-t_i(P))\le0$, and zero otherwise.
We prove
$$
             N+e+2\sum_{\epsilon_j\ne\epsilon_{j+1}}
                      \max\{b_j,\lceil n_j/2\rceil\}\le r-2 . \tag{1}
$$
The proof uses an integral on the smaller domain. The
polynomial of T-JOINT-SIGNS gives more sign information
on the real observations alone.

## Agreements of the two inverse coordinates

Let $e_0$ count real zeros of $H$ outside $[-1,1]$ and
outside the **closed** additional radial interval if present.
At infinity count the vanishing order of $zH(z)$ there.
These zeros are agreements of the two inclusions. On the
ray left of $-1$ all equal rational values come from the
same boundary label by T-TREE. The same holds on the
right ray for two values on corresponding banks, up to
the smaller of the two turn values. Away from the turns
this preserves multiplicities by local inversion. At
infinity use
$$
 f_P(\Phi_P(z))-f_Q(\Phi_P(z))
                     =f_Q(\Phi_Q(z))-f_Q(\Phi_P(z))           \tag{2}
$$
and the simple zero of $f_Q$ there. In the coordinate $1/z$,
multiplying the rational difference by $\Phi_P(z)$
gives order exactly that of $zH(z)$. This is the order
needed for the controllers by
[T-CONTROLLER-CROSSINGS](thm-controller-crossings.md#back-to-positive-arguments).

If there is an additional radial interval $(a,b)$,
interchange $P,Q$ if necessary so $P$ has the longer
slit and larger turn value. Its two preimages of the
other turn value are $\Phi_P(a),\Phi_P(b)$, with
$\Phi_Q(a)=\Phi_Q(b)=c_Q$. Then
$$
 e=e_0+\begin{cases}
  0 & \Phi_P(a)<c_Q<\Phi_P(b),\\
  1 & \text{otherwise}.
 \end{cases}                                                 \tag{3}
$$
In fact for increasing common values from zero to the
smaller turn value, the two inverse positions on the
first banks increase from 1, and on the other banks
decrease from infinity. Comparing opposite banks therefore
gives exactly one additional agreement if $c_Q$ lies
outside the indicated open interval, including equality
at an end. This agreement is simple since the derivatives
have opposite signs or just one vanishes.

With equal turn values there is no extra radial interval
and $e=e_0+1$. If the turns have different positions
there is one simple opposite-bank agreement. Otherwise
the zero of $H$ at the turn has multiplicity one less
than that of the rational difference in (2). The divided
difference of $f_Q$ has a simple zero there by the simple
turn and the strictly positive derivatives of both
inclusions along the real axis.

## Sign changes of a measure

Select finitely many conjugation-invariant nonreal zeros
including the two forced ones, respecting multiplicities.
The proof applies to all such selections, so we may use
$N$ for the excess of this finite count as well.
In each transition gap use the following extra real points.

* If $n_j>0$ take all stationary vertices once each,
  using their coordinate in the smaller chart.
* If $n_j=0$ and $b_j=1$ take one vertex of reversed
  movement there.
* Otherwise take none.

Write $l_j$ for the number taken. Form a real monic
polynomial $L$ from all the selected finite points,
also including the finite zeros counted by $e_0$.
Include the order at infinity from $e_0$ in the number
$$
                    n=N+2+e_0+\sum l_j ,
$$
but omit it from the degree of $L$.

For any real polynomial $A$ of degree less than $n$,
partial fractions in (4) of L-OVERLAP-MEASURE give
$$
            \int\frac{A(u)}{L(u)}\,d\nu(u)
              =\sum_{v\ {\rm reversed}}\frac{A(v)}{L'(v)}H(v).
                                                               \tag{4}
$$
Indeed all poles at zeros contribute zero, also for higher
orders by differentiation off the support. The integral at
a stationary or reversed vertex converges absolutely by
that lemma. If $e_0$ includes order $j$ at infinity,
the polynomial part has degree at most $j-1$ and integrates
to zero by the expansion of $H$ there.

The signs of $d\nu/L$ on the ordered open support intervals
change at most
$$
              S=r-1-\#\{j:l_j\text{ odd}\}
                         +\mathbf1_{\text{additional radial interval}}
                                                               \tag{5}
$$
times. Only the selected gap points can change the original
alternation on the lower part of the boundary. Take a real
polynomial $A$ with one simple root in each actual sign-change
gap, including the common endpoint if necessary, and with
$A\,d\nu/L$ positive on the open support intervals. At
each selected reversed vertex $v$ there is no sign change
after division, since $l_j=1$. Thus $A(v)/L'(v)$ has
the sign of the original measure immediately to the right,
namely $\epsilon_j$. On the other hand
$\operatorname{sgn}H(v)=\operatorname{sgn}(t_i(Q)-t_i(P))$
by (4) of L-OVERLAP-MEASURE. Every contribution on the
right of (4) is negative. Hence (4) precludes $\deg A<n$.
In particular $n\le S$. Without the extra radial interval
this proves (1), using $e=e_0+1$ and
$l_j+\mathbf1_{l_j\text{ odd}}=2\max(b_j,\lceil n_j/2\rceil)$.

## The last possible agreement

With an additional radial interval the only remaining case
is $n=S=\deg A$. Then the last sign change in (5) occurs.
Write $A(u)=(u-y)A_0(u)$ for the last root $1<y<a$.
The signs of $H(a)$ and $H(b)$ must be strictly opposite.

Indeed integrate $A_0(u)/(L(u)(u-a))$ against $d\nu$.
The result is strictly positive, since replacing $u-y$
by $1/(u-a)$ preserves its sign on the open intervals.
The partial fraction calculation has the extra term
$A_0(a)H(a)/L(a)$. Every term at a reversed point is
still negative, so this extra term is positive.
Next integrate $A(u)/(L(u)(u-b))$. The result is strictly
negative and all terms at reversed points are positive,
forcing $A(b)H(b)/L(b)<0$. The same moment cancellations
apply to both integrands, and the endpoint integrals
converge by L-OVERLAP-MEASURE. Since $A_0(a)/L(a)$ and
$A(b)/L(b)$ have the same strict sign, this proves the
claim. Now $\Phi_P$ is increasing across $[a,b]$, so
(3) gives $e=e_0$. This removes the last possible excess
in (1).
