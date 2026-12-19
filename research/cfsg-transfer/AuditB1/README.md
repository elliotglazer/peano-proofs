# Odd order · Second reading and revisions

These are working mathematical notes for the [odd-order paper](../OddOrder/README.md). They distinguish two objects of review. The first is the [assembled first draft and inventories](https://github.com/elliotglazer/peano-proofs/tree/public-v1.41.0/research/cfsg-transfer/OddOrder), from 18 December 2026, with its [own manifest](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/verification/public/transfer/earlier/R080/research/cfsg-transfer/OddOrder/SHA256SUMS). The second is the [revised proof](../OddOrder/odd-order.tex). Its [main review ledger](../OddOrder/REVIEW.md) links the earlier evidence to the present arguments.

## Reading the original assembly

| Topic | Author's reading | Additional internal check |
| --- | --- | --- |
| Arithmetic | [Records and induction](lead/01.md) | [Arithmetic and group arguments](02.md) |
| Solvable groups and coprime action | [Chapter 2](lead/02.md) | [Arithmetic and group arguments](02.md) |
| Field constructions and character theory | [Chapter 3](lead/03.md) | [Character audit](03.md) |
| Completion and uniqueness | [Chapter 4](lead/04.md) | [Local proof](04.md) |
| Planes and prime sets | [Chapter 5](lead/05.md) | [Cyclic transfer and centralizers](05.md) |
| The reciprocal pair | [Chapter 6](lead/06.md) | [Actions and local configuration](06.md) |
| One nontrivial inner group | [Chapter 7](lead/07.md) | [Character calculations](07.md) |
| Two nontrivial inner groups | [Chapter 8](lead/08.md) | [Kernels and supporting families](08.md) |
| Ordinary groups | [Chapter 9](lead/09.md) | [Splitting and noncovering](09.md) |
| Pair exclusion | [Chapter 10](lead/10.md) | [Character comparison and field obstruction](10.md) |
| Final implication | [Assembly](lead/11.md) | [Checks across Chapters 8–11](08.md) |

[Four transfer problems](packets.md) gives the shared rule considered while reading the first draft. It records limitations of the adjoint operation and the hypotheses for each proposed use. It precedes the final statement of Theorem 3.28.

## Reading the second draft

* The [author's checks of the revision](revision/assembly.md) record the substantive changes, their downstream uses and the current limits.
* [Arithmetic and field transfer](revision/arithmetic.md) checks the new descent condition, field construction, the bound in integral induction and enlargement of the common field.
* [Completion](revision/completion.md) tests the new order and rank hypotheses, including a rank-two counterexample and a failure of automatic balance.
* [Local cores and the four supports](revision/cores.md) checks the result needed from Chapters 5–6 for each of the applications.
* [Extension and the full normal Hall subgroup](revision/extension.md) tests the general rule, changes of prime sets and the revised Chapter 7 through the character estimates.
* [The ordinary case and the last pair](revision/ordinary.md) checks both centralizer products, the projection argument, the new noncovering proof and the later uses.
* [Counterexamples and objections to the foundations](revision/objections.md) checks the quantifier restrictions again, the oddness condition of Corollary 2.23 and the full decomposition over the chosen field in Proposition 3.25.
* [The final pair and the field obstruction](revision/last.md) rechecks the cubic alternative, power operations, orientation and the assembly after the repairs.

The contributors are part of one Codex project. The additional readings are separate checks within it, including work by contributors to other chapters. They carry no outside certification. Notes under `lead` and the numbered notes above concern the first assembly, even where a later manuscript has retained a label. Links from the older numbered notes to that manuscript are pinned to its revision in the copy. Reading the detailed notes against the right source matters because some labels and equation numbers changed. The [digest list](SHA256SUMS) binds the distributed notes. Links, line endings and trailing spaces can have editorial adjustments. The actual proof files and their digests are identified separately.
