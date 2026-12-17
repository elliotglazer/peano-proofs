# Reproducing the checks

Use the [complete directory](../RESEARCH.md) at `research/polynomial-density-hales-jewett/finite-uniform/` in the Peano Proofs archive. The checks have no third-party Python requirements. They ran with Python 3.9.6, assertions enabled. From the directory containing `regressive.tex` run

```
python3 checks/cutoffs.py | diff -u checks/cutoffs.txt -
python3 checks/trace.py | diff -u checks/trace.txt -
python3 checks/counts.py ../join/drafts/02/ordered-squares.tex | diff -u checks/counts.txt -
cat ../arity/preamble.tex opening.tex logic.tex meter.tex application.tex lifting.tex | cmp - regressive.tex
cmp drafts/04/regressive.tex regressive.tex
shasum -a 256 -c SHA256SUMS
```

For a standalone directory, pass the path to the R34 article explicitly as the first argument of `checks/counts.py`. The checked TeX input SHA-256 is `8056fc1fd70e2192dc9d3042e2f73b2736c66fee62c737fe45c80aec00130abb`. The [preamble](../../arity/preamble.tex) used for concatenation has SHA-256 `48c18759ac8651165766716ae2f790d87b7e0c0fa32f8d67eb32407dd35e0cbc`. The assembled TeX is self-contained. To repeat the typesetting with Tectonic 0.17.0 and a preloaded bundle run

```
mkdir -p build
tectonic -C --keep-logs -o build regressive.tex
```

See [tools.txt](tools.txt) for local tool versions and the 26-page run. If the bundle is absent, ordinary Tectonic may prepare it before this run. The paper does not use an exact PDF identity as evidence.

* **FU-D1.** [Cutoffs](cutoffs.py) · [output](cutoffs.txt). Enumerates 575,120 highest-difference triple and clipping cases, includes two nearby-length controls, checks finite endpoints of the spacing estimates, and exhausts small interpretations of closure and induction. A false term instance at value six shows why recording the substituted formula is essential. The symmetric test computes all small legal word edges through $n=3$ both by differences and by masks. Through $n=2$ it also checks partial count packing and the largest avoiding family directly.
* **FU-D2.** [Trace records](trace.py) · [output](trace.txt). Uses the paper's pairing and padded list convention for a restricted family of register instructions. It reads canonical encodings with six-bit instruction fields. Check complete programs for doubling and for a specified Boolean query. Reject incomplete or extended traces, wrong answers, forbidden query levels and changed query truth. Query answers are test data. No halting procedure or full PA interpreter is claimed. The earlier negative-control error is preserved at FU-F7.
* **FU-D3.** [Ledger calculator](counts.py) · [output](counts.txt). Verifies hashes and 33 line-to-label anchors of the earlier paper. The sum of the charges uses the explicit argument assignments from §4. The location, sign, coverage and mathematical cost of an inference require the paper audit. This calculation checks arithmetic of the ledger, section labels and references, and the final numerical comparisons.

These are small diagnostics. In particular none simulates the astronomically large coloring, certifies the inference bounds automatically or establishes the theorem by tested values.
