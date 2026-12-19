# Large odd classical sections in a fixed group

## 1. Scope and comparisons

Use $J(V)$ for the simple quotient of the special linear,
special unitary, symplectic or derived orthogonal group on
a natural space $V$ of dimension $d$ over an odd parameter
$q=p^f$. The matrix field in the unitary case has order
$q^2$. Use $\ell\ge4096$. We consider $J=J(V)$ with
$d\ge\ell$. For simple sections to be tested assume the
following witnesses as in [Fixed F8](../transfer/Fixed.md).
Each is alternating, has an indexed Lie model or has order
at most $B$ with
$$
                          B\le 2^{\lfloor\ell/8\rfloor}.       \tag{1}
$$
An alternative using direct tests on the residual list
is given in §5. No maximality of $|J|$ among simple
quotients is assumed.

Let $S$ be a nonabelian simple group with such a witness,
and let $\alpha$ be an automorphism of order dividing two.
We claim the following.

* $J$ is no section of $\operatorname{Out}(S)$.
* If $J$ is a composition factor of $C_S(\alpha)$,
  then $S$ is an odd classical group in characteristic
  $p$, in natural dimension at least $d$. The occurrence
  is a natural block of [TypeAFactors §3](../outer/TypeAFactors.md),
  with simple group $J$ of exactly the given dimension,
  type and field parameter. For the identity action take
  the whole simple group.

The second assertion alone is needed for §§3–4. The
first, an independent section test, uses the full witnesses.

Here are details of the comparisons. The natural space
contains at least $(d-2)/2$ hyperbolic pairs in the formed
cases. On the positive members of such a basis we may act
by determinant-one linear operations with inverse adjoint on
the partners. For the orthogonal group these are elementary
operations in [B5 Orthogonal §1](../../B5/Orthogonal.md).
On a linear space just use ordinary coordinates. Thus
$$
   |J|\ge 2^{d^2/16},\qquad
   r_p(J)\ge d^2/32,\qquad r_2(J)\ge (d-2)/2-2.             \tag{2}
$$
For the first estimate count upper unitriangular matrices,
using $(d-2)(d-4)/8\ge d^2/16$. For the second take an
arbitrary rectangular block on two disjoint sets of
$\lfloor(d-2)/4\rfloor$ coordinates with prime field entries.
For the third use the even changes of sign on positive
coordinates and their partners, losing at most the whole
constant vector on scalar projection.

A group of order at most $2^j$ has a generating list of
length at most $j$ by subgroup growth. Its automorphism
group therefore has order at most $2^{j^2}$. This deals
with the bounded rows by (1) and (2), including any uses
of their fixed groups. For all the other rows the outer
group is solvable by the references in
[LargeAlternating §3](LargeAlternating.md) and the letter
automorphisms in [B5 Alternating §1](../../B5/Alternating.md),
with small alternating degrees covered by the absolute
bound $8!$ in place of $B$.

For an alternating $S$ of degree at least eight the only
possible nonabelian factors of a fixed group are alternating,
by the action on transposition pairs and spare letters.
If $J=A_h$, then $h\ge(p-1)d^2/32$ from the $p$-part
of $h!$ and (2). This contradicts $d\ge h/8$ from
the matrix section bound in LargeAlternating §2. Another
bound there is $2e$ on the rank of an elementary abelian
$r$-section of a matrix group in dimension $e$ and
characteristic different from $r$. With (2) this excludes
the exceptional and half rows in dimension at most $248$
and any natural block in dimension below $16$. Use $r=2$
in odd characteristic, $r=p$ in characteristic two.

For larger classical groups the nonsolvable factors in
the fixed group come from the blocks listed in
[TypeAFactors §§2–3](../outer/TypeAFactors.md) in odd
characteristic, and [EvenFactors §§2–4](../outer/EvenFactors.md)
in even characteristic. These results include the simplicity
and order calculations on large blocks. If an odd classical
block of dimension $e\ge16$ in characteristic $p'\ne p$
had simple quotient $J$, then $d^2/32\le2e$ and
$e^2/32\le2d$, using (2) in each direction. The rectangular
block estimate in dimension $e$ is available here since the
first inequality already makes $e$ large. Their product
would give $de\le4096$. The same argument works in even
characteristic: there are at least $(e-2)/2$ hyperbolic
pairs, and the rectangular block gives an elementary
abelian 2-group. In odd orthogonal dimension in even
characteristic use the symplectic quotient. This leaves
only characteristic $p$.

## 2. Equality of natural types

For equality in characteristic $p$, the natural dimension
$e$ of the other block is at least $((d-2)/2-2)/2$
by (2) and the matrix section bound. It is at least 1022.
The center of a Sylow $p$-subgroup has order the field
parameter in each type by TypeAFactors §2. This gives
the same $q$ on both sides, including the unitary case.
The defining-prime exponents over $q$ are
$$
    h(h-1)/2\ \text{in linear and unitary dimension }h,
    \qquad r^2\ \text{in types } B_r,C_r,\qquad
    r(r-1)\ \text{in either type }D_r.
$$
If a linear or unitary block equaled a formed group of
the last three types, then $r\le3h/4$ by the exponents.
Comparing the order divided by the square of its $p$-part
as in TypeAFactors (3) gives $q^{h-1}/(16(h+1))\le4q^r$,
impossible for $h\ge1022$. Here $3^{h/4-1}>64(h+1)$
by direct comparison at the first four integers and
induction by fours. For linear versus unitary groups
of the same dimension use the strict scalar-divisor
comparison of TypeAFactors §5. The product of the odd-index
factors $(q^i+1)/(q^i-1)$ for $3\le i\le h$ is strictly
between $1$ and $1+1/(q-1)$, excluding equality after
the scalar divisors. The product $r(r-1)$ lies strictly
between successive squares for $r>1$, and the two
orthogonal signs at fixed even dimension have distinct
orders by TypeAFactors §2.

For $B_r$ and $C_r$ the orders agree. Compare the number
of conjugates of the center of a Sylow $p$-subgroup.
In the symplectic case the center consists of the
transvections in one line and identity, giving
$(q^{2r}-1)/(q-1)$ conjugates. In the odd orthogonal
case it is the root group on a singular plane. It
determines precisely that plane by the image of $u-1$
for a nonidentity unipotent representative $u$.
These descriptions and the conjugacy on the respective
lines or planes follow from
[Symplectic §1](../balance/Symplectic.md) and
[OrthogonalGeometry §1](../balance/OrthogonalGeometry.md).
The odd orthogonal group has $(q^{2r}-1)/(q-1)$ singular
points and $(q^{2r-2}-1)/(q-1)$ such planes through each
point, by passing to the perpendicular quotient at that
point. For the point count in dimension $2r+1$, take
$Q(x,y,z)=x\cdot y+cz^2$. For $x\ne0$ there are $q^r$
choices of $(y,z)$ with $Q=0$, and for $x=0$ again
$q^r$. Remove the zero vector and divide by $q-1$.
Counting incident points and planes therefore gives
an extra factor $(q^{2r-2}-1)/(q^2-1)>1$ compared with
the symplectic answer. This excludes the last ambiguity.

It follows that every isomorphism on the block is the
natural identification followed by a projective semilinear
map, allowing duality in the linear case, by the automorphism
results cited in §1. The dimensions are beyond the
triality and root-interchange cases. For a block in the
table the ambient dimension is at least the block
dimension, proving the assertions of §1.

## 3. Transport through a centralizer

Let $X$ have odd core 1, all its component simple quotients
having the witnesses of §1. Let $x$ be an involution of
$X$, put $C=C_X(x)$ and $R=O_{2'}(C)$. Suppose a component
$\bar D$ of $C/R$ has simple quotient $J$ as in §1. Let
$D$ be the terminal derived subgroup of its preimage in $C$.
Then $D$ is an **actual component of $C$**, contained in
$E(X)$. It lies in a single $x$-orbit of components of $X$.
More precisely:

* For an interchanged pair it is the diagonal image
  $l\mapsto ll^x$ on the pair. Both components have
  simple quotient $J$.
* For a single component $L$ it is the terminal derived
  preimage in $C_L(x)$ of a large natural special block
  in the table of §1, with simple quotient $J$.

Here and below the special group on a formed block means
the special unitary group, the symplectic group or the
derived orthogonal group as applicable. A central odd
kernel can occur in $D\to\bar D$.

To prove this, first apply
[FixedAction §§7–8](../outer/FixedAction.md) to the
perfect $D$ mapping onto the component $\bar D$.
It gives $D\le E(X)$ for any $X$ with trivial odd core.
Put $P=E(X)$. The subgroup
$D$ is subnormal in $C_P(x)$ by lifting and intersecting
a subnormal chain. On a nontrivial simple coordinate
of an $x$-fixed component $L$, the image of $C_L(x)$
in $S=L/Z(L)$ contains $C_S(x)'$ and is normal in
$C_S(x)$, by the central displacement homomorphism.
The image of $D$ is perfect, lies inside this subgroup
and is subnormal there. Indeed project the whole chain
for $C_P(x)$, whose image lies between that subgroup
and $C_S(x)$. On a pair use the diagonal instead, which
projects onto $S$. Thus $J$ must be a composition factor
of the indicated fixed group, or $S$ on a pair.
There is a nontrivial simple coordinate since $P/Z(P)$
is a direct product and $D$ is perfect and nontrivial.

By §§1–2 the resulting coordinate is odd classical. On a
single component the fixed group has a product of commuting
special blocks with solvable quotient, as in TypeAFactors
§3. A perfect subnormal subgroup with $J$ as its only
nonabelian factor is exactly the image of one such special
block. Here are details handling the other blocks. The
perfect subgroup lies in the product, so projection
modulo its center to a simple block is trivial or onto
by subnormality. In a smaller block a nontrivial image
would still have $J$ as a section, excluded by the rank
test or by the different simple factor of a quasisimple
block. If projection is onto a simple block, the special
block lies in the subgroup by descending the subnormal
chain and commuting with that block at each step. Indeed
a subgroup projecting onto the simple quotient fills
a perfect block after commutation, even in the presence
of scalar identifications. Thus only one such block can
occur in this coordinate. Remaining central contributions
are killed by perfectness. On a pair the projection is
onto $S$ by simplicity.

This also proves uniqueness of the supporting orbit. For
the orbit just found, start in $C_P(x)$ with the fixed
subgroup on that orbit. It is normal there and projects
onto at least the full special block just identified.
Descending a subnormal chain to $D$, intersection with
that subgroup still projects onto at least that block,
by taking commutators with $D$ and using perfectness of
its projected image. Thus $D$ has a normal subgroup with
nonsolvable image supported entirely on the given orbit.
It must be $D$ itself, since the quotient has only solvable
composition factors and is perfect.

On a single component the resulting preimage of the
special block has central kernel over its projective
image, so its terminal derived subgroup is quasisimple.
To see the assertion about centers, an element projecting
to a block scalar commutes with the perfect lift modulo
a central subgroup. Its displacement on that lift is a
homomorphism to the central subgroup, hence trivial.
The subgroup $D$ is exactly the terminal derived lift,
since it is perfect and maps onto the same block with
central kernel. On a pair the fixed subgroup maps onto
the projective diagonal with central kernel, and its
terminal derived group is the diagonal image by the same
argument. This proves both alternatives. Distinct given
components of $C/R$ give distinct components of $C$,
so they commute. If using the same simple coordinate they
must then use distinct natural blocks there.

## 4. Subspaces and actual elements

We give the coordinate consequences needed in
[ClassicalFrames](ClassicalFrames.md). Start with a
quasisimple component on a large odd classical space.
Its center in an odd-core-free group is a 2-group.
If an involution normalizes it, the fixed group on
the simple quotient contains a special block of dimension
at least half the natural dimension by the table in
TypeAFactors §3. The preimage of each large special block
supplies a component in the actual fixed group. Indeed
its perfect image lifts across the central displacement,
and the block is subnormal by the table, allowing an
interchange of two equal eigenspaces. Take the terminal
derived group as in §3. Subnormality passes to the
ambient centralizer by intersection with the subnormal
chain of the original component. For a swapped pair use
the diagonal on the whole simple group, since the product
of the two components is subnormal, and its fixed subgroup
has terminal derived group the diagonal.

An orthogonal decomposition into nondegenerate subspaces
of a natural block, or a direct sum with chosen complements
in the unformed case, gives disjoint subspaces in the
ambient space. Here and in this paragraph the dimensions
of each such summand in the ambient representation are
its original dimension or twice that dimension, with
one common choice for the whole block. The special
operations on a summand act only there. The sign $-I$
on a summand, when it belongs to this group, becomes
the sign on the corresponding ambient summand. For
precision these assertions refer to the actual natural
matrix operations before scalar projection. They follow
in every row as follows.

* A usual eigenspace or subfield uses the same coordinates,
  with scalar extension in the latter case. For a polarity
  or descended form the underlying subspaces still give
  the indicated direct sum. Nondegeneracy in the ambient
  formed space follows by the same Gram matrix, or its
  scalar multiple in the unitary descent.
* In a dual pair take the subspace and its corresponding
  dual summand on the partner, acting by the inverse
  adjoint on the latter. This doubles the dimension.
* For a quadratic scalar algebra acting on the space,
  restrict scalars, again doubling dimensions. In the
  formed case the trace pairing of
  [FixedGeneration §4](../outer/FixedGeneration.md)
  is nondegenerate on every nonsingular summand since
  the trace pairing on scalars is nondegenerate.

In a paired orbit of components do this in each coordinate.
The isomorphisms in §2 preserve decompositions, taking the
dual direct sum when a duality occurs.

There is a convenient way to remove all scalar and central
ambiguities from **transport** of these operations. If
$B$ is one such component of a fixed group, its projection
to its projective simple block has central kernel of order
prime to $p$. This follows from the ambient central 2-group
and the scalar groups of the odd-characteristic special
groups. Every $p$-element in the projective block has a
unique $p$-element lift. Indeed a Sylow $p$-subgroup in
the preimage of its cyclic subgroup is normal by centrality
of the kernel.
This applies also to the ordinary special matrix group
over the projective block. Thus a word in specified lifted
$p$-elements acts by precisely the corresponding word in
the natural matrix representatives, up to scalar projection
on the *whole* ambient space. On a proper summand there is
no freedom to insert a scalar acting just on that summand.

In a comparison (3) of [AlternatingLift](AlternatingLift.md),
the two components over the same label need not have the
same odd center. Their common odd-core quotient, however,
is quasisimple with the same simple quotient. A word in
the unique $p$-lifts has matching images in that quotient.
If the word gives an involution on each side, all lifts
of that image are conjugate through the respective odd
kernels. In the fixed group the kernel centralizes its
component, so the involution in the component is unchanged
by this correction. This also applies to commuting sets
of such involutions after simultaneous Sylow lifting.

## 5. Inputs and bounds

For transport through an extra simple type it suffices
that no fixed group of an automorphism of order dividing
two, including the identity, has the composition factor
$J(V)$ with $d\ge\ell$. Hypothesis (1)
is sufficient, and can be replaced by this test if the
residual models are supplied differently. No unknown order
bound on the group $G$ occurs. All ranks here are natural
dimensions or ranks of elementary abelian groups in finite
tables. The automorphism, fixed-group and subnormal chain
tests use the bounds of LargeAlternating, TypeAFactors and
EvenFactors. Power and order estimates in (1) and (2) use
only integer powers with the indicated constant divisors.
