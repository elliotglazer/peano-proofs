# Finite unit-distance graphs in high dimension

[Paper](../../releases/v1.40.0/double.pdf) · [TeX](../../releases/v1.40.0/double.tex) · [Statements](PROJECT.md) · [Proof inventory](VERIFICATION.md) · [Sources](SOURCES.md) · [Research notes](RESEARCH.md) · [Eight reviews](review/README.md)

How many vertices suffice to exhibit an exponential lower bound for the chromatic number of Euclidean space? For $d\ge16$, [Corollary 18](../../releases/v1.40.0/double.pdf#page=23) gives a finite induced unit-distance graph on rational points in $\mathbb R^d$ with

$$\chi(G)=2^{4\lfloor d/4\rfloor-6}+1>2^{d-9},\qquad |V(G)|<2^{2^{7d^2}}.$$

The order bound also applies to the absolute coordinate numerators and a common denominator. The box in §10.4 already forces the stated number of colours. Deleting vertices gives equality. At $d=100$, for instance, the target is $2^{94}+1$. The real Bessel zeros occur only in the proof of the lower bound.

[Theorem 25 and Table 1](../../releases/v1.40.0/double.pdf#page=30) treat twenty specified thresholds for $5\le d\le24$. [Proposition 26](../../releases/v1.40.0/double.pdf#page=31) applies to other derivative and cut inequalities. It gives a bound on agreement for $d\ge3$ and rational graph witnesses for $d\ge5$. The planar theorem and the previous dimension bound are retained in Corollary 2 and §10.7.

The proof in $\mathsf{ACA}_0$ yields the first-order graph conclusions in PA by [arithmetical conservation](../../verification/conservation.md). The [release record](../../verification/exponential.md) gives the scope of author verification and the separate model reviews. The graphs are specified by finite algorithms. Their full vertex sets have not been enumerated.

## Reproduction

Run from this directory with Python 3.11 or later and assertions enabled. The following commands use only the standard library.

```text
python -E -B -X utf8 check.py
python -E -B -X utf8 review/replay.py
python -E -B -X utf8 notes/witness.py 100
python -E -B -X utf8 notes/witness.py 24 --table
```

The first command checks the [manifest](SHA256SUMS), the two release files, the reconstruction of the first and current TeX, the two integer verifiers, negative controls and the agreement of the printed table with the generator. The second replays seven additional arithmetic checks written during review. The last two print vertex and edge rules. A complete replay uses the data already in this repository. See the [optional extraction](SOURCES.md#data-and-optional-extraction) for comparison with the original numerical sources.

The release build used Tectonic 0.17.0+20260731, Latin Modern and `SOURCE_DATE_EPOCH=1797544800`. For typesetting, run `tectonic double.tex` on a copy of the released TeX in a separate directory. The optional [print check](pdf_check.py) compares the distributed PDF with its link and page records. Its dependencies are set out in the [inventory](VERIFICATION.md#computations).
