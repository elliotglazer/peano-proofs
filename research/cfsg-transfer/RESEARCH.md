# Research handoff

**Classification transfer · 19 December 2026.** The [174-page paper](Work/Papers/transfer.pdf), version `cfsg-transfer-v1.0.0`, treats all four higher-rank cases by interpreting the existing proof. The [cumulative research notes](Work/Transfer/RESEARCH.md) include the original supplements, their application checks and the later repairs. Read the [edition record](Work/Transfer/EDITION.md), [concordance](Work/Transfer/LOCATORS.md) and [findings](Work/Transfer/FINDINGS.md) for the precise scope. The earlier accounts below describe their own versions.

**First odd-order edition.** The [Part I handoff](OddOrder/RESEARCH.md) links the initial plan, transfer experiment, both proof drafts, closing reviews and `odd-order-v1.0.0`. See [the precise scope](OddOrder/CHECKS.md). This edition leaves the other branch papers at their own working status. The historical stages below refer to the evidence then available.

**Subsequent manuscript.** The [connected odd-order draft](OddOrder/) develops the direct proof described below. Its [cumulative history](OddOrder/RESEARCH.md) records the change of route, the preserved preliminary arguments and the remaining checks. The rest of this file describes the first experiment at [its initial revision](https://github.com/elliotglazer/peano-proofs/tree/public-v1.41.0/research/cfsg-transfer).

## What to read

1. [The CFSG paper](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/releases/cfsg-v2.0.0/cfsg.pdf) fixes the arithmetic target. [The odd-order plan](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/verification/public/transfer/earlier/R077/research/feit-thompson/README.md) proposed a first experiment. Its planning status describes the earlier revision.
2. [The eight branches](https://github.com/elliotglazer/peano-proofs/tree/public-v1.41.0/research/cfsg-mm0-progress) preserve the earlier mathematical working notes, examples and separate formal calculations. [The updated B1 guide](B1/README.md) gives the route from local groups to a proposed contradiction. [The earlier audit](B4/B1Audit.md) treats the link to B4 as well. The present project concerns a mathematical manuscript.
3. [The pilot](FT/README.md) contains the first experiment, the transfer arguments it needs, and the exact limits of the conclusion. [The source comparison](FT/coverage/README.md) identifies the target and downstream uses. [The direct proof comparison](FT/alternative-proof/README.md) reviews which intermediate conclusions are avoidable.
4. [The wider investigation](Transfer/README.md) records which arguments may be reusable and where a separate proof is needed. Work on the other branches is preliminary until the odd-order test has been assessed.
5. [The review ledger](REVIEW.md) records open steps. For a continuation, start with O3–O7, use the direct route described in B1, and verify all its interfaces in order. Keep earlier candidate arguments identifiable when replacing them by shorter ones.

## Sources, scope and provenance

The pinned [Axiom development](https://github.com/AxiomMath/CFSG/tree/a41915e0ff87cecea74bdae2913db9b498a39c90) and its [dependency revisions](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/lake-manifest.json) give statements, hypotheses and locations to compare. [The endpoint inventory](Transfer/Coverage.md) records examples of hypotheses only visible inside a proof. These source comparisons do not transfer any proof by themselves.

FT and Transfer contain the mathematical working notes of this stage. The files under B1–B4 are selected updated notes supporting the comparisons, including the [finite foundations](B1/foundations.md), [ordinary characters](B1/characters.md), [transfer calculation](B2/transfer.md) and [semidihedral case](B3/SemidihedralLocalPrimes.md). Relative references to earlier files not reproduced here have been pointed to the preserved revision. The B4 audit is an edited extract with a marked omission concerning a separate calculation outside this project. The proofs and criticisms in these files are historical or current proposals as indicated in the ledger. A verdict on an earlier text does not apply automatically to this revision.

The repository commit containing these notes fixes the working version. Read the linked historical revisions at their own hashes. The [review standard](https://github.com/elliotglazer/protocols/blob/ed51f74964c5fcddeb6ce0c517c1c1c4937b332a/Protocol_A.md) is framework edition 2 with the 16 December 2026 handoff amendment. The present handoff is a progress record. It makes no claim of an independent expert review or a complete arithmetic derivation.

## Second draft of the odd-order paper

The [171-page manuscript](OddOrder/odd-order.pdf), [reading guide](OddOrder/README.md) and [assembled review](AuditB1/README.md) supersede the first draft for current use. The [original assembly](https://github.com/elliotglazer/peano-proofs/tree/public-v1.41.0/research/cfsg-transfer/OddOrder) is preserved with its own checks. The [revision record](AuditB1/revision/assembly.md) compares changes, affected consumers and limitations. The original branch papers and experiment remain available at the revisions given above.

## Strong embedding and odd cores

The [first edition](Embedding/README.md) at `embedding-v1.0.0` follows the [assembled draft](https://github.com/elliotglazer/peano-proofs/tree/public-v1.41.0/research/cfsg-transfer/Embedding). Its [claim record](Embedding/CHECKS.md) links the author readings of all thirteen mathematical chapters including the applications of the first odd-order edition.

The [research handoff for Part II](Embedding/RESEARCH.md) links the chapter notes, earlier branch papers, development of the three models and the [local counterexample](Embedding/13-cores.tex#L636). Its [scope](Embedding/PROJECT.md) covers recognition for a strongly embedded subgroup and the odd-core alternative, with Part I as a prerequisite. Earlier stages and their reviews are retained.

## Simple groups of 2-rank two

The [first edition](RankTwo/README.md) at `rank-two-v1.0.0` follows the [assembled draft](https://github.com/elliotglazer/peano-proofs/tree/public-v1.41.0/research/cfsg-transfer/RankTwo). Its [closing record](RankTwo/CHECKS.md) gives the author readings of all fifteen chapters and the applications of the first two papers.

The [Part III research guide](RankTwo/RESEARCH.md) links the mathematical notes from the B3 project to their current treatments. This includes a proof replacing an earlier computational sieve and a [twelve-coset argument](RankTwo/15-indices.tex#L27) for the exceptional degree-six action. The [last theorem](RankTwo/15-indices.tex#L462) identifies the two remaining Sylow types.

## The last two Sylow types

The [Part IV history](FinalRank/RESEARCH.md) links [the working papers](RankResearch/PROVENANCE.md), previous branch research, historical chapter versions and the integer-weight calculation over a cyclic subgroup of order eleven. The [conditional conclusion](FinalRank/22-catalogue.tex#L426) fixes the four remaining statements. The [assembled draft](https://github.com/elliotglazer/peano-proofs/tree/public-v1.41.0/research/cfsg-transfer/FinalRank) is preserved. The [closing record](FinalRank/CHECKS.md) gives the author readings of the 22 chapters and the computation at `low-rank-v1.0.0`.

## Higher rank after the first four papers

This [untagged research checkpoint](HighRank/README.md) records arguments in progress beyond Part IV. Follow [the history and current qualifications](HighRank/RESEARCH.md) for the two character calculations, the presentation bounds, the Ree exponent exclusions and the scope of each branch. The [file history](HighRank/SOURCES.tsv) distinguishes original notes, revised links and the missing historical B8 note. This collection changes no prior release verdict.

## Double covers in involution centralizers

[Part V](Double/RESEARCH.md) follows the local papers, short character columns and direct presentation calculations through the [first assembled draft](https://github.com/elliotglazer/peano-proofs/tree/public-v1.41.0/research/cfsg-transfer/Double) to the [first edition](Double/double-covers.pdf). The [first higher-rank collection](https://github.com/elliotglazer/peano-proofs/tree/public-v1.41.0/research/cfsg-transfer/HighRank) records the earlier stage before the degree-eleven uniqueness and presentation arguments were combined. The [new snapshot](HighRank/RESEARCH.md) also records work on the other open cases. The [Part V review](Double/REVIEW.md) with the [closing record](Double/CHECKS.md) applies only to that paper, its inputs and its supporting arguments.

## Abelian Sylow groups at two

The [manuscript](Abelian/README.md) now gives a connected argument for the first Janko group and the small Ree family. The [handoff](Abelian/RESEARCH.md) traces the contributions in T01–T04 and links the earlier notes, the revised proofs, the tests and the readings. The [higher-rank collection](HighRank/RESEARCH.md) and the [assignment plan](PLAN-30.md) cover the wider project.
