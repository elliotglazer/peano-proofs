# The nine-letter test in classical groups

## 1. A normal subgroup and two degree bounds

Let $J$ be a nonabelian simple group with automorphism $\tau$ of
order two and $A\cong A_9$ normal in $F=C_J(\tau)$ as in
[Theorem N9](Nine.md). In particular $A$ is fixed pointwise
by $\tau$.

**Theorem NC.** No alternating or classical simple group has
these properties and the interchange in Theorem N9. For
classical groups even the interchange assumption is superfluous.

By N9 the projection of $A$ into $F/O(F)$ is the pure alternating
group, and the preimage of that group is $A\times O(F)$.
Consequently
$$
 F^{(\infty)}=A,\qquad |F|_2\le2^8,\qquad |O_2(F)|\le2 .         \tag{1}
$$
Indeed the quotient by the product is abelian and $O(F)$ is
solvable by [I](../../OddOrder/11-conclusion.tex). The normal
$2$-subgroup injects into the central line or is trivial, by
the quotient alternatives of N9. In particular **every perfect
subgroup of $F$ is contained in $A$**. For odd primes $p$,
$$
                     |A|_p\le p^4
$$
since $|A|=2^6 3^4\cdot5\cdot7$.

We need the following elementary restriction on projective
representations of $A_9$ over finite fields of characteristic
$p$. If a nontrivial projective representation has dimension
$n$, then
$$
                   n\ge7\ (p\ne2),\qquad n\ge6\ (p=2).         \tag{2}
$$
The representation is faithful by simplicity. We may extend
the field to split the small commuting subgroups used here.
Projective equalities between the original matrices are unchanged
since the proportionality scalar can be read at a nonzero entry.

For odd characteristic use the regular binary translations $V$
on eight letters, fixing the ninth. The linear group on these
eight binary vectors normalizes $V$ inside $A_9$. Its elementary
generators interchange two pairs on those letters, so it is
even, and it acts transitively on the seven nonzero vectors
and on the seven nonzero binary linear functionals. Lifts of
translations have scalar squares. Their pairwise commutators
are central, of order dividing two, and give an invariant
alternating binary pairing on $V$. It vanishes. A nonzero
such pairing in dimension three has a nonzero proper radical,
contradicting transitivity. Scale lifts of three generators
to square one. They commute and give a simultaneous eigenspace
decomposition indexed by binary linear functionals on $V$.
Let $h$ be the number of occurring labels. Then $2\le h\le8$
by projective faithfulness. The normalizer permutes the
occurring labels by affine maps with the prescribed dual
linear parts. Indeed conjugating the chosen lifts of $V$ may
change their signs by a character. Thus among the unordered
pairs of distinct occurring labels, differences occur equally
often for all seven nonzero functionals. Hence
$7\mid h(h-1)/2$, forcing $h\ge7$.

For characteristic two lift the image to its full preimage in
the general linear group over the original finite field and
take the terminal derived subgroup. It still maps onto $A_9$
and its kernel is central and odd. By
[Covers §2](Covers.md), it is $A_9$ itself. Now take three
independent disjoint three-cycles. After adjoining cube roots
of unity, their simultaneous weights have three ternary
coordinates. Their normalizer permutes the coordinates up to
sign and can invert any two independently. In fact any
permutation of the three blocks can be made even by a reversal
within one block. A nonzero weight with one nonzero coordinate
therefore has orbit size at least six. With two nonzero
coordinates the orbit size is at least twelve. With three it
is eight, since an odd block permutation with one reversal
changes the product of the three entries and even numbers of
reversals give all sign patterns of a fixed product.
Faithfulness gives a nonzero weight, proving (2).

## 2. Alternating sections and the matrix tests

For $J=A_b$ we have $b\ge9$ by order and every automorphism is
a letter permutation by [the alternating argument](../../B5/Alternating.md#1-elementary-facts-used-in-recognition).
Suppose the inducing permutation is a product of $a$ disjoint
transpositions. For $a\ge3$ the normal group of even pair
flips in $F$ has order $2^{a-1}$, violating (1). For $a=2$
the regular four on the moved letters is normal in $F$, again
impossible. For $a=1$ the centralizer is $S_{b-2}$, the action
on the spare letters determining the parity correction on the
first pair. Its perfect residual is $A_{b-2}$, so $b=11$.
In these coordinates $A$ is the natural $A_9$ on spare letters.
A double in $A$ has the natural permutation type, since all
automorphisms of $A_9$ are induced by letters. Its product with
$\tau$ has three transpositions, contrary to the required
conjugacy in $\operatorname{Aut}(J)$.

For the remaining proof use the matrix identifications and
automorphism arguments of [Linear §1](../balance/Linear.md),
[Unitary §§1–3](../balance/Unitary.md),
[Symplectic §§1,5](../balance/Symplectic.md) and
[Orthogonal geometry](../balance/OrthogonalGeometry.md).
These are elementary results on the indexed models.
The linear groups allow semilinear conjugation with a possible
inverse transpose. In the other cases we have semilinear
similitudes. For the symplectic groups a root-length interchange
in dimension four does not matter, since (2) excludes the
ambient dimension already. In split orthogonal dimension eight,
conjugate $\tau$ in $\operatorname{Aut}(J)$ to preserve the
point family. Indeed its permutation of the three families
has a fixed family. If the automorphism action is transitive
move this to the point family. Otherwise the point family
is fixed already since the image contains the transposition
of the two other families. The geometry theorem then gives
a semilinear similitude. These steps impose no restriction on
the original $\tau$.

Here are the matrix obstructions used below. The dimension in
each is that of the indicated block over its own field $k$ of
size $q$, which can be a subfield or a quadratic extension of
the original field. In a unitary block we use parameter $q$
and vectors over the field of size $q^2$.

* In odd characteristic, a fixed special linear, symplectic,
  unitary, or derived orthogonal group on a block of dimension
  at least seven gives a perfect subgroup with $p$-part at
  least $q^5$, violating (1). For the special linear group
  use an embedded $\operatorname{SL}_4(q)$ with upper
  unitriangular group of order $q^6$. In the symplectic group
  the dimension is at least eight, so use this same group
  on four singular coordinates with inverse transpose on the
  partners. In the unitary group use three hyperbolic pairs
  and $\operatorname{SL}_3(q^2)$ with conjugate inverse
  transpose on the partners. These special linear groups are
  perfect by elementary commutation using a third coordinate.
  Hyperbolic pairs exist as asserted by the usual splitting
  into pairs, using norm surjectivity for an isotropic vector
  in a unitary plane. In an orthogonal space of dimension
  $n\ge7$ the index is at least three by diagonalization and
  isotropy in dimension three. Its derived isometry group is
  perfect by [the elementary calculation](../../B5/Orthogonal.md#1-the-elementary-calculation-on-a-quadratic-space).
  It contains the group $R_e$ of order $q^{n-2}$ for a
  singular vector $e$ described in
  [Orthogonal geometry §1](../balance/OrthogonalGeometry.md).
  All these groups have determinant one, and their projective
  images retain the indicated $p$-subgroups.
* In characteristic two, a fixed special linear, symplectic
  or unitary group of dimension at least six has $2$-part
  greater than $2^8$. For the linear group use upper
  unitriangular matrices, for the symplectic group the
  $q^{3^2}$ subgroup on three pairs of
  [Symplectic §1](../balance/Symplectic.md).
  For the unitary group on three hyperbolic pairs use the
  matrices adding a hermitian three by three block from
  one singular summand to the other, of order $q^9$.
  The isometry equation for the upper-right block is
  $X+\bar X^{\mathsf T}=0$, giving three base-field
  diagonal entries and three arbitrary quadratic-extension
  entries. In a fixed orthogonal space in characteristic
  two we will only use dimension $n\ge8$. In the derived
  isometry group take $R_e$ and, in the residual space
  after removing its hyperbolic pair, the operators for
  a second singular vector with parameters perpendicular
  to the first pair. The latter normalize $R_e$ and
  intersect it trivially by evaluation on a partner of
  $e$. Both sets of operators belong to the original
  derived group by [Orthogonal geometry §1](../balance/OrthogonalGeometry.md).
  Their product has order $q^{2n-6}$. This too contradicts
  (1). All the unipotent groups used here inject under
  central projection.

For fixed subgroups on a pair of dual blocks we will also use
the special linear obstruction on the first block, with its
prescribed dual action on the second. For isometries in an
orthogonal ambient space, products of commutators lie in the
derived isometry group, so the perfect groups above and the
derived groups of fixed orthogonal subspaces do lie in the
indexed simple projection. We spell out where the block
dimension comes from. A homomorphism of $A$ into a product of
projective linear groups with solvable kernel must be faithful
on at least one coordinate by simplicity and perfectness.
Kernels acting by scalars on successive quotients of a flag
are solvable by triangular matrices. If blocks can be
interchanged by projective centralization, $A$ itself
preserves them by perfectness.

## 3. Field and duality automorphisms

First let $\tau$ be represented by a semilinear map $P$ with
nontrivial field part $\sigma$ and without inverse transpose.
This includes unitary groups in their semilinear model.
Then $\sigma$ has order two and $P^2$ is a scalar fixed by
$\sigma$. Scale by a norm preimage to make $P^2=1$.
There is a basis of fixed vectors since $v+Pv$ and
$a v+a^\sigma Pv$ are fixed and span $v$ for $a\ne a^\sigma$.
Thus in this basis $\tau$ is entrywise $\sigma$.

In the linear case the special linear group over the fixed
field is fixed. In the symplectic and orthogonal cases the
form is proportional to one over the fixed field, by comparing
the coefficients to a nonzero coefficient after applying
$\sigma$. For the quadratic form include both diagonal and
mixed coefficients, obtained by testing basis vectors and
their sums. Thus the fixed subfield isometries of the indicated
kinds in §2 give the contradiction, using (2) on the original
space, whose dimension is unchanged.

In the unitary case $\sigma$ is the unitary field involution.
The hermitian matrix in this basis is proportional to one over
the fixed field, by the similitude equation as above. That
matrix $M$ satisfies $M^{\mathsf T}=cM$, and $c^2=1$. Hence
we obtain a nondegenerate symmetric or alternating bilinear
form over the fixed field. Its determinant-one isometries
over that field belong to the fixed unitary group. Any
projectivity in $F$ has a representative over the fixed field
by normalizing one nonzero entry, and acts by a similitude of
this bilinear form.

In the remaining duality case for a linear group write the
automorphism as
$$
       X\longmapsto M^{-1}(X^\sigma)^{-\mathsf T}M .
$$
Here $\sigma$ has order at most two. Squaring the formula
gives $(M^\sigma)^{\mathsf T}=cM$ for a scalar with
$c^\sigma c=1$, since projective semilinear conjugation is
faithful modulo scalars. For nontrivial $\sigma$ scale $M$
to be hermitian, using that the map $a\mapsto a/a^\sigma$
has image the norm-one group by cyclicity. The fixed special
unitary group contradicts §2. For $\sigma=1$ we again obtain
a symmetric or alternating form with determinant-one
isometries fixed and $F$ acting by projective similitudes.

For alternating forms in either characteristic and symmetric
forms in odd characteristic the obstruction in §2 applies
directly with the dimension from (2). For a nonalternating
symmetric bilinear form $B$ in characteristic two, write
$B(v,v)=\ell(v)^2$ with $\ell$ linear and nonzero, using
bijectivity of squaring. Put $W=\ker\ell$,
$R=W\cap W^\perp$. Then $W$ is an invariant hyperplane,
$\dim R\le1$, and $W/R$ is nondegenerate alternating.
On that quotient $A$ acts faithfully projectively, since
the remaining flag factors have dimension at most one
and the projective kernel is solvable. Thus
$\dim(W/R)\ge6$ by (2). A complement to $R$ in $W$ has
nondegenerate alternating restriction, so its symplectic
group extended by the identity on its orthogonal complement
is fixed. This gives the characteristic-two contradiction
in §2.

## 4. Linear representatives in odd characteristic

Write $P^2=dI$ for the matrix inducing $\tau$. If $d$ is a
square, $P$ has two nonzero eigenspaces over the original
field. Otherwise the space becomes a vector space over
$E=k[\alpha]$, $\alpha^2=d$, by letting $\alpha$ act as
$P$. A linear transformation commuting projectively with $P$
takes $P$ to $P$ or $-P$. Thus $A$ preserves both eigenspaces
in the first case and acts $E$-linearly in the second.
It has a faithful projective action on at least one eigenspace
or on the $E$-space, respectively. Kernels of projectivization
on the blocks consist of block scalars. Therefore a relevant
block has dimension at least seven by (2).

For the ambient linear group the fixed subgroups contain the
special linear groups on the blocks, including over $E$ by
restriction of scalars. The latter assertion follows also by
using elementary unipotents, whose determinants over $k$ are
one.

For a unitary ambient group normalize $P$ to be an isometry.
Then $d$ has norm one and is a square in the full quadratic
field, since the norm-one group is generated by a power with
even exponent. For $a^2=d$, the norm of $a$ is either one or
minus one. In the first case the two eigenspaces are
perpendicular nondegenerate unitary blocks. In the second they
are totally isotropic dual blocks. This follows at once by
testing the isometry equation on eigenvectors. In the latter
case the special linear group on one, with the conjugate
dual action on the other, is fixed. These are precisely
obstructions of §2.

For symplectic and orthogonal groups let $B$ be the bilinear
form, using the polar form in the orthogonal case. If $P$ has
multiplier $c$, we have $P^*=\epsilon P$ with
$\epsilon=c/d=\pm1$. In the split case the eigenspaces are
perpendicular nondegenerate blocks for $\epsilon=1$ and
totally isotropic dual blocks for $\epsilon=-1$. Apply the
corresponding fixed isometry or special linear obstruction.

For the nonsquare case put $\alpha^\eta=\epsilon\alpha$ for
the $k$-automorphism $\eta$ of $E$. On the $E$-space define
$$
       B_E(v,w)=B(v,w)+\alpha^{-1} B(Pv,w).
$$
It is linear in the first variable and $\eta$-linear in the
second by $P^2=d$ and the adjoint equation. It is nondegenerate
because its constant term is $B$. If $\eta=1$ it is symmetric
or alternating with the original sign, using odd characteristic.
Otherwise it is hermitian or skew hermitian, and scaling by
$\alpha$ in the latter case gives a hermitian form.
The $E$-linear isometries preserve $B$ and commute with $P$.
The relevant perfect groups in §2 are therefore fixed in
the original projection, giving the same contradiction.

## 5. Linear representatives in characteristic two

Scale $P$ to be $1+N$, with $N^2=0$, $N\ne0$. In the isometry
cases it is an isometry, since after scaling its multiplier
squares to one. Projective commutation with this matrix is
actual commutation by its unique eigenvalue. Put
$R=\operatorname{im}N$, $W=\ker N$, $r=\dim R$.
Then $0<R\le W<M$ in the natural space $M$. In the
isometry cases $N$ is self-adjoint and $W=R^\perp$.

In the linear group all block upper unitriangular matrices
on this flag belong to the special linear group and centralize
$P$. They are normal in the centralizer and have order at
least four, since $n\ge6$ and either the top-right block
has dimension $r^2\ge4$ or $r=1$ and the middle block is
nonempty. They project faithfully, violating (1).

For the symplectic or unitary case take the kernel acting
trivially on the successive factors of this flag inside
the isometry group. This is a normal unipotent group in
the centralizer, centralizing $P$ because $N$ maps $M/W$
into $R$. Its elements have determinant one. For $r\ge2$
it contains all upper-right symmetric or hermitian blocks
from a dual totally isotropic summand to $R$, respectively.
These give orders $q^{r(r+1)/2}$ and $q^{r^2}$. If $r=1$
take a hyperbolic pair $e,f$ for $R$ and its partner.
For every vector $v$ of the perpendicular complement, fix
$e$, send $f$ to $f+v+ce$, and add a multiple of $e$ to
each complement vector to keep it perpendicular to the
new $f$. The coefficient is determined linearly by pairing
with the new $f$. Choose $c$ to keep the norm of $f$,
automatic for the alternating form and possible by trace
surjectivity for the hermitian form. This gives distinct
members for all $v$, hence again a group larger than two.
This contradicts (1).

For the orthogonal case $n\ge8$. Use
[Orthogonal §3](../balance/Orthogonal.md) and put
$D=\{v\in R:Q(v)=0\}$. Here $D$ has codimension at most
one in $R$ since $\sqrt Q$ is linear there. If $D\ne0$,
the group generated by the transformations $t_e(z)$ of
[Orthogonal geometry §1](../balance/OrthogonalGeometry.md)
for $0\ne e\in D$, $z\in W$ is a normal $2$-subgroup of
$F$. Indeed the parameters are fixed by $P$, are
preserved as sets by its centralizer, and the transformations
act trivially on all successive factors for
$0<D<D^\perp<M$ with repetitions deleted. For just one
$e$ this group has at least $q^{n-r-1}$ elements since
the parameter kernel is $k e$. As $r\le n/2$ this exceeds
two. Finally if $D=0$, $P$ is a symmetry on a nonsingular
line $kz$. The action of $F$ on $z^\perp/kz$ contains the
full symplectic group. To recall the argument, each nonzero
vector of this quotient has a singular representative $e$,
and $t_e(a z)$ induces a transvection in this direction
with parameter $a^2 Q(z)$. These lie in the derived
isometry group and centralize $P$. The parameters are all
available and these transvections generate by
[Symplectic §2](../balance/Symplectic.md). This gives
a quotient of $2$-part at least $q^9$, contradicting
(1). The proof of NC is complete.

## 6. Scope

This argument uses the automorphism descriptions cited in §2
but no table of conjugacy classes in classical groups. It allows
a nontrivial odd normal subgroup in the involution centralizer
throughout. All auxiliary vector spaces have dimensions bounded
by the input dimension, over its field, a subfield, or a
quadratic extension, apart from the small splitting calculations
in §1, which use at most a quadratic extension as well.
The fixed flags and scalar orbits use the finite linear and
field operations of [I.3](../../OddOrder/03-characters.tex).
Hence the same arithmetic bounds as in the cited geometry
arguments suffice.
