# Research notes on the 156 bound

[Current paper](prime-gaps-156-pa.pdf) · [Proof inventory](CHECKS.md) · [Sources](SOURCES.md) · [Findings](REVIEW.md) · [Reproduction](COMPUTATIONS.md)

This handoff covers the work on the PA interpretation of 156 begun on 17 December 2026. It covers [pg156-v1.0.0](../../verification/public/revisions.md#entry-pg156-v1.0.0), including the working papers listed below. The [release review](REVIEW.md#first-release) refers to this first tagged edition. No previously tagged Peano Proofs article is being revised here. The aim is a proof for an arbitrary lower cutoff, and the convention for a gap is the difference between consecutive primes.

## Original mathematical material

| Text or calculation | Provenance and content | How to read it |
| --- | --- | --- |
| [First assembly](notes/first-assembly.tex) | Original 47-page agent manuscript, retained byte for byte. Includes the first finite-cover argument, estimates, sieve comparison and proposed numerical justification. | **Superseded.** The statement of an unconditional proof by reference exceeds the evidence. Its title and theorem are historical. |
| [Changes leading to 55 pages](notes/draft55.diff) | Lossless difference between the first source and the next retained assembly. Includes the determinant calculation on products of curves, real-trace argument, cut tests, coherent padding, signed costs and two-mark transform. | Apply to the first assembly only. Historical working text. |
| [Changes leading to 57 pages](notes/draft57.diff) | Lossless difference from the 55-page source. Includes the grouped convolution expansion, the support tuple before Fourier separation and the explicit small-subset calculation. | Apply after the preceding change. The unconditional heading still belongs to a draft. |
| [W60](../history/editions/pg156/W60) | First uploaded manuscript with TeX, PDF and notes, preserving the two conditional results and direct lower sums. | The referenced version predates the six analytic appendices. |
| [W95](../history/editions/pg156/W95) | The second working paper includes the derivation of the four distribution estimates from a single universal arithmetic sentence. | Theorems 1.1, 1.2 and 15.2 specify the distinct reductions. |
| [Distribution calculations](notes/distribution.md) | Mathematical notes begun during W95 on matrix signs, simultaneous periods, two residue cancellations and competing diagonals. The two final sheets added for this edition treat the signed discrepancy and the margin on S18 and S79. | Read together with C16–C17, Appendices A–F and [the changes after W60](REVIEW.md#second-working-paper-w95). |
| [W103](../history/editions/pg156/W103) | Third working paper, including the finite-field proof, with arithmetic treatments of the curve calculation, integral trace, degeneration, weights and ramification. | Theorem 1.3 still needs a proof of positivity to give an unconditional result. |
| [Finite-cover sheets](notes/curves.md) | Agent-authored calculations from W103 on even group order, signs of the transport, local freeness, repeated points and the moving pole. The additional sixth sheet records the finite splitting argument and the norm of a function for this edition. | See the [record for W103](REVIEW.md#third-working-paper-w103) and C19. |
| [W116](../history/editions/pg156/W116) | Adds the two numerical appendices, the ordinary margin under N3 and Corollary 1.4. | Read §§15–17 and Appendices G–H with [the review](REVIEW.md#fourth-working-paper-w116). |
| [Quadrature calculations](notes/quadrature.md) | Original calculations for the Legendre weight, moving average, transform error and small-cut domination. Includes the failed mixed-scale node argument. | [Node intervals](data/gauss.tsv), [spectral maxima](data/masks.json), and C21–C23. |
| [W256](../history/editions/pg156/W256) | Adds the argument in Appendices I–L, the mesh index in §§15.1–15.2 and the proof of Theorem 1.5. | The shorter 192-frequency comparison remains conditional. |
| [Fourier calculations](notes/frequencies.md) | Original mathematical notes made during this change. Nine cutoff estimates, two methods of summing the powers on residue classes, reflected lines, error propagation, and the choice of mesh. | [Moments](data/bands.json), [majorants](data/contraction.json), [radial ranges](data/radial.json) and C25–C30. |
| [Integer parameters](notes/integers.md) | New mathematical sheet for the release on the needed rational parameters, both signed totals and inward rounding of the vector powers. | [Six arrays](data/numbers.json), [offline output](offline-output.txt) and C32–C33. |
| [Arithmetic working files](../../scripts/prime-gaps-156/) | Agent-written integer, rational and polynomial calculations, mutation tests, provenance check and lower-sum examples. | Follow the per-program table in [COMPUTATIONS.md](COMPUTATIONS.md). |
| [Shell intervals](data/shells.tsv), [fresh rows](data/paired256.txt), [report](data/receipt.json) | Derived numerical records from a new run of the external verifier, with machine paths omitted. The first two use normalized whitespace. The report compares the live numerical results to the pinned external archive. | The first line of the paired file is the digest of the dual library. Each subsequent pair of rows has the same frequency index. |
| [Calculation sheets](notes/calculations.md) | Edited mathematical working notes prepared with the handoff. Intermediate identities, sign tests and failed shortcuts. | These explain the choices and checks in the live paper. They are additional notes, separate from the original drafts. |

The [history program](../../scripts/prime-gaps-156/history156.py) reconstructs all three historical sources without changing the checkout. To write the restored documents to an empty directory, run the following from the repository root, with a new output path. The source of each draft compiles on its own.

```sh
python3 -B - <<'PY'
from pathlib import Path
import sys
sys.path.insert(0, "scripts/prime-gaps-156")
import history156
out = Path("pg156-drafts")
out.mkdir()
for name, draft in history156.recover():
    with (out/Path(name).with_suffix(".tex")).open("xb") as f:
        f.write(draft)
PY
```

## Development of the proof

**Finite fields.** The Cauchy and complete-sum argument in the distance-graph work gives an elementary sublinear bound in a different problem. Here powers close to the terminal cutoff require square-root cancellation at every good prime, including for four matrices in different coordinates. A certificate for a finite list of small primes cannot handle that. The first draft tried to work on rational curves throughout. Its expanded §§3–8 retain that approach, using a framed torsor at the punctures, finite systems of covers and one Fourier deformation. The local monodromy test needs the inertia action as well as the trace bounds. The [questions G1–G3](REVIEW.md#analytic-checks) led to [the new arguments in W103](REVIEW.md#third-working-paper-w103).

**Small conductors and the hybrid sieve.** The explicit formula techniques in the ERH work suggest treating contours with explicit tails. Here an effective modulus for every exceptional zero is unnecessary. A dichotomy on a number predicate followed by a fixed exceptional character suffices. Distinguish this from a common constant for the varying convolution arrays. The later 158 manuscript adds an argument for Young's estimate. The two exponent improvements are relevant because their iteration is numerical induction only once both implications have been proved at the required strength. [The source table](SOURCES.md) identifies the precise chapters.

**Labels.** The lower-level and higher-level decompositions can share a single finite convolution algebra. Clipping at $x^\eta$ before taking a convolution inverse leaves one unconstrained smooth variable per free block. Requiring a base tuple after separation would be unsound because Fourier factors are nonzero off the original support. In [the second change](notes/draft57.diff) a box is discarded or witnessed before it is separated. For the last two C rows the old prices are too small. The exact increase is recorded in the display defining $d_\ell$ in §14.7. The five-prime table uses all three small-subset counts.

**Numerical work.** The signed center is too small to justify discarding its error terms. We recomputed the original arrays and also used exact rational summation of their endpoint data, a distinct bin recurrence, a full square grid and direct multiplication of polynomials for the two-mark transform. The [five residuals](COMPUTATIONS.md#five-residual-costs) include the smaller supports. [The findings](REVIEW.md) distinguish mismatches at the last bits of the error columns from proofs of analytic validity.

**Alternative criterion.** Evaluate the limiting comparison with the actual restricted arrays. The logarithmic singularity in the Cauchy majorant then never appears. Inclusion–exclusion and affine parameterizations of the two line measures give finitely many piecewise elementary integrals. The strict positivity of their signed sum is equivalent to the success of a finite rational lower sum. At most 143300 fragment variables are needed per side. Bounding the number of cuts yields the fixed index in [the last calculation](notes/frequencies.md#counting-the-pieces). This was added after the three historical assemblies. It isolates the numerical issue from the unbounded distribution problem.

**Signed calculation.** At 192 frequencies, a direct majorant using two integrations by parts cost more than the available margin. The extended computation made a different proof possible. At 256, even a Cauchy bound works. The calculation with two integrations improves the margin further. For each retained frequency the radial sum still runs over infinitely many integers. A transform of Bernoulli polynomials gives a second way to sum the high terms by residue class. The derivation acting on the marked variables gives an exact check of the five changes of center. The [Fourier calculations](notes/frequencies.md) develop these arguments and explain why coincident lines, the extra endpoint phase and signed interpolation all matter.

**Revisions after W256.** The estimate of the discrepancy of a smoothing error is made before summing absolute discrepancies for individual moduli. The full sum and the sum of principal means are estimated separately. See [the decomposition and the two close rows](notes/distribution.md). The [last curve calculation](notes/curves.md#6-passing-between-valuations-matrices-and-classes) explains why the lifting is done on a fixed finite covering. For [the powers](notes/integers.md#a-directed-test-for-the-powers), a list of the distinct exponents alone does not test how the vector operations are evaluated at the original lengths. The repeated calculation uses both length arrays at every frequency. The [program](../../scripts/prime-gaps-156/verify156.py) also checks the older assemblies and replays the final comparison in a second way from integer parameters.

## Coverage and next steps

The historical source files and deltas preserve the surviving mathematical assemblies for this task. The deltas are a storage representation, with exact reconstruction tested, and contain no reconstructed prose. The calculation sheets are dated editorial additions. No separate set of original agent notebooks for this particular translation has been identified. Fine-grained intermediate edits between the retained drafts are not claimed as complete. No transcript, private correspondence, third-party full text, local machine identifier or raw execution log is part of the handoff. The original bundle is retrieved at the author's site. The full regeneration and source comparison need that bundle. The [offline arithmetic check](COMPUTATIONS.md#reproduce-from-a-checkout) uses just the extracted numerical parameters and the saved enclosures.

Theorem 1.5 uses the 256-frequency calculation to establish positivity. The remaining question for the optional 192-frequency path concerns the exact bounds of N3, including its smaller error allowances. Rechecking the main theorem does not require those bounds. A useful independent review can begin with the integral comparison in Appendix I and the operation counts in Appendix L, then work backwards from Corollary 8.2 through the uniform specialization and weight arguments. The [source concordance](SOURCES.md), [finding ledger](REVIEW.md), [file digests](SHA256SUMS) and the current Git revision identify the material under discussion.
