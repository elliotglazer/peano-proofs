# C1 · ERH continuation manuscript

**Under review · 17 December 2026 UTC** · [PDF, 147 pages](erh.pdf) · [TeX](erh.tex)

This is the first circulated candidate in the continuation of the [16 December working paper](../../../README.md). Both use the [same numerical test](../../../zero-test.md). The claim being assessed is Theorem 1.2. Its scope is the single first-order sentence for all number fields. The analytic interpretation of that sentence is Proposition 5.1.

## How to read this version

1. The statement and calculus in §§1–5 are a direct derivation of the numerical equivalence, with the model argument used for simultaneous choices. This version gives a separate cyclic norm and reciprocity calculation and a fixed-height contour proof in §§6–7.
2. Section 8 uses specified arguments proved in [version 1.23.0, §§4 and 21](../../../../../releases/v1.23.0/schanuel.tex), including the revised finite computation. It retains the finite-place terms through the common choice of the geometric price. This omits a second printing of the long plane calculation in the original working paper. The Schanuel assertion is not a hypothesis.
3. The arithmetic estimate starts on page 83, the independent-digit construction on page 104 and the high positions on page 132. The latter use one speed interval and a projection on one distinguished occurrence. Section 15 compares the two estimates for the identical choice of labels and functionals.
4. The [previous checks](../../../CHECKS.md) remain attached to the previous version. In particular the diagonal computation, extension fields, choice of functionals and constructed witness require checks on the version actually used here. Reviews of each application and its consumers are in progress. The paper records the proposed argument. This checkpoint makes no Protocol A closure claim and carries no independent referee or formal verification claim.

The source uses no external graphics or input files. The build used Tectonic with cached packages and Latin Modern fonts. From this folder run `tectonic -C --keep-logs erh.tex` with a populated cache. Output dates can vary. Neither the PDF build nor the numerical diagnostics serve as proof of the universal assertion.

| File | SHA-256 |
| --- | --- |
| erh.tex | `edd450d96cace8339578b42f31c18e43f3716e39564838fc0d47fec13ab50992` |
| erh.pdf | `386b0da7c7b23a26fef6aa57f3bdc1fbd4a587c7b91a78c97b594f7d39a6bd63` |

This checkpoint and the earlier manuscript are untagged research material. Preserve both for comparison. The [repository release register](../../../../../verification/releases.md) governs the scope of tagged results.
