# PG156 · Reproduction and numerical evidence

[Paper](prime-gaps-156-pa.pdf) · [Inventory](CHECKS.md) · [Sources](SOURCES.md) · [Findings](REVIEW.md) · [Arithmetic output](arithmetic-output.txt) · [Replay report](data/receipt.json) · [Manifest](SHA256SUMS)

The calculation for [pg156-v1.0.0](../../verification/public/revisions.md#entry-pg156-v1.0.0) of 17 December 2026 uses the extended verification of Liu v6, separate interval and exact arithmetic calculations in this project, and the error estimates in Appendices G–L. The default checks read the enclosures as data. Rebuilding and checking the enclosures requires the additional commands below.

## Reproduce from a checkout

Run from the repository root. Use CPython 3.11 or later with assertions, without `-O` or `PYTHONOPTIMIZE`. The arithmetic scripts were tested with 64-bit CPython 3.12.14. For a check using only the checkout, run

```sh
python3 -I -B scripts/prime-gaps-156/verify156.py --hashes
python3 -I -B scripts/prime-gaps-156/verify156.py --offline
```

The second command decodes the [integer parameters](data/numbers.json) and recomputes the final 256-frequency calculation from the saved enclosures. It checks the [offline output](offline-output.txt). See [the six numerical blocks](notes/integers.md) for the representation and sign conventions. On this route the maxima, moments and enclosure endpoints are input data. The arithmetic check is not a substitute for the estimates in Appendices G–L.

For source comparison, store a copy of the [verification archive](https://jihaoliu.org/papers/prime-gaps-156-verification.zip) locally. Check the pinned digest before executing any third-party code. For the following examples the archive is outside the checkout.

```sh
unset PYTHONOPTIMIZE PYTHONPATH
Z=/absolute/path/prime-gaps-156-verification.zip
P=research/prime-gaps-156
S=scripts/prime-gaps-156
python3 -I -B "$S/verify156.py" --hashes
python3 -I -B "$S/verify156.py" "$Z"
```

The first command works without the ZIP. The second checks the manifest, compares the six blocks with the ZIP, and runs the 19 original programs in one interpreter. It compares the latter output with the recorded file. The two release copies must agree with the reading copies, and the manifest covers 55 files. To repeat those calculations separately run

```sh
python3 -B "$S/numbers156.py" "$Z"
python3 -B "$S/radial156.py" "$Z"
python3 -B "$S/contraction156.py" "$Z"
python3 -B "$S/residues156.py" "$Z"
python3 -B "$S/sites156.py" "$Z"
python3 -B "$S/bands156.py" "$Z"
python3 -B "$S/coefficients156.py" "$Z"
python3 -B "$S/masks156.py" "$Z"
python3 -B "$S/nodes156.py"
python3 -B "$S/torsors156.py"
python3 -B "$S/local156.py"
python3 -B "$S/powers156.py"
python3 -B "$S/history156.py"
python3 -B "$S/lower156.py"
python3 -B "$S/replay156.py" "$Z"
python3 -B "$S/check156.py" "$Z"
python3 -B "$S/check156.py" "$Z" --fresh "$P/data/paired256.txt"
python3 -B "$S/edges156.py"
python3 -B "$S/diagonal156.py"
python3 -B "$S/negative156.py" "$Z"
python3 -B "$S/cells156.py" "$Z"
```

The digest file is relative to the repository root and omits itself. An additional test from the repository root is `shasum -a 256 -c research/prime-gaps-156/SHA256SUMS`. The article is standalone LaTeX. In a separate build directory use `tectonic --reruns 2 prime-gaps-156-pa.tex` with standard AMS, Latin Modern, geometry, microtype, xurl and hyperref packages. The recorded build used Tectonic 0.17.0+20260731 with locally cached fonts. PDF metadata can change on a rebuild.

## What each calculation checks

| ID | Procedure and actual result | Scope |
| --- | --- | --- |
| C1 | [replay156.py](../../scripts/prime-gaps-156/replay156.py) checks the ZIP digest, checks the set of all 613 members excluding directories and verifies all 612 rows of the internal manifest. | A.1 of Liu v6 matches the six JSONs, the internal manifest, and the normalized generated input and balls. The earlier README title inside the archive is not used to select a version. |
| C2 | [check156.py](../../scripts/prime-gaps-156/check156.py) checks the 34 distinct offsets and admissibility, 87 level boxes, both ternary alternatives, and the small terminal exponent margin on the S rows. | The finite inequalities in §§11–12 use rational corners and the monotonicity proved there. The smallest margin in the ternary lower-divisor test is four millionths. The last two-period test reaches one millionth before division by eight. |
| C3 | The same script checks the grid, knots, 13 rational profiles, 6656 integral upper sums, a transform truncation bound and 196 positive trailing minors. The final integer determinant digests are in [the output](arithmetic-output.txt). | §§12, 16. Each trailing pivot is an exact integer from a bordered-minor identity. Check skew symmetry, the last two couplings, all scaling exponents, and the rank-two correction before testing positive definiteness. |
| C4 | [cells156.py](../../scripts/prime-gaps-156/cells156.py) uses a bit set for subset tests and a recurrence for cube slices. It sums **205273** admissible cells over five rows. The row bounds are below. | §14.5. The last two rows use `smaller.json`. The cells are multisets. The coefficients for complementary groups count unordered partitions with the required multiplicities. |
| C5 | [edges156.py](../../scripts/prime-gaps-156/edges156.py) checks the four vertex bounds and integrates an upper interpolant over 209084 squares of side 1/100. | §14.6. The bounds 1225.532342 and 1198.311455 are below 1230 and 1200.96. This calculation uses the entire polygon and the positive parts before restriction. |
| C6 | `check156.py` normalizes the 82 shares for each of 287 prefixes, bounds the annular costs by directed integer division on a mesh of $10^{-80}$, and proves 3189 price inequalities. All 3477 shells enter the unmarked sums. | §§14.7–14.8 and 16.2. Shell endpoints have denominator $10^{25}$. The two corrections increase upper bounds. Both tests on the radicals use comparisons of squares with sign checks. |
| C7 | [diagonal156.py](../../scripts/prime-gaps-156/diagonal156.py) sums 44 fractions over all spatial and mark orderings. Clearing the degree-16 denominator and multiplying by four gives identical coefficient arrays with 330 nonzero entries of degree eleven. | §15. Includes both line measures, even at a coincidence of reflected lines. Checks the polynomial identity, with continuity at ties proved in the paper. |
| C8 | `check156.py` recombines the archived and fresh Fourier rows as rational numbers after decimal-to-binary64 conversion by nearest integer with ties to even. It checks index, interpolation choice, error signs, library hash consistency, frequency multiplicities and reported endpoints. | §§16–17. At 192 frequencies the separate ceilings at $10^{19}$ give the same upper integer as simultaneous rounding at $10^{18}$. Corollary 1.4 uses this truncation. Theorem 1.5 uses the 256 centers and the separate bounds in C25–C30. |
| C9 | [negative156.py](../../scripts/prime-gaps-156/negative156.py) rejects 13 in-memory mutations. These include an indefinite block, invalid pivot, misplaced knot, underpriced shell, incorrect interpolation order, negative radius and excess displacement. It tests equality and sign in the two-root rule. | Tests failure behavior of the arithmetic checker. No input files are changed. The source archive's own programs have no blanket negative-test verdict. |
| C10 | [lower156.py](../../scripts/prime-gaps-156/lower156.py) implements the algorithm of Theorem 15.2 on one elementary summand. Tests cover a wall after parameter substitution, a signed triangular integral, a rational function times an exponential and a denominator cut. Zero cutoff is rejected. | Checks the binary-length choice of index for a sum with a cut and a signed sum of exponentials. The same program checks the integer bounds on component counts, tests, degree and coefficient sums for the fixed index $2^{30}$ in Lemma 15.3. No full expansion of the lower sum is made. |
| C11 | [history156.py](../../scripts/prime-gaps-156/history156.py) reconstructs historical TeX files in memory and checks each digest. | Text provenance only. |
| C16 | [powers156.py](../../scripts/prime-gaps-156/powers156.py) checks the bilinear allocation and every row in (B.12), including the separate C4 and C5 argument and the endpoints of the L and O estimates in Appendix C. | Actual column minima in (B.12) are 93024, 114227, 59, 29083, 73280, 1, 5966, 17185. Both one-unit relaxations of the threshold on S18 and S79 were rejected. The explicit projection losses at $\epsilon=10^{-15}$ in Appendix B are checked by `projected()`. It rejects $10^{-9}$ for the same error allowance. The two L entry minima are 5248 and 127636 in millionths. The displayed second bound 102636 uses coarser simultaneous bounds. The O norm minima are 101458 and 360. |
| C17 | [local156.py](../../scripts/prime-gaps-156/local156.py) checks the complete double Fourier expansion of §8 by integer vectors modulo the all-ones vector, including the scalar correction at zero and the sign of the fourth-rank eigenvalue. It also checks (F.6) for primitive positive pairs of both coordinates at most 10 and moduli up to 40. | All coefficients, indices and frequencies at primes 2, 3, 5, 7, 11 agree. Omitting the correction is rejected at every one of those primes. Of 158760 determinant tests, 1354 retained cases where the remaining modulus shared a factor with the two extracted gcds. These are finite regression tests. The general estimates are separate proof obligations. |
| C19 | [torsors156.py](../../scripts/prime-gaps-156/torsors156.py) calculates the integral class coefficients and Frobenius multipliers on $t=(y^p-y)^m$ for every $m\mid p-1$ at six odd primes. See the [calculation](notes/curves.md). | At 28 covers and 270 conjugacy classes, all 5688 rational fibres over the ground fields and their quadratic extensions agree with the twisted count. On 2596 fibres the two multiplier conventions differ. Omitting infinity fails all 540 class tests. These are finite examples for §4. |
| C21 | [nodes156.py](../../scripts/prime-gaps-156/nodes156.py) tests [201 raw Gauss balls](data/gauss.tsv) for nodes, disjointness and weights by signs and rational integration. It checks the analytic constants in G and the actual set of 3647 panels with 65646 evaluations. | The normalized minimum at order 18 exceeds .010808006763. Rescaling only a node or only its weight fails. See F11. Orders 14, 16, 18, 20, 24, 25, 28 and 32 include the two different precisions used for order 24. |
| C22 | [masks156.py](../../scripts/prime-gaps-156/masks156.py) checks the five integer ellipsoids by elimination, recomputes all 28 mesh recursions with prefix sums, bounds both variations, verifies analytic and rounding constants and reads the [integer maxima](data/masks.json). | With no generated directory, this tests the recorded maxima as data. Changing one maximum to unity and suppressing all omission weights are rejected. The two tails at scale $10^{-22}$ have ceilings 16731966 and 5451838. The erased large-cut ceilings at scale $10^{-15}$ are 325186125, 769669437 and 80248452. H.8 plus these tests gives the five strict final comparisons. |
| C23 | With `--root` the same script checks the generated mesh, price values and all 817650 omitted weights, with the 279975 positive ones tested by a degree 50 lower sum. It checks all 51058 pairs of 13-component charged rows, caps, all 23023000 complex erased entries and the 481 maxima from the ten inputs per frequency. | The ten binary digests in the file identify the outputs of the full run. Entries with suffix 104 are integer numerators on the mesh $2^{-104}$. Entries under `peaks24` have denominator $10^{24}$. The comparisons on the original evaluation, including the 184-bit ball arithmetic and the native fixed-point kernels, use H.1–H.8. This script checks selected stages and error bounds. |
| C25 | [coefficients156.py](../../scripts/prime-gaps-156/coefficients156.py) forms the full polynomial from all slot matchings, checks the assignment count and changes the center by the exponential of a derivation. | The five tables including rounded coefficients and ordering are reproduced byte for byte, 19219 records at center 1 and 30596 at each of the other four centers. Omitting the norm subtraction is rejected. |
| C26 | [bands156.py](../../scripts/prime-gaps-156/bands156.py) checks Appendix I on the $10^{-5}$ mesh, bounds profile products three ways, and applies the 99 rounded moments in [bands.json](data/bands.json) to both the main and the Cauchy estimate. It evaluates the new comparison from the 512 fresh rows. | With `--flint --root` the moments at scale $10^{-60}$ were regenerated with the rule of order 24, 160-bit evaluation and length-4000 transforms. The calculation also verifies 4096 complex entries of the unmarked table including reflections. A negative moment is rejected. The [cutoff experiment](notes/frequencies.md#the-cutoff-experiment) uses `--survey`. |
| C27 | [sites156.py](../../scripts/prime-gaps-156/sites156.py) checks the two-component quadrature data at orders 24 and 28, the ellipse and arithmetic constants, 4500 densities on the positive half and 28 atoms, seven at zero. | The integrated analytic error bound is $15530\cdot10^{-24}$. With `--root` it independently evaluates all 768 phases, 24576 Fourier moments and 256 endpoint factors with 384-bit balls, including the zero cases and signs. |
| C28 | [residues156.py](../../scripts/prime-gaps-156/residues156.py) checks both recurrences, constants, signs and exact polynomial derivatives, endpoint differences and integrals up to degree 48. | With `--root` the Bernoulli polynomial calculation uses 896-bit ball arithmetic, including subtraction of the terms below 1536. All 1918070 complex coefficients have errors below $2^{-97}$ per component. Changing one term at displacement zero fails. |
| C29 | [contraction156.py](../../scripts/prime-gaps-156/contraction156.py) verifies the interpolation polynomials at 3, 5 and 7 nodes, product bounds, prefix order, and all 3328 decimal conversions. Duplicate and wrongly ordered words fail. | With `--root` it rechecks 52 jump totals, 256 denominators, 43264 background projections and 6144 powers. It also compares all 125321216 entries of the power vectors for both exponents and background choices in each ordering, using inward dyadic rounding of the allowed relative interval. All 295026688 packed complex entries and the half-line radii give [contraction.json](data/contraction.json). That file records the data digest, extrema and all 35 sets of bounds. |
| C30 | [radial156.py](../../scripts/prime-gaps-156/radial156.py) checks the digest of the input power sums, the block indices and the ranges of centers and radii in [radial.json](data/radial.json). | The live check evaluates all 398591232 low and 897122304 high complex balls. It tests finiteness, the sign and size of each radius, center sizes and reversal outside the self-opposite residues. The file records four maxima as exact hexadecimal floats and a digest of all outputs in each block of 32 frequencies. The proof of inclusion is in Appendix K. |
| C31 | [verify156.py](../../scripts/prime-gaps-156/verify156.py) reads only the PG156 file inventory and invokes the 19 programs in the order above the table, including a second run of `check156.py`. | It rejects duplicate and missing rows, checks each hash, verifies any release pair against the reading copies, compares every line with [the saved output](arithmetic-output.txt), and checks the hashes again. Only the explicit live commands below rerun the large enclosures. |
| C32 | [numbers156.py](../../scripts/prime-gaps-156/numbers156.py) encodes the numerical parameters and tests both directions against the pinned archive. [numbers.json](data/numbers.json) has 523064 bytes and SHA-256 `f09f383320be2371bdd764c950d1905926cebb3059d2f0e32dba736bc247178c`. A missing triangular entry is rejected. | These are numbers selected from the witness, prices, shares, mixture, the five required residual rows, the five positive matrices and the dyadic rules. To generate at a new path give `--save NEW.json`. This does not extract third-party programs. |
| C33 | [offline156.py](../../scripts/prime-gaps-156/offline156.py) checks all five cell bounds, reconstructs the price and norm sums, computes the three losses from the mask bounds and the stored forms, recovers the five coefficient digests and uses the moments for two estimates of the tail. | The signed combination uses both binary64 and a nearest-integer conversion of each decimal. The extra radius is added before multiplication by the frequency multiplicity. It gives the same upper bound on $D_{\rm int}$ and the same lower bound on $\mathfrak L$. Two negative radius tests are rejected. [Output](offline-output.txt). |

### Five residual costs

All upper integers have denominator $10^{18}$. The last column is the cap actually paid in the current argument. The prime case is included in each row.

| Row | $200a$ | $200\zeta$ | Cells | Rounded upper integer | Cap |
| --- | ---: | ---: | ---: | ---: | ---: |
| 1 | 86 | 44 | 2990 | 429146525630551591 | .4292 |
| 2 | 87 | 42 | 4607 | 585952401576009935 | .5860 |
| 3 | 88 | 40 | 7480 | 735325867040511424 | .7354 |
| 4 | 90 | 37 | 21963 | 1039061422299779527 | 1.0400 |
| 5 | 93 | 32 | 168233 | 1338579640035673761 | 1.3395 |

### Exact outcomes

All entries have denominator $10^{18}$. The base lower endpoint is 955507995706169844. Subtract 19679649802718 for the prime deletion, 302887000899400 for the ordinary deletion and 135521313791279 for the last two rows. The table distinguishes the auxiliary surplus printed in the original combined report from the surplus after paying for these rows.

| Frequencies | $D_0$ upper | Archive auxiliary surplus | Auxiliary after separate rounding | Surplus after surcharge |
| ---: | ---: | ---: | ---: | ---: |
| 192 | 954978513403983774 | 206915651483953 | 206915651483952 | **71394337692673** |
| 256 | 954975308723322911 | 210120332144817 | 210120332144815 | 74599018353536 |

The archive computes its auxiliary surplus before separately rounding the costs to the displayed scale. Using each displayed upper bound costs a further one unit at 192 and two at 256. The last column subtracts the surcharge from the more conservative value.

Read the large JSON integers with an arbitrary-precision parser, for example `json.loads` in Python. A binary64 conversion of an 18-digit integer can display an incorrect final group of digits.

### Marked terms and comparison at 256

The [256-frequency working notes](notes/frequencies.md) treat the total and difference variables separately. The original auxiliary outputs in the preceding table use different error bounds from the ones below. The following calculation is the one used in Theorem 1.5. All numerators have denominator $10^{18}$.

| Contribution | Upper integer |
| --- | ---: |
| Norm | 999999664309128360 |
| Low center | −45038951833186840 |
| High center | −759231783144 |
| Error after multiplying by 1.1 and adding $511\cdot10^{-12}$ | 16087628109819 |
| All aliases and all omitted frequencies | 922858000000 |
| Total unrestricted cost | **954976963730268195** |

Subtract this cost and the three losses above from 955507995706169844. The lower integer is **72944011408252**. Replacing 922858000000 by 2734607000000, using only Cauchy–Schwarz in the radial estimate, gives **71132262408252**. These are bounds in ordinary mathematics. Theorem 15.2 converts strict positivity to a PA proof by a different computation involving no floating point.

## Rebuilding the external inputs

The original [ZIP](https://jihaoliu.org/papers/prime-gaps-156-verification.zip) has SHA-256 `356e3b1e6a5bc5b8177694fff1e8a786735658d92a7b67b98186470122a3fbcc`. Its internal `SHA256SUMS` has SHA-256 `5f6d0b754024e06c8a465586a905923ebbbd906fccf19c6f6118b13871820192`. Use a clean, expendable directory on a machine with sufficient space. The author's reference environment is arm64 macOS with Apple Clang 21, Python 3.12.10, NumPy 2.4.6, python-flint 0.9.0, FLINT 3.6.0, GMP 6.3.0 and MPFR 4.2.2. Allow at least 15 GiB for scratch. The original shell scripts constrain thread counts and floating-point flags. On a suitable Unix build host use the author's command from the fresh extraction. The quick mode only adds previously recorded rows.

```sh
python3 -B "$S/replay156.py" "$Z"
R=$(mktemp -d)
unzip -q "$Z" -d "$R"
(cd "$R/verify156" && sh run.sh extended)
python3 -B "$S/replay156.py" "$Z" --root "$R/verify156" --json "$R/new-receipt.json"
```

A different compiler or system library can produce a different binary digest or last-bit changes in the errors. The last command checks the regenerated values and records these differences. It demands equality of the reported numerical endpoints. Only compare an existing receipt byte for byte when expecting the same build. Preserve the separate extracted tree to investigate any discrepancy.

### Run used here

The x86-64 Windows replay used CPython 3.12.14, NumPy 2.4.6, python-flint 0.9.0 and its FLINT 3.6.0 runtime, with UCRT64 FLINT 3.6.0, GMP 6.3.0 and MPFR 4.2.2 headers. The toolchain was LLVM-MinGW UCRT 20261215. The programs ran through noninteractive subprocesses with DLL dependency checks. The one source change was the following exact byte transformation of `edge/cert34/ball34.cpp` for the 32-bit width of `long` on Windows. The checkout of the original archive is preserved separately.

```python
u = re.sub(rb'\blong\b', b'long long', original)
windows = re.sub(rb'(?<=\d)L\b', b'LL', u)
```

The replay checker enforces precisely that change if the source differs. The launcher used the four shell recipes `unmarked.sh`, `radical/mask34/tight/run.sh`, `build-ordinary.sh` and `tail.sh` with the same program arguments and split the contraction ranges into disjoint batches covering all indices. Compilation used `-O3 -fno-fast-math -ffp-contract=off -fno-strict-aliasing`, C++17, C++20 with `-ftrapv` for the masks, and `-Wl,--stack,67108864`. File line endings of `ext48.in` and `ext48.balls` were normalized to LF before hashing. The [receipt](data/receipt.json) includes original and changed source hashes, generated files, input hashes, the two frequency reports and exact largest deviations. The extraction's unchanged files were compared to the ZIP again after the run.

* Regeneration of all 3477 shells gave `ext48.balls` SHA-256 `986ec143b8887d6aa98cb586344542846e76c72a74a198dc057de84455ea730b`. The zero and transformed-basis checks and the quadrature panel audit ran. [shells.tsv](data/shells.tsv) uses tabs for the eight integer fields per row. No conversion to floating point is involved.
* The five mask outputs in units of $10^{-11}$ were 273207, 97232, 228444, 110175 and 8331, in the order $(m_B,m_C,m_{BC},S_F,S_U)$. Both the direct and virtual stages were run, followed by their cross-check.
* The packed site comparison checked 295026688 stored complex values. The selected evaluations in the separate radial test (1296 values) and the site and spectral spot checks are supplementary. The archived rows are compared separately from generation.
* [paired256.txt](data/paired256.txt) starts with the library digest, followed by alternating low and high lines at indices $2\nu$, $0\le\nu<256$. Their 512 centers were identical to the archived ones. Of the error entries, 571 low and 1474 high entries changed by at most $1/2^{73}$ and $5/2^{73}$ respectively. The rounded aggregate endpoints were identical. Both fresh reports passed the original `checktotals.py fresh 192 256` and the separate integer checks.
* The saved [arithmetic output](arithmetic-output.txt) consists of the mathematical lines emitted by the checkout-layout test, in the command order above. Local path and process messages are omitted. The full-replay comparison is separate and gives the linked receipt. No native binary is distributed.

### Additional checks on the completed run

Generate the raw dyadic roots and weights before changing any interval, and compare the live binary files. The latter command assumes the same inputs and generation environment for binary digests. To record another run, supply `--save "$R/new-masks.json"` on the last command and compare the mathematical fields as well as the file digests. Both save options require new paths.

```sh
python3 -B "$S/nodes156.py" --flint --save "$R/new-gauss.tsv"
cmp "$R/new-gauss.tsv" "$P/data/gauss.tsv"
python3 -B "$S/masks156.py" "$Z" --root "$R/verify156"
```

The two output digests in this run are `b8f9db1ed1aaae75e37c53d99c11515f3156f02c116236446aa71b0d71ec2997` for the node table and `b19a201accaed46d2203bfde6fb4f2b1deed00ab0cd1e61e6611ec5e984fd155` for the maxima and hashes. The extended comparison made a new file. The checkout run then tested both tables using rational arithmetic. See the [working calculations](notes/quadrature.md).

### Checking the marked calculation after the external run

Use the directory from the extended run above. The commands through `contraction156.py` only read data from it. The last command additionally needs the trusted shared library just built. Do not load a binary from an untrusted source. The file name ends in `.dylib` in the source recipe, including the replay reported here. Pass the digest of the actual trusted build. The hash is an identity check and does not establish trust.

```sh
V="$R/verify156"
python3 -B "$S/coefficients156.py" "$Z" --root "$V"
python3 -B "$S/bands156.py" "$Z" --flint --survey --root "$V"
python3 -B "$S/sites156.py" "$Z" --root "$V"
python3 -B "$S/residues156.py" "$Z" --root "$V"
python3 -B "$S/contraction156.py" "$Z" --root "$V"
LIB="$V/main/cert156/dual/libdual34v2.dylib"
BUILD=$(python3 -c 'import hashlib,sys,pathlib; print(hashlib.sha256(pathlib.Path(sys.argv[1]).read_bytes()).hexdigest())' "$LIB")
python3 -B "$S/radial156.py" "$Z" --root "$V" --load-build "$BUILD" --save "$R/new-radial.json"
```

Use `--save` and a fresh path also for the band or contraction reports to inspect differences between builds. Without a save path those two programs check equality with the recorded file. The radial program pins the power-sum input and always checks the table bounds and reversal identities on live data. If the build and platform match, omit `--save` to require all its binary hashes to agree. The radial program in default mode reads the saved maxima. The later checks do not require storing another complete set of radial tables on disk.

| File | SHA-256 in this calculation |
| --- | --- |
| [Moments](data/bands.json) | `ce8b2906080e56f73257202ff09e5c4905f2bbef055ae479c10d707f11bbcfd8` |
| [Majorants](data/contraction.json) | `64aeef3bf76ee6996e71e42d303186e27da51935e1e6231fbc6ab17bb92062ac` |
| [Radial maxima and digests](data/radial.json) | `fb4e4c210dea44aa182d40dafd13baeac6da1fb98371a25474f249568efe0f22` |
| Dual library used locally | `77c7f37f465e27c6b7b93722c214153f56c9c33a9176b9669683d78170e9ed76` |

### Output from the regenerated files

[Enclosure output](enclosure-output.txt) records the mathematical lines of the live comparisons in this order. Run C29, C28, C27, C26 (without `--survey`), C25 and C23 on the extended directory, then the final comparison of C1 using the filed receipt, and finally both C30 on the live tables and C30 on the saved report. The independent `--survey` run feeding the nine-cell [comparison](notes/frequencies.md#the-cutoff-experiment) is separate. The file contains no shell commands or host paths.

### Computational assumptions

The computations use ordinary integer and rational evaluation, outward ball arithmetic, the indicated compiler flags, binary64 with rounding to nearest, gradual underflow and explicit fused operations. No proof assistant has verified these implementations or hardware. The small programs for the retained files and the additional live tests have different scopes as specified in C1–C33. The 256-frequency argument requires the analytic and rounding estimates in Appendices G–L together with their full computations. The shorter condition N3 of Corollary 1.4 is not needed. The full lower sum of §15.1 is specified by its generator and its mesh bound. It was not expanded.
