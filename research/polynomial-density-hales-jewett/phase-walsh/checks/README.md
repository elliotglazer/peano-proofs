# PW. Finite diagnostics

Run from phase-walsh with CPython 3.9.6 as used here, standard library only. The objective is reproducibility of finite examples, controls, and numerical constants. The manuscript derives all statements independently of the output.

```sh
set -e
out=$(mktemp -d)
for suite in walsh phase cut density
do
  python3 "checks/$suite.py" >"$out/$suite.txt"
  cmp "$out/$suite.txt" "checks/$suite.txt"
done
```

* [Walsh program](walsh.py) and [output](walsh.txt). P1 enumerates truth tables up to the displayed dimensions, computes zero sets, tests both sampler perturbations, minimal spaces and second weights. P2 evaluates the degree coefficient both by face summation and determinant. P3 counts all tilings in one small spread problem and rejects a repeat. P4 enumerates common exteriors and actual orbit masks for eight listed inputs and two further subgroups. P5 separates the wrong loop, orbit, independence, rank and exterior conventions. The input list in the script fixes the exact ranges.
* [Phase program](phase.py) and [output](phase.txt). Q1 enumerates all normalized exponent tables modulo 3 or 4 for the indicated finite groups, with degree through four computed by repeated arbitrary differences. It checks the disk and equality by integer arithmetic. Q2 separates cyclic index four, failure of subgroup structure and the degree-one exception. Q3 checks the alternate six-term relation and exceptional ordered pairs in three blocks. The exponent-table check is the slowest diagnostic.
* [Cut program](cut.py) and [output](cut.txt). J1 checks the expansion of the eight-word quadratic observable modulo cyclotomic polynomials for nondegenerate cyclic inputs up to order 16. J2 enumerates the full eight-entry sign cube. J3 tests the threshold and exact order-five value, including its failure of sign positivity. J4 rejects mere pairwise centering for diagonal deviations. J5 checks the alternate four-site Galois detector, and J6 checks the higher-order imbalance inequality at the rational inputs in the script, including a failed quadratic specialization.
* [Density program](density.py) and [output](density.txt). D1 uses all tables on two sites and deterministic selections at three and four sites. It evaluates the transforms over the full word cube and tests the location of the second power, the Jensen lower bound, and both Cauchy estimates. D2 tests the lost mean coefficient and the need for the constant mode between realizations. D3 enumerates all sums of two full masks through five sites, measuring ranks on every suffix and checking all predictions when the rank is preserved. D4 gives a long tail where rank loss defeats the unqualified prediction rule. D5 tests ordered prediction probabilities and failure of an earlier-bit conditioning. D6 proves the numerical comparison for the relaxed gain independently with rational arithmetic.
* [Exploratory search](../notes/initial-search.py) and [historical output](../notes/initial-search.txt). Run `python3 notes/initial-search.py`. This optional search through small integer vectors uses ordinary binary floating arithmetic. Reassociation of sums can affect final digits. It motivated the parity vector, which is checked exactly by J1–J3 and the manuscript. It is not used to certify a global optimum.

Files and outputs are bound by the [module manifest](../SHA256SUMS). The additional article driver, combined TeX and PDF are managed by the enclosing release. Local build directories are excluded here.
