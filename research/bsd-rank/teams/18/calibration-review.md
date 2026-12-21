# Supplement on finite calibration

## Protocol A author verification

The author checked the deductions, the fit to the specified inputs in proof.tex, the cited manuscript passages and the exact arithmetic examples below. The supplement is an independent section, suitable for placing immediately after proof.tex. No independent review, Lean elaboration or external verifier was used.

The resulting arithmetic statement is conditional. Finite data satisfying the comparisons supply the indicated part of calibration in IΣ₁. The formulas have variable rank, number of widths, mesh sizes and spectator count. The claims do not show that such data exist for the elliptic curve construction. In particular the estimate on sections requires actual access to calibrated flags, and the two arguments on spectator tables make different assumptions.

The checked files and SHA-256 values are

| File | Digest |
| --- | --- |
| calibration.tex | 5d0371f944b178a33abec85c356fb558c5141c005d9ed4a8b3f01581e96fec4d |
| calibration-check.py | 71cff7f06e3f327cde9a48ad4098acc5e5d3bbe86fa37bb4bba9db0f9337fa91 |

## Sources and exact uses

The [rank manuscript](https://github.com/openai/math/blob/82134501e62799757b9ca899d24403885c3dd1bf/preprints/The-rank-conjecture-of-Birch-and-Swinnerton-Dyer-for-elliptic-curves-over-Q-December-19-2026/build/main.tex) has commit 82134501e62799757b9ca899d24403885c3dd1bf and blob c50b8621861f5092a883d128f2f4329b4634424b. The local file rank.tex has SHA-256 33437e01115c5b6f81786e65a67433ca1b64ab059ff4c67d4d86c719ce9594be. There are no additional external dependencies for the finite arguments. Row permutations are proved by explicit alternating cycles.

| Source lines | Use and remaining condition |
| --- | --- |
| 37038–37065, 37155–37229 | Calibration targets and interpolation. The supplement provides implications for the lower bound on sections and the anchor terms. It leaves global lifting, insertion symmetry and stability under the added penalty open. |
| 41506–41526 | Scalar minimum and vertical plus marker coordinates. The full minimum formula is unnecessary for the two targeted lower bounds. One supporting inequality at the identified model point suffices. |
| 41528–41616 | Bounded exchange and contraction. The supplement proves contraction from modular lengths. Exchange height, subbundle admissibility, graph cost, cap loss and identification remain inputs. |
| 41617–41739 | Comparison of shears by bounded exchange and interpolation. b18:exchange requires the actual truncated distance and one tail radius. b18:three uses three nonsingular forms, two graphs, one intermediate lower bound and one final upper bound. |
| 41741–41883 | Width partition and perturbation. b18:width needs two partitions of a common width per ordered pair for each listed score tilt. b18:tangent uses only affine partition comparisons. The direct sum and scalar losses must be measured on the same optimizing cuts. |
| 41884–41994 | Depth and last placement. The prefix and incidence tests give an explicit radial splitting error. b18:sections then uses a measured transfer loss from the selected critical flag. The argument does not derive a modulus converting approximate depth to placement. |
| 41996–42059 | Spectator tables. b18:routeanchor tests two losses separately on actual flags, for the table permutations that the proof uses. b18:cyclic requires only swap and rotation on optimized costs for the specified penalty list. The latter closely matches the manuscript's observables. |
| 42061–42111 | Anchor support, normalization and application. The manuscript takes a limit over penalties and uses lower semicontinuity. Both finite arguments instead return a nearby admissible representative and a support bound for arbitrary tested competitors. |

## Research notes and checks of the argument

1. Replacing a motion by a constant insertion is delicate. A small difference in truncated mean allows a large squared discrepancy on a rare set. Applying the triangle inequality immediately would lose the objective. Clamp both centers against the low-height competitor first. A common order interval of radius k bounds the score differences in the two-flag table by 2k. Thus the middle squared discrepancy is at most 4k² times the truncated mean. The remaining reference tail must be controlled for the chosen graph. Assuming an unrelated fourth moment for unshifted scores would not justify this step.

2. The line at fixed first column is diagonal after one common coordinate change. A displacement B in the off-diagonal entry permits a vertical weight u=B²/a and insertion z=a/B fixed before the horizontal coefficient h is made small. The product (u/a)z² equals 1, giving exactly the desired gradient. The small positive last determinant incurs no limiting comparison. The relation v^m t'' = (t')^(m+1) gives the actual interpolation fraction. The upper estimate on the last inserted form is crucial because t'' can be extremely small. A bound growing with the log determinant would leave an uncontrolled term after interpolation. The input must guarantee rcA plus the stated precision for this particular form.

3. For widths with very large ratio, a naive common multiple or a density argument obscures the required sizes of the radix decompositions. Removing one full piece before taking the remainder keeps the remainder between one and two copies of the comparison unit b₁. The two partition errors use 2δ per total width and the removed mass costs less than δ. An affine tangent at the reference fraction is only a lower support for the quadratic score. To transfer the quadratic maximum in the reverse direction one needs also the tangent at the maximizer of the other width. This explains the list of tilts. Once they are included, 6δ plus the affine deficit bounds the quadratic gap.

4. A length comparison alone cannot make cuts close. The join must have small deficit too. Modularity then turns the join fraction bound into a leakage bound. For depth, comparison of total weighted sums alone also fails because excess on high frequencies can cancel deficits at earlier cells. The prefix lower bounds, each with its own permitted slack, rule out this cancellation by summation by parts. The denominator is the smallest reciprocal frequency, which must be retained in the accuracy request.

5. For the stronger anchor estimate, start with n rotated competitors. Applying a permutation in each column makes all rows constant. Grading gives an average upper bound for total height and squared distance. Cauchy converts the constant supports into one support for the original table. For the upper bound the inverse permutations start with constant recoveries. Selecting a row of small height and independently selecting another row at small distance would fail. Instead choose a row minimizing the weighted sum. Padding by zero tables costs less than twice the per-row errors. The alternating-cycle construction avoids a linear number of sequential exchange losses, even if n is not a power of two. This proof requires rotations acting on actual admissible flags. Equality of the optimum under permutations alone does not imply this hypothesis.

6. If only the optimized objective is available, the cyclic bit argument incurs two swap errors per digit. The test list includes the zero-filled restrictions of the rows. The range of penalties needed for support runs from K₀ through the first doubling past K₀²/δ. At distance zero the last penalty already gives a finite error. Distances above 1 use nonnegativity, and K₀=0 is separated before division. For recovery there is one additional large penalty. Increasing the penalty forces a smaller metric error in the upper tests, and the constant upper bound must be checked with that penalty included.

7. Normalization matters for the final arithmetic statement. At |u|≤Ce the constant K₀ may be chosen as 2rcv C²e². Consequently the average support loss after dividing by e² and multiplying by Λ is small only with control of ΛeD₀ and the separate precision losses. A cap bound of size 1/e on normalized distances would not suffice on its own. This is why the supplement states a bound with a variable D₀. The support is used for the center and the two recoveries have absolute height errors for the weighted target terms in proof.tex at lines 457–461. The section strong inequality is the input at lines 848–858, after including the independent benchmark comparison.

## Explicit distance and precision for the sweep

The response estimate supplies the needed distance when the metric tests include the anchor. Assume the following specializations of proof.tex lines 311–324, 619–645. In normalized scores, the mean discrepancy of the return mask from πₐZ and the discrepancy of the center mask from πₐY together are at most K⁻²⁵. Specialization contracts distance and the original anchor distance is at most twice the horizontal one. Then the unscaled mean return distance is at most 2e(d(Z,Y)+K⁻²⁵). In the single-slot case b d(Z,Y)≤2H+K⁻²⁰ with H≤K. In the simultaneous case d(Z,Y)≤K⁻²⁵. Both allow D₀=8K/b since b=K¹⁶. This argument uses the response objective and the two metric tests. It has no dependence on the final anchor support bound. Compare the manuscript at lines 37882–37950 and 38704–38715.

For example let A=rcv C², so K₀=2Ae². As Λ≤2b, the normalized weighted lower loss from b18:cyclic is at most 48AKe+5bδ/e². Choosing e≤K⁻⁶/(100(1+A)) and δ≤e²K⁻⁵/(10b) makes that loss at most K⁻⁵. The same bound covers the exchange version if E_H+K₀√E_D≤δ. For each input recovery one may take distance at most eK⁻²⁵ and the same height tolerance δ in the lemma. Its lower loss is bounded by the same estimate. For the upper loss, the additive 2δ costs at most 0.4K⁻⁵ after weighting. The factor 1/χ can be handled, for example, by requiring (1/χ−1)≤K⁻⁵/(4b(1+A)), since p≤Ae² and 2δ≤e². These tolerances leave room in the aggregate error budget K⁻⁴ for the other tests. If a more precise recovery is needed to replace a squared distance at the full cap, use the larger penalty for that recovery. The existence and simultaneous compatibility of the listed geometric estimates are separate requirements.

## Arithmetic and regression checks

All combinatorial proofs use bounded induction on coded lists and primitive recursive iteration, including the alternating cycles and the descending recursion on h with N=2^h. The grid argument needs admissible nested cuts. Exact rational lattice maximization works for supplied finite lattices with the stated supermodular scores. Replacing all scores independently by nearby rational numbers can destroy supermodularity. The supplement explicitly requires a preserving approximation or suitable nested near-maximizers. The sources of uniform arithmetic bounds for the legal geometric optimizers remain open.

The calculation used `calibration-check.py`. The following checks passed.

| Check | Cases |
| --- | ---: |
| Every permutation at 1, 2, 4 and 8 rows | 40,347 |
| Padded cyclic shifts for all n from 1 to 41, checking the same matchings for all columns | 861 |
| Bit restrictions with a bounded nonadditive perturbation of the cost | 183 |
| Two comparison widths and the remainder bound | 500 |
| Weighted prefix summation and terminal excess | 500 |
| Three row forms with positive rational parameters | 500 |
| Tangent and leakage inequalities for finite subset lattices | 150 |
| Dyadic penalty choices over variable K₀, δ and distance | 1,300 |

The supplement has 11 labels and 9 internal references. The check verifies unique labels across the two fragments, resolves all local references and checks braces, groups and environments. The main check.py also passed again. These tests are small regression checks separate from the proofs.
