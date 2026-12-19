# Two maximal components in a simple fixed group

## 1. Statement

Let $S$ be as in [MarkedClassical §1](MarkedClassical.md)
with $m=|S|$ and $q=p^a$. Suppose $J$ is a nonabelian
simple group in the catalogue and $\tau$ is an automorphism
of order dividing two. Write $B=C_J(\tau)$. Suppose $B/O(B)$
has at least two components over $S$.

We prove test 3 of [MarkedPairs](MarkedPairs.md) for all
alternating, classical, exceptional and half indices. In
fact only a split odd classical centralizer can occur, and
there a sign on one selected block gives a larger component
on the other block together with its new fixed space.
This argument does not require recognition of the type of
$S$ from its abstract order, or identification of its
natural module inside the centralizer.

For the literal sporadic indices the test is empty
unconditionally except on $19,20,24,25$. The remaining
order conditions and alternatives are in §5.

## 2. Initial sectional ranks

For a prime $u$ let $\rho_u$ be the largest rank of an
elementary abelian $u$-section. This is monotone on
sections. By [SeveralTests §2](../outer/SeveralTests.md)
we have
$$
    \rho_u(\mathfrak S_j)\le \lfloor j/u\rfloor,\qquad
    \rho_u(\operatorname{GL}_j(k))\le j+\lfloor j/u\rfloor
                           \quad(\operatorname{char} k\ne u).
                                                                   \tag{1}
$$
Two components as in §1 give a section $S\times S$, by
taking the product modulo its center. Hence
$\rho_u(J)\ge2\rho_u(S)$ for every $u$.

We use the lower bounds
$$
    \rho_2(S)\ge8,\qquad \rho_p(S)\ge15,\qquad
                            \rho_p(S)>d+1 .                    \tag{2}
$$
Here $d$ is the natural dimension. For linear, unitary
and symplectic groups take independent quaternion eights
on $\lfloor d/2\rfloor$ planes, then factor by their
centers. The scalar kernel is already contained in the
product of these centers, so the quotient has rank
$2\lfloor d/2\rfloor$. In the quadratic case take basis
signs preserving determinant and spinor sign, losing at
most three binary dimensions including scalar projection.
Thus $\rho_2(S)>8$ except possibly in linear and unitary
dimension nine.

At $p$ use rectangular additions with a square block
of side $\lfloor d/2\rfloor$ in the linear group.
On $h$ hyperbolic pairs in the formed spaces take
unitriangular additions by skew-Hermitian, symmetric or
alternating matrices respectively, of dimensions
$h^2,h(h+1)/2,h(h-1)/2$ over the parameter field.
Here $h=\lfloor d/2\rfloor$ in the first two cases and
$h\ge\lfloor(d-1)/2\rfloor$ in the quadratic case.
These operations survive scalar projection and lie in
the indicated groups as in
[SmallFields §3](../outer/SmallFields.md). This proves
(2), since $d\ge9,10,17$ in the respective families.

In particular $S$ is not alternating. For if $S=A_j$
we have $\lfloor j/2\rfloor-1\le\rho_2(S)\le3d/2$
by even products of disjoint transpositions and (1).
Thus $j\le3d+3$, contradicting $\rho_p(S)>d+1$ by (1).
An alternating $J$ therefore fails the premise of §1.
Indeed at degree at least seven an automorphism of order
two comes from a permutation, and the only nonabelian
composition factors of its fixed group arise as alternating
groups on transposition pairs or on unused letters.
Use [Alternating §1](../balance/Alternating.md). Smaller
degrees are excluded by (2) and (1). A component modulo
the odd core contributes its simple quotient as a
composition factor, by subnormality.

## 3. Exceptional and half indices

In characteristic two these rows have $\rho_p(J)\le13$
by [SmallFields §2](../outer/SmallFields.md), contradicting
(2). In odd characteristic we first sharpen the general
bound to
$$
                 \rho_2(J)\le r+8\le16                        \tag{3}
$$
with $r$ the absolute rank. Use the split extension in
SmallFields §2 with field order $w\equiv1\bmod 2^{20}$.
The split torus together with the simple reflection
representatives maps onto the Weyl group $W$ with kernel
the torus, by the signed letter equations and the disjoint
cells of [RootMatrices](../outer/RootMatrices.md). Its
2-part is the full 2-part of the split group by the same
flag count as in SmallFields. Thus every 2-subgroup can be
placed inside this group. The intersection with the torus
has sectional rank at most $r$, and the image in $W$
has rank at most $\rho_2(W)$. These bounds pass to any
section, by taking the image of the intersection and
then its quotient.

Here are details that $\rho_2(W)\le8$. In absolute rank
at most four reduce the integral matrices modulo three
on a Sylow 2-subgroup, injectively as in SmallFields,
and use (1). For the three simply laced exceptional
diagrams it suffices to work in $E_8$, the two smaller
ones coming from subdiagrams. In orthonormal coordinates
the lattice is
$$
 \Lambda=D\cup(D+\tfrac12(1,\ldots,1)),\qquad
 D=\{z\in\mathbf Z^8:\ \sum z_i\text{ even}\}.
$$
For completeness take the simple vectors
$$
 \tfrac12(1,-1,-1,-1,-1,-1,-1,1),\quad e_1+e_2,\quad
                  e_{i+1}-e_i\quad(1\le i\le6).
$$
Their Gram matrix has the three arms of lengths $1,2,4$
and determinant one, so their integral span is the
displayed lattice, also of determinant one. Its least
nonzero squared norm is two. The vectors of norm squared
two are the $112$ signed pairs $\pm e_i\pm e_j$ and
$128$ half-sign vectors with even minus parity. All
are roots. Indeed in the simple basis a vector of
squared norm two has, up to negation, nonnegative
coordinates. Otherwise the positive and negative parts
would contribute at least four since the off-diagonal
pairings are nonpositive. Some pairing with a simple
vector is positive. Unless the vector is that simple
vector this pairing is one, and reflection decreases the
coordinate sum. Connectedness then gives transitivity
on the roots.

There are $126$ roots perpendicular to $e_1-e_2$.
They are $\pm(e_1+e_2)$, the $60$ signed pairs on
the remaining six positions, and $64$ half-signs.
This subsystem is connected since a half-sign meets
both of the first two pieces and the six-position
subsystem is connected. Hence the stabilizer is
transitive there. The stabilizer fixing also $e_1+e_2$
is the reflection group on the remaining six positions,
of order $2^5 6!$. We use here the point stabilizer
rule for a finite real reflection group. Move a vector
into the closed fundamental chamber by maximizing its
pairing with a strictly dominant vector. In the stabilizer,
a simple reflection reducing the length of an element
fixes the vector, since its positive simple root is sent
to a negative root and the vector is dominant and fixed.
Induction gives the rule, and the identical argument
applies within the perpendicular subsystem. Equivalently
the two stabilizers can be read successively on the
perpendicular roots. All calculations take place over
the rationals.

The Weyl order therefore has 2-valuation
$v_2(240\cdot126\cdot2^5 6!)=14$. The even signed
permutations of eight positions, generated by the signed
pair reflections, already have 2-valuation
$v_2(2^7 8!)=14$. They act faithfully on the sixteen
signed positions. Applying (1) proves the desired bound
on the Weyl group and hence (3).

Only the equality case, $E_8$ with $S$ linear or
unitary in dimension nine, is still possible. For
$E_8$ itself the split group has trivial center by the
torus action and Cartan determinant one. The center of
the derived group lies in the torus by
[FixedCells §4](../outer/FixedCells.md) and fixes the
simple letters, so it too is trivial. Thus here $J$
embeds in the split extension.

Use the four disjoint quaternion planes in each copy
of $S$. The eight quaternion groups embed in the
product of the two simple quotients since each
nine-space has an unused coordinate. In the product
of their two covering components of $B/O(B)$ take
the full preimage $P$ of this product of eight
quaternion groups. It has a central 2-kernel. It lifts
isomorphically to a subgroup of $B$ by Sylow lifting
through $O(B)$. Map $P$ onto
$$
                            V=\mathbf F_2^{16}
$$
by then killing the eight quaternion centers. Put $P$
inside the torus and reflection normalizer used above.
Let $A$ be its intersection with the torus. Since
$P/A$ embeds in $W$, the image of $A$ in $V$ has
dimension at least eight. On each quaternion coordinate
it has dimension at most one by commutativity. Hence
it equals the direct sum of its eight lines.

For each coordinate choose $a_i\in A$ supported in $V$
on just that line, and $b_i\in P$ noncommuting with it
on the corresponding quaternion group and trivial on
the other quaternion groups. Then
$z_i=[a_i,b_i]$ is in $A$ by normality. Its image is
the central sign in just that quaternion group, and
$z_i$ is itself a central involution of $P$. Indeed in
any central extension of a product of quaternion eights,
the full preimage of the center is central. For two
lifts $x,y$ of generators of one factor the three words
$x^2,y^2,[x,y]$ coincide modulo the central kernel.
Thus $[x,y]$ commutes with both lifts and
$[x,y]^2=[x^2,y]=1$. A lift from any other factor alters
$x,y$ only by central elements under conjugation and
therefore centralizes $[x,y]$. These commutators cover
the generators of the center. In particular in $P$
the commutator map factors through $V$ and $z_i$ is
the commutator just calculated on the $i$-th factor.

The $z_i$ form a basis of the involutions in the split
torus by their independent images. Thus the Weyl image
of $P$ acts trivially on this whole group. In the
simple-coroot coordinates the action is on
$\Lambda/2\Lambda$, since the diagram is simply laced.
Two roots congruent there are equal up to sign: the
squared distance of distinct congruent roots is at
least eight, attained only for opposite vectors.
Thus an element in this kernel sends each simple vector
to itself up to sign. The signs agree by connectedness,
so the kernel has order at most two. This contradicts
the rank-eight quotient provided by $V$ modulo the
image of $A$. This proves the exclusion in all
exceptional and half cases.

## 4. Classical hosts

Suppose $J$ has natural dimension $j$. By (1)–(2),
$j\ge11$ in odd characteristic. In even characteristic
use (1) at $p$ to obtain $j\ge23$. These bounds suffice
for the automorphism descriptions in
[FixedInvolutions §1](../outer/FixedInvolutions.md)
and [EvenFactors §§2–4](../outer/EvenFactors.md).
In particular they are above the triality and
root-length exceptions.

In even characteristic a linear involution in the
natural coordinates is represented, after a scalar
correction, by $1+N$ with $N^2=0$. If it belongs to
$J$ apply [EvenCentralizers](EvenCentralizers.md).
Here is the detail if it is an outer projectivity.
In linear and unitary type the scalar correction puts
it in the special group by unit determinant, using
uniqueness of square roots and the isometry condition
in unitary type. In symplectic and even quadratic type
the corrected multiplier squares to one and is one.
Thus only a quadratic isometry outside the derived
group still needs checking.

In that group the entire proof of EvenCentralizers
applies when $\dim NV\ge2$, since it needed membership
of the involution itself in the derived group only
to exclude the symmetry. For a symmetry in dimension
$j$, the centralizer fixes its nonsingular vector
$v$ of norm one. On $v^\perp/\langle v\rangle$ it
has a symplectic action in dimension $j-2$ with
unipotent kernel, surjective in the full isometry
group by [EvenFactors §4](../outer/EvenFactors.md)
with $I=\langle v\rangle$. Passing to the derived
group loses only a soluble quotient. Thus there is
at most one nonabelian composition factor, since
the symplectic group here is simple.

In every remaining nonidentity even-characteristic
case, field descent or duality gives a single natural
block up to soluble factors, by EvenFactors §3.
For symmetric bilinear forms this includes the
single symplectic residual space of codimension at
most two. All the blocks are large enough for
simplicity modulo scalars by EvenFactors §2. This
rules out two selected components. An identity action
on $J$ itself gives only one.

In odd characteristic the table and proof of
[TypeAFactors §3](../outer/TypeAFactors.md) apply.
For dimensions below sixteen in the orthogonal case
use the dimension-independent decomposition there
with the automorphism descriptions of FixedInvolutions,
as justified in [SeveralTests §4](../outer/SeveralTests.md).
Any displayed block of dimension at most five cannot
have even a section $S$, by (1) at two, where
$5+\lfloor 5/2\rfloor<8$. Every larger block has
at most one nonabelian composition factor by TypeAFactors
§2 and the dimension-six calculation in SeveralTests §4.
The only possibility for the given two components is
therefore the natural split decomposition
$$
                        V=V_1\oplus V_2                      \tag{4}
$$
with both summands nonsingular and perpendicular in
the formed cases. Each summand has dimension at least
six. Each special or derived natural group on a
summand supplies one of the selected components, since
it is subnormal and quasisimple and the quotient of
their product in the fixed group is soluble. The group
on an individual summand embeds in $J$ by acting
trivially on the other summand. The canonical lifts
are these actual groups. Indeed $O(B)$ normalizes
each block since the block permutation has degree
two, and centralizes the associated quasisimple
group by subnormality and the component dichotomy.
Alternatively the commutators lie in the central
odd subgroup of each block and vanish by perfectness.

Identify the simple quotient on $V_1$ with $S$ and
take any sign of MarkedClassical §2 there. It lifts
in the **actual** natural group on $V_1$ to an involution
$v$ by the quaternion commutator prescription, valid
also for a central kernel of arbitrary order. Indeed
the proof with $x^2,y^2,[x,y]$ in §3 only uses
centrality of the kernel. The resulting involution is
noncentral since its image is nonidentity, so its two
eigenspaces on $V_1$ are both nonzero and are nonsingular
in the formed cases. Thus $v$ acts as a sign with
positive space
$$
                      V_2\oplus C_{V_1}(v).
$$
The natural special or derived group on this space
is quasisimple by its dimension, subnormal in $C_J(v)$
by the block stabilizer, and its simple quotient has
order strictly greater than $m$. Indeed it contains
an embedded copy of the full natural group on $V_2$
even after its own scalar projection, as that copy fixes
the new summand pointwise. The copy is proper because
the generated elementary operations do not preserve
$V_2$. Explicitly, for a linear group one can add
a new coordinate to an old basis vector. In a formed
group use an isotropic vector $e$ in $V_2$ with its
hyperbolic partner, and a nonzero parameter from the
new summand in the corresponding line radical. This
adds that parameter to the partner modulo $e$.
These are the unipotent operations of TypeAFactors §2.
The image of the resulting quasisimple group modulo
the odd core of $C_J(v)$ is a component with the
same simple order. This proves test 3.

## 5. Residual inputs

At any remaining simple $J$ a necessary condition is
$$
                          m^2\mid |J| .
$$
In particular $v_p(|J|)\ge50$: the defining-prime
exponents in $m$ over $q$ are $d(d-1)/2$ in linear
and unitary type, $(d/2)^2$ in symplectic type, and
$s^2$ or $s(s-1)$ in orthogonal dimensions $2s+1$
or $2s$ respectively. See TypeAFactors §2.

At indices $0$–$12$, $22$ the proved numerical inputs
of [Orders §2](../projective/45-orders.md) contradict
this condition. At $14$ use
[StrongSporadic §5](../large/StrongSporadic.md), whose
order is $161280\cdot2857239$, also impossible since
it is less than $3^{50}$. At $13,18,21$ apply the three
orders of [Lines §§2,4,5](../projective/47-lines.md),
again all less than $3^{50}$.

For the remaining direct matrix witnesses there is
a short way of avoiding any estimate of their orders.
The simple group $S$ has a section
$$
             \operatorname{PSL}_2(q^u),\qquad
           u=4\quad(q\ge5),\qquad u=8\quad(q=3).
$$
To see this, let the determinant-one group of the
quadratic-dimensional space over the field of order
$q^u$ act over the base field on $2u$ coordinates.
Its determinant is one, either by the determinant
norm or by the elementary row generators. In symplectic
type preserve the alternating form obtained by tracing
the determinant pairing to the base field. This form
is nonsingular by nondegeneracy of the trace pairing.
In unitary type use $u$ paired hyperbolic coordinates,
acting on their first totally singular summand over the
field of order $q^2$ by restriction of scalars and on
its partner by inverse adjoint. In quadratic type use
$2u$ hyperbolic pairs, acting by the base-field matrices
on the positive positions and by inverse transpose on
the partners. Perfectness puts this last action in the
derived isometry group. The dimensions in §1 of
MarkedClassical suffice in every case. The scalar
projection kills at most a central subgroup, so the
section follows.

At $15,16,17,23$ use the literal nontrivial binary
images of dimensions $24,22,22,248$ respectively in
[SporadicLifts §2](../large/SporadicLifts.md).
Simplicity identifies $J$ with the image in each case.
By [Orders §5](../projective/45-orders.md), a section
as just constructed requires matrix degree at least
$(q^u-1)/2\ge312$ in any other characteristic. Hence
even one section $S$ is impossible.

At the literal indices
$$
                                19,20,24,25                   \tag{5}
$$
the same conclusion is conditional on failure of the
displayed divisibility, or just $v_p(|J|)<50$ for
the given $p$. The proposed order multiples in Orders §2
would more than suffice. No correctness of those
multiples for these remaining indices is assumed.
Alternatively one can check directly absence of the
two selected components or test 3 of MarkedPairs.

The arithmetic of (1)–(4) uses the bounded lists of
the cited arguments and subgroup tests on the given
tables. The eight-space lattice calculation has
fixed rank, with its only counts over two coordinate
positions, six or eight signs, and simple paths
reducing the positive-root height. No identification
of a new abstract simple section with a group outside
the supplied proper-section catalogue is used.
