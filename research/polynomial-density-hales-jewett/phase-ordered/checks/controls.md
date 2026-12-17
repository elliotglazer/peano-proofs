# PO-Q · Reproduction and finite controls

17 December 2026. No computation is essential to the mathematical argument. These finite controls exercise boundary conditions, explicit hypotheses and rejected shortcuts. The programs use the Python standard library with exact integer and rational arithmetic, and no random inputs. They use exceptions for failed conditions. The build checks syntax and local cross-references only.

## Reproduction

Run the following commands in the phase-ordered directory with the sibling sources at the versions in [INPUTS.sha256](../INPUTS.sha256).

~~~sh
export LANG=C LC_ALL=C PYTHONDONTWRITEBYTECODE=1
shasum -a 256 -c SHA256SUMS
python3 checks/finite.py
python3 checks/interpolation.py
python3 checks/cubic.py
python3 checks/fourth.py
sh checks/replay.sh
~~~

[replay.sh](replay.sh) reruns these four tests, checks the stored plain-text outputs byte by byte and compiles [reader.tex](reader.tex) with the project preamble and the two common inputs plus the weighted consumer. It uses Tectonic 0.17.0 with its cached TeX bundle. Set TECTONIC_CACHE_DIR to a populated Tectonic cache if working outside the original setup. Python 3.9.6 was used. The [recorded replay](replay.txt) shows all matches and a 17-page reader with no detected missing references, TeX warnings or bad boxes. The reader uses abbreviated bibliography entries for R37 and the initial project note. The release manuscript has its own bibliography. Only the raw diagnostic outputs are required for exact comparison. Build byte counts may vary with font or typesetting changes. The arithmetic programs run independently of the reader.

All scripts, current inputs generated within this directory and their deterministic outputs have hashes in the top-level [manifest](../SHA256SUMS). Earlier outputs from the first three-program run and the initial local basis check are in [D04](../drafts/04/checks/). The final script makes explicit the affine expression in the negative local test and adds the fourth-power mixture program. Outputs for unchanged tests matched on replay.

## PO-Q1 · Components and marginal controls

[finite.py](finite.py) and [finite.txt](finite.txt) implement PO-C, PO-I, PO-P, PO-B, PO-L and the first bound in PO-D on small instances.

* For d from 2 through 5 and four actions, enumerate orbit representatives with all sites present and independently count fixed strings on permutation cycles by inclusion-exclusion. For each n from d through 8 verify the binary incidence rank at every single star and every proper interior. There are 16 action profiles and 7,864 proper-interior checks. Deleting one star column loses rank in each of 1,180 checked individual blocks.
* Enumerate the full graph at ordered squares on 3 and 4 sites, symmetric squares on 4 sites, and symmetric and cyclic cubes on 3 sites. Connected-component union along every legal edge recovers respectively 27, 729, 1, 53 and 107 records. Unrestricted toggles change records outside exactly the forbidden cases. For each possible prescribed proper interior, count the word preimages of each record and verify the dimension, the all-zero extremal mass, and the expectation and variance bounds for unrestricted top common bits. The nonconstant component sizes are genuine and preclude a literal equal-mass reading of the original concentration input.
* For the six \((n,d)\) choices listed in the output, enumerate every ordered independent binary list. Count nonzero kernel memberships directly, test the conditional rank law omitting the full vector and reject the unmodified denominator on proper vectors when \(n>d\). Check the singleton cancellation condition.
* For eleven independent fair bits exclude the all-zero product assignment. The excluded mass is below the two-coordinate criterion from PO-P. The odd-parity law supplies all 66 one- and two-coordinate marginals exactly. Plain conditioning biases the first bit to \(1024/2047\). Excluding the entire 00 cylinder on two bits forces failure of that marginal and is above the threshold.
* Test the growth inequalities from PO-B for u=192 through 1024 by integer powers and integer square roots, including the degree-one budget. The base comparison fails at u=32. Power comparisons bracket the binary entropy thresholds. The proof for all larger values uses the ratio calculation in PO-B.

## PO-Q2 · Fibers and trit interpolation

[interpolation.py](interpolation.py) and [interpolation.txt](interpolation.txt) import bit, orbit and exception utilities from finite.py. They exercise the second bound of PO-D and all parts of PO-T and PO-U.

* The four small nonsymmetric-square or higher-dimensional cases from PO-Q1 are tested at every proper interior, with all prescriptions of lower coordinates and the first bits on every top support having no properly mixed subset. Direct records are distinct throughout each resulting subcube, the size is exactly the predicted power, and the variance bound holds. The output also counts collisions exposed by omitting an eligible first-bit fixing.
* For moduli 2,4,5,9,12, transform all four-coordinate tables on 00,01,10,11. Verify the integral inverse and degree equality directly. The mixed-orientation indicator fails a degree-one affine test, even modulo 2. On three pairs and two loops at moduli 2,4,5,9 the degree inferred from the tensor coefficients is compared with actual subset inversion over the entire cube and separately on every component. The 16 explicit coefficient lists per modulus use varying cutoffs and require no sampling.
* For one through six records, enumerate every trit list and every interpolating weight threshold. Verify exact integer interpolation and moments. A separate bitwise interpolation tests a sign and all mask coefficients. At every pair and loop word whose trit list is in the prescribed range, it gives the exact Walsh value. At six records this verifies 139,264 combinations of thresholds and words with two free loops. Counting basis products by free factors, mixed factors and degree checks po:count over 3,764 triples of cutoffs for r up to 8.
* The upper bound uses exact identities throughout. A wrong reduction from the local pair basis to an affine mixed-orientation indicator would be detected by the modular negative checks.

## PO-Q3 · Cubic comparisons

[cubic.py](cubic.py) and [cubic.txt](cubic.txt) implement the separately scoped PO-X1 through PO-X4 in [the projection note](cubic.md). The earlier test in [D03](../drafts/03/checks/cubic.py) did not yet include the extra Jensen and auxiliary coefficient checks.

* Grow all binary subspaces, compare their numbers with the independent-basis count and compute mask coefficients by subset inversion. For \((k,d)=(3,2),(4,2),(5,2),(5,3),(5,4)\) classify all distinct pairs by graphs on the symmetric difference. The graph calculation is independently compared with the masks, spans and intersection dimensions. Collisions and single-coefficient ambiguities actually occur.
* Compute the full unnormalized Walsh transform on word spaces of 64, 1,024, 16,384 and 32,768 words, with seven indicators per space. Check inversion, Parseval, the cubic, exact split of the fourth moment, both upper estimates, the joint centered identity at exact and slightly perturbed centers satisfying the lemma conditions, and the Jensen comparison. The hyperplane example realizes the stated growing ratio.
* The separate rank-one orthogonal projections use \(t=2,4,16,128,1024\), ending with squared error \(2048/9427977\) and fourth moment exceeding 300. The noisy recovery examples test \(d=2,3,4,6\) and \(\kappa=1/8,1/31\), evaluating all scalar calibration and product bounds by rational inequalities without expanding the huge tables. The invalid conditioning case would instead give a zero right-hand sum.

## PO-Q4 · Joint quadratic checks

[fourth.py](fourth.py) and [fourth.txt](fourth.txt) use the exact subspace and transform utilities from cubic.py. At k=2,3,4 there are 274, 28, 64 explicitly generated tables including repetitions, all signs at k=2 and the exceptional hyperplane examples. The script checks each table's affine-square identity pointwise after transform, the distinct frequency sets and split costs, then checks 7,672 specified mixtures of three chart sizes, 4,735 with \(-1<m\le0\). It verifies the Jensen comparison, the located residual, a weighted Cauchy inequality for the three frequency classes, the rational branches of the gain calculation and the exact endpoint margin. See PO-X5. The test does not simulate a limiting random kernel or use any approximate uniformity assumption.
