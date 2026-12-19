# Lowering the natural block test

## 1. Statement

Let $R=S(V)$ be the quotient of the special linear, special unitary, symplectic, or derived orthogonal group by its center. Write $h=\dim V\ge9$ and $q=p^f$ for the odd field parameter, so that the unitary coefficient field has size $q^2$. Let $J$ be a nonabelian simple table and $\alpha$ an automorphism of order dividing two. Consider the assertion

$$
                 R\text{ occurs as a composition factor of } C_J(\alpha).
                 \tag{1}
$$

The following assertions hold uniformly in $I\Sigma_1$.

1. If $J$ has an alternating or classical index, (1) forces a classical index of characteristic $p$. The factor is the natural special block of [TypeAFactors §3](../../HighRank/outer/TypeAFactors.md) in precisely the family, dimension, parameter and quadratic type of $R$, including the whole block for the identity. Its ambient natural dimension is at least $h$ and its ambient parameter is one of $q,\sqrt q,q^2$. The projective identification is semilinear up to similitude, allowing a linear dual. There is no split eight-space ambiguity.
2. For (1) with any exceptional or half index, an exclusion by sectional ranks holds at $h\ge18$ for linear, unitary or symplectic groups, and $h\ge19$ for quadratic spaces. An additional argument is needed below those thresholds.
3. For a literal presentation at an arbitrary index, §5 gives separate sufficient conditions for exclusion. In linear, unitary and symplectic dimensions at least 12 and quadratic dimensions at least 17 one may use an upper bound $|J|\le3^{78}/4$ or the bound $v_p(|J|)<36$. One may instead use a faithful binary representation of degree at most 248. None of these numerical assertions about a presentation is implied by its name.

The same results apply to a component of $C_J(\alpha)/O_{2'}(C_J(\alpha))$ with simple quotient $R$, by subnormality and lifting a composition series. Parts 1–3 concern precisely the test in [NaturalSections §§1–3](../../HighRank/lifting/NaturalSections.md) **excluding** the separate assertion about outer groups. For the layer use [FixedAction §8](../../HighRank/outer/FixedAction.md) and [LocalTransfer §§1–2](../../HighRank/outer/LocalTransfer.md). A proof ruling out a quasisimple subgroup in an exceptional host would additionally need to account for the odd kernel before being used for (1).

## 2. Useful sections of the source

For a prime $s$, let $\rho_s$ be the largest rank of an elementary abelian $s$-section. We use [SeveralTests §2](../../HighRank/outer/SeveralTests.md), which bounds $\rho_s(\mathfrak S_e)$ by $\lfloor e/s\rfloor$ by induction on orbits of a central element, and $\rho_s(\mathrm{GL}_e(k))$ by $e+\lfloor e/s\rfloor$ when $\mathrm{char}(k)\ne s$ by the monomial argument. These bounds apply to sections since their upper terms pull back.

First $\rho_2(R)\ge8$. In the three nonquadratic families take quaternion eights on $\lfloor h/2\rfloor$ disjoint planes, dividing by all their centers. In the unitary plane one can multiply an alternating matrix by a trace-zero scalar to obtain the Hermitian form preserved by the ground-field $\mathrm{SL}_2$. The scalar kernel of the product is contained in the centers. For a quadratic space use two split four-spaces in the Witt decomposition. Each gives two quaternion eights by the determinant model in [SmallFields §3](../../HighRank/outer/SmallFields.md). The two $\mathrm{SL}_2$ actions lie in the derived group even for $q=3$ by inverting the two elementary directions with conjugation by $\mathrm{diag}(-1,1)$ on the matrix space. Again the scalar kernel lies inside the product of the four centers.

Second $R$ has a section $\mathrm{PSL}_2(q^4)$. In linear type restrict scalars from two dimensions over $\mathbf F_{q^4}$ to eight dimensions, using the identity elsewhere. In symplectic type use this restriction with the trace of the determinant pairing, alternating and nonsingular by nondegeneracy of the trace pairing. In unitary type restrict the two dimensions to four over $\mathbf F_{q^2}$, on the first totally isotropic summand of four pairs, and use the inverse adjoint on the partner. In quadratic type use the following construction with $a=2$.

Take $k=\mathbf F_{q^a}$, $L=\mathbf F_{q^{2a}}$, with $\sigma$ the nontrivial $k$-automorphism of $L$. On the Hermitian $2$ by $2$ matrices over $L$ the determinant $xy-z z^\sigma$ is a nonsingular quadratic form over $k$ of dimension four. The action $X\mapsto gX(g^\sigma)^{\mathsf T}$ of $\mathrm{SL}_2(L)$ has kernel $\{\pm I\}$. Indeed the matrices $vv^{\sigma\mathsf T}$ force preservation of every $L$-line by a kernel element. Trace the determinant from $k$ to $\mathbf F_q$. Its polar form remains nonsingular by testing all $k$-multiples in the second argument. This gives dimension $4a$ and embeds in any nonsingular quadratic space of dimension at least $4a+1$ by choosing the complement with the required determinant class. The finite-field assertion follows by orthogonal diagonalization, splitting a hyperbolic pair in dimension at least three by the two sets of squares, and the binary norm-plane description. Equivalently, a binary diagonal form represents every nonzero prescribed value by the same two-set intersection, so one can successively fix the first coefficient to one and leave the determinant class on the last line. The image lies in the derived isometry group by perfectness. In the other three constructions special membership also follows by perfectness or the determinant. Passing to scalars loses at most a central kernel, giving the stated section in all four cases.

The same constructions with six in place of four in the field exponent work at $h\ge12$ for linear, unitary and symplectic groups. For unitary type use six pairs. In quadratic dimension at least 13 take $a=3$. Thus in all these ranges we have a section $\mathrm{PSL}_2(q^6)$.

## 3. Alternating and classical hosts

If $R=A_j$, even products of $\lfloor j/2\rfloor$ disjoint transpositions and the preceding matrix bound give $j\le3h+3$. But the orders in [TypeAFactors §2](../../HighRank/outer/TypeAFactors.md) imply

$$
                \frac{j}{p-1}\ \ge\ v_p(j!)\
                \ge\ f h(h-2)/4.
$$

Since $h(h-2)/2>3h+3$ from $h=9$ this is impossible. At an alternating host of degree at least eight only alternating nonabelian composition factors occur, by the action on transposition pairs and spare letters in [Alternating §1](../../B5/Alternating.md). Smaller hosts have insufficient sectional 2-rank.

For a matrix host or block of characteristic $u\ne p$ the section $\mathrm{PSL}_2(q^4)$ and [Orders §5](../../HighRank/projective/45-orders.md) force its degree $e$ to be at least $(q^4-1)/2\ge40$. The lemma there applies to a **section** in arbitrary nondefining characteristic, accounting for the kernel in a least preimage. It is used here on the actual general linear group over its finite coefficient field. In particular, if the initial host has a different characteristic, its natural dimension already exceeds the thresholds of [EvenFactors §§2–4](../../HighRank/outer/EvenFactors.md) or TypeAFactors §3. Read an odd orthogonal index in characteristic two on the symplectic quotient. In these fixed groups all nonabelian factors arise on full natural blocks up to solvable terms. Apply the same degree bound to the block which supplies (1). At $e\ge40$ this block has simple projective group $R$.

For any such simple classical group of degree $e\ge40$, in characteristic $u$ including two, its $\rho_u$ is at least

$$
 \binom{\lfloor(e-2)/2\rfloor}{2}\ \ge\ (e-3)(e-5)/8> 3e/2.
$$

Use upper rectangular additions in linear type, symmetric shears in symplectic type and alternating shears on the paired coordinates in the unitary and quadratic cases, as in SmallFields §3. These survive scalar projection. The same argument works in the characteristic-two quadratic case by the two-index elementary operations of [Orthogonal §1](../../B5/Orthogonal.md). Thus $3h/2\ge\rho_u(R)>3e/2$ by the representation in characteristic $p$. Now $h>e\ge40$, and reversing the two tests gives $e>h$. This eliminates every change of characteristic without any estimate growing with a residual model.

For characteristic $p$ the source rank bound implies every host and contributing block has degree at least six. The following small sharpening for quadratic spaces avoids any six-dimensional recognition assertion. Over an odd field

$$
                           \rho_2(O_d)\le d.
                           \tag{2}
$$

Extend the field by degree two, so the even-dimensional space is split and the new order $w$ is $1$ modulo four. Write $d=2b$ or $2b+1$. The group of scalings on hyperbolic pairs and signed permutations of the pairs, with the independent last-line sign in odd dimension, has order $(w-1)^b2^b b!$ times $1$ or $2$ respectively. Its 2-part is that of the full isometry group. Indeed the two full orders after removing odd powers of $w$ are

$$
  2(w^b-1)\prod_{i=1}^{b-1}(w^{2i}-1),\qquad
  2\prod_{i=1}^{b}(w^{2i}-1)
$$

by the pair counts of [Separation §2](../../HighRank/outer/Separation.md) and TypeAFactors §2. Substitute $v_2(w^j-1)=v_2(w-1)+v_2(j)$ by the binomial identity for doubling. The scalings contribute at most $b$ to sectional rank and signed permutations at most $b$ by their faithful action on $2b$ positions. This proves (2), including the possible last sign.

Consequently a contributing quadratic block has dimension at least eight. In the ambient group use the natural automorphism descriptions in [FixedInvolutions §1](../../HighRank/outer/FixedInvolutions.md). At split dimension eight a single action of order dividing two can be put in the point-preserving form there by changing the identification of the group. The table of TypeAFactors §3 applies also below its advertised degree thresholds for the following reasons. In odd characteristic the nonidentity matrix actions have square scalar. Splitting gives the two eigenspaces with at most a swap, either both nonsingular in the formed case or paired totally isotropic. Nonsplitting gives the quadratic scalar algebra with at most its conjugation. The exact linear centralizer is given by its linear or isometry group over that algebra, using the trace form of [FixedGeneration §4](../../HighRank/outer/FixedGeneration.md). For semilinear field changes rescale to square one and use a fixed basis, and for a graph or graph-field action use the preserved bilinear or Hermitian form. Each description only loses solvable determinant, multiplier, scalar, reflection and interchange factors. On the displayed full blocks of the dimensions surviving the rank bounds the special or derived groups are perfect and simple modulo scalars by TypeAFactors §2, so are contained in the ambient special or derived group. Small blocks incapable of having even a section $R$ can be ignored. This is the same small-degree use of the table as [MarkedHosts §4](../../HighRank/lifting/MarkedHosts.md). It gives $R$ as an actual projective simple block, including the case of the identity action.

## 4. Identifying the block

The center of a Sylow $p$-subgroup has order equal to the field parameter in each surviving family by TypeAFactors §2. Thus the two parameters equal $q$. Compare the exponents of $q$ in the $p$-parts

$$
         a(a-1)/2,\qquad r^2,\qquad r(r-1)
$$

in linear or unitary dimension $a$, symplectic dimension $2r$ or quadratic dimension $2r+1$, and quadratic dimension $2r$, respectively. A comparison of the first with either other exponent gives $r\le3a/4$, since $(3a/4)(3a/4-1)\ge a(a-1)/2$ for $a\ge4$.

Here a sharper constant dispenses with a large-dimension restriction. After division by the square of the common $p$-part, the linear or unitary order is strictly greater than $q^{a-1}/(2a)$ by the product in TypeAFactors §2. For the symplectic or odd quadratic simple group the corresponding ratio is strictly less than $q^r/2$. The same upper bound holds in even quadratic dimension since

$$
            (1+q^{-r})(1-q^{-2})<1\qquad(r\ge2)
$$

and the derived and projective divisors leave a divisor at least two in the product. Thus equality requires $q^{a-1-r}<a$. For $a\ge13$ this fails because $3^{\lceil a/4\rceil-1}\ge a$, first at $13,14,15,16$ and then in steps of four. At $6\le a\le12$ the triangular numbers $15,21,28,36,45,55,66$ meet the squares or products of consecutive integers only at $36=6^2$, where $3^{9-1-6}=9$. This also fails the strict inequality.

The other comparisons in [NaturalSections §2](../../HighRank/lifting/NaturalSections.md) apply without a cutoff. The triangular number determines the linear or unitary degree. For that degree the ratio of the two products before removing scalars lies strictly between $1$ and $1+1/(q-1)$, by summing the losses $2q^{-i}$ at odd $i\ge3$ in the reciprocal product. A larger unitary scalar divisor would exceed or meet this latter ratio since the linear divisor is at most $q-1$. The consecutive product lies strictly between consecutive squares, and the two even quadratic signs have different simple orders. Finally the number of conjugates of a Sylow $p$-center for the odd quadratic group exceeds that in the equal-order symplectic group by the factor $(q^{2r-2}-1)/(q^2-1)$, counting singular planes instead of lines as in NaturalSections §2. This factor is greater than one in the required ranks. The successful comparison therefore has degree $h\ge9$ beyond triality. All automorphisms there have the stated natural form by the sources in FixedInvolutions §1. This proves part 1, including the ambient degree and parameter alternatives from the table.

## 5. Exceptional, half and presentation tests

For an exceptional or half host in odd characteristic, [MarkedHosts §3](../../HighRank/lifting/MarkedHosts.md) proves $\rho_2(J)\le16$. The quaternion products in §2 give $\rho_2(R)\ge18$ for the three nonquadratic families at $h\ge18$. In a quadratic space of dimension at least 19 use four split four-spaces and a nonsingular ternary space on the remainder. The latter gives two independent even signs in the derived group by taking an orthogonal basis of three equal norms. Such a basis exists by the determinant argument of §2 and the cube of a square class equals itself. These signs have trivial intersection with scalar matrices on the ternary space. They add two dimensions to the sixteen obtained from the four determinant models, since the scalar kernel has trivial ternary projection and lies in the quaternion centers. For exceptional or half hosts in characteristic two the bound $\rho_p(J)\le13$ in [SmallFields §2](../../HighRank/outer/SmallFields.md) suffices. The shear construction in §3 gives at least $\binom{8}{2}$ at $h\ge18$. In fact at $h\ge12$ in the three nonquadratic families use the full rectangular, skew-Hermitian and symmetric shears of [MarkedHosts §2](../../HighRank/lifting/MarkedHosts.md) to obtain at least 21.

For the residual tests of part 3 use the exact exponents in §4 and the order bounds in TypeAFactors §2. At dimension 12 the symplectic simple order exceeds $q^{78}/4$ since the product of the factors $1-q^{-2i}$ is greater than $1/2$. In type A $q^{h^2-1}/(2h)>q^{78}/4$ already at 12 and increases. In quadratic type $q^{h(h-1)/2}/16>q^{78}/4$ already at 17. Thus either numerical test excludes a section of order $|R|$. A binary embedding of $J$ forces degree at least $(q^6-1)/2\ge364$ by §2 and Orders §5. For a simple table at a literal index the binary test may use even a nonidentity relator-satisfying tuple by [v2 §3](../../../../releases/cfsg-v2.0.0/cfsg.tex#L530). The supplied transition derivations force a homomorphism **from** the table by evaluation on the supplied words, injective by simplicity. The statements here are implications from the indicated tests, without an assumption of ordinary sporadic group orders. The literal dependencies are recorded separately.

## 6. Transport and bounds

When the host exclusions or tests above suffice, the proof of [NaturalSections §§3–4](../../HighRank/lifting/NaturalSections.md) gives transfer for this $R$. More precisely in an odd-core-free $X$ a component of $C_X(x)/O_{2'}(C_X(x))$ with simple quotient $R$ has its terminal derived preimage inside the layer on one orbit by LocalTransfer. A paired orbit uses the diagonal and needs no identification of a fixed group of a nontrivial automorphism. A singleton uses the block just proved, whose special image is perfect with only scalar center and subnormal by the two-block description. Its preimage through the central kernel in that coordinate has a perfect terminal derived group, fixed by $x$ by central displacement. No farther removal of an odd action is justified on the basis of the quotient comparison alone.

In the applications to $X_i$ every simple coordinate used for a catalogue test is the quotient of a subgroup of $H_i<G$ by a normal subgroup there, using the full preimage through $U_i$. Subnormality, composition factors, centralizers and conjugacy use masks and chains of length bounded by the group order. For an input of size $g$ all source and host field parameters and dimensions in the indexed models use the bounds in v2 §3, with finite fields of degrees at most eight over a parameter field for the auxiliary constructions here. The four- and six-power sections can be obtained by direct matrix and form searches. The larger splitting fields used for the section estimate are those bounded in Orders §5, using extension degree at most the order of the relevant group for the required roots of unity. The sectional rank, normalizer and reflection bounds in the cited arguments use finite subgroup tables and fixed-rank root arrays. The only unbounded comparison in §4 is induction in steps of four on an integer power inequality. These are the arithmetic operations and bounded searches of [I.1](../../OddOrder/01-arithmetic.tex).
