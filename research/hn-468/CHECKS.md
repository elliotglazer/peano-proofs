# Reproducing the computations

[Statement and review](PROJECT.md) · [Table of inputs](../hn-459/lower/eighty-six/five/edition149/PROJECT.md) · [Working notes](RESEARCH.md)

Use a clean checkout with its original relative paths. Run from the repository root, with Python assertions enabled. The [preceding checks](../hn-86/CHECKS.md) supply the unchanged cell enumeration, profile, endpoint losses and ordinary angular bounds. Run those checks as well to regenerate the inputs for the new argument. The [collection driver](../../scripts/protocol_a.py) already invokes their standard-library implementations.

## Article, degree sums and distance comparison

~~~sh
python -E -B -X utf8 research/hn-468/replay.py
~~~

The [program](replay.py) verifies 148 source and output references, rebuilds the working draft in memory from the [previous source](../../releases/v1.48.0/lower.tex) and [ordered estimates](../hn-459/lower/eighty-six/five/ordered/ordered.tex), and compares the 38 small-degree prices and 138 angular entries against the working draft. The checker then compares the proof bodies with the joint paper. It takes the saved angular data and prices as inputs. All 176 orders are checked. The recurrence uses thresholds for the last positive degree excess and appends vertices of degree five. At each stage it uses the bound for that prefix and allows every previously admissible greater last value. Allowing impossible terminal continuations can only raise this upper bound. The largest value is 228807, with mean bound $9999499523517/2000000000000$ at 467 pairs. Replacing 467 with 468 fails the strict test.

The [interval calculation](../hn-459/lower/eighty-six/five/edition149/cap86.py) regenerates the distance margins for orders 81 to 86. The code compares its results against [cap86.txt](../hn-459/lower/eighty-six/five/edition149/cap86.txt) and checks the [numerical joins](../hn-459/lower/eighty-six/five/edition149/interfaces.txt). The extension to 472 pairs fails the short-diameter comparison at order 86.

## Recomputing the angular bounds

~~~sh
python -E -B -X utf8 research/hn-468/replay.py --angles
~~~

This separate computation is needed to reproduce the proof from the earlier geometry. It passed on CPython 3.12.14 with NumPy 2.3.5. Compare with [the complete report](angles-results.txt). The [ordered calculations](../hn-459/lower/eighty-six/five/ordered/PROJECT.md) use directed angular intervals on the two sides of each rounded angle. The pruning tests use upper bounds for the remaining pairs, then check the exact expression at every surviving choice. The final four-chain checks include 68,141,740 pairs. The costs of the 41,011 stars and the degree recurrence are checked again by [a different calculation](../hn-459/lower/eighty-six/five/ordered/controls.py). The [intermediate 467-pair calculation](../hn-459/lower/eighty-six/five/singlehit/PROJECT.md) is reproduced too. See the [arithmetic bounds](../hn-459/lower/eighty-six/five/ordered/NOTES.md) for the signed integer ranges. Floating-point searches are separate from these inequalities.

## Additional implementations

~~~sh
node research/hn-459/single/review468/verify.js
node research/hn-459/single/reviewcap86/tables.js
node research/hn-459/single/reviewcap86/check.js
~~~

On Node.js 24.24.0 the outputs matched the [angular check](../hn-459/single/review468/verify.txt), [table comparison](../hn-459/single/reviewcap86/tables.txt) and [distance calculation](../hn-459/single/reviewcap86/check.txt) after line-ending normalization. They use no added packages. The 132 triple and quartet entries and 210 distance coefficients agree. The interval implementation visited 26,184 polygons and checked the four groups of 335, 5,993, 9,466 and 683 final pair intervals.

## Printing and version record

The earlier [working source](../hn-459/lower/eighty-six/five/edition149/lower.tex) was printed and checked as a 31-page draft. Its angular argument appears in [§§11–18 of the joint article](../../releases/v1.49.0/double.pdf#page=45). The [combined verification](../hn-87/CHECKS.md) gives the source comparison and printing instructions.

See the [TeX entries](../../verification/public/article-texts.tsv), [raster digests](../../verification/public/page-images.tsv), [external links](../../verification/public/v149-links.tsv), [changes](../../verification/public/v149-changes.tsv) and [distribution hashes](../../verification/public/evidence.json). H468 is the standard-library command. The additional commands above are pinned by their programs, inputs and output files. The [source note](RESEARCH.md) explains the two predecessor paths for review. All checks on finite data require the mathematical reductions in the paper.
