# From fixed-group commutators to reciprocal elementary groups

## 1. A test on simple groups

Use the normal singleton hypotheses of [G §1](05-Reciprocal.md)
with $M$ **simple**, and $r_2(Q_t)\ge2$ at every label
$t\in\Delta$. Assume that the centralizers in $M$ of the
three members of every inner four generate $M$.

Consider the following test entirely on $M$. For every
four $V\le\operatorname{Aut}(M)$ choose $v\in V^\#$ and
start with
$$
                            D=[C_M(v),V].
$$
One permitted step is to choose an elementary group $L\le D$
of rank at least two, $l\in L^\#$, and replace $D$ by
$$
                     \langle L,[C_M(l),L]\rangle .             \tag{D1}
$$
Here $L$ acts by inner automorphisms. Require that one
can reach a $D$ containing an elementary group of rank
at least three. A subgroup of any such $D$ can be used
when verifying the test. In the applications below at
most one step is needed. Fixed choices of finitely many
steps also work, or one can test reachability on the
subgroup masks in at most $2^{|M|}$ rounds.

**Theorem D.** If $M$ passes this test, there is no large
crossing. In particular [C](04-Singleton.md) rules out
these hypotheses. Combined with [J$^{++}$](10-ThirdPoint.md),
this gives a normal occurrence of projected centralizer
rank one for any maximum simple quotient type passing the
test whose largest occurring cover is simple.

We prove it with the actual membership requirements of G.
At a large crossing $a,b,F$ let $\rho_b$ denote action
on $M_b$. For $f\in F^\#$, $F\le R_f$ by (C1).
Then $C_{K_b}(f)$ projects onto $C_{M_b}(\rho_b(f))$
by odd fixed lifting, and
$$
         [C_{K_b}(f),F]\le R_f\cap K_b .
$$
Indeed $C_{K_b}(f)$ normalizes $R_f$ and $F$ normalizes
$K_b$. The kernel of projection on this intersection
is odd. In particular $D$ at $v=\rho_b(f)$ lifts in the
sense that each 2-subgroup of $D$ lifts there. Each
elementary $L$ in the test has such a lift $\widetilde L$.
Its members are matched with $f$, and each
$y\in\widetilde L^\#$ is an internal point at $b$ and
a crossing with $b$ since $M_b$ is simple. By (C1),
$\widetilde L\le R_y$. Hence the same argument at $y$
puts all of (D1) in the projection of $R_y\cap K_b$.
This proves the assertion at every step.

We obtain $x\in F_1\le R_x\cap K_b$ of elementary rank
at least three. Since $F_1\le K_b$, it acts trivially
on $Q_b$ in projection. Thus $C_{R_b}(F_1)$ maps onto
$Q_b$ by parity, and contains a four $E$ through $b$ by
the rank assumption and centrality of $b$ in $H_b$.
This is the opposite large crossing at $b,x$.

Apply the test to the action of $E$ on $M_x$. In this
application retain commutation with $F_1$ at every step.
For a current point $e$ we have $[F_1,e]=1$ and
$F_1\le K_e$, initially by (C1) since $e$ is matched
with $b$. Then $F_1$ normalizes $K_x\cap R_e$ since
it fixes $x,e$, and acts trivially on its projection
at $x$ since $F_1\le R_x$. The fixed group still projects
onto that image by parity. Thus lift each next elementary
group centralizing $F_1$. Its nonidentity points are
matched with $e$, so (C1) preserves membership of $F_1$
in their canonical lifts. The same choice at the end
gives $y\in E_1\le R_y\cap K_x$ of rank at least two,
commuting with $F_1$, with $F_1\le K_y$.

Now $x,y,F_1,E_1$ give (G1). Both four-generation
requirements (G2) hold by the given hypothesis on inner
fours. One rank is at least three, so [G](05-Reciprocal.md)
and [H](06-Pairs.md) contradict this configuration.
This proves Theorem D.

## 2. Elementary group facts for the test in odd characteristic

Here are the small representation facts used in the
applications. We work over odd finite fields. In
$\operatorname{SL}_k$ or $\operatorname{SU}_k$, $k\ge3$,
the projective image is simple and the original group
is perfect. For the linear case see the elementary argument
in [Linear §1](../../HighRank/balance/Linear.md). For the
unitary case we give details, also useful in the other
two types. In a nondegenerate Hermitian space the singular
line stabilizer has a normal abelian transvection group
into its line. Its conjugates generate the special group:
on every nondegenerate plane use the identification with
$\operatorname{SL}_2$ from
[FixedInvolutions §2](../../HighRank/outer/FixedInvolutions.md)
and generation by the opposite transvections. Special
groups on orthonormal coordinate pairs generate the
whole group by clearing two entries as in
[FixedGeneration §6](../../HighRank/outer/FixedGeneration.md).
All the transvections are commutators, including at three:
scale a hyperbolic pair by $\lambda,\bar\lambda^{-1}$
with $\lambda\bar\lambda\ne1$, correcting the determinant
on a perpendicular unit line. This scales the transvection
parameter by the nonidentity norm or its inverse.

In a symplectic space of dimension at least four the
transvection groups are again normal abelian subgroups
of the point stabilizers and generate by
[Symplectic §2](../../HighRank/balance/Symplectic.md).
The short-root commutator on two pairs
$[X_{ij}(a),X_{j,-i}(b)]=L_i(2ab)$, with a possible
sign change according to the chosen basis, gives all
the long transvections. This proves perfection also at
three. In dimension two over a field of size at least five
use the diagonal matrix and row reduction as in the
linear case.

For a nondegenerate quadratic space $W$ of dimension
at least five, use $\Omega(W)=O(W)'$. The transformations
$T_e(z)$ of [FixedGeneration §3](../../HighRank/outer/FixedGeneration.md)
in a singular direction $e$ form an abelian normal group
in its point stabilizer. They generate $\Omega(W)$ as
the point varies, by the reflection and norm argument
there. The group is perfect: for a hyperbolic pair through
$e$ the parameter space is its perpendicular complement
of dimension at least three. The derived isometry group
therein acts irreducibly and nontrivially on the parameter
space by the last calculation of that section. Taking
displacements gives the whole space, hence all $T_e(z)$
are in the derived group of $\Omega(W)$.

For each of these formed groups the point action on
singular lines, or all lines in symplectic type, is
primitive with scalar kernel. Here are details of the
tests used. Ordered pairs of distinct points are
distinguished just by perpendicularity, by matching
hyperbolic frames. For a unitary group one can adjust
the determinant by inverse conjugate scalings on a
hyperbolic pair preserving the two lines, extending
a totally singular pair to a frame when necessary.
For $\Omega(W)$ start with the full isometry group.
Its quotient by $\Omega(W)$ is generated by two
reflection images represented by the two norm classes
by FixedGeneration §3. A nonsingular perpendicular
vector supplies one class, and the hyperbolic scaling
by a nonsquare and its inverse supplies the product
of the classes. Indeed on a hyperbolic pair the reflection
in $e+c f$ for $B(e,f)=1$ exchanges the axes with
coefficients $-c,-c^{-1}$. These corrections preserve
the two given lines, choosing a pair in an adapted
frame. In the perpendicular case there is a nonsingular
perpendicular vector in the complement of two hyperbolic
pairs since $\dim W\ge5$. In the other case one pair
suffices. The matching of complements in the quadratic
case uses diagonalization and determinant square class:
a nondegenerate binary form represents every nonzero
scalar by the split pair or quadratic norm, permitting
the first diagonal entry to be prescribed successively.
In the unitary case norm surjectivity gives orthonormal
bases.

If both point relations occur, neither together with
equality is transitive. A hyperbolic pair has a common
perpendicular point in a second pair, and two distinct
perpendicular points have a common nonperpendicular
point by adding their dual vectors. If only one relation
occurs the action is doubly transitive. This proves
primitivity. The kernel on points is scalar: this is
immediate on all lines, and on isotropic lines use
[Unitary §1](../../HighRank/balance/Unitary.md) or
[Orthogonal §1](../../HighRank/balance/Orthogonal.md).
Any nontrivial normal subgroup of the faithful projective
image is transitive. The quotient by it is generated by
the image of the abelian normal group in one stabilizer
since all its conjugates have that same image. Perfection
then gives the asserted simplicity of the projective
groups.

In particular for any perfect subgroup $J$ with simple
central quotient supplied in this way and normalized by
an operator $w$, a nontrivial action on the simple
quotient gives $[J,w]=J$. Indeed the commutator subgroup
is normal in $J$ with full image, hence equals $J$ by
perfection. If $w$ exchanges two commuting copies the
same conclusion for each factor follows by commuting
the displacements $x^{-1}x^w$ again with the first
factor. Here we take displacements in the full ambient
fixed group, in which their subgroup is normal.


## 3. Useful subgroups with elementary rank at least three

In these tests all subgroups are projected to the ambient
projective group. A supported subgroup acts trivially on
a specified nonzero complementary summand, so no scalar
is lost in projecting it. We use the following elementary
counts, valid also in restriction of scalars and in
scalar extension of the natural representations.

* On $k$ ordinary or orthonormal coordinates, the
  even sign changes in the special linear or unitary
  group have rank $k-1$. In projective image one loses
  at most one rank, and loses none for odd $k$.
* On $k$ perpendicular nonsingular quadratic lines take
  even sign changes separately on the two norm square
  classes. These lie in $\Omega$ by conjugacy of
  reflections of the same norm class and have rank at
  least $k-2$. In projective image one loses at most
  one, and loses none for odd $k$.
* On $h$ hyperbolic pairs in a symplectic space one
  has $h$ independent signs. If the total sign is killed
  by projection, take also the same rotation
  $\left(\begin{smallmatrix}0&1\\-1&0\end{smallmatrix}\right)$
  on every pair. Its square is the total sign and it
  commutes with all the signs. Thus the projected rank
  is still at least $h$.

The linear centralizer of any of the groups in §2 on
its natural space consists of scalars. This follows by
centralizing the transvections and hence preserving their
directions. For the quadratic group use that the square
of $T_e(z)-1$ has image $ke$ for nonsingular $z$. To see
the scalar assertion also in small dimension, a map
preserving every singular line preserves both axes of
a hyperbolic pair and their perpendicular complement
when it is a similitude. For an arbitrary invertible
linear centralizer it preserves the singular perpendicular
hyperplanes as well by the kernels of the same operators
(the squares in the quadratic case). Apply it to the
singular lines with representative $e+z+cf$ with $z$
in the complement and $c$ chosen for norm zero. Their
$e$-coefficient forces scalar action on the complement,
and $c\ne0$ for some $z$ forces the same scalar on $f$.
When the space is a unitary plane, distinct isotropic
lines already suffice. Scalar conclusions hold for
projective centralizers of the perfect groups by
perfection, since scalar displacements are homomorphisms.

## 4. Simple linear and unitary groups in odd characteristic

**Theorem DA.** Take
$M=\operatorname{PSL}_n(q)$ or $\operatorname{PSU}_n(q)$,
$q$ odd, $n\ge5$. Then the hypotheses on automorphism
fours and inner generation in D hold. In particular a
maximum such type with simple largest occurrence passes
directly to the projected rank-one problem. The
component is normal at that occurrence.

By [FixedGeneration §§1,6](../../HighRank/outer/FixedGeneration.md)
we have the required inner generation. We use the
matrix forms of the automorphism fours there. We show
that the displacements for a suitable $v$ contain a
group from §§2–3, possibly requiring one application
of (D1). Denote the second generator by $w$.

**Field and polarity cases.** For a linear group, if
$V$ has a field involution $v$ without graph change,
straighten it over the field $k_0$ of size $\sqrt q$ by
the norm rescaling and fixed basis of FixedGeneration §4.
Choose $w$ without field change. Its matrix or polarity
matrix is over $k_0$ after scalar change by projective
commutation. It normalizes the fixed group supplied by
$\operatorname{SL}_n(k_0)$ and acts nontrivially on it.
For linear $w$ this follows from §3. A polarity cannot
fix all elementary transvections. The transvections with
matrix units in one row have common image direction of
the displacement and distinct kernels, while their
inverse transposes have distinct image directions.
A common matrix conjugation cannot undo this, and
projectively equal unipotents are equal. Hence $D$
contains this special group by §2, as required.

If the linear group has a graph involution $v$ and
the preceding case is absent, choose $w$ linear.
The polarity gives a symmetric, alternating or
Hermitian form, the last possibility with quadratic
field change. The generator $w$ acts as a similitude.
The corresponding fixed subgroup is supplied by
$\Omega_n(q)$, $\operatorname{Sp}_n(q)$ or
$\operatorname{SU}_n(\sqrt q)$ respectively. In the
unitary ambient group a nontrivial field projection
likewise gives a generator $v$ conjugate to quadratic
conjugation. The Gram matrix is proportional to a
symmetric or alternating matrix on the fixed basis,
and $w$ can be taken linear over the fixed field and
acts as a similitude there, by
[Unitary §5](../../HighRank/balance/Unitary.md).
The same first two fixed subgroup tests apply. In all
these cases $w$ cannot centralize the indicated group
by §3, so §2 puts that group in $D$. The ranks in §3
are at least three, using $n\ge6$ in even dimension.

**Commuting linear representatives.** We may assume
that both generators are linear. A representative
squares to a scalar, and projective commutation
gives either commutation or anticommutation by
squaring once. For a unitary group scale to obtain
representatives squaring to one, as in FixedGeneration
§6, with multiplier $1$ or $-1$. For commuting
representatives these multipliers give a character.
If some multiplier is $-1$ take $v$ in its kernel and
$w$ outside it. The two eigenspaces of $v$ are
nondegenerate, and $w$ acts by multiplier $-1$ and
squares to one on each. Its two eigenspaces within
each are totally isotropic duals. Thus both dimensions
for $v$ are even, and the larger is at least four.
On that space $w$ is nonscalar, so $D$ contains its
supported special unitary group. For a linear group
with some nonsplit representative, take $v$ split
and $w$ nonsplit by the square classes of the scalar
squares. Again $w$ acts nonscalarly on each eigenspace
of $v$, each has even dimension and the larger one
gives a supported special linear group of dimension
at least four. Each of these groups suffices by §3.

Otherwise the representatives square to one with
simultaneous eigenspaces, perpendicular in the unitary
case. At least three sign characters occur, since on
just two some nontrivial element would be scalar.
Choose the two largest spaces. Their dimensions sum
to $k\ge3$, and some $v$ is scalar on their sum while
$w$ distinguishes them. The sum is a full eigenspace
for $v$, with the other nonzero. By §2, $D$ contains
the supported special linear or unitary group of
dimension $k$.

**Anticommuting representatives.** Write $n=2k$.
Indeed over a splitting field either representative
interchanges the halves for the other. Thus $k\ge3$.
If $v$ splits with nondegenerate halves in the unitary
case, or splits at all in the linear case, $w$ exchanges
the two commuting supported special groups on these
halves. Both belong to $D$ by §2.

If in the unitary case the halves are totally singular,
$C_M(v)$ contains $\operatorname{SL}_k(q^2)$ acting
naturally on one and by the conjugate contragredient
on the other. This subgroup is normalized by $w$
and not centralized. Indeed $w$ exchanges the halves,
so a centralizing $w$ would identify the image directions
of elementary displacements in a fixed row with the
distinct directions of the conjugate contragredients.
In the linear case with $v$ nonsplit, write its
algebra as the quadratic extension of the base field.
The fixed group contains $\operatorname{SL}_k(q^2)$
by restriction of scalars. The other representative
acts semilinearly with the nontrivial field change
on this extension. It cannot centralize all elementary
matrices, since fixing the matrix units with coefficient
one forces the accompanying matrix scalar and then
a coefficient outside the base field is moved.
These groups too are in $D$ by §2.

**One further displacement.** In a supported special
group only $k=3$ needs attention. Take the four $L$
of signs generated by $l$ negating coordinates $1,2$
and $r$ negating $2,3$. The complementary space to
coordinates $1,2$ has dimension $n-2\ge3$, and $r$
acts nonscalarly there. Thus (D1) contains the
supported special group on that space. For $n\ge6$
this suffices. For $n=5$ its even signs together
with $l$ have projected rank three, since the negative
identity on three coordinates does not have determinant
one.

For either $\operatorname{SL}_k(q^2)$ on paired halves
or by restriction of scalars, take the same two
overlapping signs on its $k$ coordinates. They remain
independent after projection, as every nonidentity
product has both signs occurring. Now $l$ has a
four-dimensional negative space with nonempty
complement, and $r$ acts with two different signs
on that space. In the unitary case this is a
nondegenerate four-space by the dual basis choice.
Thus (D1) contains a supported special group of
dimension four. This finishes DA.

## 5. Bounds

In the finite-table convention of
[the transfer note](03-Transfer.md), the only new
iterations are the optional reachability test of §1
and the fixed-group commutator calculations. Store
a subgroup by its mask, using at most $2^{|M|}$ masks
and at most that many strict enlargements of the
set of reachable masks. A commutator subgroup is
generated by at most $|G|^2$ products before closure.
The explicit proof of DA uses at most one step
independent of the parameters. Matrix and frame
searches use the bounds of FixedGeneration §9.
The centralizer comparisons are within the given
group tables, and (C1) supplies the transported
isomorphisms. No step requires a model of $G$ in
the catalogue.
