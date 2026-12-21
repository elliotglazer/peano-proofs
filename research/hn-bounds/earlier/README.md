# Early lower bounds for six-chromatic unit-distance graphs

These working revisions concern finite sets of distinct points in the Euclidean plane. Count all pairs at distance one, including those omitted from a proposed subgraph. The vertex bound applies to every subgraph of chromatic number at least six. The pair bound concerns the complete set of unit pairs on its vertices.

| Revision | Vertices | Unit pairs | Argument |
| --- | ---: | ---: | --- |
| [H79](H79/manuscript.tex) | 79 | 427 | Four bad pairs cannot all lie within their respective hexagons. |
| [H82](H82/manuscript.tex) | 82 | 451 | At least two of the four bad pairs must join different cells. |
| [H83](H83/manuscript.tex) | 83 | 451 | Two circle averages strengthen the crossing argument at 82 vertices. |

H84, distributed separately, proves the 84-vertex bound. Its proof uses the H82 enumeration and replaces H83's two-frequency inequality with a test involving an edge and a third point. H83 retains an alternative argument with a simpler certificate and an unbounded distance domain. No H84 release file is duplicated here.

## Reading the record

The [H82 research notes](H82/NOTES.md) contain the earlier 74-vertex argument, the weighted averaging method, failed tests and geometric repairs. The [H83 notes](H83/NOTES.md) add the change from ordinary distances to circle averages. The [H82 inventory](H82/INVENTORY.md) and [H83 inventory](H83/INVENTORY.md) preserve the original claim identifiers, dependencies and sources. The [H82](H82/CHECKS.md) and [H83](H83/CHECKS.md) checks refer to the files present at each historical stage. The [replay guide](REPLAY.md) identifies their current locations and gives a second implementation of the H83 polynomial test. The [source pins](PINS.md) distinguish the original snapshots from this archive.

## Counterexamples and failed tests

The following explanations expand findings R02, F02 and F12. They are new editorial notes.

* Three disjoint monochromatic edges need not have an independent transversal. Translate an equilateral unit triangle with one horizontal side by $(0,1)$, and colour matching endpoints alike using three colours. The other cross distances have squares $2,2+\sqrt3,2-\sqrt3$. The full unit graph is a triangular prism. An independent set can meet at most two of the three matching edges since it takes at most one point per triangle. This refutes the proposed one-step repair. The proof in the drafts allows further recolourings.
* For width $195/197$, the proposed strict inequality $2w<\sqrt3(1+\sqrt{1-w^2})$ would imply $390^2<3\cdot225^2$, which is false. For $836/845$ it reduces to $1672^2<3\cdot968^2$, which holds. The failed estimate alone says nothing about which point sets can be coloured.
* A bound on a rhombus average need not hold separately on each diagonal. For instance the function $d^2-2$ has zero average on the complementary lengths $1,\sqrt3$ and is negative at $1$. H83 sums over the involution on pairs with two common neighbours.

## Working sources

These trial programs are preserved as source text. Their output supplies no assumption in the proofs.

* [Five-edge patterns](trials/five.py.txt) and [placement search](trials/fivecheck.py.txt) explore the attempted refinement in R09. These tests have search limits. A stopped or unresolved branch is inconclusive.
* [Distance program](trials/global_lp.py.txt) and [frequency search](trials/lp2.py.txt) are sampled linear programs using NumPy and SciPy. They motivated R10–R11. A finite sample does not settle the continuum inequalities. The original exploratory environment was not frozen.
* [First polynomial checker](trials/bessel83.py.txt) precedes the [checked version](H83/bessel83.py), which adds negative controls and the conference crossing comparison.

## Provenance and omissions

The historical manuscripts, mathematical notes, inventories and H83 certificate are original files. The historical scope pages retain their opening statements and replace the old packaging directions with links here. In both checks ledgers the link to the shared enumeration table now goes to the replay guide. The trial sources retain their mathematical code. The operating-system setup and search-path insertion were removed from `global_lp.py`, and the search-path setup was removed from `five.py`.

The earliest recovered complete TeX manuscript is H79. No separate H74 manuscript or standalone H79 research ledger was located. H82 records those earlier stages. No discarded floating-point run has been reconstructed or used. Historical PDFs are omitted because the TeX sources are present. Their original digests remain in the source pins. Duplicate enumeration files, build products, runtime logs, third-party papers and software environments are omitted. The historical status was tracked author verification. Replaying a computation does not establish the completeness of its mathematical model.
