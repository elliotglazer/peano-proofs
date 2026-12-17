# HN-44 · Scope and objects

**Edition D18.3 · 17 December 2026.** [Complete manuscript](../../releases/v1.40.0/double.pdf) · [TeX](../../releases/v1.40.0/double.tex) · [Article and verification record](../../verification/exponential.md) · [Proof inventory](VERIFICATION.md) · [Reproduction](README.md#reproduction)

The public destination is `elliotglazer/peano-proofs` at `public-v1.40.0`. The previous [article](../../releases/v1.28.0/double.pdf) and the record of [its applications](../../verification/dimension.md) remain available. [Sources and permission notices](SOURCES.md) identify the numerical inputs and the material omitted from this distribution. The release includes the complete paper, mathematical working notes, model reports, rational data, graph specifications and offline checks.

## Statements

| ID | Target |
| --- | --- |
| D18-A | For every integer $d\ge16$, find a finite rational set with all unit edges, chromatic number $2^{4\lfloor d/4\rfloor-6}+1$, order, absolute coordinate numerators and a common positive denominator strictly below $2^{2^{7d^2}}$. In particular $\chi>2^{d-9}$. |
| D18-B | For the twenty pairs in Table 1 find a rational induced graph of that exact chromatic number. Bound order, absolute numerators and a common denominator by $2^{2^{10000}}$ for even $d$ and $7,11$, and by $2^{2^{2^{10000}}}$ otherwise, all strictly. |
| D18-C | For every $d\ge3$, $k\ge1$, transfer the scalar inequalities of Proposition 26 to agreement $>1/u$ with the displayed integer parameters. For $d\ge5$ use the explicit rational box to obtain an induced graph requiring $k+1$ colours exactly. |
| D18-D | Preserve the planar six-colour theorem, the general colour-labelled transfer and the previous dimension construction. The last is stated in §10.7 with its larger pre-deletion count. |

An induced graph has one vertex at each of a finite set of distinct points and an edge for every unordered pair at Euclidean distance exactly one. The finite specification uses integers and one common denominator. After appending zero coordinates, the distance test is equality of sums of integer squares. The numerical size bounds do not estimate enumeration time.

The agreement probability is for independent uniform translation modulo the periods and uniform unit direction. Grid periods and the reciprocal mesh are positive integers. A common period may be obtained by taking a common multiple. Frequencies in §§10.2–10.6 are angular. Multiplying ordinary dual-lattice coordinates by $2\pi$ accounts for the convention of the earlier sections.

The new proof is intended as one informal argument in arithmetical comprehension, with the dimension and the integer inputs free. The finite conclusions with the indicated rational data are first-order statements, so the project uses arithmetical conservation to obtain PA derivability. This does not assert a weaker induction bound or a checked derivation.

## Dependencies and limits

D18-A and D18-B use the earlier project's [integer-sphere theorem](https://github.com/elliotglazer/peano-proofs/blob/public-v1.39.0/releases/v1.17.0/lattice.tex#L58-L73). D18-C identifies its certificate assumptions explicitly. For D18-B they are checked from the rational data supplied here. D18-A has an analytic proof independent of those data. The use of prior outside work as a source of ideas and numbers is described in the [source register](SOURCES.md).

The comparison with current lower bounds concerns the exponential base and the specific targets printed in Table 1. It makes no assertion about the best possible order, the optimal exponential base, or the best numerical value in every dimension. The [model reviews](review/README.md) cover the new argument at the scopes stated in the reports. There is no external peer review or formal proof.
