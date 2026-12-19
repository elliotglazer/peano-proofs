# Smaller dimensions by the rank-five comparison

## L1. Result and dependencies

In the setting of [Normalizer §1](Normalizer.md), replace N1.1 by
[N1.1–2](../T06/Numerical.md) and use the following parameters.

| Family | Field | $a$ | $d_0$ | $d_1$ |
| --- | --- | ---: | ---: | ---: |
| A | $q\ge5$ | 2 | 9 | 13 |
| A | $3$ | 2 | 11 | 15 |
| C | $q\ge7$ | 2 | 10 | 14 |
| C | $5$ | 2 | 12 | 16 |
| C | $3$ | 2 | 18 | 22 |
| O | $q\ge5$ | 4 | 17 | 25 |
| O | $3$ | 4 | 19 | 27 |

Again A includes both linear and unitary groups, C denotes symplectic,
and O denotes quadratic spaces of either type. The symbol $a$ here
measures a **single sign for propagation**. In C over three it is two,
even though the frames of [T06, Low D1](../T06/Low.md) there use
positions of size four.

**Claim.** For any occurrence with $d\ge d_1$ the canonical lift
centralizes the odd core of the corresponding involution centralizer
and is an actual component. No maximum or rank-one hypothesis is
required. Combining with Normalizer gives the stronger bound 18
in C at three. The other thresholds of the table are unchanged.

This claim uses the rank-five result of T06 Low D1–D5 with the same
literal input at every relevant component of the $X_i$ and proper
normalizer quotients. It does not use N1.3. It also uses the small
fixed-component test in [Fixed D1–D7](Fixed.md). We give the changes
to the argument of Normalizer explicitly.

## L2. The new eligible occurrences

In Normalizer §2 take all the occurrences at the new $d_0$. Assign
the odd subgroup $W(i)$ using a rank-five frame by taking the
intersections there on all rank-three subgroups of the frame and
generating by those intersections. The four-dimensional subgroup
of signs is either the full group of four positions or the even
products on five positions as specified in Low D1. Use only these
systems and the enlarged systems and matched diagonals in Low D1–D5.
By that result and [C1–C3](../T06/Completion.md), $W(i)$ is normalized
by $H_i$, equivariant and independent of all choices. It is determined
by **any rank-four subgroup** of the frame. The displacement inclusion
holds at every eligible occurrence.

The natural transport theorem of Normalizer §2 still holds for every
eligible simple label $R$. All eligible labels have dimension at least
nine. Use [T14, Blocks §§1–4](../T14/Blocks.md) at the alternating and
classical witnesses. In the exceptional or half case use Fixed D1,
since no eligible quadratic label has dimension sixteen. The defining
valuation of $R$ is at least 25 by the formulas in N2. This excludes
a literal host by N1.1. The exact same lifting argument through the
actual components and central kernels now applies. At a commuting
pair compare using the four-dimensional sign subgroups in place of
the six-dimensional ones of Normalizer (4). These subgroups can be
taken in the common component itself, using quaternion commutators
on individual positions even when only the even products are needed.
The images on either side fit the D1 systems by Low D5. The
uniqueness of involution lifting is used only through the central
odd kernels on the quasisimple groups, with a simultaneous Sylow
lift on the intervening preimage. Thus (4) holds with rank four.

We check the starting threshold under transport from $X_t$ to $Y$
in Normalizer §3. Both $d_0$ and $d_1$ in the table are preserved
from the source occurrence to its supporting host, in the sense that
meeting either bound implies meeting the corresponding bound in
the target row. For unchanged family and parameter this follows
from dimension. A field change to the **square** of the source
parameter on unchanged dimension can only lower the thresholds.
For a graph case from C or O to A compare the rows at the same
parameter. For a doubling into the same family the largest target
thresholds occur at three, which also covers the change from 25
to five. The respective checks at the change from nine to three are
$$
  2\cdot9\ge11,\quad 2\cdot10\ge18,\quad 2\cdot17\ge19,
  \qquad
  2\cdot13\ge15,\quad 2\cdot14\ge22,\quad 2\cdot25\ge27.
$$
Unitary and linear are one family for these comparisons.
A doubling from A to C or O has unchanged parameter by
[TypeAFactors §3](../../HighRank/outer/TypeAFactors.md).
At three use $22\ge19,18$ and $30\ge27,22$, elsewhere
$18\ge17,12$ and $26\ge25,16$. These exhaust the changes of
family, and a diagonal uses two copies of the source row.

## L3. Producing all the small actions

Suppose $W(t)\ne1$. Use $N,Q,Y,L,J,n$ and goodness as in
Normalizer §3. On the starting label take a single sign of
size $a$, also in the even-five rows and in C over three. Such a sign
is an actual quaternion commutator by [E2](Exchange.md). It need not
be a word of the chosen frame. Its complement has dimension at least
$d_0+a$, so on that complement the four-dimensional sign system
of L2 with a nonzero spare summand exists. In O over three the
residual in a four system still has dimension at least three.
Use the complementary component for (4), comparing to the frame on
the starting component with this small block included in the spare
space. This makes the single sign good. On $J$ the support is
of size $a_J$ or $2a_J$ by the table in Normalizer §2, using the
propagation size of L1 in the family of $J$. It is split in O.
This includes the two possible graph cases from O and C to A.

For nested supports of total dimension at most $2a_J$ the common
complement in $J$ has dimension at least $n-2a_J\ge d_0$ by L2.
It therefore carries exactly the same rank-four comparison.
Each small support has dimension strictly less than $n/2$.
The construction of a pure basic sign, and then the determinant,
spinor and commutation checks of Normalizer §§3–4, give (6) with
the present propagation sizes. In particular the identity action,
a two-space or four-space in A or C, and a split four-space
or split eight-space in O all suffice, regardless of other
components of the acting involution.

## L4. The largest fixed block at an arbitrary involution

For $b\in N$ of order two use the same $F,X,U,R,h,k=p^e$
as in Normalizer §5. The largest fixed block now satisfies
$$
   h\ge7\ \text{in A}, \qquad h\ge8\ \text{in C},
                        \qquad h\ge13\ \text{in O}.             \tag{L1}
$$
If $k=3$, these improve respectively to $8,12,14$.
Indeed, at the parameter of $J$ take at least half the dimension
on a split, rounded up to the next even dimension as necessary
for C. In a dual or nonsplit case take exactly half, with
the parameter equal to the original one or its square. A C or O
host giving A in such a case also satisfies these inequalities.
A field descent from nine to three preserves the whole dimension.
A graph operation in A gives O or C on the whole space.
An interchange takes the entire coordinate. This verifies (L1)
including small field changes. The natural fixed table used
here is on $J$, whose degree meets the thresholds of TypeAFactors §3.

Apply E2 to this $R$ and use the same generating list $\mathcal I$
in $T$ as in Normalizer §5. Their small actions on $J$ meet L3.
Thus the proof of (8) by odd generation applies unchanged.
For the component over the complementary block at $i\in\mathcal I$
we now have
$$
 h_0=h-a_R\ge 5,\ 6,\ 9
                 \quad\text{in A, C, O respectively}.         \tag{L2}
$$
These special blocks are perfect and simple modulo scalars.
They are subnormal in the centralizer up to the eigenspace
stabilizer just as in Normalizer. Thus $T$ projects into the
layer of $X$ and $O_2(X)\le F_1$. If a component is missing
from $F_1$ we again have a simple coordinate $J_1$ with section
$R$ and, for each $i$, a canonical lift over $R_0$ in $C_{J_1}(i)$.
We give the characteristic and generation tests at these dimensions.

## L5. Exclusion of a wrong characteristic

The valuation of $R$ at $p$ in A or O is at least 21. In C it is
at least 16, which suffices by N1.2 when $p\ge5$. At $p=3$ it
is at least 32 by the improvement at $k=3$. This excludes all
literal hosts. The factor five in $R$ excludes the odd half
case. The inner mark test in Normalizer §6 applies to $R_0$
using N3 at (L2). Explicitly the negative block has size two
in A or C at $k\ge5$, four at three. In O take the split
four-space at $k\ge5$ and a split eight-space at three.
The latter fits since the full space has dimension at least
ten there. If the negative block is a four-space of determinant
matrices use one plane group as in N3. In each case the block
group used is perfect with a nontrivial projective central
sign, and a proper complement remains. This excludes alternating,
even Lie and projective-line hosts.

For exceptional groups in another characteristic,
$\rho_p(R)>13$ suffices by [SmallFields §2](../../HighRank/outer/SmallFields.md).
Using the shear dimensions of Fixed D1, this holds throughout (L1)
except possibly at $h=7$ in A and $h=8$ in C with $p\ge5$.
Here is an abelian-index test for these residual cases.

Every $p$-subgroup of an exceptional host of other characteristic
has an abelian subgroup of index at most $p^2$, for $p\ge5$.
Indeed in the split extension of [Exceptional §2](Exceptional.md)
take field size $w\equiv1\bmod p^3$, possible by extension of
degree at most $p^3$. The Weyl order has valuation at most two
by the order $240\cdot126\cdot2^5\,6!$ there and the small
orders of Fixed D2. The cell sum therefore has the same $p$-part
as the Weyl order. Thus a Sylow subgroup lies up to conjugacy
in the torus normalizer. This proves the assertion there by
the torus intersection. It descends to every $p$-subgroup of
every section by taking a Sylow subgroup in the preimage, then
taking the image of that abelian subgroup.

Each of the residual groups $R$ contains a $p$-group with no
such abelian subgroup. For a linear space use upper unitriangular
three-block matrices of block sizes $1,h-2,1$. On their quotient
by the top-right entry the commutator pairing is
$(u,v),(u',v')\mapsto uv'-u'v$ on rows and columns, alternating
nondegenerate of dimension $2(h-2)$ over the field of size $k$.
In the formed cases use a hyperbolic pair and its perpendicular
middle space $V$. Take the form matrix with outside cross entries
$1,\epsilon$ and middle Gram matrix $H$, where $\epsilon=1$
in the unitary case and $-1$ in the symplectic case, and use
$*$ for conjugate transpose or transpose. Upper unitriangular
matrices with successive blocks $-\epsilon v^*H,v$ have top-right entry
$z$ with
$$
                 z^*+\epsilon z=-v^*Hv .
$$
All $v$ occur. This follows by direct substitution or taking
$z=-\epsilon v^*Hv/2$. The commutator on $V$ is
$\epsilon(w^*Hv-v^*Hw)$. In the alternating case it is twice a
nondegenerate alternating form up to sign. In unitary type
it is nondegenerate over the field of size $k$ with values in
the trace-zero line, since for nonzero $v$ the values of
$v^*Hw$ fill the quadratic field. Its dimensions are respectively
$h-2$ and $2(h-2)$ over the field of size $k$. These groups map
injectively under scalar projection. The image of an abelian
subgroup in each pairing space has totally isotropic linear span.
Its order is therefore at most $k$ to half the pairing dimension.
The index is at least $k^5$ in A or $k^3$ in C, a contradiction.

For a classical host in a different characteristic use T14 Blocks
§§2–3 on the fixed label $R_0$ for $h_0\ge9$. In A or C of
dimension six through eight use the section
$\operatorname{PSL}_2(k^3)$ as in Normalizer §6, by restriction
of scalars and the trace of the determinant form if needed.
The degree bound is at least thirteen in another characteristic.
In A of dimension five the parameter is at least five by L4.
Use the same construction with $k^2$ on four coordinates.
The bound is then at least twelve by [Orders §5](../../HighRank/projective/45-orders.md).
As before it applies first to the whole host and then to the
contributing natural block in the fixed group of the inner
involution. The latter group is obtained by the ordinary matrix
centralizer, up to the soluble factors of T14 Blocks §3. Its
contributing block is simple modulo scalars. At degree twelve
it has sectional rank in its own characteristic at least
$\binom52=10$ even for the minus space. At degree thirteen
and above use $\binom62=15$. These exceed respectively
$5+\lfloor5/2\rfloor$ and $8+\lfloor8/2\rfloor$, the bounds
from the $R_0$ coordinates in the other characteristic.
This proves the required characteristic assertion.

## L6. Generation and return

In characteristic $p$ a classical $J_1$ has degree at least four,
since $R$ has sectional 2-rank at least six by the three separate
quaternion planes, or two determinant spaces in O. A quadratic
index starts at degree seven. Thus [E3](Exchange.md) applies
in all the classical and ordinary exceptional cases.

The complement of both exchange blocks in $R$ has dimension
at least three in A, four in C and five in O. A single
nonidentity $p$-element there suffices. Take an elementary
addition, a unitary or symplectic transvection or the elementary
plane operation on the left of a split determinant four-space.
The latter exists even in a quadratic five-space by its two
hyperbolic pairs. These elements lie in the special or derived
group and survive projection. They commute with $B$ in $R$.
The map $T/O(T)\to R$ has central 2-kernel, so the chosen
$p$-element lifts uniquely as a $p$-element and stays fixed
by $B$. Lift again in $C_T(B)$ by parity on the odd fiber
and take the $p$-part of the lifted element. Its image in
$J_1$ remains nontrivial since the kernel of $T\to J_1$ lies
in the kernel of $T\to R$, by normality and perfectness as
in Normalizer §5. The cyclic subgroup it generates is the
nonidentity $B$-invariant $p$-group required by E3.
Consequently no component is missing, and the canonical lists
in $F$ and $H_b$ agree as in Normalizer §7.

For the last conjugation check only blocks on the already
known $J$ need comparison. When $h\ge9$ use T14 Blocks.
At $h=7,8$ there is no quadratic source. For a single block
or a diagonal there is only an automorphism of the same A or
C label to consider. On a pair of nondegenerate summands the
other block has the same type and parameter, of dimension
at most $h$. If the dimension is smaller then even its entire
linear or isometry group has smaller defining part by the
counts of TypeAFactors §2, which also count the small groups
before scalar or special projection. Thus only another block
of the same dimension can occur. The natural automorphism
descriptions of [FixedInvolutions §1](../../HighRank/outer/FixedInvolutions.md)
apply also in these A and C dimensions. This proves that
the conjugated signs still satisfy L3. The argument of
Normalizer §7 now gives $W(t)=1$ and hence the claim.

The bounds on masks, paths, maps and lifts of Normalizer §8 apply.
The extra field of L5 has degree at most $p^3$ over the split
field, and the parameters of the three-block matrices use the
given fields. Isotropy and ranks use Gaussian elimination. The
numerical checks require only the two threshold columns and
the field alternatives of TypeAFactors. In particular the
application of $K_C(G)$ is still only to simple sections pulled
back inside a proper centralizer or the proper normalizer $N$.
