# Simple groups of 2-rank two

**Part III · 18 December 2026 · First edition · `rank-two-v1.0.0`**

[114-page paper](rank-two.pdf) · [TeX](rank-two.tex) · [Index of results](RESULTS.md) · [Uses of Parts I and II](INPUTS.md) · [Scope](PROJECT.md) · [Checks](REVIEW.md) · [Research history](RESEARCH.md)

Consider a nonabelian simple group in which two distinct involutions commute but no three commuting involutions generate a group of order eight. This paper proves in $I\Sigma_1$ that there are four possibilities for a Sylow 2-subgroup. Two of them lead to specific catalogue entries in this volume. [Part IV](../FinalRank/) treats the remaining wreathed and semidihedral cases.

The same method gives tools for higher ranks. In particular the last chapter converts a projective linear or unitary description in **any dimension** to the prescribed index and isomorphism. The earlier [odd-order](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-transfer/OddOrder/odd-order.pdf) and [strong-embedding](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-transfer/Embedding/embedding.pdf) proofs are prerequisites. See [the author checks](CHECKS.md) for the scope of **Protocol_A tracked author verification**. Part IV has a separate review.

## Where to start

| Question | Proof location | Printed page |
| --- | --- | ---: |
| What does an involution commuting with none of its other conjugates tell us? | [Theorem 1.16](01-isolation.tex#L795) | 10 |
| Which Sylow subgroups can occur? | [Theorem 2.13](02-shapes.tex#L623) | 20 |
| What happens in the exceptional case of order 64? | [Theorem 3.9](03-exception.tex#L760) | 30 |
| How do we recognize the projective line? | [Theorem 4.10](04-tori.tex#L538) | 37 |
| How can we control fusion at an odd prime? | [Theorem 6.7](06-fusion.tex#L403) | 51 |
| Where is the four-group case finished? | [Theorem 8.10](08-four-recognition.tex#L646) | 68 |
| How is a seven-point action recovered? | [Theorem 13.7](13-seven.tex#L351) | 95 |
| How are all dihedral cases assembled? | [Theorem 14.10](14-dihedral.tex#L561) | 102 |
| How do we handle omissions from the linear and unitary rows? | [Theorem 15.5](15-indices.tex#L344) | 107 |
| What remains of the low-rank problem? | [Theorem 15.6](15-indices.tex#L462) | 108 |

For one example, the catalogue omits the linear group on a projective line over the field of nine elements. [Twelve cosets](15-indices.tex#L27) give an order-60 subgroup and hence an action on six letters. This is how a ten-point projective description becomes a witness for the alternating group of degree six.

## Reading and rebuilding

Printed page 1 is page 6 of the PDF. The [input index](INPUTS.md) links the companion results to the TeX lines where they are invoked. See [BUILD.md](BUILD.md) for the [single-file TeX](../../../releases/rank-two-v1.0.0/rank-two.tex), [manifest](SHA256SUMS) and production checks. Run the following command in this directory with Tectonic and its usual resources available.

~~~text
tectonic --untrusted --keep-logs --keep-intermediates rank-two.tex
~~~

The working build used Tectonic 0.17.0 with Latin Modern math. The files in `notes/` are historical and are excluded from the build. No external numerical computation is required for the arguments in this paper.
