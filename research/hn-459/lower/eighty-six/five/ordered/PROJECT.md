# Five-colouring planar sets with at most 467 unit pairs

The [article](ordered.tex) proves that a finite set in the Euclidean plane requiring six or more colours at unit distance determines at least **468 unit pairs**. Its estimate for the vertex count is still **86** by the [companion manuscript](../clean/combination/lower.tex). A graph omitting some of its vertex set's unit pairs may have fewer edges. This note concerns all unit pairs of its vertex set.

## Source versions

The [input manifest](INPUTS.sha256) gives SHA-256 values after converting CRLF to LF, relative to this folder's parent. Its companion source is the manuscript version used for this proof. The [companion manifest](../clean/SHA256SUMS) covers the working package. The earlier [single-hit study](../singlehit/single.tex) supplies [one.py](../singlehit/one.py). The article here repeats the necessary argument with different numerical parameters. No conclusion from the 467-pair study is needed. [SHA256SUMS](SHA256SUMS) covers this folder.

## Inventory of claims and dependencies

| Item | Application | Verification and limitations |
|---|---|---|
| C1 | The four-edge configuration | Companion sections on recolouring, the hexagonal colouring and four-edge configurations. The classification concerns sets requiring at least six colours and placements away from boundaries. Section 1 restricts the counted variable to those placements with exactly four monochromatic unit pairs. |
| C2 | Expectation and endpoint regions | Companion sections on averaging and conflicts at a base. We retain both angle signs, the normalizing factor, and all outer-region constants. The new restrictions allow the same endpoint subtractions because each still concerns an event incompatible with contribution. |
| C3 | A single active direction | Sections 1 and 2. The same-cell exclusion applies inside the chosen strip. In the triangle alternative no same-cell edge can be one of the three triangle edges. The claim would lack justification without the four-edge indicator. |
| C4 | Volume in the strip | Section 2. [one.py](../singlehit/one.py) uses the geometry of [strip.py](../bands/strip.py). The new mesh has 1024 by 32 rectangles and 600 angular bins per sign. The angular bin enclosure is valid for any fixed finite ray list. [controls.py](controls.py) checks both cutoff tables and the reverse recurrence. |
| C5 | Strongest competing chain at each incident base ray | Section 3. For a fixed competitor the excluded events inside that chain are disjoint, by the companion's disjointness lemma. The choice is made separately at each endpoint and for each base, after integration. There is no summation over competing chains at one endpoint. |
| C6 | Packing of weak rays | Formula (3). The [endpoint data](../clean/endpoint.dat) and its generator [endpoint.py](../clean/endpoint.py) are used with their original marks and indexing. The auxiliary copy on the circle need not correspond to actual rays. The proof uses both angle signs and avoids all within-chain differences. The 169 bounds appear in [vertex.txt](vertex.txt). |
| C7 | Angular bound for subsets | Formula (4) and Lemma 4. The companion supplies the common rounding for piecewise affine majorants and the zero-discount forms. Programs are [chain.py](../bands/chain.py), [charges.py](../clean/charges.py) and [angles.py](angles.py), with [apex data](../bands/profile.dat) and endpoint data as above. The endpoint lower estimates use both adjacent degrees, independently of the shared rounding. |
| C8 | Tables | [bounds.txt](bounds.txt) stores the 132 triple and quartet bounds. Fields are the parameter $k$, the chain lengths and the integer numerator. The six five-chain bounds are stated in the article. [angles.py](angles.py) checks both sets of claims, with output in [angles.txt](angles.txt). This uses signed integer sums throughout. |
| C9 | Degree sequence and final comparison | Section 4. Use the earlier [angular table](../clean/maxima.txt), [degrees.py](../clean/degrees.py) and the improvement from C8. [vertex.py](vertex.py) uses the two exceptional types of five-subsets as corrections. [controls.py](controls.py) sums over all five-subset types directly and checks positive degree prefixes, with [matching results](controls.txt). |
| C10 | Conclusion | The pointwise score is at least five. The calculated upper bound is $9999499523517/2000000000000$ under the hypothesis of at most 467 pairs. The original crossing and distance inequalities are unnecessary for this contradiction. |

## Reproduction

Run the following from the parent directory with Python 3.12 and NumPy, keeping the input layout. The first two commands verify distinct parts of the certificate. The third uses the saved numerical results as regression checks.

```text
python -B ordered/angles.py
python -B ordered/vertex.py
python -B ordered/controls.py
```

All three commands were run on the stated inputs. The degree computation consumes the angular claims only after separate verification. Its output alone would be insufficient. The second calculations are author checks and share the old geometry, normalization and angular profiles. The [research record](NOTES.md) lists the intermediate results, limitations and arithmetic safeguards. There is no proof-assistant certificate here.
