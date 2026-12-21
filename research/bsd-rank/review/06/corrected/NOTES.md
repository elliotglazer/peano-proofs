# Proof notes for the corrected sources

The [earlier mathematical record](../release/NOTES.md) fixes the publications for the coefficient, contour, induction and conservation arguments. This note gives the additional arguments and publication matches for the revised edition. The numbers I and II below are the numbered volumes. Line numbers are those of the original reviewed edition, translated by [CHANGES.tsv](CHANGES.tsv).

## A perturbation that chooses both extremal cuts

At II 23913–23925 the supplied numerical list need only realize strict near-optimizers of the transforms. Rank-and-degree density is a sufficient alternative. For the comparison at II 24421–24427 one might try to use the supremal rank of the listed near-optimizers at each fixed tolerance. The hypothesis about the optimal value by itself does not identify that supremal rank with the supremal rank over all cuts. For example maximizing a constant objective on ranks zero and one can always return zero. The threshold parameter in the actual list removes this problem.

Fix a fibre and a threshold t. Write \(F=d-t|\cdot|\), \(a=\sup F\) and let R bound the ranks. For \(\lambda_l=1/l\) choose the first listed \(Y_l\) maximizing \(F+\lambda_l|\cdot|\) to strict error \(\lambda_l^2\). These tests require only the transform at \(t-\lambda_l\), and all their numerical data vary arithmetically with the fibre. Put \(e_l=\lambda_lR+\lambda_l^2\). The two elementary bounds are
\[
 F(Y_l)>a-e_l,\qquad
 |Z|\le |Y_l|+\lambda_l+(a-F(Z))/\lambda_l.
\]
For each fixed h apply the second inequality with \(l=h\) and \(Z=Y_m\), then let m increase. The upper limit of the ranks is at most \(|Y_h|+1/h\) for every h. Taking the lower limit over h gives convergence to a common value r. Supermodularity bounds \(F(Y_l+Y_m)\) below by \(a-e_l-e_m\). Apply the rank estimate to that join at fixed h, first choosing h large and then both l and m large. Modularity now makes
\[
 2|Y_l+Y_m|-|Y_l|-|Y_m|
\]
arbitrarily small. The modulus can be chosen by a least search in PA, with all indices and thresholds as parameters. The complete rank limit attains a by upper semicontinuity. Every maximizer has rank at most r. Its join with the limiting maximizer is a maximizer again, so is equal to the latter up to zero rank distance.

Given \(t>u\), apply the t objective to the meet of the two selected cuts and the u objective to their join. Relative to the original sum the gain is at least \((t-u)|Y_t/(Y_t\cap Y_u)|\). It must vanish. Taking \(t=-u=1+H(i)\) gives nested cuts in every entry on one joint table. The terminal pieces have rank at most \(B/t\) by comparison with the zero and top cuts. The two tails of the middle interval vanish at t in row i and are bounded by the original tails on the composite filter. This is exactly the order needed in 24.22. No rate uniform across unbounded outer thresholds was used.

For the finite check, the rank-three Boolean algebra has degree
\[
 d(X)=\sum_{j\in X}g_j+\mathbf1_{\{0,1\}\subseteq X},
 \qquad g_j\in\{-2,-1,0,1,2\}.
\]
The extra unit is supermodular. The computation uses all 125 vectors, both thresholds \(1,-1\), all strict near-optimizers for \(l=1,2,3,8,64\), and every competitor Z. The same check tests extremality after ties and inclusion in the correct order.

## Common indices and source arithmetic

A nonprincipal arithmetic ultrafilter with bounded intersection on a family of numerical codes rejects every singleton in a bounded block simultaneously. Thus the code itself is an escaping coordinate. If the image of a prefix selector is principal, carry the original length b and the selected value together. More generally, for an inner map \(f_i(b)\) depending on the outer variable, the decision on each old predicate \(A(i,f_i(b))\) is literally its inverse-image decision. The joint section after this choice may depend on b. It must satisfy the entire list of tests at \((i,b)\) on the same representatives. The construction does not give extra choices in a previously fixed quotient retaining only the image coordinate. This is why the correction places the index convention **before** forming the quotient in 14.8 and the joint bundle families in 24.21.

In the application to a finite list of variable length r, testing all r coordinates at a fixed penalty is one arithmetically given bounded intersection. When the tolerated total error is \(\epsilon\) and the absolute multipliers have bounds \(w_i\), use \(\epsilon/(1+\sum_{i<r}w_i)\) at each occurrence. A shared underlying variable uses the least tolerance of all its occurrences. Every fixed initial block of penalties is then successful on a large set. The longest successful block through the retained coordinate grows past every ground bound. No claim about external sequences is used.

## Field and tensor sources

* II 13546–13579. In the [published PA treatment of ERH](https://github.com/elliotglazer/peano-proofs/blob/public-v1.43.0/releases/v1.24.0/erh.tex#L939-L1306), LF SHA256 bd460ad1a8fa5846d7c5dcd093312ddb3f4bcd9e9674f33c3778b3dd3860a813, lines 939–1117 give variable-degree codes and integral bases, 1118–1188 the ideal operations, and 1189–1248 the finite places and local degree sum. The logarithmic normalization at both finite and infinite places and product formula require 1249–1306 as well. The coefficient of a finite valuation in the weighted sum is \(ef/[K:\mathbb Q]\) times \(-\log p/e\), as required by the ideal norm. For a complex conjugate pair the coefficient is \(2/[K:\mathbb Q]\). Replacing a wedge basis thus leaves the global degree unchanged.
* For the following table E denotes the [published existential-induction treatment of ERH](https://github.com/elliotglazer/peano-proofs/blob/public-v1.43.0/releases/v1.28.0/erh-isigma1.tex), LF SHA256 46ad9d4c40c49d5598a8083ad6f35f59177f28e33a7fcd6bec30dbf8ac2f0e0d. The old author check of the general tensor argument is the review of the finite adelic tests (`teams/11/review.md`). Its exact originating source hash is recorded in the [earlier concordance](../release/EARLIER.tsv).

| Consumers | Published E ranges | Conditions checked |
|---|---|---|
| I 8154–8175, 14235–14249, II 7113–7129, 16892–16902 | 195–246, 1380–1408, 1646–1651, 2955–3014 | With degree and discriminant one the least-common-multiple factor is \(L(n)(2+2L(n))\). The quadrature has volume times oscillation as mesh error and Gaussian tails after reserving half the exponent. The numerical conservation is for first-order \(\Pi^0_2\) instances, with the finite data already given. |
| II 16985–16998, 17142–17180, 17838, 18320–18408 | 377–508, 4116–4310, 4311–4551, 4571–4969, 7064–7088 | The closed diagrams have specified bounds and enumerable open complements. Strict comparison uses every relevant spectral point. Insertion extends a given diagram and permits joint midpoint motion. The published width and square theorem concerns dimension at most two. The higher-dimensional tests in II must establish their own cube and frame estimates. |
| II 17242–17345, 17353–17540 | 5031–5597, 5611–5674, 5685–5990, 6025–6125, 6127–6602, 6603–6799 | E first supplies the planar test with microscopic scale \(1/J\), simulation unit J and small-norm exponent proportional to \(J^2\). The cube change uses \(L=J^{d-1}\), \(V=J^d\), retaining \(JL=V\). Both \(4(J+1)^{d-1}A\) and the cutoff constants are charged before fixing J. At fixed dimension \(V/L=J\) allows \(V>100\max(h,L\log(\#\mathrm{entries}(D)),1)\). The admission induction concerns finite certificates of exclusion at an empty level. The height inequality uses a fixed nonzero rationally placed tensor and a strictly negative weighted exponent, as in E 6731–6741. |
| II 17544–17659 | 6814–7062, 7137–7230, 7232–7894, 7895–8370 | The finite square argument and the shortened permutation call have two error scales. The compression bound concerns term sets with given capacities and enabled volume. The new \(2k+1\) layers are chosen before the circuit size. The square metric exclusion is replaced by the corner test with \(b\ge k+2\). The incoming volume and separate bounds for the first enabled children remain as in the finite schedule. |
| II 17660–17741 | 7238–7246, 7803, 8374–8558, 8560–8575, 8578–8921, 8923–8977 | The capacity iteration gives \(\mathcal W_i\le U_i=rmR_i\le2\mathcal W_i\), \(D\ge e\), and \(\mathcal W_i/E\) bounded by a fixed power of h. The terminal identity in E gives the denominator and two errors at exponents \(20E,18E\). The rank bound on the exceptional term in E is replaced in II by the price bound and Lemma 23.5, which needs only \(4E\) for the two errors. Grid grouping and identity contraction are verified directly below. |
| II 18421–18638 | 9005–9036 and 9037–9262 | E supplies a supporting local price for **one** specified tensor at a time with a strict lower test. In II a product with nonnegative integral multiplicities reduces the needed linear test to a single tensor. Rounding all positive cumulative losses upward within one unit increases the sum of their positive squares by at most \(l(C^2+2C)\) at a step. A closed table of j tuples with these bounds has a \(\Pi^0_1\) existence test. Its extension gives one list by induction. The Galois transport fixes the K-tests and the scalar shifts cancel after weighting. Only the numerical approximation is transferred. |
| II 18648–18716, 18787–18848, 18993–19021, 19088–19230 | 10084–10158, 10318–10470, 10496–10526, 10582–10834, 10835–10945 | Common rates apply to unmarked arrays with pressure bounds and a common sufficiently large length. Coefficient maps at a finite place must be integral. In the linear model the intercept of a tap must be below those of the used rows and the bases must survive reduction. II uses unit incidence minors and a strict gap at zero. For the extra mask \(g(0)<0=f_+(0)\), the new mask is the first argument of E’s mask inequality. The marked form retains its two finite cutoffs. |
| II 21019, 21260–21273 | 781–806, 195–246 | The box inequality uses a strict determinant margin and a common bound on the inverse for the final rational approximation. Rounding a pair of scores to precision \(\eta\) moves each sum by at most \(2\eta\), so the transform on a cut changes by at most \(2\eta |X|\) even at ties. |

These comparisons identify the results imported from E. They do not attribute the variable-dimensional price theorem, multiple-target choice or the recovery argument to that publication.

### Grid substitution in 23.7

In the original count, r cells each contain \(T/r\) factors and each factor has p pairs per axis, so there are \(E/(kr)=pT/r\) per cell on a given axis. For a structural \(C_0\ge1\) bounding \(N_c/R_i\) choose the least power of two \(q\ge1+2kC_0\mathcal W_i/E\). Then
\[
 (q-1)E/(kr)\ge 2C_0\mathcal W_i/r\ge C_0mR_i\ge mN_c.
\]
A cell can draw every needed identity on a single axis without a repeated pair inside the cell. Different borrowers can use one pair in series. In axial order between terminal bits L and R, with events numbered \(0,\ldots,n-1\) and owner u, the unique list of connecting bits consists of \(u+1\) copies of L followed by \(n-u\) copies of R. There is no relation between the two owner pins. This proves the substitution without an additional multiplicity. The array construction at II 17666 serves as attribution. The counting and contraction argument does not require a theorem from that reference.

Since \(\mathcal W_i\ge E\), \(q\le C_1\mathcal W_i/E\) with \(C_1=2+4kC_0\). For each prescribed dimension the occupancy cost of all grid merges and fixed dyadic mergers is \(O_k((1+\log_2 h)^2)\) bits and fits \(\log_2 T=(\log_2 h)^4\) at every prefix after increasing h. Thus the dyadic grouping divides the current cell count. Choose \(L_0>\max(8,16kMC_1)\) first. The final saving is at least
\[
 \frac{1}{2ML_0 C_1}-\frac{8k}{L_0^2}>0 .
\]
All these constants may depend on the dimension determined at the previous induction step. No uniform ordinary value for all dimensions is required.

## Scope of the source comparison

The [corrected review](REVIEW.md) records the exact uses and the [earlier one](../release/REVIEW.md) the common hypotheses. The published extension statement for the auxiliary collection levels is [Sun, §2](https://doi.org/10.1017/jsl.2025.15). The numerical and parameter-diagram arguments use [Patey and Yokoyama, Theorem 7.4](https://dspace.jaist.ac.jp/dspace/bitstream/10119/16703/1/24551.pdf#page=26) at the stated tilded class. In the path proof one tests an entire bounded block for one fixed existential formula before proceeding to the next ordinary requirement. No oracle for arbitrary formulas is introduced. All new arguments occur in the corrected sources themselves. The earlier supplement is separate and is not required as a numbered section of these volumes.
