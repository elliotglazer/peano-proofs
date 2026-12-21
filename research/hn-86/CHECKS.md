# Reproducing the planar lower bounds

[Manuscript](../../releases/v1.48.0/lower.pdf) · [Inventory](../hn-459/lower/eighty-six/five/clean/INVENTORY.md) · [Editorial comparison](article.py) · [Review](PROJECT.md)

## Calculations for the theorem

Use CPython 3.11 or later, with assertions, at the root of a clean checkout. The three commands need only the standard library.

~~~sh
python -E -B -X utf8 research/hn-85/replay.py
python -E -B -X utf8 research/hn-459/replay.py
python -E -B -X utf8 research/hn-86/replay.py
~~~

The [collection driver](../../scripts/protocol_a.py) runs these commands. H85, H459 and H86 in the [evidence file](../../verification/public/evidence.json) give the arguments, outputs, exit codes and SHA-256 values. Its file table covers the inputs. The [preceding instructions](../hn-459/CHECKS.md) describe the first two programs, including the distance calculation.

The [HN86 driver](replay.py) checks 233 digest entries including overlaps. It reproduces both the earlier order manuscript and the [combined text](../hn-459/lower/eighty-six/five/clean/combination/lower.tex) in memory and checks the editorial changes. It replays the [geometric exclusion](../hn-459/lower/eighty-six/five/active/audit.py) for two or more marked edges, rejects an inconsistent path, and runs the [matching test](../hn-459/lower/eighty-six/five/clean/matching.py) and [all markings](../hn-459/lower/eighty-six/five/clean/combination/allcentres.py). The last calculation covers 42 graphs, 307 markings, 112,901 placements and 26,890 boxes. The driver sums the [independent table](../hn-459/single/review466full/check.txt), verifies 228,572 assignments and 211,512 boxes and rejects a duplicate. It also checks the [rational comparisons](../hn-459/lower/eighty-six/five/clean/combination/limits.py).

The two Python modules use unbounded integers and rational numbers. The tabulated values are comparison targets.

1. [Base probabilities and profile](integer.py). The alternating series and Machin formula bound the probabilities. Each of 2,048 intervals for $\tan(\theta/2)$ and 64 subdivisions in $\delta/h$ gives inner and outer bounds for the vertical slice by rounding in opposite directions. The degree-14 and degree-15 polynomials on the first octant and symmetry give the direction intervals. The program checks the two discounts and all 21,600 entries of the [profile](../hn-459/lower/eighty-six/five/bands/profile.dat).
2. [Endpoint discounts](pairs.py). Each interval in the base calculation retains an inner region for the ray and an outer region for each possible completion. Subtracting their intersection with the ray region bounds the usable area below. The program tests the cap $0.345$ and all 64,800 entries of the [three columns](../hn-459/lower/eighty-six/five/clean/endpoint.dat), reversing the angle and exchanging the labels on reflection.
3. [Angular maxima](../hn-459/lower/eighty-six/five/clean/maxima.txt). The program checks the piecewise affine majorants at both endpoints of each subinterval. With one angle fixed at zero, three directions determine a partial sum for four chains. Each pair of terms involving the fourth direction is bounded by its joint maximum, with the remaining term bounded separately. A case is omitted only if none of its completions can increase the current maximum. Otherwise the program tests every fourth direction. All 707 signed maxima must agree.
4. [Degree calculation](../hn-459/lower/eighty-six/five/clean/degrees.txt). Interpolation uses the reciprocal of the number of chains minus one, with zero as the final endpoint. Binomial multiplicities count each pair of chains equally. The program tests 41,011 lists of total degree 5 through 42. For higher degrees the bound is $537d$ in the displayed units. For each of 176 orders the recurrence keeps the prefix length, the sum in excess of degree five and the least permitted last excess. The unassigned tail can be filled with fives. The maximum is 250786 at order 98. This gives $4998765595683/10^{12}<5$ at 465 pairs. The same final estimate fails at 466.

## Further reproductions

The [author's array calculation](../hn-459/lower/eighty-six/five/clean/REVIEW.md) and [independent geometric and angular checks](../hn-459/single/review86/REVIEW.md) include commands, versions and findings. From the project root the following detached calculations use Node.js with ES2020 support. They are separate from the standard-library driver.

~~~sh
node research/hn-459/single/review466/verify.js research/hn-459/lower/eighty-six/five/bands/profile.dat research/hn-459/lower/eighty-six/five/clean/endpoint.dat research/hn-459/lower/eighty-six/five/clean/maxima.txt research/hn-459/lower/eighty-six/five/clean/degrees.txt
node research/hn-459/single/review466full/check.js
~~~

Compare with [verify.txt](../hn-459/single/review466/verify.txt) and [check.txt](../hn-459/single/review466full/check.txt). The independent degree recurrence keeps the actual degree sum, including the final run of fives. Its optimum agrees.

## Article

Compile [lower.tex](../../releases/v1.48.0/lower.tex) in a separate directory with `tectonic --untrusted --only-cached --keep-logs lower.tex` and a populated TeX cache. The edition used Tectonic 0.17 and Latin Modern Math. All 27 pages rendered at 108 dpi. The abstract, the unit-pair computation and the last distance calculation were inspected visually. Timestamps can change the PDF digest on a new build.

The [text](../../verification/public/article-texts.tsv), [page](../../verification/public/page-images.tsv), [web address](../../verification/public/v148-links.tsv) and [change](../../verification/public/v148-changes.tsv) tables identify the published files. The PDF has 76 internal and eight web annotations.

## Context for the fibre obstruction

Three auxiliary calculations support the [historical working notes](../hn-459/single/CONTINUATION.md). Each command below uses Node.js without additional packages. On Node.js 24.24.0 the output of each command, using LF line endings, agreed byte for byte with the corresponding text file. These calculations are independent of the article.

~~~sh
node research/hn-459/single/binary.js
node research/hn-459/single/congruences.js
node research/hn-459/single/unrestricted.js
~~~

The [binary sums](../hn-459/single/binary.txt) have maximum absolute value 15. The [quartic tests](../hn-459/single/congruences.txt) include 13,104 modulus choices. The [rigidity calculation](../hn-459/single/unrestricted.txt) rejects all 33,575 rooted cases in 68 ranges. The record for the release pins each source and output separately.
