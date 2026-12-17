# Finite diagnostics

Use Python 3.9.6 as checked, standard library only. Run from this directory in the research layout. The two paths starting ../../../pe/ in inventory 02 denote the preceding Peano releases, also identifiable by digest in the archived research copies. All checks explicitly raise on failure and use no Python assert statements. Exact stdout is stored alongside each script.

```sh
set -e -o pipefail
shasum -a 256 -c SHA256SUMS
shasum -a 256 -c notes/inputs-01.sha256
shasum -a 256 -c notes/inputs-02.sha256
for name in binary fifth weights
do
    python3 -B "checks/$name.py" | cmp - "checks/$name.txt"
    python3 -BO "checks/$name.py" | cmp - "checks/$name.txt"
done
```

* [binary](checks/binary.py) and [output](checks/binary.txt) use integer Walsh transforms. They check plane, affine and transverse multiplicities through six sites. They test all 256 two-site tables and fixed lists of 96 and 24 tables at three and four sites, including both signs of the affine pairing and the one-table Cauchy step at 3/5. Independent signs and uniform even parity have the same pair data but fourth moments 40 and 64 for the sum.
* [fifth](checks/fifth.py) and [output](checks/fifth.txt) check totally isotropic row pairs, complementary projections, pairing counts, the rectangle cost exponents through 100, all 4096 splits of a twelve-coordinate example, crossing Hamming counts and the two-dimensional dispersion example. The latter gives 396 exact tuples and 124 nonzero defect matrices. Defective variants include ignoring cancellations, restricting to signed distance and using the signed-permutation argument over the field of thirteen elements.
* [weights](checks/weights.py) and [output](checks/weights.txt) enumerate all normalized nondegenerate phases of order below eight. Machin's identity follows by doubling twice and subtracting the angle of tangent 1/239, giving tangent one in the first quadrant. Alternating rational bounds give the indicated decimal interval for pi. Reduced cosines use a degree 24 Taylor sum with error at most 4^26/26! plus the pi interval width. The tests classify the exceptional groups, compare the exact quadratic coefficients and minimum, and check that omitting the fluctuation reserve fails as a scalar inequality. The cyclic group of order four prevents a uniform gain of 1/6.

These are supplementary regressions. The paper proofs and linked notes give the universal arguments. The programs use no external data, timing assumption or floating-point comparison.
