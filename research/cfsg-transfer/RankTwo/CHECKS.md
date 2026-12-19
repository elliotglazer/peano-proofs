# Simple groups of 2-rank two · Scope and closing check

**B3, first part · First edition · 18 December 2026 UTC · `rank-two-v1.0.0`**

[Paper](rank-two.pdf) · [Single-file TeX](../../../releases/rank-two-v1.0.0/rank-two.tex) · [Index of statements](RESULTS.md) · [Findings](REVIEW.md) · [Cumulative handoff](RESEARCH.md) · [Reproduction](BUILD.md)

This is the record of **Protocol_A tracked author verification** under [edition 2 with the December amendment](https://github.com/elliotglazer/protocols/blob/ed51f74964c5fcddeb6ce0c517c1c1c4937b332a/Protocol_A.md). Codex wrote the paper and made the author checks. Contributors within the same project performed additional readings at the versions indicated in the records. No external refereeing or formal verification is claimed.

## Claims and assumptions

See [the precise scope](PROJECT.md). We work with arbitrary coded finite groups in $I\Sigma_1$. The [companion index](INPUTS.md) links uses of results from the two earlier papers. Before applying them here I checked those proofs, including the finite interpretation, induction on sections, character theory, odd-order theorem and recognition of the strongly embedded action. The [Part I](../OddOrder/CHECKS.md) and [Part II](../Embedding/CHECKS.md) records give those readings.

| ID | Conclusion | Proof |
| --- | --- | --- |
| R1 | Detect when the image of an involution is central modulo the odd core. At an odd prime control fusion by the normalizer of the center of the Thompson subgroup when the group has no quaternion section of order eight. | [1.16–1.18](01-isolation.tex#L795), [6.7–6.8](06-fusion.tex#L403). The two conclusions have separate hypotheses. |
| R2 | A nonabelian simple group of 2-rank at most two has rank two and one of four Sylow types. The exceptional type gives $\mathrm{PSU}_3(4)$. A dihedral Sylow subgroup, including a four-group, gives $\mathrm{PSL}_2(q)$ for $q\ge5$ odd or $\mathrm{Alt}(7)$. | [2.13](02-shapes.tex#L623), [3.9](03-exception.tex#L760), [8.10](08-four-recognition.tex#L646), [14.10](14-dihedral.tex#L561). |
| R3 | From a projective linear or unitary identification in any dimension $d\ge2$ of a nonabelian simple table, produce the exact catalogue entry and bijection. A search on the original table alone succeeds in both cases recognized in R2. | [15.5–15.6](15-indices.tex#L344). The five omitted linear pairs use the exceptional identifications of Chapters 4 and 15. |

The [classification text](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/releases/cfsg-v2.0.0/cfsg.tex) fixes representations, parameter bounds and the output test. The [source comparisons](sources.tex) give historical statements and motivation. All mathematical inputs for the arguments are proved here or in the two companion papers. The old computational sieve, proof-system developments and classical classification results supply no additional premises.

## Assembled readings

The [working ledger](REVIEW.md) links each chapter's applications, additional reading and earlier objections. The table gives the closing author readings and how the conclusions are used. These checks include unnumbered arguments. The 117 marked references to Part I and 22 to Part II in the [index](INPUTS.md) locate explicit citations, including introductory statements.

| Reading | Proof and use |
| --- | --- |
| [C01](../Closure/PartIII/01.md) | [Chapter 1](01-isolation.tex) gives the integral tests for sections and the linear character argument. The last corollary forces movement of a central involution in the simple case. |
| [C02](../Closure/PartIII/02.md) | [Chapter 2](02-shapes.tex) uses the preceding movement, I.11.2 and II.1.8. The scalar argument in 2.12 uses an embedding in the semilinear group. This yields the four types. |
| [C03](../Closure/PartIII/03.md) | [Chapter 3](03-exception.tex) uses the order-64 Sylow structure and constraints on selected character rows to give strong embedding. Part II identifies the action. An optional [arithmetic check](../Closure/PartIII/03-arithmetic.md) repeats some comparisons in the proof. |
| [C04](../Closure/PartIII/04.md) | [Chapter 4](04-tori.tex) reconstructs the projective action from the torus, the involution and the intersection conditions. It also supplies the degree-five identification. |
| [C05](../Closure/PartIII/05.md) | [Chapter 5](05-four.tex) uses the principal column to restrict the index and the action on linear labels of the odd fixed subgroup. 5.10 lists the further hypotheses needed to use 4.10. |
| [C06](../Closure/PartIII/06.md) | [Chapter 6](06-fusion.tex) reduces to characteristic-$p$ sections and proves simultaneous conjugation. The restriction in 6.7 excludes $Q_8$ even as a quotient of a subgroup. It holds for cyclic and dihedral Sylow 2-subgroups. |
| [C07](../Closure/PartIII/07.md) | [Chapter 7](07-four-reduction.tex) applies the local results in smaller sections. This proves maximality outside the degree-five case and leaves a specified mixed action or recognition. |
| [C08](../Closure/PartIII/08.md) | [Chapter 8](08-four-recognition.tex) rules out the mixed action with the two incompatible bounds in 8.7. For the second conclusion of 8.4 the use here supplies both conditions. The weaker first conclusion suffices in Chapter 14. |
| [C09](../Closure/PartIII/09.md) | [Chapter 9](09-columns.tex) obtains the index and degree identities for larger dihedral groups. The ratio argument keeps the divisibility condition on the two indices. |
| [C10](../Closure/PartIII/10.md) | [Chapter 10](10-structure.tex) uses smaller simple sections to obtain the unique maximal overgroup and preserve the requisite odd core. |
| [C11](../Closure/PartIII/11.md) | [Chapter 11](11-actions.tex) gives the decomposition of the odd group in the absence of mixed action, retaining the fixed subgroup for the next test. |
| [C12](../Closure/PartIII/12.md) | [Chapter 12](12-linear.tex) uses the linear characters with their multiplicities to remove that subgroup. The alternative to projective recognition includes the local data needed at order 2520. |
| [C13](../Closure/PartIII/13.md) | [Chapter 13](13-seven.tex) reconstructs seven letters from 35 conjugate subgroups. Faithfulness and the order determine the alternating action. |
| [C14](../Closure/PartIII/14.md) | [Chapter 14](14-dihedral.tex) handles mixed action using 12.5 or the bound of 8.7 and closes the smaller-section induction. This supplies 14.10 before the order-168 comparison of 15.3. |
| [C15](../Closure/PartIII/15.md) | [Chapter 15](15-indices.tex) compares the integral equations by finite pivot trees for each polynomial, treats the graph factor, and takes the center of the derived group for the catalogue quotient. Recognition ensures the witness search on the input succeeds. |

## Assessment

I read the assembled argument after the revision of 8.4 and checked the claims in the title, abstract, guide and last chapter against it. The fifteen chapters retain their exact bytes from the [assembled draft](https://github.com/elliotglazer/peano-proofs/tree/public-v1.41.0/research/cfsg-transfer/RankTwo). See the [production record](BUILD.md) for the editorial changes. The field map at 125, the smaller-section calls and the integral comparison in variable dimension are covered by the readings above.

I know of no outstanding mathematical premise or required source check within R1–R3. This is an author assessment subject to correction. Part IV treats the semidihedral and wreathed cases separately. Neither those arguments nor any proposed classification in higher rank is covered by this assessment.
