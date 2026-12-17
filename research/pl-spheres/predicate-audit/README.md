# Independent check of the finite PL assertion

**Disposition.** I found no unresolved defect in the coding or in the mathematical interfaces inspected for the combined [first assembly](../join/drafts/01/pl-spheres.tex), SHA-256 `0d22236a854a56b16e18541de1a4716c9d00e4b4000c97f85462dc3dc4038644`. The precise subject is provability of the finite assertion in first-order Peano arithmetic, with a single numerical dimension variable. The conclusion is conditional on the substantive source proofs identified below. This review is a paper argument and includes supplementary numerical controls. It supplies neither a formal proof object nor an exhaustive independent review of the invariant, smooth topology or the Ricci flow estimates.

## Source and claim map

The [exact input digests](INPUTS.sha256) are part of this record. References use original component lines unless joined lines are named. In the [joined map](../join/drafts/01/pl-spheres.tsv) the label `high` designates H3, `five` designates F4, `low` designates A4 and `core` designates the fourth geometric core. The comparison uses the actual components in the map. The [assembly differences](joined.txt) record every change in the reviewed intervals apart from terminal blank lines. The source for the earlier negative proof is [P](../../../releases/v1.27.0/pl4.tex), SHA-256 `8ea1aec35f21a73e214ed06104b75e5b31fed1ce29c278d88ca12a0ad6cd63e0`.

| IDs | Location and use in assembly 01 | Checked assertions and reconstruction |
|---|---|---|
| PL-PC01–03 | 157–245, 258–418 | [Uniform number tests and direct restriction of traces](witnesses.md). Includes empty face, singleton supports and exact birth and deletion rules. |
| PL-PC04–06 | 157–245, 421–490 | [Path, integral and orientation witnesses](witnesses.md). Includes dimension-zero cardinality, dimension-one connectedness and finite surface moves. |
| PL-PC07–08 | 493–537 | [The same PL4 witness](four.md). Positive certificate translation and the reverse trace translation with all sizes unrestricted. |
| PL-PC09–11 | 493–537, relying on P §§2, 6, 13, 31–33 | [The numerical obstruction and protected collapse](four.md). Arithmetic iteration, orientation transport, puncture and actual base. |
| PL-PC12–14 | 258–418, 7113–7564 | [Variable dimension charts and exact moves](uniform.md). Includes the occupied simplex case and an independent reverse conversion of output traces into positive witnesses. |
| PL-PC15 | 540–746, 2087–2879, 6573–6714 | [Three-dimensional endpoint](uniform.md). Counterexample quantifier, genuine PL maps, arithmetic presentation. |
| PL-PC16 | 6717–7564 | [All dimensions at least six](uniform.md). End hypotheses, two punctures, index range including six and the numerical induction. |
| PL-PC17 | 7567–10202 | [Five-dimensional filling criterion and use](uniform.md). Double, choice order on fixed data, regular level and oriented final filling. |
| PL-PC18 | 248–255, 10205–10232 | [The single arithmetic conclusion](uniform.md). Bounded disjunction, separate dimension five and free-variable high theorem. |
| PL-PD1–4 | Separate diagnostics | [Checks and controls](CONTROLS.md). Stored invocations, output, negative tests and limits. |

For substantive proofs outside this scope see the [P ledger](../../../verification/pl4.md), [A4 record](../low/VERIFICATION.md), [H3 record](../high/VERIFICATION.md) and [F4 record](../high/five-work/VERIFICATION.md), including [F4 findings](../high/five-work/FINDINGS.md) and [adversarial checks](../high/five-work/ADVERSARIAL.md). No new literature theorem enters this check. In particular the fixed ordinary computations used in F4 are identified as inputs there. They do not yield an inference from standard truth to any uniform PA statement in this audit. The scripts and supplementary finite arguments here are original checks of the listed source claims.

## Observations and disposition

* A trace at the empty face would already prove the target. The common input requires only the vertex traces. PL-PC03 supplies every further proper nonempty link by following a face until just before deletion, with a separate convention for facets.
* A generalized stellar exchange, a collapse and a legal move are different tests. PL-PC10–13 separate the presentations and include the two ways an occupied outside simplex is dealt with. The control suite rejects the unguarded replacements.
* The negative proof uses one complex with all three witness lists and transports orientations along arbitrary traces. The positive use of four-sphere links in dimension five starts with actual PL charts. It does not invoke the false $P_4$.
* Two wording observations apply to the abstract of assembly 01, lines 61–70. Link and homology lists start at positive dimension. The zero case uses just two vertices. The stably framed regular level in dimension five precedes middle surgery. The filling criterion uses the final **oriented** acyclic filling, without an extension of the stable framing through that surgery. The numbered statements and deductions give these qualified versions. An abstract should state those same scopes.
* The stronger comparisons PL-PC03 and PL-PC14 are optional. They show that the differences in the indicated finite witness conventions do not enlarge the claim. Neither proves a reformulation of the problem in a language quantifying over arbitrary spaces.

The [contents digest](SHA256SUMS) covers all files in this directory except itself. No earlier paper or verification dossier has been modified.
