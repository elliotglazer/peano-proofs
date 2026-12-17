# Sources and precise applications

The article extends the earlier planar paper in Peano Proofs. Its arithmetic and graph deductions rely on proofs in the project. Earlier work also gives context, ideas and candidate rational numbers. The new scalar inequalities are proved in the paper and checked from those numbers.

## Project sources

Use the public tag [public-v1.39.0](https://github.com/elliotglazer/peano-proofs/tree/public-v1.39.0), commit `77ed91a7704ac9d0d551cbe6a543cce3830e9b8b`. All four identifiers below are SHA-256 digests of the source files read for this revision.

| ID | File and location | Use |
| --- | --- | --- |
| P1 | [double.tex](https://github.com/elliotglazer/peano-proofs/blob/public-v1.39.0/releases/v1.28.0/double.tex), through Corollary 17 and the proof at lines 924–959. `ac8b319df99f136882983a63651b7dcb23bd495e44fad0cbc4e9689b593ababc` | Base of the new text, included as [the previous TeX](../../releases/v1.28.0/double.tex). The [old review](https://github.com/elliotglazer/peano-proofs/blob/public-v1.39.0/verification/dimension.md) and [planar inventory](https://github.com/elliotglazer/peano-proofs/blob/public-v1.39.0/verification/double.md) remain at their original revision. |
| P2 | [lattice.tex](https://github.com/elliotglazer/peano-proofs/blob/public-v1.39.0/releases/v1.17.0/lattice.tex), Theorem 1, equations (11)–(12), proof of Theorem 1 and §5. `3669efd8ed5338096f9aa46083c9d17577486adfc773034c848fd72df36540d7` | D18-A, B, C use the upper bound on the periodic infimum by the graph minimum plus $1/(32u)$, in dimension at least five and with $a_1=b=B=1$. The proof specifies the box. [Prior review](https://github.com/elliotglazer/peano-proofs/blob/public-v1.39.0/verification/lattice.md). |
| P3 | [nine.tex](https://github.com/elliotglazer/peano-proofs/blob/public-v1.39.0/releases/v1.28.0/nine.tex#L39-L55), Theorem 1. `0d580e21571c32ae12f2d4d12696508d2a4ad0422ef96a19c942f44ccf58c31d` | The introduction cites its nine-colour graph in $\mathbb Q(\sqrt2)^3$ of order at most $2^{2^{2044}}$. It plays no role in the high-dimensional proof. |
| P4 | [conservation.md](https://github.com/elliotglazer/peano-proofs/blob/public-v1.39.0/verification/conservation.md), AC-1. `434551537b34566ad68279205db3c8269811d0e78a723ec9c0d50f296493bc68` | Arithmetical conservation for the universal closure over integers. The application is to the finite coded graph statement. |

The [Protocol A standard](https://github.com/elliotglazer/protocols/blob/ed51f74964c5fcddeb6ce0c517c1c1c4937b332a/Protocol_A.md) governs the [current release record](../../verification/exponential.md).

## Mathematical sources for the new sections

**D.** James Davies, [*Measurable obstructions for unmeasurable colourings*](https://arxiv.org/html/2610.12301v1), arXiv:2610.12301v1, 8 October 2026. Theorem 1.4 gives the base-two comparison. [Section 8](https://arxiv.org/html/2610.12301v1#S8) supplies the idea of prescribed Bessel zeros and an equilibrium mixture of arcsine laws. The new argument treats agreement, proves the one-sided count, passes to symmetric midpoint quantiles and supplies all estimates it uses. [Section 9](https://arxiv.org/html/2610.12301v1#S9), particularly Lemma 9.2 and the supplement, identifies the input basis. The rational numbers in Table 1 rows 5, 9, 13, 17, 19, 21 and 24 come from this source. Divide the constant and the derivative coefficients by $1+b$ as described in §10.6. The original preprint text and software are not included.

**C.** Carson Crocker, [*Improved density bounds for sets avoiding distance 1 in $\mathbb R^d$, $d=6$ to $23$*](https://doi.org/10.5281/zenodo.23452776), Zenodo record 23452776, 2026, accompanying data for Theorem 1, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The numerical parameters for 6, 8, 10, 12, 14, 15, 16, 18, 20, 22 and 23 have been reformatted. Each hypermetric weight is doubled to use the common half-normalized cut in this paper. No other type of constraint occurs in these selected files. The diagonal is recomputed. The check verifies the resulting scalar function for the present application. Earlier data for 7 and 11 are superseded here by T.

**T.** Toru Tanaka, [*Unconditional measurable unit-distance density and chromatic number bounds in dimensions seven and eleven*](https://isitsolved.com/journal/2612.01255/unconditional-measurable-unit-distance-density-and-chromatic), iis:2612.01255, 11 December 2026, [data repository](https://github.com/truth-mines/unit-distance-density-7d-11d/tree/b39fdf6adcd03b2c96525b4c21dcafe558f2bea7) at `b39fdf6adcd03b2c96525b4c21dcafe558f2bea7`. The [7-dimensional](https://github.com/truth-mines/unit-distance-density-7d-11d/blob/b39fdf6adcd03b2c96525b4c21dcafe558f2bea7/UnitDistanceDensity7D11D/Dim7/CertificateData.lean) and [11-dimensional](https://github.com/truth-mines/unit-distance-density-7d-11d/blob/b39fdf6adcd03b2c96525b4c21dcafe558f2bea7/UnitDistanceDensity7D11D/Dim11/CertificateData.lean) integer data are read with their signs and scale $10^{12}$. We use the rational planar sites in the first two coordinates. The input spherical basis starts in dimension $d$ and ends in dimension 3. The verifier here performs its own reduction. No formal result is imported. [MIT notice](notes/TANAKA-LICENSE.txt).

These attributions concern the revisions read. The comparisons of numerical thresholds are limited to the cited lists. The absence of a published source for any preprint theorem is immaterial to the new argument because all numerical premises are re-established. No claim of priority is made.

## Data and optional extraction

Each record of [coefficients.json](notes/coefficients.json) contains the source code D, C or T, the rational number $B_0$, the basis and coefficients, and the cuts. Each cut is an array of integer weights, a common denominator for the sites, the integer coordinate arrays and a rational coefficient. A vector shorter than the dimension receives trailing zeros. The data suffice for both offline checks.

To repeat the optional extraction, make a disposable copy of this supplement, create `inputs` next to [prepare_data.py](prepare_data.py) in that copy and supply the four source files below. The first two hashes are SHA-256. The last two are Git blob IDs of the unmodified UTF-8 files including their original line endings.

| Local filename | Origin | Digest |
| --- | --- | --- |
| `davies-2610.12301v1.tar.gz` | [arXiv source](https://arxiv.org/src/2610.12301v1), member `section9_derivative_certificates.json` | `2d513cecb684be422bc36891c9d714ae5efc1e5382ffd6a8e62a26fc11e05ece` |
| `crocker-23452776.zip` | [release_davm.zip](https://zenodo.org/records/23452776/files/release_davm.zip?download=1), files under `release_davm/certificates` | `ac9015c2f388eebcbf0d1fdd72c8d382809fdf072abf5a6e4ef7abf6c7224165` |
| `Dim7.lean` | T, Dim7/CertificateData.lean | `a72dc6199b760fb9b9ee79471f5d5a4aa9f6bb62` |
| `Dim11.lean` | T, Dim11/CertificateData.lean | `363014ec2ffdac7ccb0c8a8ac52a92eb475e8c59` |

Run `python -E -B -X utf8 prepare_data.py`. It reads just the named numerical data, compares the output byte for byte with the supplied JSON and prints the zero-frequency slack before the final choice of $B$. The [recorded output](notes/input-record.txt) binds all 20 records to `33eb4c0be7459bb35afc9ca468e7a61f2a7fe88a11bec16fc198f0cf810c349c`. No program from the upstream archives was executed or redistributed.

## Boundary in dimensions three and four

The written [ten-colour](https://itsdavis.com/solved-conjectures/results/three-space-chromatic/ten/) and [fourteen-colour](https://itsdavis.com/solved-conjectures/results/three-space-chromatic/fourteen/) arguments involve additional support, compactness and topological steps. [Uyar's distinction between the density and covering arguments](https://www.aliuyar.dev/math/chromatic-number-r3-at-least-10/) is relevant here. These claims are context only. A useful new input would be a quantitative lower bound for agreement of nine- or thirteen-label periodic grids respectively.
