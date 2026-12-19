# Transfer theorems for finite groups

**Classification of finite simple groups in $I\Sigma_1$ · Edition `cfsg-transfer-v1.0.0` · 19 December 2026.** [Manuscript](Work/Papers/transfer.pdf) · [Standalone TeX](Work/Papers/transfer.tex) · [Argument and inputs](Work/Transfer/INVENTORY.md) · [Findings](Work/Transfer/FINDINGS.md) · [Research notes](Work/Transfer/RESEARCH.md) · [Calculations](Work/Transfer/Checks/EDITION.md)

The [transfer project](Work/Transfer/PROJECT.md) follows the existing classification proof, cites ordinary finite group theory and treats the steps that require special care in arithmetic. Theorem 36.1 gives an informal proof of indexed exhaustiveness in $I\Sigma_1$, including all four higher-rank cases. The [application checks](Work/Transfer/APPLICATIONS.md) and [comparison of the 96 departures](Work/Transfer/DEPARTURES.md) accompany this paper. The [Protocol A author review](Work/Transfer/EDITION.md) records the scope of the transfer and the calculations repeated for this edition. The earlier editions below retain their original scope.

## Earlier papers

**Part I · First edition · 18 December 2026.** [Finite groups of odd order in arithmetic](OddOrder/odd-order.pdf) · [Standalone TeX](../../releases/odd-order-v1.0.0/odd-order.tex) · [Result index](OddOrder/RESULTS.md) · [Author check](OddOrder/CHECKS.md) · [Release register](../../verification/releases.md). The 171-page manuscript proves the odd-order implication in $I\Sigma_1$ and two corollaries. **Protocol_A tracked author verification** at `odd-order-v1.0.0` applies to this paper and its supporting argument. Codex performed the author checks. There has been no external refereeing or machine verification.

**Part II · First edition · 18 December 2026.** [Strong embedding and involution centralizers](Embedding/embedding.pdf) · [Standalone TeX](../../releases/embedding-v1.0.0/embedding.tex) · [Result index](Embedding/RESULTS.md) · [Uses of Part I](Embedding/INPUTS.md) · [Author check](Embedding/CHECKS.md). This 134-page paper proves the strong embedding and odd-core implications, including the specified catalogue witnesses. **Protocol_A tracked author verification** at `embedding-v1.0.0` covers [E1–E3](Embedding/PROJECT.md) and their supporting arguments. The checks are by Codex and internal to the project.

**Part III · First edition · 18 December 2026.** [Simple groups of 2-rank two](RankTwo/rank-two.pdf) · [Standalone TeX](../../releases/rank-two-v1.0.0/rank-two.tex) · [Results](RankTwo/RESULTS.md) · [Companion inputs](RankTwo/INPUTS.md) · [Author check](RankTwo/CHECKS.md). This 114-page paper gives the four Sylow types, treats the dihedral and exceptional unitary cases and converts linear and unitary identifications to catalogue entries in every dimension. **Protocol_A tracked author verification** at `rank-two-v1.0.0` covers [R1–R3](RankTwo/PROJECT.md) and their supporting arguments. The checks are by Codex and internal to the project.

**Part IV · First edition · 18 December 2026.** [Wreathed and semidihedral groups](FinalRank/low-rank.pdf) · [Standalone TeX](../../releases/low-rank-v1.0.0/low-rank.tex) · [Result index](FinalRank/RESULTS.md) · [Eleven-point calculation](FinalRank/mathieu/README.md) · [Author check](FinalRank/CHECKS.md). This 167-page paper treats the two Sylow types left in Part III and gives catalogue witnesses for all simple groups of 2-rank at most two. **Protocol_A tracked author verification** at `low-rank-v1.0.0` covers [L1–L4](FinalRank/PROJECT.md) and their supporting arguments. That edition ends with [four higher-rank implications](FinalRank/22-catalogue.tex#L426).

**Part V · First edition · 18 December 2026.** [Double covers in involution centralizers](Double/double-covers.pdf) · [Standalone TeX](../../releases/double-covers-v1.0.0/double-covers.tex) · [48 numbered items](Double/RESULTS.md) · [Author checks](Double/CHECKS.md) · [Computations](Double/COMPUTATIONS.md). The 104-page paper proves a bounded-centralizer transfer theorem and identifies the McLaughlin and Lyons groups under [the stated double-cover hypotheses](Double/PROJECT.md). **Protocol_A tracked author verification** at `double-covers-v1.0.0` covers D1–D3. This edition treats two of the centralizer identifications used in the higher-rank discussion.

**Part VI · Research draft · 19 December 2026.** [Abelian Sylow 2-subgroups](Abelian/abelian-sylow.pdf) · [Index](Abelian/RESULTS.md) · [Review](Abelian/REVIEW.md) · [Computations](Abelian/COMPUTATIONS.md) · [Sources and notes](Abelian/RESEARCH.md). The 126-page manuscript now gives arguments for both [opening theorems](Abelian/PROJECT.md). Chapters 17–31 take the case above five through the field descent, uniqueness of the action and the map to the indexed small Ree group. This is an untagged draft under review. The [30 assignments](PLAN-30.md) concern the wider classification.

**Higher rank · Internal working notes.** The [earlier research guide](HighRank/README.md) connects the four implications to arguments on components, lifting, actions, characters and individual presentations. It includes [the results of selected replays and known qualifications](HighRank/RESEARCH.md). The subsequent transfer argument is in the [new paper](Work/Papers/transfer.pdf).

## Why begin with odd order?

A proof about a variable finite group often uses the same kinds of construction many times. If one can justify those constructions once, the remaining work consists of checking their applications and proving the arguments they do not cover. Odd order tests this method on local subgroups, representations, characters and minimal counterexamples in the same proof.

The arithmetic theorem in Part I is that every group table $G$ of odd order $n$ has $G^{(n)}=1$. The two lines of investigation have different purposes.

* [The noncoherence experiment](FT/README.md) starts from a specific use in the classification proof. It isolates eight shared families of deductions and eight arguments specific to this application. [The coefficient theorem](FT/Noncoherence.md) needs only one degree-zero relation. [The source comparison](FT/coverage/README.md) identifies six direct later uses and distinguishes them from nearby character assertions.
* [The direct proof](B1/README.md) starts with the smallest nonsolvable section of a fixed table. It aims to exclude all the resulting local configurations. The [earlier cross-check](B4/B1Audit.md) identifies a correction in the diagonal case. [The comparison of the two approaches](FT/alternative-proof/README.md) explains why a conclusion from one route cannot automatically be substituted into the other.

The test of feasibility is whether one connected proof in roughly 100–300 pages can discharge **all** its mathematical premises to the [tracked review standard](https://github.com/elliotglazer/protocols/blob/ed51f74964c5fcddeb6ce0c517c1c1c4937b332a/Protocol_A.md). Both complete drafts meet the length target. The [review record](OddOrder/REVIEW.md) distinguishes that observation from a verdict on correctness.

## Start here

| Purpose | Reading |
| --- | --- |
| Exact claim and limits | [Project](PROJECT.md) |
| Statements, dependencies and gaps | [Review ledger](REVIEW.md) |
| Earlier work, alternatives and source revisions | [Research handoff](RESEARCH.md) |
| General transfer arguments and examples outside B1 | [Reading guide](Transfer/README.md) |
| Arithmetic classification target | [Tagged paper](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/releases/cfsg-v2.0.0/cfsg.pdf) |

Only the specified claims of a tagged edition carry that edition’s verdict. Earlier editions retain their original claims and verdicts.
