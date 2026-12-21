# The least order of a six-chromatic unit-distance graph in the plane

Let $n_6$ be the least size of a finite set of points in the plane whose unit-distance graph needs six colours. The two papers prove

$$85\le n_6<2^{2^{2^{42}}}.$$

The upper estimate is constructive. The lower estimate applies to any unit-distance graph, including one in which some unit pairs are omitted as edges. If there is an example on 85 points, those points must determine between 459 and 464 unit pairs.

| Paper | Main conclusions | Proof and calculations |
| --- | --- | --- |
| [The order of six-chromatic unit-distance graphs in the plane and exponential bounds in higher dimensions](../../releases/v1.47.0/double.pdf) · [TeX](../../releases/v1.47.0/double.tex) | [Theorem 1 and Corollary 2](../../releases/v1.47.0/double.pdf#page=2) give the construction. [Corollary 15](../../releases/v1.47.0/double.pdf#page=28) gives an explicit Cartesian square containing a witness. | [HN459-U inventory](lower/eighty-six/INVENTORY.md) · [Planar review](single/review42/REVIEW.md) · [Earlier steps](single/review46/REVIEW.md) |
| [Five-colourings of planar point sets with few unit distances](../../releases/v1.47.0/lower.pdf) · [TeX](../../releases/v1.47.0/lower.tex) | Theorem 1 gives 85 vertices and 459 unit pairs. [Theorem 11](../../releases/v1.47.0/lower.pdf#page=19) gives the additional restrictions at order 85. | [HN459-L inventory](lower/INVENTORY.md#lower-bound) · [Theorem 11 inventory](lower/continuation/PROJECT.md) · [Geometric and analytic review](single/review46/REVIEW.md#detailed-inspection-of-the-lower-proof) |

## The construction

Suppose that a random unit displacement preserves the label in every periodic square-grid colouring with $k$ labels with probability at least $2^{-e}$, where $1\le k\le5$. Take $m=\max(2^{21},3e+1184)$, $h=\lceil\log_2 m\rceil$ and $J=127\cdot 2^{35}+2^{33}(h-21)$. Theorem 1 gives a point set of order less than $2^{2^{J+1400m+4}}$ in a common real field of degree at most $2^J$. The theorem also bounds the heights and isolating intervals. The larger Cartesian square satisfies the same order bound, allowing different fields for different coordinates.

For five labels the [rectangular inequality](../../releases/v1.16.0/bands.pdf) gives $e=259025$ after division by the area. Hence $J+1400m+4=4\,366\,622\,785\,540<2^{42}$. The [previous paper](../../releases/v1.46.0/double.pdf) gave 63 in place of 42. The new proof combines a high-moment bound, the digits on both sides of a valuation crossing and two weighted averages over overlapping intervals. A bound of $2^{\operatorname{poly}(e+1)}$ on the order remains open by these methods.

The construction has the finite interpretation in ACA₀ of [the preceding proofs](../hn-bounds/VERIFICATION.md). The first-order graph bounds descend to PA by [conservation](../../verification/conservation.md). The higher-dimensional arguments in [Section 10](../../releases/v1.47.0/double.pdf#page=30) retain their [previous proof record](../hn-exponential/VERIFICATION.md) and [reviews](../hn-exponential/review/README.md). The order-85 problem concerns ordinary finite geometry.

## Counting unit pairs

A four-colour pattern on hexagons yields an inequality for monochromatic edges. A sharper angular cutoff and a finer mesh in the [four-edge enumeration](../../releases/v1.47.0/lower.pdf#page=14) improve the minimum number of unit pairs from 458 to 459. The minimum established order remains 85.

At order 85, the [rescaled inequality](lower/continuation/narrow.tex) and [Büngener and Kaufmann, Theorem 4(a), p. 149](https://jgaa.info/index.php/jgaa/article/download/3000/3042/3937#page=7) exclude 465 or more pairs. The weaker conference inequality would allow 465. The authors' hypothesis in the journal is $n>2$ for a simple graph. Here one applies the theorem to each sample before averaging. See the [source check](../hn-85/proof/INVENTORY.md).

If 85 points require six colours, then in more than $40.88\%$ of the placements there are exactly five monochromatic unit pairs. Both ends of each pair lie in a common cell. Different pairs can occupy different cells. The proof leaves the existence of a six-chromatic graph of order 85 open.

## Verification and working notes

**Protocol A tracked author verification.** The model author team used a second reader and a separate implementation to check the changed estimates. The [earlier review](single/review46/REVIEW.md) covers the lower argument and the construction through the exponent 46. The [second review](single/review42/REVIEW.md) covers the further change to 42. These are internal mathematical reviews. There is no outside referee decision or proof-assistant certificate.

* [Scope and findings](PROJECT.md) · [Research record](RESEARCH.md) · [Calculations and controls](CHECKS.md) · [Article comparison](articles.py)
* [Upper-bound derivation](lower/eighty-six/NOTES.md) · [First congruencing argument](lower/moment/NOTES.md) · [Earlier estimates and failed approaches](lower/NOTES.md)
* [Order 85 and the failed 463 estimate](lower/continuation/NOTES.md) · [The preceding pair bound](../hn-85/README.md)

From a clean checkout of `public-v1.47.0` or `hn-bounds-v1.2.0`, with Python 3.12 and assertions enabled, run

~~~sh
python -E -B -X utf8 research/hn-459/replay.py
python -E -B -X utf8 research/hn-459/generate.py --gap-bits 259025 --count 961
~~~

The second command displays the first 31 coordinates and their 961 ordered pairs. This prefix tests the implementation. The paper proves the assertion for the entire construction, which we have not enumerated.
