# Strong embedding and involution centralizers

**Part II · 18 December 2026 · First edition · `embedding-v1.0.0`**

[134-page paper](embedding.pdf) · [TeX](embedding.tex) · [Index of results](RESULTS.md) · [Uses of Part I](INPUTS.md) · [Scope](PROJECT.md) · [Findings](REVIEW.md) · [Closing check](CHECKS.md) · [Research history](RESEARCH.md)

Suppose that a finite group acts transitively on a set of more than one point, its stabilizer has even order and each involution fixes exactly one point. For a nonabelian simple group the proof recovers a projective line, a Suzuki set or the isotropic lines of a three-dimensional unitary space. The proof carries the specified stabilizer through recognition. This matters when the action is used inside a larger group.

This edition has **Protocol_A tracked author verification** for [E1–E3](CHECKS.md), including their use of [Part I](../OddOrder/CHECKS.md). Codex performed the author checks and the additional chapter readings were internal. There has been no external refereeing or machine verification. The [release](../../../verification/releases.md) includes the [single-file TeX](../../../releases/embedding-v1.0.0/embedding.tex). The other branches of the classification have separate records.

## Where to start

| Question | Proof location | Printed pages |
| --- | --- | ---: |
| How is induction over smaller groups justified? | [Theorem 1.19](01-reduction.tex#L787) | 10–12 |
| Which elements of the matrix groups realize the catalogue entries? | [Chapter 2](02-models.tex) | 13–25 |
| Where do the three possibilities come from? | [Theorem 9.16](09-structure.tex#L837) and [Chapters 10](10-suzuki.tex), [11](11-unitary.tex) | 98–115 |
| What does strong embedding imply for a general group? | [Theorem 12.1](12-recognition.tex#L12) and [Corollary 12.2](12-recognition.tex#L83) | 116–117 |
| How do we construct an answer for the original input? | [Theorem 12.5](12-recognition.tex#L195) and [Corollary 12.6](12-recognition.tex#L226) | 118–119 |
| What determines the odd parts of involution centralizers? | [Theorem 13.1](13-cores.tex#L24) and [Theorem 13.15](13-cores.tex#L580) | 120–127 |
| Why must each involution lie in an elementary abelian group of order eight? | [Example 13.16](13-cores.tex#L636) | 127 |

For example, if the involution graph of the simple input has several components, each is a complete graph. Add one to its size to get the field order $q$. The number of components is $1+q$, $1+q^2$ or $1+q^3$, so the two counts determine the row in the table of actions. The existence of the isomorphism uses Chapters 1–11. Matching two counts alone would not prove that the group belongs to the list.

## Reading and rebuilding

Printed page 1 is page 6 of the PDF. Chapter references marked I are to [the first edition of Part I](https://github.com/elliotglazer/peano-proofs/tree/public-v1.41.0/research/cfsg-transfer/OddOrder). The [input index](INPUTS.md) explains its relation to the pinned draft locations. See [the build and file checks](BUILD.md) for the two TeX versions and the scope of the [checksums](SHA256SUMS). Earlier sources under `notes/` are excluded from the build.
