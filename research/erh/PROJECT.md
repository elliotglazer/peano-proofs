# ERH project agreement

The assertion is $\forall w\,\neg \operatorname{Bad}(w)$, with the primitive recursive test of [the numerical note](zero-test.md). Finite input includes the field polynomial, a disk and the truncation parameters. The aim is one proof in PA. We work in $\mathsf{ACA}_0$ for the analysis, verifying that each use of induction and comprehension has an arithmetical matrix with the previously constructed tables as parameters. The first-order conclusion then descends by expansion of any number model of PA by its definable sets.

The mathematical target is the Dedekind zeta function of every number field. No additional statement about Artin functions, short intervals, upper bounds on first counterexamples, or formal machine verification is included. The theorem on the real part of zeros is to be proved internally. It cannot be used as a premise of the conversion.

## Texts

* [OpenAI, 11 December 2026, ERH](https://github.com/openai/math/tree/d8a83e95f2784780115951f4e26343f0de305676/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026). Git blob d2783a3cb8cda729d9eec750c3a06c4036ba12ce, SHA-256 7231eac3da04b6f8792231b635667fc9b011441e90845778a89990e4068f2916. We follow the comparison of arithmetic and geometric excess in §§4–20.
* [OpenAI mathematics collection](https://github.com/openai/math/tree/d8a83e95f2784780115951f4e26343f0de305676/preprints) at the same revision. The arguments on arithmetic tensor geometry, adelic comparison and Euclidean tensor geometry must be justified in the same system.
* [Primitive Recursive Schanuel, review copy](../../verification/r32/earlier/schanuel-review.tex.txt), §4 and Appendix F. This is a source of working arguments for tensor comparison. The Schanuel assertion is not needed.

The preprints and review draft guide the argument. Any necessary unpublished input must be proved within the project or kept as an explicit condition. The working directory is private. Preserve existing tags and the review branch. The intended research output is a standard LaTeX paper with its PDF, a verification inventory, a findings register, the mathematical handoff and reproducible checks under [Protocol A, edition 2](https://github.com/elliotglazer/protocols/blob/ed51f74964c5fcddeb6ce0c517c1c1c4937b332a/Protocol_A.md).
