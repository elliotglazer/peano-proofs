# Nonstandard lengths in the PL4 proof

17 December 2026 UTC. These are original mathematical notes from a further author-side review under Protocol A. I began on A6 and checked the changes to A7, manuscript SHA-256 `54f31193a633f7bc67c7a50a367c93839d116e23fae25825c2e1a7e76daa8175`. The [source table](sources.tsv) gives the exact snapshots and assembly ranges. The only module changes from A6 to A7 are the topological and cap carrier clauses checked in LG-07, with their use in LG-08 and LG-11 through LG-13. The earlier [disk and gluing checks](../covers/README.md) and [transfer checks](../transfer/README.md) stand separately at their stated versions.

**Finding.** No additional choice principle or arithmetic premise was needed in the interfaces tested here. There is a genuine obstruction to the superficially stronger choice rule in LG-02. The group-string contraction and the propagation of markings through later pastes avoid it in distinct ways. The first computes a requested entry using a finite record of prior entries. The second treats the later transport maps as prescribed geometric data on all the edges together.

| Stable IDs | Coverage and tests |
|---|---|
| [LG-01 through LG-03](01-model.md) | Independent requests in the definable expansion, a partial-satisfaction counterexample to unrestricted iteration, and the arithmetic criterion used for dependent calculations. |
| [LG-04 through LG-06](01-model.md) | Free resolutions, small telescope Homs, internal and external transformation lengths, branching and stationary bars, and total colimit presentations. |
| [LG-07 and LG-08](02-disks.md) | Relative geometric witnesses in arbitrary dimension, carrier refinements in A7, and the generator test before substituting a braid at an intermediate disk. |
| [LG-09 and LG-10](02-disks.md) | Prescribed marked homotopies over the boundary of a product of simplices, the nullary knot issue, and the extra induction on order in the deformation calculation. |
| [LG-11 through LG-13](03-contexts.md) | One simultaneous bar for the entire expression, unbounded lengths of self-paste lists, and two ways of comparing contexts when a change of markings reaches every subsequent vertex. |
| [LG-14](03-contexts.md) | The dimension predicate, changes of presentation, choice of puncture, and the final induction on traces. |

The local mathematical inputs are specified by section and module in the notes. This review focuses on their arithmetic combination. It does not claim a separate proof of all the local PL and algebraic results, a formal verification, or a release verdict. The earlier checks of the small telescope presentation and retained rows in the project's `checks/arithmetic-review.md` (P4-A04–06) and `checks/spatial-review.md` (P4-U06–11) were consulted. No external mathematical assertion is used in lieu of the arguments at issue here.

**Version check.** I compared all 35 rows for each assembly in its `check_history.tsv` to the corresponding `pl4.tex` line ranges and original snapshot hashes. For each row take the inclusive one-based line range with line endings retained, strip trailing whitespace at the end of that range and at the end of the snapshot, and compare the resulting bytes. Hash each untrimmed file separately. The 70 range comparisons and the associated hash comparisons passed. [The input hashes](sources.sha256) are relative to `drafts/` in the PL4 project. The table paths include that prefix. [The note hashes](local-record.sha256) are relative to this folder. These checks concern versions only. The mathematical tests use no sampled software result.

