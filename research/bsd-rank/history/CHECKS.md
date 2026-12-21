# Computation and reproduction

**Historical record for the drafts dated 20 December 2026.** [Scope and editing](GUIDE.md) · [Inventory](VERIFICATION.md) · [Versions](VERSIONS.md) · Evidence hashes (`inventory/evidence.tsv`)

The Python checks used assertions with optimization disabled. The mathematical checks use only the standard library. The recorded interpreter was CPython 3.12.16. Integer and rational calculations are exact unless an enclosure is described. Assertions are part of the tests. The claims for unbounded inputs require the arguments in the papers.

| Original filename | Historical procedure or input |
| --- | --- |
| `check.py` | Python |
| `test_trace.py` | Python |
| `check_cm_maps.py` | Python |
| `test_congruent.py` | Python |
| `test_low_ranks.py` | Python for `cm-rank.tex` |
| `teams/22/rank-two-check.py` | Python |
| `teams/30/cm-lattice-check.py` | Python |
| `teams/30/cm-rank-check.py` | Python |

## C1

Finite tests (`check.py`) · output (`checks.txt`) · trace-zero examples (`test_trace.py`) · output (`trace-checks.txt`)

The 10,784 exact checks of RA include basic group operations, sign and determinant averages, arithmetic counts and the optimizer in the width inequality. They verify the averaging identity on every monomial through degree 23, the binomial cutoff on a finite range containing the minimum possible degree, and the rational margins in Proposition 4.3. TZ has 1,055 finite-field tests of the polynomial construction and 234 trace tests. These are controls on signs, constants and boundary cases.

## C2

Certificate (`cm-maps.json`) · checker (`check_cm_maps.py`) · output (`cm-maps-checks.txt`) · generator (`make_cm_maps.py`)

The seven rows for $r=7,8,11,19,43,67,163$ are proof inputs for CM §31. SHA-256 of the JSON is `8d47bcde0534188120ce208d07164cd3c0c04e065955c68454b2c0ab6d5a8251`. Read a pair as $a+b\tau$ in the ring with $\tau^2-T\tau+N=0$, $T=0$ at 8 and 1 otherwise, $N=(r+T)/4$. Polynomial coefficients are in increasing order of degree.

For $f=x^3+Ax+B$ recompute $W=(P'Q-PQ')/\tau$. Exact equality $fW^2=Q(P^3+APQ^2+BQ^3)$ sends $(x,y)$ to $(P/Q,yW/Q^2)$ on the curve and gives the asserted differential by differentiation. The leading coefficients, degrees and resultant norm exclude cancellation at the good primes used by the proof. The checker rejected 28 altered pairs. A second verifier (`teams/30/cm-lattice-check.py`) checks the maps and the lattice data independently. It passed all seven rows (`lattice-checks.txt`).

## C3

Symbol and period tests (`test_congruent.py`) · output (`congruent-checks.txt`) · additional computations (`teams/30/cm-rank-check.py`) · output (`cm-audit-checks.txt`)

The first script reads the printed multiplier and elimination tables in the three overlapping drafts and tests the period and selected central values. It tests deliberately corrupted entries separately. The example set of 316 parameters mixes direct interval sums with deductions from the sign. The second script uses separate arithmetic for the sextic data and periods, 6,636 point counts, torsion and isogenies. See the record for the original CM draft (`teams/30/cm-rank-review.md`) and [F5](FINDINGS.md#f5) for the correction.

## C4

Table check (`teams/22/rank-two-check.py`) · output (`derivative-checks.txt`) · independent comparison (`test_low_ranks.py`) · output (`low-rank-checks.txt`)

For each squarefree $d$ from 1 to 100 the independent script counts points modulo primes, uses the Euler recurrence at prime powers, and enumerates the binary kernel in the two-descent bound. It reads the rational triples and derivative scores from the assembled TeX. For every rank-two pair it checks the abscissas and ordinates, the valuation vectors and independence after the change of coordinates. It rejects 66 altered rank-one rows and three dependent pairs. The table checker additionally reads the cutoffs of §43 from the source used to build the paper. It tests the old and corrected entries at 65 separately.

### Error bound for the independent comparison

For the first coefficient at index $r=0,1,2$, the kernels are $e^{-x}$, $\int_x^\infty e^{-u}\,du/u$, and $\int_x^\infty e^{-u}\log(u/x)\,du/u$. Here $x=\rho n/d$ with $\rho=\pi/(2\sqrt 2)$ for odd $d$ and $\rho=\pi/2$ for even $d$. Multiply by $2A_n/n$. At $r=2$ this yields the Taylor coefficient after central vanishing. For $N=24d$, the omitted sum has absolute value at most $2d\,2^{-24}$. Indeed $|A_n|\le n$ and the last two kernels are bounded by $e^{-x}/x$ for $x\ge1$, using $\log(u/x)\le u/x$. Sum a geometric progression.

For the retained terms $1/100\le x\le48$. Cutting the integrals at $T=48$ costs at most $100\cdot2^{-48}$ per kernel. The scale $\rho$ is enclosed to $10^{-12}$ using forty terms in each of the two alternating series for $\arctan(1/2)+\arctan(1/3)=\pi/4$. The kernels have derivative in $\rho$ bounded by 100 on the interval used, since the first derivative integral is at most $e^{-x}/x$ and $\rho>1$. This adds at most $200N\cdot10^{-12}$ in the weighted sum.

Write $F(z)=\sum_{j=1}^{256}(-z)^j/(j\,j!)$ and let $G$ have $j^2$ in place of $j$. With $L=\log(T/x)$ the integrated Taylor polynomials give $L+F(T)-F(x)$ and $L^2/2+LF(T)-G(T)+G(x)$. The exponential remainder is at most $48^{257}/257!<2^{-171}$. Integration costs a factor below 100. The code computes $L$ by removing powers of two, then taking 80 terms in the inverse hyperbolic tangent series at argument at most $1/3$. The tail after recombination is less than $2^{-245}$.

The fixed-point unit is $2^{-224}$. For each error of one unit in the exponential recurrence, amplification over all subsequent terms is bounded by $e^{48}$, by comparison of consecutive products with $48^i/i!$. There are 256 such errors per series. In the logarithm recurrence the amplification at each step is at most $1/9$. With $L<9$ and $|F(T)|<49$ (integrate $(1-e^{-u})/u$), the total rounding and series error is below $2^{-120}$ even after summing the 2,400 terms with weights at most two. The combined absolute error is less than $10^{-4}$. The smallest estimates for the three groups were $0.287808$, $1.902460$ and $6.385151$.

## C5

PR, §33 (`prime-rank.tex`) uses the first calculation for the displayed trace indices. The second checks additional small cases of the general formulas. Both use Python's integer and rational arithmetic.

| Original filename | Historical procedure or input |
| --- | --- |
| `check_odd_index.py` | Python |
| `check_heegner_indices.py` | Python |

The index intervals (`odd-index-checks.txt`) enclose the derivative, the canonical height and the quotient used in the square test. Apply the odd-index conclusion of PR before isolating a square. Each row has a unique possible index for the trace, and the upper bound on the remaining multiple proves that the point in the row generates modulo torsion. The frequencies of $1,3,5,7$ are $56,22,5,3$ among these 86 chosen rows. They say nothing about a distribution over primes. The finite congruence checks (`index-tests.txt`) through 4000 cover 139 primes of class seven, 140 of class five, 624 pairs with both residue symbols represented, and 139 odd-exponent calculations. Four altered inputs were rejected.

## C6

DR, §§22–25 (`derivative.tex`) uses exact integer and rational calculations, with all bounds specified there. The first program illustrates the earlier first-derivative decision. The other four verify the three rank-three examples, including the additional numerical comparison.

| Original filename | Historical procedure or input |
| --- | --- |
| `teams/30/negative-check.py` | Python |
| `teams/30/third-check.py` | Python |
| `teams/22/rank-three-check.py` | Python |
| `teams/22/rank-three-basis.py` | Python |
| `teams/22/rank-three-regulator.py` | Python |

For the first derivative (`negative-checks.txt`), the small computed values at $1254,2605,4199$ imply exact vanishing by the gap lemma. The third derivative (`third-check-replay.txt`) uses respectively 32,604, 70,335 and 113,373 Fourier coefficients before zero coefficients are skipped. In all three cases the lower endpoint for $L'''(1)/6$ after errors is positive. This needs the lower vanishing to identify the Taylor coefficient.

The point table (`rank-three-check-replay.txt`) gives the three points and the eight-element kernels. The basis check (`rank-three-basis-replay.txt`) has no surviving projective relations at respectively 17, 46 and 29 odd primes. The height argument in §24 excludes every prime outside the lists. The check of the prime two is separate. The regulator and ratio (`rank-three-regulator-replay.txt`) enclose the determinants of the height pairings. After the period and local factors the error from one lies between $-9\cdot10^{-10}$ and $7\cdot10^{-10}$ for all three inputs. The intervals only compare the analytic quotient with one.

## C7

The replay used Python and Node.js. The driver (`replay.py`) invokes 44 finite diagnostic programs and checks that their source bytes did not change during execution. The output (`finite-replay.txt`) records program names, SHA-256 digests and exit codes. All 44 exited successfully in the recorded run (`replay-driver.txt`). The previous output (`sigma-growth-v1`, `finite-replay.txt`) is for MI before the F16 clarification. The new driver also prints the values returned by the JavaScript expressions.

The tests include valuation rows, comparison of joint kernels, projective actions and local trace calculations, and consistency of the scalar and quaternion comparisons. Some use floating point for checking formulas. They cannot establish uniformity, prove existence of a simultaneous realization or replace the analytic estimates. See [F14–F17](FINDINGS.md#f14).

## C8

The following independent checks concern the comparison paper, graph estimates and order bound.

| Original filename | Historical procedure or input |
| --- | --- |
| `working/compare-check.py` | Python |
| `working/pressure-check.py` | Python |
| `teams/30/general-check.py` | Python |

The RC output (`rank-comparison-checks.txt`) covers the mixed error inequalities, 9,174 scalings, approximate products and the limits of the exceptional rank allowance. The PG output (`pressure-checks.txt`) includes a negative test for [F18](FINDINGS.md#f18), 79,200 local determinant comparisons, 2,400 evaluation trials and tests for the accumulated errors. See the [interpretation of the two models](../working/pressure-notes.md). The OR output (`order-checks.txt`) includes 61,108 pairs of local models, slash representatives, integral radius bounds and coefficient tests. Its last column uses floating point quadrature. See the test descriptions (`teams/30/general-review.md`).

## C9

The general series (`GENERAL.md`) uses the editions recorded in the file register (`inventory/series.tsv`). The structural checks used the compiled PDFs and their auxiliary files and logs.

| Original filename | Historical procedure or input |
| --- | --- |
| `audit_series.py` | Python |
| `ordered_refs.py` | Python |
| `working/general-index.py` | Python |
| `audit_article.py` | Python for `rank-comparison`, `pressure`, `order` |

The series and article checks compare statement numbers and pages, check insertion and source digests where recorded, and look for unresolved references and layout warnings. The references in prose and the logical significance of each citation still require mathematical inspection. In particular, the direction table (`inventory/series-directions.tsv`) records the manual decisions used by the second script. See [F19](FINDINGS.md#f19).

The additional numerical tests used `replay_general.py`. The log (`general-replay.txt`) records 38 successful programs, in addition to the 44 in the earlier suite (`finite-replay.txt`). The test for the earlier review of the two choices runs in its preserved source tree (`weak-w-reviewed`). [F20](FINDINGS.md#f20) describes the original failures and the subsequent changes. The current snapshot (`general-replay-v3`) includes the exact diagnostic scripts. The scripts which read other files also require their input texts in the project tree.

## C10

| Original filename | Historical procedure or input |
| --- | --- |
| `working/invariant-check.py` | Python |
| `working/blocks-check.py` | Python |
| `teams/09/protected_checks.py` | Python |
| `audit_article.py` | Python for `invariant`, `blocks` |

The decomposition output (`invariant-checks.txt`) records 25,104 splitting and degree comparisons, with 763 instances of an increase in overlap on passage to the quotient. There are 1,200 tests of the tensor identities and 3,600 tests of the flag and second-difference estimates. See [the test design](../working/invariant-notes.md). The Ramsey output (`blocks-checks.txt`) records 432 histories constructed in two orders, 1,750 checks of the subdivision and Gram bounds, and the small Ramsey and score comparisons. The additional checks (`protected-checks.txt`) verify 199 slices of exact rational orthogonal labels in six sizes and 120 triple identities for [F22](FINDINGS.md#f22). These examples do not verify the model construction or the arithmetic hypotheses on the original words.

## C11

| Original filename | Historical procedure or input |
| --- | --- |
| `working/reserve-check.py` | Python |
| `teams/26/reserve-check.py` | Python |
| `audit_article.py` | Python for `reserve` |

The finite tests for simultaneous witnesses (`reserve-checks.txt`) exhaust 11,500 decreasing lists of maxima through three bits and 196,608 common prefix questions on three choices and five tests. In 44,550 of those questions allowing the choice to vary with the individual test would give a false success. The last calculations include 3,107 exchanges in nested flags and 1,525 perturbed second differences. The additional tests for §8 (`reserve-affine-checks.txt`) cover 15,520 chains and 1,518 optimizer comparisons. Some of the reported examples concern separate applications. See the proof review (`working/reserve-review.md`), the [audit of the earlier version](../teams/26/reserve-audit.md) and article checks (`reserve-v3-audit.txt`).

## C12

| Original filename | Historical procedure or input |
| --- | --- |
| `teams/12/ray-checks.py` | Python |
| `teams/25/checks-mi.py` | Python (`mi-cubic-audit-v1`) |
| `working/mi-local-report.py` | Python |
| `teams/10/check-terminal-audit.py` | Python |
| `working/joint-check.py` | Python |
| `audit_article.py` | Python for `returns`, `point-rows`, `ray`, `rank-comparison` |

The interval and local checks (`box-heights-checks.txt`) include the signed-height counterexample and failures at too short a precision. The spectral tests (`mi-audit-checks.txt`) cover 85,779 cubic inputs and 2,592 length inequalities. The local calculations (`mi-local-checks.txt`) use Node.js through a Python wrapper to run the original finite tests and print the counts. They include 752 character tests, 64,152 normalized rows and 165,888 precision inequalities. See the [record of the corrections](../working/mi-local-notes.md) and current article checks (`audit-growth-v4.txt`). The terminal tests (`terminal-audit-checks.txt`) reproduce the height failure and check 360 decompositions. The comparison tests (`joint-checks.txt`) cover 7,776 choices of the degree and error parameters, 7,800 Gram perturbations, 918 precision bounds and 776 rank-one matrices. See the mathematical review (`working/joint-review.md`) and article audit (`audit-lw-pu-ah1-rc.txt`).

The two articles used `joint.py` for `returns` and `point-rows`. The script retains the original fragments separately, applies the corrections in [F24](FINDINGS.md#f24), and resolves the citations against the numbered edition and the companion papers. The article audit followed compilation of each generated TeX file.

## C13

| Original filename | Historical procedure or input |
| --- | --- |
| `working/signed-check.py` | Python |
| `working/rectangles-check.py` | Python |
| `teams/10/check-signed-audit.py` | Python |
| `audit_article.py` | Python for `signed`, `rectangles` |

The signed test calculations (`signed-checks.txt`) cover divisor identities, polynomial moments, the scalar kernel, bar diagrams and the final margins. The rectangle tests (`rectangles-checks.txt`) include 771 positive partitions, 5,184 area identities, 1,024 comparisons in both orientations and 1,026 diameter tests. The finite polynomial checks (`signed-finite-checks.txt`) cover the traces, 9,648 coefficients, 400 translations, 1,024 signed tails, 155 pairs of bit variables and 54 price and geometry tests. The 60 complex contour experiments are floating-point diagnostics. The article audit (`signed-v2-audit.txt`) checks the rendered papers and their numbered references. See the review (`working/signed-review.md`) for the mathematical scope. The two sources came from `signed.py` and `rectangles.py`. The former was compiled before the latter was assembled.

## C14

| Original filename | Historical procedure or input |
| --- | --- |
| `teams/08/check-early-height.py` | Python |
| `teams/10/check-source-audit.py` | Python |
| `teams/25/checks-tower.py` | Python |
| `teams/10/check-scalar-constant.py` | Python |
| `teams/26/wave-pairs-check.py` | Python |
| `working/census-check.py` | Python |
| `audit_article.py` | Python for `census` |

The basis and precision computations (`census-checks.txt`) include 396 rational lattices, 33,116 schedules, 640 precision comparisons and 648 bounds for the additional interval. See the checks for the height constants (`check-early-height.txt`), residual inputs (`check-source-audit.txt`), arithmetic tower (`checks-tower.txt`), scalar allowance (`scalar-constant-checks.txt`) and two short intervals (`wave-pairs-checks.txt`). The article audit (`census-audit.txt`) checks the 62 pages, source map and references. The assembly script (`census.py`) uses the local source listed in the map (`census-sources.tsv`). The estimate on the scalar allowance uses floating-point diagnostics for logarithmic costs in addition to the integer checks. The review (`working/census-review.md`) describes what is established mathematically.

## C15

| Original filename | Historical procedure or input |
| --- | --- |
| `working/upper-replay.py` | Python |
| `working/upper-check.py` | Python |
| `audit_article.py` | Python for `upper`, `point-rows` |

The replay (`upper-replay.txt`) runs nine programs on the ingredients of the signed comparison. The five-inequality calculation (`upper-checks.txt`) checks the final substitution as well as the angular order and Gram margins. See the article audit (`upper-audit.txt`), author review (`working/upper-review.md`) and assembly script (`upper.py`). The script draws its opening from the signed comparison (`working/signed-upper-opening.tex`). The earlier point paper still uses its own opening (`working/upper-opening.tex`).

## C16

The [growth comparison notes](../working/growth-bridge.md) locate two corrected proofs and the numerical application of the Artin comparison. The domain tests (`mi-domain-test-v1`, `teams/25/checks-mi-domains.py`) concern the corresponding historical version. The transfer tests (`teams/25/checks-mi-transfer.py`) read both that archive and the fourth version of MI. See domain results (`mi-domains-checks.txt`) and transfer results (`mi-transfer-checks.txt`). The earlier edition of ML remains in both archives for the counterexample. See the assessment of transfer (`teams/25/mi-transfer-review.md`).

The four JavaScript expressions were evaluated separately. They return objects of counts. Ordinary reduction (`teams/21/mi-ordinary-tests.js`), Galois action (`teams/21/mi-galois-tests.js`) and odd traces (`teams/21/mi-galois-cutoff-tests.js`) give these counts (`mi-exponents-checks.txt`). See the ordinary test details (`teams/21/mi-ordinary-checks.md`) and finite quotient details (`teams/21/mi-galois-checks.md`). The two residual characters (`teams/21/mi-ray-tests.js`) give these counts (`mi-ray-checks.txt`) with the interpretation (`teams/21/mi-ray-checks.md`). The one-cusp and grid tests (`teams/12/ray-completion-checks.py`) have a separate log (`ray-completion-checks.txt`).

| Original filename | Historical procedure or input |
| --- | --- |
| `teams/25/checks-mi-domains.py` | Python (`mi-domain-test-v1`) |
| `teams/25/checks-mi-transfer.py` | Python |
| `teams/12/ray-completion-checks.py` | Python |
| `working/growth-bridge-check.py` | Python |
| `audit_article.py` | Python for `modularity`, `sigma`, `ray`, `rank-comparison`, `point-rows`, `census` |

The integration check (`growth-bridge-checks.txt`) enumerates the order triples, models the nonzero cube on a truncated algebra and checks congruences on small integral evaluation matrices. The calculations with evaluation matrices illustrate the loss in precision. The general proof is MI, Proposition 49.2. The ML audit (`audit-modularity-v4.txt`) checks its 675 pages, manual bibliography keys and sources. The five further audits (`audit-transfer-v6.txt`) check the linked versions, involving 1,210 references to ML, MI and AH1. They verify targets, labels, numbers and pages. The corresponding test programs do not prove the upstream lifting, geometric or analytic assertions.

## C17

The two finite programs accompanying FC check the flag operations (`flag-costs-checks.txt`) and the arithmetic and insertion identities (`flag-costs-transfers.txt`). The calibration program (`working/calibration-check.py`) gives separate numerical diagnostics (`calibration-checks.txt`). See the review (`working/calibration-review.md`) for their scope. The FC (`flag-costs-audit.txt`) and CA (`calibration-audit.txt`) audits check every page and the versions of their references.

| Original filename | Historical procedure or input |
| --- | --- |
| `teams/28/reserve-flags-check.py` | Python |
| `teams/28/reserve-transfer-check.py` | Python |
| `working/calibration-check.py` | Python |
| `audit_article.py` | Python for `flag-costs`, `calibration` |

The assembly of CA with `calibration.py` depends on the compilation of FC from `flag-costs.py`. The build reads the numbered editions of the cited papers. Every reference must resolve uniquely in the available sources.

## C18

SF (`scalar-field-checks.txt`) uses exact truncated polynomial rings over integers modulo prime powers. CC (`closed-choices-checks.txt`) tests the preservation of initial decisions, failure of early universal bounds and successive optimization of sector maxima. The point census (`axes-census.txt`), joint measurements (`axes-joint.txt`) and station tests (`axes-placement.txt`) ran on CE v2 before the paragraph correction in [F31](FINDINGS.md#f31). For the mathematical scope see the review (`working/axes-review.md`). The current papers passed the separate audits for CE (`census-audit-v3.txt`), AX (`axes-audit.txt`), SF (`scalar-field-audit.txt`) and CC (`closed-choices-audit.txt`).

| Original filename | Historical procedure or input |
| --- | --- |
| `working/scalar-field-check.py` | Python |
| `working/closed-choices-check.py` | Python |
| `teams/12/census-checks.py` | Python |
| `teams/25/pa-joint-checks.py` | Python |
| `teams/28/placement-check.py` | Python |
| `audit_article.py` | Python for `census`, `axes`, `scalar-field`, `closed-choices` |

Each numbered edition requires the cited papers to have been assembled and compiled. In particular census precedes axes, and scalar-field precedes closed-choices. The source maps identify the exact fragments and included excerpts.

## C19

OU (`ordinary.pdf`) has exact checks (`ordinary-checks.txt`) of the controlled linear maps, tag tables, degree penalties, and tail inequalities. Two preceding calculation files were replayed, the pressure tests (`ordinary-pressure-checks.txt`) and window tests (`ordinary-window-checks.txt`). The latter includes tests outside this paper, and the former includes floating-point estimates. See the scope review (`working/ordinary-review.md`) and structural audit (`ordinary-audit.txt`).

| Original filename | Historical procedure or input |
| --- | --- |
| `working/ordinary-check.py` | Python |
| `teams/13/w-pressure-check.py` | Python |
| `teams/09/source_window_checks.py` | Python |
| `ordinary.py` | Python |
| `ordinary.tex` | TeX compilation |
| `audit_article.py` | Python for `ordinary` |

## C20

The exact exponent tests (`scalar-field-exact-tests.txt`) and earlier cofactor tests (`scalar-field-checks-v2.txt`) were run on SF v2. The test rings and the interpretation of the paired cases are described in the review (`working/scalar-field-review.md`). In 540 paired examples the least exponent was below the sum of the two single exponents, and in 272 it was greater than their maximum. The three document checks (`scalar-field-dependencies-v2.txt`) include the two dependent tables regenerated at the same reference numbers.

| Original filename | Historical procedure or input |
| --- | --- |
| `working/scalar-field-check.py` | Python |
| `working/scalar-field-exact-check.py` | Python |
| `scalar-field.py` | Python |
| `scalar-field.tex` | TeX compilation |
| `closed-choices.py` | Python |
| `ordinary.py` | Python |
| `audit_article.py` | Python for `scalar-field`, `closed-choices`, `ordinary` |

## C21

EQ (`rank-equality-v1`, `rank-equality.pdf`) uses exact calculations in §§1 and 5. The supplementary tests (`working/rank-equality-check.py`) check 2,514 adjugate identities for 838 nonsingular short equations with coefficients in [−14,14], three singular controls, the scalar majorant, 984 translation bounds, 135 binomial sums, 2,052 rank-dependent budgets, 43,652 abstract rank patterns and 1,280 translated representatives in triangular elimination. The 6,096 patterns lacking bounded coverage illustrate the need for a separate height argument. The calculations use integers and fractions with fixed seeds. Output (`rank-equality-tests.txt`).

The three component diagnostics examine the commuting square, rotations, supports, row moments, signed histories, propagation, finite kernels, marker comparisons and height scales. The authors specify the individual test domains in their reviews. Upper output (`rank-equality-upper.txt`) · Supply output (`rank-equality-supply.txt`) · Return output (`rank-equality-exit.txt`).

The locator (`working/equality-ledger.py`) reads the types of theorems in TeX and the actual numbering and pages from the auxiliary files, disambiguating equations, sections and numbered results. For the first edition (`rank-equality-v1`) it recorded 678 occurrences, including endpoints of ranges, in the three middle sections. Another 30 references resolve through the assembly code. These location checks (`rank-equality-locations.txt`) and the 59-page PDF check (`rank-equality-audit.txt`) concern the written argument. They do not prove any geometric existence assertion.

| Original filename | Historical procedure or input |
| --- | --- |
| `teams/27/uc_joint_checks.py` | Python |
| `teams/25/pa-supply-checks.py` | Python |
| `teams/25/pa-exit-checks.py` | Python |
| `working/rank-equality-check.py` | Python |
| `rank-equality.py` | Python |
| `rank-equality.tex` | TeX compilation |
| `working/equality-ledger.py` | Python, numbered edition |
| `audit_article.py` | Python for `rank-equality` |

## C22

The FD calculation (`working/discrepancy-check.py`) enumerates all 2,825 subspaces of the binary six-space and runs 475 comparisons of generic weights and 9,975 complete flag tests. Binary vector spaces test the finite lattice identities. The proof for rational coefficients is in the paper. The calculation also includes 7,052 block bounds, 2,854 weighted plane tests, 28 sharp rational examples with 1,974 Vandermonde tests, and 650 pairs of polynomial graphs with 3,250 local length calculations. All use exact arithmetic with fixed seeds. Output (`discrepancy-tests.txt`) · Article check (`discrepancy-audit.txt`).

| Original filename | Historical procedure or input |
| --- | --- |
| `working/discrepancy-check.py` | Python |
| `discrepancy.py` | Python |
| `discrepancy.tex` | TeX compilation |
| `audit_article.py` | Python for `discrepancy` |

## C23

The second version of EQ (`rank-equality-v2`, `rank-equality.pdf`) incorporates four additional arguments. The previous tests in [C21](#c21) apply to the retained calculations. The ordinary comparison (`rank-equality-contact.txt`) includes the two sides of the jet, label meshes and inverse images. The common metric test (`rank-equality-metric.txt`) includes 4,096 frame blocks and 15,625 calls. The height calculation (`rank-equality-height.txt`) treats the early bound before the choice of precision. The arithmetic choice tests (`rank-equality-tower.txt`) include 80,640 supermodularity checks, 5,040 detector tests, 32,896 short menus and 511 jump and tail cases. The locator (`rank-equality-locations-v2.txt`) resolved 1,159 manual occurrences in §§2–4 and 6–9. The PDF check (`rank-equality-audit-v2.txt`) covers 93 pages with 85 labels and 30 numbered links to other papers. These checks establish the recorded finite examples and locations. The argument for variable parameters is in the paper.

| Original filename | Historical procedure or input |
| --- | --- |
| `teams/11/upper-audit-check.py` | Python |
| `teams/16/supply-audit-checks.py` | Python |
| `teams/08/height-audit-checks.py` | Python |
| `teams/11/tower-audit-check.py` | Python |
| `rank-equality.py` | Python |
| `rank-equality.tex` | TeX compilation |
| `working/equality-ledger.py` | Python, numbered edition |
| `audit_article.py` | Python for `rank-equality` |

## C24

The checks for HC (`working/horizons-check.py`) use only the Python standard library and exact arithmetic. The output (`horizons-checks.txt`) includes 15,521 decreasing energy lists, 18,432 comparisons of the finite game bounds, 11,264 positive-weight updates, 17,956 three-value estimates and 2,856 minimizations on the subspaces of a four-dimensional space over the two-element field. Other checks cover 960 layer integrals, the signed mixture identity and the rank example through eleven bit positions. The signed rank computation uses rational two by two blocks, also checked modulo three. Its signs require odd characteristic or characteristic zero. The article audit (`horizons-audit.txt`) checks 23 pages, 66 labels and 28 external numbered references. The computational examples do not verify first-order conservation.

| Original filename | Historical procedure or input |
| --- | --- |
| `working/horizons-check.py` | Python |
| `horizons.py` | Python |
| `horizons.tex` | TeX compilation |
| `audit_article.py` | Python for `horizons` |

## C25

GT (`growth.pdf`) has exact arithmetic checks (`growth-checks.txt`) for the new index estimate. The two JavaScript test sets (`growth-sums.txt`) repeat the growth tests (`teams/21/growth-tests.js`) and the interval tests (`teams/21/interval-tests.js`) as single BigInt expressions. The disk tests (`growth-residual.txt`) combine exact arithmetic with contour diagnostics. See the article audit (`growth-audit.txt`) and reference register (`growth-locations.tsv`). Digests for external texts refer to the local versions at compilation.

| Original filename | Historical procedure or input |
| --- | --- |
| `working/growth-check.py` | Python |
| `teams/08/residual-checks.py` | Python |
| `growth.py` | Python |
| `growth.tex` | TeX compilation |
| `audit_article.py` | Python for `growth` |
| `working/paper-citations.py` | Python for `growth` |

## C26

LO (`orders.pdf`) has 14,139 exact checks (`orders-checks.txt`) of the spanning criterion in small ranks and its examples. See the earlier chart and column calculations (`orders-tables.txt`) from the chart script (`teams/21/chart-tests.js`) and the column script (`teams/21/lifting-tests.js`), the mixed direction computations (`orders-lift81.txt`), the edge pairing checks (`orders-edge.txt`), article audit (`orders-audit.txt`) and cited locations (`orders-locations.tsv`). The JavaScript files run as BigInt expressions.

| Original filename | Historical procedure or input |
| --- | --- |
| `working/orders-check.py` | Python |
| `teams/08/edge-checks.py` | Python |
| `teams/16/lift81-checks.py` | Python |
| `orders.py` | Python |
| `orders.tex` | TeX compilation |
| `audit_article.py` | Python for `orders` |
| `working/lifting-locations.py` | Python for `orders` |

## C27

The third edition of EQ (`rank-equality-v3`, `rank-equality.pdf`) keeps all 85 earlier labels at their former numbers and pages. Its arithmetic tests (`rank-equality-tests-v3.txt`), numerical operations (`rank-equality-hull.txt`) and selection checks (`rank-equality-selections-v2.txt`) include tied optimizers, rank loss, tilted convolution, mixed moments and the difference between the two edge laws. All 12 source replacements and 22 local citations matched the earlier text before assembly. The selection check reads the earlier assembled line numbers for that diagnostic. After revision the original source ranges in the [changes](../teams/11/selections-audit-edits.md) are used for rebuilding. The ledger (`rank-equality-locations-v3.txt`) resolves 1,452 numerical locations in §§2–4 and 6–11. The article audit (`rank-equality-audit-v3.txt`) checks 124 pages, 113 labels and 30 additional external references. The two references from HC were refreshed against this edition, with unchanged paper text.

| Original filename | Historical procedure or input |
| --- | --- |
| `teams/11/hull-audit-check.py` | Python |
| `teams/11/selections-audit-check.py` | Python |
| `working/rank-equality-check.py` | Python |
| `rank-equality.py` | Python |
| `rank-equality.tex` | TeX compilation |
| `working/equality-ledger.py` | Python, numbered edition |
| `audit_article.py` | Python for `rank-equality` |

## C28

GD (`descent.pdf`) has 153,329 exact checks (`descent-checks.txt`) of the determinant test, its height, two presentations of the regular representation and its boundary cases. The Frobenius tests (`descent-primes.txt`) include comparisons on the lattices at 50 and 338. The descent tables (`descent-tables.txt`) run the BigInt source (`teams/21/descent-audit-tests.js`). See also the article audit (`descent-audit.txt`) and numbered locations (`descent-locations.tsv`).

| Original filename | Historical procedure or input |
| --- | --- |
| `working/descent-check.py` | Python |
| `teams/16/frobenius-audit-checks.py` | Python |
| `descent.py` | Python |
| `descent.tex` | TeX compilation |
| `audit_article.py` | Python for `descent` |
| `working/lifting-locations.py` | Python for `descent` |

## C29

BG (`games.pdf`) has 73,604 comparisons (`games-checks.txt`) covering boxes of bounds, continuation at a lower depth, monotone intervals and their sharp examples, trial prices and ordered lists of alternatives. See also the article check (`games-audit.txt`).

| Original filename | Historical procedure or input |
| --- | --- |
| `working/games-check.py` | Python |
| `games.py` | Python |
| `games.tex` | TeX compilation |
| `audit_article.py` | Python for `games` |

## C30

The fourth edition of EQ (`rank-equality-v4`, `rank-equality.pdf`) has 137 pages (`rank-equality-audit-v4.txt`), with all 113 earlier labels at the same number and page. The location check (`rank-equality-locations-v4.txt`) resolves 1,574 manual numerical references in §§2–4 and 6–12. The new arithmetic tests (`rank-equality-grids.txt`) include wall restrictions, mixed determinants, path rounding and singular examples. The final comparisons (`rank-equality-tests-v4.txt`) were replayed unchanged. HC was assembled again for the two source digests referring to EQ. Its TeX was unchanged.

| Original filename | Historical procedure or input |
| --- | --- |
| `teams/11/grids-audit-check.py` | Python |
| `working/rank-equality-check.py` | Python |
| `rank-equality.py` | Python |
| `rank-equality.tex` | TeX compilation |
| `working/equality-ledger.py` | Python, numbered edition |
| `audit_article.py` | Python for `rank-equality` |

## C31

RP (`propagation.pdf`) has 15,577 exact checks (`propagation-checks.txt`) covering the error budgets, product weights, converse example, boundary losses and the two independent averaging variables. The article audit (`propagation-audit.txt`) also verifies the six numerical references to IX.

| Original filename | Historical procedure or input |
| --- | --- |
| `working/propagation-check.py` | Python |
| `propagation.py` | Python |
| `propagation.tex` | TeX compilation |
| `audit_article.py` | Python for `propagation` |

## C32

SS (`search.pdf`) has 41,458 exact checks (`search-checks.txt`), including the projection on a random stretch, stopping identities on a lattice walk, normalized tails and mixed plans. The article check (`search-audit.txt`) resolves five references to IX and reads all 16 pages.

| Original filename | Historical procedure or input |
| --- | --- |
| `search.py` | Python |
| `search.tex` | TeX compilation |
| `working/search-check.py` | Python |
| `audit_article.py` | Python for `search` |

## C33

The fifth edition of EQ (`rank-equality-v5`, `rank-equality.pdf`) has 151 pages (`rank-equality-audit-v5.txt`). All 123 earlier labels retain their numbers. Numerical references (`rank-equality-locations-v5.txt`) in §§2–4 and 6–13 resolve to 1,713 locations. Additional checks (`rank-equality-price.txt`) treat row fractions, metrics, square choices, a strict discrepancy, quotient windows and endpoint calls. Final comparisons (`rank-equality-tests-v5.txt`) replayed unchanged. Regenerating the HC links updated the two references to EQ without changing the HC paper.

| Original filename | Historical procedure or input |
| --- | --- |
| `teams/11/price-audit-check.py` | Python |
| `working/rank-equality-check.py` | Python |
| `rank-equality.py` | Python |
| `rank-equality.tex` | TeX compilation |
| `working/equality-ledger.py` | Python, numbered edition |
| `audit_article.py` | Python for `rank-equality` |
| `horizons.py` | Python |

## C34

AC (`actions.pdf`) has 68 pages (`actions-audit.txt`) and 478 direct numerical references (`actions-locations.txt`). The sharp threshold checks (`actions-checks.txt`) include all thirteen cubic subgroups of the abelian part, 5,975 binomial residues and 5,000 output precisions. Also replayed the character and branch calculations (`actions-start.txt`), intrinsic tests (`actions-local.txt`) and terminal module tests (`actions-terminal.txt`). The first used the self-contained expression in the JavaScript file (`teams/21/actions-audit-check.js`).

| Original filename | Historical procedure or input |
| --- | --- |
| `actions.py` | Python |
| `actions.tex` | TeX compilation |
| `teams/16/local-audit-checks.py` | Python |
| `teams/16/terminal-audit-checks.py` | Python |
| `working/actions-check.py` | Python |
| `working/lifting-locations.py` | Python for `actions` |
| `audit_article.py` | Python for `actions` |

## C35

The sixth edition of EQ (`rank-equality-v6`, `rank-equality.pdf`) has 163 pages (`rank-equality-audit-v6.txt`). All 134 earlier label numbers are unchanged. The numerical reference scan (`rank-equality-locations-v6.txt`) resolves 1,875 locations. The domain calculations (`rank-equality-domain.txt`) cover subspace distances, price penalties, mixed progressions and quaternion products. See also the final numerical comparisons (`rank-equality-tests-v6.txt`). Regenerating the two links in HC left its TeX unchanged.

| Original filename | Historical procedure or input |
| --- | --- |
| `teams/11/domain-audit-check.py` | Python |
| `working/rank-equality-check.py` | Python |
| `rank-equality.py` | Python |
| `rank-equality.tex` | TeX compilation |
| `working/equality-ledger.py` | Python, numbered edition |
| `audit_article.py` | Python for `rank-equality` |
| `horizons.py` | Python |

## C36

AE (`adaptive.pdf`) has 51,031 exact checks (`adaptive-checks.txt`), including grid averages, an error recurrence, contractions and monotone rounding with repeated ranks. The article check (`adaptive-audit.txt`) reads all ten pages. The independent SS tests (`teams/12/search-audit-results.txt`) have their own scope (`teams/12/search-audit-review.md`).

| Original filename | Historical procedure or input |
| --- | --- |
| `adaptive.py` | Python |
| `adaptive.tex` | TeX compilation |
| `working/adaptive-check.py` | Python |
| `audit_article.py` | Python for `adaptive` |

## C37

FR (`fricke.pdf`) has 29 pages (`fricke-audit.txt`). The numerical reference scan (`fricke-locations.txt`) checks 120 locations in the five companion papers. I replayed the finite calculations (`teams/21/residue-audit-check.js`) as a JavaScript expression. Output (`fricke-checks.txt`) · Scope and instructions (`teams/21/residue-audit-checks.md`). The Fourier phase checks are numerical.

| Original filename | Historical procedure or input |
| --- | --- |
| `fricke.py` | Python |
| `fricke.tex` | TeX compilation |
| `working/lifting-locations.py` | Python for `fricke` |
| `audit_article.py` | Python for `fricke` |

## C38

EC (`coefficients.pdf`) has nine pages (`coefficients-audit.txt`). The exact period computations (`coefficients-periods.txt`) at levels 1–15 include 35,896 correction matrices and 342 coefficient relations. The additional checks (`coefficients-checks.txt`) treat the error estimates, cusp exponents, theta coefficients and reduction.

| Original filename | Historical procedure or input |
| --- | --- |
| `coefficients.py` | Python |
| `coefficients.tex` | TeX compilation |
| `working/lifting-locations.py` | Python for `coefficients` |
| `audit_article.py` | Python for `coefficients` |
| `working/coeff-period-check.py` | Python |
| `working/coeff-check.py` | Python |

## C39

The seventh edition of EQ (`rank-equality-v7`, `rank-equality.pdf`) has 186 pages (`rank-equality-audit-v7.txt`). All 145 earlier label numbers are unchanged. The reference scan (`rank-equality-locations-v7.txt`) resolves 2,012 locations. First return (`rank-equality-return.txt`) · Limit calculations (`rank-equality-limits.txt`) · Final comparisons (`rank-equality-tests-v7.txt`). The refreshed links for HC produced unchanged TeX.

| Original filename | Historical procedure or input |
| --- | --- |
| `teams/11/return-audit-check.py` | Python |
| `teams/06/domains-check.py` | Python |
| `working/rank-equality-check.py` | Python |
| `rank-equality.py` | Python |
| `rank-equality.tex` | TeX compilation |
| `working/equality-ledger.py` | Python, numbered edition |
| `audit_article.py` | Python for `rank-equality` |
| `horizons.py` | Python |

## C40

VP (`vector.pdf`) has eight pages (`vector-audit.txt`). The 9,312 exact checks (`vector-checks.txt`) include principal group period spaces, 3,120 kernel permutations, 102 commutation tests and 216 relations of the regular module.

| Original filename | Historical procedure or input |
| --- | --- |
| `vector.py` | Python |
| `vector.tex` | TeX compilation |
| `working/vector-check.py` | Python |
| `working/lifting-locations.py` | Python for `vector` |
| `audit_article.py` | Python for `vector` |

## C41

CP (`compact.pdf`) has twenty pages (`compact-audit.txt`). The numbered location scan (`compact-locations.txt`) records 61 references. I replayed the JavaScript expression (`teams/21/compact-check.js`), including 3,252 words, 184,072 parabolic corrections and 256 quartic products. Results (`compact-checks.txt`) · Scope (`teams/21/compact-checks.md`).

| Original filename | Historical procedure or input |
| --- | --- |
| `compact.py` | Python |
| `compact.tex` | TeX compilation |
| `working/lifting-locations.py` | Python for `compact` |
| `audit_article.py` | Python for `compact` |

## C42

GP (`estimates.pdf`) has 22 pages (`estimates-audit.txt`). There are 136 numbered citations (`estimates-locations.txt`) besides the 24 generated cross-references (`estimates-links.tsv`). I replayed the history sums (`estimates-sign.txt`), filter estimates (`estimates-short.txt`) and joint search (`estimates-pairs.txt`). The last check verifies 96 exact passages, 461,310 pairs of monotone paths and 184,026 finite point and coefficient menus.

| Original filename | Historical procedure or input |
| --- | --- |
| `estimates.py` | Python |
| `estimates.tex` | TeX compilation |
| `teams/16/sign-checks.py` | Python |
| `teams/06/short-check.py` | Python |
| `working/estimates-check.py` | Python |
| `working/lifting-locations.py` | Python for `estimates` |
| `audit_article.py` | Python for `estimates` |

## C43

The eighth edition of EQ (`rank-equality-v8`, `rank-equality.pdf`) has 197 pages (`rank-equality-audit-v8.txt`). All 168 earlier label numbers are unchanged. The reference scan (`rank-equality-locations-v8.txt`) resolves 2,151 numbered locations. Individual observations (`rank-equality-input.txt`) · Final comparisons (`rank-equality-tests-v8.txt`). The refreshed links for HC produced unchanged TeX.

| Original filename | Historical procedure or input |
| --- | --- |
| `teams/11/input-audit-check.py` | Python |
| `working/rank-equality-check.py` | Python |
| `rank-equality.py` | Python |
| `rank-equality.tex` | TeX compilation |
| `working/equality-ledger.py` | Python, numbered edition |
| `audit_article.py` | Python for `rank-equality` |
| `horizons.py` | Python |

## C44

OS (`orbit.pdf`) has nine pages (`orbit-audit.txt`), 17 generated cross-references (`orbit-links.tsv`) and five further numbered references (`orbit-locations.txt`). The rational checks (`orbit-checks.txt`) cover 1,312 linear maps with inputs, 63 selections with rounding and 10,770 endpoint comparisons.

| Original filename | Historical procedure or input |
| --- | --- |
| `orbit.py` | Python |
| `orbit.tex` | TeX compilation |
| `working/orbit-check.py` | Python |
| `working/lifting-locations.py` | Python for `orbit` |
| `audit_article.py` | Python for `orbit` |

## C45

For MR (`residue.pdf`) the group tests (`residue-primes.txt`) and local tests (`residue-operators.txt`) check the quotient, projector and correction calculations. The grid checks (`residue-grid.txt`) include 4,559 exact orbit counts, 459 floating point Fourier comparisons with their nonzero aliases, 2,240 exact error budgets, 972 word and grid bounds and 11,664 selections including ties. The article audit (`residue-audit.txt`) and numbered citation check (`residue-locations.txt`) cover all 31 pages.

| Original filename | Historical procedure or input |
| --- | --- |
| `residue.py` | Python |
| `residue.tex` | TeX compilation |
| `teams/06/modthree-check.py` | Python |
| `teams/06/residual-check.py` | Python |
| `working/residue-mesh-check.py` | Python |
| `working/lifting-locations.py` | Python for `residue` |
| `audit_article.py` | Python for `residue` |

## C46

The ninth edition of EQ (`rank-equality-v9`, `rank-equality.pdf`) has 212 pages (`rank-equality-audit-v9.txt`). All 175 earlier numbers are unchanged. The scan (`rank-equality-locations-v9.txt`) resolves 2,241 numbered locations. The kernel tests (`rank-equality-kernel.txt`) include the periodic formula, the padding loss and the two matrix signs. The scalar tests (`rank-equality-pair.txt`) cover 65,536 binary tables, 5,202 extremizers and 59,049 joint bounds. Final comparisons (`rank-equality-tests-v9.txt`). Rebuilding the citation data for HC preserves its TeX.

| Original filename | Historical procedure or input |
| --- | --- |
| `teams/11/kernel-audit-check.py` | Python |
| `working/rank-equality-check.py` | Python |
| `rank-equality.py` | Python |
| `working/rank-equality-pair-check.py` | Python |
| `rank-equality.tex` | TeX compilation |
| `working/equality-ledger.py` | Python, numbered edition |
| `audit_article.py` | Python for `rank-equality` |
| `horizons.py` | Python |

## C47

The second version of MR (`residue.pdf`) has 60 pages and 88 labels (`residue-audit-v2.txt`). 435 numerical citations (`residue-locations-v2.txt`) resolve. The group and local calculations (`residue-local.txt`) test both kinds of lifts and the order-72 quotient. The independent check (`residue-detail.txt`) includes the 20 normal subgroups and exact cyclic rows. See also the grid (`residue-grid-v2.txt`), weighted calculations (`residue-weighted.txt`), graph construction (`residue-graph.txt`) and two cubic twists (`residue-twist.txt`). The last calculation corrects the earlier small test, which retained only one twist in an example. The proofs already use the two factors.

The following checks supplement the build and article checks in [C45](#c45).

| Original filename | Historical procedure or input |
| --- | --- |
| `teams/04/residue-audit-check.py` | Python |
| `teams/08/weighted-audit-checks.py` | Python |
| `teams/16/graphaudit-checks.py` | Python |
| `teams/16/graphaudit-cubic-correction-2026-12-20.py` | Python |
| `teams/21/residue-audit2-check.js` | JavaScript |

## C48

EQ version ten (`rank-equality-v10`) retains the numbers of all 192 earlier labels. Its article check (`rank-equality-audit-v10.txt`) covers 228 pages and 214 labels. All 2,339 manual readings (`rank-equality-locations-v10.txt`) resolve. The two citations in HC (`horizons-forward-v10.txt`) give the same assembled text as before. See also the basis computations (`rank-equality-tests-v10.txt`), periodic readings (`rank-equality-pair-v10.txt`) and new tests (`rank-equality-neutral.txt`). In 48 of the 512 quaternion triples, exchanging two multipliers changes the reading. The examples on slopes exhibit the effects of dropping either endpoint. The computations do not prove existence of the simultaneous arithmetic comparisons.

| Original filename | Historical procedure or input |
| --- | --- |
| `rank-equality.py` | Python |
| `rank-equality.tex` | TeX compilation |
| `teams/11/neutral-audit-check.py` | Python |
| `working/rank-equality-check.py` | Python |
| `working/rank-equality-pair-check.py` | Python |
| `working/equality-ledger.py` | Python, numbered edition |
| `audit_article.py` | Python for `rank-equality` |
| `horizons.py` | Python |

## C49

ML version five (`modularity-v5`) retains all 973 theorem, section and equation labels, including their pages, by the citation comparison (`modularity-links-v5.txt`). All 1,174 automatic references were checked against the new text. The dependent ledgers (`modularity-dependent-v5.txt`) and the EQ ledger at the correction (`modularity-eq-v5.txt`) were rebuilt. The article audit (`audit-modularity-v5.txt`) covers 675 pages. The independent arithmetic checks (`switch-check.txt`) include all five Kummer matrices, the exceptional invariants, the finite groups, the permitted twists and the two descent computations. They are finite diagnostics for the cited arguments.

| Original filename | Historical procedure or input |
| --- | --- |
| `modularity.py` | Python |
| `modularity.tex` | TeX compilation |
| `audit_article.py` | Python for `modularity` |
| `teams/04/switch-audit-check.py` | Python |
| `working/mod-citations.py` | Python |
| `working/lifting-locations.py` | Python for `actions`, `coefficients`, `compact`, `descent`, `estimates`, `fricke`, `growth`, `orders`, `residue` |
| `working/equality-ledger.py` | Python, numbered edition |

## C50

EQ version eleven (`rank-equality-v11`) has 240 pages and 222 labels (`rank-equality-audit-v11.txt`). All 2,554 manual references (`rank-equality-locations-v11.txt`) resolve. The new calculations (`rank-equality-wave.txt`) include 301 column types, 200 correlated pairs, 972 interval comparisons and 700 tensor sums. The basis (`rank-equality-tests-v11.txt`), periodic identities (`rank-equality-pair-v11.txt`) and use in HC (`horizons-forward-v11.txt`) were rerun. The following check supplements the build in [C48](#c48).

| Original filename | Historical procedure or input |
| --- | --- |
| `teams/11/wave-audit-check.py` | Python |

## C51

The third version of MR (`residue-v3`) has 81 pages and 114 labels (`residue-audit-v3.txt`). 574 numerical references (`residue-locations-v3.txt`) resolve. See the grid tests (`residue-grid-v3.txt`), 1,659 sign tests (`residue-sign-v3.txt`), the sign controls (`teams/21/signinputs-diagnostics.md`) and the arithmetic replay (`switch-check.txt`) for the exceptional and ordinary inputs. The following checks supplement the article checks of [C47](#c47).

| Original filename | Historical procedure or input |
| --- | --- |
| `teams/21/signinputs-check.js` | JavaScript |
| `teams/04/switch-audit-check.py` | Python |

## C52

The twelfth version of EQ (`rank-equality-v12`) retains all 222 earlier numbers. The article audit (`rank-equality-audit-v12.txt`) covers 260 pages and 241 labels. 2,735 numerical references (`rank-equality-locations-v12.txt`) resolve. The new checks (`rank-equality-quantifier.txt`) address tagged shifts, loss bounds, clipping, ties, time comparisons and tensor images. Also see the replays for basis height (`rank-equality-tests-v12.txt`), periodic measurements (`rank-equality-pair-v12.txt`) and the HC application (`horizons-forward-v12.txt`). The following check supplements the build in [C50](#c50).

| Original filename | Historical procedure or input |
| --- | --- |
| `teams/16/quantifier-checks.py` | Python |

## C53

For ML version six (`modularity-v6`) the only changed line of TeX is 40891. The numerical checks (`modularity-field-v6.txt`) give all four initial rows, the four triples of slash signs, 96 tests at level 50 and 2,208 tests at level 338 per row. The article audit (`audit-modularity-v6.txt`) covers 675 pages. The label comparison (`modularity-links-v6.txt`) retains 973 labels at the same numbers and pages and checks the 1,174 outgoing citations to this article. The dependent references (`modularity-dependent-v6.txt`) and EQ check (`modularity-eq-v6.txt`) were repeated. The following check supplements the build in [C49](#c49).

| Original filename | Historical procedure or input |
| --- | --- |
| `teams/04/field-audit-check.py` | Python |

The additional calculation of a smaller different exponent in this test is recorded in the [working notes](../teams/04/field-audit-notes.md). The assembled paper keeps its earlier larger allowance.

## C54

The 49-page article (`adelic-audit.txt`) has 70 labels. Fifty-six numbered references (`adelic-locations.txt`) resolve in AH1 and GP. Nine references in Er (`working/adelic-review.md`) were checked against the source and PDF. The two calculations (`adelic-tests.txt`) include 131,072 witness transfer pairs, 76,900 weighted inverse points and negative tests of the integrality rule.

| Original filename | Historical procedure or input |
| --- | --- |
| `adelic.py` | Python |
| `adelic.tex` | TeX compilation |
| `working/lifting-locations.py` | Python for `adelic` |
| `teams/21/adelic-audit-check.js` | JavaScript |
| `teams/21/probe-audit-check.js` | JavaScript |
| `audit_article.py` | Python for `adelic` |

## C55

The thirteenth version of EQ (`rank-equality-v13`) has 297 pages and 269 labels (`rank-equality-audit-v13.txt`) and 3,029 resolved numerical references (`rank-equality-locations-v13.txt`). All 241 earlier labels keep their numbers. The new replays cover stopped windows and atoms (`rank-equality-blank.txt`), secants and rational readout (`rank-equality-landing.txt`) and ambient comparisons (`rank-equality-ambient.txt`). Earlier diagnostics were rerun on height (`rank-equality-tests-v13.txt`), signed pencils (`rank-equality-pair-v13.txt`) and propagation (`horizons-forward-v13.txt`). These are finite checks. The following checks supplement the EQ build in [C50](#c50).

| Original filename | Historical procedure or input |
| --- | --- |
| `teams/11/blank-audit-check.py` | Python |
| `teams/11/landing-audit-check.py` | Python |
| `teams/16/ambient-audit-checks.py` | Python |

## C56

The fourteenth version of EQ (`rank-equality-v14`) has 312 pages, 287 labels (`rank-equality-audit-v14.txt`) and 3,141 resolved numerical references (`rank-equality-locations-v14.txt`). A new lookup recognizes the explicit postposed reference to PU, Lemma 6.4. All 269 earlier numbers are unchanged. The kernel checks (`rank-equality-kernel-degree.txt`) include 9,984 adjacent arrow tests, 167,168 exact pairs of relations, 33,024 middle intervals and 48 instances of the counterexample. Replays covered the height bound (`rank-equality-tests-v14.txt`), the signed calculation (`rank-equality-pair-v14.txt`) and the HC citations (`horizons-forward-v14.txt`), with no change to the HC text. The following check supplements the EQ build in [C48](#c48).

| Original filename | Historical procedure or input |
| --- | --- |
| `teams/16/kernel-degree-checks.py` | Python |

## Rebuilding

The complete TeX files could be compiled independently with Tectonic. This example records the files used for the arithmetic paper and the structural checks.

| Original filename | Historical procedure or input |
| --- | --- |
| `rank-arithmetic.tex` | TeX compilation |
| `inspect_layout.py` | Python |
| `inventory.py` | Python |

The cited builds required cached copies of the packages in each preamble. The PDF checks use pypdf, pypdfium2 and Pillow. The ledger script reads all compiled auxiliary files. Its output is a structural check. The [review](REVIEW.md) records what has actually been checked mathematically.
