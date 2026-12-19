# Wreathed and semidihedral groups

**Part IV · 18 December 2026 · First edition · `low-rank-v1.0.0`**

[167-page paper](low-rank.pdf) · [TeX](low-rank.tex) · [Index of results](RESULTS.md) · [Uses of Parts I–III](INPUTS.md) · [Eleven-point calculation](mathieu/README.md) · [Scope](PROJECT.md) · [Review](REVIEW.md) · [Research history](RESEARCH.md)

What can be learned from the elements that commute with one involution? For the two Sylow types left by [Part III](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-transfer/RankTwo/rank-two.pdf), we find a linear or unitary group on a plane in the centralizer. We determine the part of odd order, count the conjugates of the involution, and use both results to recover the ambient simple group. The exceptional action on eleven points leads to a short word certificate.

**The low-rank result.** Every finite simple table of 2-rank at most two has an accepting catalogue answer in $I\Sigma_1$. No assumption on the catalogue answers for smaller simple sections is needed. The argument depends on the [odd-order paper](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-transfer/OddOrder/odd-order.pdf), [strong embedding](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-transfer/Embedding/embedding.pdf) and [the first rank-two paper](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-transfer/RankTwo/rank-two.pdf). The [author checks](CHECKS.md) give the scope of **Protocol_A tracked author verification**. This is an internal assessment by Codex.

## Reading paths

| Question | Where to look | Printed page |
| --- | --- | ---: |
| How is the plane group recovered? | [1.5](01-fusion.tex#L469) and [8.1](08-field.tex#L47) | 6, 44 |
| What determines the index? | [4.6](04-degrees.tex#L294) and [6.4](06-w-degrees.tex#L461) | 27, 39 |
| What happens to the odd core? | [9.9](09-core.tex#L586) and [18.12](18-cores.tex#L957) | 60, 134 |
| Which hypotheses are available at smaller sections? | [10.1](10-three.tex#L36) | 61 |
| What happens at field sizes three and five? | [10.2](10-three.tex#L104) and [11.12](11-covers.tex#L743) | 62, 76 |
| How do the three-dimensional groups emerge? | [19.1](19-linear.tex#L11), [20.1](20-action.tex#L29) and [21.1](21-coordinates.tex#L12) | 135, 141, 147 |
| How is recognition assembled? | [22.1](22-catalogue.tex#L13) | 155 |
| How can integer weights prove a relation? | [22.2](22-catalogue.tex#L118) and [22.3](22-catalogue.tex#L219) | 156–158 |
| What is proved about the input codes? | [22.4](22-catalogue.tex#L361) | 159 |
| Which four implications remain open? | [22.5](22-catalogue.tex#L426) | 159–160 |

Printed page 1 is page 7 of the PDF. The [calculation record](mathieu/README.md) gives instructions for reproducing the one essential finite computation. It includes the two relators, two verifiers, invalid examples and a generator for the certificate. The high-rank reduction in 22.5 leaves the component case and three characteristic-two cases for further work.

## Build

With Tectonic and its ordinary resources available, run the following command here.

~~~text
tectonic --untrusted --keep-logs --keep-intermediates low-rank.tex
~~~

The chapter build used Tectonic 0.17.0 and Latin Modern math. The [manifest](SHA256SUMS) includes the sources, records, edition, historical variants and computational files, excluding the manifest itself. The additional [research notes](../RankResearch/route.md) are preserved in their own directory. Earlier TeX and numerical programs are excluded from the manuscript build.

See the [build guide](BUILD.md) for the [standalone TeX](../../../releases/low-rank-v1.0.0/low-rank.tex) and file checks.
