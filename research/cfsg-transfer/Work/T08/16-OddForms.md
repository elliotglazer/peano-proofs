# Symplectic and orthogonal displacements

## 1. Statement and a transport rule

**Theorem DO.** For odd $q$ the following simple groups
satisfy the conclusion of [D](15-Displacements.md).

* $\operatorname{PSp}_n(q)$, $n\ge6$ even.
* The simple projective orthogonal groups in dimension
  $n\ge7$, both signs in even dimension.

Thus for any one of these types attaining maximum simple
quotient order and with simple largest occurring cover,
there is a normal occurrence with projected centralizer
rank one. No bound on the odd kernel is imposed.

Inner generation follows from
[FixedGeneration §1](../../HighRank/outer/FixedGeneration.md).
We verify the displacement test of D, adding a transport
rule in the symplectic six-space. For clarity, at a
crossing $x,b$ with $x\in K_b$ let
$$
                  D_x=\pi_b(R_x\cap K_b)\le M_b.
$$
If $x,y$ are matched commuting points in $K_b$, then
$$
           D_y\cap C_{M_b}(\pi_b(x))\le D_x.                \tag{O1}
$$
Indeed $x$ normalizes $R_y\cap K_b$ and a fixed element of
its image has a fixed lift by parity. Apply (C1) at $x,y$.
This applies also on the second side of [D §1](15-Displacements.md):
the elements furnished by (O1) are in the required image,
and to lift a final elementary group we may centralize the
first side by parity in that preimage as in D. It is enough
to have one matched four on the second side, but the same
test works on both sides.

Use the automorphisms from FixedGeneration §1. In split
dimension eight preserve the point family by changing
the identification of the simple group if necessary.
Take a field involution first if one is present. The
fixed basis of FixedGeneration §4 gives a form over the
fixed field up to scalar and the other generator can be
taken linear over that field. It acts by a nonscalar
similitude on the descended form. The descended symplectic
or derived orthogonal group is in the fixed group, in
the latter case by extending commutators. The other
generator acts nontrivially by D §3, so D §§2–3 give
the displacement and the rank at least three.

For a linear projective involution with representative
$T$, scalar square $d$ and multiplier $\mu$, we have
$T^*=(\mu/d)T$, with $\mu/d=\pm1$. We first give
two ways of ending the argument after a displacement,
then consider the skew-adjoint and self-adjoint cases.

## 2. Symplectic four-spaces

Suppose a displacement contains the symplectic group
on a nondegenerate four-space, supported there. Choose
a four of signs on two perpendicular hyperbolic planes
in this four-space. With $l$ the first sign, the
second sign acts nonscalarly on the complementary
$(n-2)$-space of $l$. Thus (D1) contains the full
symplectic group supported there by D §2. For $n\ge8$
this suffices.

If $n=6$ write the three plane signs as $s_1,s_2,s_3$
with product one in $M_b$. Take one lift of this four
inside the relevant $R_f\cap K_b$ as in D §1, giving
matched points $x_i$ mapping to $s_i$. For each $i$,
(D1) on this same four gives the full supported
$\operatorname{Sp}_4(q)$ on the complement of plane $i$
in $D_{x_i}$. The full symplectic group on plane $1$
is in $D_{x_2}$ and centralizes $s_1$, so by (O1) it is
in $D_{x_1}$. Together with the group already there,
we obtain two independent signs and the simultaneous
rotation on all three planes of D §3. Thus $D_{x_1}$
contains an elementary eight as required.

## 3. Orthogonal pairs of signs

In the orthogonal group a sufficient displacement
consists of two independent changes $l,r$ of signs
each on two perpendicular coordinates in a common
orthogonal basis. Indeed on the perpendicular complement
of the two coordinates of $l$, the sign $r$ acts
nonscalarly, and $n-2\ge5$. Now (D1) contains the
derived orthogonal group supported there, as required
by D §§2–3.

Here is a way to obtain these signs. Suppose $v$ acts
as a scalar on a nondegenerate four-space $P+P'$,
where $P,P'$ are perpendicular isometric planes, and
$w$ acts on them by opposite signs after scaling.
Suppose a further nondegenerate plane $Y$ perpendicular
to this sum is scalar for both. Choose matched orthogonal
bases of $P,P'$ with equal respective norms. On any
corresponding pair of axes take the rotation by a
quarter turn. This is a product of two reflections.
Multiply by two reflections on $Y$ representing the
same two norm classes. This is possible since a
nondegenerate binary form represents every nonzero
scalar. The resulting transformation belongs to
$\Omega$ by [FixedGeneration §3](../../HighRank/outer/FixedGeneration.md),
and centralizes $v$. Its displacement by $w$ is the
sign change on the chosen pair. Both pairs are available,
giving the desired conclusion. This argument also applies
to (D1) when $v,w$ are the two chosen inner signs.

## 4. A skew-adjoint generator

Choose $v$ with skew-adjoint representative $T$ if one
exists and let $w$ be the other generator. Write $n=2k$.
In the split case there are dual totally singular halves,
and the fixed group contains $\operatorname{SL}_k(q)$
acting on one and by the contragredient on the other.
In the nonsplit case $E=\mathbf F_q[T]$ is quadratic.
The trace construction of FixedGeneration §4 gives
a Hermitian form over $E$, after scaling a skew-Hermitian
form if necessary. Now the fixed group contains
$\operatorname{SU}_k(q)$ by restriction of scalars.
Both groups lie in the required natural group before
projection, using perfection for the derived orthogonal
group. These are the cases of
[Symplectic §3](../../HighRank/balance/Symplectic.md)
and [Orthogonal §5](../../HighRank/balance/Orthogonal.md).
In particular $w$ normalizes the displayed groups.
In the nonsplit case its representative acts over $E$
linearly or with the involution of $E/\mathbf F_q$,
since it conjugates $T$ to $\pm T$. It preserves the
extension form up to a similitude and the same field
action by the trace pairing.

We check nontrivial action on the indicated group after
projection. By perfection, centralizing projectively
would give actual centralization. In the split case
$w$ cannot exchange the halves while centralizing the
group, by the row calculation for the contragredient in
[D §4](15-Displacements.md). If preserving both halves,
it would be scalar on each, giving the identity or $v$
projectively since its square is scalar. In the nonsplit
case centralizing the special unitary group forces every
isotropic $E$-line to be preserved by its transvections.
Use an orthonormal basis. Each coordinate pair is spanned
by its isotropic lines. Since $k\ge3$, intersections force
each coordinate line to be preserved. On a pair all ratios
$u$ with $u\bar u=-1$ must then be fixed projectively.
In the semilinear case this would require $\bar u/u=-1/u^2$
constant on $q+1>2$ values. In the linear case $w$ is
scalar over $E$, but a scalar $a+bT$ squaring into the
base field has $ab=0$. Again this gives the identity or $v$.

Consequently the indicated special group lies in the
displacement by D §2. For $k\ge5$ its projected signs
suffice. For $k=3,4$ take the two signs $l,r$ negating
coordinates $1,2$ and $2,3$ respectively in this group.
Here one coordinate denotes a dual pair of lines in the
split case and an orthonormal extension line in the
nonsplit case. These give perpendicular nondegenerate
planes in the original space, all isometric. On the
negative four-space of $l$, $r$ is nonscalar. In
symplectic type (D1) gives the supported symplectic
four-space group by D §2, so use §2 above. In orthogonal
type we have $k=4$, and the two equal planes in this
four-space and a further plane give precisely the test
of §3. This deals with every skew-adjoint case.

## 5. All representatives self-adjoint

The linear representatives now commute, since an
anticommuting pair of self-adjoint operators has
skew-adjoint product.

**All squares split.** Scale to square one. There are
three or four nonzero perpendicular character spaces,
since otherwise some nonidentity element is projectively
trivial. For any two of these spaces, some generator $v$
acts as scalar on their sum and a second $w$ separates
them. In symplectic type their sum has dimension at least
four, so D §§2–3 give the supported symplectic group and
we can use §2 for dimension four. In orthogonal type if
any sum has dimension at least five the supported derived
group suffices. Otherwise $n\ge7$ forces the dimensions
$2,2,2,1$ or $2,2,2,2$: a largest dimension three would
leave all others at most one. Two of the planes are
isometric by the two determinant classes of binary forms.
A third plane is available, so choose $v,w$ on these
first two planes as above and use §3.

**A nonsplit square.** Choose $v$ nonsplit and $w$ split
using the product of two nonsquares. Put
$E=\mathbf F_q[v]$ for the quadratic algebra generated
by the chosen representative, $k=n/2$. The form is the
trace of an $E$-form of the same symmetry, and $w$
acts $E$-linearly as an involutory isometry after scaling,
by FixedGeneration §4. It is nonscalar over $E$.
The symplectic or derived orthogonal group over $E$
lies in the fixed group of $v$. In symplectic type $k$
is even, and in either type $k\ge4$. For $k\ge5$ the
action of $w$ is nontrivial by D §3, and D §§2–3 suffice.

For a symplectic four-space over $E$ the same calculation
gives $\operatorname{Sp}_4(E)$ in the displacement.
Take $l$ the sign on one of two perpendicular hyperbolic
$E$-planes, and $r$ the common rotation of D §3. They
form a four after projection over the base field since
$r^2=-I$. On the negative space of $l$ of dimension
four over the base field, $r$ is nonscalar. Thus (D1)
gives the supported symplectic group there. Use §2.

In the orthogonal four-space over $E$, if one eigenspace
of $w$ has extension dimension three, take $w$ as the
fixed generator instead. The other generator acts
nonscalarly on the resulting six-space over the base
field. Its derived orthogonal group suffices by D §§2–3.

Otherwise $w$ splits the extension space into perpendicular
planes. From each choose a line of the same nonzero norm.
Rotation by a quarter turn on these axes is in
$\Omega_4(E)$, since the two reflections in an axis
vector and the sum of the two equal-norm vectors have
norm ratio two, a square in $E$. Displacing by $w$
gives the sign on the two axes. The displacement is
normal in $C_M(v)$. On the perpendicular extension
plane choose a third line of the same norm. A quarter
turn involving it and the first line again lies in the
extension derived group, so conjugation supplies a
second overlapping sign. The two signs are independent
projectively. They negate two out of three perpendicular
isometric planes over the base field, with one plane in
common. The isometries follow by taking the trace of
the equal extension norms. With the third plane outside
the first sign's negative space, §3 applies at (D1)
and finishes the last case.

This proves DO. The additional subgroup test (O1) is
an intersection of two masks on the input tables.
All sign constructions and extensions use the finite
matrix bounds in [D §5](15-Displacements.md). At most
two (D1) steps followed by one transport suffice in
the displacement tests here, and the lifting always
uses subgroups of the original $G$.
