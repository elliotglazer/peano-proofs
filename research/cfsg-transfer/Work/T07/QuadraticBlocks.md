# A quadratic block of codimension four at a small maximum

## B1. Hypotheses and conclusion

Use [FirstSign A1–A2](FirstSign.md) with a maximum odd
quadratic label $S$ of dimension $13\le d\le16$, parameter
$q=p^f$. Take $x$ the lifted basic sign on a split four-space,
specified by either one of its determinant rulings. In
$X_t$ the other space gives a component over $R$ of dimension
$h=d-4$. Pass through $H_t\cap H_x$ to $X_x$ at the image
of $t$. The identification here is of the two actual
centralizers modulo their odd cores. The same component
there has a quasisimple canonical lift, with one of these
representations in $X_x$.

* A full diagonal on a pair of components over $R$.
* An ordinary quadratic block in dimension $h$ through
  $d$, at the same parameter $q$.
* For $h=9$ or 10, field descent in quadratic dimension
  $h$ from parameter $q^2$.
* For $h=9$ and $q$ a square, the quadratic representation
  on dimension $18$ over $\sqrt q$ obtained by restriction
  of scalars and trace.

All coordinate changes on the common fixed label are
semilinear similitudes. In particular there is no assertion
that only ordinary inclusions are possible. We prove the
list for these **actual intersections**. The two exceptional
inner centralizers of B4 below would not both be excluded
from a test of an abstract fixed label alone.

## B2. The numerical and natural tests

On a singleton support let $J$ denote its simple coordinate
and $v$ the induced action of $t$. Then $|J|\le m=|S|$ and
$R$ is the label of a component of $C_J(v)/O(C_J(v))$
by [LocalTransfer (3)](../../HighRank/outer/LocalTransfer.md).
The classical and alternating tests of
[T14 Blocks §§1–4](../T14/Blocks.md) apply from $h=9$.
For literals use the valuation bounds of
[T06 N1](../T06/Numerical.md). The minimum defining
valuation is $16f$. At $q=3$ and $h=9,10$ use in addition
the factor 41 and the order exclusion of 25 by
[T06 ShortOrthogonal R1](../T06/ShortOrthogonal.md).

For a natural host the table of
[TypeAFactors §3](../../HighRank/outer/TypeAFactors.md)
gives ordinary inclusion, a polarity on an A space, field
descent on unchanged dimension, or trace on double dimension.
An ordinary dimension above $d$ exceeds $m$ as in
[EndpointBlocks M6](EndpointBlocks.md). For a polarity
at $h=9$ use the A order lower bound
$q^{80}/(2(q+1))$ by retaining the actual scalar divisor
at most $q+1$. This exceeds $q^{78}/2>m$. At $h=10,11,12$
the bound $q^{h^2-1}/(2h)$ exceeds
$2q^{(h+4)(h+3)/2}$. Field descent at $h\ge11$ would
give more than $q^{h(h-1)}/8$, also too large. For
trace at $h\ge10$ the bound is $q^{h(2h-1)/2}/8$,
again too large since $q\ge9$. This leaves the natural
possibilities stated. Subnormality and perfectness give
the actual fixed lift as in Normalizer §2. The paired
case follows directly from LocalTransfer (5).


## B3. Plane subgroups recognized from Sylow centers

We record a useful intrinsic observation. In a simple
odd orthogonal group $R$ of dimension at least seven
the centers of Sylow $p$-subgroups are the long root
groups on singular two-spaces, by
[OrthogonalGeometry §1](../../HighRank/balance/OrthogonalGeometry.md)
and the Sylow calculation in TypeAFactors §2. They are
parametrized before scalar projection by
$$
 I+\lambda\big(u B(v,-)-v B(u,-)\big),\qquad
                  \lambda\in\mathbf F_q,
$$
where $u,v$ are a basis of such a plane and $B$ is
the polar form. In the triangular upper group the
highest-root group is the center by the same root
raising argument as in LowInner I2 or Fixed D4.
This applies at rank three in odd dimension and rank
four in even dimension. The nonsplit even group uses
the two end directions exchanged. In particular these
descriptions apply also in dimension eight with no
restriction on an automorphism there.

Two such groups which generate a group that is not
a $p$-group must have a nonsingular pairing between
their two planes. Indeed if its rank is less than
two, let $V$ be the sum of the planes. On $V$ modulo
its radical both operations are trivial since each
plane has image dimension at most one and the
displayed alternating expression vanishes. They are
trivial on the radical and on the quotient by $V$.
The generated triangular group is then a $p$-group.
When the pairing is nonsingular the two planes are
complementary in a split four-space. The displayed
matrices on dual bases are the two opposite rank-one
additive groups of one determinant ruling there,
and they generate the special linear plane on that
ruling. Indeed in the two by two block form their
off-diagonal matrices are arbitrary skew matrices
of size two. Changing the basis of one plane by
the invertible skew matrix displays the opposite
elementary operations on two parallel copies. Their
center negates the four-space.

Conversely the two rulings on a split four-space
are both generated this way by planes on the
respective families. This follows from the determinant
matrix description of [FourAxes §3](../../HighRank/outer/FourAxes.md).
In particular every automorphism of $R$ takes the
central sign of a ruling to another such sign. In a
central cover with 2-kernel, the unique lift generated
by the $p$-elements gives the exact assertion about
these signs by FourAxes §1. This proves the needed
assertion even for triality in dimension eight, where
a choice of support on a particular eight-space cannot
in general be required to be equivariant.

## B4. Possible exceptional systems

Use the factor five of $R$ to exclude the odd half.
The defining characteristic is forced by
[TwoStep R6](TwoStep.md), since the abelian index in
the two-space radical is at least $q^{h-4}$.
At the boundary $q=3,h=9$ this is $3^5$. The only
Weyl order in that test with 3-valuation five is
that of $E_8$. An $E_8$ over any other characteristic
has order above $2^{240}>m$ in this case, by its
opposite cell. Here one can also exclude all even
Lie indices first by the proper eight-space mark
of [T06 N3](../T06/Numerical.md). The same mark at
three, or a proper split four-space at larger
parameters, gives a quasisimple fixed lift by
[MarkedAction §§4–5](../../HighRank/outer/MarkedAction.md).

The $G_2$ row fails by sectional 2-rank. At triality
the nontrivial inner cases have only rank-one pieces
by LowInner I1 and the whole and half-field cases
have count twelve by [Diagram G3](Diagram.md).
By the Sylow centers every contributing connected
piece above rank one has the same parameter as $R$.
The required positive counts are $16,20,25,30$ at
$h=9,10,11,12$ respectively. Use the ordinary table
of [Fixed D3–D4](Fixed.md), the two $F_4$ systems
of [LowInner I2](LowInner.md) and the algebraic
diagram systems of [Diagram G1–G3](Diagram.md).
A count 30 in $E_7(q)$ is too large in total order,
since the opposite cell already gives $q^{126}/2$
after central projection, exceeding $2q^{120}$.
A count 16 from the $C_4$ system in a diagram case
is impossible since the index $[8]_q$ in G1 differs
from $(1+q^2+q^4)[8]_q$ on an odd nine-space, by
[NaturalSections §2](../../HighRank/lifting/NaturalSections.md).
Thus just two cases remain, both inner-diagonal in
the original parameter.

| $h$ | Host $J$ | System of the component |
| ---: | --- | --- |
| 9 | $F_4(q)$ | $B_4$ |
| 10 | $E_6(q)$ or twisted $E_6(q)$ | $D_5$ |

Let $D$ be the group generated by the rational root
groups of the displayed piece in $J$. It is perfect
and simple modulo center by the cited calculations.
It is the canonical lift in $C_J(v)$, since the
remaining factors over the root group product are
soluble and $D$ is subnormal there. No condition on its odd center is required.


## B5. An involution that distinguishes the two rulings

In the aligned frame take $\alpha=e_1-e_2,\beta=e_1+e_2$
in the usual long-root coordinates of the indicated
piece. These roots are fixed by the rational permutation,
including the possible interchange at the ends of $D_5$
which changes only $e_5$. Their two rank-one groups
are generated by opposite centers of Sylow $p$-subgroups
of $D/Z(D)$. Indeed the upper center is the highest-root
group and the relative Weyl group is transitive on these
long directions in $B_4$. In split $D_5$ this is true
of all roots. With the end swap the signed permutations
of the first four coordinates are available, correcting
an odd sign change on the fifth, and suffice for these
directions. The rank-one group is $\mathrm{SL}_2(q)$
since its central sign has nontrivial action on another
root group of the piece, for example at $e_2-e_3$.
The two groups commute by the absence of a root sum
or difference.

Their central signs have product
$$
                 z=h_\alpha(-1)h_\beta(-1).
$$
Its cocharacter at $-1$ is $2e_1$, so it centralizes
the entire piece but acts **nontrivially** on $J$.
In $F_4$ this is immediate on the half-sign directions.
In $E_6$ use the diagram of Fixed D3. The omitted node
for $D_5$ meets one fork end, which we may take as
the fifth simple direction in the list
$e_j-e_{j+1}$ and $e_4+e_5$. The coordinates of
$2e_1$ in the simple coroots are $(2,2,2,1,1)$.
Thus the omitted root pairs to minus one. The element
is noncentral before passage to the simple ambient
group and is a nonidentity involution in $J$.

Under the supplied identification of $D/Z(D)$ with
the quadratic $R$, B3 now recognizes the two plane
groups. Their central signs agree in $R$. Since
$h>8$, the split four-space is determined by the
projective sign, so the two groups are on the same
space. They are the two different rulings, since
they commute and are nonabelian.


## B6. Centralizing the fixed piece

Any subgroup of $\operatorname{Aut}(J)$ generated by
odd-order elements and centralizing $D$ pointwise
has odd order. Here are details requiring no description
of the full outer centralizer. Each odd-order generator
preserves the labels. In split $E_6$ any diagram
permutation has order at most two and in the other
cases the same conclusion follows from the labeled
chambers in [OddCoordinates §2](../../HighRank/outer/OddCoordinates.md).
Write it in form (12) there. By §3 of that note,
centralizing the rational root groups of $D$ makes
the field exponent divisible by $f$, and on removing
that power of the defining map the geometric action
centralizes **all** geometric root groups of the
piece. In twisted $E_6$ the field label modulo $2f$
of this odd-order generator is zero because it is
divisible by $f$. Consequently the remaining geometric
action in each case is inner. The same interpolation
applies after transporting to the aligned frame,
by the aligned subsystem version in that section.

The geometric inner centralizer lies in the geometric
torus. It centralizes all coroot tori of the subsystem.
No root is perpendicular to their span. In $B_4$ this
is full rank. In $D_5$ a perpendicular root would
be an integer multiple of the omitted fundamental
weight. Its squared norm is $4/3$ by the minor and
determinant of the Cartan matrix, so no such multiple
has squared norm two. Hence the coroot tori contain
a regular element over a finite extension. Concretely
avoid the finite list of root equations by making
the field larger than the sum of their Laurent degrees.
The centralizer of this regular subtorus is the
torus by the root and Weyl calculation of
[OddGeometry §2](../../HighRank/outer/OddGeometry.md).
For the Weyl assertion its real span contains a
regular vector by the same finite avoidance, and
a Weyl element fixing such a vector is the identity.
This also proves the assertion by comparing cells
against the entire subtorus. The generators therefore
commute as automorphisms of $J$. An abelian group
generated by odd-order elements is odd, as claimed.

## B7. The actual intersection rules out both cases

In the central cover $M$ write $z_V,z'_V$ for the
two central signs coming from the two rulings of a
split four-space $V$. These are the involutions in
the exact lifted special linear planes of FourAxes §1.
Their product projects to one in the simple coordinate.
It is therefore central in $M$ and independent of $V$.
Indeed one may move $V$ to any other split four-space
by a derived isometry, using cancellation and the
determinant and spinor corrections on the complement
of Normalizer §4. Interchange of rulings does not
affect the product.

Use this equality first on the negative four-space
of $x$ and then on the split four-space in the
positive block identified in B5. Both pairs of
plane groups commute with $x$ and project to the
common quotient
$$
               C=C_{X_t}(x)/O(C_{X_t}(x))
                =A/O(A),\qquad A=C_{X_x}(t).
$$
The two negative groups centralize the positive
component by the exact lifting of commuting
$p$-elements in FourAxes §1. They are generated by
odd-order elements even at $q=3$.

Let $D_*$ be the positive canonical lift in $A$.
This is quasisimple and projects onto $D$ on the
supporting simple coordinate $J$ of $X_x$, by
LocalTransfer (3). Its map to the component in $C$
has central odd kernel. For the two positive groups
of B5, choose quaternion generators on the common
simple quotient $R$. Their commutators in $D_*$
map to the two prescribed positive signs in $C$
and to the two coroot signs in $D$, by the
central-cover comparison of Normalizer §2. This
uses the recognition of the **rulings** in B5,
so no unrestricted choice of involution through
a central 2-kernel is involved. The product
$\hat z$ of these two signs in $D_*$ therefore
acts as the nonidentity involution $z$ on $J$.

Take in $A$ the full preimage of the subgroup
generated by the two negative groups in $C$.
It contains $\hat z$ by the product equality above.
It centralizes $D_*$: modulo $O(A)$ this already
holds, and $O(A)$ centralizes the component $D_*$
by the component dichotomy. Thus each displacement
on $D_*$ into $O(A)$ is homomorphic and vanishes
by perfectness and odd solvability. In particular
this preimage preserves the unique supporting
coordinate of $D_*$. Its induced group on $J$
centralizes $D$ and is generated by odd-order
elements since the kernel to $C$ is odd. By B6
it has odd order, contradicting the action of
$\hat z$. This proves B1.

All centralizers here are on supplied proper-section
witnesses. The only extra geometric tests are the
fixed Cartan rows, the root lists already used in D3
and the bounded field and matrix interpolation of
OddCoordinates §§3–4. The remaining choices are
subgroups, basis lists and homomorphisms with the
bounds in Normalizer §8.
