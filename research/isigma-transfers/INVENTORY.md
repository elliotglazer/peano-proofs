# Claims and inputs

[Statements](PROJECT.md) · [Findings](FINDINGS.md) · [Working mathematics](RESEARCH.md)

This is the inventory at the opening of the transfer studies. The four public PA sources and auxiliary papers below use the [public tree of 18 December](https://github.com/elliotglazer/peano-proofs/tree/6edd00c8bd8b5f804e899241593ad09293353378). The Vojta source is the [edition](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/releases/vojta-v1.0.0/vojta.tex). An input named here identifies a mathematical argument to be examined. A PA theorem alone gives no transfer of its proof.

| Claim | PA source and application under study | What is already available | Check required for the transfer |
| --- | --- | --- | --- |
| [F](flt/FEASIBILITY.md) | [FLT](https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/releases/v1.26.0/flt.tex), Lemma 3.1, Proposition 7.1 and §§7–9 | Cube and fourth-power descent, a reduction to a closed box for any prescribed cutoff and a proof generator for that box. | Derive the [new radical estimate](https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/releases/v1.28.0/abc4.tex) at $N=3$ in the weaker theory. Obtain a standard cutoff before appealing to the generator. |
| [Z](odd-zeta/FEASIBILITY.md) | [Odd values and $\pi$](https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/releases/v1.28.0/oddzeta.tex), Theorem 1.1 and the last comparison | Normalization and scale estimates. The finite precision bound is uniform in the degree and coefficient sum. | Use the [weak Schanuel argument](https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/releases/v1.28.0/schanuel-isigma1.tex) on full word spaces. Check the path, conjugate frames, active line and sampling. |
| [G](prime-gaps/FEASIBILITY.md) | [Gaps of 156](https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/releases/pg156-v1.0.0/prime-gaps-156-pa.tex), Theorems 1.2, 1.3 and 1.5, Corollary 8.2 and §9 | The single 256-frequency lower sum at $2^{30}$ and the arithmetic formulation of the sieve. | Check the uniform correlation estimate, specialization and weights and the small-conductor argument. Preserve the original numerical evidence and its version. |
| [V](vojta/FEASIBILITY.md) | [Vojta](../../releases/vojta-v1.0.0/vojta.tex), Theorem 1.1 and §§3–8 | The statement specifies the cuts, contacts and the role of the geometric promises. | Replace the general search principle and control the adaptive rank changes uniformly. Match the arithmetic obstruction, the joint count and the projection argument to the resulting extraction theorem. |
| [P](pl/FEASIBILITY.md) | [PL spheres](https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/releases/v1.29.0/pl-spheres.tex), (1.1)–(1.2), Proposition 3.1, Theorem 22.1 and Proposition 27.4 | Finite input and move verification, low-dimensional procedures, explicit high-dimensional witness obligations. | Study the varying-dimensional induction separately from smoothing and the analytic limit arguments. Feasibility only. |

The [ERH paper in weak arithmetic](https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/releases/v1.28.0/erh-isigma1.tex) has two different uses. Theorem 12.1 supplies the candidate comparison for F and V. Its rejection of a zero test for cyclotomic fields is the candidate small-conductor input in G. The latter requires a separate argument on each applicable character and the contour. The [induction review](https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/verification/induction.md) explains the status of the earlier arguments.

The individual studies identify candidate substitutions, not completed applications. No new numerical evaluation of the large prime-gap certificates is claimed in these studies.


## Assembled manuscripts and extensions

The first four manuscripts in the [reading list](README.md) state the proposed conclusions under $I\Sigma_1$. [Application checks for Z](odd-zeta/Z-record.md), [G, sieve](prime-gaps/G2-record.md), [V, rank and determinants](vojta/V1-record.md), [V, extraction](vojta/V2-record.md) and [V, geometry](vojta/V3-record.md) identify the individual review scopes. Additional readings and repairs are in progress. The [extended PL inventory](pl/PROJECT.md) gives the seven current assignments, including the newly added dimension four.

## Second reading, 19 December 2026

[Fermat's Last Theorem](flt/EDITION.md) and [the low-dimensional recognition theorem](pl/low-EDITION.md) have received an assembled author reading. The additional [complete-sum argument](prime-gaps/G1-record.md) supplies the finite-field inputs to the sieve. The independent application checks for [F](flt/Review), [Z](odd-zeta/Review), [G](prime-gaps/Review), [V](vojta/Review) and [P](pl/Review) include their own original calculations and limitations. [H](pl/H-record.md) checks the proof uniform in $d\ge6$ and the filling criterion at $d=5$. The latter still requires the [construction](pl/E.tex) to prove the five-dimensional case.

## First joint manuscripts

For the full scientific readings of the number-theoretic papers consult [F](flt/EDITION.md), [Z](odd-zeta/EDITION.md), [G](prime-gaps/EDITION.md) and [V](vojta/EDITION.md). Each identifies the precise uniform conclusion and its inputs. The [three-dimensional manuscript](pl/three.tex) assembles compact evolution, the uniform neighbourhood estimate and the finite tree argument. The [four-dimensional argument](pl/four.tex) separates the positive construction of the marked input from its universal obstruction. The [higher-dimensional paper](pl/high.tex) now includes the actual construction in dimension five. The joint papers have separate final checks.

## Current author checks

For each line, the edition record links the theorem and claim inventory, reviewed dependencies, computations, findings, limitations and handoff. Earlier open findings retain the status at their own working revisions.

| Paper | Scope | Edition and evidence |
| --- | --- | --- |
| [Fermat’s Last Theorem](../../releases/flt-isigma1-v1.0.0/flt.pdf) | All exponents $m\ge3$ and positive bases, with an explicit radical inequality | [TeX](../../releases/flt-isigma1-v1.0.0/flt.tex) · [Record](../../releases/flt-isigma1-v1.0.0/README.md) · [Notes](flt/RESEARCH.md) |
| [Odd zeta values and $\pi$](../../releases/odd-zeta-isigma1-v1.0.0/odd-zeta.pdf) | Uniform rational nonvanishing and its algebraic independence consequence | [TeX](../../releases/odd-zeta-isigma1-v1.0.0/odd-zeta.tex) · [Record](../../releases/odd-zeta-isigma1-v1.0.0/README.md) · [Notes](odd-zeta/RESEARCH.md) |
| [Gaps between primes](../../releases/gaps156-isigma1-v1.0.0/prime-gaps.pdf) | Consecutive primes at distance at most 156 in every sufficiently large interval $(x,2x+156)$ | [TeX](../../releases/gaps156-isigma1-v1.0.0/prime-gaps.tex) · [Record](../../releases/gaps156-isigma1-v1.0.0/README.md) · [Notes](prime-gaps/RESEARCH.md) |
| [Truncated Vojta inequality](../../releases/vojta-isigma1-v1.0.0/vojta.pdf) | Uniform search on the specified presentations, with a prescribed constant in positive dimension | [TeX](../../releases/vojta-isigma1-v1.0.0/vojta.tex) · [Record](../../releases/vojta-isigma1-v1.0.0/README.md) · [Notes](vojta/RESEARCH.md) |
| [PL Poincaré in dimensions 0–2](../../releases/pl-low-isigma1-v1.0.0/pl-low.pdf) | Recognition, certificates and explicit move bounds from the input complex | [TeX](../../releases/pl-low-isigma1-v1.0.0/pl-low.tex) · [Record](../../releases/pl-low-isigma1-v1.0.0/README.md) · [Notes](pl/low-RESEARCH.md) |
| [PL Poincaré in dimension 3](../../releases/pl-three-isigma1-v1.0.0/pl-three.pdf) | Uniform existence of a trace from the link, loop and homology data | [TeX](../../releases/pl-three-isigma1-v1.0.0/pl-three.tex) · [Record](../../releases/pl-three-isigma1-v1.0.0/README.md) · [Notes](pl/three-RESEARCH.md) |
| [PL Poincaré in dimension 4](../../releases/pl-four-isigma1-v1.0.0/pl-four.pdf) | Negative case. A fixed certified complex with no trace to the simplex boundary | [TeX](../../releases/pl-four-isigma1-v1.0.0/pl-four.tex) · [Record](../../releases/pl-four-isigma1-v1.0.0/README.md) · [Notes](pl/four-RESEARCH.md) |
| [PL Poincaré in dimensions 5 and higher](../../releases/pl-high-isigma1-v1.0.0/pl-high.pdf) | One construction uniform in the dimension, including a filling in dimension five | [TeX](../../releases/pl-high-isigma1-v1.0.0/pl-high.tex) · [Record](../../releases/pl-high-isigma1-v1.0.0/README.md) · [Notes](pl/high-RESEARCH.md) |
