# Six colours in the plane require 86 vertices and 466 unit pairs

[Five-colourings of planar point sets with at most 465 unit pairs](../../releases/v1.48.0/lower.pdf) · [TeX](../../releases/v1.48.0/lower.tex) · [Theorem 1, page 1](../../releases/v1.48.0/lower.pdf#page=1)

Let $n_6$ be the smallest cardinality of a finite planar point set that requires at least six colours at unit distance. The theorem and the [construction](../../releases/v1.47.0/double.pdf#page=2) give
$$86\le n_6<2^{2^{2^{42}}}.$$
Every such set also determines at least 466 unordered pairs at distance one. The order bound applies to every unit-distance subgraph. The pair count includes all unit distances among its vertices, even if some are omitted from the graph.

The proof treats the unit-pair count first. Four exceptional pairs in a periodic four-colouring have a restricted configuration. Counting their possible equilateral completions and the directions of adjacent segments gives a mean strictly below five when there are at most 465 unit pairs. The restriction on four exceptional pairs gives the reverse inequality. A crossing estimate and a distance inequality then exclude orders through 85.

## Proof and evidence

* [Claims, hypotheses and applications](PROJECT.md) and the [detailed inventory](../hn-459/lower/eighty-six/five/clean/INVENTORY.md) identify the sources, including the two versions of the crossing inequality.
* [Checks and commands](CHECKS.md) give the exact calculations. The [driver](replay.py) uses Python with the standard library.
* [Mathematical working notes](RESEARCH.md) include the earlier order argument, corrections, and the [independent reading of the complete article](../hn-459/single/review466full/REVIEW.md).
* The [upper-bound paper and earlier estimates](../hn-459/README.md) include the planar generator and higher-dimensional results.

The public edition is 1.48.0. The project tag is `hn-bounds-v1.3.0`. The [change table](../../verification/public/v148-changes.tsv) records the differences from 1.47.0. Earlier papers and tags remain available. The argument is an ordinary mathematical proof with exact finite computations.
