# Checking the two planar papers

Run the [combined check](replay.py) from the root of a clean checkout of `public-v1.47.0`. Use CPython 3.12 with assertions enabled. No network access is needed.

~~~sh
python -E -B -X utf8 research/hn-459/replay.py
~~~

## What is computed

| Check | Input and application | Required result |
| --- | --- | --- |
| 1 | [Source comparisons](articles.py), [versions](RESEARCH.md), [review 1](single/review46/INPUTS.sha256) and [review 2](single/review42/INPUTS.sha256) | All 152 digest comparisons, including repeated uses, and both full article texts agree. |
| 2 | [Upper argument](lower/eighty-six/check.py) and [output](lower/eighty-six/checks.txt) for Theorem 1 and Corollary 2 | Two normalized exponents, residue lift tests, 4,072 offsets, 8,192 occupancy patterns, the moment tail and 2,187 weighted interval tests. The inner exponent at the five-colour input is $4\,366\,622\,785\,540$. |
| 3 | [Area and geometry](lower/replay.py), [inherited cases](lower/inherited.py) and [table comparison](lower/audit.py) for Theorem 1 of the lower paper | 93,588 positive rectangles. The upper bound $p$ for one contribution satisfies $458p<5$. Across 50 [inherited](../hn-85/proof/cases.tsv) and 257 [refined](lower/cases459.tsv) rows there are 228,572 placements and 396,398 boxes. The inherited distance calculation uses 26,184 terminal polygons for the triangles. |
| 4 | [Order 85](lower/continuation/cert.py) and [output](lower/continuation/cert.txt) for Theorem 11 | The four terminal counts are 483, 10,524, 17,334 and 1,062. At 465 unit pairs the lower estimate on $S+2F$ exceeds $46900/9$. The probability is greater than $511/1250$. |
| 5 | [Generator](generate.py) for Corollary 15 | Exact parameters at $e=259025$ and across 43 changes of $h$. Recomputing all adjacencies in a prefix of 31 scalars yields 961 vertices, 902 unit pairs and 48 triangles. |

The replay rejects a deleted row, a duplicated row and an omitted neighbour. Its component checks also reject incorrect powers, the old mesh, an altered source digest and failed potential parameters. The [raw geometry](lower/checks.txt), [earlier tests](lower/inherited.txt) and [transcription checks](lower/audit.txt) retain the detailed counts. The earlier upper constants printed in those files belong to intermediate versions. The final upper check uses `lower/eighty-six/check.py`.

## Separate calculations

The second implementation uses integer and rational calculations in JavaScript. All three outputs were reproduced with Node.js 24.24.0. These optional commands run from the repository root with Node.js. Compare the outputs line by line to [geometry.txt](single/review46/geometry.txt), [replay.txt](single/review46/replay.txt) and [check.txt](single/review42/check.txt).

~~~sh
node research/hn-459/single/review46/geometry.js
node research/hn-459/single/review46/replay.js
node research/hn-459/single/review42/check.js
~~~

The Python replay compares every row of the second geometric enumeration with the two original case tables. It does not run Node.js. See the [independent enumeration](single/review46/REVIEW.md#independent-geometric-enumeration) for the effect of the order of the search. The floating-point searches for good parameters in the [continuation](lower/continuation/PROJECT.md) have no role in the inequalities.

## Article files

The [construction](../../releases/v1.47.0/double.tex) and [lower bound](../../releases/v1.47.0/lower.tex) use Tectonic 0.17 with its cached TeX distribution. In a separate working directory, compile each source with `tectonic --untrusted --only-cached --keep-logs`. A rebuild can differ in PDF metadata. The distributed files have 45 and 22 pages, respectively. The final logs had no unresolved references, overfull boxes or missing characters. All 67 pages were rendered at 108 dpi. The review included both opening pages, the new weighted argument, Corollary 2, the four-edge table and the statement of Theorem 11.

The collection records [page digests and annotations](../../verification/public/page-images.tsv), [source digests](../../verification/public/article-texts.tsv), [web destinations](../../verification/public/v147-links.tsv) and [the full computation record](../../verification/public/evidence.json). The [collection replay](../../verification/public/replay.md) includes this calculation and the preceding versions.
