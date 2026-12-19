# Wreathed and semidihedral groups · Scope and closing check

**B3, conclusion · First edition · 18 December 2026 UTC · `low-rank-v1.0.0`**

[Paper](low-rank.pdf) · [Single-file TeX](../../../releases/low-rank-v1.0.0/low-rank.tex) · [Statements](RESULTS.md) · [Findings](REVIEW.md) · [Research handoff](RESEARCH.md) · [Reproduction](BUILD.md) · [Computation](mathieu/README.md)

This records **Protocol_A tracked author verification** under [edition 2 with the December amendment](https://github.com/elliotglazer/protocols/blob/ed51f74964c5fcddeb6ce0c517c1c1c4937b332a/Protocol_A.md). Codex prepared the paper and performed the author checks. The other readings were internal to this project at the versions recorded. There has been no independent external refereeing or formal verification.

## What was checked

The [project](PROJECT.md) specifies the four claims in arithmetic with existential induction. The inputs are arbitrary finite group tables, with no restriction on their orders. The [specification](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/releases/cfsg-v2.0.0/cfsg.tex) fixes the indexed answers. The [companion inventory](INPUTS.md) gives the consuming lines for 109 marked references to Part I, four to Part II and 73 to Part III. The proof uses the first editions of [I](../OddOrder/CHECKS.md), [II](../Embedding/CHECKS.md) and [III](../RankTwo/CHECKS.md), which I checked before closing this argument. No external classification theorem, presentation theorem or proof-assistant soundness is assumed. The historical references and sources for the finite data are identified in the [paper](sources.tex).

| ID | Claim | Supporting proof |
| --- | --- | --- |
| L1 | Recognize nonabelian simple groups with a wreathed or semidihedral Sylow 2-subgroup, including the involution centralizer and its index. | [22.1](22-catalogue.tex#L13) uses [9.9](09-core.tex#L586), [10.2](10-three.tex#L104) and [18.12](18-cores.tex#L957). [19.1](19-linear.tex#L11) and [21.1](21-coordinates.tex#L12) derive the exact isomorphism and scalar order from the full centralizer and index. |
| L2 | Convert a supplied integer coset history with a positive return and the stated image tests into literal word witnesses. Apply it at tag 3, index 0. | [22.2–3](22-catalogue.tex#L118) and the [finite replay](mathieu/README.md). The construction requires no search termination assumption for other presentations. |
| L3 | Give an accepting catalogue answer by a primitive recursive procedure on every simple group table of 2-rank at most two. Include every passing coded input of that rank. | [22.4](22-catalogue.tex#L361) uses III.15.4–6, L1, L2 and the argument of II.12.6. No proper-section classification assumption is needed for this theorem. |
| L4 | Reduce indexed exhaustiveness over all simple tables to four statements for connected higher-rank groups with the indicated proper-section answers and no strong embedding. | [22.5](22-catalogue.tex#L426) uses L3 and II.12.5, II.13.15. The equivalence is proved. The four statements themselves remain open here. |

## Assembled readings

The [chapter records](REVIEW.md) give the applications, earlier objections, versions and additional readings. These are my closing readings of the assembled chapters including the unnumbered arguments.

| Reading | Proof and use |
| --- | --- |
| [C01](../Closure/PartIV/01.md) | [Chapter 1](01-fusion.tex) · Fusion and isolation lead to the full plane quotient and the two tori, with the odd field group still present. |
| [C02](../Closure/PartIV/02.md) | [Chapter 2](02-projections.tex) · Section projections require compatibility on the actual overlaps. The central extension argument includes the special case at nine, and the ordered-product formula retains the odd-core factor. |
| [C03](../Closure/PartIV/03.md) | [Chapter 3](03-table.tex) · The plane table, selection and extension comparison supply the local rows and the semidihedral isometry. |
| [C04](../Closure/PartIV/04.md) | [Chapter 4](04-degrees.tex) · The signed degrees and class index retain both signs. The ordinary and twisted projections rule out the compatible odd twist. |
| [C05](../Closure/PartIV/05.md) | [Chapter 5](05-w-table.tex) · For a wreathed group the coordinate change on the base, selection and three-axis Fourier calculation supply the integral differences. |
| [C06](../Closure/PartIV/06.md) | [Chapter 6](06-w-degrees.tex) · The Gram calculation includes the reflected arrangement at the smallest parameter. Congruences and the moment identities give the small degree and the index. |
| [C07](../Closure/PartIV/07.md) | [Chapter 7](07-w-twists.tex) · The even values of the small row and the compatible-twist exclusion supply the wreathed inputs to the field argument. |
| [C08](../Closure/PartIV/08.md) | [Chapter 8](08-field.tex) · The two twist exclusions and the field-prime and fixed-space tests eliminate the field factor before the smaller-section induction. |
| [C09](../Closure/PartIV/09.md) | [Chapter 9](09-core.tex) · For the wreathed group, multiplicities, inertia and the intersections of the fixed groups give the central cyclic core and the full centralizer. |
| [C10](../Closure/PartIV/10.md) | [Chapter 10](10-three.tex) · The section induction keeps the whole Sylow order. Over three the two possibilities include the actual action on eleven points. |
| [C11](../Closure/PartIV/11.md) | [Chapter 11](11-covers.tex) · The two-cover and single-cover results use smaller simple sections. The new Sylow count at five avoids the false general exclusion recorded in 11A. |
| [C12](../Closure/PartIV/12.md) | [Chapter 12](12-distinct.tex) · The common selection and principal estimate prove the result for distinct fixed subgroups. The proof uses Chapter 2 for extension. |
| [C13](../Closure/PartIV/13.md) | [Chapter 13](13-local.tex) · Quadratic action, replacement and the terminal normalizer give the tools for a common fixed subgroup. The projective and alternating sections have separate conclusions. |
| [C14](../Closure/PartIV/14.md) | [Chapter 14](14-torus.tex) · Coverage at primes dividing the odd torus order gives the coprimality needed for transport. |
| [C15](../Closure/PartIV/15.md) | [Chapter 15](15-transport.tex) · The transport on odd groups, two separate replacement steps and rank comparison cover the remaining primes except the defining one for a split torus. |
| [C16](../Closure/PartIV/16.md) | [Chapter 16](16-split.tex) · The split torus can normalize translations. The projection argument controls the other fixed groups of a covering normalizer and settles the prime-field case. |
| [C17](../Closure/PartIV/17.md) | [Chapter 17](17-propagation.tex) · Propagation through intersections and all three signed partitions, including opposite pairs, settle the remaining defining prime. |
| [C18](../Closure/PartIV/18.md) | [Chapter 18](18-cores.tex) · Confinement, comparison of tori, character tests and the divisor lists give the semidihedral centralizer. The reading includes a supplementary exact arithmetic replay. |
| [C19](../Closure/PartIV/19.md) | [Chapter 19](19-linear.tex) · In the linear case the original field acts on the recovered plane. Elementary projectivities generate precisely the required image. |
| [C20](../Closure/PartIV/20.md) | [Chapter 20](20-action.tex) · In the unitary case transfer from the scalars and the free action on the additive quotient give the full Sylow action. |
| [C21](../Closure/PartIV/21.md) | [Chapter 21](21-coordinates.tex) · The norm levels, additive coordinates and point-group multiplication give explicit unitary matrices, including the two small endpoints. |
| [C22](../Closure/PartIV/22.md) | [Chapter 22](22-catalogue.tex) · Recognition closes the induction at each section. The word calculation and projective comparison give the required witnesses. The list of smaller sections gives the conditional equivalence. |

## Computation and assessment

I checked the two presentation words and the native action and read the integer deduction rules against the implementations. On the edition files I regenerated the 18,176 bytes of [history](mathieu/cosets.txt) and reproduced the [recorded outputs](mathieu/results.txt) with Python 3.12.14 and Node 24.22.3. The two programs agree on the 720 surviving rows, the return of integer weight eleven at row 39, the bijection on 7,920 representatives and all 31,680 right transitions. All eight and ten negative cases were rejected, respectively. The two sets include overlapping tests. The proof supplies a primitive recursive generator of the expanded elementary lists. The replay checks the compressed data and every image transition. It does not materialize those large lists.

I checked the title, abstract and conclusions against the complete proof after the last substantive changes. The 22 chapter files, preamble and computation directory preserve the exact bytes of the [assembled draft](https://github.com/elliotglazer/peano-proofs/tree/public-v1.41.0/research/cfsg-transfer/FinalRank). The [build record](BUILD.md) describes the editorial changes. The [history](RESEARCH.md) identifies missing intermediate revisions of Chapters 17 and 18. The final versions of both chapters are present and were read as a whole.

I know of no open mathematical premise or required source check within L1–L4. This author assessment is subject to correction. In particular the project has not proved the four higher-rank implications of L4 or the full classification.
