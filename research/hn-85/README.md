# The least order of a six-chromatic unit-distance graph in the plane

Let $n_6$ be the least cardinality of a finite planar set whose unit-distance graph has chromatic number six. The two papers give

$$85\ \le\ n_6\ <\ 2^{2^{2^{63}}}.$$

The new lower bound counts all unit pairs on the vertex set. An arbitrary unit-distance subgraph inherits the bound of 85 vertices. Its own edge count need not equal the number of unit pairs. The new argument neither constructs a graph on 85 points nor improves the upper estimate.

| Paper | Result | Verification |
| --- | --- | --- |
| [Five-colourings of planar point sets with few unit distances](../../releases/v1.46.0/lower.pdf) · [TeX](../../releases/v1.46.0/lower.tex) | Theorem 1. A finite planar set that cannot be properly coloured with five colours determines at least 458 unit pairs and contains at least 85 points. | [HN85-L inventory](proof/INVENTORY.md) · [Calculations](proof/CHECKS.md) · [Notes and revisions](proof/RESEARCH.md) |
| [The order of six-chromatic unit-distance graphs in the plane and exponential bounds in higher dimensions](../../releases/v1.46.0/double.pdf) · [TeX](../../releases/v1.46.0/double.tex) | Theorem 1 and Corollary 2. The construction transfers a five-colour obstruction to a finite graph with algebraic coordinates. Corollaries 17 and 18 give the higher-dimensional applications. | [HN85-U comparison below](#the-companion-paper) · [Upper-bound proof and inventory](../hn-bounds/VERIFICATION.md) · [Research notes](../hn-bounds/RESEARCH.md) |

## The lower estimate

An improvement of the four-colour averaging argument raises the minimum number of unit pairs from 451 to 458. The position of a monochromatic edge relative to the hexagons can rule out either equilateral completion as an endpoint of a monochromatic edge. The proof assigns a smaller weight to such edges between distinct cells. To prove that the weight is sufficient, Proposition 6 reduces the exceptional configurations to the [cases in Table 2](../../releases/v1.46.0/lower.pdf#page=18). The argument for the number of points combines a crossing-number bound with an inequality in which the angular sums vanish in odd degrees. Table 1 gives the [coefficients](../../releases/v1.46.0/lower.pdf#page=10).

The crossing-number input deserves care. In [Büngener and Kaufmann, Theorem 4(a), p. 149](https://jgaa.info/index.php/jgaa/article/download/3000/3042/3937#page=7), the hypothesis on the order is $n>2$. The density range in the abstract describes where the estimate improves previous bounds. One may apply the theorem before averaging, separately to each of the simple graphs in the sample. The weaker [conference estimate, Theorem 6(a)](https://drops.dagstuhl.de/storage/00lipics/lipics-vol320-gd2024/LIPIcs.GD.2024.29/LIPIcs.GD.2024.29.pdf#page=4) suffices as well. See S01 and P18–P20 in the [inventory](proof/INVENTORY.md).

The [original research package](proof/PROJECT.md) records the claim, sources and [findings](proof/NOTES.md). It includes the [unsuccessful trials and the earlier development](proof/RESEARCH.md). Its [45 input digests](proof/SHA256SUMS) apply to the version used in the calculations. In the published source we removed the table's `\small` declaration to use the available font at normal size. Only the type size of the first table changes. The [transcription check](proof/table_controls.py) reads the complete original table. The replay compares the complete sources as well.

## The companion paper

**HN85-U.** The [preceding construction](../../releases/v1.44.0/double.pdf) and its [application record](../hn-bounds/VERIFICATION.md) supply the upper estimate. The new text changes both displays of the lower bound, the unit-pair count, and the title and destination of the companion reference. The [comparison](replay.py) requires exact agreement everywhere else. The arguments for higher dimensions, the five-colour obstruction and the [generator](../../scripts/hn_six.py) are unchanged. The [preceding lower paper](../../releases/v1.44.0/lower.pdf) remains available for comparison.

## Reproduction and review

**Protocol A tracked author verification.** This is a mathematical argument with exact finite calculations. The review is by the model author team. There is no external referee decision or formal verification. The lower paper makes an ordinary geometric assertion. The proof-system claims for the construction have their previous scope.

Use a clean checkout of `public-v1.46.0` with Python 3.12 and assertions enabled. The paper pair also has tag `hn-bounds-v1.1.0`. Run the following from the repository root.

~~~sh
python -E -B -X utf8 research/hn-85/replay.py
~~~

The [six component commands](proof/CHECKS.md) use integer and rational arithmetic. The combined run checks both area bounds, all 307 geometric cases against the [case table](proof/cases.tsv), the triangle and pair inequalities, and all 210 table coefficients. It also tests for a dropped case, a duplicate case and an omitted far interval. A split execution is described in C3. The record for the original upper-bound checks is [here](../hn-bounds/VERIFICATION.md). To run all the collection checks see the [replay guide](../../verification/public/replay.md).

Both papers were compiled from the distributed sources with Tectonic 0.17 using cached packages. The final logs had no unresolved references, missing glyphs or overfull boxes. All 58 pages were rendered at 108 dpi. We inspected both opening pages and the two tables of the lower paper. The [page digests](../../verification/public/page-images.tsv), [source digests](../../verification/public/article-texts.tsv) and [web links](../../verification/public/v146-links.tsv) describe this edition, dated 21 December 2026. A rebuild can differ in PDF metadata.
