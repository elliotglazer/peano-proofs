# Review of the combined lower manuscript

Reviewed article SHA-256, with LF line endings, is d699d82cb590419c2ebc2a5848df559163ae68a19a7d9bdac3c525162fcde773.

## Checks on the combined argument

The [assembly](assemble.py) checks both manuscript hashes and the angular table before combining the arguments. A fresh reconstruction gave 2,136 lines, 42 distinct labels and 10 bibliography entries. The corrected angle intervals and the discussion of the two signs in the earlier public source remain in the text. The count of active edges requires the four-edge hypothesis in both the single-ray lemma's application and the end-conflict estimate. An individual completion can be charged once per opposite base. The bound on the union first fixes the apex and uses the smaller of its two estimates. The two signed inclinations are averaged within each base before summing over apices. The maximum over competing chains uses a lower bound for the chosen chain alone. These operations do not require the events at opposite ends to be disjoint.

The old angular maxima remain valid as bounds for the new subset expressions because a maximum dominates a mean, with the multiplier $(r-1)/(2(k-1))$. Bounding a subset by its smaller subsets requires the single-ray multiplicity $\binom{r-1}{s-1}$ and the pair multiplicity $\binom{r-2}{s-2}$. The resulting coefficients agree. We checked both interpolation and the monotonic comparison at $k=5$ with the weaker $k=6$ estimate.

The prefix recurrence starts from the empty list with the greatest allowed last degree excess. The zero case allows trailing degree-five vertices. The alternative calculation uses positive prefixes, then allows these trailing vertices. All vertex prices used are nonnegative. The final score comparison is strict. The number of vertices in the maximizing list is not part of the conclusion.

The exact distance calculation checks both continuations at radius two and the exceptional unit row, separately from the ordinary limit at one. It retains the two-variable weights and the complementary-pair symmetry. The affine distance coefficient is positive for orders 81 to 86. The upper bound on unit pairs and the minimum order of six-colour obstructions use separate minimal counterexamples. In particular the minimum degree of six applies to the exception to the upper bound. The colouring proof uses a minimum degree of five.

The arc drawing and both precise crossing references are given in [the original source inventory](../clean/INVENTORY.md). The journal inequality is stated for all simple graphs in its displayed Theorem 4(a). The numerical argument only needs the [conference paper, Theorem 6(a)](https://drops.dagstuhl.de/storage/00lipics/lipics-vol320-gd2024/LIPIcs.GD.2024.29/LIPIcs.GD.2024.29.pdf), applied before taking expectations. A sample can contain isolated vertices.

## Replays and limits

The new verification commands in [the reproduction guide](PROJECT.md) passed with Python 3.12.16 and NumPy 2.3.5. Replaying the three ordered calculations and the 86-point distance calculation gave their stored outputs verbatim. The [interface check](interfaces.py) reads all 132 displayed angular bounds, the six five-chain bounds and 38 degree entries from the article and compares them with the arithmetic records. It reconstructs the slope and margins from fractions independently of the distance program. Its [negative tests](interfaces.txt) prevent extrapolating the score and the short-distance inequality past their verified ranges.

The older cell enumeration, profiles and ordinary angular certificates are unchanged. Their retained regeneration and independent checks are itemized in the [earlier review](../clean/REVIEW.md). The new commands use these frozen data. The same implementation choices are not independent evidence on those earlier steps. A separate mathematical review and numerical replay of the combined argument gave the same table entries and terminal interval counts. The corresponding review files are kept separately from this author record.

The argument is a conventional paper proof with computer-assisted finite estimates. There is no proof-assistant certificate or claim that the actual minimum is 86.
