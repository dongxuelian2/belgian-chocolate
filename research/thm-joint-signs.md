---
id: T-JOINT-SIGNS
status: proved
statement: "For two distinct equal-height trees with r ordinary sign runs, one polynomial realizes the joint signs of all common vertex displacements and any finitely many positive controller differences as in (1),(2). If e counts controller agreements with multiplicity, then e plus twice the number of gaps between opposite runs with any stationary or oppositely moving common vertex is at most r−2. More precisely each such gap with n stationary vertices costs at least 2⌈n/2⌉."
requires: [L-COHERENT-SIGNS, L-GROUP-OPENINGS, T-CONTROLLER-CROSSINGS, T-CYCLIC-MARKS, L-RUN-INVERSE, T-TREE-FACTORS]
---

# Common root movements and controller agreements share a bound

[Structure](main-structure.md) · [L-COHERENT-SIGNS](lem-coherent-signs.md) · [L-GROUP-OPENINGS](lem-group-openings.md) · [T-CONTROLLER-CROSSINGS](thm-controller-crossings.md) · [T-CYCLIC-MARKS](thm-cyclic-marks.md) · [L-RUN-INVERSE](lem-run-inverse.md) · [T-TREE-FACTORS](thm-tree-factors.md)

Take two distinct trees $P,Q$ of equal balanced height, including
any two different ordered winners at the same even cap.
In their split intersection take every leaf on which they
differ, in **increasing segment order**, the reverse of
ordinary partition order. There are $d$ such leaves.
Each has further splits in just one tree. Set $\epsilon_j=+1$
for further splits in $P$ and $-1$ for further splits in $Q$.
Write $r$ for the number of ordinary runs, so there are
$r-1$ transitions in this list. Both signs occur.

Choose any $-1<u_1<\cdots<u_d<1$ for the changed leaves,
and place a point $v_i$ for each common interior vertex in
the same combined order, all positions distinct and in
$(-1,1)$. These are reference positions only. Write $t_i(P)$
and $t_i(Q)$ for the **actual** segment positions and put
$D(t)=\prod_j(t-u_j)$. For the controllers of
T-TREE-FACTORS let $K_P=y_P/x_P$ and similarly for $Q$.

## One polynomial for all the observations

For any finite selection of positive controller arguments
there is a real polynomial $N$ of degree at most $d-2$
such that
$$
 \begin{aligned}
 \operatorname{sgn}N(u_j)&=(-1)^{d-j}\epsilon_j,\\
 \operatorname{sgn}\frac{N(v_i)}{D(v_i)}
                   &=\operatorname{sgn}(t_i(Q)-t_i(P)).
 \end{aligned}                                                \tag{1}
$$
At the chosen arguments $s$, writing $z=(s^2-1)/(s^2+1)$
and $N^*(z)=z^{d-2}N(1/z)$, one also has
$$
 \operatorname{sgn}N^*(z)
               =\operatorname{sgn}(K_Q(s)-K_P(s)).             \tag{2}
$$
One can require zeros of $N^*$ at **all** controller
agreements with at least their actual multiplicities,
including at $z=0$.

Use one group per changed leaf in L-GROUP-OPENINGS.
Observe $g=\log\alpha$ and $-t_i$ for all common interior
vertices. At a slit starting at a common vertex retain the
original boundary copy, as in
[T-CYCLIC-MARKS](thm-cyclic-marks.md). The positions are
continuous by boundary measure, also when the two banks
come together. On each piece they move by the inverse
velocity, including for a multiple mark. Thus per unit $g$
their rows at a free turn $k$ are
$$
       a_i+\frac{b_i}{t_i-k},\qquad
       b_i=\frac{c(1-t_i^2)(T+t_i^2)}{(1+T)(c-t_i)}>0,
                   \qquad T=\alpha^2 ,
$$
by (1) of L-GROUP-OPENINGS. The positions stay in their
combined order with the moving tips, since each moving
cut is within its own changed leaf. The common vertices
stay distinct and interior on the compact box. In particular
their mutual separation is positive for this box and the
coefficients satisfy the bounds of L-COHERENT-SIGNS.
No separation from turns approaching a vertex is needed.

There is a subinterval as required in that lemma.
Keep a single step of one group on a compact interval
strictly inside the step. The derivative of $g$ is at
least that with the other groups closed by the
[positive mixed comparison](lem-run-inverse.md#distances-from-one-run-to-all-the-others).
That argument for monotonicity uses just the two-leaf
inclusion. This derivative has a positive minimum on the
subinterval. On each side of the chosen tip a short open
piece of its bank separates it from any other tip in the
boundary order. The pieces can be chosen away from both
ends of the slit and with harmonic measures bounded
below. Indeed at any interior step position choose smaller
fixed pieces on the two banks still present for all nearby
positions. Their measures are positive and continuous
also through transitions of other groups by the boundary
measure argument of L-GROUP-OPENINGS. Use a finite cover
of the compact parameter set. The Poisson density on the
segment is bounded above, giving the required separation
of this one turn from all the others.

Add the exterior outputs $h(z)=-f(1/z)/z$ of
[T-CONTROLLER-CROSSINGS](thm-controller-crossings.md#exterior-data-in-the-segment-coordinate)
and all jets through one less than the multiplicity at
each agreement. There are only finitely many agreements
by that theorem. The zeroth row after normalization has
the form $A(z)+B(z)k/(1-zk)$ with $B>0$. Differentiating
and dividing by factorials gives exactly the triangular
blocks of L-COHERENT-SIGNS. At equal height $h_P-h_Q$
has the sign and zero multiplicities of $K_Q-K_P$
under this change of variable.

Now take the vector $\lambda$ in L-COHERENT-SIGNS with signs
$\epsilon_j$ and sum zero. Define the polynomial by
$$
       \frac{N(t)}{D(t)}=\sum_j\frac{\lambda_j}{t-u_j}.
$$
The zero sum gives the degree bound and the residues give
(1). Moreover
$$
 \sum_j\frac{\lambda_j u_j}{1-zu_j}
            =\frac{N^*(z)}{\prod_j(1-zu_j)} .
$$
The denominator is positive for $-1<z<1$. The exterior
block gives the prescribed signs and normalized derivatives
of zero through the required orders. This proves (2).

## The cost of a stationary or reversed movement

For each transition $\epsilon_j\ne\epsilon_{j+1}$, the
expected sign for $t_i(Q)-t_i(P)$ between these two
leaves is $\epsilon_j$. In other words the mark moves
strictly toward the changed leaf of $P$ in passing from
$Q$ to $P$. This also orders the positive parameters
$(1+t_i)/(1-t_i)$ as in T-TREE-FACTORS.

Let $e$ count the controller agreements with multiplicity.
For each transition gap write $n_j$ for the number of
stationary common vertices and let $b_j$ be one if
any movement is stationary or has sign opposite to
the expected one, and zero otherwise. Then
$$
             e+2\sum_{\epsilon_j\ne\epsilon_{j+1}}
                  \max(b_j,\lceil n_j/2\rceil)\le r-2 .       \tag{3}
$$
Indeed $N$ has the same strict sign at the two ends of
a transition gap. Its zeros there, counted with multiplicity,
number at least $n_j$ and are even in total. An opposite
sign inside forces at least two. On each of the other
$d-r$ gaps the polynomial has opposite signs at the
ends and spends at least one zero. The exterior uses
at least $e$ zeros on the real projective line, counting
a zero of the reversal at zero as the degree deficit
$d-2-\deg N$. These regions are disjoint. Add the bounds
and use the total $d-2$.

Thus if $e\ge r-3$ every transition gap has the strict
expected movements. Within each gap between equal signs
there is then only one zero available, so the sampled
signs there pass from one end sign to the other just once
when the end signs are included. The bound (3) does
not need equality of the two leaf counts or first place.
It is consistent with a single exchange at equal height.
