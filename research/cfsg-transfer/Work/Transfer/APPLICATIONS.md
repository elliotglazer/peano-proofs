# Source applications in the classification paper

The first column leads to the exact passage in the [standalone manuscript](../Papers/transfer.tex). The second leads to the proof at [AxiomMath revision a41915e0](https://github.com/AxiomMath/CFSG/tree/a41915e0ff87cecea74bdae2913db9b498a39c90). The last column gives the range or description printed in the paper. Additional ranges are in the linked supplements.

These entries locate uses of the source, including comparisons, omissions and replacements. Their mathematical status is given by the surrounding argument and [inventory](INVENTORY.md). The links do not describe the full import graph.

## Section 1

[The assertion](../Papers/transfer.tex#L98)

## Section 2

[Transfer of finite arguments](../Papers/transfer.tex#L249)

Further notes include [10 Bounded](T10/Bounded.md).

| Use | Proof | Passage |
| --- | --- | --- |
| [2.01](../Papers/transfer.tex#L411) | [Flag](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LieType/BorelTits/Flag.lean#L286-L307) | the fixed-space flag, lines 286–307 |
| [2.02](../Papers/transfer.tex#L419) | [FormFlag](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LieType/BorelTits/FormFlag.lean#L630-L687) | isotropic case, lines 630–687 |
| [2.03](../Papers/transfer.tex#L421) | [OrthogonalSingular](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LieType/BorelTits/OrthogonalSingular.lean#L663) | singular case, line 663 |
| [2.04](../Papers/transfer.tex#L453) | [ModularRadical](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/CharacterTheory/BrauerThirdMainTheorem/ModularRadical.lean#L101-L102) | the group algebra argument, lines 101–102 |
| [2.05](../Papers/transfer.tex#L467) | [Components](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/RankThreeUC/AGL81I/Section9/LowDimSection/Components.lean#L26-L77) | the rank-three decomposition, lines 26–77 |
| [2.06](../Papers/transfer.tex#L469) | [SemisimpleFrame](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/StandardType/StarFour/SemisimpleFrame.lean#L82-L116) | the standard subgroup argument, lines 82–116 and 203–207 |

## Section 3

[Induction in the classification](../Papers/transfer.tex#L567)

| Use | Proof | Passage |
| --- | --- | --- |
| [3.01](../Papers/transfer.tex#L651) | [Reduction](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Assembly/Reduction.lean) | the source induction |
| [3.02](../Papers/transfer.tex#L653) | [InCatalog](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Assembly/InCatalog.lean) | indexed predicate |
| [3.03](../Papers/transfer.tex#L654) | [Statement](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Statement.lean) | the classification theorem |
| [3.04](../Papers/transfer.tex#L717) | [Setup](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/RankThree/PartTwo/Setup.lean#L96-L118) | the second rank-three outcome, lines 96–118 |
| [3.05](../Papers/transfer.tex#L720) | [RankThreeEven](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Assembly/RankThreeEven.lean#L2748-L2771) | caller, lines 2748–2771 |

## Section 4

[Root groups and algebraic closures](../Papers/transfer.tex#L729)

Further notes include [15 Projection](T15/Projection.md), [01 Separation](T01/Separation.md).

| Use | Proof | Passage |
| --- | --- | --- |
| [4.01](../Papers/transfer.tex#L916) | [GGLangRatFixedChassis](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/StandardType/GGLangRatFixedChassis.lean#L227-L262) | the standard type argument, lines 227–262, 473–489 |

## Section 5

[Central extensions and presentations](../Papers/transfer.tex#L1383)

Further notes include [09 Cohomology](T09/Cohomology.md), [12 Universal](T12/Universal.md), [16 Words](T16/Words.md), [20 Trees](T20/Trees.md).

| Use | Proof | Passage |
| --- | --- | --- |
| [5.01](../Papers/transfer.tex#L1413) | [HopfCover](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/RankThree/PerfectCover/HopfCover.lean) | the definition of the cover |
| [5.02](../Papers/transfer.tex#L1414) | [GriessSchurMultipliersMilestoneDefs](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Open/GriessSchurMultipliersMilestoneDefs.lean) | the multiplier used in the order formula |
| [5.03](../Papers/transfer.tex#L1509) | [HopfCentralCovers](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/RankThree/PerfectCover/HopfCentralCovers.lean) | the double cover argument |
| [5.04](../Papers/transfer.tex#L1543) | [GGTablePThreeTableZHopf](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/StandardType/GGTablePThreeTableZHopf.lean) | the comparison with the minuscule model |
| [5.05](../Papers/transfer.tex#L1563) | [F3FiniteCompletion](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Quasithin/Background/F3FiniteCompletion.lean#L972-L1012) | lines 972–1012 |
| [5.06](../Papers/transfer.tex#L1619) | [WeissFQ](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Quasithin/Recognition/Stroth/WeissFQ.lean) | the finite quotient argument |

## Section 6

[Induction with changing subgroups](../Papers/transfer.tex#L1635)

[Supplement 01](T01.md) · [Application check](T01/Reading.md)

Further notes include [01](T01.md), [21](T21.md).

| Use | Proof | Passage |
| --- | --- | --- |
| [6.01](../Papers/transfer.tex#L1648) | [Main](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/ProperTwoGeneratedCore/Lemma37/Main.lean#L12-L19) | proper core theorem (lines 12–19) |
| [6.02](../Papers/transfer.tex#L1653) | [AschbacherProperTwoGeneratedCoreMilestoneDefs](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Open/AschbacherProperTwoGeneratedCoreMilestoneDefs.lean#L14-L31) | specified matrix group $J_1$, lines 14–31 |
| [6.03](../Papers/transfer.tex#L1657) | [Induction](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/ProperTwoGeneratedCore/Lemma37/Induction.lean#L18-L35) | induction, lines 18–35, 139–176 |
| [6.04](../Papers/transfer.tex#L1667) | [QuasisimpleCoreYCenter](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/ProperTwoGeneratedCore/Lemma37/QuasisimpleCoreYCenter.lean#L56-L116) | use (lines 56–116) |
| [6.05](../Papers/transfer.tex#L1672) | [Simple](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/ProperTwoGeneratedCore/Lemma37/TwoANine/Simple.lean#L141-L165) | isolation induction (lines 141–165) |
| [6.06](../Papers/transfer.tex#L1689) | [InductionMaximal](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/ProperTwoGeneratedCore/Lemma37/TwoANine/InductionMaximal.lean#L16-L50) | maximal choice (lines 16–50) |
| [6.07](../Papers/transfer.tex#L1699) | [FooteLitSkeleton](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/ComponentClassification/FooteLitSkeleton.lean#L48-L67) | Foote's minimization (lines 48–67) |
| [6.08](../Papers/transfer.tex#L1713) | [Ch4Sec3L43Q517](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Quasithin/Vol2/Ch4Sec3L43Q517.lean#L139-L162) | the quasithin argument, lines 139–162 |
| [6.09](../Papers/transfer.tex#L1715) | [OperatorJordanHolder](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Quasithin/Background/OperatorJordanHolder.lean#L357-L366) | two assertions, lines 357–366 |
| [6.10](../Papers/transfer.tex#L1770) | [RankThreeDefs](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Open/RankThreeDefs.lean#L19-L34) | lines 19–34 |
| [6.11](../Papers/transfer.tex#L1772) | [GeneratedCore](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Open/GeneratedCore.lean#L11-L17) | restricted join, lines 11–17 |
| [6.12](../Papers/transfer.tex#L1778) | [PrimeInduction](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/RankThreeTheoremC/PrimeInduction.lean#L14-L53) | prime induction (lines 14–53) |
| [6.13](../Papers/transfer.tex#L1785) | [RankThreeDefs](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Open/RankThreeDefs.lean#L51-L77) | B and C (lines 51–77) |
| [6.14](../Papers/transfer.tex#L1802) | [StrongEmbeddingCase](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/RankThreeTheoremC/StrongEmbeddingCase.lean#L66-L89) | the intersection argument, lines 66–89 |
| [6.15](../Papers/transfer.tex#L1806) | [RankThreeDefs](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Open/RankThreeDefs.lean#L79-L85) | the conclusion, lines 79–85 |
| [6.16](../Papers/transfer.tex#L1811) | [I_22_5](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/GL83PartI/I_22_5.lean#L13-L38) | generation lemma (lines 13–38) |
| [6.17](../Papers/transfer.tex#L1842) | [Gen](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/GL83PartI/I_22_5/Gen.lean#L16-L123) | the two index cases, lines 16–123 |
| [6.18](../Papers/transfer.tex#L1872) | [Setup](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/GL83PartI/I_22_5/Setup.lean#L53-L109) | the component calculation, lines 53–109 |
| [6.19](../Papers/transfer.tex#L1875) | [Prop98Proof](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/GLTheoremB/Prop98Proof.lean#L308-L330) | Proposition 9.8, lines 308–330 |
| [6.20](../Papers/transfer.tex#L1886) | [SzC4ChiGrpDef](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Quasithin/EmptyFaithful/SzC4ChiGrpDef.lean#L34-L39) | the argument with two parabolics, lines 34–39 |
| [6.21](../Papers/transfer.tex#L1900) | [SzC4ChiModDef](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Quasithin/EmptyFaithful/SzC4ChiModDef.lean#L11-L18) | difference of valuations, lines 11–18 |
| [6.22](../Papers/transfer.tex#L1931) | [SzC4ChiGrpKey](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Quasithin/EmptyFaithful/SzC4ChiGrpKey.lean#L9-L14) | lines 9–14 |
| [6.23](../Papers/transfer.tex#L1944) | [SzC4A38Real](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Quasithin/EmptyFaithful/SzC4A38Real.lean#L204-L251) | two-parabolic comparison, lines 204–251 |
| [6.24](../Papers/transfer.tex#L1946) | [C134L32CorrM](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Quasithin/Background/C134L32CorrM.lean#L16-L26) | four successive layers, lines 16–26 |
| [6.25](../Papers/transfer.tex#L1952) | [SzC4A38Real](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Quasithin/EmptyFaithful/SzC4A38Real.lean#L110-L202) | two exact sequences, lines 110–202 |
| [6.26](../Papers/transfer.tex#L1957) | [SzC4Chir4](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Quasithin/EmptyFaithful/SzC4Chir4.lean#L75-L94) | radical actions, lines 75–94 |

## Section 7

[Components and rational centralizers](../Papers/transfer.tex#L1963)

[Supplement 03](T03.md) · [Application check](T03/Reading.md)

Further notes include [03 Lang](T03/Lang.md), [03 Centralizers](T03/Centralizers.md), [03 Edition](T03/Edition.md), [03 Twists](T03/Twists.md), [03 Reading](T03/Reading.md).

| Use | Proof | Passage |
| --- | --- | --- |
| [7.01](../Papers/transfer.tex#L2024) | [Chevalley](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Blueprint/Chevalley.lean#L9-L37) | matrix systems, lines 9–37 and 82–144 |
| [7.02](../Papers/transfer.tex#L2047) | [E8FiveFrameData](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LieType/SeitzGeneration/ExcHigh/E8FiveFrameData.lean#L25-L52) | Levi calculation, lines 25–52 |
| [7.03](../Papers/transfer.tex#L2053) | [E8FrameFamily](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LieType/SeitzGeneration/ExcHigh/E8FrameFamily.lean#L208-L240) | frame subgroup, lines 208–240 |
| [7.04](../Papers/transfer.tex#L2057) | [E8NonToralD4Steps](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/HardMathSupport/Solomon/Coordinator/ChevQ/E8NonToralD4Steps.lean#L157-L201) | twisted root calculation, lines 157–201 |
| [7.05](../Papers/transfer.tex#L2069) | [OuterFixedTrialityOddRot](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/HardMathSupport/Lang/E6Descent/OuterFixedTrialityOddRot.lean#L128-L166) | rotation argument, lines 128–166 and 206–230 |
| [7.06](../Papers/transfer.tex#L2084) | [GGTwE6ReflectionRadical](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/StandardType/GGTwE6ReflectionRadical.lean#L276-L360) | component assertion in the reflection calculation, lines 276–360 |
| [7.07](../Papers/transfer.tex#L2097) | [EvenOddCentralizerRadicalKempf](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LieType/Chevalley/EvenOddCentralizerRadicalKempf.lean#L117-L192) | the adjoint calculation, lines 117–192 |
| [7.08](../Papers/transfer.tex#L2147) | [GGTwE6ConnectedTwoReflection](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/StandardType/GGTwE6ConnectedTwoReflection.lean#L188-L219) | application, lines 188–219 |
| [7.09](../Papers/transfer.tex#L2157) | [GGTwE6ConnectedReflection](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/StandardType/GGTwE6ConnectedReflection.lean#L301-L329) | self-centralizing alternative, lines 301–329 |
| [7.10](../Papers/transfer.tex#L2184) | [FiniteSubgroupConjugacyExtension](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LieType/AlgebraicGroups/FiniteSubgroupConjugacyExtension.lean#L545-L561) | change of algebraically closed field, lines 545–561 and 608–628 |
| [7.11](../Papers/transfer.tex#L2199) | [GGE6RankFiveTorality](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/StandardType/GGE6RankFiveTorality.lean#L18-L51) | the $E_6$ calculation, lines 18–51 |
| [7.12](../Papers/transfer.tex#L2202) | [E8FivePositioning](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/HardMathSupport/Solomon/Coordinator/ChevQ/KS/E8FivePositioning.lean#L172-L218) | the $E_8$ calculation, lines 172–218 |
| [7.13](../Papers/transfer.tex#L2211) | [GGTwE6ConnectedReflection](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/StandardType/GGTwE6ConnectedReflection.lean#L359-L388) | twisted $E_6$ descent, lines 359–388 |
| [7.14](../Papers/transfer.tex#L2245) | [RationalInnerInvolutionReduction](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LieType/AlgebraicGroups/RationalInnerInvolutionReduction.lean#L89-L169) | the rational involution reduction, lines 89–169 and 217–252 |
| [7.15](../Papers/transfer.tex#L2272) | [E6RationalGraphCoset](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LieType/AlgebraicGroups/E6RationalGraphCoset.lean#L184-L222) | graph coset argument, lines 184–222 |
| [7.16](../Papers/transfer.tex#L2276) | [E6GraphCentralizerLang](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LieType/AlgebraicGroups/E6GraphCentralizerLang.lean#L38-L125) | centralizers, lines 38–125 |
| [7.17](../Papers/transfer.tex#L2290) | [ExceptionalAutomorphismData](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LieType/Ree/ExceptionalAutomorphismData.lean#L13-L47) | finite field formulas, lines 13–47 |
| [7.18](../Papers/transfer.tex#L2292) | [Closure](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/RankThree/PartOne/RF4/Closure.lean#L13-L76) | the $F_4$ extension, lines 13–76 and 90–118 |
| [7.19](../Papers/transfer.tex#L2294) | [G2ExceptionalCosetInvolutions](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LieType/Ree/G2ExceptionalCosetInvolutions.lean#L37-L83) | the $G_2$ extension, lines 37–83 and 157–191 |
| [7.20](../Papers/transfer.tex#L2307) | [GGReeLangPositionF4](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/StandardType/GGReeLangPositionF4.lean#L316-L325) | $F_4$ positioning argument, lines 316–325 and 458–491 |
| [7.21](../Papers/transfer.tex#L2341) | [E7RationalFourFixedPrime](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LieType/AlgebraicGroups/E7RationalFourFixedPrime.lean#L17-L24) | the rational four-group lemma, lines 17–24 and 126–231 |
| [7.22](../Papers/transfer.tex#L2345) | [FrobeniusFixedPrimeOrder](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LieType/AlgebraicGroups/FrobeniusFixedPrimeOrder.lean#L241-L281) | the fixed element argument, lines 241–281, 380–422 and 501–539 |
| [7.23](../Papers/transfer.tex#L2358) | [E7PairAdditiveCurve](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LieType/AlgebraicGroups/E7PairAdditiveCurve.lean#L24-L30) | additive curve theorem, lines 24–30, 32–104 and 130–157 |
| [7.24](../Papers/transfer.tex#L2369) | [MonomialInvertedRootRotation](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LieType/Chevalley/MonomialInvertedRootRotation.lean#L221-L267) | rank-one conjugation, lines 221–267 |
| [7.25](../Papers/transfer.tex#L2454) | [Asc80BExcE7](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/WeakClosure81/Asc80BExcE7.lean#L58-L86) | weak closure application, lines 58–86 |
| [7.26](../Papers/transfer.tex#L2457) | [LandingE7](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/HardMathSupport/Malle/SeitzCube/LandingE7.lean#L55-L79) | index at most two, lines 55–79 |

## Section 8

[Characters and local blocks](../Papers/transfer.tex#L2461)

[Supplement 04](T04.md) · [Application check](T04/Reading.md)

Further notes include [04 RankTwo](T04/RankTwo.md), [04](T04.md), [04 Reading](T04/Reading.md), [03](T03.md).

| Use | Proof | Passage |
| --- | --- | --- |
| [8.01](../Papers/transfer.tex#L2467) | [KGH](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/GH74/KGH.lean) | the argument on sections |
| [8.02](../Papers/transfer.tex#L2485) | [CharacterCriterion](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/CharacterTheory/Blocks/CharacterCriterion.lean) | elementary restriction criterion |
| [8.03](../Papers/transfer.tex#L2495) | [IntegralTraceScalar](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/CharacterTheory/Burnside/IntegralTraceScalar.lean) | trace argument |
| [8.04](../Papers/transfer.tex#L2507) | [Frobenius](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/CharacterTheory/FrobeniusKernel/Frobenius.lean) | Frobenius kernel argument |
| [8.05](../Papers/transfer.tex#L2534) | [SuzukiCrossCharReduction](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/UniquenessCase/PartOne/Section8/SuzukiCrossCharReduction.lean) | cross-characteristic Suzuki argument |
| [8.06](../Papers/transfer.tex#L2539) | [SmithB45SzSplit](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Quasithin/Background/SmithB45SzSplit.lean) | tensor-power argument |
| [8.07](../Papers/transfer.tex#L2569) | [Defs](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/CharacterTheory/Blocks/Defs.lean) | block definitions |
| [8.08](../Papers/transfer.tex#L2680) | [BrauerThirdMainTheorem](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/CharacterTheory/BrauerThirdMainTheorem.lean) | principal correspondence |
| [8.09](../Papers/transfer.tex#L2686) | [RealOddPrincipalBlock](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/CharacterTheory/Semidihedral/Principal/RealOddPrincipalBlock.lean#L125-L214) | lines 125–214 |
| [8.10](../Papers/transfer.tex#L2756) | [BlockSectionOrthogonality](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/CharacterTheory/BlockSectionOrthogonality.lean) | section orthogonality |
| [8.11](../Papers/transfer.tex#L2826) | [Setting](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/GH74/GLS/Stage4/Q3n/Setting.lean) | case $q=3^j$, $j\ge3$ |
| [8.12](../Papers/transfer.tex#L2847) | [MainSplit](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/GH74/GLS/Stage4/Q3n/MainSplit.lean) | degree contradiction |
| [8.13](../Papers/transfer.tex#L2854) | [BrauerSuzukiFinal](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/ZStar/BrauerSuzukiFinal.lean) | Glauberman's $Z^*$-theorem |

## Section 9

[Strong closure and local recognition at two](../Papers/transfer.tex#L2874)

[Supplement 05](T05.md) · [Application check](T05/Reading.md)

Further notes include [05](T05.md), [05 Actions](T05/Actions.md), [05 Models](T05/Models.md), [07](T07.md), [05 Separation](T05/Separation.md), [05 Fusion](T05/Fusion.md), [05 Dihedral](T05/Dihedral.md), [05 Shult](T05/Shult.md), [04](T04.md), [05 Callers](T05/Callers.md).

| Use | Proof | Passage |
| --- | --- | --- |
| [9.01](../Papers/transfer.tex#L2925) | [Asc76XMain](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/ComponentClassification/Asc76XMain.lean#L17-L26) | the application to components, lines 17–26 |
| [9.02](../Papers/transfer.tex#L2928) | [AS81QbarMain](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/ComponentClassification/AS81QbarMain.lean#L90-L110) | central quotient argument, lines 90–110 and 154–164 |
| [9.03](../Papers/transfer.tex#L2946) | [Assembly](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/GH74/Assembly.lean#L52-L65) | the rank-three and rank-four application, lines 52–65 |
| [9.04](../Papers/transfer.tex#L3008) | [TheoremA](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Goldschmidt75/TheoremA.lean#L42-L55) | Theorem A, lines 42–55 |
| [9.05](../Papers/transfer.tex#L3014) | [Asc75T4EndGame](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/ComponentClassification/Asc75T4EndGame.lean#L243-L252) | use of Gorenstein–Walter, lines 243–252 |
| [9.06](../Papers/transfer.tex#L3092) | [AschbacherTheorem5Assembly](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/ComponentClassification/AschbacherTheorem5Assembly.lean#L28-L57) | the local argument, lines 28–57 |
| [9.07](../Papers/transfer.tex#L3095) | [Asc73](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Timmesfeld/Bridge/Asc73.lean#L120-L155) | involution class argument, lines 120–155 |
| [9.08](../Papers/transfer.tex#L3115) | [TheoremTwoParts](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/ProperTwoGeneratedCore/TheoremTwoParts.lean#L79-L108) | the local criterion, lines 79–108 |
| [9.09](../Papers/transfer.tex#L3136) | [OddPrimeInvertersFrobenius](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/ShultStronglyClosedTI/OddPrimeInvertersFrobenius.lean#L128-L156) | matrix assertion, lines 128–156 |
| [9.10](../Papers/transfer.tex#L3186) | [Asc73Central](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Timmesfeld/Bridge/Asc73Central.lean#L18-L26) | central-involution condition, lines 18–26 |

## Section 10

[Completion of signalizers](../Papers/transfer.tex#L3201)

[Supplement 02](T02.md) · [Application check](T02/Reading.md)

Further notes include [02](T02.md), [07](T07.md), [30](T30.md), [03 Lang](T03/Lang.md).

| Use | Proof | Passage |
| --- | --- | --- |
| [10.01](../Papers/transfer.tex#L3211) | [CL_LIT_signalizer_functor_theorem](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Milestones/CL_LIT_signalizer_functor_theorem.lean#L18-L55) | signalizer theorem, lines 18–55 |
| [10.02](../Papers/transfer.tex#L3384) | [Main](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/SignalizerFunctorTheorem/McBride/Near/Main.lean) | McBride's near argument |
| [10.03](../Papers/transfer.tex#L3386) | [TheoremA](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/SignalizerFunctorTheorem/McBride/Nonsolv/TheoremA.lean) | the general argument |
| [10.04](../Papers/transfer.tex#L3411) | [DegLemma42](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/SignalizerFunctorTheorem/McBride/Near/Sec4/DegLemma42.lean) | degree lemma |
| [10.05](../Papers/transfer.tex#L3425) | [Final](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/SignalizerFunctorTheorem/McBride/Near/Sec7/Final.lean) | near contradiction |
| [10.06](../Papers/transfer.tex#L3431) | [L62b](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/SignalizerFunctorTheorem/McBride/Nonsolv/Sec6/L62b.lean) | Lemma 6.2(b) |
| [10.07](../Papers/transfer.tex#L3435) | [T61](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/SignalizerFunctorTheorem/McBride/Nonsolv/Sec6/T61.lean) | two remaining cases |
| [10.08](../Papers/transfer.tex#L3437) | [TB](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/SignalizerFunctorTheorem/McBride/Nonsolv/Sec8/TB.lean) | two-line argument |
| [10.09](../Papers/transfer.tex#L3438) | [T81](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/SignalizerFunctorTheorem/McBride/Nonsolv/Sec8/T81.lean) | other |
| [10.10](../Papers/transfer.tex#L3452) | [Final](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/SignalizerFunctorTheorem/CatalogBridge/Final.lean#L43-L109) | family reductions, lines 43–109 |
| [10.11](../Papers/transfer.tex#L3544) | [TitsHeis](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/SignalizerFunctorTheorem/CatalogBridge/TitsHeis.lean#L282-L328) | the fixed group, lines 282–328 |
| [10.12](../Papers/transfer.tex#L3560) | [BalancedOddCoreCompletion](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Assembly/BalancedOddCoreCompletion.lean) | the balanced odd-core argument |
| [10.13](../Papers/transfer.tex#L3566) | [Item146General](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/RankThree/PartTwo/Sec14/Item146General.lean#L76-L133) | general rank-three argument, lines 76–133 |
| [10.14](../Papers/transfer.tex#L3575) | [CaseOne](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/HardMathSupport/Solomon/Coordinator/CaseOne.lean) | Solomon's first case |

## Section 11

[Finite completions and permutation actions](../Papers/transfer.tex#L3584)

[Supplement 24](T24.md) · [Application check](T24/Reading.md)

Further notes include [24 Completion](T24/Completion.md), [24 Bender](T24/Bender.md), [05 Callers](T05/Callers.md), [24 Holt](T24/Holt.md), [05 Actions](T05/Actions.md), [24](T24.md).

| Use | Proof | Passage |
| --- | --- | --- |
| [11.01](../Papers/transfer.tex#L3616) | [SpecialLinear](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LieType/CurtisTits/SpecialLinear.lean) | the linear |
| [11.02](../Papers/transfer.tex#L3617) | [Symplectic](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LieType/CurtisTits/Symplectic.lean) | symplectic |
| [11.03](../Papers/transfer.tex#L3618) | [Unitary](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LieType/CurtisTits/Unitary.lean) | unitary |
| [11.04](../Papers/transfer.tex#L3619) | [Spin](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LieType/CurtisTits/Spin.lean) | spin groups |
| [11.05](../Papers/transfer.tex#L3726) | [FirstLine](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/ClassicalInvolution/Phan/FirstLine.lean#L397-L477) | the frame calculation, lines 397–477 |
| [11.06](../Papers/transfer.tex#L3742) | [Decomp](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/ClassicalInvolution/Phan/Geometry/Decomp.lean#L83-L120) | the incidence lemmas, lines 83–120 |
| [11.07](../Papers/transfer.tex#L3817) | [Coherent](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/ClassicalInvolution/Phan/Coherent.lean#L190-L200) | the unitary matching, lines 190–200 |
| [11.08](../Papers/transfer.tex#L3819) | [Parabolic](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/ClassicalInvolution/Phan/Parabolic.lean#L237-L341) | the residue maps, lines 237–341 |
| [11.09](../Papers/transfer.tex#L3821) | [PhanBridge](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/RankThree/PartTwo/Sec21/PhanBridge.lean#L75-L94) | lines 75–94 |
| [11.10](../Papers/transfer.tex#L3836) | [Tree](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/ClassicalInvolution/WeakCT/Tree.lean#L99-L189) | lines 99–189 |
| [11.11](../Papers/transfer.tex#L3840) | [SpinMinusEven](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/RankThree/PartOne/CTP/SpinMinusEven.lean#L263-L315) | lines 263–315 |
| [11.12](../Papers/transfer.tex#L3922) | [Theorem1](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Holt/H78/Theorem1.lean) | Holt's Theorem 1 |
| [11.13](../Papers/transfer.tex#L3925) | [Defs](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Holt/H78/Defs.lean#L118-L150) | coordinate theorem, lines 118–150 |
| [11.14](../Papers/transfer.tex#L3959) | [Sec4LemmaD](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Holt/H78/Sec4LemmaD.lean) | Lemma D |
| [11.15](../Papers/transfer.tex#L3963) | [GroupAlternatingCoverPresentation](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/ComponentInitial/GroupAlternatingCoverPresentation.lean#L83-L143) | the coset identities, lines 83–143 |
| [11.16](../Papers/transfer.tex#L3968) | [Sec4FinalC7](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Holt/H78/Sec4FinalC7.lean#L137-L143) | the final splitting, lines 137–143 |
| [11.17](../Papers/transfer.tex#L4016) | [FF81Assembly](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/RankThree/PartTwo/Sec21/FF81Assembly.lean#L207-L224) | lines 207–224 |
| [11.18](../Papers/transfer.tex#L4022) | [RankThreeEven](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Assembly/RankThreeEven.lean#L2720-L2728) | lines 2720–2728 |

## Section 12

[The twenty-six sporadic presentations](../Papers/transfer.tex#L4051)

[Supplement 29](T29.md) · [Application check](T29/Reading.md)

Further notes include [29](T29.md), [29 Edition](T29/Edition.md), [30 Review](T30/Review.md), [29 Reading](T29/Reading.md), [28 Edition](T28/Edition.md), [28 Faces](T28/Faces.md), [29 Sources](T29/Sources.md).

| Use | Proof | Passage |
| --- | --- | --- |
| [12.01](../Papers/transfer.tex#L4055) | [NativeSporadic](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Blueprint/NativeSporadic.lean#L12-L187) | model, lines 12–187 |
| [12.02](../Papers/transfer.tex#L4072) | [BBound](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Shared/Sporadic/Bridge/BBound.lean#L35-L63) | the sporadic comparison, lines 35–63 |
| [12.03](../Papers/transfer.tex#L4141) | [J4Surj](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Sporadic/Bridge/J4Surj.lean#L28-L65) | the $J_4$ comparison, lines 28–65 |
| [12.04](../Papers/transfer.tex#L4348) | [ThData](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Sporadic/Bridge/ThData.lean#L13-L43) | the Thompson data, lines 13–43 |
| [12.05](../Papers/transfer.tex#L4480) | [ASegThreeC](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Monster/Tri/ASegThreeC.lean#L44-L139) | the $3C$ path argument, lines 44–139 |
| [12.06](../Papers/transfer.tex#L4481) | [ASegShorten](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Monster/Tri/ASegShorten.lean#L71-L182) | the shortening argument, lines 71–182 |
| [12.07](../Papers/transfer.tex#L4567) | [Y443Split](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Sporadic/Bridge/Y443Split.lean#L329-L566) | the Monster comparison, lines 329–566 |
| [12.08](../Papers/transfer.tex#L4607) | [BData](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Sporadic/Bridge/BData.lean#L45-L155) | the binary construction, lines 45–155 |
| [12.09](../Papers/transfer.tex#L4624) | [Final](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/RankThree/PartOne/TCB/Final.lean#L20-L38) | the forward application, lines 20–38 |
| [12.10](../Papers/transfer.tex#L4627) | [CatalogAgree](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Adapters/CatalogAgree.lean#L15-L27) | reverse implication, lines 15–27 |
| [12.11](../Papers/transfer.tex#L4629) | [ComponentType](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Assembly/ComponentType.lean#L2618-L2621) | the $M_{11}$ case, lines 2618–2621 |

## Section 13

[Comparison of the catalogues](../Papers/transfer.tex#L4631)

[Supplement 30](T30.md) · [Application check](T30/Reading.md)

Further notes include [30 Classical](T30/Classical.md), [30 Exceptional](T30/Exceptional.md), [30 Suzuki](T30/Suzuki.md), [30](T30.md).

| Use | Proof | Passage |
| --- | --- | --- |
| [13.01](../Papers/transfer.tex#L4634) | [Catalog](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Blueprint/Catalog.lean#L125-L149) | second catalogue, lines 125–149 |
| [13.02](../Papers/transfer.tex#L4658) | [Final](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/RankThree/PartOne/TCB/Final.lean#L20-L38) | the proper-section argument, lines 20–38 |
| [13.03](../Papers/transfer.tex#L4660) | [CatalogAgree](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Adapters/CatalogAgree.lean#L15-L27) | the return to the index, lines 15–27 |
| [13.04](../Papers/transfer.tex#L4673) | [StatedDefs](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Open/StatedDefs.lean#L16-L92) | matrix definitions, lines 16–92 |
| [13.05](../Papers/transfer.tex#L4700) | [ComponentTypeDefs](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Assembly/ComponentTypeDefs.lean#L32-L93) | component type, lines 32–93 |
| [13.06](../Papers/transfer.tex#L4814) | [Chevalley](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Blueprint/Chevalley.lean#L12-L151) | the full root module, lines 12–151 |
| [13.07](../Papers/transfer.tex#L4900) | [Catalog](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Blueprint/Catalog.lean#L54-L94) | relation subgroup, lines 54–94 |
| [13.08](../Papers/transfer.tex#L4955) | [CTBKProperLocalBTauCeti](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Open/CTBKProperLocalBTauCeti.lean#L1350-L1362) | the local component argument, lines 1350–1362 |
| [13.09](../Papers/transfer.tex#L4957) | [QuasithinDefs](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Assembly/QuasithinDefs.lean#L14-L39) | the quasithin cases, lines 14–39 |
| [13.10](../Papers/transfer.tex#L4960) | [CatalogTransport](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Assembly/CatalogTransport.lean#L31-L50) | version with all sections, lines 31–50 |
| [13.11](../Papers/transfer.tex#L4966) | [Schreier](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/RankThree/PartOne/TCB/Schreier.lean#L12-L14) | the Schreier implication, lines 12–14 |
| [13.12](../Papers/transfer.tex#L4969) | [Assembly](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Yardstones/Me2c15c2c995a/Assembly.lean#L301-L320) | rank-three split, lines 301–320 |

## Section 14

[Components in involution centralizers](../Papers/transfer.tex#L4977)

[Supplement 06](T06.md) · [Application check](T06/Reading.md)

Further notes include [06 Balance](T06/Balance.md), [06](T06.md), [06 Four](T06/Four.md), [10](T10.md), [01](T01.md), [13](T13.md), [09 Reading](T09/Reading.md), [07 Review](T07/Review.md), [06 Solomon](T06/Solomon.md), [06 Small](T06/Small.md), [30](T30.md), [06 Foote](T06/Foote.md), [14](T14.md), [29](T29.md).

| Use | Proof | Passage |
| --- | --- | --- |
| [14.01](../Papers/transfer.tex#L5017) | [CL_LIT_Gorenstein_Walter_L_balance](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Milestones/CL_LIT_Gorenstein_Walter_L_balance.lean) | Gorenstein–Walter balance |
| [14.02](../Papers/transfer.tex#L5020) | [LBalanceCore](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/ComponentClassification/LBalanceCore.lean#L16-L94) | the element case, lines 16–94 |
| [14.03](../Papers/transfer.tex#L5039) | [Reduction](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Yardstones/Md42047359a2a/Reduction.lean#L63-L257) | the orbit calculation, lines 63–257 |
| [14.04](../Papers/transfer.tex#L5088) | [GSThmB82CIRed](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/ComponentClassification/GSThmB82CIRed.lean#L78-L95) | the diagonal comparison, lines 78–95 |
| [14.05](../Papers/transfer.tex#L5118) | [UnbalancedLayerOddCoreUnbalancingTriple](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/ComponentClassification/UnbalancedLayerOddCoreUnbalancingTriple.lean#L15-L46) | the lift, lines 15–46 and 56–145 |
| [14.06](../Papers/transfer.tex#L5184) | [Main](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/ProperTwoGeneratedCore/Lemma37/Main.lean#L12-L19) | the proper core lemma, lines 12–19 |
| [14.07](../Papers/transfer.tex#L5210) | [GSFMMaximal](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/ComponentClassification/GSFMMaximal.lean#L77-L101) | the maximal triple argument, lines 77–101 |
| [14.08](../Papers/transfer.tex#L5254) | [TBLitL34FUMOfNT44](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/ComponentClassification/TBLitL34FUMOfNT44.lean#L28-L57) | the terminal argument, lines 28–57 and 100–112 |
| [14.09](../Papers/transfer.tex#L5259) | [GrSLitL34TerminalFullCover](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/ComponentClassification/GrSLitL34TerminalFullCover.lean#L44-L113) | the full cover argument, lines 44–113 |
| [14.10](../Papers/transfer.tex#L5269) | [CanonicalRoute](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/ComponentClassification/GS79bSec5/CanonicalRoute.lean#L2071-L2161) | the exceptional cases, lines 2071–2161 |
| [14.11](../Papers/transfer.tex#L5272) | [GrSLitL34Sec5SPumpUpFour](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/ComponentClassification/GrSLitL34Sec5SPumpUpFour.lean#L20-L66) | lines 20–66 |
| [14.12](../Papers/transfer.tex#L5287) | [CTUFrontierFlat](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/ComponentClassification/CTUFrontierFlat.lean#L1034-L1050) | lines 1034–1050 |
| [14.13](../Papers/transfer.tex#L5305) | [GSThmB81FinalE6](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/ComponentClassification/GSThmB81FinalE6.lean#L51) | the sixth exit, line 51 |
| [14.14](../Papers/transfer.tex#L5317) | [GSLitInputs](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/ComponentClassification/GSLitInputs.lean#L134-L183) | the maximality and Harris implications, lines 134–183 |
| [14.15](../Papers/transfer.tex#L5325) | [FooteLitSkeleton](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/ComponentClassification/FooteLitSkeleton.lean#L12-L62) | Foote's reduction, lines 12–62 |
| [14.16](../Papers/transfer.tex#L5334) | [Foote5GH74](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/ComponentClassification/Foote5GH74.lean#L144-L154) | Foote's rank exclusion, lines 144–154 |
| [14.17](../Papers/transfer.tex#L5345) | [FooteMarkedRelative](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/ComponentClassification/FooteMarkedRelative.lean#L1189-L1242) | the proper-section step, lines 1189–1242 |
| [14.18](../Papers/transfer.tex#L5352) | [GSFMTripleBranchU](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/ComponentClassification/GSFMTripleBranchU.lean#L30-L43) | the triple branch, lines 30–43 |
| [14.19](../Papers/transfer.tex#L5370) | [GSLitTripleBranch](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/ComponentClassification/GSLitTripleBranch.lean#L181-L285) | lines 181–285 |
| [14.20](../Papers/transfer.tex#L5405) | [ComponentType](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Assembly/ComponentType.lean#L2611-L2627) | lines 2611–2627 and 2683–2688 |

## Section 15

[Selection in involution centralizers](../Papers/transfer.tex#L5417)

[Supplement 07](T07.md) · [Application check](T07/Reading.md)

Further notes include [07](T07.md), [07 Models](T07/Models.md), [29 Sources](T29/Sources.md), [30 Edition](T30/Edition.md), [07 Large](T07/Large.md), [07 Fischer](T07/Fischer.md), [07 Edition](T07/Edition.md), [07 Solomon](T07/Solomon.md), [13 Solomon](T13/Solomon.md), [10](T10.md).

| Use | Proof | Passage |
| --- | --- | --- |
| [15.01](../Papers/transfer.tex#L5468) | [CatalogueSchreierAssembly](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/ComponentClassification/CatalogueSchreierAssembly.lean#L20-L73) | the outer group argument, lines 20–73 |
| [15.02](../Papers/transfer.tex#L5470) | [CatalogueUAlmostSimple](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/ComponentClassification/CatalogueUAlmostSimple.lean#L91-L155) | the centralizer argument, lines 91–155 |
| [15.03](../Papers/transfer.tex#L5497) | [AmbientTwistedFrobeniusFixedNormalizer](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LieType/Chevalley/AmbientTwistedFrobeniusFixedNormalizer.lean#L52-L102) | lines 52–102 |
| [15.04](../Papers/transfer.tex#L5718) | [Reduction](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Yardstones/Md42047359a2a/Reduction.lean#L669-L796) | lines 669–796 |
| [15.05](../Papers/transfer.tex#L5720) | [FooteLitCoreHe](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/ComponentClassification/FooteLitCoreHe.lean#L20-L37) | the Held step, lines 20–37 and 143–152 |
| [15.06](../Papers/transfer.tex#L5730) | [StandardRecognitionCatalogRoute](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/ComponentClassification/StandardRecognitionCatalogRoute.lean#L923-L940) | lines 923–940 |
| [15.07](../Papers/transfer.tex#L5748) | [Solomon75Sec6Final](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/OddStandard/Solomon75Sec6Final.lean#L33-L93) | Solomon's argument, lines 33–93 |
| [15.08](../Papers/transfer.tex#L5769) | [Solomon75Thm11Mono](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/OddStandard/Solomon75Thm11Mono.lean#L39-L87) | intersection argument, lines 39–87 |
| [15.09](../Papers/transfer.tex#L5793) | [Solomon75Sec5Final](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/OddStandard/Solomon75Sec5Final.lean#L96-L109) | maximality argument, lines 96–109 |
| [15.10](../Papers/transfer.tex#L5810) | [Solomon75T11b](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/OddStandard/Solomon75T11b.lean#L20-L45) | lines 20–45 |
| [15.11](../Papers/transfer.tex#L5825) | [JankoWongMain](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Sporadic/Recognition/JankoWongMain.lean#L23-L32) | McLaughlin recognition, lines 23–32 |
| [15.12](../Papers/transfer.tex#L5827) | [LyonsFinalCert](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Sporadic/Recognition/LyonsFinalCert.lean#L60-L65) | Lyons recognition, lines 60–65 |
| [15.13](../Papers/transfer.tex#L5837) | [BlowUpBC](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/OddStandard/HigherRank/BlowUpBC.lean#L14-L46) | the odd standard subgroup argument, lines 14–46 |
| [15.14](../Papers/transfer.tex#L5846) | [AschbacherWalterSchurReduction](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/ComponentClassification/AschbacherWalterSchurReduction.lean#L307-L353) | the linear case, lines 307–353 |
| [15.15](../Papers/transfer.tex#L5878) | [OddCoreFreeInvolutionLayer](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/ComponentInitial/OddCoreFreeInvolutionLayer.lean#L19-L48) | the layer lemma, lines 19–48 |
| [15.16](../Papers/transfer.tex#L5884) | [KProperLocalBPumpUp](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/ComponentInitial/KProperLocalBPumpUp.lean#L32-L36) | lines 32–36 |
| [15.17](../Papers/transfer.tex#L5953) | [NormalFourExistence](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/ProperTwoGeneratedCore/NormalFourExistence.lean#L14-L80) | lines 14–80 |
| [15.18](../Papers/transfer.tex#L5984) | [BlockFactorContainmentAll](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/ComponentInitial/BlockFactorContainmentAll.lean#L233-L316) | factor containment lemma, lines 233–316 |

## Section 16

[Recognition from a standard subgroup](../Papers/transfer.tex#L5992)

[Supplement 08](T08.md) · [Application check](T08/Reading.md)

Further notes include [08 ModelInputs](T08/ModelInputs.md), [08 Review](T08/Review.md), [08](T08.md), [10](T10.md).

| Use | Proof | Passage |
| --- | --- | --- |
| [16.01](../Papers/transfer.tex#L6019) | [CatLeafInputs](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/ComponentClassification/CatLeafInputs.lean#L26-L87) | the order formulas, lines 26–87 |
| [16.02](../Papers/transfer.tex#L6054) | [CatLeafOddB](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/ComponentClassification/CatLeafOddB.lean#L23-L289) | the fixed group calculations, lines 23–289 |
| [16.03](../Papers/transfer.tex#L6086) | [GS82PumpInputs](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/ComponentClassification/GS82PumpInputs.lean#L24-L35) | lines 24–35 and 81–102 |
| [16.04](../Papers/transfer.tex#L6110) | [GSThmBInputs](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/ComponentClassification/GSThmBInputs.lean#L16-L41) | restricted list, lines 16–41 |
| [16.05](../Papers/transfer.tex#L6118) | [RestrictedStdReduction](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/ComponentClassification/RestrictedStdReduction.lean#L173-L264) | the reduction, lines 173–264 |
| [16.06](../Papers/transfer.tex#L6120) | [RestrictedStdAssembly](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/ComponentClassification/RestrictedStdAssembly.lean#L13-L80) | the tests, lines 13–80 |
| [16.07](../Papers/transfer.tex#L6139) | [M12J2CoverDisplacement](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/ComponentClassification/M12J2CoverDisplacement.lean#L46-L194) | the displacement calculation, lines 46–194 |
| [16.08](../Papers/transfer.tex#L6169) | [M12J2CoverData](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/ComponentClassification/M12J2CoverData.lean#L13-L31) | the cover data, lines 13–31 |
| [16.09](../Papers/transfer.tex#L6211) | [StandardRecognitionCatalogRoute](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/ComponentClassification/StandardRecognitionCatalogRoute.lean#L923-L972) | the standard recognition argument, lines 923–972 |
| [16.10](../Papers/transfer.tex#L6247) | [EvenStandardExact](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Blueprint/EvenStandardExact.lean#L22-L38) | the residual list, lines 22–38 |

## Section 17

[Standard subgroups with a centralizing four-group](../Papers/transfer.tex#L6258)

[Supplement 09](T09.md) · [Application check](T09/Reading.md)

Further notes include [09](T09.md), [29](T29.md), [16](T16.md), [13](T13.md), [11](T11.md).

| Use | Proof | Passage |
| --- | --- | --- |
| [17.01](../Papers/transfer.tex#L6281) | [RankTwoStandardAssembly](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/ComponentClassification/RankTwoStandardAssembly.lean#L42-L97) | the standard subgroup theorem, lines 42–97 |
| [17.02](../Papers/transfer.tex#L6283) | [StandardRecognitionCatalogRoute](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/ComponentClassification/StandardRecognitionCatalogRoute.lean#L923-L949) | lines 923–949 of the reduction |
| [17.03](../Papers/transfer.tex#L6344) | [AS76bDefs](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/ComponentClassification/AS76bDefs.lean#L78-L113) | 3.2 and 3.3 and the configuration at lines 78–113 |
| [17.04](../Papers/transfer.tex#L6388) | [RankTwoSporadicYCriterion](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/ComponentClassification/RankTwoSporadicYCriterion.lean#L83-L150) | the inner action argument, lines 83–150 |
| [17.05](../Papers/transfer.tex#L6394) | [Asc76S5Dihedral](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/ComponentClassification/Asc76S5Dihedral.lean#L240) | dihedral argument, lines 240 ff. |
| [17.06](../Papers/transfer.tex#L6400) | [RankTwoSporadicM12EndOverlap](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/ComponentClassification/RankTwoSporadicM12EndOverlap.lean#L432-L509) | overlap argument, lines 432–509 |
| [17.07](../Papers/transfer.tex#L6406) | [M12CoverAut](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/ComponentClassification/M12CoverAut.lean#L428-L434) | the automorphism calculation, lines 428–434 |
| [17.08](../Papers/transfer.tex#L6419) | [RankTwoSporadicFinal](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/ComponentClassification/RankTwoSporadicFinal.lean#L461-L497) | the sporadic exclusion, lines 461–497 |
| [17.09](../Papers/transfer.tex#L6469) | [GMS78Sec5RuLeaf](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/ComponentClassification/GMS78Sec5RuLeaf.lean#L53-L69) | the centralizer calculation, lines 53–69 |
| [17.10](../Papers/transfer.tex#L6476) | [GMS78Sec5Setup](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/ComponentClassification/GMS78Sec5Setup.lean#L14-L17) | the Suzuki assertion, lines 14–17 |
| [17.11](../Papers/transfer.tex#L6478) | [GMS78Sec5DempwolffMin](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/ComponentClassification/GMS78Sec5DempwolffMin.lean#L19-L53) | the induction at lines 19–53 |
| [17.12](../Papers/transfer.tex#L6514) | [AS81Main](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/ComponentClassification/AS81Main.lean#L17-L29) | construction at lines 17–29 |
| [17.13](../Papers/transfer.tex#L6546) | [AS81Open](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/ComponentClassification/AS81Open.lean#L199-L246) | degree-three theorem, lines 199–246 |
| [17.14](../Papers/transfer.tex#L6585) | [AS81Sec3Model](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/ComponentClassification/AS81Sec3Model.lean#L228-L232) | coordinates at lines 228–232 |
| [17.15](../Papers/transfer.tex#L6587) | [AS81Sec3Co1TwoB](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/ComponentClassification/AS81Sec3Co1TwoB.lean#L68-L79) | their use at lines 68–79 |
| [17.16](../Papers/transfer.tex#L6590) | [RankTwoExceptionalCo1HoltFreeGen](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/ComponentClassification/RankTwoExceptionalCo1HoltFreeGen.lean#L180) | recognition at lines 180 ff. |

## Section 18

[The sectional two-rank argument](../Papers/transfer.tex#L6609)

[Supplement 10](T10.md) · [Application check](T10/Reading.md)

Further notes include [29](T29.md), [30](T30.md), [10](T10.md), [04 RankTwo](T04/RankTwo.md), [05](T05.md), [16](T16.md), [04](T04.md), [03 Twists](T03/Twists.md), [01](T01.md), [11](T11.md), [12](T12.md), [22](T22.md).

| Use | Proof | Passage |
| --- | --- | --- |
| [18.01](../Papers/transfer.tex#L6621) | [Conclusion](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/GH74/Conclusion.lean#L11-L26) | the sectional conclusion, lines 11–26 |
| [18.02](../Papers/transfer.tex#L6659) | [ComponentTypeDefs](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Assembly/ComponentTypeDefs.lean#L23-L30) | the standard subgroup definition, lines 23–30 |
| [18.03](../Papers/transfer.tex#L6674) | [Final](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/GH74/Filter/Final.lean#L29-L43) | the filter, lines 29–43 |
| [18.04](../Papers/transfer.tex#L6726) | [KGH](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/GH74/KGH.lean#L14-L61) | the small-rank reduction, lines 14–61 |
| [18.05](../Papers/transfer.tex#L6761) | [Bender](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/GH74/Bender.lean#L31-L63) | the Bender group calculation, lines 31–63 |
| [18.06](../Papers/transfer.tex#L6765) | [NoComponent](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/GH74/NoComponent.lean#L51-L59) | the layer test, lines 51–59 |
| [18.07](../Papers/transfer.tex#L6769) | [Assembly](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/GH74/Assembly.lean#L52-L65) | the abelian Sylow case, lines 52–65 |
| [18.08](../Papers/transfer.tex#L6772) | [Basic](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/GH74/E2/Basic.lean#L11-L19) | the restricted hypotheses, lines 11–19 |
| [18.09](../Papers/transfer.tex#L6775) | [Types](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/GH74/GLS/Types.lean#L31-L51) | the type definitions, lines 31–51 |
| [18.10](../Papers/transfer.tex#L6776) | [FinalAssemblyG](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/GH74/FinalAssemblyG.lean#L77-L82) | the final case division, lines 77–82 |
| [18.11](../Papers/transfer.tex#L6793) | [Components](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/GH74/E2/Components.lean#L17-L28) | the centralizer analysis, lines 17–28 |
| [18.12](../Papers/transfer.tex#L6796) | [Classes](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/GH74/GLS/Classes.lean#L27-L55) | the component classes, lines 27–55 |
| [18.13](../Papers/transfer.tex#L6801) | [ComponentsShape](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/GH74/E2/ComponentsShape.lean#L109-L296) | the list calculation, lines 109–296 |
| [18.14](../Papers/transfer.tex#L6805) | [EvenLie](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/GH74/E2/EvenLie.lean#L26-L133) | the even-field exclusions, lines 26–133 |
| [18.15](../Papers/transfer.tex#L6819) | [K0Rest](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/GH74/E2/K0Rest.lean#L34-L48) | the double-cover bounds, lines 34–48 |
| [18.16](../Papers/transfer.tex#L6905) | [CL_LIT_GH74_sectional_two_rank_four](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Milestones/CL_LIT_GH74_sectional_two_rank_four.lean#L1311-L1341) | sectional model theorem, lines 1311–1341 |
| [18.17](../Papers/transfer.tex#L6922) | [Classes](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/GH74/GLS/Classes.lean#L27-L62) | the component classes, lines 27–62 |
| [18.18](../Papers/transfer.tex#L6927) | [RouteH](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/GH74/RouteH.lean#L41-L45) | the sectional argument, lines 41–45 |
| [18.19](../Papers/transfer.tex#L6929) | [Types](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/GH74/GLS/Types.lean#L53-L54) | the type definitions, lines 53–54 |
| [18.20](../Papers/transfer.tex#L6930) | [RouteH](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/GH74/RouteH.lean#L29-L33) | the sectional argument, lines 29–33 |
| [18.21](../Papers/transfer.tex#L6934) | [FinalAssemblyDeep13](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/GH74/FinalAssemblyDeep13.lean#L675-L683) | the two odd cases, lines 675–683 and 684–743 |
| [18.22](../Papers/transfer.tex#L6936) | [FinalAssemblyDeep35](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/GH74/FinalAssemblyDeep35.lean#L62-L112) | the component program, lines 62–112 |
| [18.23](../Papers/transfer.tex#L6942) | [FinalAssemblyG](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/GH74/FinalAssemblyG.lean#L45-L71) | the final case division, lines 45–71 |
| [18.24](../Papers/transfer.tex#L6950) | [LTransfer](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/GH74/Generic/S45/LTransfer.lean#L185-L245) | the fusion calculation, lines 185–245 |
| [18.25](../Papers/transfer.tex#L6962) | [HexCoord](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/GH74/GLS/Stage4/HexCoord.lean#L311-L320) | the split hexagon, lines 311–320 |
| [18.26](../Papers/transfer.tex#L6963) | [HexCoordD4](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/GH74/GLS/Stage4/HexCoordD4.lean#L348-L370) | the triality hexagon, lines 348–370 |
| [18.27](../Papers/transfer.tex#L7002) | [P67D4DiagLang](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/GH74/GLS/Stage2/Bender/Thm1/P67D4DiagLang.lean#L198-L241) | the fixed curve calculation, lines 198–241 |
| [18.28](../Papers/transfer.tex#L7014) | [P67D4MnSyl](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/GH74/GLS/Stage2/Bender/Thm1/P67D4MnSyl.lean#L154-L181) | the fixed Sylow calculation, lines 154–181 |
| [18.29](../Papers/transfer.tex#L7038) | [Ivk8P4S55CrossParts](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/GH74/GLS/Stage2/Signalizer/Ivk8P4S55CrossParts.lean#L53-L77) | induction on a subgroup order, lines 53–77 |
| [18.30](../Papers/transfer.tex#L7041) | [Ivk8P4S55StepH5](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/GH74/GLS/Stage2/Signalizer/Ivk8P4S55StepH5.lean#L168) | line 168 |
| [18.31](../Papers/transfer.tex#L7047) | [BkB2G4Induct](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/GH74/GLS/C3/Layer1/BkB2G4Induct.lean#L36-L85) | the inclusion lemma, lines 36–85 |
| [18.32](../Papers/transfer.tex#L7070) | [Proof511Red](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/CGT/Foote82/T66/Proof511Red.lean#L56-L69) | the acting group reduction, lines 56–69 |

## Section 19

[Classical involutions](../Papers/transfer.tex#L7075)

[Supplement 11](T11.md) · [Application check](T11/Reading.md)

Further notes include [11](T11.md), [11 Clifford](T11/Clifford.md), [12](T12.md), [22](T22.md).

| Use | Proof | Passage |
| --- | --- | --- |
| [19.01](../Papers/transfer.tex#L7110) | [CL_LIT_classical_involution_theorem](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Milestones/CL_LIT_classical_involution_theorem.lean#L1422-L1436) | the two implications, lines 1422–1436 |
| [19.02](../Papers/transfer.tex#L7137) | [Induction](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/ClassicalInvolution/Generic/Induction.lean#L111-L163) | general definition, lines 111–163 |
| [19.03](../Papers/transfer.tex#L7139) | [LieSystem](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/ClassicalInvolution/Q3/LieSystem.lean#L12-L52) | case of three, lines 12–52 |
| [19.04](../Papers/transfer.tex#L7164) | [CentralLift](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/ClassicalInvolution/ModelFacts/CentralLift.lean) | lifting argument |
| [19.05](../Papers/transfer.tex#L7194) | [Core](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LieType/Steinberg/Core.lean#L94-L303) | Bruhat reduction, lines 94–303 |
| [19.06](../Papers/transfer.tex#L7256) | [Q3URPhanA3](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/ClassicalInvolution/Q3/Q3URPhanA3.lean#L11-L18) | three-node assertion, lines 11–18 |
| [19.07](../Papers/transfer.tex#L7266) | [Phan3AFinal](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/ClassicalInvolution/Phan/Phan3AFinal.lean#L13-L19) | unitary argument, lines 13–19 |
| [19.08](../Papers/transfer.tex#L7305) | [MilestoneAssemblyWired14](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/ClassicalInvolution/MilestoneAssemblyWired14.lean#L539-L611) | simple steps, lines 539–611, 646–682 |
| [19.09](../Papers/transfer.tex#L7332) | [M11Branch](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/ClassicalInvolution/Q3/M11Branch.lean#L66) | lines 66 ff. |
| [19.10](../Papers/transfer.tex#L7350) | [Q3RecResid](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/ClassicalInvolution/Q3/Q3RecResid.lean#L117-L165) | lines 117–165 |
| [19.11](../Papers/transfer.tex#L7351) | [Q3JIStep3](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/ClassicalInvolution/Q3/Q3JIStep3.lean#L26-L55) | argument of lines 26–55 |
| [19.12](../Papers/transfer.tex#L7361) | [Q3JIRes10](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/ClassicalInvolution/Q3/Q3JIRes10.lean#L57-L87) | fusion argument, lines 57–87 |
| [19.13](../Papers/transfer.tex#L7364) | [Q3JITyped9](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/ClassicalInvolution/Q3/Q3JITyped9.lean#L55-L85) | other argument, lines 55–85 |
| [19.14](../Papers/transfer.tex#L7377) | [MilestoneAssemblyWired9](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/ClassicalInvolution/MilestoneAssemblyWired9.lean#L238-L257) | same induction on its powers, lines 238–257 |
| [19.15](../Papers/transfer.tex#L7387) | [PerfectCase](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/ClassicalInvolution/PerfectCase.lean#L34-L103) | balance argument, lines 34–103 |
| [19.16](../Papers/transfer.tex#L7395) | [Hat2A7Induction](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/ClassicalInvolution/SmallCases/Hat2A7Induction.lean#L88-L142) | $A_7$ induction, lines 88–142 |
| [19.17](../Papers/transfer.tex#L7406) | [Closing](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/ClassicalInvolution/Q3/Closing.lean#L32-L78) | soluble case, lines 32–78, 249–269 |
| [19.18](../Papers/transfer.tex#L7417) | [Witness](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/ClassicalInvolution/QuaternionStructure/Witness.lean#L11-L22) | quaternion structure theorem, lines 11–22 |
| [19.19](../Papers/transfer.tex#L7428) | [TL3CentStep](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/ClassicalInvolution/Q3/TL3CentStep.lean#L170-L194) | restriction to $H\le X$, lines 170–194 |
| [19.20](../Papers/transfer.tex#L7457) | [QuatLieLT0](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/CGT/PushingUpLit/SolKNA/QuatLieLT0.lean#L30) | normalizer calculation, lines 30 ff. |
| [19.21](../Papers/transfer.tex#L7472) | [QuatLieCITLift](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/CGT/PushingUpLit/SolKNA/QuatLieCITLift.lean#L32-L74) | lines 32–74 |
| [19.22](../Papers/transfer.tex#L7493) | [PartOneCIT](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/RankThree/PartOne/S12/PartOneCIT.lean#L14-L35) | first rank three alternative, lines 14–35 |
| [19.23](../Papers/transfer.tex#L7495) | [Assembly](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Yardstones/Me2c15c2c995a/Assembly.lean#L233-L249) | uniqueness argument, lines 233–249 |

## Section 20

[Quaternion Sylow groups in involution centralizers](../Papers/transfer.tex#L7498)

[Supplement 12](T12.md) · [Application check](T12/Reading.md)

Further notes include [12](T12.md), [10](T10.md), [22](T22.md), [12 Review](T12/Review.md).

| Use | Proof | Passage |
| --- | --- | --- |
| [20.01](../Papers/transfer.tex#L7523) | [ComponentType](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Assembly/ComponentType.lean#L2682-L2688) | the component argument, lines 2682–2688 |
| [20.02](../Papers/transfer.tex#L7525) | [StandardRecognitionCatalogRoute](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/ComponentClassification/StandardRecognitionCatalogRoute.lean#L969-L972) | standard subgroup argument, lines 969–972 |
| [20.03](../Papers/transfer.tex#L7549) | [TL3Induct](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/ClassicalInvolution/Q3/TL3Induct.lean#L12-L55) | alternatives at lines 12–55, 72–74 |
| [20.04](../Papers/transfer.tex#L7577) | [TL4InductDefs](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/ClassicalInvolution/Q3/TL4InductDefs.lean#L14-L72) | lines 14–72 |
| [20.05](../Papers/transfer.tex#L7587) | [QuaternionComponentWired40](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/ComponentClassification/QuaternionComponentWired40.lean#L233-L250) | step at lines 233–250 |
| [20.06](../Papers/transfer.tex#L7608) | [Q3TKStmt](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/ClassicalInvolution/Q3/Q3TKStmt.lean#L12-L18) | implication at lines 12–18 |
| [20.07](../Papers/transfer.tex#L7641) | [TA3SmallOddLieS](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/ClassicalInvolution/Q3/TA3SmallOddLieS.lean#L25-L36) | lines 25–36 |
| [20.08](../Papers/transfer.tex#L7650) | [SharedRecog](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/ClassicalInvolution/Q3/PhilipHall/Frame/SharedRecog.lean#L137-L149) | lines 137–149, 167, 186 |
| [20.09](../Papers/transfer.tex#L7664) | [TightR4Reduce](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/CGT/PushingUpLit/SolKNA/TightR4Reduce.lean#L110-L146) | reduction at lines 110–146 |
| [20.10](../Papers/transfer.tex#L7681) | [TL3CentStep](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/ClassicalInvolution/Q3/TL3CentStep.lean#L170-L194) | lines 170–194 |
| [20.11](../Papers/transfer.tex#L7684) | [QuatLieCITLift](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/CGT/PushingUpLit/SolKNA/QuatLieCITLift.lean#L40-L41) | lines 40–41, 65–68 |

## Section 21

[Standard subgroups of alternating type](../Papers/transfer.tex#L7756)

[Supplement 13](T13.md) · [Application check](T13/Reading.md)

Further notes include [13](T13.md), [13 Multiplier](T13/Multiplier.md), [13 Solomon](T13/Solomon.md), [12](T12.md), [29](T29.md), [30](T30.md), [07](T07.md), [13 FourPoint](T13/FourPoint.md), [15](T15.md), [13 A5](T13/A5.md), [19 Models](T19/Models.md), [09](T09.md), [13 Embedding](T13/Embedding.md).

| Use | Proof | Passage |
| --- | --- | --- |
| [21.01](../Papers/transfer.tex#L7762) | [StandardRecognitionCatalogRoute](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/ComponentClassification/StandardRecognitionCatalogRoute.lean#L923-L972) | recognition argument, lines 923–972 |
| [21.02](../Papers/transfer.tex#L7956) | [Top](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/OddStandard/SmallF3/Wire/Top.lean#L386-L409) | the subsidiary applications, lines 386–409 |
| [21.03](../Papers/transfer.tex#L7977) | [SolAltLitSCATTwo](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/ComponentClassification/SolAltLitSCATTwo.lean#L22-L29) | the odd degree case, lines 22–29 |
| [21.04](../Papers/transfer.tex#L8044) | [AS76bLemma34](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/ComponentClassification/AS76bLemma34.lean#L382-L404) | the normal closure lemma, lines 382–404 |
| [21.05](../Papers/transfer.tex#L8080) | [AS81Open](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/ComponentClassification/AS81Open.lean#L154-L163) | the rank-two argument, lines 154–163 and 204–212 |
| [21.06](../Papers/transfer.tex#L8083) | [A5NoKProper](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/StandardComponent/AschbacherSeitz/A5NoKProper.lean#L171-L193) | the reduction, lines 171–193 |
| [21.07](../Papers/transfer.tex#L8087) | [EmbAltK3](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/CGT/PushingUpLit/CGT6/EmbAltK3.lean#L270-L317) | the embedding argument, lines 270–317 |

## Section 22

[Odd classical components](../Papers/transfer.tex#L8125)

[Supplement 14](T14.md) · [Application check](T14/Reading.md)

Further notes include [14](T14.md), [03 Twists](T03/Twists.md), [07](T07.md), [08 Isomorphisms](T08/Isomorphisms.md), [13 Review](T13/Review.md).

| Use | Proof | Passage |
| --- | --- | --- |
| [22.01](../Papers/transfer.tex#L8147) | [CatLeafInputs](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/ComponentClassification/CatLeafInputs.lean#L17-L24) | fixed-component comparison, lines 17–24 |
| [22.02](../Papers/transfer.tex#L8237) | [HarrisLit82T1F3FGFourSub](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/ComponentClassification/HarrisLit82T1F3FGFourSub.lean#L238-L257) | the subnormality test, lines 238–257 |
| [22.03](../Papers/transfer.tex#L8240) | [HarrisLit82T1F3FGFourInd](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/ComponentClassification/HarrisLit82T1F3FGFourInd.lean#L84-L98) | the second comparison, lines 84–98 and 183 |
| [22.04](../Papers/transfer.tex#L8244) | [HarrisLit82T1F3FGSol](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/ComponentClassification/HarrisLit82T1F3FGSol.lean#L29-L96) | invocation at lines 29–96 |
| [22.05](../Papers/transfer.tex#L8251) | [HarrisLit82T1OfCI](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/ComponentClassification/HarrisLit82T1OfCI.lean#L43-L121) | Harris's first theorem, lines 43–121 |
| [22.06](../Papers/transfer.tex#L8268) | [KProperComponentLocalBLeavesFlat](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/ComponentClassification/KProperComponentLocalBLeavesFlat.lean#L1091-L1154) | lines 1091–1154, 1185–1214 and 1322–1344 |
| [22.07](../Papers/transfer.tex#L8274) | [HarrisLitSetup](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/ComponentClassification/HarrisLitSetup.lean#L78-L136) | the line argument, lines 78–136 |
| [22.08](../Papers/transfer.tex#L8288) | [HSFLitKDSkeleton](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/ComponentClassification/HSFLitKDSkeleton.lean#L312-L332) | Sylow comparison, lines 312–332 |
| [22.09](../Papers/transfer.tex#L8303) | [GHarrisE16e](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/ComponentClassification/GHarrisE16e.lean#L175-L198) | the strongly closed sixteen argument, lines 175–198 |
| [22.10](../Papers/transfer.tex#L8309) | [HarrisLitAssembly411](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/ComponentClassification/HarrisLitAssembly411.lean#L12-L45) | second maximum, lines 12–45 |
| [22.11](../Papers/transfer.tex#L8324) | [HarrisLitFamily](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/ComponentClassification/HarrisLitFamily.lean#L15-L31) | lines 15–31 |
| [22.12](../Papers/transfer.tex#L8332) | [CanonicalRoute](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/ComponentClassification/GS79bSec5/CanonicalRoute.lean#L2047-L2064) | lines 2047–2064 |
| [22.13](../Papers/transfer.tex#L8336) | [GSLitInputs](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/ComponentClassification/GSLitInputs.lean#L174-L183) | lines 174–183 |
| [22.14](../Papers/transfer.tex#L8353) | [StandardRecognitionCatalogRoute](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/ComponentClassification/StandardRecognitionCatalogRoute.lean#L923-L956) | standard subgroup comparison, lines 923–956 |
| [22.15](../Papers/transfer.tex#L8368) | [Definitions](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Yardstones/M0362f3a873a3/Definitions.lean#L28-L30) | lines 28–30 |
| [22.16](../Papers/transfer.tex#L8371) | [Mult](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/OddStandard/L2Ree/Mult.lean#L16-L26) | lines 16–26 |
| [22.17](../Papers/transfer.tex#L8377) | [Leaves](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/OddStandard/HigherRank/Leaves.lean#L27-L43) | higher rank hypotheses, lines 27–43 |
| [22.18](../Papers/transfer.tex#L8383) | [ClassicalMember](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/OddStandard/HigherRank/ClassicalMember.lean#L36-L82) | lines 36–82 |
| [22.19](../Papers/transfer.tex#L8420) | [BlowUpA](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/OddStandard/HigherRank/BlowUpA.lean#L29-L64) | lines 29–64 |
| [22.20](../Papers/transfer.tex#L8426) | [ResidualOddLie](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/OddStandard/ResidualOddLie.lean#L79-L94) | lines 79–94 |
| [22.21](../Papers/transfer.tex#L8444) | [IdentMain](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/OddStandard/HigherRank/F3/IdentMain.lean#L13-L32) | lines 13–32 |

## Section 23

[Even standard subgroups and a cyclic Sylow condition](../Papers/transfer.tex#L8447)

[Supplement 15](T15.md) · [Application check](T15/Reading.md)

Further notes include [25 Scalars](T25/Scalars.md), [15](T15.md), [03 Twists](T03/Twists.md), [16](T16.md).

| Use | Proof | Passage |
| --- | --- | --- |
| [23.01](../Papers/transfer.tex#L8540) | [RootLocalComponentFree](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LieType/Chevalley/RootLocalComponentFree.lean#L70-L199) | the local calculation, lines 70–199 |
| [23.02](../Papers/transfer.tex#L8542) | [RootWeightOptimalFiltration](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LieType/Chevalley/RootWeightOptimalFiltration.lean#L157-L168) | the optimization over a sphere, lines 157–168 and 310–339 |
| [23.03](../Papers/transfer.tex#L8568) | [RootWeightOptimalParabolic](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LieType/Chevalley/RootWeightOptimalParabolic.lean#L348-L361) | the positive weight calculation, lines 348–361 |
| [23.04](../Papers/transfer.tex#L8613) | [RootWeightOptimalParabolic](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LieType/Chevalley/RootWeightOptimalParabolic.lean#L313-L347) | lines 313–347 and 381–388 |
| [23.05](../Papers/transfer.tex#L8641) | [RootLocalComponentFree](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LieType/Chevalley/RootLocalComponentFree.lean#L103-L165) | the radical calculation, lines 103–165 |
| [23.06](../Papers/transfer.tex#L8654) | [CatLeafEvenNoComponent](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/ComponentClassification/CatLeafEvenNoComponent.lean#L39-L192) | the family calculations, lines 39–192 |
| [23.07](../Papers/transfer.tex#L8664) | [CatLeafProofEvenOuter](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/ComponentClassification/CatLeafProofEvenOuter.lean#L15-L25) | family split, lines 15–25 |
| [23.08](../Papers/transfer.tex#L8688) | [EvenQuadraticGraphFieldDescent](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LieType/Chevalley/EvenQuadraticGraphFieldDescent.lean#L86-L201) | quadratic calculation, lines 86–201 |
| [23.09](../Papers/transfer.tex#L8690) | [EvenTrialityOuterInvolutions](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LieType/Chevalley/EvenTrialityOuterInvolutions.lean#L127-L198) | triality calculation, lines 127–198 |
| [23.10](../Papers/transfer.tex#L8719) | [CatLeafInputs](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/ComponentClassification/CatLeafInputs.lean#L89-L97) | three possibilities, lines 89–97 |
| [23.11](../Papers/transfer.tex#L8747) | [E6PilotInnerActionOuter](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/SeitzReduction/E6PilotInnerActionOuter.lean#L316-L388) | the divisibility argument, lines 316–388 and 524–554 |
| [23.12](../Papers/transfer.tex#L8754) | [LeviJZeroSLThreeIso](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/EvenBN/TrialityD4/LeviJZeroSLThreeIso.lean#L81-L131) | triality Levi, lines 81–131 |
| [23.13](../Papers/transfer.tex#L8757) | [OmegaPilotEightTrialitySpin](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/SeitzReduction/OmegaPilotEightTrialitySpin.lean#L177-L299) | diagram action, lines 177–299 |
| [23.14](../Papers/transfer.tex#L8867) | [SteinbergEvenTwoMultiplierFrontier](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/ComponentInitial/SteinbergEvenTwoMultiplierFrontier.lean#L18-L45) | lines 18–45 |
| [23.15](../Papers/transfer.tex#L8873) | [SteinbergEvenResidualAssembly](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/ComponentInitial/SteinbergEvenResidualAssembly.lean#L62-L78) | lines 62–78 |
| [23.16](../Papers/transfer.tex#L8878) | [SeitzBranches](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/SeitzReduction/SeitzBranches.lean#L41-L90) | Seitz reduction, lines 41–90 |
| [23.17](../Papers/transfer.tex#L8887) | [RankOneKernel](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/SeitzReduction/RankOneKernel.lean#L14-L34) | lines 14–34 |
| [23.18](../Papers/transfer.tex#L8899) | [RankOneU3StarBound](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/SeitzReduction/RankOneU3StarBound.lean#L307-L461) | lines 307–461 |
| [23.19](../Papers/transfer.tex#L8933) | [SteinbergEvenBNRankTwoFrontier](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/ComponentInitial/SteinbergEvenBNRankTwoFrontier.lean#L12-L97) | lines 12–97 |
| [23.20](../Papers/transfer.tex#L8943) | [Reduction](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Yardstones/M41b0c98b3153/Reduction.lean#L19-L93) | rank two exclusions, lines 19–93 |
| [23.21](../Papers/transfer.tex#L8951) | [Selector](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/EvenBN/GMSK/Selector.lean#L12-L26) | linear comparison, lines 12–26 |
| [23.22](../Papers/transfer.tex#L8969) | [Children](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/EvenSmallLie/Children.lean#L13-L92) | nine ordinary implications, lines 13–92 |
| [23.23](../Papers/transfer.tex#L8977) | [StandardRecognitionCatalogRoute](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/ComponentClassification/StandardRecognitionCatalogRoute.lean#L957-L967) | the recognition argument, lines 957–967 |

## Section 24

[Multipliers and exceptional standard components](../Papers/transfer.tex#L8980)

[Supplement 16](T16.md) · [Application check](T16/Reading.md)

Further notes include [16](T16.md), [29 Sources](T29/Sources.md), [30 Edition](T30/Edition.md), [16 Edition](T16/Edition.md), [16 NormalizerReview](T16/NormalizerReview.md), [30](T30.md).

| Use | Proof | Passage |
| --- | --- | --- |
| [24.01](../Papers/transfer.tex#L8990) | [GriessAllModels](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LieType/Steinberg/CentralExt/GriessAllModels.lean#L25-L139) | the multiplier theorem, lines 25–139 |
| [24.02](../Papers/transfer.tex#L8992) | [GriessNativeModels](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LieType/Steinberg/CentralExt/GriessNativeModels.lean#L18-L350) | its model comparison, lines 18–350 |
| [24.03](../Papers/transfer.tex#L8998) | [MultiplierDefs](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Blueprint/MultiplierDefs.lean#L11-L44) | the table, lines 11–44 |
| [24.04](../Papers/transfer.tex#L9028) | [TwistedE6TwoMultiplierRow](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LieType/Steinberg/CentralExt/TwistedE6TwoMultiplierRow.lean#L140-L228) | isomorphism, lines 140–228 |
| [24.05](../Papers/transfer.tex#L9042) | [SUOddFieldThree](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LieType/Steinberg/CentralExt/SUOddFieldThree.lean#L276-L399) | the descent by two for odd unitary dimension over three, lines 276–399 |
| [24.06](../Papers/transfer.tex#L9051) | [Bridge](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LieType/Steinberg/Bridge.lean#L246-L283) | root group hypotheses, lines 246–283 |
| [24.07](../Papers/transfer.tex#L9092) | [PartB](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LieType/Steinberg/PartB.lean#L27-L43) | hypotheses on $Y$, lines 27–43 |
| [24.08](../Papers/transfer.tex#L9105) | [PartBRankOne](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LieType/Steinberg/PartBRankOne.lean#L33-L550) | rank-one calculation, lines 33–550 |
| [24.09](../Papers/transfer.tex#L9135) | [SmallReeThreeCover](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LieType/Steinberg/CentralExt/SmallReeThreeCover.lean#L616-L646) | three-cover calculation, lines 616–646 |
| [24.10](../Papers/transfer.tex#L9139) | [SmallReeMultiplier](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LieType/Steinberg/CentralExt/SmallReeMultiplier.lean#L21-L50) | fusion, lines 21–50 |
| [24.11](../Papers/transfer.tex#L9146) | [ShortRepresentation](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LieType/Ree/ShortRepresentation.lean#L44-L81) | faithful seven-dimensional representation, lines 44–81 |
| [24.12](../Papers/transfer.tex#L9214) | [C48SporCoverM22](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Quasithin/Background/C48SporCoverM22.lean#L106-L111) | lines 106–111 |
| [24.13](../Papers/transfer.tex#L9248) | [Leaves](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/OddStandard/HigherRank/Leaves.lean#L27-L43) | higher rank hypotheses, lines 27–43 |
| [24.14](../Papers/transfer.tex#L9265) | [Reduction](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/EvenSporadicStandard/Reduction.lean#L107-L171) | sporadic reduction, lines 107–171 |
| [24.15](../Papers/transfer.tex#L9286) | [YCoreHolds](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/OddStandard/HigherRank/YamadaG23/YCoreHolds.lean#L29-L54) | Yamada calculation, lines 29–54 |
| [24.16](../Papers/transfer.tex#L9293) | [Case3False](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/OddStandard/HigherRank/G2Three/Case3False.lean#L41-L101) | elimination, lines 41–101 |

## Section 25

[Quasithin groups and maximal local subgroups](../Papers/transfer.tex#L9428)

[Supplement 17](T17.md) · [Application check](T17/Reading.md)

Further notes include [30](T30.md), [29](T29.md), [10](T10.md), [17 Review](T17/Review.md), [17](T17.md), [18 Confinement](T18/Confinement.md).

| Use | Proof | Passage |
| --- | --- | --- |
| [25.01](../Papers/transfer.tex#L9441) | [Reduction](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Assembly/Reduction.lean#L38-L56) | the reduction, lines 38–56 |
| [25.02](../Papers/transfer.tex#L9443) | [QuasithinDefs](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Assembly/QuasithinDefs.lean#L10-L22) | the local formulation, lines 10–22 |
| [25.03](../Papers/transfer.tex#L9477) | [QuasithinDefs](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Assembly/QuasithinDefs.lean#L43-L71) | lines 43–71 |
| [25.04](../Papers/transfer.tex#L9478) | [QuasithinDefs](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Open/QuasithinDefs.lean#L18-L52) | the equivalent formulation, lines 18–52 |
| [25.05](../Papers/transfer.tex#L9485) | [QTKEAssembly](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/QuasithinUnique/QTKEAssembly.lean#L65-L75) | division into cases, lines 65–75 |
| [25.06](../Papers/transfer.tex#L9697) | [Statements](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Quasithin/H13/Statements.lean#L14-L20) | exceptional list, lines 14–20 |
| [25.07](../Papers/transfer.tex#L9700) | [AssemblyTheoremD](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Quasithin/H13/AssemblyTheoremD.lean#L84-L95) | lines 84–95 |
| [25.08](../Papers/transfer.tex#L9723) | [TheoremEAssembly](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Quasithin/EmptyFaithfulMultiple/TheoremEAssembly.lean#L28-L60) | lines 28–60 |

## Section 26

[Several maximal two-locals without a faithful local](../Papers/transfer.tex#L9734)

[Supplement 18](T18.md) · [Application check](T18/Reading.md)

Further notes include [18](T18.md), [18 Edition](T18/Edition.md), [19 Shared](T19/Shared.md).

| Use | Proof | Passage |
| --- | --- | --- |
| [26.01](../Papers/transfer.tex#L9968) | [TheoremEAssembly](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Quasithin/EmptyFaithfulMultiple/TheoremEAssembly.lean#L44-L60) | the centralizer split, lines 44–60 |
| [26.02](../Papers/transfer.tex#L9970) | [Skeleton](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Quasithin/EmptyFaithful/Skeleton.lean#L14-L64) | the two recognition implications, lines 14–64 |
| [26.03](../Papers/transfer.tex#L10069) | [S14112](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Quasithin/EmptyFaithful/S14112.lean#L15-L24) | 14.1.11, lines 15–24 |
| [26.04](../Papers/transfer.tex#L10070) | [C2PushH129](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Quasithin/Background/C2PushH129.lean#L90-L135) | 14.1.13, lines 90–135 |
| [26.05](../Papers/transfer.tex#L10189) | [T1531Stage1](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Quasithin/EmptyFaithful/T1531Stage1.lean#L16-L63) | 15.3.45, lines 16–63 |

## Section 27

[Recognition from the two actions](../Papers/transfer.tex#L10192)

[Supplement 19](T19.md) · [Application check](T19/Reading.md)

Further notes include [19 Shared](T19/Shared.md), [19 MS](T19/MS.md), [19 Sixteen](T19/Sixteen.md), [19 I16](T19/I16.md), [18 Edition](T18/Edition.md), [19 Local](T19/Local.md), [19 Models](T19/Models.md), [20](T20.md), [20 Trees](T20/Trees.md), [10 Bounded](T10/Bounded.md).

| Use | Proof | Passage |
| --- | --- | --- |
| [27.01](../Papers/transfer.tex#L10203) | [TopAssemblyFrontier21](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Quasithin/EmptyFaithful/TopAssemblyFrontier21.lean#L1426-L1435) | the six-model theorem, lines 1426–1435, 1799–1809 |
| [27.02](../Papers/transfer.tex#L10235) | [C118Class](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Quasithin/Background/C118Class.lean#L13-L66) | lines 13–66 |
| [27.03](../Papers/transfer.tex#L10243) | [CampbellSetting](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/QuasithinUnique/Constrained/Setup/CampbellSetting.lean#L20-L40) | lines 20–40 |
| [27.04](../Papers/transfer.tex#L10254) | [C118Main](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Quasithin/Background/C118Main.lean#L178-L244) | lines 178–244 |
| [27.05](../Papers/transfer.tex#L10265) | [C2Blocks](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Quasithin/Background/C2Blocks.lean#L133-L145) | lines 133–145 |
| [27.06](../Papers/transfer.tex#L10319) | [S153D44](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Quasithin/EmptyFaithful/S153D44.lean#L17-L112) | lines 17–112 |
| [27.07](../Papers/transfer.tex#L10333) | [S153D50](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Quasithin/EmptyFaithful/S153D50.lean#L57-L74) | lines 57–74 |
| [27.08](../Papers/transfer.tex#L10356) | [S153D32](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Quasithin/EmptyFaithful/S153D32.lean#L23-L42) | lines 23–42 |
| [27.09](../Papers/transfer.tex#L10362) | [S153GCount](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Quasithin/EmptyFaithful/S153GCount.lean#L16-L76) | lines 16–76, 95–112 |
| [27.10](../Papers/transfer.tex#L10363) | [TopAssemblyFrontier21](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Quasithin/EmptyFaithful/TopAssemblyFrontier21.lean#L1752-L1766) | lines 1752–1766 |
| [27.11](../Papers/transfer.tex#L10400) | [A38c12FieldOne](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Quasithin/EmptyFaithful/A38c12FieldOne.lean#L25-L46) | lines 25–46 |
| [27.12](../Papers/transfer.tex#L10403) | [SzSurvLocWire](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Quasithin/EmptyFaithful/SzSurvLocWire.lean#L63-L115) | lines 63–115 |
| [27.13](../Papers/transfer.tex#L10406) | [F7](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Quasithin/Background/F7.lean#L323-L354) | lines 323–354 |
| [27.14](../Papers/transfer.tex#L10422) | [S1421QA17Surv11](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Quasithin/EmptyFaithful/S1421QA17Surv11.lean#L17-L49) | lines 17–49 |
| [27.15](../Papers/transfer.tex#L10444) | [F112RGold](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Quasithin/Recognition/F112RGold.lean#L305-L373) | lines 305–373 |
| [27.16](../Papers/transfer.tex#L10463) | [GoldschmidtFan86AsmI3](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Quasithin/Recognition/GoldschmidtFan86AsmI3.lean#L16-L93) | lines 16–93 |
| [27.17](../Papers/transfer.tex#L10465) | [GoldschmidtFan86Sec7Stmt](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Quasithin/Recognition/GoldschmidtFan86Sec7Stmt.lean#L57-L61) | 7.4, lines 57–61 |
| [27.18](../Papers/transfer.tex#L10474) | [GoldschmidtFan86PresTree](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Quasithin/Recognition/GoldschmidtFan86PresTree.lean#L47-L80) | the presentation comparison, lines 47–80 |
| [27.19](../Papers/transfer.tex#L10503) | [S1422Elim](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Quasithin/EmptyFaithful/S1422Elim.lean#L16-L20) | Tits alternative, lines 16–20 and 54–57 |
| [27.20](../Papers/transfer.tex#L10507) | [S1422Setting](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Quasithin/EmptyFaithful/S1422Setting.lean#L59-L67) | the same $T$ is Sylow at both vertices, lines 59–67 |
| [27.21](../Papers/transfer.tex#L10510) | [S1422Sz](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Quasithin/EmptyFaithful/S1422Sz.lean#L223) | the quotient of order twenty, line 223 |
| [27.22](../Papers/transfer.tex#L10531) | [S143Setting](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Quasithin/EmptyFaithful/S143Setting.lean#L137-L161) | lines 137–161 |
| [27.23](../Papers/transfer.tex#L10569) | [S146GoldA](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Quasithin/EmptyFaithful/S146GoldA.lean#L16-L109) | lines 16–109 |
| [27.24](../Papers/transfer.tex#L10584) | [SzMSC12](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Quasithin/EmptyFaithful/SzMSC12.lean#L300-L342) | lines 300–342 |

## Section 28

[Faithful local subgroups in the quasithin case](../Papers/transfer.tex#L10598)

[Supplement 20](T20.md) · [Application check](T20/Reading.md)

Further notes include [20](T20.md), [19 Shared](T19/Shared.md), [03 Twists](T03/Twists.md), [20 Trees](T20/Trees.md), [01](T01.md), [19 I16](T19/I16.md), [19 MS](T19/MS.md).

| Use | Proof | Passage |
| --- | --- | --- |
| [28.01](../Papers/transfer.tex#L10612) | [QT_faithful_local_nonempty_classification](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Milestones/QT_faithful_local_nonempty_classification.lean#L1387-L1393) | the faithful local theorem, lines 1387–1393 |
| [28.02](../Papers/transfer.tex#L10679) | [Statements](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Quasithin/H13/Statements.lean#L14-L31) | the hypotheses of Chapter 13, lines 14–31 |
| [28.03](../Papers/transfer.tex#L10689) | [U3Confined](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Quasithin/H13/U3Confined.lean#L177-L202) | the unitary case, lines 177–202 |
| [28.04](../Papers/transfer.tex#L10709) | [B5Statement](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Quasithin/Background/B5Statement.lean#L159-L229) | five alternatives of B5.6, lines 159–229 |
| [28.05](../Papers/transfer.tex#L10725) | [B4Models](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Quasithin/Background/B4Models.lean#L30-L43) | the module definition, lines 30–43 |
| [28.06](../Papers/transfer.tex#L10748) | [B56Inputs](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Quasithin/Background/B56Inputs.lean#L21-L27) | B5.6, lines 21–27 |
| [28.07](../Papers/transfer.tex#L10751) | [B56Main](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Quasithin/Background/B56Main.lean#L66-L82) | lines 66–82 |
| [28.08](../Papers/transfer.tex#L10781) | [NQTermEvenSymplecticFourImage](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Quasithin/H13/NQTermEvenSymplecticFourImage.lean#L519-L539) | symplectic four-space calculation, lines 519–539 |
| [28.09](../Papers/transfer.tex#L10803) | [J4TypeDefs](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Quasithin/H13/J4TypeDefs.lean#L19-L37) | the triple cover hypothesis, lines 19–37 |
| [28.10](../Papers/transfer.tex#L10815) | [AS91ResHolds823](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Quasithin/H13/AS91ResHolds823.lean#L12-L15) | AS91, lines 12–15 |
| [28.11](../Papers/transfer.tex#L10816) | [AS91Sec8V1Holds](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Quasithin/H13/AS91Sec8V1Holds.lean#L20-L38) | 8.2.3, lines 20–38 |
| [28.12](../Papers/transfer.tex#L10818) | [Ch8Assembly](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Quasithin/Vol2/Ch8Assembly.lean#L21-L31) | 8.2, lines 21–31 |
| [28.13](../Papers/transfer.tex#L10839) | [Str83G4CaseADefs](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Quasithin/Recognition/Stroth/Str83G4CaseADefs.lean#L26-L32) | the Stroth argument, lines 26–32 |
| [28.14](../Papers/transfer.tex#L10867) | [QT_H13_maximal_local_catalog_assembly](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Milestones/QT_H13_maximal_local_catalog_assembly.lean#L1350-L1369) | the Chapter 13 theorem, lines 1350–1369 |
| [28.15](../Papers/transfer.tex#L10869) | [Assembly](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Yardstones/M64f425cd8476/Assembly.lean#L400-L549) | the deduction, lines 400–549 |
| [28.16](../Papers/transfer.tex#L10891) | [LinearSelected](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Quasithin/H13/LinearSelected.lean#L13-L40) | linear exclusion, lines 13–40, 59–79 |
| [28.17](../Papers/transfer.tex#L10898) | [FiveQuotients](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Quasithin/H13/FiveQuotients.lean#L24-L54) | 13.1.2(3), lines 24–54 |
| [28.18](../Papers/transfer.tex#L10905) | [FiveQuotientOddIndexProof](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Quasithin/H13/FiveQuotientOddIndexProof.lean#L150-L304) | the five finite calculations, lines 150–304 |
| [28.19](../Papers/transfer.tex#L10913) | [NQBlockStmt1317Open](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Quasithin/H13/NQBlockStmt1317Open.lean#L16-L34) | 13.1.7, lines 16–34 |
| [28.20](../Papers/transfer.tex#L10916) | [NQCoreT2Holds](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Quasithin/H13/NQCoreT2Holds.lean#L74-L83) | radical normalizer argument, lines 74–83 |
| [28.21](../Papers/transfer.tex#L10918) | [NQBlockStmt1317Setup](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Quasithin/H13/NQBlockStmt1317Setup.lean#L17-L45) | lines 17–45, 105–152 |
| [28.22](../Papers/transfer.tex#L10927) | [NQTermInternalModule](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Quasithin/H13/NQTermInternalModule.lean#L29-L36) | the internal module lemma, lines 29–36 |
| [28.23](../Papers/transfer.tex#L10932) | [NQRigidR1Open](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Quasithin/H13/NQRigidR1Open.lean#L16-L52) | centralizer argument, lines 16–52 |
| [28.24](../Papers/transfer.tex#L10938) | [NQBlockTerminalModule](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Quasithin/H13/NQBlockTerminalModule.lean#L692-L696) | lines 692–696 |
| [28.25](../Papers/transfer.tex#L10948) | [NQBlockEscapingPair](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Quasithin/H13/NQBlockEscapingPair.lean#L110-L128) | lines 110–128 |
| [28.26](../Papers/transfer.tex#L10950) | [NQCoreT2Holds](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Quasithin/H13/NQCoreT2Holds.lean#L60-L72) | confinement lemma, lines 60–72 |
| [28.27](../Papers/transfer.tex#L10953) | [NQCoreT2Assembly](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Quasithin/H13/NQCoreT2Assembly.lean#L37-L57) | the single factor argument, lines 37–57 |
| [28.28](../Papers/transfer.tex#L10960) | [NQBlockTerminalModule](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Quasithin/H13/NQBlockTerminalModule.lean#L674-L720) | whole module argument, lines 674–720 |
| [28.29](../Papers/transfer.tex#L10963) | [NQTermTerminalFourWitness](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Quasithin/H13/NQTermTerminalFourWitness.lean#L65-L80) | four-group lemma, lines 65–80 |
| [28.30](../Papers/transfer.tex#L10966) | [NQCoreFourGroupProp](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Quasithin/H13/NQCoreFourGroupProp.lean#L10-L12) | the obstruction, lines 10–12 |
| [28.31](../Papers/transfer.tex#L10970) | [L1332](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Quasithin/H13/L1332.lean#L19-L28) | 13.3.2, lines 19–28 |
| [28.32](../Papers/transfer.tex#L10972) | [NQS134EY](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Quasithin/H13/NQS134EY.lean#L21-L26) | 13.3.16, lines 21–26 |
| [28.33](../Papers/transfer.tex#L10980) | [F112SliceA5C1Slices](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Quasithin/H13/F112SliceA5C1Slices.lean) | 13.6.1 |
| [28.34](../Papers/transfer.tex#L10983) | [A6S13827iWA5](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Quasithin/H13/A6S13827iWA5.lean) | 13.8.1 |
| [28.35](../Papers/transfer.tex#L10986) | [AssemblyL32](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Quasithin/H13/AssemblyL32.lean) | 14.8.1(3) |
| [28.36](../Papers/transfer.tex#L10994) | [StatementsFSU](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Quasithin/H13/StatementsFSU.lean#L57-L74) | 13.3.2(3), lines 57–74 |

## Section 29

[Rank three and the local core](../Papers/transfer.tex#L11009)

[Supplement 21](T21.md) · [Application check](T21/Reading.md)

Further notes include [21 Stellmacher](T21/Stellmacher.md), [21 PushingUp](T21/PushingUp.md), [26](T26.md), [22 Pushing](T22/Pushing.md), [21 Inputs](T21/Inputs.md), [16](T16.md), [21](T21.md), [21 Modules](T21/Modules.md), [23 CoreReview](T23/CoreReview.md), [21 Reading](T21/Reading.md), [21 Final](T21/Final.md).

| Use | Proof | Passage |
| --- | --- | --- |
| [29.01](../Papers/transfer.tex#L11046) | [RankThreeEven](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Assembly/RankThreeEven.lean#L2734-L2771) | the rank-three reduction, lines 2734–2771 |
| [29.02](../Papers/transfer.tex#L11067) | [Pure](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/HardMathSupport/RichardWeiss/ExceptionalClosure/NoA5/Pure.lean#L45-L320) | lines 45–320 |
| [29.03](../Papers/transfer.tex#L11144) | [Defs](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/CGT/PushingUpLit/Defs.lean#L19-L60) | lines 19–60 |
| [29.04](../Papers/transfer.tex#L11146) | [Defs](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/CGT/PushingUp/Defs.lean#L15-L23) | lines 15–23 |
| [29.05](../Papers/transfer.tex#L11153) | [EightOneCore](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/CGT/PushingUpLit/CGT6/EightOneCore.lean#L36-L114) | lines 36–114 |
| [29.06](../Papers/transfer.tex#L11158) | [ThreeFromEightOneCore](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/CGT/PushingUpLit/ThreeFromEightOneCore.lean#L92-L221) | lines 92–221 |
| [29.07](../Papers/transfer.tex#L11167) | [SectionThree](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/CGT/PushingUpLit/ThmOne/SectionThree.lean#L14-L35) | lines 14–35 |
| [29.08](../Papers/transfer.tex#L11171) | [StepF](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/CGT/PushingUpLit/ThmOne/StepF.lean#L33-L100) | lines 33–100 |
| [29.09](../Papers/transfer.tex#L11183) | [NineChoice](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/CGT/PushingUpLit/NineChoice.lean#L59-L196) | lines 59–196 |
| [29.10](../Papers/transfer.tex#L11190) | [NineContent](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/CGT/PushingUpLit/NineContent.lean#L12-L23) | lines 12–23 |
| [29.11](../Papers/transfer.tex#L11203) | [FrontierPrintBlockCExtremal](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Yardstones/Mdac756b924db/FrontierPrintBlockCExtremal.lean#L1522-L1761) | lines 1522–1761 |
| [29.12](../Papers/transfer.tex#L11218) | [AGL81NineTwelveLThreeFourOf](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/RankThreeTheoremC/AGL81NineTwelveLThreeFourOf.lean#L99-L120) | lines 99–120 |
| [29.13](../Papers/transfer.tex#L11229) | [D1CaseOne3AEightThirteenR3](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/RankThreeTheoremC/D1CaseOne3AEightThirteenR3.lean#L89-L124) | lines 89–124 |
| [29.14](../Papers/transfer.tex#L11244) | [D2Leaves3](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/RankThreeTheoremC/D2Leaves3.lean#L49-L90) | lines 49–90 |
| [29.15](../Papers/transfer.tex#L11259) | [FullCoreCases](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/RankThreeTheoremC/FullCoreCases.lean#L18-L30) | lines 18–30, 64–73 |
| [29.16](../Papers/transfer.tex#L11280) | [RankThreeDefs](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Open/RankThreeDefs.lean#L30-L85) | lines 30–85 |
| [29.17](../Papers/transfer.tex#L11311) | [Assembly](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/RankThreeUC/Assembly.lean#L26-L44) | lines 26–44 |
| [29.18](../Papers/transfer.tex#L11327) | [Asc1930](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/RankThreeUC/Asc1930.lean#L73-L162) | lines 73–162 |
| [29.19](../Papers/transfer.tex#L11331) | [Eight105SuzukiPGroup](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/UniquenessCase/PartOne/Section8/Eight105SuzukiPGroup.lean#L16-L43) | lines 16–43 |
| [29.20](../Papers/transfer.tex#L11373) | [UC7P3ThreeKIB](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/UniquenessCase/UC7P3ThreeKIB.lean#L26-L108) | lines 26–108 |
| [29.21](../Papers/transfer.tex#L11376) | [KInputs](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/UniquenessCase/PartOne/Section7/KInputs.lean#L11-L16) | lines 11–16 |

## Section 30

[Rank three at a prime greater than three](../Papers/transfer.tex#L11433)

[Supplement 22](T22.md) · [Application check](T22/Reading.md)

Further notes include [10](T10.md), [11](T11.md), [22](T22.md), [30 Exceptional](T30/Exceptional.md), [22 Pushing](T22/Pushing.md), [27 Node](T27/Node.md), [13 Embedding](T13/Embedding.md), [22 Markings](T22/Markings.md), [22 Fields](T22/Fields.md), [02](T02.md), [04 RankTwo](T04/RankTwo.md).

| Use | Proof | Passage |
| --- | --- | --- |
| [30.01](../Papers/transfer.tex#L11465) | [R3E_part_one_outcome_assembly](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Milestones/R3E_part_one_outcome_assembly.lean#L1227-L1250) | first rank-three alternative, lines 1227–1250 |
| [30.02](../Papers/transfer.tex#L11474) | [TL3Induct](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/ClassicalInvolution/Q3/TL3Induct.lean#L156-L161) | tight subgroup criterion, lines 156–161 |
| [30.03](../Papers/transfer.tex#L11482) | [TightR4Reduce](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/CGT/PushingUpLit/SolKNA/TightR4Reduce.lean#L110-L146) | lines 110–146 |
| [30.04](../Papers/transfer.tex#L11489) | [Step](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/CGT/PushingUpLit/SolKNA/R4/Step.lean#L32-L68) | tight subgroup step, lines 32–68 |
| [30.05](../Papers/transfer.tex#L11499) | [TwinTower](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/CGT/PushingUpLit/SolKNA/R4/TwinTower.lean#L15-L68) | induction on twins, lines 15–68 |
| [30.06](../Papers/transfer.tex#L11603) | [HighTwoRankOddKernel](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/RankThree/Coprime/HighTwoRankOddKernel.lean#L86-L266) | odd kernel argument, lines 86–266 |
| [30.07](../Papers/transfer.tex#L11622) | [PushingUp](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/RankThree/PartOne/S12/PushingUp.lean#L16-L57) | class $\mathcal X$, lines 16–57 |
| [30.08](../Papers/transfer.tex#L11635) | [Inputs](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/CGT/PushingUpLit/SolK/Inputs.lean#L19-L53) | tight subgroup theorem, lines 19–53 |
| [30.09](../Papers/transfer.tex#L11650) | [EmbK](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/CGT/PushingUpLit/CGT6/EmbK.lean#L26-L53) | the two embedding assertions, lines 26–53 |
| [30.10](../Papers/transfer.tex#L11661) | [SmithB45SzSplit](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Quasithin/Background/SmithB45SzSplit.lean#L137-L219) | tensor argument, lines 137–219 and 245–286 |
| [30.11](../Papers/transfer.tex#L11693) | [EmbMin](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/CGT/PushingUpLit/CGT6/EmbMin.lean#L39-L137) | lines 39–137 |
| [30.12](../Papers/transfer.tex#L11710) | [ContractCore](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/CGT/PushingUpLit/CGT6K1/ContractCore.lean#L44-L75) | the embedding proof, lines 44–75 |
| [30.13](../Papers/transfer.tex#L11729) | [Dichotomy](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/RankThree/PartOne/S9/Top/Dichotomy.lean#L22-L123) | vanishing argument, lines 22–123 |
| [30.14](../Papers/transfer.tex#L11757) | [EDualStabilizer](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/RankThree/PartOne/KE/EDualStabilizer.lean#L73-L204) | dual stabilizer argument, lines 73–204 |
| [30.15](../Papers/transfer.tex#L11772) | [E8T3Stab](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/RankThree/PartOne/KE6/E8T3Stab.lean#L18-L31) | application in $E_8$, lines 18–31 |
| [30.16](../Papers/transfer.tex#L11777) | [Assembly](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/RankThree/PartOne/S9/Assembly.lean#L36-L62) | section-nine argument, lines 36–62 |
| [30.17](../Papers/transfer.tex#L11800) | [Outputs](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/RankThree/PartOne/S11/Outputs.lean#L36-L44) | component argument, lines 36–44 |
| [30.18](../Papers/transfer.tex#L11810) | [NontrivialPlaneTwoCommutatorAction](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/RankThree/PartOne/S10/NontrivialPlaneTwoCommutatorAction.lean#L84-L96) | recursive use, lines 84–96 |
| [30.19](../Papers/transfer.tex#L11814) | [Hyp](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/RankThree/PartOne/S12/Hyp.lean#L43-L90) | reflection construction, lines 43–90 |
| [30.20](../Papers/transfer.tex#L11829) | [Prim](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/RankThree/PartOne/N1322/Prim.lean#L19-L39) | primitive case, lines 19–39 |
| [30.21](../Papers/transfer.tex#L11831) | [QuasisimpleRankTwo](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/RankThree/SubgroupLists/QuasisimpleRankTwo.lean#L63-L77) | rank-two step, lines 63–77 |
| [30.22](../Papers/transfer.tex#L11837) | [L4](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/RankThree/PartOne/Q1327F/L4.lean#L80-L135) | degree-four linear test, lines 80–135 |
| [30.23](../Papers/transfer.tex#L11864) | [Skeleton](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/RankThree/PartOne/S12/Skeleton.lean#L69-L89) | final case split, lines 69–89 |
| [30.24](../Papers/transfer.tex#L11870) | [Sec15Items](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/RankThree/PartOne/S12/Sec15Items.lean#L126-L178) | 15.15, lines 126–178 |
| [30.25](../Papers/transfer.tex#L11886) | [EightOneCore](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/CGT/PushingUpLit/CGT6/EightOneCore.lean#L144-L183) | pushing-up corollary, lines 144–183 |
| [30.26](../Papers/transfer.tex#L11891) | [KFCGTList](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/RankThree/PartOne/LIT/KFCGTList.lean#L15-L35) | the rank calculation, lines 15–35 |

## Section 31

[The second rank-three outcome](../Papers/transfer.tex#L11895)

[Supplement 23](T23.md) · [Application check](T23/Reading.md)

Further notes include [23](T23.md), [23 Reading](T23/Reading.md).

| Use | Proof | Passage |
| --- | --- | --- |
| [31.01](../Papers/transfer.tex#L11922) | [RankThreeEven](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Assembly/RankThreeEven.lean#L2734-L2771) | the rank-three argument, lines 2734–2771 |
| [31.02](../Papers/transfer.tex#L11924) | [D1CaseOne3AEightThirteenR3](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/RankThreeTheoremC/D1CaseOne3AEightThirteenR3.lean#L89-L124) | the intersection argument, lines 89–124 |
| [31.03](../Papers/transfer.tex#L11928) | [Reduction](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Yardstones/Md919da6bae1e/Reduction.lean#L38-L78) | the deductions of 23.6 and 20.11, lines 38–78 |
| [31.04](../Papers/transfer.tex#L11950) | [Core](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/HardMathSupport/RichardWeiss/RecognitionPresentation/StrongThree/Core.lean#L15-L233) | core-free reduction, lines 15–233 |
| [31.05](../Papers/transfer.tex#L11996) | [ConsumerEx](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LieType/SeitzGeneration/ConsumerEx.lean#L86-L119) | exceptional generation tests, lines 86–119 |
| [31.06](../Papers/transfer.tex#L12017) | [PartTwoCollections](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/RankThree/LocalRank/PartTwoCollections.lean#L32) | local rank calculation, lines 32 ff. |
| [31.07](../Papers/transfer.tex#L12034) | [HeringSec23Assembly](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/RankThree/PartTwo/Sec21/HeringSec23Assembly.lean#L429-L1053) | local calculation of 23.1 and 23.3, lines 429–1053 |
| [31.08](../Papers/transfer.tex#L12050) | [Notation](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/RankThree/PartTwo/Sec21/Notation.lean#L16-L24) | the indicated pair, lines 16–24 |
| [31.09](../Papers/transfer.tex#L12074) | [Item233](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/RankThree/PartTwo/Sec21/Item233.lean#L25-L127) | normalizer argument, lines 25–127 |
| [31.10](../Papers/transfer.tex#L12101) | [CL_LIT_Curtis_Tits_presentation_theorem](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Milestones/CL_LIT_Curtis_Tits_presentation_theorem.lean#L19-L48) | the presentation theorem, lines 19–48 |
| [31.11](../Papers/transfer.tex#L12116) | [FF81Assembly](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/RankThree/PartTwo/Sec21/FF81Assembly.lean#L263-L278) | the two applications, lines 263–278 and 298–305 |
| [31.12](../Papers/transfer.tex#L12124) | [KS11Lie5ProofConjLang](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/RankThree/PartTwo/Sec11/KS11Lie5ProofConjLang.lean#L24-L68) | the triality argument, lines 24–68 |
| [31.13](../Papers/transfer.tex#L12136) | [KS21TwoCentralMain](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/RankThree/PartTwo/KFacts/KS21TwoCentralMain.lean#L12-L30) | the long-root calculation, lines 12–30 |
| [31.14](../Papers/transfer.tex#L12183) | [Item41NarrowLayer](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/RankThree/PartTwo/Sec4/Item41NarrowLayer.lean#L31-L46) | 4.34, lines 31–46 |
| [31.15](../Papers/transfer.tex#L12201) | [Item2010](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/RankThree/PartTwo/Late/Item2010.lean#L141-L178) | 20.10, lines 141–178 |
| [31.16](../Papers/transfer.tex#L12256) | [Item1912](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/RankThree/PartTwo/Sec19/Item1912.lean#L48-L130) | 19.12, lines 48–130 |
| [31.17](../Papers/transfer.tex#L12277) | [Item2012](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/RankThree/PartTwo/Sec20/Item2012.lean#L13-L37) | second configuration, lines 13–37 |
| [31.18](../Papers/transfer.tex#L12282) | [TwoNeverHolds](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/RankThree/PartTwo/Sec20/TwoNeverHolds.lean#L104-L116) | contradiction, lines 104–116 |
| [31.19](../Papers/transfer.tex#L12291) | [Glue](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/RankThree/PartTwo/Late/Glue.lean#L13-L28) | the local consequences, lines 13–28 and 72–98 |

## Section 32

[Large odd rank in the 2-local subgroups](../Papers/transfer.tex#L12310)

[Supplement 25](T25.md) · [Application check](T25/Reading.md)

Further notes include [25 Inputs](T25/Inputs.md), [06 Balance](T06/Balance.md), [25 Signalizers](T25/Signalizers.md), [25 Induction](T25/Induction.md), [25 EvenOrder](T25/EvenOrder.md), [25 Fields](T25/Fields.md), [25 Scalars](T25/Scalars.md), [25 Words](T25/Words.md), [28 Rows](T28/Rows.md).

| Use | Proof | Passage |
| --- | --- | --- |
| [32.01](../Papers/transfer.tex#L12371) | [Statements](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/GLTheoremB/Statements.lean#L18-L41) | Theorems One and Two, lines 18–41 |
| [32.02](../Papers/transfer.tex#L12382) | [TheoremOneWired](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/HardMathSupport/Solomon/LocalBalance/TheoremOneWired.lean#L250-L309) | local balance, lines 250–309 |
| [32.03](../Papers/transfer.tex#L12393) | [Defs](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/HardMathSupport/Solomon/Coordinator/Defs.lean#L44-L62) | Case I, lines 44–62 |
| [32.04](../Papers/transfer.tex#L12419) | [Sec6Final](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/HardMathSupport/Solomon/UniquenessMaximal/Sec6Final.lean#L110-L130) | lines 110–130 |
| [32.05](../Papers/transfer.tex#L12427) | [Prop42CaseThreeProof](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/HardMathSupport/Solomon/LocalBalance/Prop42CaseThreeProof.lean#L133-L137) | Case III, lines 133–137 |
| [32.06](../Papers/transfer.tex#L12443) | [UniqDefs](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/GLTheoremB/UniqDefs.lean#L15-L80) | lines 15–80 |
| [32.07](../Papers/transfer.tex#L12459) | [StatedDefs](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Open/StatedDefs.lean#L56-L70) | lines 56–70 |
| [32.08](../Papers/transfer.tex#L12463) | [Assembly](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Yardstones/M67c2c3e09a6b/Assembly.lean#L99-L110) | lines 99–110 |
| [32.09](../Papers/transfer.tex#L12478) | [NormalPlane](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/GLTheoremB/NormalPlane.lean#L83-L329) | odd-prime lemma, lines 83–329 |
| [32.10](../Papers/transfer.tex#L12508) | [Assembly](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Yardstones/Md0ec50421ce4/Assembly.lean#L25-L74) | Theorem A, lines 25–74 |
| [32.11](../Papers/transfer.tex#L12520) | [Definitions](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Yardstones/Md0ec50421ce4/Definitions.lean#L35-L85) | pumping relation, lines 35–85 |
| [32.12](../Papers/transfer.tex#L12530) | [Definitions](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Yardstones/Md0ec50421ce4/Definitions.lean#L87-L270) | lines 87–270 |
| [32.13](../Papers/transfer.tex#L12562) | [T263GRed](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/GLTheoremA/CatA/T263GRed.lean#L12-L27) | I.26.3, lines 12–27 |
| [32.14](../Papers/transfer.tex#L12594) | [Elim](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/GLTheoremA/S11/Elim.lean#L125-L136) | lines 125–136 |
| [32.15](../Papers/transfer.tex#L12643) | [GL83LieDefs](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Assembly/GL83LieDefs.lean#L560-L578) | lines 560–578 |
| [32.16](../Papers/transfer.tex#L12688) | [GL83LocalCore](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Assembly/GL83LocalCore.lean#L83-L116) | lines 83–116 |
| [32.17](../Papers/transfer.tex#L12704) | [GL83LieDefs](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Assembly/GL83LieDefs.lean#L534-L578) | lines 534–578 |
| [32.18](../Papers/transfer.tex#L12711) | [LargeEven](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Assembly/LargeEven.lean#L2692-L2727) | lines 2692–2727 |

## Section 33

[Exclusion under weak core locality](../Papers/transfer.tex#L12717)

[Supplement 26](T26.md) · [Application check](T26/Reading.md)

Further notes include [26](T26.md), [21 PushingUp](T21/PushingUp.md), [11](T11.md), [10](T10.md), [03 Twists](T03/Twists.md), [21 Final](T21/Final.md), [26 Earlier](T26/Earlier.md).

| Use | Proof | Passage |
| --- | --- | --- |
| [33.01](../Papers/transfer.tex#L12736) | [GeneratedCore](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Open/GeneratedCore.lean#L11-L17) | lines 11–17 |
| [33.02](../Papers/transfer.tex#L12737) | [GLBDefs](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Open/GLBDefs.lean#L13-L33) | the locality hypotheses, lines 13–33 |
| [33.03](../Papers/transfer.tex#L12750) | [LargeEven](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Assembly/LargeEven.lean#L2714-L2719) | the first alternative, lines 2714–2719 |
| [33.04](../Papers/transfer.tex#L12753) | [CatalogAgree](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Adapters/CatalogAgree.lean#L15-L23) | the reverse comparisons, lines 15–23 |
| [33.05](../Papers/transfer.tex#L12766) | [Reduction](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Yardstones/Md8ed6d263d89/Reduction.lean#L179-L236) | the rank four reduction, lines 179–236 |
| [33.06](../Papers/transfer.tex#L12806) | [GLBDefs](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Open/GLBDefs.lean#L68-L89) | lines 68–89 |
| [33.07](../Papers/transfer.tex#L12820) | [Reduction](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Yardstones/Md8ed6d263d89/Reduction.lean#L102-L135) | lines 102–135 |
| [33.08](../Papers/transfer.tex#L12821) | [Refined](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/RankFourTheoremC/Refined.lean#L54-L97) | lines 54–97 |
| [33.09](../Papers/transfer.tex#L12851) | [Assembly](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Yardstones/Mf4cdcdf2e013/Assembly.lean#L23-L48) | lines 23–48 |
| [33.10](../Papers/transfer.tex#L12858) | [Assembly](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/RankThree/GF2n/Assembly.lean#L157-L172) | lines 157–172 |
| [33.11](../Papers/transfer.tex#L12879) | [Definitions](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Yardstones/Mf4cdcdf2e013/Definitions.lean#L13-L69) | lines 13–69 |
| [33.12](../Papers/transfer.tex#L12884) | [CaseTwoC4](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/UniquenessCase/PartOne/Theorem82/CaseTwoC4.lean#L585-L599) | tight subgroup argument, lines 585–599 |
| [33.13](../Papers/transfer.tex#L12924) | [ExtraspecialBinaryActionAlternatives](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/RankThreeUC/Section5/ExtraspecialBinaryActionAlternatives.lean#L36-L99) | the binary action argument, lines 36–99 |
| [33.14](../Papers/transfer.tex#L12937) | [UC22K148Ind](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/UniquenessCase/UC22K148Ind.lean#L118-L162) | the factor argument, lines 118–162 |
| [33.15](../Papers/transfer.tex#L12963) | [UC22K148Step](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/UniquenessCase/UC22K148Step.lean#L98-L126) | lines 98–126 |
| [33.16](../Papers/transfer.tex#L12964) | [UC22K148NonSplitA](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/UniquenessCase/UC22K148NonSplitA.lean#L152-L173) | lines 152–173 |
| [33.17](../Papers/transfer.tex#L12972) | [Assembly](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/RankThreeUC/Assembly.lean#L40-L75) | the rank three argument, lines 40–75 |
| [33.18](../Papers/transfer.tex#L12974) | [Asc1930](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/RankThreeUC/Asc1930.lean#L73-L93) | lines 73–93 |
| [33.19](../Papers/transfer.tex#L12984) | [Asc1930](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/RankThreeUC/Asc1930.lean#L21-L49) | lines 21–49 |
| [33.20](../Papers/transfer.tex#L12988) | [SlotsFourNineteenThirty](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/UniquenessCase/PartTwo/SlotsFourNineteenThirty.lean#L82-L92) | lines 82–92 |
| [33.21](../Papers/transfer.tex#L12995) | [Definitions](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Yardstones/Me2c15c2c995a/Definitions.lean#L31-L50) | 12.3, lines 31–50 |
| [33.22](../Papers/transfer.tex#L13007) | [SlotsThreeAssembly](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/UniquenessCase/PartTwo/SlotsThreeAssembly.lean#L312-L322) | lines 312–322, 449–476 |
| [33.23](../Papers/transfer.tex#L13022) | [RankFourVacuous](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/UniquenessCase/PartTwo/Section17/RankFourVacuous.lean#L29-L39) | lines 29–39 |
| [33.24](../Papers/transfer.tex#L13024) | [Definitions](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Yardstones/Me2c15c2c995a/Definitions.lean#L87-L106) | lines 87–106 |
| [33.25](../Papers/transfer.tex#L13043) | [UC22Main1](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/UniquenessCase/UC22Main1.lean#L171-L190) | lines 171–190 |
| [33.26](../Papers/transfer.tex#L13049) | [S23HeadsThree](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/UniquenessCase/PartTwo/S23HeadsThree.lean#L57-L93) | lines 57–93 |
| [33.27](../Papers/transfer.tex#L13081) | [Assembly](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/UniquenessCase/PartTwo/Section23/Assembly.lean#L515-L532) | lines 515–532, 675–773 |

## Section 34

[Binary recognition and TI subgroups](../Papers/transfer.tex#L13094)

[Supplement 27](T27.md) · [Application check](T27/Reading.md)

Further notes include [27](T27.md), [29](T29.md), [30](T30.md), [27 Smith](T27/Smith.md), [27 Centralizers](T27/Centralizers.md), [27 Wide](T27/Wide.md), [24 Departures](T24/Departures.md), [27 Node](T27/Node.md), [27 Odd](T27/Odd.md), [27 GF2n](T27/GF2n.md), [26 Departures](T26/Departures.md), [27 Width](T27/Width.md).

| Use | Proof | Passage |
| --- | --- | --- |
| [34.01](../Papers/transfer.tex#L13112) | [Statements](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/RankThree/GF2n/Statements.lean#L91-L98) | the recognition statement, lines 91–98 |
| [34.02](../Papers/transfer.tex#L13124) | [LargeEven](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Assembly/LargeEven.lean#L2692-L2727) | the application, lines 2692–2727 |
| [34.03](../Papers/transfer.tex#L13196) | [Smith1979CharTwoKPHolds](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/GF2Type/Smith1979CharTwoKPHolds.lean) | the Smith recognition theorem |
| [34.04](../Papers/transfer.tex#L13198) | [Smith1979CharTwoKP](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/GF2Type/Smith1979CharTwoKP.lean#L19-L31) | the conclusions at lines 19–31 |
| [34.05](../Papers/transfer.tex#L13201) | [SimsItem201Foote](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/RankThree/PartTwo/Sec20/SimsItem201Foote.lean#L22-L26) | lines 22–26 and 38–42 of the Sims argument |
| [34.06](../Papers/transfer.tex#L13230) | [Final](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/GF2Type/Aschbacher1976Full/Final.lean) | the symplectic type theorem |
| [34.07](../Papers/transfer.tex#L13241) | [HSReduction](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/GF2Type/Aschbacher1976Full/HSReduction.lean#L12-L18) | at lines 12–18 |
| [34.08](../Papers/transfer.tex#L13270) | [S14Main](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LargeExtraspecial/S14Main.lean#L621-L678) | the preliminary implications, lines 621–678 |
| [34.09](../Papers/transfer.tex#L13282) | [S12InspUse](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LargeExtraspecial/S12InspUse.lean#L25-L43) | lines 25–43 |
| [34.10](../Papers/transfer.tex#L13286) | [GLRMain](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LargeExtraspecial/GLRMain.lean) | the semilinear obstruction |
| [34.11](../Papers/transfer.tex#L13337) | [Tim78Bridge](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/RankThree/GF2n/Tim78Bridge.lean#L158-L180) | the elementary subgroup reduction, lines 158–180 |
| [34.12](../Papers/transfer.tex#L13340) | [Tim78Reduction](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/RankThree/GF2n/Tim78Reduction.lean) | the weak closure reduction |
| [34.13](../Papers/transfer.tex#L13349) | [Tim78S4Dual](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/RankThree/GF2n/Tim78S4Dual.lean#L17-L65) | the pairing lemma, lines 17–65, 99–117 |
| [34.14](../Papers/transfer.tex#L13366) | [Tim78S48AffCnt](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/RankThree/GF2n/Tim78S48AffCnt.lean#L117-L161) | lines 117–161 |
| [34.15](../Papers/transfer.tex#L13381) | [Defs](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/RankThree/GF2n/Tim81/Defs.lean#L16-L51) | the unitary theorem, lines 16–51 |
| [34.16](../Papers/transfer.tex#L13392) | [Induction](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/RankThree/GF2n/Tim81/Induction.lean#L11-L44) | lines 11–44 |
| [34.17](../Papers/transfer.tex#L13404) | [Corollary2](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/RankThree/GF2n/Tim81/Corollary2.lean#L33-L69) | lines 33–69 |
| [34.18](../Papers/transfer.tex#L13410) | [SixModelsForm](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/OddTranspositions/PartThree/Nine/SixModelsForm.lean#L56-L79) | lines 56–79 |
| [34.19](../Papers/transfer.tex#L13443) | [Tim79Defs](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/RankThree/GF2n/Tim79Defs.lean#L30-L40) | lines 30–40 |
| [34.20](../Papers/transfer.tex#L13450) | [Tim79Local](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/RankThree/GF2n/Tim79Local.lean#L115-L144) | lines 115–144 |
| [34.21](../Papers/transfer.tex#L13460) | [Tim79Hyper](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/RankThree/GF2n/Tim79Hyper.lean#L244-L285) | lines 244–285 |
| [34.22](../Papers/transfer.tex#L13470) | [Sec12Omega6PlusStepBBelow](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/RankThree/GF2n/Stroth80/Tim81Stroth/Sec12Omega6PlusStepBBelow.lean#L45-L69) | lines 45–69 |
| [34.23](../Papers/transfer.tex#L13477) | [Derivation](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/RankThree/GF2n/Smith81/Derivation.lean#L45-L114) | the Stroth–Smith argument, lines 45–114 |
| [34.24](../Papers/transfer.tex#L13493) | [Assembly](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/RankThree/GF2n/Assembly.lean#L152-L172) | lines 152–172 |

## Section 35

[Recognition of standard type](../Papers/transfer.tex#L13495)

[Supplement 28](T28.md) · [Application check](T28/Reading.md)

Further notes include [28 Rows](T28/Rows.md), [25 Inputs](T25/Inputs.md), [28 Root](T28/Root.md), [28 Seitz](T28/Seitz.md), [28 Finite](T28/Finite.md), [25 Scalars](T25/Scalars.md), [03 Edition](T03/Edition.md), [14 Seitz](T14/Seitz.md), [29 Applications](T29/Applications.md), [14 Review](T14/Review.md), [28 Fixed](T28/Fixed.md), [15 Rational](T15/Rational.md), [28](T28.md).

| Use | Proof | Passage |
| --- | --- | --- |
| [35.01](../Papers/transfer.tex#L13509) | [LC_GL_standard_type_recognition_rank_four](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Milestones/LC_GL_standard_type_recognition_rank_four.lean#L180-L212) | the recognition theorem, lines 180–212 |
| [35.02](../Papers/transfer.tex#L13513) | [GL83LocalCore](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Assembly/GL83LocalCore.lean#L79-L116) | lines 79–116 |
| [35.03](../Papers/transfer.tex#L13514) | [GL83LieDefs](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Assembly/GL83LieDefs.lean#L530-L578) | lines 530–578 |
| [35.04](../Papers/transfer.tex#L13523) | [GGCanonicalToLegacy](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/StandardType/GGCanonicalToLegacy.lean#L42-L140) | lines 42–140 |
| [35.05](../Papers/transfer.tex#L13541) | [GGStdSubIOneExist](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/StandardType/GGStdSubIOneExist.lean#L82) | lines 82 ff. |
| [35.06](../Papers/transfer.tex#L13565) | [GGTypeACrossLiftDefs](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/StandardType/GGTypeACrossLiftDefs.lean#L11-L32) | lines 11–32 |
| [35.07](../Papers/transfer.tex#L13575) | [GGNbrFrameOneDefs](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/StandardType/GGNbrFrameOneDefs.lean#L11-L16) | lines 11–16 |
| [35.08](../Papers/transfer.tex#L13605) | [Catalog](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LieType/Universal/Catalog.lean#L16-L84) | lines 16–84 |
| [35.09](../Papers/transfer.tex#L13613) | [GGPresentation](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/StandardType/GGPresentation.lean#L15-L53) | lines 15–53 |
| [35.10](../Papers/transfer.tex#L13634) | [Reduction](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LieType/CurtisTits/Reduction.lean#L155-L272) | lines 155–272, 502–829 |
| [35.11](../Papers/transfer.tex#L13662) | [Core](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LieType/Steinberg/Core.lean#L206-L301) | lines 206–301 |
| [35.12](../Papers/transfer.tex#L13672) | [GGPresentation](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/StandardType/GGPresentation.lean#L374-L504) | lines 374–504 |
| [35.13](../Papers/transfer.tex#L13702) | [SeitzStatus](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LieType/SeitzGeneration/SeitzStatus.lean#L221-L341) | lines 221–341 |
| [35.14](../Papers/transfer.tex#L13721) | [OrthManyTwoPairs](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LieType/SeitzGeneration/OrthManyTwoPairs.lean#L34-L92) | lines 34–92, 279–285 |
| [35.15](../Papers/transfer.tex#L13768) | [Shintani](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LieType/SeitzGeneration/ExcWideThree/Parrott/D4Graph/ClassOdd/Shintani.lean#L200-L228) | lines 200–228 |
| [35.16](../Papers/transfer.tex#L13794) | [GGKGroupFusionFlatAssembly](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/StandardType/GGKGroupFusionFlatAssembly.lean#L20-L28) | lines 20–28 |
| [35.17](../Papers/transfer.tex#L13801) | [GGSixLayerCXNonsplitF4E78](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/StandardType/GGSixLayerCXNonsplitF4E78.lean#L116-L123) | lines 116–123, 160–167 |
| [35.18](../Papers/transfer.tex#L13815) | [GGExcCompLiftRestInputProof](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/StandardType/GGExcCompLiftRestInputProof.lean#L206-L439) | lines 206–439 |
| [35.19](../Papers/transfer.tex#L13847) | [SpecialLinear](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LieType/Steinberg/Classical/SpecialLinear.lean#L853-L871) | lines 853–871 |
| [35.20](../Papers/transfer.tex#L13914) | [GGLangRatRoutes](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/StandardType/GGLangRatRoutes.lean#L72-L118) | lines 72–118 |
| [35.21](../Papers/transfer.tex#L13934) | [GGExcSevenTwo](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/StandardType/GGExcSevenTwo.lean#L203-L210) | lines 203–210 |
| [35.22](../Papers/transfer.tex#L13942) | [GGAssemblyTwelve](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/StandardType/GGAssemblyTwelve.lean#L415-L444) | lines 415–444 |
| [35.23](../Papers/transfer.tex#L13986) | [CentQChar2Index](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/GLTheoremA/CatA/CentQChar2Index.lean#L40-L181) | lines 40–181 |

## Section 36

[Conclusion](../Papers/transfer.tex#L13994)

## Index verification and changes

36 sections, 576 applications, 503 distinct AX files, 569 closed ranges, 13 individual lines or starting lines and 45 descriptions without line numbers. Where the paper specifies several locations, the link opens the first. The check covers every listed location. For “ff.” it checks the starting line only. A descriptive reference leads to the file.

The earlier index (SHA-256 `b3dbd4296266b6268f23cabdc5fe999a21f52da1edd312e408d56eff3adbd367`) had 580 entries. At the change to the 174-page manuscript (SHA-256 `18b363691f252a233de7a4485460aaf022eac77b68d8f93c2fc63098a11d570e`), all 36 section headings moved and none of those 580 manuscript line numbers still marked a source call. Comparing paths and descriptions in order retained 573 occurrences, removed seven and added two. Ten references giving a single line or starting line now open there. The following numbers identify rows in that earlier index.

* In [§15](#section-15), 15.04–05 on the fixed tuple and surjectivity for the last presentation gave way to the odd-core reduction and the Held argument. The new 15.04 covers `simpleBp_two_of_oddCore` and `catalogueBp_two_sporadic` with Held excluded. The new 15.05 includes the statement of `commute_oddCore_he` and the call in `footeCoreResidualInput_of_noHe`.
* In [§24](#section-24), 24.12–13 on multiplier orders and cyclicity were replaced by the fixed comparisons and the cover argument in [Supplement 16](T16/Edition.md). In the subsequent edition the [normalizer argument](FixedFamilies.md) adds one reference, to the precise statement in C48SporCoverM22, lines 106–111. The justification is given here by restriction and transfer.
* In [§30](#section-30), 30.06–08 on the two largest sporadic sections were replaced by the [diagram and weight calculation](BOUNDARY.md) and explicit pullbacks. The following rows moved up three places. The earlier approach using involution centralizers is retained in the [previous section](Prior/T22.tex).

The current index is one entry longer than the 174-page version. See [the intermediate source files](Prior/README.md) for the historical references and [the source concordance](LOCATORS.md) for the line numbers of superseded assemblies.

The earlier section-only assembler missed the bibliography inputs for Supplements 07 and 16. [The revised checker](Checks/application_index.py) expands both kinds of input and checks equality with the standalone paper before generating the index. From the transfer directory run `python -B Checks/application_index.py /path/to/CFSG.git` against a local Git repository containing the cited revision. Append `--write` to regenerate after checking the targets. The option `--self-test` also tests rejection of a missing file, a bad secondary range, a reversed interval, a blank line and an invalid starting line.

The manuscript SHA-256 for this index is `3ef7172c1003a2d816742ae3d1841c7388a89a2cd2603b5ffb276ce99c641df0` (UTF-8 with LF). In increasing path order, concatenate the repository path, a tab, the lowercase SHA-256 of the raw Git blob and LF for each distinct cited file. The resulting UTF-8 list has SHA-256 `36f3b5c529029f9f97614cc57dfd685b66049104de0029ec22cd6b1fe700bc47`.
