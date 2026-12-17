# R39 · Logarithmic inverse estimates

This is the scoped source and verification package for the symmetric square and support-cube inverse estimates. It accompanies the preceding constructions in R38. The [author record](RESEARCH.md) identifies the formulas checked, the hypotheses and the mathematical reasons they apply. [Development notes](notes/route.md) record alternative arguments and failure modes. [Checks](TESTS.md) give exact finite diagnostics and commands. [SHA256SUMS](SHA256SUMS) binds the original drafts, active modules, records and replays. Local standalone typesetting files and caches are excluded.

The square is the fully symmetric two-address model. Every nonempty support of size at most two has one fair bit. A move changes all interior bits of a nonempty set from zero to one with a common exterior. At degree \(m\) the phase correlation is the supremum of the modulus against exponentials of real multilinear polynomials of degree at most \(m\) in the independent bits. The support-cube version has exactly one such bit on each support of size at most \(d\). For \(d>2\), position symmetry in a tensor with repeated indices can still leave several independent bits on a smaller support. The final two modules below use the support cube, so further claims about physical tensors need a separate argument.

## Reading order

| Article order | Contents | Source |
|---|---|---|
| 1 | Joint sample of endpoint products and restricted Walsh masses from `pc:measurement` | [measurement.tex](measurement.tex) |
| 2 | Counting low sampled ranks, two list decoders | [coding.tex](coding.tex) |
| 3 | Explicit absolute constants for the symmetric-square threshold | [logarithm.tex](logarithm.tex) |
| 4 | Prediction from anchors and projection on the full cube | [predict.tex](predict.tex) |
| 5 | Arbitrary negative averages, arbitrary fixed divisor and centered counts | [lossless.tex](lossless.tex) |
| 6 | Higher-degree prediction on the support cube | [support/predict.tex](support/predict.tex) |
| 7 | Higher-degree inverse estimate and numerical bounds | [support/lossless.tex](support/lossless.tex) |

The complete input order for local typesetting is `prl:scales`, `pal:sign`, `pc:measurement`, `pt:lists`, `pt:phase`, the first three modules, `pt:dictionarysection`, the next two modules, `sp:section`, `pc:lower` and the last two modules. The earlier article is referenced as `R38`. The [frozen input list](notes/frozen-inputs.sha256) uses project-relative paths from this directory. The inherited input checksums record the development tree. Publication may supply the same proof sources through an assembled article or a separate release tree.

## Scope

At fixed error, the forced test degree has order \(n^2/\log_2 n\) in the square. On the support cube its order is \(n^d/(\log_2 n)^{1/(d-1)}\) for fixed \(d\). The ranges for the one-sided count and law assertions are given separately in `ps:extended` and `psd:order`. The lower constructions also meet the stronger two-sided comparisons there. No claim of a best constant at a fixed degree, a sharp endpoint error tolerance or uniformity of the constants as the error goes to zero is used. The explicit small-error proof via binary rank and the general proof via prediction are distinct. A third project on the dependence on the error is outside this snapshot.

The proof is a paper argument in numerical arithmetic. All finite tests are diagnostic. This package changes no repository visibility and makes no publication claim.
