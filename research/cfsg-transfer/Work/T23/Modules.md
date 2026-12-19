# The binary constituents when centralization escapes

Use [E](Even.md) and the notation of [C](Cost.md), always with
$C_D(O_3(D))$ even. A simple module means a nonzero irreducible
module. The kernel at three is taken inside $P$.

**Lemma B.** Suppose $D_0\le A$ is a simple binary $D'$-submodule
with $r_3(C_P(D_0))\le1$. Then $C_G(Z)\not\le H$, and
$J(T)\le U_*$. The only possibilities surviving the displacement
test below are as follows.

1. Two natural modules in tensor product over a field
   $F=\mathbf F_{2^\ell}$, one for the full group
   $\operatorname{SL}_2(F)$, the second for a linear factor
   over a subfield or for a dihedral image of $R_D\rtimes\Sigma_0$
   with cyclic rotation group of 3-power order. Restrict scalars
   to the binary field. The remaining factors act trivially.
2. Only $R_D\rtimes\Sigma_0$ acts, with $k=1$, $R_D$ faithful of
   3-rank two, $\Sigma_0=C_2^2$, and $D_0$ the regular four-space
   of $\Sigma_0$.

The rest of the exclusion is in [Kernel](Kernel.md).
This lemma uses submodules, not arbitrary composition factors.

## 1. The absolute constituents

Extend scalars to a finite splitting field of characteristic two
for all representations used below. A simple binary module gives
a semisimple sum of absolutely simple modules forming one
Frobenius orbit of isomorphism types, with equal multiplicities.
Indeed the sum of all simple submodules after extension is nonzero
and Frobenius-stable, hence descends by the unique reduced row
basis. The same applies to the sum for any Frobenius orbit of
types. The finite splitting procedure and the matrix span test
are in [B6, ThreeModules §1](../../B6/ThreeModules.md).
We can keep the common multiplicity as a positive factor in
the lower bounds. Write $\ell$ for the orbit length. All absolute
constituents have the same group kernel by Frobenius.

For a direct product an absolutely simple module is the tensor
of absolutely simple modules. Indeed the sum of simple modules
of a given type for one factor is invariant, hence is the
whole module for a type that occurs. Its multiplicity space
carries the other factors by the matrix span test, and is
simple by taking tensor subspaces. Iterate this argument.
In particular all involution displacements in one tensor factor
contribute at least their ranks times the complementary dimension,
even if an involution acts simultaneously elsewhere. This follows
from the two possible Jordan blocks, since a regular block tensored
with any involution module is free, by changing basis in the
interchanged copy.

Distinguish the linear factors $\operatorname{SL}_2(2^{d_i})$,
including $\operatorname{PSL}_2(5)$ at $d_i=2$, and the remaining
factors, called exceptional in this proof. At most one factor is
exceptional, and if present every linear factor has odd $d_i\ge3$.

For a linear factor the absolute simple modules are indexed by
subsets of the $d_i$ binary digits. Take the tensor of the
natural two-spaces with Frobenius twists at the selected digits.
Here is the calculation, also for even $d_i$. Write
$q_i=2^{d_i}$, and let $a$ be the integer with exactly those
digits set. The opposite translations of a highest vector have
coordinates $x^b$ for all subsums $b$ of $a$. These functions
on the field are independent by degree $<q_i$. Thus the vector
is cyclic under the opposite translations. The same statement
on the dual, with the two axes exchanged, gives only a line
of fixed vectors under the original translations. Any nonzero
submodule contains that line and hence its orbit. The diagonal
weight there determines $a$ modulo $q_i-1$, with the two endpoints
distinguished by dimension. These $q_i$ absolute simples exhaust
the possibilities by the counting principle of ThreeModules §1.
Indeed semisimple classes of determinant one are determined by
trace except for the distinction from unipotents at trace zero.
Only the identity of trace zero has odd order. For distinct roots
the centralizer in the general linear group supplies all
determinants by a split factor or a field norm.

If $u_i>0$ digits are used at this factor, the shift by $\ell$
preserves their set, so
$$
                      d_i\le u_i\ell .                             \tag{B1}
$$
The dimension is $2^{u_i}$, and an involution involving this
factor costs half the total dimension on the tensor by freeness.

For an active exceptional factor let $w=2$ in the odd linear
case and $w=3$ at index five, the Sylow 2-ranks. Its absolute
dimension is at least $w+3$ and each involution costs at least
$w$. For the odd prime $p\ge11$ use the orbit of a nontrivial
translation weight under the split multipliers of order
$h=(p-1)/2$, giving dimension at least $h$ and cost at least
$(h-\gcd(h,2))/2$ by [ExcessRows, §3](../../HighRank/three/ExcessRows.md),
formula (2). This argument takes place over the splitting field.
At index five use the order-six action on the nineteen in
[VI, Chapter 14](../../Abelian/14-five.tex). A moved weight gives
six distinct characters, paired by inversion. An inverting
involution exists by taking the 2-part of the order-six lift
in the normalizer of order $19\cdot6$. All involutions are
conjugate, giving the bound.

## 2. Coordinate zero

Write $B_R=R_D\rtimes\Sigma_0$. On its absolute simple module
the restriction to $R_D$ is semisimple by averaging. The types
occur in a single $\Sigma_0$-orbit of length $t$, a power of two,
and have common dimension $h$. Each occurs once. To see this,
fix a type and its stabilizer in $\Sigma_0$. For generators of
that stabilizer choose intertwining operators on the simple
$R_D$-module and normalize them to have 2-power order dividing
the respective generator orders. This is possible since their
corresponding powers are scalars and squaring is bijective on
field units. Pairwise commutators are scalars, hence trivial
by taking powers of two. Using a cyclic decomposition gives
an extension to the stabilizer. Its action on the isotypic
space is this action times a representation on the multiplicity
space by the matrix span test. Any fixed line on the latter
gives a submodule whose distinct translates lie in distinct
types. Simplicity gives multiplicity one.

If $h>1$ then $h\ge3$, since a 3-group has no absolutely simple
two-space in characteristic two. For the latter fact, a nonabelian
image has a noncentral element central modulo its center, whose
eigenspaces, at least two by nonscalarity, are permuted by the
3-group. In dimension two they are separately invariant. An
abelian image already acts by scalars.

For $t=1$ and $h=1$ the action is trivial, since the commutator
$[R_D,\Sigma_0]=R_D$ and field units have odd order.
For $t=2$ and $h=1$ the two linear characters are inverse,
since their product is invariant and again kills $R_D$.
Their image is cyclic, nontrivial, with the two lines interchanged
by an involution in the image, and the stabilizer acts trivially
on both. This is the stated dihedral case. If $r_3(R_D)=1$
and the action is nontrivial, this case always holds since
$R_D$ is cyclic and $\Sigma_0$ inverts it.

If $t=1$ and $h>1$, a nonidentity central three of the image
of $R_D$ acts by a primitive cube-root scalar. Thus $\ell$
is even. Moreover the action of any lift of this scalar
from $R_D$ on $D_0$ commutes with $\Sigma$ on every constituent,
and hence on $D_0$. Its preimage in $R_D$ need not admit an
order-three representative of that scalar. The full preimage
of its cyclic subgroup is a nontrivial 3-subgroup acting
through scalars on the constituents.

For $t\ge2$ every effective involution on this coordinate
either exchanges all types in pairs or fixes them all, by
commutativity of $\Sigma_0$. In the latter case it is nontrivial
on every one by transitivity. Thus it costs at least $t$ when
$h>1$. When $h=1$ the exchange case is forced and the cost
is $t/2$. In particular outside the trivial, dihedral and
$t=1$ cases the absolute dimension is at least four and
every effective involution costs at least two.
All of these estimates apply to the effective operators of C,
regardless of lifting in $T$.

## 3. Exceptional factor active

Let $m$ be the number of linear digits used in all the other
factors, adding one if the dihedral case of §2 occurs.
The image in coordinate zero has 2-rank at most $3-k$
by [Elementary, §1](../../HighRank/three/Elementary.md).
A single active simple factor with trivial coordinate zero
is impossible since the other components supply a plane in
the kernel at three.

If some linear factor is active, then $k\ge2$ and coordinate
zero is trivial or dihedral. Thus $s\le w+m\ell$ and every
involution costs at least $w2^m\ell$, by §1 since
$(w+3)/2\ge w$. This is strictly greater than $2s$.
For $m=1$ we have $\ell\ge3$ and for $m=2$ also $\ell\ge3$
since a nonempty digit set of size at most two in an odd
degree at least three has full period. For $m\ge3$ the
inequality follows at once by doubling. This contradicts C.

Suppose no linear factor is active. Coordinate zero must
be nontrivial. In the dihedral case $s=w+1$ and the cost
on every involution is at least $2w>s$. In the case
$t=1,h>1$, $s\le w+2$, and the respective costs from
the exceptional and the zero coordinates are at least
$3w\ell$ and $(w+3)\ell$, both greater than $s$.
Thus C §2 gives $C_G(Z)\not\le H$ in either case.
This is impossible. In the dihedral case $C_P(D_0)$ contains
a three independent of the exceptional factor, since the
remaining 3-rank is two mapping to a cyclic group. In the
$t=1$ case use the 3-subgroup acting by scalars from §2.
In either case that three and a three normalizing the Sylow
group of the exceptional factor normalize the nonzero space
$C_{D_0}(S)\le Z$, contrary to escape.

In the remaining cases $s\le w+2$. Any involution involving
coordinate zero costs at least $2(w+3)\ell>2s$.
A pure exceptional involution costs at least $4w\ell\ge2s$.
A subgroup consisting only of pure exceptional involutions
has rank at most $w<s$. Thus (C1) is strict throughout,
also impossible.

## 4. An active linear group with a larger coordinate zero

Suppose all active simple groups are linear and coordinate
zero is nontrivial and not dihedral. By §2 necessarily $k=1$,
so there is a single linear group, of degree $d$, using $u$
digits. Then $s\le d+2\le u\ell+2$.

If $t=1,h>1$, each involution projecting nontrivially on
the linear group costs at least $3\cdot 2^{u-1}\ell$.
A pure coordinate-zero involution costs at least $2^u\ell$.
Both numbers exceed the ranks of any corresponding elementary
subgroup, using $\ell\ge2$ and the rank bound two for a pure
subgroup. Thus $C_G(Z)\not\le H$ by C §2. For $d$ even a
three in the split linear torus together with the scalar
preimage of §2 again controls $C_{D_0}(S)$, impossible.
For $d$ odd one has $\ell\ge6$ if $u\le2$, by full period
and even $\ell$. Thus
$$
  3\cdot 2^{u-1}\ell>2u\ell+4,\qquad 2^u\ell>u\ell+4
$$
for $u=1,2$ and also for $u\ge3$ using $\ell\ge2$.
These are the two strict tests in C, a contradiction.

Otherwise every involution costs at least
$2^{u+1}\ell\ge2u\ell+4\ge2s$.
For $u=1$ use $\ell\ge d\ge2$, for $u=2$ use $\ell\ge1$
and for $u\ge3$ the middle bound is strict. To obtain equality
in (C1) would require $s=u\ell+2$, $r_2(B)=s$ and dimension
four on the absolute module of coordinate zero, since $B$
has a nontrivial projection to the linear group. Thus $h=1$,
$t=4$ and $B$ contains a pure rank-two subgroup acting by
the full regular permutation group on the four types.
Its common fixed space has dimension just one there, since
a vector is determined by one component and the fixed space
is nonzero. The resulting cost $3\cdot2^u\ell$ is larger.
This proves strictness, contradicting C.

## 5. Products of digits

Suppose some linear factor acts and only linear and dihedral
factors act. Use $m$ as in §3, so $m\ge2$ by the kernel
restriction and $s\le m\ell$. Each digit can be written with
two basis elements $1,x_i$ on which translation is
$x_i\mapsto x_i+a_i$. For a dihedral digit take the single
nonzero parameter one. A tensor is thus a square-free polynomial
in $m$ variables. For a nonzero elementary $B\le S$ write
$b=r_2(B)$ and $v$ for the dimension of the span of its
parameter vectors over the splitting field. Then
$$
                 b\le v\ell,\qquad
                 d_{D_0}(B)\ge (2^m-2^{m-v})\ell .                 \tag{B2}
$$
For the first assertion, the parameter vectors are fixed by the
$2^\ell$-power operation followed by a permutation of the digits
by periodicity. Vectors independent over the fixed field
$\mathbf F_{2^\ell}$ are independent over the splitting field.
Indeed in a shortest relation normalize one coefficient to one
and subtract the transformed relation. Hence the binary
dimension of their span over the fixed field is at most $v\ell$.
This applies also on every Frobenius twist.

For the second assertion the top-degree part of a common
invariant is killed by contraction with every parameter vector.
This is the degree-one drop of the translation difference.
In degree $r$ identify the square-free monomials with the
basis of the $r$-th exterior power in characteristic two.
The simultaneous kernel of the contractions has dimension
$\binom{m-v}r$ by extending independent parameter vectors to
a basis. Filtering the invariant space by degree gives the
sum $2^{m-v}$ as an upper bound on its dimension.
Summing over the orbit proves (B2).

For $m\ge3$, $2^m-2^{m-v}\ge m+v$.
At $m=3$ equality requires $v=1$, and the higher inequalities
are strict by doubling for $v\le m-1$ or direct substitution
at $v=m$. Thus C applies. In equality the fixed space of $B$
is that of any one of its involutions, since this already
costs half the dimension and equality requires $m=3,v=1$.
This fixed space contains the corresponding displacement,
giving the centralizer condition by (C2).

Let $m=2$. These must be two distinct factors, or a linear
factor and the dihedral coordinate, since a single active
simple coordinate is insufficient. The two degrees divide
$\ell$, giving degree one to the dihedral parameter. The
rank is the sum of these degrees. If both degrees are proper
divisors then $s\le\ell$ and every involution costs at least
$2\ell$. Equality in (C1) would require $b=s=\ell$, hence the
full translation group with $v=2$, contradicting (B2).
Thus one linear group has degree $\ell$. In all cases (B2)
gives strict displacement above rank, so C §2 gives the two
conclusions on $C_G(Z)$ and $J(T)$.

To realize the tensor over $F=\mathbf F_{2^\ell}$ take the
independent field twists of the two linear groups. For a
dihedral coordinate the two rotation eigenvalues are inverse
and their sum lies in $F$ by Frobenius periodicity. Use the
split diagonal model if the roots are in $F$, otherwise
multiplication on the quadratic extension by an element of
norm one, with field conjugation for the interchange.
These exhaust the required absolute actions, since rescaling
a pair of eigenvectors normalizes an interchanging involution.
They act in $\operatorname{SL}_2(F)$.
The restriction of the tensor to the binary field is simple.
Indeed after splitting it consists of the $\ell$ distinct
Frobenius conjugates once each, by the decomposition of a
finite separable scalar extension into its embeddings, and no
proper nonempty subset is Frobenius-stable. This binary module
is isomorphic to $D_0$ since the two modules have a common
absolute constituent and nonzero intertwiner after extension.
The intertwining equations are linear over the binary field,
so have a nonzero solution there. This also eliminates possible
extra multiplicity in this case.

## 6. No active simple factor

We must have $k=1$, $R_D$ faithful of rank two and $S=\Sigma_0$,
since the inactive factor already supplies a three.
No involution acts by a transvection. Indeed by
[VisibleSquare, §1](../../HighRank/three/VisibleSquare.md)
it would separate an inverted direct factor of order three
in $R_D$, with the remaining group fixed. This inverted group
is $\Sigma_0$-invariant by commutativity. Its moving part on
$D_0$ is just a binary plane by the transvection bound, since
the inverted order three has opposite nontrivial weights
interchanged. This plane is invariant under $D'$, hence is
$D_0$, impossible by faithfulness of a rank-two 3-group there.
For $s=1$ now apply C, using (C2) in equality.

Thus $s=2$. By [Elementary, §1](../../HighRank/three/Elementary.md)
a maximal abelian normal subgroup $B$ invariant under
$\Omega_1\Sigma_0$ has rank two and equals $[R_D,t]$ for
the involution $t$ inducing simultaneous inversion on it.
Thus it is invariant under $\Sigma_0$. Its order-three layer
carries the two independent signs. The whole $\Sigma_0$
commutes with them and acts faithfully there. Indeed the
kernel contains no involution by the sign action. As the
centralizer of the two diagonal signs on a ternary plane is
just the signs, $\Sigma_0=C_2^2$.

On $\Omega_1 B$ the individual weights occurring on $D_0$
span the dual and form one orbit under $R_D,\Sigma_0$ and
Frobenius by irreducibility. At least one weight has both
coordinates nonzero. Otherwise the odd group $R_D$ permutes
the two weight axes trivially, while signs and Frobenius
also preserve both, a contradiction. Thus there is a weight
orbit of length four under $\Sigma_0$, giving cost at least
three on the whole group. Every line costs at least two as
shown above, so C §2 applies.

There can now be no orbit of length at most two. On such an
orbit the nonzero fixed space of the signs is normalized by
a three in $\Omega_1 B$ on which the weights agree. Include
the opposite orbit to descend over the binary field.
Together with the inactive simple factor this controls a
nonzero subspace of $Z$, contrary to escape. Hence all
orbits have length four. The module for $\Sigma_0$ is free
as in [RegularSigns, §2](../../HighRank/three/RegularSigns.md).
Explicitly each orbit after extension is free by transport
of a basis, and a binary basis modulo the differences lifts
to generators by nonzero coinvariants of any nonzero 2-group
module. Comparing dimensions gives freeness before extension.
Two or more copies give cost at least four on every line and
six on the whole group, impossible by C. This leaves precisely
the second alternative.

All orbit bounds refer to the finite scalar extensions of
[the transfer ledger](Checks.md), with the absolute constituents
and their subgroups obtained by bounded composition series
and subspace lists. Counting odd classes by trace requires
only finite-field linear independence, without a character
lifting assumption.

