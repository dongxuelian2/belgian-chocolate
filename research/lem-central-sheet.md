---
id: L-CENTRAL-SHEET
status: proved
statement: "Let f be a tree map with a pole of order j at −1. Its central inverse is single valued into the exterior of the segment off the cut [v,∞), v=f(c). For any analytic H bounded by (C/δ)^(Cr) there, a jump ≤exp(−B L²) on a fixed local radial pair and values this small over one imply |H|≤exp(−L/3) on a fixed disk at infinity when L≥A r log(2r) and j≥A L."
requires: [T-TREE, L-TREE-GERMS, L-HEIGHT-FLOW, L-EXTERIOR-RATIO, T-CONTROLLER-GAP]
---

# Propagating a jump along the central inverse sheet

[Structure](main-structure.md) · [T-TREE](thm-tree.md) · [L-TREE-GERMS](lem-tree-germs.md) · [L-HEIGHT-FLOW](lem-height-flow.md) · [L-EXTERIOR-RATIO](lem-exterior-ratio.md) · [T-CONTROLLER-GAP](thm-controller-gap.md)

Let $f$ be the map at zero of a tree with at least two
leaves, $v=f(c)$ its radial critical value and $j$ its
order of pole at $-1$. Let $H$ be holomorphic on the
sphere off $[-1,1]$, including at infinity, and suppose
$$
       |H(t)|\le(C/\delta(t))^{Cr},\qquad r\ge2,             \tag{1}
$$
with $\delta$ as in L-EXTERIOR-RATIO. Let $t_\pm(w)$ be
the local inverse pair over $v+w^2$ from L-HEIGHT-FLOW.
Use any fixed sufficiently small disk $|w|<s_0$ there.
We prove that for sufficiently large fixed $A,B$,
$$
 \begin{gathered}
 L\ge A r\log(2r),\qquad j\ge A L,\\
 \sup_{|w|<s_0}|H(t_+(w))-H(t_-(w))|
       +|H(i\alpha)|+|H(-i\alpha)|\le e^{-B L^2}
 \\[2pt]
 \Longrightarrow\qquad
       \sup_{|1/t|\le c_0}|H(t)|\le e^{-L/3}.                \tag{2}
 \end{gathered}
$$
The constants depend only on $C,s_0$. We give details of
the continuation since a chain of equal disks in the
value variable would lose too much in this argument.

## The cut

Use $u$ for a value of $f$. Choose the inverse $T(u)$ on
the upper half-plane supplied by the upper central triangle
of [T-TREE](thm-tree.md#the-two-central-triangles). This
sheet is in the lower half of the source. Its boundary on
$u<0$ is $t<-1$ and on $0<u<v$ is $t>c$. Its simple
point over zero is infinity. Reflection thus defines a
single meromorphic inverse on the plane cut along
$[v,\infty)$, taking values outside $[-1,1]$. On the
two lips at $u=1$ the points are $-i\alpha,i\alpha$.
The upper lip for all $u>v$ is inside the lower source
half-plane, since the open radius from the radial turn
through the one-point to the pole is interior to the
domain. The lower lip is its conjugate. The two branches
extend across each compact part of the open cut, separately.
Indeed away from the critical values this is ordinary
inversion, and the points on these sheets at one are
simple. At $v$ use the square-root coordinate in (2).

Write
$$
          Z(u)=H(T(u)),\qquad J(u)=Z_+(u)-Z_-(u),\quad u>v
$$
where the two subscripts indicate the lips. On a fixed
bounded part of the cut we have uniform inverse disks
away from $v$ and the images stay a fixed distance off
the segment. Here and below take a part $v+s\le u\le C_2$
with fixed small $s>0$. In fact ordinary disks can be
taken a fixed distance from $0,v$ including a disk about
one, since the monodromy around one fixes each of these
two local sheets. Their images miss the real segment,
as real source points have real values, and the real
diameters have nonreal inverses on the chosen lips.
For a quantitative distance use the disk coordinate
$$
              \chi(t)=t-\sqrt{t^2-1},\qquad \chi(\infty)=0 .
$$
Schwarz–Pick from the point $u=1$ on each sheet, along
a bounded chain of overlapping disks, bounds $|\chi|$
away from one on smaller disks. This works uniformly
because $v$ stays in a compact subinterval of $(0,1)$.
Near $v$ use the uniform local inverse pair. At negative
values in a fixed compact interval the same argument
starts at zero, with its inverse point infinity.

In particular $|J|\le C_3^r$ on a fixed chain of disks
from just above $v$ to any fixed point of the open cut.
The smallness assumption in (2) implies
$$
                |J|\le \exp(C_4 r-c_4 B L^2)                \tag{3}
$$
on this compact part, including small disks at any
prescribed finitely many interior points. To see the
propagation, use overlapping disks with smaller disks of
fixed relative radius. Hadamard's three-circles inequality
bounds the log maximum on an intermediate disk by a
convex combination of the inner and outer log maxima
with fixed positive weights. Take the next small disk
inside the intermediate one. There are only a bounded
number of steps, and near $v$ we already have the estimate.

## The logarithmic strip at the pole

Continue the inverse from negative values by writing
$u=-\exp z$. On $\operatorname{Re}z>0$ there is an
analytic lift $\mathcal T(z)$, real and less than $-1$
when $z>0$ is real. Indeed the finite values of modulus
greater than one are regular, and the logarithmic
half-plane is simply connected. Continuation in the
imaginary direction has exact period $2\pi i j$ along
each fiber. A circle of modulus greater than one has the
monodromy of a loop at infinity. The chosen real branch
approaches the pole $-1$ as $u\to-\infty$ and its local
degree is $j$.

The lift takes values off the segment throughout
$$
                   \operatorname{Re}z>0,\quad
                   |\operatorname{Im}z|<\pi j.              \tag{4}
$$
Indeed a real image would require $\operatorname{Im}z=k\pi$,
$k$ an integer. By conjugation the lifts at opposite
imaginary parts then coincide. By the period this forces
$j\mid k$, leaving only $k=0$ in (4).
Consequently
$$
   J(e^z)=H(\mathcal T(z-i\pi))-H(\mathcal T(z+i\pi))
                                                               \tag{5}
$$
for real $z>0$, with analytic continuation in the
corresponding smaller strip. The two signs follow by
approaching the positive axis from the upper and lower
half-planes.

Use a large half-disk
$\operatorname{Re}z>1$, $|z-1|<8L$ for (5). Both shifts
fit inside (4) by the assumption on $j$. Throughout this
half-disk, including the two shifts,
$$
               \delta(\mathcal T)\gg (1+L)^{-C_5}.          \tag{6}
$$
In fact apply Schwarz–Pick to $\chi\circ\mathcal T$ from
$z=2$, where we have the compact bound above. In (4)
one can travel to the indicated points with disk metric
length $O(\log(2L))$. Move first along the real axis to
$10L$, then vertically, then horizontally back. Disks
of radius half the real coordinate fit along the paths
for $A$ sufficiently large. The integral of the reciprocal
radius has the asserted bound. Hence $1-|\chi|\gg
(1+L)^{-C_6}$. The identity
$t=(\chi+\chi^{-1})/2$ gives distance at least
$(1-|\chi|)^2/(2|\chi|)$ to the segment by factoring
$t-\cos\theta$. This proves (6), also for the lifts
over the entire circle $|u|=e^L$ used below.

By (1),(6), the log modulus of (5) is at most
$D=C_7 r\log(2L)$ throughout the half-disk. In a fixed
disk centered at 3 it is at most $C_4 r-c_4 B L^2$
by (3). We claim that for $4\le s\le L$ real,
$$
         \log|J(e^s)|\le D-c_8 B L^2/s .                    \tag{7}
$$
For details use the right half-disk in $\xi=z-1$
with a disk of fixed small radius about 2 removed.
A lower barrier for the harmonic measure of this little
circle is a small fixed positive multiple of
$$
               \log\left|\frac{\xi+2}{\xi-2}\right|
                       -\frac{8\operatorname{Re}\xi}{(8L)^2}.
$$
It vanishes on the straight side, is nonpositive on
the large arc by $\log(1+x)\le x$ for $x\ge0$ and
$|\xi-2|\ge 8L-2$, and after scaling is at most one
on the inner circle. On the real radius $3\le\xi\le L$
it is bounded below by a constant times $1/\xi$.
Apply the maximum principle to the log modulus to get
(7). This is the gain from the growing width in (4).

## Recovering a value near zero

Take $A$ large so $D\le L/10$, and then $B$ large.
By (3),(7),
$$
     |J(u)|\le e^{-4L}\quad(v<u\le e^L),\qquad
     |Z(u)|\le e^{L/10}\quad(|u|=e^L)
$$
on both sides of the cut. At $u_1=1+i e^{-L}$,
$|Z(u_1)|\le e^{-B L^2}+C_9^r e^{-L}$ by the value
assumption and Cauchy's derivative estimate on the upper
sheet at one. Take a fixed disk $|u|\le s_1$ with
$s_1<\min(v/2,1/4)$ uniformly.

Apply Cauchy's formula to $Z(u)-Z(u_1)$ in the cut disk
of radius $e^L$, subtracting the two Cauchy kernels.
The small circle about $v$ vanishes in the limit by
boundedness in the square-root coordinate. The outer
circle contributes $O(e^{-9L/10})$ by the kernel
difference. The two lips give the jump times this same
difference, at a cost at most $O((1+L)e^{-4L})$ since
the integral of $1/|s-u_1|$ up to $e^L$ is $O(1+L)$.
This proves $|Z(u)|\le e^{-L/2}$ in the fixed disk for
the chosen large constants. The inverse near zero
covers a uniform disk at source infinity by the
[expansion there](thm-controller-gap.md#a-disk-at-infinity),
with leading coefficient bounded above and below.
This proves (2).
