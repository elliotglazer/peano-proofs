# Part II · Reading and verification guide

The [scope agreement](PROJECT.md) fixes the three claims. The [index](RESULTS.md) gives 178 numbered mathematical results, three definitions and three examples. The [dependency index](INPUTS.md) gives the locations of the explicit references to the companion paper. The table below links each proof to its working mathematical records. In these records a source hash identifies the version examined, including when a link points to the current text. Use the [version history](RESEARCH.md) to inspect earlier texts and amendments.

| Chapter | Argument, premises and checks | Additional internal reading |
| --- | --- | --- |
| [01 · Involutions, four-groups and induction](01-reduction.tex) | [Applications](01-review.md) | [Reading](review/01-by-08.md) |
| [02 · Matrix actions and indices](02-models.tex) | [Applications](02-review.md) | [Reading](review/02-by-06.md) |
| [03 · Double transitivity](03-transitivity.tex) | [Applications](03-review.md) | [Reading](review/03-by-01.md) |
| [04 · Fixed sets and transfer](04-stabilizers.tex) | [Applications](04-review.md) | [Reading](review/04-by-02.md) |
| [05 · Frobenius alternative](05-frobenius.tex) | [Applications](05-review.md) | [Reading](review/05-by-07.md) |
| [06 · A regular normal supplement](06-supplement.tex) | [Applications](06-review.md) | [Reading](review/06-by-04.md) |
| [07 · The regular group and its field](07-root.tex) | [Applications](07-review.md) | [Reading](review/07-by-05.md) |
| [08 · The odd part](08-mixed.tex) | [Applications](08-review.md) | [Reading](review/08-by-03.md) |
| [09 · Orders and elementary case](09-structure.tex) | [Applications](09-review.md) | [Reading](review/09-by-04.md) |
| [10 · Suzuki reconstruction](10-suzuki.tex) | [Applications](10-review.md) | [Reading](review/10-by-05.md) |
| [11 · Unitary reconstruction](11-unitary.tex) | [Applications](11-review.md) | [Reading](review/11-by-07.md) |
| [12 · Action and catalogue](12-recognition.tex) | [Applications](12-review.md) | [Reading](review/12-by-08.md) |
| [13 · Odd cores](13-cores.tex) | [Applications](13-review.md) | [Reading](review/13-by-03.md) |

The two readings are by contributors to the same project. In the linked records, “independent” refers to a separate reading by another contributor. No external referee has certified the proof. A favorable reading of one chapter need not cover a proof it consumes.

## How the implications fit together

1. The rank-one exclusion in Chapter 1 is for a nonabelian simple group of even order. The rest of the chapter identifies the smaller simple **action** to which an induction entry applies. The rank-one exclusion is not used to rule out arbitrary nonsimple actions. The two model requirements of the reduction are proved in Chapter 2.
2. The statements D, N and S are required at a section already known to be simple with a four and strong embedding. D is Chapter 3. N uses D and the result for proper subgroups, with Chapters 4 and 5 used in Chapter 6. S uses the same proper-subgroup data, the supplied regular group, and Chapters 7–11. The use in Chapter 7 of a result from Chapter 5 about the binary group is independent of the temporary hypothesis of no normal complement. The [Chapter 12 record](12-review.md) checks that these statements meet Theorem 1.19 and produce E1 and E2.
3. The proof in Chapter 13 uses I, Corollary 11.3, after the odd-order theorem. The [local record](13-review.md) checks balance, completion, the change from subgroups of rank three to every four, the full stabilizer case of E1, and the quotient computation for E3. In particular a strongly embedded normalizer is handled even when the ambient group is nonsimple. No case of E3 supplies an input to E1.
4. Part I is used as the specified companion manuscript at the revision linked in [Sources](sources.tex). The proof of E2 uses the actual catalogue and rank and Frobenius exponents of the v2 specification. No result about a simple group carrying some unrelated action or having the same order as a candidate would furnish the needed answer.

## Findings at assembly

* **02A.** The earlier freely labelled formulation did not explicitly put the identity first. The [recheck](review/02-by-06.md) covers the [repaired definition](02-models.tex#L894) and [table and list transformation](02-models.tex#L974). Input triples already have identity label zero. The two [consuming results](12-recognition.tex#L185) distinguish the same cases.
* **04A.** The regular action in [the centralizer chain](04-stabilizers.tex#L722) has $1+\lvert S_A\rvert$ points including the base point. There are at least three points. Thus the index is odd since the nontrivial regular group is a 2-group. This now explicitly proves the Sylow comparison in the transitive subgroup. All later uses of the Sylow order and the two-point stabilizer in that argument keep the same parameters.
* **05A.** The two reductions concerning the binary flag module and the central layer were shortened. The second reading of [Chapter 5](review/05-by-07.md) contains the revision check. A simple submodule of the specified layer suffices. The shorter argument has no dimension-six bound to establish. The [Chapter 6 reading](review/06-by-04.md) checks that the obstruction used there has the same hypotheses.
* **11A.** The shorter unitary argument and the earlier one were both read in [the comparison](review/11-by-07.md). The [identity case](11-unitary.tex#L312) now says explicitly that every line is fixed and that all the indicated automorphisms are trivial. The conclusions feeding the quadratic-extension and reversal arguments are unchanged.
* **12A.** The proof of the normal series was inserted before the graph applications. The strong-embedding witness conclusion is Theorem 12.5. References to a preliminary number in earlier notes must be read using the label `e12:index`.
* **13A.** The [earlier proof](notes/before-13-cores.tex) was checked for isolated fours and the passage from a simple action to the general stabilizer. The two requested clarifications are in [13.11](13-cores.tex#L445) and [13.14](13-cores.tex#L535). The [counterexample in 13.16](13-cores.tex#L636) shows that eliminating coverage would give a false extension. The simple case has an independent sign argument in 13.7.
* The [research history](RESEARCH.md) preserves prior variants and identifies the editorial changes. Unadopted suggestions and comparisons remain with the individual readings. The [closing record](CHECKS.md) and the additional [check of the hypotheses](../Closure/PartII/additional.md) cover the assembled version.

## First edition

The [draft verdict](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/verification/public/transfer/earlier/R082/research/cfsg-transfer/Embedding/REVIEW.md) records the earlier open review. Codex subsequently checked the full mathematical argument after assembly. The thirteen chapter files did not change. See [the supporting records](CHECKS.md) and the [Part I comparison](INPUTS.md). The example link in this edition goes directly to Example 13.16. The earlier link led to the section, which begins with a contrasting example.

Two TeX builds initially differed in the wrapping of the last word in Chapter 1. Suppressing the spaces after master input commands removed this discrepancy. The [production checks](BUILD.md) cover both final builds. This was a typesetting change only. Prior reviews and objections keep their original revisions.
