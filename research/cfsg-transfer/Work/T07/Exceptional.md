# Six quaternion planes and exceptional hosts

## 1. Statement

Let $R$ be an odd classical simple quotient in natural dimension $h$,
with parameter $q=p^f$. Assume $h\ge12$ in linear, unitary or symplectic
type, or $h\ge17$ in quadratic type. Then an indexed exceptional or half
group $J$ of the pinned catalogue **has no quasisimple subgroup over $R$**.
Consequently no $C_J(v)/O(C_J(v))$, for an automorphism of $J$ of order
dividing two, has a component over $R$. This includes the identity and the
two small derived groups of the specification.

The subgroup assertion is stronger than the fixed-group assertion in
odd characteristic. We do not claim that every subquotient in that
characteristic lifts centrally. The only fixed-group input for the last
deduction is [MarkedAction §§3–6](../../HighRank/outer/MarkedAction.md)
at odd exceptional indices with a factor five, as detailed in §6.
The powers of two in the proof use an actual split torus in the indexed
matrix construction.

## 2. The Weyl action to be used

Write $\rho_\ell$ for elementary abelian sectional rank at $\ell$.
In characteristic different from $p$ the bound
$\rho_p(J)\le13$ of [SmallFields §2](../../HighRank/outer/SmallFields.md)
suffices. In $R$ the following $p$-groups survive scalar projection.
On disjoint six-sets of coordinates in the linear case use rectangular
additions of rank $36f$. On six hyperbolic pairs use skew-Hermitian
or symmetric additions of rank $36f,21f$ respectively in unitary or
symplectic type. On eight hyperbolic pairs in the quadratic case
use alternating additions of rank $28f$. They lie in the derived isometry
group by writing a two-coordinate addition as a commutator with the sign
on one hyperbolic pair. These are the shear calculations of
[MarkedHosts §2](../../HighRank/lifting/MarkedHosts.md).
This excludes even sections $R$ in the different-characteristic case.
Hence we may suppose $J$ has characteristic $p$.

The split matrix group over a suitable finite extension contains a
central preimage of $J$. Indeed [IntegralSaturation §3](../../HighRank/outer/IntegralSaturation.md)
places the fixed group $H$ in the split group and
[FixedCells §4](../../HighRank/outer/FixedCells.md) uses $J=H'/Z(H')$.
For a quasisimple subgroup over $R$ take the terminal derived subgroup
of its preimage in $H'$. This gives a perfect subgroup $D$ mapping
onto $R$ with **central** kernel. To see centrality, an element mapping
centrally in the quasisimple group has central commutators with $D$.
Those commutators define a homomorphism out of $D$, hence vanish.

By [SmallFields §2](../../HighRank/outer/SmallFields.md) enlarge the
finite field of the split group to order $w\equiv1\bmod 2^{20}$. Its
torus $T$ with the simple reflection representatives generates a
group mapping onto the Weyl group $\mathcal W$ with kernel $T$.
This follows from the letter calculation of
[RootMatrices §§3–5](../../HighRank/outer/RootMatrices.md), including
independence of the simple-coroot torus coordinates. The full split
group has order
$$
   w^{|\Phi^+|}(w-1)^r \sum_{\sigma\in\mathcal W}w^{|I(\sigma)|}
$$
where $r$ is the absolute rank. The sum has the same 2-part as
$|\mathcal W|$ by the displayed congruence and $v_2(|\mathcal W|)\le19$
as in SmallFields. Thus each 2-subgroup under discussion can be conjugated
into this torus normalizer. The same conclusions hold for every separate
choice of 2-subgroup. No simultaneous conjugacy is required.

For absolute ranks at most four, $r+\rho_2(\mathcal W)\le10$.
Indeed reduction modulo three on integral matrices is injective on a
Sylow 2-subgroup, by the first congruence in SmallFields §2, and
[SeveralTests §2](../../HighRank/outer/SeveralTests.md) gives
$\rho_2(\operatorname{GL}_r(3))\le r+\lfloor r/2\rfloor$.
Subadditivity in the torus normalizer would give $\rho_2(R)\le10$.
But §4 below gives $\rho_2(R)\ge12$ and §5 gives $16$ in place of
$12$ for quadratic groups. This leaves absolute types $E_6,E_7,E_8$.

Use the simple roots of $E_8$ in
[MarkedHosts §3](../../HighRank/lifting/MarkedHosts.md), with lattice
$\Lambda$. Each of the two smaller diagrams is a subdiagram, so its
simple-coroot lattice modulo two injects into $\Lambda/2\Lambda$ by
the corresponding subset of the basis. The torus involutions identify
equivariantly with these binary coordinates, by $h_i(-1)$ and the
reflection formula on the dual lattice of characters in RootMatrices §3.
In particular a subspace of $T[2]$ fixed pointwise by a Weyl subgroup
gives a subspace of the same dimension fixed pointwise in
$\Lambda/2\Lambda$. We use two elementary bounds from the lattice
argument, recalling their checks here.

* $\rho_2(\mathcal W)\le8$. The lattice has $240$ roots, the $112$
  signed pairs and $128$ half-signs with even minus parity. The roots
  perpendicular to $e_1-e_2$ are the two signs of $e_1+e_2$, sixty
  signed pairs on the last six positions and sixty-four half-signs.
  These form a connected system. The simultaneous perpendicular system
  for $e_1-e_2,e_1+e_2$ consists of the signed pairs on the last six
  positions. The root transitivity and point stabilizer calculation of
  MarkedHosts §3 therefore gives order $240\cdot126\cdot2^5\,6!$
  for the full Weyl group. Its 2-valuation is fourteen, the same as
  that of its subgroup of all even signed permutations on eight
  coordinates. A Sylow subgroup thus acts faithfully on sixteen signed
  positions. Apply [SeveralTests (1)](../../HighRank/outer/SeveralTests.md)
  with degree sixteen.
* Reduction on $\Lambda/2\Lambda$ has kernel of order at most two.
  Two congruent roots differ by twice a lattice element. A nonzero
  difference has squared length at least eight, attaining this value
  only for opposite roots. Thus an element of the kernel takes each
  simple root to its positive or negative. The signs agree along
  the diagram by preservation of the pairings. The lattice is even
  and unimodular by its simple Gram matrix, so the binary space of
  dimension eight carries the quadratic form $Q(x)=(x,x)/2\bmod2$
  with nonsingular polar form. The Weyl action preserves $Q$.

## 3. The pointwise stabilizer count

For a 2-subgroup of $\mathcal W$ fixing a subspace of dimension $c$
pointwise in the binary lattice, the following are upper bounds for
its order exponent at two.

| $c$ | 4 | 5 | 6 | 7 | 8 |
| --- | ---: | ---: | ---: | ---: | ---: |
| bound | 8 | 5 | 3 | 2 | 1 |

Here is a proof including the possibly nonsingular radical of the
restricted quadratic form. Denote the fixed subspace by $U$, its
**polar** radical by $B$, and $b=\dim B$. Fix a complement of $B$ in
$U$. The complement is polar-nondegenerate and can be split off.
On its perpendicular, choose a symplectic decomposition into $B$,
a polar-nondegenerate $H$ of dimension $e=8-c-b$, and an isotropic
dual of $B$ for the polar form. In particular $e$ is even and
$0\le b\le\min(c,8-c)$.

The action on $B^\perp/B$ in this perpendicular space has order
exponent at most $e^2/4$. Indeed, the full symplectic group in
dimension $e$ has that exponent, by the recursive count of first
pairs $(2^e-1)2^{e-1}$ in symplectic bases. For the kernel of this
action the images of the vectors of a basis of $H$ have at most
$2^{be}$ choices, by adding elements of $B$. In the further pointwise
stabilizer of $H$, the action adds elements of $B$ to the dual basis
by a symmetric matrix $M$ of size $b$, using polar preservation.
Write $\lambda_i=Q(u_i)$ in the chosen basis $u_1,\dots,u_b$ of $B$.
The quadratic equations for the dual vectors are
$$
                    M_{jj}=\sum_i\lambda_i M_{ij}.
$$
Choose the basis so that the linear form $Q|_B$ is zero or its first
coordinate. At most one diagonal entry is free after specifying the
off-diagonal entries. The additional order exponent is therefore at
most $b(b-1)/2+\mathbf 1_{b>0}$. Including the Weyl kernel gives
$$
            1+e^2/4+be+b(b-1)/2+\mathbf 1_{b>0}.                \tag{1}
$$
For $c=4$ the possibilities $b=0,2,4$ give $5,8,8$.
For $c=5$ the possibilities $b=1,3$ give $5,5$.
At $c=6$ they give $2,3$, and at $7,8$ only one value is possible.
This proves the table.

## 4. Six separate quaternion planes

In the first three families choose six disjoint planes carrying
$\operatorname{SL}_2(q)$. In unitary type the alternating Gram matrix
times a nonzero trace-zero scalar is Hermitian. In each plane take the
quaternion eight of [MarkedClassical §1](../../HighRank/lifting/MarkedClassical.md).
The resulting subgroup $D_0$ of $R$ is a direct product of six quaternion
eights modulo at most the simultaneous central sign. The relation
can occur only when there is no unused coordinate. Put $V$ equal to
the product of the six quotients by their centers. Then $V$ has rank
twelve and $\ker(D_0\to V)$ has rank at least five. The kernel is
central.

Take a Sylow 2-subgroup $P$ of the full preimage of $D_0$ in $D$,
so $P\to D_0$ is onto with central kernel. The full preimage $C$
in $P$ of $\ker(D_0\to V)$ is central in $P$. Indeed lifts $x,y$
of two generators on one plane have $x^2,y^2,[x,y]$ equal modulo
the central kernel. Hence $[x,y]$ commutes with both, is an involution
by $[x^2,y]=1$, and commutes with all the other lifts since each
alters $x,y$ by central elements. These commutators cover all the
central signs. This argument applies unchanged to the eight quaternion
factors in §5.

Conjugate $P$ into the normalizer of §2 and put $A=P\cap T$,
$a=\dim(\operatorname{im}(A\to V))$,
$c=\dim ((A\cap C)[2])$. Since $P/A$ embeds in $\mathcal W$,
$a\ge12-8=4$. Commutativity of $A$ implies that on each quaternion
plane its image has dimension at most one. Indeed a noncommuting pair
on a plane gives a nontrivial commutator sign there. When there
is a simultaneous scalar relation one must rule out cancellation
between planes. For that purpose the following detail is essential.

If the dimension on some plane is two, pull back to the space
$\bar A=\operatorname{im}(A\to V)$ the alternating commutator form
of each plane. Commutativity modulo the sole possible scalar relation
says all six forms are equal. If nonzero, their radicals are the kernels
of the six surjective projections onto the planes. They would then all
have the same kernel, whose intersection is zero, giving $a=2$.
This contradicts $a\ge4$. Thus all projections are lines or zero,
also in the scalar case.

Consequently $a\le6$. Each active plane provides an element of
$A\cap C$ mapping to its own central sign. Indeed take an element of
$A$ nonzero there and commute it with a lift supported on just that
plane not commuting on the plane. The commutator belongs to $A$ by
normality and to $C$ by projection. There are at least $a$ active
planes and only the simultaneous relation on all six is possible.
The rank of an elementary quotient of an abelian 2-group is at most
its involution rank, by counting the kernel and image of squaring.
Thus $c\ge\min(a,5)$. The group $P/A$ fixes this $c$-space of
torus involutions pointwise and satisfies
$$
        \log_2 |P/A|\ \ge\ 12-a+\max(5-c,0).
$$
Indeed its quotient on $V/\bar A$ has rank $12-a$ and its kernel
contains $C/(A\cap C)$. For $c=4$ the lower bound is nine, exceeding
eight in §3. For $c\ge5$ it is at least six, exceeding five.
This is a contradiction.

## 5. Four split determinant spaces

In a quadratic space of dimension at least seventeen take four split
four-spaces with a nonzero unused complement. There are at least
eight hyperbolic pairs, including in the even nonsplit case. In each
four-space use the determinant on two-by-two matrices and the two
commuting special linear groups acting by left multiplication and
inverse right multiplication. These actions lie in the derived
isometry group since the special linear groups are generated by
odd-order additions and the isometry abelianization has exponent
two. Their centers on that space have the same central sign.
Use a quaternion eight in each. The product $D_0$ projects onto
$V$ of rank sixteen by killing the quaternion centers. The only
relations on these centers identify the two of each four-space.
This follows by applying a scalar left-right product first to the
identity and then to every matrix, and using the nonzero complement.

Use $P,C,A,a,c$ as in §4, with this $D_0,V$. In each four-space
the two binary planes together have the nondegenerate alternating
commutator form given by the sum of the two plane forms. Commutativity
of $A$ makes its projection isotropic for this form. In particular
its dimension is at most two there. Hence $8\ge a\ge16-8=8$.
All four projections have dimension two, and $\bar A$ is the direct
sum of these four isotropic spaces. A commutator with an element
supported in each four-space supplies its central sign in $A\cap C$
as in §4. Thus $c\ge4$. By §3 and $|P/A|\ge2^8$ equality holds,
$c=4$, $C\le A$ and $\dim C[2]=4$.

There are eight commutator involutions in $C$, one from each
quaternion group. The first in each pair gives four independent
ones by projection to the four separate signs. Since $C[2]$ has
dimension four, the two commutator involutions of each pair are
**equal in the cover**. This conclusion holds for every chosen
decomposition and every such quaternion construction. No splitting
of a central extension of the isometry group is being used.

To see the contradiction, take sixteen mutually orthogonal vectors
of norm one spanning the chosen split sixteen-space. Such a basis
on each split four-space is given by the identity matrix and $i,j,ij$
in the determinant model, for the two quaternion generators $i,j$
of MarkedClassical §1. Their norms are one and they are perpendicular
by the trace pairing, using $i^2=j^2=-I$ and $ij=-ji$.
Every four coordinate lines therefore give another split determinant
space with the same description. Any two signs negating exactly
two of the sixteen coordinates are supported together inside such
a four-space. Complete it by three more coordinate four-spaces.
On that first four-space the six signs are conjugations by $i,j,ij$
and their negatives, since conjugation fixes the identity and its
own axis and negates the other two. They all commute **in every
choice of lifts** to $D$. Here are the checks for this last assertion.

The left and right special linear groups commute after projection
to $R$. Their cross-commutator pairing in $D$ lands in its central
kernel and is a homomorphism in each argument. On the quaternion
elements it vanishes, since each special linear group is generated
by elements of odd order and the quaternion elements have 2-power
order. Only this restriction of the pairing is needed. Therefore the
lifts of the two conjugations by $i,j$ have commutator the product
of the two quaternion commutator signs, which is one by the preceding
equality. The lift of the central sign on that four-space is central
on the preimage of the quaternion product by the argument for $C$
in §4. All the other conjugations and their negatives are obtained
up to central factors from these three lifts. As the kernel to $R$
is central, the commutation conclusion is independent of the choices.

The coordinate two-signs generate an elementary abelian subgroup of
rank fifteen in $R$, since the unused complement prevents a projective
scalar relation. Its preimage in $D$ is abelian by the pairwise check.
Conjugate a Sylow 2-subgroup $P_1$ of this preimage into the normalizer,
and put $A_1=P_1\cap T$. By $\rho_2(\mathcal W)\le8$ the image of
$A_1$ on that elementary quotient has rank at least seven.
As $P_1$ is abelian it centralizes $A_1[2]$. Now §3 bounds
$|P_1/A_1|\le 2^2$, whereas $A_1$ itself has rank at most eight
by the torus coordinates. This cannot account for rank fifteen.

## 6. The application and bounds

Every $R$ here has order divisible by five. In characteristic five
use its unipotent subgroup. Otherwise use the degree-four factor
$q^4-1$ in the natural orders, with the degree-two factor also
available to absorb the full scalar divisor in linear and unitary
type. See [TypeAFactors §2](../../HighRank/outer/TypeAFactors.md).
A component over $R$ in the quotient by the odd core of a fixed
group would give a section $R$ of the host and hence force its
characteristic to be $p$ by §2. At this odd exceptional host the
fixed-group assertion of MarkedAction gives an actual quasisimple
subgroup over $R$, since the order of the host is divisible by
five. This contradicts §§4–5. Equivalently the subgroup exclusion
can be used directly whenever the canonical lift is already known
to be quasisimple.

For finite-table transfer, every preimage and Sylow choice occurs
in the given matrices or the specified extension in SmallFields.
The latter may use extension degree at most $2^{20}$ over the finite
field already provided by IntegralSaturation, by the order of its
field size modulo $2^{20}$. The Weyl calculation uses eight rational
coordinates with denominators at most two on the displayed lattice
generators. The binary subspaces and rank comparisons in §§3–5
have dimensions at most sixteen independently of the input table.
The notation $\log_2$ above is just the exponent of an exact power
of two. All remaining searches are bounded by subgroup masks,
finite bases, element tuples and maps of the supplied groups, using
[I.1](../../OddOrder/01-arithmetic.tex). In particular no search
over central covers is required.
