# Exact certificates for finite unit-distance graphs

[Paper](../../releases/v1.20.0/unit.pdf) · [TeX](../../releases/v1.20.0/unit.tex) · [Proof record](../../verification/unit.md) · [Reproduction record](../../verification/computations.md#exact-unit-graphs)

These files accompany Theorem 1 and Propositions 4 and 5. Run the examples from the repository root with Python 3.11 or later. Only the standard library is used.

## A three-dimensional example

~~~sh
python scripts/hn_extract.py research/hn-unit/angular.json --walk 4 1 --output my-graph.json
python scripts/hn_read.py my-graph.json
~~~

The first command checks a [four-label matrix inequality](angular.json) and searches the origin and all 186 unit neighbours in the lattice with numerator coordinates in $\mathbb Z[\sqrt2]$ and denominator 4. The second reads the resulting proof without redoing the search. It reports 30 vertices, 88 edges, maximum degree 29, 90 coordinate polynomials and chromatic number 5. Compare the [saved report](sphere-output.json). The origin is universal, so its 29 neighbours give a four-chromatic graph on the unit sphere.

The extractor refuses to overwrite a report. Use `--replay` in place of `--output` to compare the result with an existing file. The reader checks the finite graph, the roots, every pair, the maximum degree and both chromatic bounds. Use the extractor for the input gap, the larger domain, the search and the relation of the small graph to it. The two programs share the preorder proof reader and some rational routines.

## The general construction

~~~sh
python scripts/hn_extract.py research/hn-labelled/six.json
python scripts/hn_domain.py --input research/hn-unit/angular.json --count 22
python scripts/hn_domain.py --plane-five --count 108
~~~

The first command describes the [full graph](five-output.json) for a **three-dimensional** five-label input of normalized gap $1/39$. It gives a finite rule for all vertices and edges. For bounds, `{"twos":2,"top":n}` means $2^{2^n}$, and similarly for any specified number of iterates. Read the large integers exactly. A floating-point JSON reader may silently round them. The full induced graph needs more than $k$ colours. The field bound in the plane and the conclusion of exactly $k+1$ colours apply to the subgraph selected as in Theorem 1.

The second command enumerates a prefix of the corresponding domain for `angular.json`. The third takes the **planar** five-label bound from [Angular bands, Theorem 1](../../releases/v1.16.0/bands.pdf) as a mathematical premise. It evaluates the integer formulas with $u=2^{259025}$. It neither enumerates all the local words in that proof nor establishes non-five-colourability on the prefix. The header identifies the premise. Each subsequent row gives the primitive denominator, a list of nonzero blocks, isolating data and all neighbours among earlier rows. A block `[r,a1,...,ad]` contributes $(a_1,\ldots,a_d)\sqrt r$ to the numerator. The iterator `hn_domain.vertices(spec)` uses the finite stopping bounds of §3.1. The full domain can be far too large to expand.

## Inputs

* [A matrix certificate](angular.json) has `dimension`, `labels`, `field`, `D`, `unit`, `gap`, `tests` and `grid`. Use integers or rational strings such as `"1/20"`. The polynomial is in increasing powers. The interval isolates one root of a square-free polynomial and neither endpoint is a root. A coordinate may be a rational or a coefficient list in ascending powers of that root. Use a common embedding throughout.
* Each test lists distinct `points`, its rational `A` and terms `[i,j,B]`. Indices start at zero. One term contributes the oriented entry of $B$ to the local score and the symmetric part to the symbol subtraction. All assignments are tested. The positive integers `end`, `steps`, `terms` and `bits` give $T,N,J$ in §2 and the binary length precision. Frequencies are in angular units. The grid criterion is sufficient. A failed grid can be refined. A proved non-strict spectral inequality allows a small increase in the diagonal and a corresponding decrease in the gap as in §2.2.
* The [scalar format](../hn-radial/README.md), the [pattern format](../hn-labelled/README.md) with unrestricted means and the finite graph proofs below are also accepted. For restricted words the pattern check charges every possible excess to agreement at unit pairs. The charge must also work on every word outside the list, including proper ones. The scalar input uses the simplex normalization.
* A proof on a fixed point set has a positive common `denominator` and integral numerator `points`. In the plane each row has four blocks of length two in the order $1,\sqrt3,\sqrt{11},\sqrt{33}$. Otherwise there are two blocks of length $d$ in the order $1,\sqrt2$, with the second zero from dimension five on. The proof fields are described below.

## Search and verification

~~~sh
python scripts/hn_extract.py research/hn-radial/plane2.json --walk 12 2 3 11 --replay research/hn-unit/spindle-output.json
python scripts/hn_extract.py research/hn-unit/diagonal4.json --ball 2 6 --replay research/hn-unit/space4-output.json
python scripts/hn_extract.py research/hn-unit/diagonal8.json --walk 2 1 --hamming 3 --replay research/hn-unit/space8-output.json
python scripts/hn_read.py research/hn-unit/space8-output.json
python scripts/hn_unit.py research/hn-unit/d6-k6.json --edges
~~~

* `--walk q l` uses the lattice with denominator $q$ and all endpoints reachable from zero in at most $l$ steps. `--hamming c` keeps the extended binary Hamming code on the unreduced numerators and requires the first $c$ coordinates to be nonpositive. This option uses a rational dimension which is a power of two.
* `--ball q l` uses the coefficient ball of squared radius $l$ in §7.2. Append the generating radicands to either command in the plane. In the other dimensions the basis is fixed. A successful $k$-colouring concerns only the sample. A stopped search gives no conclusion about that sample.
* `--sample file.json` expands user points. In dimensions at least three use a list of rows `[q,a1,...,ad,b1,...,bd]` for $(a+b\sqrt2)/q$ in lowest terms, retaining the zero block in rational dimensions. In the plane use the object under `discovery.coordinates` in [the spindle](spindle-output.json). Each row has `terms` of the form `[squarefree,x,y]` and empty `levels`. The script checks membership in one radical box.
* `--example` attaches an existing proof with matching dimension and palette. `--proof path` uses a specified one. The file `d8-k12.json` describes 27 points. The walk in [space8-output.json](space8-output.json) found a different set of 26 points. Only the 27-point graph is used for the last row of Table 2.
* Limits on assignments, grid work, search nodes, vertices and polynomial degree keep the example programs finite in practice. See `--help`. Search and algebraic calculations can also exhaust the interpreter's integer conversion, memory or recursion limits. A resource limit is inconclusive. In particular the selected degree and fraction flags use the sufficient test of §7.2 on the displayed subgraph. A false flag does not refute the theorem.

## Fixed graph proofs

Use [hn_unit.py](../../scripts/hn_unit.py) with a list of files to check the examples in Proposition 4. Number the unit pairs by increasing later endpoint, then increasing earlier endpoint. In `--edges` mode the pairs are printed in this order.

The `proper` word uses labels from zero through $k$. The nonnegative `penalties`, positive `threshold` and preorder `tree` certify the weighted lower bound of §6. A `dual` entry consists of an integral multiplicity and a word using labels zero through $k-1$. Every edge is checked, including those of weight zero. When the optional `simple` section is present, `indices` selects a subset of edges, its `tree` proves a conflict, and the extra `blockers` together with the dual words prove the matching upper bound by Lemma 3. The resulting optima refer to the listed point sets. They do not optimize over all graphs in the dimension.
