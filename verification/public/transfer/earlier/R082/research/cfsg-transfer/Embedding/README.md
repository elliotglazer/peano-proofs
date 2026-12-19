# Strong embedding and involution centralizers

**Part II · 18 December 2026 · Private working draft**

[134-page paper](embedding.pdf) · [TeX](../../../../../../../../research/cfsg-transfer/Embedding/embedding.tex) · [Index of results](../../../../../../../../research/cfsg-transfer/Embedding/RESULTS.md) · [Uses of Part I](../../../../../../../../research/cfsg-transfer/Embedding/INPUTS.md) · [Scope](../../../../../../../../research/cfsg-transfer/Embedding/PROJECT.md) · [Checks](REVIEW.md) · [Research history](../../../../../../../../research/cfsg-transfer/Embedding/RESEARCH.md)

Suppose that a finite group acts transitively on a set of more than one point, its stabilizer has even order and each involution fixes exactly one point. For a nonabelian simple group the proposed proof recovers a projective line, a Suzuki set or the isotropic lines of a three-dimensional unitary space. The proof carries the specified stabilizer through recognition. This matters when the action is used inside a larger group.

The companion [odd-order manuscript](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/verification/public/transfer/earlier/R081/research/cfsg-transfer/OddOrder/odd-order.pdf) supplies the arithmetic and group-theoretic results used here. Both manuscripts are under review. The classifications in this paper are conditional on those arguments. This is an untagged research edition.

## Where to start

| Question | Proof location | Printed pages |
| --- | --- | ---: |
| How is induction over smaller groups justified? | [Theorem 1.19](../../../../../../../../research/cfsg-transfer/Embedding/01-reduction.tex#L787) | 10–12 |
| Which elements of the matrix groups realize the catalogue entries? | [Chapter 2](../../../../../../../../research/cfsg-transfer/Embedding/02-models.tex) | 13–25 |
| Where do the three possibilities come from? | [Theorem 9.16](../../../../../../../../research/cfsg-transfer/Embedding/09-structure.tex#L837) and [Chapters 10](../../../../../../../../research/cfsg-transfer/Embedding/10-suzuki.tex), [11](../../../../../../../../research/cfsg-transfer/Embedding/11-unitary.tex) | 98–115 |
| What does strong embedding imply for a general group? | [Theorem 12.1](../../../../../../../../research/cfsg-transfer/Embedding/12-recognition.tex#L12) and [Corollary 12.2](../../../../../../../../research/cfsg-transfer/Embedding/12-recognition.tex#L83) | 116–117 |
| How do we construct an answer for the original input? | [Theorem 12.5](../../../../../../../../research/cfsg-transfer/Embedding/12-recognition.tex#L195) and [Corollary 12.6](../../../../../../../../research/cfsg-transfer/Embedding/12-recognition.tex#L226) | 118–119 |
| What determines the odd parts of involution centralizers? | [Theorem 13.1](../../../../../../../../research/cfsg-transfer/Embedding/13-cores.tex#L24) and [Theorem 13.15](../../../../../../../../research/cfsg-transfer/Embedding/13-cores.tex#L580) | 120–127 |
| Why must each involution lie in an elementary abelian group of order eight? | [Example 13.16](../../../../../../../../research/cfsg-transfer/Embedding/13-cores.tex#L623) | 127 |

For example, if the involution graph of the simple input has several components, each is a complete graph. Add one to its size to get the field order $q$. The number of components is $1+q$, $1+q^2$ or $1+q^3$, so the two counts determine the row in the table of actions. The existence of the isomorphism uses Chapters 1–11. Matching two counts alone would not prove that the group belongs to the list.

## Reading and rebuilding

Printed page 1 is page 6 of the PDF. Chapter references marked I are to [the second draft of Part I](https://github.com/elliotglazer/peano-proofs/tree/public-v1.41.0/research/cfsg-transfer/OddOrder). The numbered links in the [input index](../../../../../../../../research/cfsg-transfer/Embedding/INPUTS.md) point to that immutable text. The [manifest](../../../../../../../../research/cfsg-transfer/Embedding/SHA256SUMS) covers the sources, draft and records in this directory, excluding itself.

From this directory run the following command with Tectonic and its ordinary resource bundle available.

~~~text
tectonic --untrusted --keep-logs --keep-intermediates embedding.tex
~~~

The working build used Tectonic 0.17.0 and the Latin Modern math font. Building has no role in the mathematical proof. The body uses only TeX files in this directory. Earlier sources in `notes/` are historical and are excluded from the build.
