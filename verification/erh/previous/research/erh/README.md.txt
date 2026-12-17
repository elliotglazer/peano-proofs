# The extended Riemann hypothesis in Peano arithmetic

**Working directory, 16 December 2026.** The goal is a single informal proof of provability in first-order PA, uniform over all number fields and the whole open strip. The source is [OpenAI, *The extended Riemann hypothesis for Dedekind zeta functions*](https://github.com/openai/math/tree/d8a83e95f2784780115951f4e26343f0de305676/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026), pinned to the 11 December preprint. The conversion is in progress. No claim of a completed PA proof or of Protocol A closure is made here.

[Project and sources](PROJECT.md) · [Numerical formulation and equivalence](zero-test.md) · [Arithmetic of spectral cuts](spectral-cuts.md)

## Progress

The [zero test](zero-test.md) gives a finite rational obstruction. Its equivalence with an off-line zero uses the specified analytic estimates. Those estimates also enter the passage to a Frobenius class. The [spectral argument](spectral-cuts.md) describes how to extract a countable algebra from failed finite programs, including the exceptional product at the origin.

| Part of the argument | Current mathematical task |
| --- | --- |
| Statement and conservation | Give a uniform elementary field presentation and justify the analytic and compactness arguments using arithmetical comprehension. |
| Cyclic reciprocity | Prove the local norm bound at wild places and the global identification of the ray quotient with the Frobenius action. |
| Zeta functions | Prove the functional equation and growth estimates, nonvanishing on the one-line, and the weighted prime estimate. |
| Prime excess | Produce one band with a strict gain for every required dilation. Track endpoint trimming and finite search. |
| Tensor comparison | Derive a common geometric functional and the finite-place specializations. Verify the finite plane argument. |
| Pressure | Justify the Witt operations, the radial integral and the sector bounds using arithmetical tables. |
| Multiplicity | Check the finite-place expansion, the cost of auxiliary masks and the use of a finite mesh for the pressure gain. |
| Construction | Track the geometric comparison, the integral circuit, and spectra of products of variable length. |

The intended final manuscript will give a continuous mathematical argument. These working notes record the derivations and possible failure points as they arise. The [release register](../../verification/releases.md) continues to govern earlier results.
