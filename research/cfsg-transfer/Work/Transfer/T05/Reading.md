# Applications of strong closure and local recognition at two

References to AxiomMath/CFSG use
`a41915e0ff87cecea74bdae2913db9b498a39c90` under `CFSG/`.
CC abbreviates `LocalAnalysis/ComponentClassification`.
The [paper section](section.tex) and [source note](../T05.md)
give several distinct conclusions at the same Sylow subgroup.

## The group on which the conclusion holds

For an abelian strongly closed $A\le P\in\operatorname{Syl}_2(X)$
put $M=\langle A^X\rangle$, $Y=M/O(M)$, $R=\pi(P\cap M)$,
$D=O_2(Y)$. A conjugator carrying another Sylow containing $A$
to $P$ carries $A$ onto itself by order. For passage through an
odd normal subgroup, adjust a conjugate above the Sylow image by
the odd kernel using Sylow conjugacy. For a central 2-kernel
inside $P$ the full preimage of the Sylow image is already $P$.

In [N1–N2](../../T05/02-closure.tex) 13–57 use N1 at $M$.
Each moving intersection is $\mathcal I(R\cap J)$ for its
component $J$, where $\mathcal I$ means the square-one set.
Thus $\pi A\le D\langle\mathcal I(R\cap E(Y))\rangle$.
N2 supplies the reverse inclusion, makes every component of
$Y$ moving, and gives $M=\langle A^M\rangle$. This is the
distinction between `Goldschmidt/Basic` 44–53, 90–103 and
`Goldschmidt/Setup` 14–25. The ambient assertion in
CC/Asc76XMain 17–26 and `ClassicalInvolution/MilestoneAssembly`
151 keeps the layer intersection. Normal generation permits
the top form at `RankThree/PartTwo/Sec4/E27/D4Main` 17–45,
in both triality branches of [§23](../T23.md). The core form
additionally requires trivial odd core, as at CC/GrSLitONanBalStageU
89–95 on the simple group in [§6](../T06/Small.md).

* For [§9](../T09.md), CC/AS81QbarMain 76–110, 146–164 projects
  first through $\langle z\rangle\le T_0$, then restricts
  to the normal closure of $Q_b$ before removing its odd core.
  In $J$ put $U=R\cap J$, $Z=Z(J)$. N1a gives inner representatives
  in $\pi A\cap J$ and $Z\le\pi A\cap J$. By S the image of this
  intersection is $\mathcal I(U/Z)$. Thus every $u\in U$ with
  $u^2\in C_Y(J)$ belongs to the intersection. These are both
  directions of `Goldschmidt/Basic` 34–38. In `Steps/IHConseq`
  627–638 the action assertion follows from this argument, and
  in `StatementsH` 15–20 an unmoved component has representative
  1 by [Actions §1](Actions.md). The successor-order hypothesis
  at line 105 is dispensable.
* CC/GHarrisE16a 58–93 and GHarrisE16e 175–198 in [§14](../T14.md)
  use the normal closure of the marked sixteen, swapping the two
  coordinates if needed. Its odd core is characteristic in the
  normal closure, hence lies in the trivial ambient odd core.
  In `LocalAnalysis/EvenBN/GMS/GoldschmidtLayer` 24–72 of
  [§15](../T15.md) the 2-core also vanishes.
  In CC/RankTwoAltFiveIIbGold 16–27, 183–190
  of [§13](../T13/A5.md), the nontrivial closure contains the
  self-centralizing normal simple group $X$ since otherwise it
  commutes with $X$. Its center vanishes and it is perfect by
  N2, hence equals $X$ by the ambient commutator bound. This
  gives exactly the required inclusion of Sylow involutions.
* For the rigid triangle of [§11](../T11/Departures.md) and
  [§12](../T12.md), `ClassicalInvolution/Q3/TL4LinkB2b8`
  124–159 establishes strong closure of the four. Use the
  top form in its normal closure at `TL4LinkB2b9` 109–148,
  183–203. Failure of rigidity takes a different branch at
  `TL4LinkB2b10` 21–33. In `ClassicalInvolution/MilestoneAssemblyWired14`
  700–703 the exponent test of `SmallCases/Hat2A7TightEnd`
  298–303 is on a simple group with a nontrivial mark.
  S gives elementary Sylow or a root group with elementary
  center and elementary central quotient, hence exponent
  dividing four in either case.
* In [§10, Case 62](../T10/Departures.md) the four is
  $E/\langle v\rangle$ in the centralizer quotient. Keep
  extra involution and Sylow bound of `GH74/GLS/C3/Layer1/Th2P412GoldData`
  65–90. The normal subgroup upstairs is $E O(C)$.
  The two [Baby Monster](../T25/Departures.md) calls
  `Monster/B/GSide/TwoBCentralizer` 366–485, 692–695 and
  `TwoDCentralizer` 62–88, 235–236 also use the actual Sylow
  image. In the first case the test of commutation is modulo
  the central involution, including lifts squaring to it.

## Exceptional models and kernels

For [§10](../T10.md), `GH74/Assembly` 52–65 requires
`Walter/FinalNative` 16–23. At rank three or four VI.1
eliminates the odd linear answer. The remaining linear exponent
equals the rank, and $J_1$ and small Ree occur only at rank three.
Use the fixed-group and derived-quotient comparison of
[Models §2](Models.md) for Ree. Conversely the older
`Open/GoldschmidtStronglyClosedAbelianMilestoneDefs` 52–59
permits a Ree order alone. In `Goldschmidt/Statements` 17–36
an abelian $\Omega_1(P)$ consists exactly of the square-one
elements, hence is strongly closed. The order establishes
nonabelianity of the simple group. Apply S for N11a,b and
use the root torus, VI's order-21 automizer or the four-group
normalizer for transitivity. N11c starts with actual isomorphisms.

For the fixed $J_1$ comparison I checked both arrays in the
preceding Open file 30–50 and `Open/WalterAbelianSylowTwoMilestoneDefs`
12–32 against `Blueprint/Data/J1G1-f11r7B0.m1` and `.m2`.
All 98 entries agree. Multiplication modulo 11 gives orders
$2,3,7$ for $a,b,ab$, and the five words of lengths
$2,14,70,68,3$ on $a,a,b,b^2$ in row 5 of the
[signed tape](../../../Shared/catalogue_data/words.json)
all evaluate to one. This checks the generator map.
Simplicity and the certified finite transitions in VI.16,
as used in [Models §3](Models.md), supply injectivity and
well-definedness respectively.

**The binary commutator calculation.** In [T07 §5.4](../T07.md)
and CC/AschbacherWalterSchurReduction 307–353, 450–469,
Walter applies to $K/Z(K)$ with its abelian Sylow image.
Transfer to the lifted Sylow abelianization kills the central
2-part, so this image has the same order as the given Sylow in
$K/Z_0$. The additional maximality in `Walter/Defs` 20–29
is supplied by [Coatom](Coatom.md). The order-21 image of
the Sylow normalizer has point stabilizer of order three.
If $t$ moves in a proper overgroup of $C_G(t)$, isolation
and Sylow fusion there give an element of this automizer moving
$t$. This forces transitivity and hence strong embedding.

In the binary linear case the central commutator $b$ is
biadditive with values of exponent two and invariant under
simultaneous nonzero scaling. The correction needed when
expanding invariance at $1+c$ is
\[
 b(cx,y)+b(x,cy)=b(x,y)\qquad(c\notin\mathbf F_2).
\]
Indeed the two diagonal terms cancel on the expanded side.
For $f\ge3$ choose $c,d$ independent modulo the span of 1.
Adding this identity at $c,d,c+d$ gives $b(x,y)=0$.
This restriction matters at $f=2$, where the alternating
pairing has image of dimension at most one. At Sylow order
eight in the Janko or Ree branch, an invariant scalar alternating
form has nonzero radical by odd dimension, hence vanishes by
transitivity. These arguments avoid a multiplier assumption.

**The torus calculation.** For [Holt](../T24/Holt.md),
`Holt/H78/Sec4FinalB2` 722–738, the kernel $Z$ is central
elementary of order at least four in a perfect group.
For `Timmesfeld/Bridge/Asc73Central` 18–26 take instead
$Z=\langle x\rangle$, $x\in E'$. Both give $Z\le P'$ by
transfer. In the second, odd index followed by an odd kernel
identifies $P/Z$ with the model Sylow group. Lift its torus
generator, correcting in the odd kernel by Sylow conjugacy and
then taking an odd-order lift. In the nonabelian root groups
$W=P'Z$ is abelian since $[P',P]\le Z$ and each resulting
commutator homomorphism kills $P'$. Thus $W=V_0\times Z$
by averaging.

For clarity, [Actions §3](Actions.md) uses only the invariant
pairing on $P/W\times V_0$ and the remaining commutator on
$P/W$. In the unitary case the norm kernel acts fixed-point
freely off zero on the first space and trivially on $V_0$.
For Suzuki the scalar weights require
$2^i+2^j+2^{j+(f+1)/2}=0\bmod(2^f-1)$, forcing $f=3$.
There the cyclic triple commutator identity gives
$\mathrm{Tr}(c\Delta)=0$ with coefficient $c$ and Moore
determinant $\Delta$ of a binary basis. Squaring permutes the
three rows and $\Delta\ne0$, so $\Delta=1$. This leaves dimension
at most two. The remaining two-weight sum cannot vanish modulo
the torus order ([N §5](../../T05/02-closure.tex) 283–344).
Consequently $[P,V_0]=Z$. Transitivity on $V_0^\#$ and
centrality of $Z$ make the images $[P,v]$ equal for every
$v\ne1$ in $V_0$. Every nonkernel involution in $P$ lies
in $W$ since its image in the root group is central.
This gives every prescribed central translate
in the Holt application, necessarily over $\mathrm{Sz}(8)$,
and the one conjugate pair needed in the second application.

## Fusion, dihedral groups and the involution criterion

[Separation](Separation.md) needs the additional descent from
involutions to both full closures. With $O(X)=1$, for
$A\cap N=1$, $N\triangleleft X$, every power of $a\in A$
is weakly closed in $(P\cap N)\langle a\rangle$ relative to
$N\langle a\rangle$ by projection modulo $N$. Factoring by the
resulting isolated central involution preserves $N$ and these
tests. This supplies the extra step beyond
[the involution result](../../T08/02-Separation.md) and works
for nonabelian marks. For [§12](../T12.md) use
`ClassicalInvolution/Q3/TL3EndGold` 78–99. The second mark
is $C_G(B)'\cap T$, strongly closed by `Goldschmidt75/TheoremB`
15–25. Apply [Fusion §2](Fusion.md) to the possibly overlapping
marks, retaining the normal closure of their intersection.
CC/SolMaxSig27 65–71 needs instead normality of the perfect
residual times the odd core. CC/Asc76HallDihedralGW 87–96
uses B3 only with the extra normalizer power test, also needed
at `Yardstones/M0ff270807621/Assembly` 51–61 in [§22](../T22.md).
For the mark $S$ this test forces $N_G(S)/C_G(S)$ to be
a 2-group by Cauchy's theorem (`ClassicalInvolution/AschTight/MuZ2Final`
172–177). The conclusion is Sylow maximality in $\langle S^G\rangle$.
CC/Asc75T4EndGame 243–252 needs the arbitrary group
[dihedral theorem](Dihedral.md), including odd index and both
linear options. For a reflection $g\sigma$ with nontrivial
field part $\sigma$, the relation $g\sigma(g)=cI$ gives
$\sigma(c)=c$ and norm of $\det g$ equal to $c^2$. Thus
$\det g$ is a square. The pure field involution
would then centralize a four over the subfield, impossible
also at $q=9$. The affine cases supply $q=3$.

[Shult's criterion](Shult.md) is used in CC/AschbacherTheorem5Assembly
28–58 in the least-failure form, and in `Timmesfeld/Bridge/Asc73`
82–159 for arbitrary finite groups. The edgeless case is separate.
Otherwise the central-involution argument ensures that an escaping
centralizer is proper, so induction applies to its local hull.
The distinguished class generates the whole group at this call
in `Holt/H78/Sec4Lemma41` 28–40 and the same implication is
available to `LocalAnalysis/OddStandard/Solomon75Sec6Final`
33–38. In `LocalAnalysis/ProperTwoGeneratedCore/TheoremTwoParts`
79–99 changing $z$ to $z_0$ preserves the class and hence the
flip fiber. The recognition call in `HighRankPairPremises`
15–18 carries its own rank bound of two. The final implication
is unrestricted in rank.
The odd kernel and transitive involution hull follow from II.1
before II.12.1. Thus the recognition used inside this induction
is independent of the current catalogue answer.

For the order list include both $H,z$ at every table. Subgroup
masks, section images and action tables give finite tests.
In `OddPrimeInvertersFrobenius` 128–142 the faithful matrix
has an irreducible factor with a root of full prime-power order.
The degree bound forces its Frobenius orbit to exhaust the
minimal polynomial, over a field of size at most $q^d$.
In `MinimalLocalFailureLocalThetaZJ` 59–82 retain solubility,
abelian Sylow subgroups at two and $O_{p'}=1$. The eigenvalue
and two eigenlines in [Stability](Stability.md) require degree
at most $2d$ in total. These are bounded finite-field operations.

## Local hypotheses at the remaining applications

* [Cases 35 and 36](Departures.md) enter [§6](../T06.md).
  CC/CatalogueUAlmostSimple 91–113 admits both $L_4(3)$ and
  $U_4(3)$ as odd Lie types. In CC/HarrisLitLit39 21–45 and
  FooteLitLemma21Rel 44–55 the fixed component can be proper
  in the fixed layer of a stabilized component. Whole-layer
  equality is used for an interchanged pair. CC/GrSLitEverySource
  15–33 uses containment. GrSLitChainWeak 460–474 uses the
  additional isomorphism and Sylow data of GSLitIsoTarget 96–112.
* For [T26 §15](../T26.md), `LocalAnalysis/WeakClosure81/NineDefs`
  70–80 alone supplies a Sylow subgroup of $N_G(V)$.
  `LocalAnalysis/UniquenessCase/UC22Defs` 30–33 and
  `PartTwo/NineThreeSylData` 15–22 supply the ambient Sylow
  condition and $N_G(T)\le M=N_G(V)$. Thus the two-conjugate
  exclusion by Sylow adjustment in $N_G(V^g)$ is available
  at `TwelveSevenBAS` 18–24, `Section17/ComposeRows` 173–176
  and `SlotsSectionNineteenLoc` 1239–1241. The zero mark in
  the middle call fails the rank condition.
* In [LargeRank §§3,6–7](LargeRank.md) for [§27](../T27/GF2n.md),
  the strong closure mark is the abelian join of commuting
  conjugates, or the actual abelian $U$ at `Tim78S33Gold`
  259–271. For the join $W=W(A)$, place $A^g$ and the selected
  central involution together in a Sylow subgroup of $C_X(w^g)$
  by adjustment there, assuming $w\in W$ and $w^g\in P$.
  Moving both into $P$ puts both in $W$, where they commute.
  By `RankThree/GF2n/Tim77/Cor2BetaBasic` 74–97 the adjusted
  conjugate therefore centralizes $A$ and lies in $W$.
  Its commuting join contains $W$ and has the same order,
  proving strong closure for every $w\in W$. The elementary
  conclusion in the $U$ case follows only after the core tests.
  Neither implication presupposes simplicity of the local quotient.
  At `CGT/Timmesfeld75/FinalNodeRest` 38–56 use additionally
  the component selection of [§12, Case 90](../T12/Departures.md)
  for the action bound. In $Y/Z(Y)$ a normal kernel contains
  every simple factor to which it projects nontrivially.
  Select a factor detected by the chosen involution outside the
  kernel's overgroup, so that this factor is a quotient of the
  action image.
