# Smaller odd classical fixed components in exceptional groups

## D1. The precise exception

Let $R$ be a simple quotient of the classical special or derived group
on a natural space of dimension $h$ over odd parameter $q=p^f$. Let $J$
be a simple table with an indexed exceptional or half witness and
$v\in\operatorname{Aut}(J)$ of order dividing two. Suppose
$C_J(v)/O_{2'}(C_J(v))$ has a component over $R$. Assume
$$
   h\ge 9\ \text{(linear or unitary)},\qquad
   h\ge10\ \text{(symplectic)},\qquad h\ge13\ \text{(quadratic)} .
$$
Then the only possible configuration is
$$
 R=\operatorname{P}\Omega^+_{16}(q),\qquad J=E_8(q),
 \qquad v\text{ an inner involution of the }D_8\text{ subsystem type}.
                                                               \tag{D1}
$$
The names refer to the actual indexed coordinates. In (D1) the simple
host has order greater than $q^{240}$. Thus it is excluded whenever a
bound $\le q^{240}$ on the host order is also given. The theorem
concerns fixed components. It cannot freely be applied to arbitrary
classical subgroups in these dimensions.

We use [Exceptional](Exceptional.md) to reduce to $h=9,10,11$
in linear and unitary type, $h=10$ in symplectic type and
$13\le h\le16$ in quadratic type. At these dimensions $5\mid |R|$
by the degree-four factor argument there. The characteristic of
$J$ is $p$: otherwise [SmallFields §2](../../HighRank/outer/SmallFields.md)
gives $\rho_p(J)\le13$, whereas the rectangular, skew-Hermitian,
symmetric and alternating shears in the four cases give ranks at
least $16,16,15,15$ respectively. In quadratic dimension thirteen or
fourteen even the smallest Witt index is six, as required.
The odd half row has no factor five by
[AlternatingTest §3](../../HighRank/outer/AlternatingTest.md).
By [MarkedAction §§4–5](../../HighRank/outer/MarkedAction.md) the
canonical fixed lift over $R$ is quasisimple. Hence we also have
a quasisimple subgroup over $R$ throughout the proof. The natural
special group order and Sylow-center calculations used for $R$
are those of [TypeAFactors §2](../../HighRank/outer/TypeAFactors.md).

## D2. The absolute small ranks and the algebraic diagram in $E_6$

We first exclude $G_2,F_4,{}^3D_4$ and an algebraic diagram action
times an inner operation in either $E_6$ row. In all these cases the
quasisimple lift, after a further central preimage and taking the
terminal derived group, would lie in a finite group having the
following 2-subgroup test.

* Each 2-subgroup is conjugate into an extension of a split torus
  $T$ of dimension at most four by a subgroup $W$ of sectional
  2-rank at most four.
* When the dimension is four, the kernel of $W$ on $T[2]$ has
  order at most two.

For the three ordinary small rows use the split extension of
[Exceptional §2](Exceptional.md). For $G_2$ the Weyl group has
order twelve. For $D_4$ the even signed permutations on four
coordinates act faithfully on eight signed positions. For $F_4$
the full signed permutations already contain a Sylow 2-subgroup.
Indeed all signed permutations occur by
[RootMatrices §1](../../HighRank/outer/RootMatrices.md), and
the orbit of a short root has at most twenty-four members, with
stabilizer at a coordinate vector embedding in the signed
permutations of the three other coordinates by their short roots.
Thus the order is at most $24\cdot48=1152$. The signed permutations
of order $384$ have odd index: the orbit contains all the unit
vectors **and** the sixteen half-signs by reflection in a half-sign
and sign changes, and the coordinate stabilizer contains the full
signed permutations of the last three coordinates. The sectional
rank bound follows from [SeveralTests §2](../../HighRank/outer/SeveralTests.md)
in degree eight. The coroot lattice for each of $D_4,F_4$ is the
even-sum integer lattice on four coordinates. For $F_4$ the coroot
basis is
$$
          e_2-e_3,\ e_3-e_4,\ 2e_4,\ e_1-e_2-e_3-e_4 .
$$
It spans this lattice by its determinant two. Congruence on the
lattice modulo twice itself identifies two vectors of squared
norm two only up to sign, as in Exceptional §2. Their connected
$D_4$ system spans the space, giving the second assertion.

In the algebraic diagram case of $E_6$ use the normal form
$\tau_0=\operatorname{Int}(t)\sigma$ of
[AlternatingTest §§4.1–4.4](../../HighRank/outer/AlternatingTest.md).
The finite fixed subgroup embeds, after at most a central preimage,
in the $\tau_0$-fixed group in the split carrier over a field of
order $w\equiv1\bmod 2^{20}$ by taking a common extension. The
element $t$ in that form has sign coordinates, and all the
simultaneous representatives in §4.3 of that argument are available
in the split extension. For precision the finite fixed subgroup in
the simple quotient is the image of the literally fixed subgroup by
parity on the odd central fibers as in MarkedAction §5.

By the cell comparison there, the torus is $\mathbf T^\sigma$ on
four independent parameters, and the cell indices form
$W_0\le W(E_6)^\sigma$. The cells on triangular cosets have sizes
powers of $w$: collect the inversion roots in $\sigma$-orbits, using
one free parameter per commuting pair and one or zero per singleton
according to its sign. The sum of the sizes is therefore congruent
to $|W_0|$ modulo $2^{20}$. The torus and the fixed representatives
generate an extension of that torus by $W_0$ of full 2-part, since
the upper unipotent group has odd order. In the four invariant
directions the simple reflections of $W(E_6)^\sigma$ are the
reflections in the vectors displayed in AlternatingTest §4.2.
This action is faithful since its kernel fixes a strictly dominant
invariant vector. The four simple orbit **sums** in the coroot lattice
are, in reverse order, exactly the displayed $F_4$ coroot basis
under that identification: the paired projected normals must be
doubled, the two singleton normals remain unchanged. Their binary
span is the torus involution space by the independent coordinates.
Thus the same signed-permutation and kernel bounds apply.

It follows that $\rho_2(R)\le8$. In quadratic type three split
four-spaces already give twelve independent quaternion-plane
quotient coordinates, and in the other families the first
$\lfloor h/2\rfloor$ planes give $2\lfloor h/2\rfloor$ of them.
Only linear or unitary dimension nine could remain. Use four
quaternion eights on four disjoint planes with one unused dimension.
Take their Sylow preimage $P$ in the central cover just obtained.
As in [Exceptional §4](Exceptional.md), $A=P\cap T$ has image of
dimension at least four in the eight-dimensional binary quotient
since $P/A$ embeds in $W$. The image on each quaternion plane
has dimension at most one by the unused coordinate. Thus all four
are active. Commuting with a suitable element supported on each
individual plane gives elements of $A\cap Z(P)$ mapping onto
the four independent central signs by the central lift argument
of Exceptional §4. The abelian 2-group $A\cap Z(P)$ therefore
has involution rank at least four, by counting the kernel and
image of squaring. Its involutions fill $T[2]$, so $P/A$ has
order at most two, impossible.
This proves the exclusion in D2.

## D3. The remaining cell systems

We give the argument for identifying a large simple component of
the rational centralizer. It is useful to separate the elementary
simplicity argument below from any external identification theorem.

In the remaining $E_6,E_7,E_8$ hosts the automorphism cases, including
the twisted row, are those of
[OddCoordinates §2](../../HighRank/outer/OddCoordinates.md),
[OddFour §§1–3](../../HighRank/outer/OddFour.md) and
[AlternatingTest §§3–4](../../HighRank/outer/AlternatingTest.md).
A graph label with a half-field action in split $E_6$ belongs to
the field case. The field exponent equal to the ground-field
degree in twisted $E_6$ represents the algebraic graph case already
excluded. For the identity use the entire group. In a field case,
after the inner change of coordinates of OddFour §3, the fixed
group contains the image of the ordinary group for the defining
map $\Phi$ with $\Phi^2$ the original defining map. The quotient
is abelian by central displacement on the fixed projective
preimage. In an inner-diagonal case, use the connected centralizer
of the toral representative and the rational frame of
[OddGeometry §§1–3](../../HighRank/outer/OddGeometry.md).
Its fixed image has soluble quotient in $C_J(v)$ by the subsystem
stabilizer check of [T16, Exceptional §2](../T16/Exceptional.md).
The possibilities for the subsystem, before folding, are

| Host | Full or field system | Nontrivial inner-diagonal subsystems |
| --- | --- | --- |
| $E_6,{}^2E_6$ | $E_6$ | $D_5,\ A_1+A_5$ |
| $E_7$ | $E_7$ | $E_6,\ A_1+D_6,\ A_7$ |
| $E_8$ | $E_8$ | $D_8,\ A_1+E_7$ |

To check the table use the node labels and Gram matrices in
RootMatrices §1. The highest-root coordinates on $E_6,E_7,E_8$
are $(1,2,2,3,2,1)$, $(2,2,3,4,3,2,1)$ and
$(2,3,4,6,5,4,3,2)$. By OddFour §1 the single negative node
has coefficient one or two. Delete that node and at coefficient
two adjoin the negative highest root, joined respectively to
$1,0,7$. The resulting diagrams give the table. Indeed for a positive
root $\beta$ of coefficient two at the deleted node, $-\beta$ is
the sum of the adjoined root $-\theta$ and a nonnegative combination
$\theta-\beta$ of retained simple roots.
This uses dominance of the highest root and the root raising
calculation of T16 §2. The diagram automorphism groups of the
listed subsystems and the kernel fixing their spans pointwise
have order at most two each, as used in the stabilizer check.
The rational root permutation preserves each irreducible
component since their sizes differ.

Write $b$ for the parameter of the resulting fixed system, the
original one except for a half-field case. On a connected piece
$\Delta$ use the group $Y$ generated by the positive and negative
rational root groups on that piece, in the actual matrices.
The descent has the form of a permutation $\gamma$ on roots
preserving positive directions and $b$th powering of parameters
with nonzero scalars. The cycles on the simples consist of
mutually nonadjacent nodes, of lengths one or two. The possible
nonidentity foldings are the reversal on $A_5,A_7$, the end swap
on $D_n$, and the reversal on $E_6$. The fixed cells and the
parabolic assertions we use are the initial calculations of
[T16, Chambers §§1–2](../T16/Chambers.md). We specify the
application to $Y$.

Let $U$ be the full rational positive group on $\Delta$.
Every root orbit is transported from a simple orbit by a fixed
Weyl word, by factoring the longest element with additive absolute
lengths. Thus even the nonsimple root orbits consist of commuting
directions. The paired positive and negative parameters can be
rescaled reciprocally as in OddGeometry §3. Each simple orbit
of size $d$ gives a rank-one pair over $\mathbf F_{b^d}$,
with a reflection representative in $Y$ by the usual product
of three signed additive letters. Thus $Y$ contains the full
fixed Weyl representatives and all the positive groups $U$.
The fixed torus normalizes $Y$. The fixed group on the system
is the product of this torus and the groups $Y$ of the connected
pieces by the cells. Distinct pieces commute, by the root
collection rules. The subgroup $B$ obtained by intersecting
the upper triangular group with $Y$ has the form $U T_Y$
for the corresponding torus intersection. Its double cosets
in $Y$ are the fixed Weyl cells: in the unique cell expression
all other factors already lie in $Y$, so the torus term is in
$T_Y$. In particular $U$ is Sylow at $p$ and $B=N_Y(U)$,
by transitivity on each cell of the base chamber and uniqueness
of the cell of size one. The center of $Y$ lies in $T_Y$ by
intersecting this normalizer with the opposite one. These
arguments survive quotient by any central subgroup in that torus.

A perfect subnormal subgroup in the fixed group lies in the
product of the $Y$ images since the remaining quotients are
soluble. To project it to the simple coordinates first divide
each factor by its center. A relation between commuting factors
can have only central components, by commuting it with each
factor. For $A_1$ the signed letters give the projective
special linear plane or a soluble group. This coordinate cannot
give $R$ by its sectional 2-rank in odd characteristic.
For the remaining connected factors D4 below proves simplicity
modulo center. Thus a quasisimple subnormal subgroup over $R$
projects onto a simple quotient $Y/Z(Y)$ and identifies $R$
with it. Subnormality after restricting to the product follows
by intersection of chains. A nontrivial projection exists
since the kernel is central in the product.

## D4. The connected factor, its Sylow center and simplicity

Let $\Delta$ now be a connected piece of rank $r\ge2$ in D3.
Let $N$ be its number of positive roots, with $\theta$ the unique
highest root. Then
$$
   |U|=b^N,\qquad |Z(U)|=b,\qquad |U/U'|=b^r.                 \tag{D2}
$$
These statements use the actual $p$-subgroups, unaffected by
central $p'$-quotients. In the height filtration of $U$ each
orbit of $d$ roots contributes $b^d$ parameters at its height,
by D3. In the associated graded group the commutator of root
directions with sum a root has coefficient $1$ or $-1$. This
is the simply laced two-term calculation of
[RootMatrices §§2–4](../../HighRank/outer/RootMatrices.md).
It applies also at three. Indeed the two roots have pairing
$-1$ and give the two-term string, transported to a simple
direction by a Weyl representative. No other positive mixed
combination is a root.

After extension of scalars from the field of order $b$, the
rational graded space of any one height gives the full direct
sum of the absolute root coordinates at that height. On an
orbit the vectors have coordinates $c_i u^{b^i}$ for
$0\le i<d$ with $c_i\ne0$, where $u$ ranges over the field
of order $b^d$. They span after extension because a linear
relation among those powers would be a polynomial of degree
less than $b^d$ vanishing at every element. The fixed vectors
already have dimension $d$ over the field of order $b$.
Thus the commutators from height one and height $j$ span
height $j+1$: after extension this follows by subtracting
a simple root from each nonsimple positive root, and rank
does not change on extension. These commutator values span
additively as well, since one argument may be multiplied
by any scalar of the field of order $b$. Lifting successively
through the heights gives the assertion about $U/U'$.

If a central element has first nonzero height below the highest,
its first layer commutes with the entire height-one space.
After extension this applies to every absolute simple root.
Any positive root $\beta\ne\theta$ can be raised by a simple
root $\alpha$, since otherwise it is dominant. For a fixed
$\alpha$ only the $\beta$ coordinate contributes to that
commutator at $\alpha+\beta$. Hence every coefficient below the
highest vanishes. The highest-root group is central and has
order $b$. This proves (D2).

The group $Y$ is perfect. Its signed simple orbit groups are
acted on by torus elements in $Y$ scaling the parameters by
nonidentity multipliers. In an orbit with field size at least
five use a square multiplier of that orbit. For a singleton at
three use a neighboring simple orbit: its coroot word acts by
an inverse parameter or inverse norm, with nontrivial value
available in either case. A singleton adjacent to a paired
orbit is adjacent to both nodes, so the exponent product is
the norm. The signed simple orbit groups therefore consist
of commutators, and their conjugates generate $Y$ by D3.

Let $A\triangleleft Y$ be proper. Since $Y$ is perfect and $B$
is soluble, $AB<Y$. It is a union of double cosets of $B$
and is a standard parabolic for a proper subset $I$ of the
relative nodes. Here is the needed extraction. A cell of a
reduced word is the product of its step cells. Its product
with its inverse contains the square of the first step cell
by canceling intervening inverse pairs. This square contains
the first step cell, since each panel has size $b^d+1>2$.
Removing that first representative from the word and
repeating shows that every node occurring in the word lies
in $AB$. This is the asserted parabolic description.

If $A\cap U\ne1$, its normality in $U$ puts a nonidentity
element of $Z(U)$ in $A$. Conjugating by the longest
representative gives a nonidentity element of $X_{-\theta}$.
Its Bruhat index is the reflection in $\theta$, by the
rank-one formula in the highest-root direction (the root
is fixed by $\gamma$). This reflection cannot belong to
the Weyl group on $I$, since $\theta$ has support on every
simple node. For example it moves a fundamental weight at
an omitted node whereas the retained subgroup fixes it.
This contradicts the cell description of $AB$. It follows
that $A\cap U=1$.

Let $Q_I$ be the positive radical on roots not supported on
$I$. It is normal in $AB$ by the grading calculation of T16
Chambers §2. Thus $[A,Q_I]\le A\cap U=1$. The conjugates
of $Q_I$ generate $Y$. Indeed on the invariant real space
the step reflections have as normals the orbit sums of simple
roots. The real span of the translates of any one of these
sums is the whole space, by reflecting successively along the
edges of the connected relative diagram. Therefore some Weyl
translate of it is outside the span of the nodes of $I$.
Choose its sign positive. The transported orbit of roots is
then wholly outside $I$, so the corresponding full rational
orbit group lies in $Q_I$. Apply this to each simple orbit
and its negative, using the representatives in $Y$.
Hence $A\le Z(Y)$, proving simplicity modulo center.

## D5. Order comparisons

By (D2) and the center of the classical Sylow $p$-subgroup,
$b=q$. The positive counts are

| System | $A_5$ | $A_7$ | $D_5$ | $D_6$ | $D_8$ | $E_6$ | $E_7$ | $E_8$ |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| $N$ | 15 | 28 | 20 | 30 | 56 | 36 | 63 | 120 |

The first two families use the difference roots and signed
pairs respectively. For the $E$ systems one can enumerate
the height-raising lists in [the check](checks.py). The
ordinary classical exponents for $R$ are $36,45,55$ in
linear and unitary dimensions $9,10,11$, $25$ in dimension
ten symplectic, and $36,42,49,56$ in quadratic dimensions
thirteen through sixteen. Thus only $E_6$ against dimension
nine or thirteen, and $D_8$ against dimension sixteen, remain.

In dimension nine the classical Sylow $p$-subgroup has an
abelian quotient of order at least $q^8$. In linear type
use the first superdiagonal. In unitary type use the upper
unitriangular group for an antidiagonal Hermitian basis,
projecting to the first four entries on the first
superdiagonal. These four additive entries are arbitrary
in the quadratic field. The first three are the short
elementary operations and the fourth is the first parameter
of the three-coordinate operation at the middle vector,
whose second parameter exists by trace surjectivity. The
upper group is Sylow by the order count of TypeAFactors
§2, or by removing the first pair and counting the line
radical at each step. This contradicts $|U/U'|=q^6$ for $E_6$.

For $E_6$ the torus calculation is particularly short. The
system is either full or on a subset of the simple nodes
after deletion in $E_7$, up to a subsystem choice of
positive chamber. The six simple coroots thus span a
primitive sublattice of the ambient cocharacter lattice.
Changing the subsystem simple basis by its Weyl group
does not affect this assertion. The group $Y$ contains
all the fixed points of this six-coordinate torus, by
the linked rank-one torus words on each orbit. There
are no additional torus elements in $Y$: over the split
field the subgroup on the six roots and this torus already
has the cell decomposition with that torus alone, by the
rank-one and triangular proof of RootMatrices §§3–5.
Thus $|T_Y|=(q-1)^6$ or $(q-1)^2(q^2-1)^2$ before dividing
by the center. A central element lies in $T_Y$ and its
simple character values are all one by its action on
every orbit group. The Cartan determinant three gives
$d=|Z(Y)|$ dividing three. The $p'$-part of $|Y/Z(Y)|$
is $|T_Y|/d$ times the sum of the cell sizes. Hence
$$
                  d\,|Y/Z(Y)|_{p'}\equiv 1\pmod p .
$$
But $2|{\rm P}\Omega_{13}(q)|_{p'}=\prod_{i=1}^6(q^{2i}-1)$
is also one modulo $p$. Equality would imply $p\mid(d-2)$,
impossible for $d=1,3$. This deals with the equal
defining-prime exponent of $E_6$ and type $B_6$.

## D6. The last subsystem

The $D_8$ row occurs only in $E_8$ at a nontrivial inner-diagonal
involution. The Cartan determinant one and the absence of a
diagram permutation make this an inner involution, by the
finite-element description in OddCoordinates §2. The
rational action on this subsystem in the aligned frame is split.
Indeed the $D_8$ root lattice has index two in the even unimodular
$E_8$ lattice by their determinants. In the coordinates of
the even-sum lattice of $D_8$, the three nonzero classes of
its dual modulo itself are the odd integral class and the two
half-integral classes distinguished by parity. This follows
from the pairings with $e_i\pm e_j$. The odd integral class
contains a vector of norm squared one, so the overlattice
must adjoin one half-integral class. The diagram interchange
of the two ends, a single-coordinate sign change, swaps those
two classes. It cannot preserve the overlattice. The aligned
root action does preserve it, being induced by an ambient Weyl
element. There is therefore no diagram twist.

The normalizer of a Sylow $p$-subgroup in $Y/Z(Y)$ modulo
that Sylow subgroup has exponent dividing $q-1$. Indeed its
torus comes from the ambient torus in the aligned frame. The
root permutation is trivial on a full-rank subsystem, hence
on the whole lattice. The torus endomorphism is just $q$th
powering. The normalizer statement follows from the unique
fixed chamber in D3.

For comparison the minus orthogonal space of dimension
sixteen has seven hyperbolic pairs and an anisotropic plane.
Take a norm-one rotation of order $q+1$ on this plane. It
has determinant one. Correct its spinor class if needed by
a scaling on a single hyperbolic pair, a product of two
reflections of prescribed norm classes. This leaves six
hyperbolic pairs fixed, so in the projective derived group
the order is still divisible by $q+1$. It normalizes the
standard Sylow $p$-subgroup on the flag of positive hyperbolic
lines: the triangular generators on pairs and their line
radicals with anisotropic parameter are preserved by the
scaling and the rotation. The Sylow calculation is
[OrthogonalGeometry §1](../../HighRank/balance/OrthogonalGeometry.md).
Its image modulo that Sylow subgroup still has order divisible
by $q+1$ since its order is prime to $p$. This excludes the
minus sign. Finally the opposite cell in the full $E_8$ group
has length $120$ and its upper group has order $q^{120}$.
The torus has order $(q-1)^8$ and the center is trivial,
giving $|J|>q^{240}$ as claimed.

## D7. Uniformity and scope

Only the supplied matrix carrier and the bounded fixed-point
and cell constructions of OddGeometry §5 and T16 Chambers §5
are used. The additional split extension in D2 has degree
bounded by $2^{20}$ over the common finite extension. Root lists
have at most 240 elements, height at most 29 in the displayed
systems, and at most eight simple directions. Scalar extension
in D4 uses the chosen common finite coordinate field. The
span and rank arguments are ordinary Gaussian elimination on
the listed roots, with the polynomial root bound over each
finite coefficient field. All subgroup comparisons are bounded
searches as in [I.1](../../OddOrder/01-arithmetic.tex). No
assertion about all finite groups of Lie type or arbitrary
fixed algebraic subgroups is required. The result leaves
(D1) available as a possible fixed component. It does not
claim a realization, or rule out any other kind of section.
