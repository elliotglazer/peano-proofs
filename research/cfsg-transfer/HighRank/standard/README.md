# Recognizing a standard component

The [coverage guide](Guide.md) records hypotheses across
families, linked identification proofs, outstanding tests
on smaller sections and what remains in the single-support
case. The index below gives more detail on the local proofs.

These papers address the recognition step of [B5](../../B5/README.md).
The ambient group $G$ is finite nonabelian simple. A standard
component $L$ here is quasisimple, its centralizer $C=C_G(L)$
is even, $N_G(C)=N_G(L)$, $C\cap C^g$ is odd for $g$ outside
this normalizer, and no conjugate of $L$ commutes with $L$.
The rank in the table is the $2$-rank of **the centralizer**.
An input $K_C(G)$ gives catalogue entries for simple nonabelian
sections of proper subgroups only.

## Current conclusions

| Component or quotient | Rank | Result |
| --- | --- | --- |
| $L/Z(L)=A_m$, $m\ge6$ | at least two | $L=A_m$, $C=A_4$, $G=A_{m+4}$, with the natural embedding. No catalogue hypothesis or balance assumption. |
| $L/Z(L)=A_5$ | at least two | $L=A_5$, $C=A_4$, and $G=A_9$ or $J_2$. The two alternatives are separated by whether an involution of $L$ centralizes a conjugate of $L$. No hypothesis on smaller sections. |
| $L/Z(L)=A_5$, $\lvert Z(L)\rvert$ odd | one | A Sylow $2$-subgroup of $C$ has order two by [SR](ShortRoots.md). |
| $L/Z(L)=A_7$ | one | [Corollary 7C](SevenOne.md) excludes all covers and all possible centralizer orders. No hypothesis on smaller sections. |
| $L$ with generalized quaternion Sylow $2$-subgroups | one | [SQ](StandardQuaternion.md) gives $\operatorname{PSL}_3(s),\operatorname{PSU}_3(s)$ in rank two or $G_2(s),{}^3D_4(s)$ in rank three and determines the entire centralizer. In particular this covers the even-center $A_5,A_6$ quotients. No maximality or smaller-section assumption. |
| $L/Z(L)=A_6$, $\lvert Z(L)\rvert$ odd, $\lvert C\rvert_2\ge4$ | one | [SP6](SixSpace.md) gives $G=\operatorname{PSL}_4(3)$, $L=A_6$ and $C=C_4$ using the rank-four abelian Sylow result. |
| $L/Z(L)=\operatorname{PSL}_2(q)$, $q\ge5$ odd, $\lvert Z(L)\rvert$ odd and $\lvert C\rvert_2\ge4$ | one | [LG](LineGlue.md) gives $q=r^2$, $L$ simple, $G=\operatorname{PSL}_4(r)$ and $C=C_{r+1}$ for $r\equiv3\bmod4$, or $G=\operatorname{PSU}_4(r)$ and $C=C_{r-1}$ for $r\equiv1\bmod4$. No smaller-section hypothesis. |
| $L/Z(L)=\operatorname{PSL}_2(q)$, $q\ge5$ odd | at least two | [LF](LineFour.md) forces $q=5$ or $9$ and gives exactly the five- and six-letter outcomes above, including the centralizer and the ambient group. |
| $L=A_m$, $m\ge8$ | one | A Sylow $2$-subgroup of $C$ has order two, including when a generalized quaternion subgroup was initially possible. |
| $L=A_m$, $m\ge12$ | one | A simple proper section must pass the nine-letter test. Alternating and classical groups fail it. [AlternatingTest](../outer/AlternatingTest.md) excludes the exceptional groups. The sporadic exclusion has explicit finite-data hypotheses. |
| $L=A_{11}$ | one | An eight-letter test replaces the nine-letter one. The classical field exception is excluded by an additional seven-letter argument. The sporadic and exceptional qualifications are as above. |
| $L=A_{10}$ | one | Excluded by [T10](TenTransfer.md) with the stated smaller-section and finite-data hypotheses. The split outer case uses a subgroup of order $512$ reconstructed from two involution centralizers. |
| $L=A_m$, $m=8,9$ | one | Excluded by [F5](Five.md) with the stated smaller-section and finite-data hypotheses. A single five-letter test serves both degrees. |
| $L/Z(L)=A_m$, $Z(L)\ne1$, $m\ge8$ | one | [DoubleCover](../outer/DoubleCover.md) gives $8\le m\le11$ and $C_G(t)=2.A_m$. [D9](DoubleNine.md) and [D10](DoubleTen.md) exclude both middle cases directly. |
| $L=2.A_8$ | one | [D8](DoubleEight.md), [C8](../transfer/Seventeen.md) and [McLShort](../balance/McLShort.md) give the order $898128000$ and identify the generated $275$-point McLaughlin group. |
| $L=2.A_{11}$ | one | [D11](DoubleEleven.md), [L5](LyFive.md) and [C11](../transfer/FortyTwo.md) give the order $51765179004000000$. [LU](LyTriangles.md) proves uniqueness. [LGW](LyGenerators.md) gives a separate fixed-point test for the Lyons presentation. |
| $L/Z(L)=\operatorname{PSL}_2(q)$, $q\ge4$ even | at least two | [LE](EvenExchange.md) forces $q=4$, giving the preceding $A_5$ outcomes. See the [LF and LE checks](LineFourReview.md). |
| $L/Z(L)$ odd classical beyond the projective line | at least two | Excluded by [FixedGeneration](../outer/FixedGeneration.md), [Separation](../outer/Separation.md) and [FS](FiveSpace.md), including the exceptional five-space at three. |
| General quasisimple $L$ | at least two | A four-group from another attachment by [StrongCross](../lifting/StrongCross.md). See [Four §5](Four.md) for the fixed-subgroup test. |

The papers do not give an unconditional solution of B5.
In particular neither an unresolved quasisimple lift nor
recognition of a standard nonalternating factor is silently
inferred from these conclusions.

## Reading order

1. [Four](Four.md) gives the general reduction. Section 6
   records precisely what is available for a canonical perfect
   lift with odd kernel before local lifting has succeeded.
   Compare the complementary work on
   [universal lifts](../lifting/Universal.md) and
   [crossings](../lifting/Cross.md).
2. [Alternating](Alternating.md) and [Overgroup](Overgroup.md)
   construct a larger alternating group, including the exceptional
   eight-letter orientation test, and prove that it fills $G$.
   [Covers](Covers.md) handles the perfect central kernel.
   These contain the actual ambient identification in the
   first line of the table, strengthening the earlier result
   with a prescribed $A_4$ centralizer in
   [B5](../../B5/Alternating.md).
   For the shorter lengths use [QuaternionFour](QuaternionFour.md)
   to exclude a central involution in the component.
   [Seven](Seven.md) and [Six](Six.md) give the constructions
   with seven and six letters. [ShortOvergroup](ShortOvergroup.md)
   extends the overgroup argument down to degree eight.
   [SmallFive](SmallFive.md) separates the two possible
   five-letter arrangements. [PureFive](PureFive.md)
   gives $A_9$ when an involution of $L$ centralizes another
   component.

   In the other arrangement [SharedSylow](SharedSylow.md)
   determines the possible Sylow two-groups and
   [SharedLocal](SharedLocal.md) identifies a centralizer
   modulo an odd subgroup. [SharedSmall](SharedSmall.md)
   and [SharedField](SharedField.md) exclude the two
   possibilities in which the Sylow group preserves both
   maximal elementary subgroups of the group of order $64$.
   [SharedExchange](SharedExchange.md) obtains both
   involution centralizers and the order $604800$.
   [SharedGlue](SharedGlue.md) gives a faithful action on
   the $315$ involutions in the smaller class and identifies
   it with the signed Hall–Janko presentation. Its
   [replay](shared_glue.py) checks all $3072$ possible
   gluing permutations by exact array operations.
3. For rank one in the short odd-center cases,
   [ShortRoots](ShortRoots.md) treats larger Sylow
   groups at five and seven letters. At six letters
   [SixRoots](SixRoots.md) identifies the local group,
   [SixCentral](SixCentral.md) obtains both involution
   centralizers and the order, [SixThree](SixThree.md)
   reconstructs the ternary four-space and [SixSpace](SixSpace.md)
   recovers projective three-space. See [SixReview](SixReview.md)
   for the checks, [replay](six_check.py) and exact dependency
   on the rank-four result of [AbelianGuide](../lifting/AbelianGuide.md).

   For odd projective lines with the same centralizer
   hypothesis [LineRoots](LineRoots.md) forces a square
   field and [LineSylow](LineSylow.md) gives the two
   involution classes. [LinePair](LinePair.md) separates
   the two projective factors at the second class.
   [LineOdd](LineOdd.md) identifies their actual lifts
   and both odd kernels. [LineTori](LineTori.md) finds
   six generating plane groups and couples their field
   actions. [LineTriangles](LineTriangles.md) recovers
   the four three-dimensional groups using the semidihedral
   result of IV.22. [LineGlue](LineGlue.md) compares the
   four coordinate systems with the classical groups.
   The [review](LineReview.md) records exact dependencies
   and the [finite checks](line_check.py).

   At seven letters [SevenOne](SevenOne.md) gives the
   obstruction through an odd kernel. [SevenPair](SevenPair.md)
   settles the first fusion pattern. [SevenRank](SevenRank.md)
   obtains four rows for the second. [SevenAscent](SevenAscent.md)
   and [SevenMixed](SevenMixed.md) handle the two rows
   requiring more than one normalizer enlargement. See
   [SevenReview](SevenReview.md) for the boundary of
   the argument and the binary [checks](seven_check.py).
   For even center SevenOne §8 uses the exchange in
   [Crossings](../quaternion/01-crossings.md) directly.
   More generally [StandardQuaternion](StandardQuaternion.md)
   verifies the entry conditions for the individually preserved
   families in the quaternion papers. Its §5 determines the
   field part of the local action from the final cell calculation.

   At eight letters and above [Roots](Roots.md) eliminates
   large Sylow groups in the centralizer. [Fusion](Fusion.md) proves
   the simultaneous translation action in the inner case,
   and [NonSplit](NonSplit.md) excludes the cyclic quotient
   of order four. [Outer](Outer.md) supplies a stand-alone
   transfer obstruction and a coordinate calculation.
   [PairFusion](PairFusion.md) and [SplitFusion](SplitFusion.md)
   prove the needed even-permutation fusion in the split
   outer case. None of these steps supposes $O(C_G(t))=1$.
4. [Nine](Nine.md) takes a smaller centralizer on a chosen
   subset of letters. If two simple factors are interchanged,
   compatibility on overlaps by one letter constructs a
   global product interchanged by $t$. The normalizer and
   transfer calculation excludes it. The other alternative
   is the precise simple-section test N9, applied at just
   nine letters independently of $m$. [NineClassical](NineClassical.md)
   proves the fixed-group exclusions via small projective
   degree bounds, invariant flags and the perfect residual.
   [Sporadic §4](../balance/Sporadic.md) supplies the conditional
   arithmetic test SP-9 with data assumptions in its §5.
5. [Eleven](Eleven.md) and [EightClassical](EightClassical.md)
   treat the threshold case in which the complementary three
   letters leave eight. They include the case of no fused
   double, the field automorphism of $\operatorname{PSL}_4(4)$,
   and a check at the two possible sporadic orders. In
   Eleven §6 the larger common $A_9$ is needed to prevent
   an exceptional automorphism of an $A_6$.

6. [SmallFusion](SmallFusion.md), [DihedralAxes](DihedralAxes.md)
   and [SmallInterchanges](SmallInterchanges.md) handle the
   inner and cyclic cases through degree ten and the split
   outer case through nine. [TenInner](TenInner.md) has a
   second proof and a separate comparison of two six-label
   actions. [Overlap](Overlap.md) and [Triangle](Triangle.md)
   handle interchanged factors through the five-letter
   boundary. In the reversed triangle case the sign used
   in transfer is the field action on a space of dimension
   four over the field of four elements.
7. [SevenClassical](SevenClassical.md) proves the classical
   and alternating exclusions at seven letters.
   [AlternatingTest](../outer/AlternatingTest.md) treats
   exceptional entries at five through nine. The refinements
   [FiveLetters](../balance/FiveLetters.md),
   [MixedFour](../balance/MixedFour.md) and
   [Normal](../balance/Normal.md) give the small-parameter
   sporadic tests and a stronger test involving only a
   normal alternating subgroup. They retain their stated
   class and automorphism data hypotheses. A local example
   in $M_{12}$ is excluded using the global pairs at
   $m=8,9$, where the centralizer has the full symmetric
   quotient in the example.
8. [TenOuter](TenOuter.md) separates the degree-ten
   singletons from the seven-letter case.
   [TenKernel](TenKernel.md) identifies a proper
   Higman–Sims section, keeping the entire centralizer
   of the perfect group above it. [TenMixed](TenMixed.md)
   constructs an extraspecial subgroup $R$ of order $512$.
   [TenForm](TenForm.md) uses the proper-section checks
   [TenLocal](../balance/TenLocal.md) to recover a
   determinant form on $R/Z(R)$ over the four-element
   field. [TenTransfer](TenTransfer.md) gives the odd
   index and the character that contradicts simplicity.
   Its §5 records the data required of smaller groups.
   No recognition of the ambient group from an assumed
   sporadic centralizer table is used.
9. [Five](Five.md) proves the smaller-degree exclusions.
   With nine letters the inconsistency of a matching on
   six letters already forces an impossible fixed rank.
   Both degrees then use [FiveClassical](../outer/FiveClassical.md)
   and [FiveAmbient](../outer/FiveAmbient.md). The latter
   handles the six surviving classical cases by changing
   the perspective from one involution to another on
   the same four-sets.
10. For a nontrivial central kernel, use [DoubleCover](../outer/DoubleCover.md)
    before [D9](DoubleNine.md) and [D10](DoubleTen.md).
    At degree eight apply [D8](DoubleEight.md), the
    [local counts](../balance/McLLocal.md), [C8](../transfer/Seventeen.md)
    and [McLShort](../balance/McLShort.md). This route derives
    the order and the needed representation. In degree
    eleven [D11](DoubleEleven.md) supplies a group of that
    smaller kind as a simple proper section. C8 therefore
    discharges the explicit hypothesis (A) of [L5](LyFive.md).
    Neither application assumes a classification of
    proper sections.
11. [Classes](LyClasses.md), [products](LyProducts.md)
    and [congruences](LyPowers.md) supply the local
    inputs to [C11](../transfer/FortyTwo.md). Using its
    order calculation and the McLaughlin identification,
    [LG](LyGeometry.md) determines a diameter-two graph
    on the single three-lines. [LT](LyTransport.md)
    constructs the local isomorphisms and proves consistency
    on each triangle. [LU](LyTriangles.md) proves that
    these identify the entire groups by a calculation
    on the $15400$ neighbors of one vertex. Its
    [replay](ly_closure.py) and [trace](ly_closure.txt)
    include the four possible reversal arrays at the
    level of edges. This proves uniqueness separately
    from existence. In the six-generator presentation
    [LGW](LyGenerators.md) exhibits nine words and gives
    sufficient tests on the permutation image to recognize
    the required involution centralizer.

## Shared requirements and the rest of B5

The reduction to a smaller section uses actual complementary
alternating groups, the centralizer of a double, and an
interchange preserving the complementary letters. These
are the places where further families would need substitutes
for the alternating geometry. The transfer after gluing
requires two commuting factors, a centralizer rank bound
and a normalizer reconstructed from local intersections.
The rank-eight argument and the dihedral calculation use
different normalizers. In both, the subgroup used in
transfer has odd index because a Sylow subgroup recovers a
characteristic subgroup or a conjugacy class detected by
its normalizer. Neither argument assumes a general theorem
on standard components or their odd kernels.

For a different component the four-group test, possible
central overlap and the separate lifting and quaternion
papers still require a route from fusion to a specific
ambient identification. In particular there is no general
replacement here for the alternating subset stabilizers,
or for recognizing an ambient group from the centralizer
of a central involution of a nonsplit covering group.

## What the fixed-group tests require

In [Nine §1](Nine.md) the section $J$ has an involutory
automorphism $\tau$, inner or outer. Its fixed subgroup $F$
has terminal derived group an actual $A_9$ and $F/O(F)$
is $A_9$ or $S_9$ if $\tau$ is outer, the direct product of
one of those with $\langle\tau\rangle$ if inner. In particular
$|F|_2\le 2^8$, $|O_2(F)|\le2$, and every perfect subgroup of
$F$ belongs to that $A_9$. A projective realization of the
$A_9$ has dimension at least seven in odd characteristic and
six in characteristic two. There is also an interchange
centralizing the five spare letters for each double.
For [Eleven](Eleven.md) replace nine by eight, keep the
same $2$-bounds, and retain the weaker conjugacy requirement
in its §1. The odd-characteristic degree bound is unchanged.
The characteristic-two bound drops to four, with a bound of
six for a symplectic action. A proof using just these order
and normal-subgroup tests would avoid reliance on identifying
all conjugacies in the remaining simple sections.

## Scope of the source comparison

The comparison uses AxiomMath/CFSG at
a41915e0ff87cecea74bdae2913db9b498a39c90. The standardness
conditions are those of
[FullStandardCore](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Foundations/FullStandardCore.lean).
The [catalogue route](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/ComponentClassification/StandardRecognitionCatalogRoute.lean)
and [recognition assembly](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Milestones/CT_standard_recognition_assembly.lean)
separate higher-rank, cyclic and quaternion centralizers
and use additional recognition inputs. The
[alternating rank-two interface](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/OddStandard/ResidualAlt.lean)
invokes the alternating recognition input to obtain the
same $A_{m+4}$ conclusion at $m\ge8$. Theorem A above derives
that conclusion directly. For cyclic centralizers the
[pinned list of alternatives](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/OddStandard/AltStdCycTwoDefs.lean)
and [assembly by stages](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/OddStandard/AltStdCycTwoMain.lean)
provide a comparison for the fusion and interchanged-factor
arguments. In particular the assumption there about vanishing
odd cores at doubles is not needed in the proofs above.
The links identify interfaces for comparison. No theorem
from these sources is used as an unproved mathematical input.

The proofs use the finite interpretation of
[I.1](../../OddOrder/01-arithmetic.tex) and explicit elementary
arguments in the referenced papers. Their bounds are given
with the arguments. They are paper proofs. The conditional
sporadic tests have their own source and replay record and
do not acquire a proof of the underlying tables from the
group-theoretic reduction.
