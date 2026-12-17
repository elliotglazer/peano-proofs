# A dimension-only corollary for the planar preprint

**Recommended draft** · [23-page paper](editor/six/double.pdf) · [TeX](editor/six/double.tex) · [Corollary 18](editor/six/cor18.tex) · [Astra patch](editor/six/cor18.patch) · [Peano patch](peano-six.patch)

Corollary 18 appears on page 22, immediately after Corollary 17. For every integer $d\ge2$ there is a finite induced unit-distance graph $G$ in $\mathbb R^d$ with
$$
\chi(G)=2d+2,\qquad |V(G)|<\max\{2^{2^{2^{92}}},2^{2^d}\}.
$$
Each coordinate has an integer defining polynomial of degree and height below this same bound. At $d=2$ the conclusion is the six-chromatic planar graph of the paper. This is an exact count for a finite graph. It gives a lower bound on the chromatic number of the entire space.

The proof first obtains $\lceil9(19/14)^{(d-2)/2}\rceil-3$ colours. Deleting vertices then gives the displayed integer. There is no need to select a multiplier, a local test, a colouring or a numerical gap to use the corollary. The title, abstract, planar result and the more general Corollary 17 are preserved.

| Draft | $d=2$ | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Recommended statement | 6 | 8 | 10 | 12 | 14 | 16 | 18 | 20 | 22 | 24 | 26 |
| Before deleting vertices | 6 | 8 | 10 | 12 | 14 | 17 | 20 | 24 | 28 | 33 | 39 |
| Marked tetrahedra | 6 | 7 | 9 | 10 | 12 | 13 | 15 | 18 | 21 | 24 | 28 |

**Three-dimensional input.** The recommended proof applies [Ali Uyar’s six-shell data](https://github.com/aliuyar1234/verified-math-bounds/blob/446dcfe64dc98fa6cf2015844a116bbc12b0162e/175-chromatic-number-r3/harmonics.json) with an explicit correction for a positive probability of a match at unit distance. This gives a lower bound of $1/4550$ for that probability with seven labels. The [proof appendix](editor/six/SIX.md), [integer verifier](editor/six/verify_six.py), [source and check inventory](editor/six/RESEARCH.md) and [second reading](six-audit/REVIEW.md) accompany the article. The appendix derives the required inequalities directly. Uyar’s claims about ten colours are outside this application.

## Other versions

**Same statement with Wong’s certificate** · [24-page paper](editor/double.pdf) · [TeX](editor/double.tex) · [Corollary 18](editor/cor18.tex) · [Astra patch](editor/cor18.patch) · [Peano patch](peano-editor.patch)

This earlier proof applies the first numerical profile of [King Tat Wong](https://arxiv.org/abs/2612.19123v2) to periodic colourings with small positive unit agreement. The preprint is unpublished. The [companion proof](review/eight-proof/eight.pdf), [data and attribution](review/eight-proof/SOURCES.md), [exact checker](review/eight-proof/verify_eight.py) and [review](rank/editor-review.md) make the additional quantitative claim inspectable. Keep the companion with this option. The [editorial comparison](editor/REVIEW.md) sets out the tradeoff.

**Marked tetrahedra** · [23-page paper](short/build/double.pdf) · [TeX](short/double.tex) · [Corollary](short/cor18.tex) · [Astra patch](short/cor18.patch) · [Peano patch](peano-short.patch)

The first dimension-only statement uses $\lceil6(19/14)^{(d-2)/2}\rceil$ and the same bound on order, degree and height. It relies on the project's earlier three-dimensional estimate. The [source and proof inventory](short/VERIFICATION.md) and [additional reading](review/short-check/review-short.md) cover that version.

## Separate result in dimension three

The [latitude argument](uyar-analysis/latitude.pdf) gives a nine-chromatic induced unit-distance graph in $\mathbb Q(\sqrt2)^3$ with order and coordinate heights at most $2^{2^{1022}}$ and coordinate degrees at most two. It uses the separate [eight-label calculation](editor/nine/nine.pdf) and [Stage 2 certificate argument](editor/nine/BASE.md). The [reading and controls](editor/nine/LATITUDE.md) cover the sharper estimate. None of this is needed for Corollary 18.

[Scope](PROJECT.md) · [Research guide](RESEARCH.md) · [Verification](CHECKS.md) · [Reproduction](replay.py) · [Recorded results](replay.txt) · [Manifest](SHA256SUMS)

These are alternative amendments on a private research branch, dated 17 December 2026. The public Astra source and the earlier Peano articles and verdicts are unchanged.
