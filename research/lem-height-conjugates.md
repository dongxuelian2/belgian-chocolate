---
id: L-HEIGHT-CONJUGATES
status: proved
statement: "For degree d=m+1≥3 every root ξ of the rational product (2) of L-PASSPORT-DEGREE has modulus at most 1+exp(152d). This includes all complex conjugates over the rationals of a tree parameter 4δ²−2."
requires: [L-PASSPORT-DEGREE, L-CONTOUR-INVERSE]
---

# A complex bound independent of the field degree

[Fixed orders](main-fixed-order.md) · [L-PASSPORT-DEGREE](lem-passport-degree.md) · [L-CONTOUR-INVERSE](lem-contour-inverse.md)

Again take $f$ in the $u$ coordinate. Of the total ramification
$2d-2$, exactly $2d-3$ is over the three labels. Write $v$ for
the one other branch value. No reality or separation condition
on $v$ is needed.

## Lifting a graph of bounded length

Take the boundary of the rectangle
$[-a,1+a]\times[-a,a]$ in the value plane and add the vertical
divider with real part $b$. Choose $a$ from $1/4,3/4$ so the
boundary is at least $1/4$ from $v$, possible by the distance
between the two boundaries. Choose $b$ independently from
the same pair to give this distance for the divider.
The graph stays at least $1/4$ from $0,1$ also. Its length
is $2+10a\le 19/2$. Its three faces are disks containing
one label each, and one contains $v$ as well.

On each lifted edge the local inverse $u(w)$ at a graph
point is univalent throughout the open disk of radius $1/4$
there. This follows by lifting on the simply connected disk
away from branch values. The inverse omits $0,\infty$ since
both points lie over labels. The [one-quarter estimate](lem-contour-inverse.md#uniform-integral-estimates)
gives
$$
                          |u'(w)/u(w)|\le16 .
$$
Thus the total length of the inverse graph in the metric
$|du/u|$ is at most $152d$. On each connected component
the oscillation of $\log|u|$ is bounded by this number.

## How many components can occur

Each component over a face is a finite covering with
branching only over the label and possibly one simple
extra point. Suppose it has degree $n$ and contains $q$
distinct marks over its label. It has Euler characteristic
$q-\epsilon$, where $\epsilon$ is one if the extra turn
lies in the component and zero otherwise. Indeed lift a
triangulation with the branch values as vertices, subtracting
$n-q$ and $\epsilon$ in the vertex count. One can first
shrink the face by a collar disjoint from all branch values
to obtain an ordinary compact surface with boundary.
It has genus zero as a subsurface of the sphere.

Since $q\ge1$, only disks and at most one annulus can occur.
An annulus has $q=1$, contains the extra turn and its one
mark has weight $n\ge2$. Attaching disks to the inverse graph
does not join separate components. An annulus can join at
most two, so the inverse graph has at most two components.

## The two mixed pairs

If the reciprocal roots over one have modulus one the
claim follows immediately. Otherwise choose $|\lambda|<1$
and put $l=-\log|\lambda|$. The inverse graph meets the
closed disk $|u|\le|\lambda|$ since $0,\lambda$ lie over
different labels. It likewise meets $|u|\ge|\lambda|^{-1}$
by the different labels at $\infty,\lambda^{-1}$.
If these meetings occur on one component then
$2l\le152d$.

Otherwise there are two components and the annulus occurs.
The simple zero $u=1$ cannot lie in that annulus. Its
face component is a disk with just that one mark, so it
contains neither zero nor infinity in the $u$ coordinate.
On the closed disk $\log|u|$ is harmonic up to the boundary
in the sense of a continuous extension. The boundary lies
on a single component of the inverse graph. By the maximum
and minimum principles its range there contains zero.
That component also contains one of the two meeting points,
so $l\le152d$. Now use $\xi=\lambda+\lambda^{-1}$.
