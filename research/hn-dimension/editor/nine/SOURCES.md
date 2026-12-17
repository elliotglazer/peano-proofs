# Source and verification ledger

This ledger covers [the main text](nine.tex) and [the certificate argument](BASE.md). The case-specific proof and the finite computations together prove the inputs here. The provenance of the ideas and certificate is given below.

## Mathematical inputs

| ID | Evidence | Use and checks |
| --- | --- | --- |
| N01 | [BASE A](BASE.md) | Fourier expansion on a full-rank period torus, the spherical normalization, latitude law, Legendre recurrence, Bessel phase and energy formulas. These are derived there. The standard background facts are Parseval on an orthonormal basis, density of polynomials on compact sets, orthogonal projection, integration by parts, invariance of probability Haar measure, Fubini and Cauchy–Schwarz for finite measure spaces. The period translations supply uniform marginals even at a fixed angle. |
| N02 | Ali Uyar, [Unit-Distance Avoidance in Three-Space](https://doi.org/10.5281/zenodo.25132596), version 2, 12 December 2026. [Part I, §2](https://github.com/aliuyar1234/verified-math-bounds/blob/446dcfe64dc98fa6cf2015844a116bbc12b0162e/175-chromatic-number-r3/PAPER.tex#L69-L449), [§3](https://github.com/aliuyar1234/verified-math-bounds/blob/446dcfe64dc98fa6cf2015844a116bbc12b0162e/175-chromatic-number-r3/PAPER.tex#L450-L566) | Source of the spherical certificate. This is a preprint. We use the finite input of Theorem A with an explicit calculation and proof in [BASE B–D](BASE.md). Theorem B and all geometric arguments in Part II are outside the proof. |
| N03 | [Uyar’s Stage 2 record](https://github.com/aliuyar1234/verified-math-bounds/blob/446dcfe64dc98fa6cf2015844a116bbc12b0162e/175-chromatic-number-r3/record.json) | Legendre degree cutoff 134, continuation through 16384 and two parity bounds. The threshold for the background field is $.1234<1/8$. The nonzero tests, checked cones, signs, ordered incidences, scalar rounding, original profile and limit are identified in [BASE B–D](BASE.md). This data file is the only numerical witness used. |
| N04 | [Independent checker](https://github.com/aliuyar1234/verified-math-bounds/blob/446dcfe64dc98fa6cf2015844a116bbc12b0162e/175-chromatic-number-r3/independent.py) and [audit](https://github.com/aliuyar1234/verified-math-bounds/blob/446dcfe64dc98fa6cf2015844a116bbc12b0162e/175-chromatic-number-r3/AUDIT.md) | This is Uyar’s second implementation. The necessary arithmetic branch is justified directly in [BASE](BASE.md). Its [replay](independent.txt) passed 36,783 intervals, maximum depth four, analytic tail from 12,261. The threshold supplied by the caller is exactly $1241/10000$. The program verified the matrices and triangle signs before this calculation. |
| N05 | [Primary checker](https://github.com/aliuyar1234/verified-math-bounds/blob/446dcfe64dc98fa6cf2015844a116bbc12b0162e/175-chromatic-number-r3/harmonic_check.py) and [analytical reduction](https://github.com/aliuyar1234/verified-math-bounds/blob/446dcfe64dc98fa6cf2015844a116bbc12b0162e/175-chromatic-number-r3/DENSITY_PROOF.md) | [Corroborating replay](primary.txt) passed 16,526 matrices, 103,076 grid values and 5,425 intervals with an analytic tail from 17,179. The independent replay in N04 suffices. |
| N06 | [Analytic extension](nine.tex) §§2–5 and [additional check](check_nine.py) | Weighted central differences, zeroed rows, angular interaction sums, spectral loss and gain, and scale average. The [output](check.txt) includes a final upper bound rounded up to $124954$ millionths. The unrounded inequality is strict. The base reconstruction matches N04 for all 331 nonzero scalar terms, 135 low-degree blocks, derivative data, cosine and origin. See [controls](controls.txt). |
| N07 | [Rotations with squarefree norms and finite distance graphs in three dimensions](https://github.com/elliotglazer/astra-6-3-math/blob/hadwiger-nelson-v1.0.0/hadwiger-nelson/releases/v1.22.0/hopflight.tex), Theorem 1, [argument and verification](https://github.com/elliotglazer/astra-6-3-math/blob/hadwiger-nelson-v1.0.0/hadwiger-nelson/verification/hopflight.md) | This is the linked project argument for finite transfer. Its half-open periodic tables form a subset of the colourings in our theorem. The distribution on the singleton length one gives $B_0=1$ and $\mu_{8,\lambda}\ge2^{-136}$ even if the infimum is not attained. With $u=2^{136}$ one obtains $h=146$, $X=2^{146}$ and $2^{X^{14}}=2^{2^{2044}}$. Part 2 gives an induced graph of chromatic number exactly nine. Part 3 bounds polynomial heights and degrees for the same points. |
| N08 | Elementary constants in §5 | The cosine integral follows by Tonelli on a nonnegative integrand and an elementary Laplace integral. The bound $\pi<22/7$ also follows by integrating $x^4(1-x)^4/(1+x^2)$ on $[0,1]$, obtaining $22/7-\pi>0$. Rational checks retain both endpoints of each scale regime. |

## Source versions and reuse

The source directory is [175-chromatic-number-r3 at 446dcfe6](https://github.com/aliuyar1234/verified-math-bounds/tree/446dcfe64dc98fa6cf2015844a116bbc12b0162e/175-chromatic-number-r3). The [individual SHA-256 values](source.sha256) match the pinned commit’s own manifest, SHA-256 c520c86c77a4c10b13faa2182d218d3671be32e4d54a2c4cd514136b4887f44b. The [source author](https://aliuyar.dev/math/chromatic-number-r3-at-least-10/) identifies the manuscript and notes as CC BY 4.0 and the programs as MIT-licensed. The local handoff links these files by immutable revision. It redistributes no third-party data or programs. The new manuscript and appendix present a case-specific verification and new mathematical application.

The linked transfer is the source at the Hadwiger–Nelson v1.0.0 project tag, manuscript version v1.22.0. The TeX used has SHA-256 55c1e0837e176bf8583ef21ba8a3b72701f992d186a48baf9cfeaf346c45e57f. The PDF has SHA-256 0ea672de3d46a59bff4498c5c7ba95ab846aff6af9de894971958235ae4756f2. The linked verification file has SHA-256 d9d4b59997d7afa23ef0d5afbfd9d4180d7a661c2ef4a0cd05629a81e76cc562. The reuse is of that complete project argument. The present work rechecks its application and relies on its recorded underlying checks.

## Reproduction

Run in the supplement directory with CPython 3.9.6 or compatible and Tectonic 0.17.0. The programs use the standard library. The variable SOURCE denotes the absolute source directory within a checkout of the pinned public revision. The checkout commands can be omitted if that revision is already available. The two longer verifiers share no discovery or optimization dependency.

~~~sh
git clone --no-checkout https://github.com/aliuyar1234/verified-math-bounds.git build-source
git -C build-source checkout 446dcfe64dc98fa6cf2015844a116bbc12b0162e -- 175-chromatic-number-r3
SOURCE="$PWD/build-source/175-chromatic-number-r3"
HERE="$PWD"
mkdir -p build
(cd "$SOURCE" && LC_ALL=C shasum -a 256 -c "$HERE/source.sha256")
(cd "$SOURCE" && python3 -B -E -I independent.py record.json 1241/10000) > build/independent.txt
cmp independent.txt build/independent.txt
python3 -B -E -I check_nine.py "$SOURCE/record.json" > build/check.txt
cmp check.txt build/check.txt
python3 -B -E -I -O check_nine.py "$SOURCE/record.json" > build/optimized.txt
cmp check.txt build/optimized.txt
python3 -B -E -I controls.py "$SOURCE" --compare > build/controls.txt
cmp controls.txt build/controls.txt
(cd "$SOURCE" && python3 -B -E -I harmonic_check.py record.json 1241/10000) > build/primary.txt
cmp primary.txt build/primary.txt
python3 -B -E -I check_latitude_alt.py "$SOURCE/record.json" > build/latitude_alt.txt
cmp latitude_alt.txt build/latitude_alt.txt
SOURCE_DATE_EPOCH=1797490800 tectonic --keep-logs --keep-intermediates -o build nine.tex
LC_ALL=C shasum -a 256 -c SHA256SUMS
~~~

The author checked the source identities, mathematical reduction, complete integer replay N04, all production inequalities in the supplement and the six rendered pages. The local records exclude timing information and the operating system’s unrelated scheduling-priority warning. No assertion-based code is relied upon in the new scripts. Negative tests reject a wrong digest, altered certificate entries, bad geometries, pivots, angles, precision and polynomial inequalities. The controls file specifies the changes exactly. Repeating with optimizations produces the same extension output.
