# Balance on simple sections

These are paper arguments for the input side of the [four-tag test](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/releases/cfsg-v2.0.0/cfsg.tex#L496-L570). A simple section is already supplied with a witness. The numerical comparisons to a named group, where still needed, are recorded below.

## 1. What is proved uniformly

Let $S$ be nonabelian simple, $S\le X\le\operatorname{Aut}(S)$, and $V\le X$ a four-group. Put
$$
        \Delta_X(V)=\bigcap_{v\in V^\#}O(C_X(v)),
$$
where $O$ is the largest normal odd-order subgroup. No restriction to $V\le S$ is imposed. The following table gives the entire intersection, together with the action of $C_X(V)$ when it can be nontrivial.

| Simple table | Conclusion and proof |
| --- | --- |
| Alternating | [Theorem A](Alternating.md#1-the-full-intersection). Trivial unless the letters consist of a fixed triple and one or more regular four-orbits. On that triple the intersection is $A_3$. It is inverted by exactly the centralizer elements odd on the triple. This action is trivial in $A_n$ and of order two in $S_n$. The degree-six automorphisms are included. |
| Projective special linear | [Theorem L](Linear.md). Trivial except possibly in dimension two over odd fields with $V$ linear. There it projects bijectively onto the odd part of the field projection of $X$, and even $N_X(V)$ centralizes it. |
| Projective special unitary, symplectic | Trivial by [Unitary](Unitary.md) and [Symplectic](Symplectic.md). |
| Orthogonal | Trivial by [Symplectic §5](Symplectic.md#5-matching-the-indexed-classical-models), [OrthogonalGeometry](OrthogonalGeometry.md) and [Orthogonal](Orthogonal.md), including the action on the three families in split dimension eight. See also the [independent classical review](../outer/ClassicalReview.md). |
| Exceptional and half rows | Trivial by the [companion arguments](../outer/README.md#separate-outer-estimates-for-b5). See [ExceptionalAudit](ExceptionalAudit.md) for the independent check of odd characteristic. |
| Fixed presentations | Trivial under [SP-C and SP-Δ](Sporadic.md#1-statements-and-inputs). The exact status by presentation is in §2 below. |

A nonidentity odd element as in [Cross (4)](../lifting/Cross.md#1-setting-and-conclusions) is therefore impossible for all unconditional rows except the first two possibilities above. For a linear active section, [Linear §5](Linear.md#5-the-local-test-including-central-2-covers) uses the actual fixed-point image in a central 2-cover. Its odd-order elements suffice. In the alternating case [Alternating §3](Alternating.md#3-the-local-normality-version-and-the-obstruction-on-two-components) rules out multiple active components and reduces a single one to $A_7$. The remaining argument in [Seven](../lifting/Seven.md) explicitly assumes the Cross hypotheses and $|Z(K_i)|$ odd. One may not exclude $A_7$ solely by the almost simple intersection or the transposition constraint. [Alternating §4](Alternating.md#4-tight-embedding-and-extra-involutions-in-a-single-almost-simple-group) gives concrete examples and the exact tightly embedded subgroups under that local hypothesis.

Under the full crossing hypotheses there is a shorter test. [Active](Active.md) forces a single active component, both axes and the odd element inside it, with the selected involution 2-central on its simple quotient. [Ranks](Ranks.md) proves that each attached centralizer has 2-rank two and prevents four independent commuting conjugates of that 2-central involution, even through a central 2-cover. Thus for this application it suffices at each possible inner 2-central class to prove either triviality of the odd core of its centralizer or the existence of just four such representatives. No bound for the outer group is needed on this route. Neither shortcut asserts anything about an arbitrary four outside the crossing.

A different test, [Theorem T](Toral.md), concerns a single commutator involution $h$. In the alternating and classical families, and under the two indicated tests for a presentation row, every 2-subgroup of $C_X(h)'$ centralizes $O(C_X(h))$. This suffices for a torus of rank two with an inverter. Nilpotence of the entire odd core would be false even at 2-rank two.

**The actual rotation application is unconditional on all 26 presentation rows.** [Theorem R](Rotation.md) supplies elementary sixteens at 22 indices and a commuting order-four element on an eight at one more. [Its §2](Rotation.md#2-application-to-the-subgroup-used-in-rotation) excludes all these rows using the inherited Sylow subgroup. Direct tests on the three remaining small images suffice. The independent [transfer proof](../lifting/RotationTransfer.md) has no need for these calculations in its range. This application has stronger structural premises than the unrestricted balance question.

## 2. Fixed presentation rows

Here are the obligations for a **simple table with a full certificate at the indicated zero-based index**. We use [Fixed F1–F2](../transfer/Fixed.md#f2-one-image-suffices-on-the-input-side). A nonidentity relator assignment suffices to identify the table with the subgroup generated by that assignment. A calculation on this very subgroup needs no name comparison. The first two lines also prove the [nine-letter test](../standard/Nine.md#1-result) with its interchange hypothesis for all $s\ge8$.

| Index and label | Local assignment available | Balance, T and the large-letter test |
| --- | --- | --- |
| 0 M11, 1 M12, 2 M22, 3 M23, 4 M24, 5 J1, 6 J2, 9 HS, 10 McL | [SmallImages §§1–2](SmallImages.md#1-what-is-established), including the [IV.22](../../FinalRank/22-catalogue.tex) pair | Direct calculations, with [replay and bounds](SmallImages.md#6-replay-and-ledger) |
| 7 J3 | [Binary matrix assignment](../../B5/eights.json) | [Direct calculation](Janko.md) including both centralizer and outer bound |
| 8 J4, 11 He, 16 Co2, 18 Fi22 | [Fourteen image certificates](../../B5/Sporadic.md#2-fourteen-image-certificates) | Conditional |
| 12 Ru | [Additional tuple](../../B5/Noncentral.md) | Conditional |
| 13 Suz, 14 O'N, 15 Co1, 17 Co3, 21 HN, 22 Ly | [Matrix witnesses](../../B6/SporadicRank.md#2-matrix-witnesses) | Conditional |
| 23 Th | [Direct rank certificates](../../B7/Sporadic.md#1-direct-rank-certificates) | Conditional |
| 19 Fi23, 20 Fi24′, 24 B, 25 M | No assignment used here | Conditional |

For the crossing alone six more indices are settled. [FourConjugates](FourConjugates.md) uses the existing odd-index proofs at 8, 11 and 12. [BinaryCentral](BinaryCentral.md) eliminates 15, 16 and 17 using only a small 2-subgroup, its commuting algebra and a vector orbit. In each of these six cases four independent commuting conjugates exist for every 2-central involution. The unrestricted conditions in the table are separate.

The rows with assignments permit the bound of [F7](../transfer/Fixed.md#f7-how-little-an-input-certificate-needs-to-give) whether or not their local tests have been verified. A bound alone does not prove the local assertion. The [F8 alternative](../transfer/Fixed.md#f8-separate-the-unbounded-classification-from-the-finite-exceptions) has different induction hypotheses.

For **every** conditional row the numerical implications have been checked under the named-group data in [Sporadic](Sporadic.md). What remains to justify this particular route is precise.

1. For balance and T it suffices to prove SP-C and the outer bound two on a single nontrivial generated image of the actual relators. [SP-DATA](Sporadic.md#sp-data-pinned-inputs) uses ordinary class centralizer orders and the involution markings only, with a separate [automorphism source](Sporadic.md#sp-aut-automorphism-input). The arithmetic implications and negative tests have replay files. The software data and preprint are evidence, with no presumption of published, independently qualified provenance on the required image.
2. For the large-letter test the same route adds the outer involution rows, and for the extension to all $s\ge8$ the indicated order-three markings where needed. See [SP-9 and SP-all](Sporadic.md#4-outer-involutions-and-the-nine-letter-test). In particular SP-9 at nine letters needs less information than the small-degree extensions.
3. [The presentation locators](source-notes.md) give leads for each index. A proof that the entire presentation names a given group is stronger than necessary for F2. A checked generating assignment to a group on which the local assertions have been proved would suffice. In the other direction, producing a new catalogue witness still requires transition proofs, as explained in [Fixed F3](../transfer/Fixed.md#f3-what-must-be-checked-on-the-output-side).

## 3. Small degrees and current checks

[Normal](Normal.md) tests a normal alternating subgroup of an involution centralizer, allowing arbitrary index. It includes the enlarged eight-letter test. [FiveLetters](FiveLetters.md) treats the precise local tests at $s=5,6,7$ under the listed class data. An actual degree-twelve permutation model passes the five-letter and nested four-letter conditions. [MixedFour](MixedFour.md) excludes its use under a split involution centralizer modulo odd core with eight letters. The first part of that argument holds for $m\ge8$ without a catalogue assumption. The second part records the exact identification of the smaller section that is required. Proving this identification in a particular ambient problem remains the duty of that reduction.

For the split degree-ten case [TenLocal](TenLocal.md) proves an order-240 enlargement in the normalizer of an extraspecial subgroup, conditional on the specified centralizer reduction and mixed elementary action. The index-9 calculation there uses the actual binary matrices and a forced automorphism action. [TenReview](TenReview.md) examines its use in the global argument. [Ten](Ten.md) is a separate conditional comparison with ordinary HS and HN extension tables. The comparison supplies no hypothesis of the enlargement.

For the perfect double cover of degree eight, [McLShort](McLShort.md) proves recognition of the exact generated image from the involution centralizer alone. It combines [D8](../standard/DoubleEight.md), [the involution product counts](McLLocal.md) §§1–2, [C8](../transfer/Seventeen.md) and the local module comparison of [McL](McL.md) §§2–3, 7–8. It includes a second order calculation by a quartic with one rational root. [McLLocal](McLLocal.md) §3 gives the two five-local types after the order is known. The output presentation bound is separate.

All notes above distinguish arbitrary coded tables from closed calculations. In particular none of the inequalities with a fixed numerical input asserts that all unbounded instances follow by checking standard values one at a time.
