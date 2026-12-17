# Rational abc · Verification inventory

**R29, v1.25.0, 17 December 2026.** [Article](../../releases/v1.25.0/abc.pdf) · [TeX](../../releases/v1.25.0/abc.tex) · [Project agreement](PROJECT.md) · [Research handoff](RESEARCH.md) · [Findings](FINDINGS.md) · [Final check](checks/final.md)

This is **Protocol_A tracked author verification** under [edition 2 with the research handoff amendment](https://github.com/elliotglazer/protocols/blob/ed51f74964c5fcddeb6ce0c517c1c1c4937b332a/Protocol_A.md). The conclusion is a paper proof of one uniform number sentence in first-order PA. The scope includes the two corollaries, a primitive recursive search for the optimum at every positive rational loss and closed height bounds. The three-level constant in the alternate source, real parameters in the first-order language, number-field variants, and any exclusion of all solutions in the Fermat height range lie outside this scope. See the manuscript for every hypothesis. The checks are mathematical author checks by model contributors, including an additional full read by a contributor who did not write the two halves of the paper. There is no claim of external peer review, a formal derivation or freedom from error.

## Proof and application ledger

These records form one linked inventory. The detailed checks concern the indicated assemblies and locations. The [first](drafts/assembled-01/abc.tex) and [second](drafts/assembled-02/abc.tex) assemblies remain available, with the changes listed in [the findings](FINDINGS.md). WT-01–14 retain the first reading with appended implementation checks. ABC-U01–06 retain the additional first-assembly assessment, including the requests for changes. The obstruction review WT-R01–10 reconciles the two versions. ABC-01–13 and AR-01–20 use the corrected argument. The rows below give the dependency order. The two parts of the proof meet at Theorem 4.1.

| Claims and consumers | Article proof | Checks |
| --- | --- | --- |
| Integer quantifiers, primitive recursive notation, parameter ranges, arithmetic tables and transfer. Used throughout and in §13. | [Introduction and §1](modules/front.tex), [§2](modules/arithmetic.tex) | [ABC-01](checks/abc-author.md), [AR-01–02](checks/reader02.md), [WT-P](checks/wt-pa.md) |
| Integral Witt operations, degree, energy and invariant jets. Used by §§5–6 and 10–12. | [§3](modules/witt.tex) | [WT-01–02](checks/wt-author.md), [ABC-U01](checks/review-upstream.md), AR-03 |
| One pair of targets and exact scale hypotheses. The forbidden data of §12. | [§4](modules/obs.tex) | [ABC-01, ABC-12–13](checks/abc-author.md), [WT-R10](checks/wt-obstruction.md) |
| Simultaneous degree extension, packet coordinates and decoder. Used by §§6 and 8. | [§5](modules/polar.tex) | ABC-02–04, WT-R01–02, AR-04–06 |
| Rational packet changes, congruences, common length and two distinct rank error estimates. Used by §8. | [§6](modules/transport.tex) | ABC-05–06, WT-R03–04, AR-07–09 |
| Price laws at fixed rational arrays and bounded prime-field formats. Input from the intermediate Peano proof at all required charges. Used by §8. | [§7](modules/tensor.tex) | [ABC-I01–02](checks/inputs.md), ABC-07–09, WT-R05–07, AR-02, AR-10–11 |
| Low price of a distinguished position, two independent cuts of one residue tensor, recovery and contradiction. Completes Theorem 4.1 given its scales. | [§8](modules/test.tex) | ABC-10–12, WT-R08–10, AR-12–14 |
| Deferred estimates for the same lengths, apertures, heights, errors and geometry. Discharge the scale conditions of §§4–8. | [§9](modules/thresholds.tex) | ABC-12, WT-R04, WT-R08, AR-09, AR-14 |
| Weighted homogeneous vanishing, contact after differentiation, qualitative membership, effective degree and multiplier bounds. Used by §11. | [§10](modules/vanishing.tex) | WT-03–08, ABC-U02–04, [original compression review](checks/compression.md), AR-15–17 |
| Short homogeneous rows, target equations, representative correction and weighted jet bounds. Used by §12. | [§11](modules/gluing.tex) | WT-09–11 and appended recheck, ABC-U05, ABC-13, AR-18–19 |
| Negative minimum of log norms, auxiliary primes, correct signs and high congruence, one polynomial witness for all simulations. Supplies §4 at each putative exception. | [§12](modules/application.tex) | WT-12–14, ABC-U06, ABC-13, AR-19–20 |
| Countermodel contradiction, exact optimal constants, rational losses and closed Fermat height estimate. | [§13](modules/end.tex) | ABC-13, AR-01, [final review](checks/final.md) |
| Earlier proofs, scope of each use, numerical source comparisons and uncited elementary inferences. | [Bibliography](modules/bibliog.tex), proofs above | [ABC-I01–06](checks/inputs.md), [WT source comparison](notes/wt-alpoge.md), [alternate criterion](notes/alpoge-criterion.md) |
| Arithmetic examples, failed variants, import inventory and build. None supplies an essential inference. | Algorithms in §§2–13 | [ABC-C01–03](checks/diagnostics.md) |

## Version anchors

The complete article of the first assembly has SHA-256 `0d0ad414b13e555a3e5210a1dddb6f8a849648580e016fee42f76dbfbf2ed4c2`. The release article has SHA-256 `7b2fff0ef3c37731635c62eda8ab6ea8688be4722cc173e1d957c81d7e186bd0`. The 50-page PDF used in the review has SHA-256 `afaea2500ae4b1de4a2be8878da5406d4056c9b74cc5d84deb212f21de504ade`. See [first component hashes](drafts/assembled-01/SHA256SUMS), [second component hashes](drafts/assembled-02/SHA256SUMS) and [provenance of earlier files](RESEARCH.md#files-and-provenance).

| Retained record | SHA-256 |
| --- | --- |
| [First compression check](checks/compression.md) | `09e1d103b74c47a64a40d9d6eb4d43908f14bfddc75243062fb431da42261f36` |
| [Arithmetic construction, WT-01–14 with the implementation check](checks/wt-author.md) | `95d7c64acd7a90a04e2ffec0b04f82f1b5d06f3e82037db11c3e85fd326ea5c8` |
| [Additional construction read, ABC-U01–06](checks/review-upstream.md) | `b93c33f86ea3436fe8ec0c4a53e1efbf62569b183aeb1911626bf7d85d0d3e4b` |
| [Obstruction, ABC-01–13](checks/abc-author.md) | `97446b7d9f9170fd6979af0a56790a04b90989d75de3e463444ebe11ba68bd94` |
| [Additional obstruction read, WT-R01–10](checks/wt-obstruction.md) | `709d2683b9c315470548e4912f5ee36cfd5eda9f86e0a708d96516c6aa254aac` |
| [Third reading of the full argument, AR-01–20](checks/reader02.md) | `64bfe498ba312a6b1d2d0043dc7ebc4356800fde3c427b16265f84178836ece2` |
| [Sources, ABC-I01–06](checks/inputs.md) | `4a36a3bc4e1a17bcfdbca18109078d4e7472dfa73f912131797edee13799599c` |
| [Diagnostics, ABC-C01–03](checks/diagnostics.md) | `277948365909c48833d12bd7ac340a0f785c08809840e41a72f88a30ac4facef` |
| [Nonstandard parameters and fixed-price error budget, WT-P01–07](checks/wt-pa.md) | `817fa8daad7975d1d32f2f56dfc68750922081784d615619d943b9578dc72553` |

The [parameter check](checks/wt-pa.md) also gives an explicit bound \((4m+40)\eta\) on the total error in the last contradiction. Its choice depends on \(m=m_*\), hence on the earlier data, and is independent of the certificate prime. The [last assembly check](checks/final.md) identifies the exact sources read and the scope of the release conclusion.
