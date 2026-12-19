# From one supported sign to all involutions of the odd normalizer

## 1. Theorem

Take a finite nonabelian simple group $G$ with connected commuting
graph on involutions. Assume $K_C(G)$ in the sense of
[Part IV, Chapter 22](../../FinalRank/22-catalogue.tex). It applies only
to nonabelian simple sections $A/B$ with $A<G$. Write
$$
 H_i=C_G(i),\qquad U_i=O_{2'}(H_i),\qquad X_i=H_i/U_i
$$
at every involution $i$. A canonical lift in a group $F$ is the terminal
derived subgroup of the full preimage of a component of $F/O_{2'}(F)$.

The numerical input for this proof is
[T06, N1.1](../T06/Numerical.md). In particular it suffices that
at each simple table used with a literal presentation index, all odd
prime valuations of its order are at most twenty. The condition is
on the certified table. See [the source record](README.md) for the
status of this input. No numerical test on an unrelated simple
group is required.

Use the following table for the odd classical quotients. Dimension
is over the natural matrix field, of order $q^2$ for unitary spaces
and $q$ otherwise, with $q$ an odd prime power. In the quadratic row
include both types in even dimension.

| Family | Basic sign size $a$ | Frame threshold $d_0$ | Lifting threshold $d_1$ |
| --- | ---: | ---: | ---: |
| linear or unitary | 2 | 13 | 17 |
| symplectic | 2 | 14 | 18 |
| quadratic | 4 | 25 | 33 |

**Theorem.** Suppose a component $M$ of $X_t$ has a supplied
identification of $M/Z(M)$ with such a quotient $S$ in natural
dimension $d\ge d_1$. Then the canonical lift $K$ in $H_t$ over $M$
satisfies
$$
                    [K,U_t]=1 .
$$
In particular $K$ is an actual quasisimple component of $H_t$.
The theorem uses no maximum or multiplicity hypothesis. In
particular it permits $r_2(C_{X_t}(M))=1$, even with another
component sharing a central involution. The assertion has no
ambient catalogue conclusion on its own.

The following proof uses three internal inputs, with the application
checks below. It does not require a rank bound on the full group $G$
besides the displayed graph hypothesis.

1. [LocalTransfer §§1–3](../../HighRank/outer/LocalTransfer.md)
   on the actual odd-core-free groups, including entry into the layer,
   the bijection over the orbits of the operators and the central
   2-kernel on a supported canonical lift.
2. [T06, H frames F1–F6](../T06/Frames.md) with
   [C1–C3](../T06/Completion.md) and [N1–N3](../T06/Numerical.md).
   These only need the first numerical condition in N1.
3. The alternating and classical block tests of
   [T14, Blocks §§1–4](../T14/Blocks.md), the exceptional test
   [proved here](Exceptional.md) and [the odd generation argument](Exchange.md).
   Only fixed components and specified sections are used.

## 2. Frame assignment and natural transport

Call an occurrence in $X_i$ eligible if it has an odd classical
identification in dimension $\ge d_0$ of its row. For this assignment
take every such occurrence, including all conjugate identifications.
An H frame at $i$ consists of $i$ and six disjoint basic signs on
one such component, with nonzero spare summand. The signs in
a central cover use the commutator of two lifts of quaternion
generators as in [E2](Exchange.md). Enlarge a block by sums of
basic blocks as in T06 F1–F2. Use perpendicular decompositions for
forms and split blocks for quadratic forms. In a simultaneous
lift through $U_i$ this gives a group $E$ of rank seven. Define
$$
 W(i)=\left\langle\ \bigcap_{u\in A^\#}U_u :
                A\le E,\ \dim A=5\ \right\rangle .
$$
By T06 F1–F5 this is odd, independent of the choices, normalized by
$H_i$, and equivariant for conjugation in $G$. The same definition
works with matched signs on two components over the same natural
simple group, replacing each of the six signs by the product of its
two mates. The comparison in F4 is needed here, including the
reverse inclusion. By C1 the value is determined by **any rank-six
subgroup** of such a frame, in particular by its six signs without
the point $i$. At any component reaching $d_1$ the containment
$[K,U_i]\le W(i)$ follows from F6. We use no displacement assertion
at the smaller threshold $d_0$.

Here is the precise transport rule used below. Suppose $X$ has
trivial odd core and an operator $v$ has order dividing two. For
a component of $C_X(v)/O_{2'}(C_X(v))$ over an eligible simple
label $R$, its canonical lift $D$ in $C_X(v)$ is quasisimple and
lies on a single orbit of components of $X$. In the applications,
$X$ is $X_i$ or the quotient by the odd core of a proper subgroup
of $G$. On an exchanged pair the lift is the full diagonal
$$
                       l\longmapsto ll^v .
$$
On a singleton it is the perfect lift of the special block of
[TypeAFactors §3](../../HighRank/outer/TypeAFactors.md) in the
corresponding natural space. The block has exactly the supplied
type, dimension and parameter of $R$.

Indeed use LocalTransfer (2)–(5). On a singleton apply T14 Blocks
to the simple quotient of its supporting component for alternating
and classical witnesses. For exceptional and half witnesses use
[Exceptional §§1–6](Exceptional.md) on the fixed component,
including the argument for its odd kernel. For the literal rows
the $p$-valuation of the order of $R$ exceeds twenty by N2,
where $p$ is the defining prime of $R$. The simple order divides
the order of the host by LocalTransfer (3). The special block
in the surviving odd classical table is an actual perfect group
with central kernel over its simple quotient, subnormal in the
fixed group, which has solvable quotient over the natural blocks.
The projected canonical lift is this block by perfectness and
odd solvability. The central 2-kernel in LocalTransfer (3)
therefore gives the stated lift, by central displacement on a
perfect group. A paired orbit gives a full diagonal directly by
LocalTransfer (5), even if the two centers intersect. This
application only uses the trivial-operator case on a coordinate
of a pair, so its natural identification may be taken from $R$
itself.

Record the dimension and sign consequences of the table. With
$h$ the dimension of $R$, the following list gives the effect of
its block representation on ordinary subblocks.

| Representation | Ambient dimension | Dimension multiplier on a subblock |
| --- | ---: | ---: |
| same family, identity or nondegenerate split block | $\ge h$ | 1 |
| parameter descent on the same space, including linear versus unitary | $h$ | 1 |
| a form fixed in a linear or unitary group | $h$ | 1 |
| dual summands or quadratic scalar restriction | $2h$ | 2 |
| diagonal on an exchanged pair | $h$ on each | 1 on each |

In the third row the source is symplectic or quadratic and the
host is linear or unitary. In the fourth, a quadratic host receives
a linear or unitary dual block, a unitary block from a skew-adjoint
quadratic algebra, or a quadratic block over the extension. The
other choices are the scalar and dual alternatives of TypeAFactors.
In particular a quadratic host of a nonquadratic block in that
row has dimension $2h$. A threshold $d_j$ met on the source is
met in the host's own family for $j=0,1$. For example a linear
or unitary source reaching $17$ gives dimension at least $34$
in a quadratic host. A basic source sign has size $a$ or $2a$
in the host, with $a$ now measured there. The same conclusion
for six transported signs allows the enlarged blocks in the H
frame. A nonzero spare space stays nonzero. Dual summands give
hyperbolic blocks, and extension or trace of a split space
preserves a totally singular half-space. These are exactly the
subblock operations of [NaturalSections §4](../../HighRank/lifting/NaturalSections.md).
For a trace of a Hermitian space use a hyperbolic plane on the
source, which exists for every unitary plane. On a formed space
all linear identifications allow a common similitude multiplier.

For clarity, the comparison of signs does not require selecting
a preferred preimage of an involution through a central 2-kernel.
On the common simple label choose the plane or split-four quaternion
arguments. In any perfect central cover of that label, commutators
of lifts of these arguments are involutions and agree under central
surjections by E2. In a natural representation lift the arguments
first to the exact block operations. Two choices over the common
projective label differ by central elements of the covering block.
Thus the commutator is the sign on its specified subblock, with no
additional scalar on the unused part of the block. More precisely,
the maps from a quasisimple block to the common label and to its
special image have central kernel. One may take a central pullback
over the simple label to compare two such covers. Computing the
commutator in this pullback gives the two prescribed signs, which
also agree whenever the maps to an intervening cover are given.
The identifying projective isomorphisms are semilinear, allowing a
linear duality, by T14 Blocks §4. A duality takes the dual decomposition
and inverse transposes. The actual quaternion images in the host
are in the special or derived group of the enlarged block. For
linear, unitary and symplectic types this follows by determinant
and form preservation. In quadratic type the supported plane
actions come from special linear plane groups generated by odd-order
elements, hence are in the derived isometry group even at three.
The split determinant four-space uses the same plane groups.
These checks apply also to the exchange sign on the negative
graph in E2. On a diagonal compute the commutator using arguments
$ll^v$. The result is the product of the two prescribed signs
in the separate components. The other member may be identified
by transport through $v$.

Here is a useful consequence for **actual** involutions $i,j$ of
$G$ that commute. The group $H_{ij}^*=H_i\cap H_j$ maps onto both
$C_{X_i}(j)$ and $C_{X_j}(i)$ by odd fibers, with odd kernels,
hence gives the same quotient by their odd cores. Suppose a common
component in this quotient over an eligible $R$ supplies six signs
on a nonzero-spare decomposition as above. If on both sides they
give an H frame, singly or on a matched diagonal, then
$$
                           W(i)=W(j).                         \tag{4}
$$
To verify simultaneous lifting, the canonical lift in $H_{ij}^*$
maps onto the common component with odd kernel. Lift the rank-six
subgroup there by a Sylow subgroup. Each image in the two fixed
groups lies in its corresponding canonical lift by surjectivity
of terminal derived groups. In those quasisimple lifts the odd
kernel is central, so involutions mapping to the chosen signs
are unique. The transport just checked identifies these images
with the six required signs. The two frames in $G$ therefore
share a rank-six subgroup, giving (4). In particular no lift
through a noncentral odd kernel has been taken to be unique.

## 3. The normalizer and one pure sign

Suppose $W=W(t)\ne1$ and set
$$
                   N=N_G(W),\quad Q=O_{2'}(N),\quad Y=N/Q .
$$
Simplicity makes $N<G$ and $H_t\le N$. Use bars in $Y$. Call an
involution $i$ good when it has an eligible occurrence and $W(i)=W$.
Then $H_i\le N$ and
$$
                 X_i \cong C_Y(\bar i)/O_{2'}(C_Y(\bar i)).    \tag{5}
$$
The map from $C_N(i)$ is surjective with odd kernel. Goodness is
invariant under $N$ and independent of an involution lift from
$Y$ through $Q$ by Sylow conjugacy.

Use §2 at $\bar t$ for $M$ via (5). Choose a supporting component
$L$ of $Y$, with its natural simple coordinate $J$ of dimension
$n\ge d_1$ in its family. A basic sign of $S$ in the component
$M$ lifts in $H_t$ to an involution $x$. It is good. Indeed the
complement of that sign in $S$ has dimension at least $d-a\ge d_0$
in the original family. Its special group is subnormal in the
projective centralizer of the sign, because every centralizing
projectivity preserves its eigenspaces up to an exchange. Taking
the terminal derived preimage through the central kernel in $M$
and intersecting subnormal chains gives a component in $C_{X_t}(x)$.
It remains one modulo the odd core. Use six disjoint basic signs
in this complementary block. At $t$ these give an H frame. At $x$
they give one by the transport rule of §2 applied in $X_x$ at $t$.
Now (4) applies. In $Y$ the image $\bar x$ lies in the lift of $M$
by odd index in its full preimage in $C_Y(\bar t)$. Its action
on $J$ is a sign on $a$ or $2a$ dimensions, now in the family of
$J$, and any additional support is on its exchanged mate. In fact
$\bar x$ is the involution in that lift prescribed by the quaternion
word, since the kernel there is central odd.

We need a comparison inside the normalizer. Suppose $i$ is good,
$\bar i$ normalizes $L$ and acts on $J$ as a sign with supported
space $A$, and $j\in N$ is an involution with $\bar j$ normalizing
$L$ and acting there by a sign on $B$, possibly empty. Suppose
$\bar i,\bar j$ commute in $Y$. Assume the supports are nested
with compatible complements, and $\dim(A+B)\le2a$, with all
quadratic blocks split. In linear type compatibility means that
the chosen complement of the larger space lies in that of the
smaller. Then $j$ is good.

Indeed lift $\bar j$ to commute with $i$, using $C_N(i)$ and
Sylow lifting through $Q$, and use independence of lift. Equal
images are immediate. Because $H_i\le N$ the common centralizer
is $C_N(i,j)$ and maps onto $C_Y(\bar i,\bar j)$ with odd kernel.
On the specified complement of $A+B$ in $J$ the natural special
group has dimension at least $n-2a\ge d_0$. It gives a component
of $C_Y(\bar i,\bar j)$ by taking its perfect preimage in $L$.
For the subnormality check, the special image is subnormal in the
common projective centralizer by stabilization of both decompositions
up to finite sign changes. In these dimensions each small eigenspace
is strictly smaller than half the total space, so even an exchange
is impossible. Central displacement on the perfect preimage fixes
it pointwise and the chain for $L$ restricts to the common centralizer.
This component survives modulo the odd core. On the $i$ side of
(5) its six signs are in the natural complementary component of the
sign on $A$, by nested block inclusion and the commutator comparison
of §2. On the $j$ side use the §2 transport in $X_j$ at $i$.
Equation (4) proves goodness of $j$. This step uses (5) only for $i$.

Apply the comparison to $i=x$ and to a pure basic sign $\bar j$ in
$L$ supported inside $A$, using a split four-space there in quadratic
type. Such a summand exists also if $A$ was doubled. The two involutions
commute in $Y$ because $\bar x$ acts projectively as a scalar on that
subspace and hence centralizes the quaternion pair projectively.
Its action on their lifts changes them only by central factors, so
it fixes their commutator literally. This gives a good pure basic
sign in $L$ even if the starting sign at $x$ was diagonal.

## 4. All small actions on the chosen coordinate

The conclusion from §3 is the following.
$$
 \begin{gathered}
  j\in N,\quad |j|=2,\quad \bar j\in N_Y(L),\\
  \bar j\text{ acts on }J\text{ as identity or as a sign on }
                a\text{ or }2a\text{ coordinates}\\
                      \Longrightarrow\quad j\text{ is good}. \tag{6}
 \end{gathered}
$$
As always use nonsingular supports for a form, split in quadratic
type. There is **no restriction on the other coordinates of $\bar j$**.
Indeed conjugate the good pure sign by $L$ into a basic subblock
of the prescribed support or any basic block for the identity.
Lift that conjugation to $N$. The commutation check in §3 applies
since the pure sign is a prescribed quaternion commutator.
The nested-support comparison then proves (6).

We give the determinant checks in this conjugation. In the linear
group map the chosen block and complement separately by bases.
Correct determinant by scaling a vector on the complement.
For a Hermitian form choose orthonormal bases, and multiply one
unused vector by the inverse determinant, a norm-one scalar.
Symplectic bases give an isometry in the symplectic group. For a
quadratic space match the split blocks and apply cancellation to
their perpendicular complements. The complement has a hyperbolic
pair and represents both nonzero norm classes. Reflections there
have determinant $-1$ and the two possible spinor signs. Their
products therefore correct both signs to put the conjugation in
the derived group, by [TypeAFactors §2](../../HighRank/outer/TypeAFactors.md).
The corrections act identically on the specified subblock. No
assertion that a given isometry lifts to an automorphism of an
arbitrary cover is needed, since the adjusted transformation
belongs to the simple coordinate and lifts as an element of $L$.

## 5. At an arbitrary involution of the normalizer

Take $b\in N$ of order two, and set $F=C_N(b)$, $X=X_b$,
$U=U_b$. At this stage $H_b$ need not be contained in $N$.
The image of $F$ in $Y$ is $C_Y(\bar b)$ and its kernel is odd.

If $\bar b$ interchanges $L,L^{\bar b}$, use the full diagonal.
If it preserves $L$, use a largest natural fixed block on $J$
by the table of TypeAFactors. This is a genuine fixed component
in the centralizer modulo the odd core, by LocalTransfer (3)
and the subnormality of the special block. Write $R$ for its
simple quotient of dimension $h$ and parameter $k=p^e$.
The following lower bounds in particular meet the requirements of E2.
$$
         h\ge9\ \text{in A},\qquad h\ge10\ \text{in C},
                    \qquad h\ge17\ \text{in O}.                \tag{7}
$$
Here A includes unitary and O denotes the quadratic case.
Indeed a nondegenerate split uses at least half the dimension,
rounded up to even dimension in symplectic type. A polarity in
linear or unitary type can give an orthogonal block of full
dimension at least seventeen. An algebra of degree two or
totally singular duals halves the dimension, giving a quadratic
block only from a quadratic space. Descent on entries preserves
dimension. For identity and for exchange take the entire simple
label. The natural fixed lift $D$ in $C_Y(\bar b)$ is quasisimple
by the actual matrix description or the diagonal. It is obtained
by the central preimage and perfectness argument of §2 without
needing a host identification at (7), since the host $J$ here is
already known.

Use the corresponding canonical lift $T$ in $F$. The map $T\to D$
has odd kernel and is onto. In $D$ take the 2-group and the signs
of [E2](Exchange.md). Lift them simultaneously to $B\le T$ with
generating list $\mathcal I$, preserving the odd relation (2)
of that note. On $J$ every one of these elements acts as a sign
of size $a$ or $2a$ by the representation table in §2. In a pair
this is its single coordinate of the diagonal. Hence every
$i\in\mathcal I$ is good by (6), so
$$
                       C_{H_b}(i)\le F.
$$
Apply E1 to the $B$-action on $U$ to obtain $U\le F$. Put
$F_1=F/U\le X$. Fixed lifting through $U$ gives
$$
                      C_X(i)\le F_1\quad(i\in\mathcal I).
                                                               \tag{8}
$$

We claim $F_1$ contains $O_2(X)E(X)$. For each $i\in\mathcal I$
the complementary special block in $R$ has dimension
$h_0=h-a_R\ge7,8,13$ respectively, where $a_R$ is the basic
size in (7). Its projective simple quotient will be called $R_0$.
It supplies a canonical lift $Z_i$ in $C_F(i)$ contained in $T$.
Indeed in $F/O(F)$ the component corresponding to $T$ is a
central cover of $R$. Lift the perfect complement through it,
intersect the subnormal chain with the fixed group and use central
displacement as in §3. The resulting component of that fixed group
retains its simple quotient modulo its odd core. Passing back
through $O(F)$ gives $Z_i$, since fixed projection is onto with
odd kernel and the perfect lift lies in the terminal derived
preimage of the original component. Its image in $R$ is the full
special complement. At this point $O(F)$ may exceed $U$.

Now $C_F(i)$ maps onto $C_X(i)$ with odd kernel by (8).
The image of $Z_i$ is a canonical lift there. By LocalTransfer
(2) it is in $E(X)$. Its normal closure in $T$ is all of $T$,
because it maps nontrivially to the simple label $R$ and the
kernel $T\to R$ is soluble. A perfect soluble quotient is trivial.
Thus $T$ maps into $E(X)$. In particular $i$ centralizes
$O_2(X)$ in $X$, so (8) gives $O_2(X)\le F_1$.

Suppose a component $L_1$ of $X$ is missing from $F_1$. Let
$J_1=L_1/Z(L_1)$. Every $i\in\mathcal I$ induces a nonidentity
inner involution on $J_1$, since triviality on $J_1$ would
centralize $L_1$ by perfectness, contradicting (8). Projection
to this simple coordinate gives a nontrivial homomorphism
$T\to J_1$ with soluble kernel. In detail, every proper normal
subgroup of $T$ is soluble. Otherwise it maps onto $R$, leaving
a soluble perfect quotient, while the kernel of $T\to R$ itself
is soluble. Thus the image has $R$ as a section, and each
$Z_i$ has nontrivial projection. By LocalTransfer (3) this last
projection is a canonical lift in $C_{J_1}(i)$ with label $R_0$.
The same assertions refer to the *one* coordinate $J_1$.

## 6. The missing coordinate cannot occur

We show that $J_1$ is a classical or ordinary exceptional group in
characteristic $p$ where $p$ is as in (7). The valuation of the
section $R$ at $p$ is at least $25$ by (7), so the literal rows
are excluded by N1.1. Every $R$ has order divisible by five by
the degree-four factor or defining prime, excluding the odd half
row (its order has no factor five, as in
[SingleHosts §4](../../HighRank/outer/SingleHosts.md)).
For the exceptional and half groups, any other characteristic
is impossible since $\rho_p(J_1)\le13$ in that case by SmallFields
§2, while the rectangular or shear subgroups at (7) give
$\rho_p(R)\ge15$ as in [MarkedHosts §2](../../HighRank/lifting/MarkedHosts.md).

An alternating or even-characteristic host is impossible by the
inner mark test of [MarkedAction §2](../../HighRank/outer/MarkedAction.md).
Here are the details supporting use below the frame threshold.
In $R_0$ take a sign of size four in linear, unitary or symplectic
type, or on a split eight-space in quadratic type. The complement
is nonzero, the negative special group perfect even at three.
The sign is the central element of a quaternion in that block,
by repeating the plane or determinant operation. Lift the
quaternion commutator in the component of
$C_{J_1}(i)/O(C_{J_1}(i))$ over $R_0$, and then lift the resulting
involution $u$ across its odd kernel. It belongs to a canonical
lift in $C_{J_1}(i,u)$ by the perfect negative block, subnormality
and odd index as in §5. Thus the elementary operator group
$\langle i,u\rangle$ in $\operatorname{Aut}(J_1)$ contains an
inner nonidentity element $u$ in such a canonical lift. This
is exactly the inner mark test. A projective line is also
excluded by its soluble inner involution centralizer.

For an odd classical host first note that $\rho_2(R)\ge8$
by four independent quaternion planes or by two split determinant
spaces, dividing out the individual centers. Hence the matrix
degree of $J_1$ is at least six by
[SeveralTests §2](../../HighRank/outer/SeveralTests.md).
A quadratic index starts at seven and a symplectic index has even
degree. To rule out a change of characteristic, use T14 Blocks
§§2–3 for $R_0$ at $h_0\ge9$. The same argument works in
symplectic dimension eight: the section
$\operatorname{PSL}_2(k^4)$ by trace on eight coordinates forces
degree at least forty in any other characteristic by
[Orders §5](../../HighRank/projective/45-orders.md), contradicting
the reverse sectional rank test. In A of dimension seven or eight
use $\operatorname{PSL}_2(k^3)$ on six coordinates by restriction
of scalars. For unitary spaces, the trace of the alternating
determinant pairing gives a symplectic six-space over the parameter
field. Extend scalars to its quadratic field and multiply the
alternating Gram matrix by a nonzero trace-zero scalar. This gives
the required Hermitian space, with determinant one on the acting
group. In linear spaces ordinary scalar restriction suffices.

In that last case, if the characteristic differs, any contributing
classical block has degree at least $(k^3-1)/2\ge13$ by the
same Orders lemma. Indeed use it first in the whole host, then
on the block in the natural fixed group of the inner involution,
using TypeAFactors §3 also at degrees $13$ through $15$ by the
matrix proof in T14 Blocks §3. These blocks are simple modulo
scalars. In their own characteristic the shears on at least six
pairs, or rectangular additions, give sectional rank at least
$\binom62=15$, since at odd dimension thirteen there are six
pairs and at even dimension fourteen even the minus space has
six. But $R_0$ has sectional rank at that prime at most
$h_0+\lfloor h_0/2\rfloor\le12$ by its original matrix
degree. This is a contradiction. This argument also shows that
the low degree linear and symplectic cases needed for E3 are
within the elementary generation ranges. More explicitly the
calculation E3 in dimension six uses at least two hyperbolic
pairs for the formed cases, and the same transvections and
elementary operations apply in that dimension.

It remains to apply E3. In $R$ the two basic blocks of E2 leave a
complement of dimension at least $5,6,9$ respectively. Its special
group is perfect and has order divisible by $p$. It commutes
projectively with $B$. Take its perfect preimage inside
$T/O(T)$, which centralizes the image of $B$ by central
displacement, and lift through $O(T)$ to $C_T(B)$ by parity.
The terminal derived preimage there is perfect and still maps
onto the complementary special subgroup, with nontrivial
simple quotient of order divisible by $p$. Its image on $J_1$
retains that simple quotient because the projection kernel on
$T$ is soluble. Consequently $B$ centralizes a nonidentity
$p$-subgroup in $J_1$. Apply E3 to $J_1$, and lift the fixed
$p$-elements uniquely through $Z(L_1)$, a 2-group. This gives
$$
                     L_1=\langle C_{L_1}(i):
                                         i\in\mathcal I\rangle .
$$
It contradicts (8). We have proved the claim of §5.

## 7. Returning from the layer

Since $O_2(X)E(X)\le F_1$, the normalizer lemma
[FourGeneration §2](../../HighRank/outer/FourGeneration.md) gives
$O(F_1)=1$ and equality of the component lists of $F_1$ and $X$.
Thus $O(F)=U$. The canonical lifts in $F$ and $H_b$ are identical
as actual subgroups, since the full preimages of the components
and their terminal derived subgroups are identical.

For $h\in H_b$ the conjugate $T^h$ is therefore another canonical
lift of $F$. Its image in $Y$ is supported on one orbit of
$\bar b$ on the components. If this orbit misses $L$, the image
centralizes $L$, so $i^h$ is good for each $i\in\mathcal I$
by (6). If it meets $L$ and the orbit is paired, the image is
the same full diagonal. On a singleton meeting $L$, it is the
lift of a natural fixed block on $J$ isomorphic on its simple
quotient to $R$. The comparison is T14 Blocks §§1–4 at dimension
$h_R\ge9$ as in (7), where $h_R$ denotes the dimension called
$h$ there. This also covers equal-sized nondegenerate blocks.
No bound on any component outside the orbit of $L$ has been used.

In the latter two cases the involution $i^h$ acts on $J$ as a
basic sign or one of twice the basic size. Indeed conjugation
by $h$ induces the isomorphism between the two components
modulo $U=O(F)$, preserving the quaternion commutator words.
On passage from $F$ to the quasisimple fixed lifts in $Y$ the
remaining kernels from those lifts to these components are
central odd. Thus the images of $i^h$ are the unique involutions
over their prescribed commutators. The semilinear or dual
comparison of §2, valid at (7) by T14 Blocks, gives exactly
the ordinary subblock signs, also on the two diagonal factors.
In particular (6) applies to $i^h$. This use of conjugation
takes place in $H_b$ and its common quotient with $F$, without
assuming that $h$ acts on $Y$.

For any one generator $i$ we now have
$$
                       W^h=W(i)^h=W(i^h)=W .
$$
Hence $H_b\le N$ for every involution $b\in N$. Starting from $t$,
each successive vertex of a path of commuting involutions lies
in $N$. Connectedness puts every conjugate of $t$ there.
Simplicity contradicts $N<G$. It follows that $W(t)=1$.
By F6 this gives $[K,U_t]=1$. The preimage in $K$ of $Z(M)$
is central by displacement on the perfect group $K$, so $K$
is quasisimple. It is subnormal in $H_t$ by the full preimage
chain for $M$ and the characteristic terminal derived subgroup.
This proves the theorem.

## 8. Bounds and witnesses

For $g=|G|$, masks of length $g$ suffice for all subgroups here,
and quotient representatives are chosen least. To apply $K_C(G)$
to a simple coordinate of $Y$, pull back the upper and lower
terms to $N<G$. For $X_i$ pull them back to $H_i<G$ (an
involution in a nonabelian simple group is not central).
Use the supplied simple-table witness after relabeling the table
by the least-representative bijection. The maps on the indexed
matrices, alternating letters or literal presentation entries
are composed with this bijection. This preserves multiplication
and all signed-word evaluations and transitions. Any new
classical subgroup or block used for a comparison is constructed
on its actual coordinates. Its natural identification was
proved above or is a hypothesis on the starting label, never
an additional inference from the classification target.

Subnormal, derived and normalizer chains have at most $g$ strict
steps, and all individual quotient maps, homomorphisms, supported
components, conjugating matrices in the given spaces, signs and
2-subgroup lifts can be listed by bounded searches. For example
at most $2^g$ subgroup masks and $g^g$ maps suffice per variable
on sections of the original table. The graph path may be taken
simple and of length at most $g$. Auxiliary fields, root arrays
and their matrices have the bounds in [Exceptional §6](Exceptional.md),
[E4](Exchange.md), T14 Blocks §6 and the H-frame arguments.
Displacements and eigenspaces use only these fields and bounded
group and vector tables. The finite inductions of those arguments
apply in $I\Sigma_1$ by [I.1](../../OddOrder/01-arithmetic.tex).
There is no choice of a largest group with a catalogue answer,
no search for a universal cover, and no assumed soundness of an
unbounded proof search. The output is the centralization and the
explicit subnormal perfect subgroup of the given group table.
