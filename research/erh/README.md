# The extended Riemann hypothesis in Peano arithmetic

**Working manuscript · 16 December 2026 · 254 pages**

[Read the PDF](erh.pdf) · [LaTeX source](erh.tex) · [Proof inventory and open checks](CHECKS.md) · [Project and sources](PROJECT.md) · [Research handoff](RESEARCH.md) · [Run the checks](COMPUTATIONS.md)

We ask for one proof in first-order PA that works for every number field. The manuscript proposes a conversion of [OpenAI’s proof for Dedekind zeta functions](https://github.com/openai/math/tree/d8a83e95f2784780115951f4e26343f0de305676/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026). It is a **candidate proof under review**. The assembled mathematical argument has not completed Protocol A verification. No independent referee report or machine-checked derivation is claimed.

## What is in the paper

A finite record describes a field, a disk strictly inside one side of the critical strip, and a rational polynomial calculation. A single coefficient must dominate the others and the analytic error on the boundary. Proposition 3.1 establishes both directions of this test, including the case of a zero of higher multiplicity. The PA target is that every record fails.

The two long arguments meet in §20.8, pp. 194–195. The arithmetic estimate forces a normalized excess to have nonpositive upper limit. The geometric estimate makes it grow at least as a positive multiple of the square root of the logarithm of the multiplicity. Both use the same tensor, field, prime and pair of tensor functionals. The manuscript gives the proposed proofs of both estimates and treats the arithmetic needed to compare them.

| Read first | Pages | What to check |
| --- | ---: | --- |
| §§1–3 | 1–13 | The numerical sentence, compactness and the rational zero test |
| §§N1–N4 | 14–41 | Cyclic reciprocity, analytic continuation and a prime excess valid for every required dilation |
| §§P1–P2 and F1 | 42–75, 230–253 | The construction of a common tensor functional and its finite-place specializations |
| §§4–5 | 76–85 | Definitions and the two opposing bounds, Theorems 5.4 and 5.5 |
| §§6–12 and S1–S3 | 86–139, 196–211 | Pressure estimates, finite-place congruences, countable spectral cuts and finite differences |
| §§13–20 and G1–G5 | 140–195, 212–229 | The family of finite tensors, the multiplicity test, the integral circuit and the final comparison |

## Where to resume

The first priority is to audit the finite computation in §F1 together with the plane and height arguments in §P1. Then check the uniform choice of functionals in Theorem P2.1 against §11 and the common family in Proposition G5.1 against Definition 5.3. The [inventory](CHECKS.md) distinguishes local checks from the remaining end-to-end review.

The [rational verifier](zero_test.py) and the two coefficient calculations are reproducible diagnostics. No finite run settles the universal assertion. The [working notes](RESEARCH.md) include individual mathematical drafts and findings. The [source license](LICENSE-OpenAI.txt) applies to the adapted OpenAI material. Earlier tagged results are governed by the [repository release register](../../verification/releases.md).
