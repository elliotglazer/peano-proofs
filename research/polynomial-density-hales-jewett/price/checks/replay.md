# Replaying the finite checks

[Guide](../RESEARCH.md) · [Ledger](ledger.md) · [File hashes](../SHA256SUMS)

## PH-C00. Reproduction boundary

The proofs use elementary formulas and inequalities. There is no essential computer search or trusted software calculation. These checks exercise fixed small cases and deliberately invalid alternatives. They cannot establish general estimates in variable dimensions.

Run the following in the supplement directory with CPython 3.9 or later. The author runs used Python 3.9.6 and only its standard library. Both second runs were compared with the recorded outputs and agreed exactly.

```sh
python3 checks/check_binary.py | diff -u checks/check_binary.out -
python3 checks/check_hierarchy.py | diff -u checks/check_hierarchy.out -
LC_ALL=C shasum -a 256 -c SHA256SUMS
```

## PH-C01. Binary and joint checks

[check_binary.py](check_binary.py) has SHA-256 ffaf6ac5a89652bf9aaf06f01ae3793b8d53dfba476652bc774d69b103ba8a6c and its [output](check_binary.out) has SHA-256 aeb68f7fbdce928ea063b979c210ccc8e051c3e29216f8af2aaac99f7ec44281.

* The finite effect identities of PH-V02 are checked for h=2 and h=4, with and without the computational branch. The matrices use scale eight and the fourth roots are the exact Gaussian integer units. All intermediate real and imaginary components are small integers. Six corrupted cases exchange the signs or erase the common readings. All six are rejected.
* All 256 three-cube subsets are checked against (C) by counting directly from the bits. The smallest slack is zero, attained 13 times. The 4096 entries of the anisotropic order-four Gram are computed by averaging the sign product and compared with the difference formula. All rank-one and alternating averages and all 64 PSD sign inequalities agree with §§8–9.
* The residue control on order five checks the counts and the rational squared-size comparisons for PH-F03. The program also checks the slope equality and the exact endpoint arithmetic. It does not evaluate irrational Gauss sums numerically.

## PH-C02. Grouping, the exterior cap and scaling

[check_hierarchy.py](check_hierarchy.py) has SHA-256 a3c840624bbabb04f82c97e9964eff1af6558c3667da4395885c4d544172df37 and its [output](check_hierarchy.out) has SHA-256 fb0f1ddd07a92fb7e1c8896432731b2b69c89ab1073187007bca4d364410fea0.

* For cyclic orders d from 2 through 5, use every linear shift of the refinement with numerator x²+(d mod 2)x and denominator 2d. In the signed two-block computation the scalar roots, decorations and site labels are fixed by the program. Check all 27 signed symmetric changes with sizes 2d and 4d. All 378 comparisons agree. Perturbing the sizes to 2d−1 and twice that size produces 322 disagreements, as expected when the torsion divisibility is lost.
* Enumerate 456 finite likelihood distributions for the estimate (E2). A single independent likelihood takes values 0 and R with mean one, for R equal to 2, 4, 8 or 16. Candidate counts range from 2 to 39, with three cutoffs. The cap, mass and squared-error inequalities hold by rational evaluation of the binomial law.
* For an event of probability one third independent of all tested bits, each nonempty product of normalized disjoint empirical probes has mean one third. This tests the normalization of (P1) before using any pair-avoidance condition. All 80 small exponent tuples reject the proposed unit-mass comparison.

## PH-C03. Article builds

Use Tectonic 0.17.0 with its TeX bundle containing amsart, mathtools, amssymb, hyperref, geometry and Latin Modern. The timestamp settings below reproduce the checked archival PDF bytes with the bundle used in the review. If the resources are already provisioned, the builds run without network access.

```sh
mkdir -p build
SOURCE_DATE_EPOCH=1797506615 tectonic --only-cached --outdir build binary.tex
SOURCE_DATE_EPOCH=1797508230 tectonic --only-cached --outdir build integrated.tex
cmp checks/binary.pdf build/binary.pdf
cmp checks/integrated.pdf build/integrated.pdf
```

Both builds and byte comparisons passed on a fresh output directory. A changed TeX resource version or timestamp can affect the PDFs without affecting the mathematical text. The precise included inputs and outputs are listed in the manifest. These local builds do not verify the later assembled article.
