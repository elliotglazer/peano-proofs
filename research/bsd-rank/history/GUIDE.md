# Historical record of the BSD rank comparison

These seven records describe the work on the drafts dated **20 December 2026**. They preserve the judgments, objections and open questions at that stage. Words such as “current,” “open” and “corrected” refer to the version under discussion. For the final disposition of a claim, consult the release assessment separately.

## How to follow a claim

Begin with the [claim inventory](VERIFICATION.md) and its [table for the PA argument](VERIFICATION.md#L335-L366). It records which inputs each deduction requires. The [review](REVIEW.md) distinguishes mathematical checks from computations and describes the limits of the work. The [findings](FINDINGS.md) give 67 objections, examples and corrections. The [version table](VERSIONS.md) identifies the stages to which they apply.

The [working record](RESEARCH.md) leads to the mathematical notes, including the [index of all 30 teams](RESEARCH.md#L121-L154). The [source register](SOURCES.md) gives the consulted revisions, locations and uses of other papers. The [computational record](CHECKS.md) contains 56 numbered sections. A finite example may refute a proposed inference even when a successful numerical test cannot prove its general replacement.

## Fourteen stages of the PA comparison

EQ denotes the manuscript on rank equality. The [original sequence of drafts](VERSIONS.md#L39-L52) fixes the meaning of the stage numbers below. U is the upper comparison from a witnessed coefficient. W uses the least successful index and its earlier failures to obtain independent points.

| EQ draft | Main issue recorded at that stage | Historical check |
| --- | --- | --- |
| 1 | Joining the two comparisons to growth and the height calculation | [C21](CHECKS.md#c21) |
| 2 | [Choosing a maximal-rank prefix at a tie](FINDINGS.md#f34) | [C23](CHECKS.md#c23) |
| 3 | [Two placements, the mixed moment and the order of recovery](FINDINGS.md#f38) | [C27](CHECKS.md#c27) |
| 4 | [The initial grids and the second coefficient](FINDINGS.md#f41) | [C30](CHECKS.md#c30) |
| 5 | [Color fractions, graph indices and projected lengths](FINDINGS.md#f44) | [C33](CHECKS.md#c33) |
| 6 | [Which section estimates survive a rank limit](FINDINGS.md#f46) | [C35](CHECKS.md#c35) |
| 7 | [The receiving family and the order of the meshes](FINDINGS.md#f50) | [C39](CHECKS.md#c39) |
| 8 | [Keeping an actual decision at a prime](FINDINGS.md#f54) | [C43](CHECKS.md#c43) |
| 9 | [Two signed kernels on the same pair of lines](FINDINGS.md#f57) | [C46](CHECKS.md#c46) |
| 10 | [Two lower estimates at distinct arguments](FINDINGS.md#f59) | [C48](CHECKS.md#c48) |
| 11 | [Choosing a cover before repeating columns](FINDINGS.md#f61) | [C50](CHECKS.md#c50) |
| 12 | [The one-sided comparison and the two interpretations](FINDINGS.md#f63) | [C52](CHECKS.md#c52) |
| 13 | [Rational point labels and normalization after partition](FINDINGS.md#f66) | [C55](CHECKS.md#c55) |
| 14 | [The degree carried by a disappearing line](FINDINGS.md#f67) | [C56](CHECKS.md#c56) |

Three earlier issues matter when reading later claims. [F1](FINDINGS.md#f1) explains why finding a coefficient at one precision does not determine the least index. [F24](FINDINGS.md#f24) gives a height comparison that needed a common change of scale. [F27](FINDINGS.md#f27) distinguishes individual Taylor bounds from a bound for their sum. The modularity record separately tracks [the calculation at conductor 243](FINDINGS.md#f30), [quadratic projections](FINDINGS.md#f60) and [the twist coefficient at three](FINDINGS.md#f64).

## Scope and editing

- The historical record includes earlier work on special families and restricted induction where the original inventory discussed it. Its presence here does not extend the scope of the PA result. The [review limitations](REVIEW.md#L125-L135) and [dependencies of the two comparisons](VERIFICATION.md#L238-L240) are retained.
- The available originals are the seven records listed in [SHA256.tsv](SHA256.tsv). Some earlier materials survive only by description. For example, [F3](FINDINGS.md#f3) records a discarded exploratory script, and [F4](FINDINGS.md#f4) documents an earlier computation through its review. No missing draft, script or result has been reconstructed.
- Links to included research notes, other records and the published manuscripts use their repository locations. A literal filename, stage identifier or page locator preserves an older citation when the target is absent or version-specific. In particular a page number in a historical correction does not assert that the release has the same pagination. Public scholarly references and source revisions are retained.
- The computational record replaces 53 command blocks with tables naming procedures and inputs in their original order. The tables contain no executable commands. Descriptions of finite tests, reported outcomes, failed checks, limitations and mathematical error estimates remain. The programs, logs and auxiliary files are outside this collection. These checks were not rerun when preparing the historical copies.
- The copies preserve the original line counts and the positions of all findings and numbered check headings. Each procedure table adds two header lines and removes two fence lines. Within a table the filenames occur one line later than the former commands. The text comparison retained every expression identified by the original mathematical delimiters. SHA-256 digests use UTF-8 with line endings normalized to LF. The guide is new editorial material. The other seven rows show both original and edited digests.
