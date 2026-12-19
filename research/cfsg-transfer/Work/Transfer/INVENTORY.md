# Inventory of the classification transfer

The target is [C](PROJECT.md), the single assertion in equation (2) of the [paper](../Papers/transfer.pdf). Theorem 36.1 concludes it. The proof uses **one answer for each smaller simple table**, retained together with the isomorphism or signed presentation. Four rows cover the other groups. The table gives the arguments used and where they enter. The linked mathematical notes contain the detailed checks, including the cases no longer used.

[Source applications](APPLICATIONS.md) · [Review of 96 changes](DEPARTURES.md) · [Calculations](Checks/README.md) · [Findings](FINDINGS.md) · [Research notes](RESEARCH.md) · [Earlier results](INPUTS.md) · [Recursions](RECURSION.md) · [Assembled review](CHECKS.md)

## The deduction

| Result | What the argument supplies | Application |
| --- | --- | --- |
| [1.1–1.2](APPLICATIONS.md#section-1) | A maximum in a finite list of existential questions. Witnesses for any two tables realizing a fixed presentation identify those tables, with the generator marking. | One parameter works at every order. This permits negative catalogue tests as well as a choice of a concrete answer upon success. |
| [2.1–2.3](APPLICATIONS.md#section-2) | Finite objects modulo an equivalence, representative-independent operations, extensions of a verified list, and induction with a changing finite domain. | The root induction, all four rows and the subsidiary minima of §6. The existential trace and the assertion of its completeness play different roles. |
| [2.4](APPLICATIONS.md#section-2) | A finite bound on distinct strict changes gives a maximal attained score. The time of the last change can be unbounded. | Series, stable subspaces and simultaneous choices. The tests are on supplied data. |
| [2.5–2.6](APPLICATIONS.md#section-2) | An involution centralizer of bounded order bounds the order of the simple group. A true closed bounded calculation has a numeral proof. | Recognition of particular small groups and sections. A proof or verified calculation of the closed fact is still needed. |
| [3.1–3.2](APPLICATIONS.md#section-3) | The initial cases, the division into four implications and the stronger strictly smaller table hypothesis. | The same prefix supplies all proper sections and unrelated smaller groups. Every equal-order use needs its original marking or a proved transport. |
| [4.1–4.4](APPLICATIONS.md#section-4) | Coefficient fields, elimination, the $2n^2$ bound for symmetric rational images through $1$, density and Lang for a specified power of a twisted endomorphism. | Root subgroups and rational conjugacy. See §§7, 18, 19, 22–24, 29 and 35. The word bound is over the algebraic closure. |
| [4.5–4.9](APPLICATIONS.md#section-4) | A closed description, dimension and overlap, the identity component, monic factors and the degree recurrence $D_{i+1}=2D_i^2$. | [Uniform formulas](T03/section.tex), [projection](T15/Projection.md), [second construction](T01/Separation.md). Maximality alone gave only the index. The actual equations permit further quantification. |
| [5.1](APPLICATIONS.md#section-5) | Finite simultaneous realization of integral cycles and their maps to central extensions. | [Cohomology](T09/Cohomology.md), [cover comparisons](T12/Universal.md), §§21–24, 30 and 35. For a nonperfect base retain the derived image. |
| [5.2](APPLICATIONS.md#section-5) | A finite completion with both inclusions, prescribed projection and no cycle of length at most $m$. | [Finite paths and the two polygon arguments](T16/Words.md), [trees](T20/Trees.md) and §28. |
| [36.1](APPLICATIONS.md#section-36) | Each row yields an accepting answer for this table. The parameter and the prefix turn the four answers into the quantified conclusion. | [Root comparison](T30/RootReview.md) and [argument on the original labels](T30/section.tex). |

## Ordinary inputs and earlier papers

The principal source of ordinary group proofs is [AxiomMath/CFSG at a41915e0](https://github.com/AxiomMath/CFSG/tree/a41915e0ff87cecea74bdae2913db9b498a39c90). Its [dependency manifest](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/lake-manifest.json) fixes the [catalogue](https://github.com/TauCetiProject/TauCeti/tree/8da081f38942c3b2b4930ac863f772106d6ef9d8/TauCeti/GroupTheory/SpecificGroups/CFSG) and [library](https://github.com/leanprover-community/mathlib4/tree/b19a33db3379b26e9dd8e640ee93c4f0548fca0a). Use the mathematical arguments at the identified locations. A software verdict on a closed problem or a general soundness principle supplies no arithmetic implication here.

* The [earlier specification](../../../../releases/cfsg-v2.0.0/cfsg.tex) fixes the primitive recursive catalogue. [Comparison of the two presentations](../../Transfer/Coverage.md), [classical](T30/Classical.md) and [exceptional](T30/Exceptional.md) notes check degrees, small cases and exact matrix models. The labels in the bibliography are the paper's own labels.
* [Odd order](../../OddOrder/RESULTS.md), [embedding](../../Embedding/RESULTS.md), [rank two](../../RankTwo/RESULTS.md) and [the two remaining Sylow types](../../FinalRank/RESULTS.md) give the cited implications of §3. These use the same table convention, or its explicit relabelling. [Double covers](../../Double/RESULTS.md) and [abelian Sylow groups](../../Abelian/RESULTS.md) have narrower uses. The latter is a research manuscript. The individual arguments used from it are identified in [T05](T05.md) and the linked application checks.
* Finite subgroup and orbit counts, coset and quotient formulas, Sylow theory, commutator and normalizer identities, finite permutation and linear actions, elementary divisor arithmetic and finite field identities all use the finite interpretation of §2. The [general](../../Transfer/General.md) and [induction](../../Transfer/Induction.md) notes specify the bounds and the limits of that rule. The field extensions and ordinary character operations beyond this convention are detailed in [fields](../../Transfer/Fields.md) and [characters](../../Transfer/Characters.md).
* In §7 the torus assertion is [Milne, *Algebraic Groups*, Cambridge 2017, Corollary 17.36](https://www.jmilne.org/math/Books/iAG2017.pdf#page=375). The group is the reduced connected matrix group over the algebraic closure. In characteristic two the element of order dividing three is semisimple. Its torus commutes with it and the marked subgroup. See [Amendment C](T03/Centralizers.md) and the [author's errata](https://www.jmilne.org/math/Books/iag2errata.html). Only a fixed field implication is transferred.
* [Sporadic sources](T29/Sources.md) and [their applications](T29/Reading.md) distinguish the fixed order, presentation, graph and covering arguments. The checks on the large matrices do not by themselves identify the group. [The corrections](DEPARTURES.md) give other places where a stronger printed assertion was avoided or needed a change of hypotheses.

The [external and internal input guide](INPUTS.md) locates the specific results from the earlier papers, including *Local* in §26 and *Binary* in §34. The [catalogue checks](Checks/FIXED.md) supplement the main suite. For each section below, the [handoff](RESEARCH.md) includes the detailed arguments added on re-examining its strongest applications.

## Section applications

The number in the first column is a section of the paper. The supplement number in the second column is independent of it. Follow the section for cited passages and the check for the actual hypotheses. Each check addresses a mathematical application. None purports to certify all declarations of an imported library.

| Section | Supplement | Result used and reason | Second reading |
| ---: | --- | --- | --- |
| [§6](APPLICATIONS.md#section-6) | [01](T01.md) | Minima in related groups, actions on a series, prime descent and marked component families. The domains support the inductions at §§14–15, 18–19, 25–26, 29 and 32. | [Check](T01/Reading.md) |
| [§7](APPLICATIONS.md#section-7) | [03](T03.md) | 7.1–7.2. Fixed components, descent through the appropriate field, and a rational unipotent. The use of 23.2 is confined to weights and a finite Bruhat calculation, before Lang is needed. | [Check](T03/Reading.md) |
| [§8](APPLICATIONS.md#section-8) | [04](T04.md) | 8.1–8.3. Integral central projections, section columns and defect tests for the character arguments, in particular §18. A residue in a chosen prime is distinct from the corresponding rational number. | [Check](T04/Reading.md) |
| [§9](APPLICATIONS.md#section-9) | [05](T05.md) | 9.1–9.3. Strong closure, separation and low-rank recognition. The marked hypotheses feed §§14–15, 18 and the later two-local arguments. | [Check](T05/Reading.md) |
| [§10](APPLICATIONS.md#section-10) | [02](T02.md) | 10.1. The soluble and general signalizer conclusions have distinct hypotheses. The latter passes through two minima with the required known sections at §§14, 29–32. | [Check](T02/Reading.md) |
| [§11](APPLICATIONS.md#section-11) | [24](T24.md) | 11.1–11.6. Completion and subgroup chains, the two embedding and permutation arguments, the module and projective recognition steps. Used at §§14, 23 and 29–31. | [Check](T24/Reading.md) |
| [§12](APPLICATIONS.md#section-12) | [29](T29.md) | 12.1. Actual sporadic presentation isomorphisms and the two large group identifications used for §13. The 25 numerical rows and index 25 have separate evidence. | [Check](T29/Reading.md) |
| [§13](APPLICATIONS.md#section-13) | [30](T30.md) | 13.1. The model needed by a group argument and the passing record of §1 are compared in both directions at simple groups. This is the conversion used in every row. | [Check](T30/Reading.md) |
| [§14](APPLICATIONS.md#section-14) | [06](T06.md) | 14.1–14.3. Unbalance is treated before vanishing of local odd cores is used. The remaining local lifting and standard subgroup cases give row I. | [Check](T06/Reading.md) |
| [§15](APPLICATIONS.md#section-15) | [07](T07.md) | 15.1–15.3. Schreier, the marked Solomon input and selection in actual centralizers. The equal-order application keeps the original ambient group. | [Check](T07/Reading.md) |
| [§16](APPLICATIONS.md#section-16) | [08](T08.md) | 16.1–16.2. Standard subgroup split and its centralizer. Both quaternion and cyclic alternatives retain the component or quotient required in §§20–24. | [Check](T08/Reading.md) |
| [§17](APPLICATIONS.md#section-17) | [09](T09.md) | 17.1–17.2. Four-group case and crossing, with the two separate pre-balance exclusions used in §14. Triality is transported on the specified quotient. | [Check](T09/Reading.md) |
| [§18](APPLICATIONS.md#section-18) | [10](T10.md) | 18.1–18.2. Sectional rank and quaternion reductions on the allowed marked groups. The two variable-order weak quasithin calls are replaced. Fixed small applications are counted separately. | [Check](T10/Reading.md) |
| [§19](APPLICATIONS.md#section-19) | [11](T11.md) | 19.1–19.3. Classical involutions, order bounds and the additional rank-three use. The same factor map carries the whole marked family. | [Check](T11/Reading.md) |
| [§20](APPLICATIONS.md#section-20) | [12](T12.md) | 20.1. Quaternion Sylow cases in both kinds of centralizer. The proper quotients retain the required smaller-table hypothesis. | [Check](T12/Reading.md) |
| [§21](APPLICATIONS.md#section-21) | [13](T13.md) | 21.1. Alternating cases, including the intrinsic double cover and the different standard-subgroup requirements for a second use of Solomon. | [Check](T13/Reading.md) |
| [§22](APPLICATIONS.md#section-22) | [14](T14.md) | 22.1–22.3. Fixed components, the Harris comparison and the odd standard case. Comparisons are over the specified base, with the orthogonal sign and graph action preserved. | [Check](T14/Reading.md) |
| [§23](APPLICATIONS.md#section-23) | [15](T15.md) | 23.1–23.5. Cyclic cutoff, rational optimal filtration and even classical cases. Only finite root data enter 23.2, also used at §7. | [Check](T15/Reading.md) |
| [§24](APPLICATIONS.md#section-24) | [16](T16.md) | 24.1–24.4. Multiplier maps, central constraints and exceptional standard cases. The Ree exception keeps the extra cover information. | [Check](T16/Reading.md) |
| [§25](APPLICATIONS.md#section-25) | [17](T17.md) | 25.1–25.2. In row II the root supplies characteristic two at every local. The two maximal locals pass to §26 or §28 with the same involution. | [Check](T17/Reading.md) |
| [§26](APPLICATIONS.md#section-26) | [18](T18.md) | 26.1–26.5. Without a faithful local the first quotient calculations determine the centre and the unique maximal overgroup needed in §27. | [Check](T18/Reading.md) |
| [§27](APPLICATIONS.md#section-27) | [19](T19.md) | 27.1. The two action calculations and the order-four continuation give the remaining identification in §25. | [Check](T19/Reading.md) |
| [§28](APPLICATIONS.md#section-28) | [20](T20.md) | 28.1–28.3. Faithful locals, amalgam trees, pushing up and offenders. Infinite paths are replaced by finite words and tests on stabilizers. | [Check](T20/Reading.md) |
| [§29](APPLICATIONS.md#section-29) | [21](T21.md) | 29.1–29.3. Local core for every selected prime, normalizer control and the final uniqueness contradiction. The terminal assertion of §33 uses the marked rank-three data. | [Check](T21/Reading.md) |
| [§30](APPLICATIONS.md#section-30) | [22](T22.md) | 30.1–30.3. Prime greater than three, the strong embedding and block arguments. Projection and fixed cosets retain the needed action at §29. | [Check](T22/Reading.md) |
| [§31](APPLICATIONS.md#section-31) | [23](T23.md) | 31.1–31.3. The case selected at three and the extra intersection exclusion for §29. The latter retains the last count of 20.9. The full seven alternatives for strong embedding have a separate proof. | [Check](T23/Reading.md) |
| [§32](APPLICATIONS.md#section-32) | [25](T25.md) | 32.1–32.3. Local planes and balance give three alternatives at large rank with the stated marked assumptions. These are exactly the inputs to §§33–35. | [Check](T25/Reading.md) |
| [§33](APPLICATIONS.md#section-33) | [26](T26.md) | 33.1. Weak core locality is excluded. The rank-three use of the final argument is supplied separately, without assuming the larger rank in §29. | [Check](T26/Reading.md) |
| [§34](APPLICATIONS.md#section-34) | [27](T27.md) | 34.1–34.4. Binary recognition in the second alternative of §32 and the auxiliary TI test also needed at rank three, where equality of ranks is unavailable. | [Check](T27/Reading.md) |
| [§35](APPLICATIONS.md#section-35) | [28](T28.md) | 35.1–35.2. Both markings pass to the standard Lie case and the plane argument. This closes the third alternative of §32. | [Check](T28/Reading.md) |

## Checks after the final revision

The [576 indexed applications](APPLICATIONS.md) belong to the current assembly. Earlier row identifiers refer to the versions in [the concordance](LOCATORS.md). The [edition record](EDITION.md) supplies the final claim-to-proof mapping, including the title and abstract. [The supplementary application list](INPUTS.md#inputs-after-the-last-revision) gives the new external inputs and the proofs that replace earlier alternatives. [R1–R6](Checks/EDITION.md) tie the resulting calculations to their data. The following concordance distinguishes a changed justification from an additional mathematical input.

| ID | Use | Record |
| --- | --- | --- |
| E1 | §1 and §3, §36. Predicate, search, prefix and simultaneous choice | [C1–C3 and C6](Closure.md) |
| E2 | §§4, 7 and 35. Root, component and torus hypotheses | [C4–C5](Closure.md#L44-L71) · [T03](T03/Edition.md) |
| E3 | §§9, 12–13. Low-rank input and the signed catalogue | [T05](T05/Edition.md) · [T29](T29/Edition.md) · [T30](T30/Edition.md) |
| E4 | §15. Outer groups and odd cores for actual intermediate groups | [Numerical rows](T07/Fischer.md) · [Journal checks](T07/Large.md) · [Six further cases](BOUNDARY.md#L23-L38) |
| E5 | §24. Fixed multipliers, marked element and commutator over a normalizer | [T16](T16/Edition.md) · [Intersection](T16/NormalizerReview.md) |
| E6 | §§25–28. The two vertex calculations and subsequent identifications | [T18](T18/Edition.md) · [T19](T19/Edition.md) |
| E7 | §§29–31. Large sporadic sections in the original ambient group | [Diagram](BOUNDARY.md#L3-L22) · [Consumers](FixedFamiliesUpdate.md) |
| E8 | §§32–35. Binary exit and two marked standard components | [Width calculation](T27/Edition.md#L145-L170) · [Common torus](T03/Edition.md#L379-L464) |
| E9 | Theorem 36.1 and Proposition 15.1 at the graph application | [Comparison](../../../graph-isomorphism/SOURCES.md#release-comparison) · [Applications](../../../graph-isomorphism/Notes/Applications.md) |
