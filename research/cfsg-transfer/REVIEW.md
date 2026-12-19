# Review ledger

**Odd-order edition 1.0.0.** [Closing scope and evidence](OddOrder/CHECKS.md) · [Findings R1–R17](OddOrder/REVIEW.md) · [Research handoff](OddOrder/RESEARCH.md). At `odd-order-v1.0.0` O1–O4 and O6–O8 of the original investigation are addressed by C1–C7. O5 and the proposed source-specific uses of that obstruction are superseded for this implication. The [complete earlier ledger](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/verification/public/transfer/earlier/R081/research/cfsg-transfer/REVIEW.md) and its objections are retained at their original scope. The full classification is open here.

## Earlier working assessments

**Update after the second draft.** [The second readings and revision ledger](AuditB1/README.md) cover the first assembled proof and the changes in the second. The [application checks](AuditB1/revision/assembly.md) include an explicit comparison of the four instances of the extension theorem. This working edition remains under review.

**First assembly.** The [current review guide](OddOrder/REVIEW.md) follows the complete proposed proof. In particular the [case split](OddOrder/11-review.md) now addresses O8 as an assembled implication. The inventory below preserves the status of the [first experiment](https://github.com/elliotglazer/peano-proofs/tree/public-v1.41.0/research/cfsg-transfer), including its own open checks.

**Status on 18 December 2026.** This is a working inventory. A checked implication with open antecedents remains conditional. The direct proof is a candidate undergoing reconstruction and review. No Protocol A completion is recorded. Agent reviews are internal project evidence.

## Odd order

| ID | Input and obligation | Current evidence and remaining checks |
| --- | --- | --- |
| O1 | Arbitrary odd-order group table, solvability by the $n$th derivative | [Target](PROJECT.md). Reduction by a smallest nonsolvable section is in the [pilot introduction](FT/README.md). The contradiction in that section is the main outstanding claim. |
| O2 | A fixed deduction must respect the arithmetic representations and induction restrictions | [Interpretation](Transfer/General.md), [induction rules](Transfer/Induction.md), [finite reasoning](FT/finite-reasoning/README.md). Check the selected rules at each use in the connected proof. |
| O3 | Local analysis requires signalizer completion, length one, planes, separation, and the reflected pair without circular use of odd order | [Prior proof, §§1–2](B1/README.md), [local comparison](FT/local-analysis/README.md), [audit](B4/B1Audit.md). Check the minimal-section restrictions and the normalizers in each exceptional case. |
| O4 | Character and field constructions must supply simultaneous data and integral statements | [Foundations](FT/ordinary-characters/foundations.md), [character arguments](FT/ordinary-characters/README.md), [modules](FT/fields-modules/README.md), [packet integrality](FT/coherence/dade.md). Verify all uses on the same lattices and in the required prime characteristics. |
| O5 | A coherent isometry on the specified induced family would have a coefficient of absolute value $|D|$ | The [strict bound](FT/Noncoherence.md) contradicts this under its displayed hypotheses. [Two images](FT/coverage/two-images.md) and the [free-partner count](FT/FrobeniusPartner.md) are the two short calculations. [Local matching](FT/local-analysis/README.md) still depends on O3. [The source audit](FT/coverage/README.md) identifies the six later consumers. |
| O6 | One or two nontrivial inner complements, or all ordinary maximals | [Configuration and paths](B1/README.md), [alternative argument](FT/alternative-proof/README.md). Check the one-inner packet argument, both-inner reduction, the diagonal normalizer, and the all-ordinary exclusion separately. A proof of O5 alone does not imply any of these. |
| O7 | Two elementary modules and the exact normalizer hypotheses needed for the last contradiction | [Final reduction](FT/final-contradiction/README.md) and [field obstruction](FT/final-contradiction/Field.md). Match all hypotheses before importing the field count, including the cubic case. |
| O8 | All dependencies close under a single set of conventions | Pending a connected manuscript, application review, repairs, and final rereading. No essential computation is claimed in this review. |

## Specific findings

* **F1. A missing normalizer hypothesis.** The [earlier review](B4/B1Audit.md) identifies the issue in the diagonal action. The [earlier repair](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B1/split-packets.md) requires the normalizer test at *every* prime of the diagonal group. Verify the supply of these tests from the full classification of maximals and check the consequent fusion calculation before using the ordinary theorem.
* **F2. Location of a Hall subgroup.** The conjugacy count on the partner side needs a Hall condition in the ambient group. Hall status in a proper subgroup alone does not suffice. See [the partner calculation](FT/FrobeniusPartner.md) and [the end of the local proof](FT/local-analysis/README.md). The local inputs remain subject to O3.
* **F3. Scope of a degree-zero calculation.** A single obstruction suffices to refute the claimed coherent extension. It does not give all methods used elsewhere on related characters. [The six uses](FT/coverage/README.md) and the [comparison of approaches](FT/alternative-proof/README.md) separate those tasks.
* **F4. The exceptional Sylow normalizers.** The [ordinary theorem](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B1/ordinary.md) allows the overgroup of a noncyclic Sylow normalizer either to be ordinary or to contain the centralizers of every nonidentity member of that Sylow subgroup. The elementary pair needs the second alternative for its two defining primes. Retain both alternatives through final assembly.

## Larger programme

[The root inventory](Transfer/Coverage.md) distinguishes the abelian argument from eight branches. Its ten selected calls have 113 theorem argument positions, counting repetitions. Those positions are neither 113 distinct exceptions nor a census of CFSG. The [other working results](Transfer/README.md) require further application reviews. There is no defensible percentage of the full theorem or completion date from these counts.

## Part II

The [chapter and assembly records](Embedding/REVIEW.md) cover the action, witness and odd-core arguments. The [uses of Part I](Embedding/INPUTS.md) point to the second odd-order draft. An [example](Embedding/13-cores.tex#L636) shows why the coverage condition matters. The [closing record](Embedding/CHECKS.md) gives the checks of the assembled proof and use of Part I for E1–E3 at `embedding-v1.0.0`. The [prior assessment](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/verification/public/transfer/earlier/R082/research/cfsg-transfer/Embedding/REVIEW.md) is preserved.

## Part III

The [review guide](RankTwo/REVIEW.md) covers the reduction of B3, the recognized cases and the conversion in type A. Its [input list](RankTwo/INPUTS.md) uses fixed revisions of Parts I and II. The [field-automorphism example at 125](RankTwo/review/08-by-02.md) records a necessary hypothesis in Lemma 8.4. The [closing readings](RankTwo/CHECKS.md) cover R1–R3 with their supporting arguments at `rank-two-v1.0.0`. The [draft assessment](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/verification/public/transfer/earlier/R083/research/cfsg-transfer/RankTwo/REVIEW.md) is retained.

## Part IV

See the [chapter records and findings](FinalRank/REVIEW.md), the [uses of Parts I–III](FinalRank/INPUTS.md) and [the computation record](FinalRank/mathieu/README.md). At five the earlier exclusion by a self-centralizing Sylow four-group is false. [Lemma 11.11](FinalRank/11-covers.tex#L693) instead uses the actual order and Sylow counts. The [closing readings](FinalRank/CHECKS.md) cover L1–L4 and their supporting arguments at `low-rank-v1.0.0`. The [first assessment](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/verification/public/transfer/earlier/R084/research/cfsg-transfer/FinalRank/REVIEW.md) is preserved. The higher-rank implications remain open.

## Part V

The [first edition](Double/README.md) has [author readings](Double/REVIEW.md), [corrections](Closure/PartV/Findings.md) and a [computational record](Double/COMPUTATIONS.md). The [closing review](Double/CHECKS.md) applies at `double-covers-v1.0.0`. The eight active directions of the higher-rank project are recorded in [the working research collection](HighRank/README.md). Their results have separate premises and do not follow from the review status of the first five papers.

## Part VI

The [author readings](Abelian/REVIEW.md) and [computations](Abelian/COMPUTATIONS.md) accompany the [31-chapter manuscript](Abelian/README.md). The [earlier findings](Closure/PartVI/Findings.md) and [integration record](Abelian/REVIEW.md#changes-to-the-reduction) describe the corrected arguments. The [index](Abelian/RESULTS.md) includes Theorem 26.2 on the field image and Theorem 31.1 on the map to the small Ree model. No release verdict has been issued for Part VI or for the remaining higher-rank arguments.
