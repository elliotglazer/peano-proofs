# Research on the order bounds

[Article](../../releases/v1.49.0/double.pdf) · [Scope](PROJECT.md) · [Computations](CHECKS.md)

This handoff accompanies `public-v1.49.0` and `hn-bounds-v1.4.0`. The main text combines the construction with two independent estimates for the number of unit pairs. The [assembly](assemble.py) gives the exact source ranges and connecting arguments.

## Construction and colouring

* For the upper bound, see the [rotation and counting notes](../hn-459/RESEARCH.md), [derivative argument](../hn-exponential/RESEARCH.md) and [source history](../../verification/public/rotations.md). The work includes the use of a common number field, the cost of the rational directions and the earlier approaches to estimating zeros. The high-dimensional argument has its own [review record](../hn-exponential/review/README.md).
* For the lower bound, the [earlier work](../hn-86/RESEARCH.md) reached 466 pairs and 86 vertices. The [one-ray calculation](../hn-459/lower/eighty-six/five/singlehit/NOTES.md) and [ordered estimates](../hn-459/lower/eighty-six/five/ordered/NOTES.md) raise the first threshold to 468. The [intermediate proof](../hn-468/RESEARCH.md) still allowed 468 to 472 pairs on 86 vertices. These arguments count all unit pairs on the set. They use neither a coordinate restriction nor the finite generator.

## From 472 to 467

The [first improvement](../hn-459/lower/eighty-six/five/after466/limit470/PROJECT.md) combined a Euclidean embedding with a circular one. Its [review](../hn-459/single/reviewline/REVIEW.md) checked the bound of 470 at order 86. The [next calculation](../hn-459/lower/eighty-six/five/after466/limit469/NOTES.md) altered the selection of arcs so that a matching of crossings disappears. The [crossing review](../hn-459/single/review469/REVIEW.md) and [review of the combined estimate](../hn-459/single/review469full/REVIEW.md) cover the resulting bound of 469. Both are intermediate estimates.

The [three-point notes](../hn-459/lower/eighty-six/five/after466/eightyseven/ready/NOTES.md) explain the loss incurred by looking only at a unit edge and the distances from its endpoints to a third point. The replacement squares a vector sum at each vertex. Expanding keeps contributions from triangles with no unit side. The coefficients depend on the side lengths, with a separate value for an actual unit edge. For a pair with two common neighbours the complementary diagonal of its unit rhombus provides a second term. These terms need only have nonnegative sum. Together these changes give 467 using ordinary independent arc sampling. No crossing improvement by a matching is used.

## Corrections and versions

**HN87.F1.** [Review of the first computation](../hn-459/single/review87/REVIEW.md) found that the argument had exchanged the two radius factors when bounding a derivative of $(rs)^k$ for $k\ge2$. Since $\partial_r(rs)^k=ks(rs)^{k-1}$ the product is $y a_r e_s+x e_r a_s$. For $k=1$ the derivative is taken directly on $L$ and the old expression is appropriate. The [mathematical estimate](../../releases/v1.49.0/double.pdf#page=68) and [array calculation](../hn-459/lower/eighty-six/five/after466/eightyseven/ready/verify87.py) both use the correction. The rational witness is unchanged. See the [author's checks](../hn-459/lower/eighty-six/five/after466/eightyseven/ready/REVIEW.md), the [other integer estimates](../hn-459/lower/eighty-six/five/after466/eightyseven/integer.md) and [fresh results](CHECKS.md).

The [differences](earlier.json) and [reader](earlier.py) recover the first draft, verifier and output in memory, including the incorrect expression. For example, `python -E -B -X utf8 research/hn-87/earlier.py --show verify87.py` prints the earlier source for comparison. None of these old files proves the bound. Separate readings by team members are recorded as such.

**HN87.F2.** The two lower-bound drafts had been prepared as companion texts. Only one paper is released. The [working colouring source](../hn-459/lower/eighty-six/five/edition149/lower.tex) supplies §§11–18. In §§19–22 the [working distance source](../hn-459/lower/eighty-six/five/after466/eightyseven/ready/order87.tex) supplies the stronger inequality. Section numbers and intermediate conclusions in the research records apply to the drafts named there. The former draft's 472-pair comparison is retained for its development and tests.

Seven research files cited the provisional companion path. The [citation table](citations.tsv) gives the reviewed and distributed digests. [The reversible edits](readings.py) point those citations at the corresponding working source. The original digest lists remain unchanged and [the checker](replay.py) reverses the edits before checking those lists. The [integer verification note](../hn-459/lower/eighty-six/five/after466/eightyseven/integer.md) has relative links to the combined paper and the archived programs. No mathematical input from the listed manifests is missing. No transcripts, personal information or non-research files are included.

## Further questions

The proof gives no example on 87 points. To exclude this order by the same method one needs estimates for sets with at least 468 unit pairs or an improvement in the colouring theorem. The adjacent tests described in [the check record](CHECKS.md) explain where the current inequalities stop. On the construction side, the cost of large denominators in the finite graph is still an obstacle to single-exponential dependence on the precision parameter.
