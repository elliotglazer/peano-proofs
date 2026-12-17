# PAL · Reproduction record

17 December 2026 UTC. These are exact finite diagnostics with standard-library Python 3.9.6. They do not constitute a proof by computation. The arguments in the TeX modules are independent of these results. [units.py](checks/units.py) represents Gaussian rationals by pairs of rational coordinates. Every check raises explicitly on failure. Ordinary and optimized runs reproduced all seven stored outputs exactly.

Use this directory as working directory. In a shell with pipeline failure propagation, the replay is

```sh
set -e -o pipefail
shasum -a 256 -c SHA256SUMS
for file in notes/inputs-0*.sha256
do
  shasum -a 256 -c "$file"
done
cmp notes/scales-01.sha256 ../../phase-root/log/drafts/01/scales/INPUTS.sha256
for mode in -B -BO
do
  for test in scales summable rounding dictionary predict density chart
  do
    python3 "$mode" "checks/$test.py" | cmp - "checks/$test.txt"
  done
done
```

The four inventories refer to preserved sibling inputs or the unchanged R38 sources, using paths from this directory. The historical integrated inventory instead uses paths relative to the parent project root, matching its recorded copy in the integration drafts. The preserved TeX of that integration remains the reproducible input if a later live path changes.

| Program and output | Tested inputs and purpose |
|---|---|
| [scales.py](checks/scales.py), [output](checks/scales.txt) | Dyadic discontinuities, exact expectation and bin comparisons, scalar identities, the earlier tangent budgets through degree 39, and suffix sampling coefficients. Includes witnesses against monotonicity and convexity of the cost. |
| [summable.py](checks/summable.py), [output](checks/summable.txt) | Final indicator-form recurrence through degree 38, 300 contact tests, and 12 successive powers. Detects the omitted square contribution and the insufficient unchanged denominator budget. |
| [rounding.py](checks/rounding.py), [output](checks/rounding.txt) | Both row-moment branches for all cuts of three through five sites in the given examples. Nine positive tests include exact enumeration of weighted sign masks, six with nonzero failure probability within the proved bound. Invalid variants omit bias, omit the squared error, or omit centering. |
| [dictionary.py](checks/dictionary.py), [output](checks/dictionary.txt) | Uniform separator law at \(4\le k\le10\), truncated mixtures and residue filters, Gaussian palette cells and Möbius inversion of degree-two through degree-four derivatives. A single cell containing two distinct square roots fails. |
| [predict.py](checks/predict.py), [output](checks/predict.txt) | Frame conjugation, weight and squared-error computations on a full small branching tree, held-out set symmetry, all hypergraphs at three small sizes, and joint polynomial interpolation. Includes counterexamples to reversed conjugation and the unit variance coefficient. |
| [density.py](checks/density.py), [output](checks/density.txt) | All plane-sum masks through five sites, exact suffix ranks and predictions, full-suffix sign tests, fourth-moment localization examples, exact numerical margins from the earlier density argument. Prediction across rank loss and removal of the constant are specifically challenged. |
| [chart.py](checks/chart.py), [output](checks/chart.txt) | A table with integer values from −2 to 2 divided by two on an ordered four-site square, with two sites retained in a three-site chart. Exhaustive Parseval and overlap tests, alternating matrices through six sites, the chart mass margin, 198 biased-column convolutions and 169 grid counts. Independent and copied exteriors give unequal masses. Omitting the first interval reverses the needed sign on the next interval. |

[The first rounding diagnostic](drafts/01/rounding.py) is retained as historical input. Its five-site case at parameter 2048 failed the stated premise \(e\le2^{-12}\). The current program retains that failed case as an explicit rejection and uses parameters 4096, 8192 and 16384 for its full positive sweep. This historical input is not one of the seven replay programs.

## Typesetting checks

Tectonic 0.17.0 with a populated standard cache gave clean builds for both extracted readers. On the original machine the shell commands were

```sh
mkdir -p build
export SOURCE_DATE_EPOCH=1797490800
export TECTONIC_CACHE_DIR="$PWD/../../../integration/amend/cache"
tectonic --only-cached --keep-logs --outdir build reader.tex
tectonic --only-cached --keep-logs --outdir build reader-chart.tex
shasum -a 256 build/reader.pdf build/reader-chart.pdf
```

The cache path is machine-specific. A populated Tectonic cache can be substituted. The historical PDF digests were

* [Scalar and rounding reader](reader.tex) `24331154379755878f2a99cea359f136da8aaacac5e7b6883ea4e2f4d1b50102`.
* [Chart reader](reader-chart.tex) `8255198c29c439d53b3fbfd0cfdf1fe33891065bc2aa6df186fbca3dd5602f28`.

The independent integrated build used the assembly program of digest `b0aedab23182cb058352daf02c734c9beb78f253299f78c5d5a28c06c2c8c81c` from the live integration location at that time. It produced the [frozen assembly](../../phase-root/log/drafts/01/scales/scales.tex) with SHA256 `6e52352b43176108d6c14a55980df66f7cf6f5c85e835dc84caed3d13e5a9d1d` and 25 modules, 115 labels, 249 references and 28 citations. With the same Tectonic flags the PDF digest was `64827074666bcffb46df325fb0f97fafeba16de5a3c6c1662c98fb7df801869e`. There were no unresolved references or overfull boxes. The PDF hashes document those builds, not a claim of binary reproducibility on other machines. The scratch cache, build outputs and tools are excluded from the component manifest.
