# Checking the order bounds

[Joint paper](../../releases/v1.49.0/double.pdf) · [Applications](PROJECT.md) · [Research](RESEARCH.md) · [Release inventory](../../verification/public/evidence.json)

Commands below start in the root of a clean `public-v1.49.0` checkout. Use CPython 3.12.14 with assertions on. The checks of stored results, the degree recurrence and the unbounded-integer verification of the three-point certificate use only the standard library.

~~~sh
python -E -B -X utf8 research/hn-87/assemble.py
python -E -B -X utf8 research/hn-87/earlier.py
python -E -B -X utf8 research/hn-468/replay.py
python -E -B -X utf8 research/hn-87/replay.py
~~~

The [source comparison](assemble.py) reassembles all 4,747 lines, including the proof of Corollary 2, from the three working sources. [The earlier version check](earlier.py) reconstructs the three superseded files in memory and checks their digests. The [colouring check](../hn-468/replay.py) tests 148 source and output references, 38 degree prices and 138 angular entries plus the degree recurrence. Its output also records the earlier 472-pair comparison, replaced in this paper by Theorem 39. The [distance check](replay.py) verifies 90 source and result references, both copies of the rational table, all seven citation changes and the complete three-point inequality. The command records H468 and H87 in the release inventory give the expected outputs.

## Construction and colouring

The [construction checks](../hn-459/CHECKS.md), [higher-dimensional checks](../hn-exponential/VERIFICATION.md) and [earlier case analysis](../hn-85/proof/INVENTORY.md) retain the unchanged evidence. The full [angular calculation](../hn-468/CHECKS.md) and the array implementation of the distance inequalities require NumPy 2.3.5 on a 64-bit system.

~~~sh
python -E -B -X utf8 research/hn-468/replay.py --angles
python -E -B -X utf8 research/hn-87/replay.py --arrays
~~~

Both commands were run on the distributed inputs. Compare the [full colour calculation](../hn-468/angles-results.txt) and [array report](arrays.txt). The angular bounds use interval estimates and ordered rays. The price calculation covers 41,011 star types. The mean-score contradiction holds at 467 unit pairs and fails at 468 for these prices. The checks cover the continuous inequalities through their subdivisions and error bounds.

## Three-point certificate

The [specification](../hn-459/lower/eighty-six/five/after466/eightyseven/ready/SPEC.md) defines the [data](../hn-459/lower/eighty-six/five/after466/eightyseven/witness.txt). Search files and optimization packages are unnecessary for verification. SHA-256 of the data with LF line endings is `58d08a73215461c86e35fbc51704297349df007e3702f9654f08b6157b2c1bea`.

* [Unbounded integers](../hn-459/lower/eighty-six/five/after466/eightyseven/integer87.py). The [derivation](../hn-459/lower/eighty-six/five/after466/eightyseven/integer.md) explains how rounding errors, interior derivatives, boxes meeting a triangle equality and the complementary diagonals are handled. The [output](../hn-459/lower/eighty-six/five/after466/eightyseven/integer87.txt) has no unresolved ordinary cells at denominator 512 and no unresolved one-unit cells at 1024. All 16,385 complementary interval pairs pass. A negative value of $q$ inserted after the digest check is rejected.
* [Array program](../hn-459/lower/eighty-six/five/after466/eightyseven/ready/verify87.py). Sections 20.2–22 give the interpolation estimates and integer ranges. The [output](../hn-459/lower/eighty-six/five/after466/eightyseven/ready/verify87.txt) gives the seven subdivision rows and the diagonal bounds. [Rational controls](../hn-459/lower/eighty-six/five/after466/eightyseven/ready/controls.py) check 20 triangles, 24 pair scores and the displayed counts against the working source. Increasing $\beta$ by $0.006$ [fails at the origin](../hn-459/lower/eighty-six/five/after466/eightyseven/ready/controls.txt).
* [Separate JavaScript calculation](../hn-459/single/review87/check.js). The [review](../hn-459/single/review87/REVIEW.md) explains the different derivative estimates and exact linear minimization over complementary intervals. On Node.js 24.24.0 the command below reproduced the [recorded output](../hn-459/single/review87/check.txt) with LF line endings.

~~~sh
node research/hn-459/single/review87/check.js research/hn-459/lower/eighty-six/five/after466/eightyseven/witness.txt
~~~

The different computations have different subdivision counts. All give the least final difference $14137/15000$ at $(86,468)$. The comparison would fail at $(86,467)$. Software, the exactness and range of the indicated integer operations and the mathematical error estimates are part of the verification. The [derivative repair](RESEARCH.md) precedes all three accepted calculations.

## Source and printed article

Compile [the TeX](../../releases/v1.49.0/double.tex) in a separate directory using Tectonic 0.17.0+20260731 and a populated cache, with `tectonic --untrusted --only-cached double.tex`. The 75-page article has 313 internal actions and 33 web actions. All pages were rendered at 108 dpi with pypdfium2 5.13.0, PDFium 153.0.7999.0 and Pillow 13.0.0. The annotations were checked with pypdf 6.21.4. Check the [source digests](../../verification/public/article-texts.tsv), [rendering](../../verification/public/page-images.tsv), [links](../../verification/public/v149-links.tsv) and [edition changes](../../verification/public/v149-changes.tsv). PDF metadata can differ on recompilation.
