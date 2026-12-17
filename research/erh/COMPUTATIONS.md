# Calculations and reproduction

Run these commands from the directory containing [erh.tex](erh.tex). The proof in the paper does not assume any numerical output.

```sh
python -B -E -X utf8 check.py
```

[check.py](check.py) verifies the SHA-256 entries in [SHA256SUMS](SHA256SUMS), checks local links within the folder, TeX reference labels and bibliography keys, then runs the three diagnostics below. The recorded run used CPython 3.14.7 with the standard library and assertions enabled. No web service or number theory package is used.

## ER-C1. Arithmetic verifier

```sh
python -B -E -X utf8 zero_test.py --self-test
```

[zero_test.py](zero_test.py) implements the record of §3.2. Its JSON form has the nine keys shown below. The polynomial has integer coefficients in order of increasing degree, ending in 1. Write a rational as an integer or a pair with positive denominator. The five truncation and order parameters must be positive integers with `k <= J`. Pass one JSON object to standard input.

```sh
echo '{"f":[1,0,1],"T":[1,3],"a":[1,4],"r":[1,10],"J":3,"k":1,"L":2,"U":4,"V":5}' | python -B -E -X utf8 zero_test.py --stdin
```

The example returns `REJECT`. Rejection says only that the submitted disk and truncations fail to certify a zero. Acceptance would require independent validation of the entire exact calculation. A run interrupted by resource limits establishes neither answer. The program assumes syntactically valid JSON with unique object keys. It is an exhaustive small-input implementation. The PA statement is the mathematical predicate on encoded finite sequences.

**Field calculations.** For a possible monic factor of degree m, coefficient j is bounded by the corresponding binomial coefficient times the root bound to the power m − j. Division tests all candidate factors through half the degree. In the power basis, the integral lattice is contained in the trace dual, hence in the original lattice divided by the absolute determinant of the trace matrix. The program filters these cosets by the trace dual condition and then tests integrality by Newton identities for the multiplication matrix. The recursion for the characteristic polynomial follows by expanding the logarithmic derivative of the product over its eigenvalues. A basis is obtained by unimodular Euclidean row operations. Squaring its covolume in the trace pairing computes the absolute discriminant.

**Counting ideals.** The paper uses subgroups modulo n. The program uses the equivalent triangular description. Every full-rank subgroup of the integral lattice has a unique upper triangular row basis with positive diagonal and each entry above a pivot reduced to the interval from zero to the pivot excluded. Project onto the first coordinate, take its least positive generator, reduce the kernel recursively, then reduce the remaining coordinates of the first row by the kernel pivots in order. This proves existence and uniqueness by induction. The product of the pivots is the index. The basis enumerator lists all such diagonals with product n, then the reduced entries. Closure of each row under multiplication by each integral basis vector is necessary and sufficient for the subgroup to be an ideal. Triangular division decides each membership exactly.

**Errors and controls.** Rational pairs implement the logarithm and imaginary exponential approximations, the coefficient error and the change of center. No floating-point bounds enter the decision. The program checks the discriminant and ideal counts through index 10 for the rationals, the Gaussian field and two presentations of the same real quadratic field. The latter checks removal of the nonmaximal order. Other controls include reducible and malformed polynomials, forbidden disks, an exact one-term Taylor calculation and a synthetic double zero. Strict domination holds in the synthetic example, fails at equality and fails for the wrong degree. The synthetic polynomial tests only that comparison. It is unrelated to an actual zeta zero.

## ER-C2. Local coefficients

```sh
python -B -E -X utf8 notes/dwork.py
```

The [script](notes/dwork.py) is the program in [AC-R3](notes/activation.md). It checks the valuation bound through degree 200 at the primes 2, 3, 5, 7 and 11. All 1,005 coefficients pass. With the sign of the second contribution reversed the first failure occurs at degree p for each of the four odd primes.

## ER-C3. Exterior algebra

```sh
python -B -E -X utf8 notes/crossing.py
```

The [direct calculation](notes/crossing.py) uses creation and deletion on exterior basis states. The [range and identity](notes/crossing.md) specify the two energy bounds and all nine shifts. The 7,524 entries agree with the signed determinant. Reversing the second product's sign produces 4,979 discrepancies. These checks concern signs at bounded energies. The asymptotic count in §F1 requires a separate mathematical argument.

## ER-C4. Manuscript

The TeX file is self-contained. A TeX installation with AMS, Latin Modern, PGF/TikZ, xurl and the packages named in the preamble suffices. There are no external graphics files. With a populated Tectonic cache the ordinary command is

```sh
tectonic --only-cached --keep-logs --keep-intermediates --reruns 2 erh.tex
```

The actual build used Tectonic 0.17.0+20260731. It supplied installed PGF, xurl and Latin Modern search directories to supplement the local cache. The following Python reproduces those command-line arguments on the Windows installation used for the build. The bundled font configuration emitted a default-configuration notice. The required fonts were located and the PDF was written. A different TeX installation can yield different line breaks, metadata and digests.

```python
import os
from pathlib import Path
import subprocess
tex = Path(os.environ["LOCALAPPDATA"]) / "Programs/MiKTeX/tex"
groups = ("latex/pgf", "generic/pgf", "latex/xurl", "latex/ms", "generic/pgfplots")
paths = sorted({str(p.parent) for group in groups
                for p in (tex/group).rglob("*") if p.is_file()})
fonts = ("type1/public/lm", "tfm/public/lm", "type1/public/amsfonts/cm",
         "type1/public/amsfonts/symbols")
paths += [str(tex.parent/"fonts"/p) for p in fonts]
subprocess.run(["tectonic", "--only-cached", *["-Zsearch-path="+x for x in paths],
                "--keep-logs", "--keep-intermediates", "--reruns", "2", "erh.tex"],
               check=True)
```

The delivered build has 254 pages and 366 distinct TeX labels. No TeX references or citations were unresolved. All 1,206 internal PDF links pointed to named destinations. Selected rendered pages were inspected, including the statement, the numerical bound, the spectral transfer and the closing comparison. A successful build and internal links establish document integrity only. For the mathematical review see [the inventory](CHECKS.md).
