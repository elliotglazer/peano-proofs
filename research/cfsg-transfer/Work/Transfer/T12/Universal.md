# Central extensions at the recognition steps

**Scope.** This checks the use of the theorem labelled "hopf" in
[the paper](../transfer.tex) at [13](../T13.md), [14](../T14.md)
and [23](../T23.md) through [28](../T28.md). Source names below
are relative to CFSG at
[AxiomMath a41915e0](https://github.com/AxiomMath/CFSG/tree/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG)
and omit the Lean suffix. Write PC for RankThree/PerfectCover,
LA for LocalAnalysis, S for LA/StandardType, A for LA/GLTheoremA,
and D for HardMathSupport/Dickson/Sec6. The model hypotheses and
multiplier rows are those of [16, H1–H3 and M1–M4](../T16.md).
Here we check the deductions from them. This does not reprove all
the model rows or rerun the fixed presentation proofs.

## 1. The image on a possibly nonperfect group

For a finite $X$ put $u_X:U_X\to X$ for the restriction to $P_X'$
in the paper, and $M_X=\ker u_X$. The identification in
PC/HopfFormula 654–676 sends a relator of zero exponent vector to
its very same class in $U_X$. It therefore identifies the two
multiplier conventions by an actual homomorphism. This includes
the identity symbol in the free alphabet. In particular one can
use the stated product decomposition on the kernel of this
particular map.

For an arbitrary finite central surjection $q:E\to X$, evaluate
the saved zero-exponent words on a set of lifts of all $x\in X$.
The row proof in the paper makes this well defined. Changing lifts
multiplies the value by central factors raised to the exponent
sums, so this gives a canonical $\lambda_q:U_X\to E$. One has
$$
 q\lambda_q=u_X,\qquad
 u_X(U_X)=X',\qquad \lambda_q(U_X)=E',\qquad
 \lambda_q(M_X)=E'\cap\ker q.                             \tag{1}
$$
Indeed each word gives an element of $E'$, and each commutator
of elements of $E$ is the commutator of the chosen lifts of their
images. The last equality follows by taking preimages under
$\lambda_q$. This gives PC/HopfCover 164–201, 224–256 with the
right perfection assumptions. For a central surjection with
perfect $E$, perfection descends to $X$ and (1) hits both the
whole group and its whole kernel. If $X$ is perfect but $E$ is
arbitrary, $E=E'\ker q$, so $E'$ is perfect and maps onto $X$.

A warning about uniqueness is useful here. For $X=C_2^2$ the
standard $D_8\to X$ by its center makes (1) nontrivial on $U_X$,
with image of order two. Since $u_X$ is trivial, this gives a
second map $U_X\to X\times C_2$ over $X$ besides the trivial map.
Consequently the lift obtained by evaluating the words need not
be the only homomorphism over the base. For perfect source the
displacement of any two maps with equal projection is a
homomorphism into the central kernel, hence trivial. This is the
uniqueness used in PC/HopfCover 203–222.

When using the unrestricted formulation in PC/HopfCentralCoversUnrestricted
15–44 the inputs in the recognition proof are finite sections or
covers of a specified finite base. For tests over all finite perfect
covers the bound $|X|^{1+|X|^2}$ follows from (1). Equivalently,
even an extension described by lifts of the finitely many elements
of $X$ and products of commutators in those lifts is bounded by
the finite list of representatives in $U_X$. Every product of
commutators of arbitrary elements agrees with such a product by
centrality. The interpretation requires no list of infinite groups.

## 2. Comparison over given maps

For a perfect group $X$, every perfect central extension
$q_i:E_i\to X$ gives
$$
 N_i=\ker\lambda_{q_i}\le M_X,\qquad
 E_i\simeq U_X/N_i \text{ over }X,\qquad
 M_X/N_i\simeq\ker q_i .
$$
Each subgroup of $M_X$ is central, and each quotient so obtained
is a perfect central extension of $X$. A map $a:E_0\to E_1$
with $q_1a=q_0$ exists exactly when $N_0\le N_1$. Necessity follows
from uniqueness of $a\lambda_{q_0}=\lambda_{q_1}$. The quotient map
proves sufficiency and is onto.

* If $|\ker q_0|\ge|M_X|$, then $N_0=1$. For **any** finite central
  $q_1$ the map $\lambda_{q_1}\lambda_{q_0}^{-1}$ has the required
  projection. Its image is $E_1'$.
* If $|M_X|=|\ker q_0|m$ and $\gcd(m,|\ker q_1|)=1$, then the
  image of $N_0$ in $\ker q_1$ is trivial. The resulting map has
  kernel of order dividing $|\ker q_0|$. In particular, all perfect
  double covers agree over $X$ if $|M_X|_2=2$. For $M_X=C_2^2$ the
  three different subgroups of order two give three inequivalent
  double covers over the identity, regardless of abstract group
  isomorphisms.
* For a finite abelian quotient $M\to B$, every exponent bound on
  $M$ descends to $B$. For the torsion counts use
  $|B[r]|=|B/rB|\le |M/rM|=|M[r]|$ by kernel counting and the
  induced surjection. This does not require every element killed by
  $r$ to lift to one killed by $r$.

## 3. Naturality and marked automorphisms

A homomorphism $f:X\to Y$ induces $U_f:U_X\to U_Y$ by substituting
$[f(x)]$ for $[x]$ in the saved words. Both the commutator subgroup
and the subgroup of commutator relations map into their target
counterparts, since evaluation commutes with substitution. The
finite representatives in the paper and the equality derivations
there therefore suffice to compute the map. This proves the
identity and composition laws on words, including on the kernel.
There is no need to map the full tables $P_X$ and $P_Y$ by this
rule when the orders differ. For a central square $q:E\to X$,
$s:B\to Y$, $b:E\to B$ with $s b=f q$, we have
$$
                 b\lambda_q=\lambda_s U_f .
$$
The two evaluations differ only by central changes to the letters.
In particular a relabelling induces the transformation of the
**marked** multiplier, even without perfectness. An isomorphism of
$M_X$ to a product of cyclic groups need not be equivariant for
a prescribed action on that product. An action in those coordinates
must be conjugated by the chosen isomorphism.

For perfect $X$, $U_\delta$ for $\delta\in\mathrm{Aut}(X)$ is
the lift for the twisted projection $\delta^{-1}u_X$, by uniqueness.
This checks the orientation and multiplication law of PC/HopfCoverAut
21–70, 119–165. It has the order of $\delta$ by surjectivity of
$u_X$. Inner automorphisms act trivially on $M_X$, since conjugation
by a lift is one choice upstairs. On $U_X/N$ a lift exists precisely
when $U_\delta$ preserves $N$. If so it is unique by perfectness.
Preservation follows for a characteristic subgroup of $M_X$, but
it does not follow just from $N\le M_X$.

There is a useful reverse construction. For finite perfect $K$ and
$\theta:K/Z(K)\simeq X$, put $q(k)=\theta(kZ(K))$. Then
$Z(U_X)=M_X$ since a central element projects under
$\lambda_q$ into $Z(K)$. For $\alpha\in\mathrm{Aut}(K)$ write
$\bar\alpha$ for the induced automorphism via $\theta$. The
assignment $\alpha\mapsto U_{\bar\alpha}$ is a **homomorphism**
and $\lambda_q U_{\bar\alpha}=\alpha\lambda_q$. It is injective
by surjectivity of $\lambda_q$. Taking $\theta_U$ induced by $u_X$
gives exactly the induced action via $\theta_U$. These are all the
assertions in S/KGCoverLift 14–21, 50–67, 95 ff., needed in
S/GGNbrLangRegNTUnivHolds 27–50, GGTablePThreeE6KG5c 161
and GGTablePThreeE6TwoLeafCells 67. In particular transporting
an elementary actor and a specified element of it is simultaneous.

## 4. Alternating and Harris arguments

* LA/ComponentClassification/SolAltLitSol78Inputs 49–53 needs both
  cyclicity and cardinality for all $m\ge5$. In
  [13, Multiplier](../T13/Multiplier.md) the target of the lower-bound
  map may start as the entire group of spin products or of a
  determinant cocycle. Equation (1) sends $M_{A_m}$ onto the
  intersection with the derived group. Thus a nonzero central
  commutator suffices, including the order-three calculation at
  $m=6,7$. In the latter calculation the four normalizer cosets
  contribute $4\cdot 2$ modulo three. The upper bounds give
  squarefree order $6$ at six and seven and $2$ otherwise.
  In particular a perfect double cover at six or seven still
  corresponds to the unique odd part of $M_{A_m}$. Compare
  RankTwoAltCenter 126–157 and RankTwoAltThreeCover 167–175 in
  the same directory.
* LA/OddStandard/Solomon75GH71Pairing 97–123 fixes a particular
  $\pi$ and particular letters in $A_n$, $n\ge8$. The two cover maps
  in [13, Solomon §1](../T13/Solomon.md) use $\pi$ and the
  permutation projection on the derived spin group. They are
  isomorphisms over $A_n$ by §2. Conjugation by a lift swapping
  $a_i,b_i$ for $i=1,2$ reverses the two factors in
  $r_{a_1a_2}r_{b_1b_2}$, a lift of $(a_1\,a_2)(b_1\,b_2)$. This introduces the scalar $-1$
  regardless of the action on spare letters. Both changes of lift
  are by central elements. An unmarked group isomorphism alone
  would not imply this calculation.
* In [14 §§4–6](../T14.md), for a $2$-component $D$, write
  $\bar D=D/O(D)$ and $D_0=D/Z^*(D)$. The perfect central extension
  to be used is $\bar D\to D_0$ with kernel $Z(\bar D)$.
  Its kernel has the same $2$-part as $Z^*(D)$. The odd kernel
  factored out of $D$ need not have been central. For standard $L$
  one does have $Z^*(L)=Z(L)$. LA/OddStandard/OddLieHarris82Mult
  47–64 tests every even linear or unitary label on this quotient.
  The multiplier belongs to the quotient group independently of
  that label. L2Ree/Mult 30–60 uses the $2$-part two of the line
  multiplier, also at nine. Hence an even center forces equality.
* In HigherRank/ClassicalMember 65–70 first project the noncentral
  involution through the fundamental model map, then lift through
  $L\to L/Z(L)$. The derived group of the inverse image of the
  perfect member is perfect by (1). For its map onto
  $\mathrm{SL}_2(r)$ the kernel $B$ is odd modulo a central
  subgroup. Its Sylow $2$-subgroup is central, so transfer onto
  that subgroup followed by the inverse odd power gives a
  retraction with characteristic odd kernel $O(B)$. After this
  quotient the composite to the projective line is central by
  perfectness and central displacement. Its kernel has order
  $2|B|_2$, forcing $B$ odd. This verifies the marked lift of
  [13, Review §4](../T13/Review.md). In HigherRank/F3/HardShape
  17–32 the base is trivial, so $P_X$ itself has order one.
  HardCentre 13–55 takes the actual groups $C_2^2$ for plus
  orthogonal ranks four and six over three. Equation (1) gives
  exponent dividing two on the center.

## 5. The even rank-three arguments

For [23 §§5–6](../T23.md) the paths here are in RankThree/PartTwo.
The subgroup-index construction in §2 is also the converse direction
of Sec4/Census/Karpilovsky/UniversalCoverMonster/HopfPrimaryBridge
34–60. The following distinctions matter at the subsequent calls.

| Place | Exact deduction |
|---|---|
| Sec4/Census/CoverCenterThreeSmall 34–51 and CoverCenterThreeRest 17–24 | For $G_2(3),J_3,\mathrm{McL},\mathrm{O'N}$ the multiplier has $3$-part three. The center is assumed a $3$-group. Thus its order divides three, as also for $A_6,A_7,M_{22}$ in the preceding split. |
| Sec4/Census/DoubleCoverRanksL34 353–385 | For $\mathrm{PSL}_3(4)$ use $C_3\times C_4^2$. Its exponent is $12$. The center in question is a $2$-group so every element has fourth power one. |
| Sec4/T444/DiagCoverU43 39–88, Sec4/Item417Res3ProofIn 25–47 and Census/NineCoverU43 247–279 | For $\mathrm{PSU}_4(3)$ use $C_4\times C_3^2$. A $3$-group image is elementary of order at most nine. The rank inequality at 247 assumes its own elementary subgroup of order at least nine, and does not assert its existence for all covers. |
| KFacts/KS21Mult 73–145 | A quasisimple group has the specified projective comparison. At odd $m$ the order $\gcd(5,2^m+1)$ is one. For even positive $m$, $q=2^m$, the four generic orders $\gcd(4,q-1),\gcd(2,q-1),\gcd(4,q^4+1),\gcd(6,q+1)$ are one. There is no exceptional factor in these ranges. Now (1) kills the center. |

For [24, Completion](../T24/Completion.md) the splitting of a
central order-three kernel over a binary line, lines 90–102,
uses the transfer retraction on the Sylow preimage, including
field size four. For [24, Holt](../T24/Holt.md) compare
Holt/H78/Sec4FinalB2 722–738 with Sec4FinalC7 137–143. It suffices
to prove conjugacy of $a$ to each $az$ where $a$ is a nonkernel
involution and $z$ belongs to the central elementary $2$-kernel
of order at least four. The domain is a finite perfect group,
and the codomain is the actual permutation range. The pairing in
[05, Actions §3](../T05/Actions.md) forces the Suzuki case at
eight and gives $[Q,V_0]=Z$. By transitivity of the lifted torus
and its trivial action on $Z$, $[Q,v]$ is independent of nonidentity
$v\in V_0$ and equals $Z$. This yields the required conjugacy
directly. No choice among index-two subgroups of the Suzuki
multiplier is being made.

## 6. Maximal covers, compatible maps and splitting

In [25 §3](../T25.md) compare Yardstones/Md0ec50421ce4/Definitions
172–187. For a fixed simple nonabelian $X$ and the indicated odd
central cover $\pi:Q\to X$ with $Q$ quasisimple, put $T=(M_X)_2$,
the Sylow two-subgroup. Oddness gives $T\le\ker\lambda_\pi$.
Then $U_X/T$ is itself quasisimple with center $M_X/T$ and is
one of the covers in the test. A map from $Q$ onto this one
over $X$ forces $\ker\lambda_\pi=T$ by §2. Conversely that equality
gives all the required surjections with $\rho f=\pi$, since every
other odd cover also kills $T$. Cyclicity of the center is an
additional test, and the hat list imposes center order three as
well. This proves the finite reduction with the quantifiers on the
projection maps intact.

For [25, Words §1](../T25/Words.md), in HardMathSupport/Solomon/Coordinator
the two arguments I10_21Hopf 13–87 and LBIHopf 22–96 use (1)
on finite perfect domains. The image is finite even if that
hypothesis is implicit. In I10_21D4 53–66 the plus orthogonal row
at dimension eight over two kills the $3$-kernel. In L3G515CovTab
47–54 a nontrivial $3$-center forces three to divide the multiplier
order. With an upper divisor $16$ or $48$, a $3$-kernel is trivial
or has order dividing three, respectively (LBID4Center 86–91 and
LBIInput6_1 27–33).

Several other comparisons require the maps.

* A/CatA/Rk2Tab/LowerLinear 500–505, 539–560, 848–860 applies the
  full order comparison of §2 to the special linear projection
  for $d\ge3$, $q\ge4$, $(d,q)\ne(3,4)$. The resulting surjection
  has kernel contained in the scalar kernel. D/I1431Fam/PslBadCover
  62–87 uses $3\mid\gcd(n,q-1)$, $n\ge3$ with the same exception.
  PsuBadCover 89–117 there has $n\ge5$, $(n,q)\ne(6,2)$. For this
  last lift to $Y$, use the quotient followed by the given inverse
  identification of the projective group. The conclusion is the
  projection equation and needs no perfection of $Y$. The uses in
  PsuBadHigh 24–51, A/CatA/I1431ChevTwoClUni 32 and
  A/CatA/T171SmallTypeUni 84 have finite targets.
* In D/I1431Fam/E6BadTwMain 75–96 and E6BadLift 271 ff., let
  $P\to X$ be the fixed group projection. At $\,{}^2E_6(2)$ its
  kernel has order three and $|M_X|=12$. Thus $U_X\to P$ has
  kernel of order four. Lift the indicated elementary abelian
  $3$-subgroup of $P$ by taking a Sylow three-subgroup of its
  preimage. This maps isomorphically onto the subgroup. Its image
  under $U_X\to Y$ is elementary abelian with the prescribed image
  in $X$. This conclusion needs no map $P\to Y$. Elsewhere in that
  split the full order comparison does give such a map.
* A/CatA/H1419CoverCore 13–27, 95–120 applies the coprime test
  to a $3$-kernel. For two kernels of order three, $9\nmid|M_X|$
  gives an isomorphism over $X$. A/CatB/HU42SHopf 77–100 takes
  $|M_X|=12$, $3\mid|\ker q_0|$, $|\ker q_1|=3$, hence a
  surjection with kernel of order dividing four. In
  A/CatA/YS1011U6Lift 150–187 both center orders are multiples
  of three and $|M_X|_3=3$. Both projections from $U_X$ have
  $3'$-kernel, so both groups have the same elementary $3$-rank
  as $U_X$ by projection and Sylow lifting.
* A/CatC/KD264LieI5CoverExcHopf 19–25, 62–85 has an automorphism
  $\beta$ of the cover inducing $\gamma$ with $\gamma^3=1$.
  Use $U_\gamma$ in §3. Its cube is one and
  $\lambda_\rho U_\gamma=\beta\lambda_\rho$. In D/I923Fam/E6Aux/LiftAut
  40–44, 97–145 an arbitrary base automorphism must descend from
  $U_X$ to a given perfect $Y$. Here $\ker(Y\to X)$ is a
  $3$-group and $9\nmid |M_X|$. Thus the subgroup defining $Y$ is
  either $M_X$ or its characteristic $3'$-part. This gives the
  necessary invariance.

For [26 §§3, 7–9](../T26.md), LA/RankFourTheoremC/InvariantTwo/KFacts/Lemma212InputsProofCover
14–21 and LA/RankThreeUC/AGL81S15ACoreLift 11–17 are exactly the
coprime comparison, including the equality after projection.
LA/GL83PartI/I_24_3/IsoPlaneMain 26–81 uses divisibility of the
actual quasisimple center order to select the possible rows for a
nontrivial $p$-core. In LA/UniquenessCase/UC6KernelsV6 50–56, 98–100,
quasisimplicity precedes application of the multiplier list and
the center is then proved trivial separately.

In that directory UC6ProjRepL2 95–102, 134–174 needs a surjection
$\mathrm{SL}_2(F)\to J$ and also a lift of a homomorphism to a
projective group. Here $|F|=r^2\ge25$ with $r$ prime. The natural
line projection followed by the given identification with $J/N$
has kernel of order two, the full multiplier order. Thus its
domain is $U_{J/N}$ and maps onto the perfect $J$ over $J/N$.
For the second lift form the pullback of the central quotient along
the given homomorphism. Every finite central surjection $d:D\to U_X$
for perfect $X$ splits. Indeed $D'$ is perfect onto $U_X$, and the
composite $D'\to X$ is central. A lift of any central element has
central commutators in $D'$, so commutation with it is a homomorphism
to an abelian group and is trivial. The map $U_X\to D'$ over $X$
therefore exists, and its composite with $d$ is the identity by
uniqueness over $X$. Project this section of the pullback to the
second factor. This suffices for both calls to
LieType/Steinberg/CentralExt/SL2CentrallyClosed 45–55, 86–113 at
these finite tables. At field size nine only the double cover
comparison in §4 applies, since the multiplier has order six.

## 7. Relators and the nonperfect symplectic exception

In [27, Words §§2–3](../T27/Words.md) the binary linear section
uses the relations already checked on the lifts, including the
relations on disjoint root groups. Perfectness of the base would
not by itself split these extensions, as the multipliers at
$\mathrm{SL}_3(2)$ and $\mathrm{SL}_4(2)$ illustrate. For the
other presentation comparisons, Sporadic/Recognition/CoverTransfer
19–57, 79–123 only requires the prescribed products of commutator
words $w_i$ with $w_i(d)=d_i$ in the base. For lifts $a_i$ of
these marked letters take $b_i=w_i(a)$. Now $b_i=w_i(b)$ since
changes by central factors cancel, and the old relators on $b$
are central. When the letters generate the base, the $b_i$
generate the derived group of the extension, by (1) or by taking
commutators in its product with the central kernel. This gives
the required surjectivity for a perfect extension. The cover
order bound still comes from the separate relator calculation.

For a central surjection $\phi:\Gamma\to X$ put $Z=\ker\phi$.
The stem hypothesis $Z\le\Gamma'$ and perfection of $X$ imply
$\Gamma=\Gamma'Z=\Gamma'$. This is the justification in
OddTranspositions/PartThree/Twelve/TenFiveMultRows 29–47 and
RankThree/GF2n/Tim78a/GriessSpMultiplier 98–113.

**The degree-six exception.** In RankThree/GF2n compare
Tim79a34GriessSpS6 17–67, 135–215, Tim79a34GriessSpException
162–176 and Tim79aFrontierFinal 143–145. For
$X=\mathrm{Sp}_4(2)\simeq S_6$ one must retain $Z\le\Gamma'$.
Set $E=\phi^{-1}(A_6)$. Then $E=E'Z$ and $\Gamma/E'$ is generated
by the central image of $Z$ and a lift of one transposition, so
is abelian. It follows that $Z\le\Gamma'\le E'$ and $E$ is perfect.
By §4 the restriction gives $|Z|\mid6$.

Lifts of two disjoint three-cycles have central commutator whose
cube is one. A transposition inverting the first cycle and fixing
the second inverts the commutator but centralizes it, so it is
one. The full preimage of the group generated by the two cycles
is therefore abelian of index $80$. Transfer to that subgroup
kills $\Gamma'$ and sends $z\in Z$ to $z^{80}$. Thus $|Z|$ has
no factor three and divides two.

For existence use the Clifford algebra over $\mathbf F_3$ in
[13, Multiplier](../T13/Multiplier.md) on six letters and generate
by all $r_{ij}=e_i-e_j$. Conjugation by $r_{ij}$ is the negative
of the transposition on the basis. Forgetting the uniform sign gives
a surjection to $S_6$, and the sign equals the sign of the
permutation. The kernel consists of scalars. Indeed conjugation by
$e_i$ acts on a subset monomial $e_I$ by
$(-1)^{|I|-\mathbf 1_{i\in I}}$. In even dimension only the empty
subset commutes with every $e_i$. The scalar $-1$ occurs as the
commutator of $r_{12}$ and $r_{34}$, so we have a stem double
cover. In the other two exceptional cases
$\mathrm{Sp}_2(4)\simeq A_5$ and $\mathrm{Sp}_6(2)$, the perfect
base and multiplier of order two give the upper bound and existence
directly.

**The two adjoining tests on lifts.** These require more than
existence (Tim79aCitedSp42 11–26 and Tim79aCitedSp62 11–27).

1. Realize the four-space as the even-weight subspace of
   $\mathbf F_2^6$ modulo the all-ones vector, with its induced dot
   product. Each nonzero vector has a unique weight-two representative,
   and the transvection is the corresponding transposition. This
   realizes the isomorphism since the action on pairs is faithful
   and both groups have order $720$. Distinct perpendicular vectors
   give disjoint transpositions. In the Clifford cover their product
   lifts to $r_{ij}r_{kl}$ with square $-1$. This holds on every
   stem double cover by the marked comparison of the **restrictions
   to $A_6$** in §4. The product of two involutory lifts cannot then
   be a product of commuting involutions.
2. For the six-space take the action on the $28$ quadratic
   refinements with $28$ zeros (including zero). In symplectic
   coordinates these are
   $Q(x,y)=x\cdot y+a\cdot x+b\cdot y$ with $a\cdot b=1$,
   as follows by summing first over $y$. A transvection with vector
   $v$ fixes $Q$ exactly when $Q(v)=1$. For distinct perpendicular
   $v,w$, their product fixes $Q$ exactly when both values equal
   one, by independence of the two linear forms in the change of
   $Q$. Taking $v,w$ as the first two vectors in a totally isotropic
   half of a symplectic basis gives $16$ and $8$ fixed points,
   respectively. Indeed fix $a_1=1$ or $a_1=a_2=1$, then choose
   any of four possible $b$ for each $a$. Thus the permutations
   have six and ten disjoint transpositions.

   Pull back the same Clifford construction on $28$ letters.
   A product of $k$ disjoint transpositions lifts to a product
   of pairwise anticommuting vectors of square $-1$, with square
   $(-1)^{k(k+1)/2}=-1$ for both counts. The derived subgroup of
   this pullback covers the perfect base, hence contains such a
   lift of a transvection and its square. So the pullback is a
   perfect double cover. Section 2 now transports both square
   calculations over the given projection to every perfect double
   cover. The first gives order four. The second rules out
   commutation, since two commuting elements with equal central
   squares of order two have product of square one.

## 8. Standard type and the chosen quotient identification

For [28, Rows §06](../T28/Rows.md) compare S/GGNbrFrameOneDefs
11–16 and S/GGTableBRank 44–48. A single $r$ is chosen before
varying the finite perfect central cover and the acting group.
The direct cover bound there agrees with §1. Equivalently for a
perfect $R$ one can test all $U_R/N$ with their specified maps,
by §2, transporting every subgroup and action at the same time.
The identity cover already forces $p^r\le|R|$ in the torus lift
test. If there is any perfect cover at all then $R$ is perfect.

S/GGNbrCenterPCyclicHolds 28–42 and
HardMathSupport/Timmesfeld/Tables/Multiplier/Models 116–127
use the torsion inequality of §2. At 172–209 of the latter file,
if $d$ is the first generic order, all three remaining cyclic
orders are positive and at most four. This gives the exponent
bound $\mathrm{lcm}(d,12)$ on the center by (1).

**The prescribed marking.** In S/GGTablePThreeTableZHopf 33–42,
57–113, 118–220, applied by GGTablePThreeTableZCover 152–173,
write $q=2^n$, $n\ge1$, $3\mid q+1$. Take the fixed group $P$
of the minuscule model and the given isomorphism $e$ from $R$ to
the twisted root group. Compose the specified isogeny with $e^{-1}$
to obtain $p:P\to R$. Here $P$ is perfect and $\ker p=Z(P)$ has
order three. Put $H=U_R$ and let $\theta_0:H/Z(H)\to R$ be induced
by $u_R$. The argument supplies an arbitrary isomorphism $\theta$
of the same type. With $\nu:H\to H/Z(H)$ the quotient, set
$$
 \delta=\theta\theta_0^{-1},\qquad
 \kappa=\lambda_p U_\delta,\qquad
 p\kappa=u_R U_\delta=\delta u_R=\theta\nu .
$$
This gives exactly the required equality after composing with $e$.
It is also the orientation of the inverse automorphism used in the
source at line 118. The map is onto. Its kernel lies in $M_R=Z(H)$,
with index three there. By the multiplier rows for $\,{}^2E_6(q)$,
$|M_R|=3$ except at $q=2$, where $M_R=C_3\times C_2^2$.
Thus the kernel is exactly the central $2$-primary part, also
characteristic under the action in §3. This replaces the odd
splitting argument at lines 153–193 using the supplied rows.
It keeps the additional factor at $q=2$.

Finally S/ClassicalPosition/LiftAutPSU 57–67, 96–124 requires a
semilinear matrix and its field automorphism. The prime-form
automorphism result at lines 105–108 supplies those data. Once
the projections agree, central displacement on the perfect
special unitary group proves the equation in the image, just
as in §1. Likewise LieType/Universal/Catalog 16–84 specifies a
group with root datum. These groups must retain the actual root
maps in [28, Root §§3–7](../T28/Root.md). Their definition alone
does not identify them with the Hopf groups. The twisted example
above illustrates the difference.

**Verdict.** The Hopf theorem in the paper suffices at the inspected
calls with the indicated model and presentation inputs. Equations
(1) and the comparison and naturality arguments in §§2–3 give the
maps beyond the numerical tests. In particular the proof over
$S_6$ uses the perfect preimage and the proof over the twisted
group uses the supplied marking. Neither requires a stronger
universality assertion for a nonperfect group.
