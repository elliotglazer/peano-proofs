# FL-C01. Exact small checks

I used [diagnostics.py](diagnostics.py) with Python 3.9.6, standard library only, on 17 December 2026. Its SHA-256 is `398c5ba38b497f95bc722ed450a6807ad6cc3a17c3dd5d5fb2e0701ad9c6eded`. The input is the integer and rational data in the script. The command from the project directory and observed output are

```text
python3 -I -B checks/diagnostics.py
Residues [0, 1, 8] [1, 7, 18, 24]
Squared rounding error on grid 9/16
Breakpoints 80/63 320/189 fourth-power difference 10381283459178876
Negative test at m = 5 rejected the logarithmic margin
Small box passed, negative test gives (2, 3, 4, 5)
```

* §§3–4 use the residues of cubes at nine and of unit fifth powers at 25. The rounding diagnostic tries the two shifts at every tuple of five absolute coordinate errors on the grid $0,1/8,\ldots,1/2$. The extremum $9/16$ occurs for $0,0,1/4,1/2,1/2$. The proof for arbitrary inputs uses the larger bound $5/8$ proved in §4.
* §6 uses the two breakpoints, the constant term in the integral and the fourth-power comparison. At order five the breakpoints would have product divided by two equal to $12/(25r^2)$ with $r=27/40$. It fails the strict fourth-power comparison that works at order seven. This failure concerns the particular estimate. It is not a counterexample to the height theorem.
* §8 concerns ordinary positive bases. The diagnostic checks for equality among them with $p\le11$ and bases at most 12. By symmetry and strict increase in the base one may search $x\le y<z$. Letting the prime range start at two deliberately admits the primitive witness $3^2+4^2=5^2$. The test searches for failed leaves. It does not construct the derivation lists of §8.

No table of sampled results, theorem-prover assertion or large finite computation is part of either proof. The small checks help to detect sign, normalization and scope errors. Independent of this script, §8 gives the algorithm for the finite formal proofs and proves its correctness. The published application at [FL-W03](wiles.md) uses ordinary mathematics to show it succeeds on the specified inputs.

## FL-C02. Assembly

[combine.py](../combine.py), SHA-256 `fbe1492fda859f552db7e6e9f3dcfffde194e6099b72da89cddcb315e040d63c`, concatenates the ordered source modules, inserts the document delimiters, and checks labels and references of the forms used in this manuscript. With `--verify` it also compares the resulting bytes with an existing file. Missing modules or unmatched keys are errors in the normal mode. The `--draft` option is only for incomplete working files. For the version in [C3](../history/c3/flt.tex), run from `drafts/flt/c3`

```text
python3 -I -B combine.py --verify flt.tex
Labels 34 distinct references 27 sources 9
SHA-256 f31780c33ddaeb56ad1a81e482f6f5f148b7fc39eba1fa52fe52594d38247d2b
```

The C3 PDF was built from that source with Tectonic 0.17.0 using `tectonic -C --keep-logs flt.tex` and preloaded resources. Without a local resource cache one can omit `-C`. There were 15 pages, with no remaining missing references, missing characters or overfull boxes in the final log. The observed PDF SHA-256 was `2bbcf45dd4e85657a7b86e6dcaa78d2c6a7a4df6404606f0edc21a3ed25bd255`. PDF hashes can depend on build metadata. Only the TeX byte comparison is a reproducibility test here.

