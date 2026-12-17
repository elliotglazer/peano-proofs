# Binary transfer and the small Weyl case

17 December 2026. Protocol A review record and original research notes. This directory covers the binary square problem in the [second joined draft](../join/drafts/02/ordered-squares.tex), SHA-256 `8056fc1fd70e2192dc9d3042e2f73b2736c66fee62c737fe45c80aec00130abb`, with its [source map](../join/drafts/02/ordered-squares.tsv) and [input digests](../join/drafts/02/inputs.txt). Only the portions specified below are reviewed. These checks support the selected binary strategy. They do not prove a general lift preserving arbitrary joint moments.

## Findings and scope

* **HE-01–07** give a [counterexample](obstruction.md) to transporting arbitrary joint binary loop moments by additive powers of the same phases. A bounded binary indicator can give a negative value after such a formal edit. The example survives grouping and has a deterministic finite approximation. It has nonzero pair correlations, and its cyclic projections have atoms.
* **HE-08–10** of [the mathematical review](conditioning.md) test the earlier sampling and counting reductions. **HE-11–15** review the partial singular-vector argument, including a sparse active-set example refuting the use of only terminal smallness. **HE-16–17** give a covariance regularization and a check on the window comparison. The HE-17 working digest can be reconstructed as specified in HE-21.
* **HE-18–20** review the shorter transfer induction, covariance comparison, binary probe, spectral selection and arithmetic interpretation. **HE-21** checks the changes to the joined version and the final use of these estimates. The rational-array form of the induction is explicit there. The proof takes the singular-value subsequence before its window schedule, then applies that schedule before selecting a small-drop interval. A wording point about this order in the concluding summary was reported.
* **HE-22** checks the cyclic input, including dependence on the size of the prescribed patch and use of the two-list comparison. This check takes the balanced-selection theorem as input and verifies its hypotheses in the affine case. The atom estimate rules out exactly the pointwise Fourier maxima in the subsequent Gaussian argument.
* **HE-23** gives finite diagnostics for the cut normalization, the partial trace comparison and block diagonals over a nonhomogeneous refinement. The first-stage density audit is [separate](../pilot-audit/README.md).

I found no remaining mathematical objection to the reviewed implications from the specified hypotheses in these versions. The intermediate negative controls target hypotheses or shortcuts that are not used in those implications. This is a paper-level check of the indicated arguments. The full positive-density conclusion also relies on the other sections of the joined paper.

## Reproduction

The proofs in the notes use only the mathematical calculations there and the linked project sources. Both diagnostics use the Python standard library with exact arithmetic. Run them in this directory. Neither program supplies theorem inputs.

```text
python3 -B obstruction.py | diff -u obstruction.txt -
python3 -B weyl_controls.py | diff -u weyl_controls.txt -
shasum -a 256 -c SHA256SUMS
```

The [manifest](SHA256SUMS) binds all files of this complement. External module versions, including earlier proposals, are identified in the mathematical review.
