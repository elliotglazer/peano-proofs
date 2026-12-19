# An involution test with a marked inner element

## 1. The assertion at a simple group

Use the notation for canonical lifts and $\mathcal B$ of
[LocalTransfer §§1,6](LocalTransfer.md). Thus $\mathcal B(H)$
asserts that each canonical lift in $H$ is quasisimple. This
implies that the odd core $O(H)$ centralizes each of those
lifts. A useful sufficient condition is that $O(H)$ be cyclic.
Indeed the automorphism group of a cyclic group is abelian,
so every perfect subgroup centralizes $O(H)$. A perfect central
extension of a quasisimple group is quasisimple, since every
element mapping centrally has central displacement and that
displacement vanishes on a perfect group.

Let $J$ be simple nonabelian. Let $v$ act on $J$ with order
dividing two. Suppose a canonical lift $P$ in $C_J(v)$ has
simple quotient $R$ with
$$
                         5\mid |R|.                             \tag{1}
$$
In the applications we also have the following condition:
$$
 \begin{split}
 &T\le\operatorname{Aut}(J)\text{ elementary abelian at two},
      \quad v\in T,\quad 1\ne e\in T\cap J,\\
 & e\text{ belongs to a canonical lift in } C_J(T).
 \end{split}                                                    \tag{2}
$$
We identify $J$ with its inner group. We prove that $P$ is
quasisimple for the alternating and all Lie rows of the
catalogue. We need (2) only to rule out the alternating rows
and the Lie rows in characteristic two.

In the odd classical and odd exceptional rows the argument
also gives the following version without (2). If the odd
classical row has natural dimension at least seven, or if
the odd exceptional row has order divisible by five, then
$\mathcal B(C_J(v))$ holds. In the classical assertion a
small orthogonal factor in the centralizer is covered below.

## 2. The inner element test

If $J$ is alternating, [RootFrame §3](../lifting/RootFrame.md)
excludes (2). For even classical rows apply
[EvenCentralizers](../lifting/EvenCentralizers.md) at $e$.
It gives $O(C_J(e))=1$ and $E(C_J(e))=1$. Applying
[LocalTransfer (2)](LocalTransfer.md) to $C_J(e)$ with the
rest of $T$ excludes (2).

Here is the same assertion for an even exceptional or half
row, including the two small polygon indices. In the notation
of [Radical §§1–5](Radical.md) let $M$ be the full group on
chambers, with $J\triangleleft M$ and $M/J$ a 2-group.
Use its radical iteration starting at $\langle e\rangle$ to
obtain a 2-subgroup $Q$ containing $e$, invariant under
$C_J(e)$ and satisfying $C_M(Q)\le Q$. The 2-group
$C_Q(e)\cap J$ is normal in $C_J(e)$. An odd-order member $y$
of a component or of the odd core of $C_J(e)$ centralizes this
2-group by the component dichotomy or coprime normality.
On $C_Q(e)$ it also centralizes the quotient by that 2-group,
as $y\in J$. It therefore centralizes $C_Q(e)$. For example
every displacement there is fixed by $y$ and has 2-power
order, hence is trivial by iteration.

Put $D=C_Q(y)$. If $D<Q$ there is an $e$-fixed nonidentity
coset $xD$ in $N_Q(D)/D$ by normalizer growth and orbit
parity. Then $x^y x^{-1}$ is fixed by $e$, since $x^e=xd$
for $d\in D$ and $e,y$ commute. Thus $x^y x^{-1}\in D$
and iteration of $y$ gives $x=x^y$, a contradiction. Hence
$y\in C_M(Q)\le Q$ and $y=1$. Every nontrivial component
contains a nonidentity odd-order element. This proves both
vanishings and excludes (2) as in the classical case.

## 3. Odd classical groups

Use [TypeAFactors §§2–3](TypeAFactors.md) and the small-block
calculations of [SeveralTests §4](SeveralTests.md). In the
split eight-space orthogonal case first conjugate the
involution in the automorphism group to preserve the point
family, by [FixedGeneration §1](FixedGeneration.md).
The descriptions are invariant under this change. For the
other dimensions use the same automorphism descriptions
there. The displayed fixed-group calculation of TypeAFactors
uses only the semilinear, similitude and graph descriptions
and decomposition of the form. In particular its block
calculation in §3 does not require the numerical bound for
identification in §5.

Every block in that table supplies special or derived natural
groups, up to scalar kernels, with soluble quotient over the
product. The groups on different summands commute. The
quasisimple groups so obtained are subnormal. In a split
four-dimensional orthogonal block the two commuting factors
are retained separately. On a dual pair the special group
acts also by inverse adjoint on the partner. Field descent,
a graph-fixed form and the nonsplit scalar algebra each give
one such natural group, subject to the same small-block
rule. For clarity, linear and unitary dimension two give
the same special plane group, perfect except at three,
where it is soluble. The symplectic plane is identical.
Orthogonal dimension at most two is soluble. In dimension
three and split dimension four the simple factors, when
present, are the special plane quotients, and the other
four-space has the special plane quotient over the quadratic
field. These facts, including the two commuting central
covers on a split four-space, are the determinant-space
and nonsplit calculations of SeveralTests §4. In dimensions
five and six use also its singular-line proof. Thus the
product of actual components has soluble quotient in the
fixed group. This implies $\mathcal B$ by LocalTransfer
(11). Indeed the image of a perfect canonical lift is
contained in the image of the product modulo the odd core.

If a low-dimensional index is used, the projective line is
excluded by (2). Orthogonal groups of the exterior rows
start in dimension seven. For linear and unitary dimension
at least three and symplectic dimension at least four the
same decompositions apply by the automorphism descriptions
of [FixedInvolutions §1](FixedInvolutions.md). This includes
the symplectic four-space at three. No fixed-generation
assertion on that space is used.

## 4. Odd exceptional groups apart from the algebraic graph

For an inner-diagonal involution, [OddFour §§1–2](OddFour.md)
gives either trivial odd core or an embedding of the odd core
in the multiplicative group of a finite field, by the single
possibly nonidentity root character in (17). Explicitly the
elements are inner actions of torus elements in one common
frame. The remaining simple character is multiplicative
there and all the simple characters together have kernel
the geometric center. Thus the cyclic criterion applies.

For a nontrivial field action modulo the base field degree
use [OddFour §3](OddFour.md), giving trivial odd core also
for the combined field and diagram action of split $E_6$.
For half $G_2$ use [OddRee](OddRee.md). The ordinary
multiple-edge reversals are excluded by
[AlternatingTest §3](AlternatingTest.md) except in $G_2$
at $q=3^f$ with $f$ odd. That group has no factor five in
its order $q^6(q^6-1)(q^2-1)$ and is excluded by (1).
The cyclic exponent test in [OddCoordinates §2](OddCoordinates.md)
leaves only the algebraic diagram involution times an inner
operation in either of the $E_6$ rows. We treat this case
next.

## 5. The two $E_6$ diagram cases

We prove $\mathcal B(C_J(v))$ in this case, without (1) or
(2). Apply [AlternatingTest §§4.1–4.4](AlternatingTest.md).
Its normal form and descent use no hypothesis on alternating
subgroups. Use its simple-root coordinates,
$\sigma$ the graph permutation, $F=\mathrm{Fr}_q$ or
$\sigma\mathrm{Fr}_q$, and
$$
                \tau_0=\operatorname{Int}(t)\sigma .
$$
The two singleton signs at nodes $1,3$ are either both
positive or just the first is negative. The paired simple
values are one. The geometric center is of order dividing
three and $\tau_0$ inverts it. In particular the finite
centralizer in the simple quotient identifies with the
literally fixed subgroup $D$ of $\tau_0$ in $\mathbf G^F$.
Indeed an invariant coset of the finite center, of odd
size, has a fixed point and that point is unique.

Let $U_+,U_-,T_0$ be the two triangular unipotent groups
and the torus of simultaneous fixed points. Write
$B=U_+T_0$. The calculation of AlternatingTest §4.3 gives
$$
     D=\coprod_{w\in W_0} B n_w B,\qquad
     W_0=\operatorname{Stab}_{W^\sigma}
                                  (\text{singleton signs}).   \tag{3}
$$
Indeed the representatives there are fixed by both maps,
so individual fixedness of the remaining factors follows
by uniqueness of the restricted Bruhat coordinates.
The inversion set of $w$ is stable under the diagram
permutation. Each double coset on right $B$-cosets is a
single $U_+$-orbit, hence of odd size.

Use the reflections and representatives giving $W_0$ in
AlternatingTest §4.3. For each generator its normal on the
invariant real space is a singleton root or the projection
of an interchanged orthogonal pair $\beta,\sigma\beta$.
Both signs of the associated root group are available in
$D$. In the paired case the parameters are $u,cu$, where
$c=\beta(t)=\pm1$, with $u\in\mathbf F_q$ in the split
case and $u^q=cu$ in the twisted case. For the singleton
the root is fixed with positive parameter sign and the
full base-field group is present. All $W_0$-transports of
these root groups are present also, since $n_w\in D$.
Each transported positive or negative direction gives a
group of order $q$, the full simultaneous fixed group on
its absolute directions. The positive orientation is
determined by absolute positivity, equivalently by pairing
the normal with a strictly dominant diagram-invariant
vector. The two orientations give a reflection representative
in the group they generate by the rank-one words in that
proof.

For precision every nonidentity $w\in W_0$ sends some
positive direction in this list to a negative one.
Here is an elementary arrangement argument. Take the
hyperplanes perpendicular to the listed normals including
their transports. The list is finite and invariant and
its reflections generate $W_0$. Its action on the invariant
space is faithful, since a strictly dominant invariant
vector has trivial stabilizer in the full Weyl group.
The reflections in walls of the chamber of this vector
generate all the listed reflections. Indeed a path between
two chambers can be chosen to cross one wall at a time,
by a rational perturbation avoiding intersections of
distinct walls. Reflection in each intervening wall takes
the chamber just reached to its neighbor. Inductively all
the walls reached are translates of initial walls. Every
hyperplane occurs as such a wall. Finally a shortest
expression in initial wall reflections cannot cross the
same hyperplane twice along the successive chambers of
its prefixes. The two corresponding conjugates of the
wall reflections would be equal, so deleting the two
letters would leave the product unchanged. A nonempty
shortest expression therefore changes a side. This proves
the assertion, also if one takes $w^{-1}$.

Let $N=O(D)$. The indices $w$ with $n_w\in NB$ form a
subgroup of $W_0$, since the chosen representatives multiply
modulo $T_0$. It has odd order by (3) and
$[NB:B]=[N:N\cap B]$, using the odd sizes of all the cells.
If a nonidentity index occurs, conjugation of $U_+$ by its
representative gives a full negative group in one of the
listed directions in $NB$, by the preceding paragraph.
The opposite is already in $B$. Their words give a
reflection in the index subgroup, impossible. Thus $N\le B$.

The longest element of $W(E_6)$ acts as $-\sigma$. Indeed
it takes the simple system to its negative up to diagram
permutation. The negative identity acts nontrivially on
the order-three quotient of weights by roots checked in
[OddFour §4](OddFour.md), unlike every Weyl element.
Thus the longest element lies in $W^\sigma$ and preserves
the singleton sign vector. Its fixed representative takes
$B$ to the opposite triangular subgroup. By normality
$N\le T_0$. It centralizes $U_\pm$ by the two triangular
commutator intersections and centralizes $T_0$ by
commutativity. The representatives in (3) are products
of the signed fixed unipotents, proving $N\le Z(D)$.
This gives $\mathcal B(D)$.

The arrangement calculation can equally use sign vectors
for the at most $72$ absolute roots. One chooses rational
interior points on a given side by solving the finite
linear inequalities after scaling strict inequalities to
have margin one. For the perturbation choose the new
endpoint off the finitely many hyperplanes spanned by
the initial point and pairs of walls, inside a rational
box in the final chamber. A grid with more choices on
each axis than the number of exclusions suffices by the
polynomial zero bound. This leaves only the fixed finite
Weyl list, the finite field and matrix calculations and
the bounded geometric descent of the cited notes.

## 6. Scope

This proves the assertion of §1. No connectedness claim
for an arbitrary fixed group, nor a classification of the
outer involutions in the even rows, is required. The
literal sporadic rows are separate. In an application the
test is needed only for a simple $J$ admitting the given
$R$ as a section. If one relies on an individual test on
such a $J$, it is enough that **the lift over $R$ in
$C_J(v)$** be quasisimple in the presence of (2).
All these are subgroup, centralizer and automorphism
tests on the actual finite table.
