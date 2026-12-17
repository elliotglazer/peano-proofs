# Research handoff for the ERH manuscript

This directory records the working proof of 16 December 2026. It has no release tag. Start with the [paper](erh.pdf), its [full source](erh.tex) and the [open checks](CHECKS.md). The question is uniform provability of the finite rejection sentence (1.1) in PA. The scope ends at Dedekind zeta functions on the open strip.

## How the argument developed

The key first-order issue is what an alleged counterexample actually supplies. A boundary test based on a polygonal approximation and an integer winding number would work with a derivative bound, a rational polygon and a proof of nonvanishing along the homotopy. The [monomial criterion](zero-test.md) uses one strict comparison instead. One can center the Taylor approximation at real part two, where the ideal series converges absolutely, then translate the polynomial to a small disk. The radius ratio in the Cauchy bound is independent of the field. The growth constant disappears from the numerical record by the damping argument on the vertical strip. [The field calculation](notes/fields.tex) and [arithmetic preliminaries](notes/arithmetic.tex) give the proofs. The [executable](zero_test.py) enumerates ideal lattices in triangular form. Its limitations are described in [the computation guide](COMPUTATIONS.md).

The analytic reduction needs three uses of prime information. The first is a supply of principal split primes, the second is a strict excess on moving intervals, and the last is an ordinary limit on fixed intervals. Substituting a fixed-interval limit for the moving estimate loses the required surplus. The following notes record the separation.

| Working argument | Derivation and findings | Main issue |
| --- | --- | --- |
| [Cyclic reciprocity](notes/reciprocity.tex) | [ER-R](notes/reciprocity.md) | Recover the action on individual primes from finite norm quotients, including ramification at wild places. |
| [Ray characters and weighted counts](notes/analytic.tex) | [ERA](notes/analytic.md) | Establish the simple pole and nonvanishing before their use for prime supply. A fixed-field contour estimate suffices for the weighted sums. |
| [One band for every dilation](notes/excess.tex) | [EX](notes/excess.md) | Keep one successful sample after trimming and passing from a finite mesh to all dilations. Separate real and paired nonreal leading zeros. |

The difficult common input for the two tensor bounds is a price in characteristic zero that remains valid when a finite-place comparison passes to a larger field. Choosing the price anew after that step would change the optimization problem. The paper adapts the plane and height arguments of the [Schanuel review manuscript](PROJECT.md) and proves the required simultaneous statement using finite lists. The applications require a maximum separately for a prescribed tensor. An assertion about joint maximization for all tensors by a single local price would require more.

| Working argument | Derivation and findings | Main issue |
| --- | --- | --- |
| [Common prices](notes/prices.tex) | [ERPR](notes/prices.md) · [Two terminal comparisons](notes/endpoints.md) · [Crossing check](notes/crossing.md) | Binary labels in the finite comparison, a common geometric price, specialization and a finite comparison of spectral diagrams. |
| [Pressure](notes/pressure.tex) | [ERP](notes/pressure.md) | Finite descent, Witt coordinates, sector estimates and a signed hinge estimate replacing an unrestricted measure representation. |
| [Local comparison](notes/eract-dwork.tex) | [AC, local part](notes/activation.md) | The unramified starting place and the valuation of the Dwork coefficients are used at different points. |
| [Spectral transfer](notes/virtual.tex) | [Countable cuts](spectral-cuts.md) | A common splitting list locates the same two factors for tags and addition. Approximating a normal can fail at infinity. Only the two horizontal thresholds need post-limit perturbation. |
| [Finite differences and exact recovery](notes/activation.tex) | [AC](notes/activation.md) | Use finite coordinate secants for the two convex pressures. Choose the batch scales with numerical tests before collecting the certificates. |
| [Geometric construction](notes/geometric.tex) | [GE](notes/geometric.md) | Keep a single family of finite labels through the reflection argument, digit assembly, prescribed spectral cuts and the integral correction. |

The [initial version](.) preserves the first statement of the rational and spectral arguments. The [working preamble](notes/front.tex) identifies the paper used for component tests. The TeX fragments under `notes/` are individual mathematical drafts. They have cross-references to one another and to the assembled article. Use `erh.tex` to build the paper. The Markdown files are substantive derivations, revisions and local verification records. They distinguish the bounded coefficient checks from the proofs in arbitrary degree. Dates given in UTC in those records may differ from the Pacific date of the draft.

## Source changes and coverage

The [pinned ERH preprint](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/build/main.tex) supplies the structure, many arguments and figures of §§4–20. Those sections include substantial adapted text under the [Apache license](LICENSE-OpenAI.txt). We replaced its introductory and analytic reduction, parts of the tensor and metric arguments, the limit construction in §10, and the activation and extraction arguments in §§11–12. We omitted the Artin and short-interval consequences. The [earlier arithmetic draft](../../verification/r32/earlier/schanuel-review.tex.txt) supplies the plane, height and finite computation arguments in §§P1 and F1. The retained intervals of its source are 936–968, 1028–2977, 3143–3267 and 20220–22695 with editorial changes. We do not claim the stronger stationary law conclusions from the omitted passages. No result of the Schanuel paper is used as an axiom.

The [hash manifest](SHA256SUMS) covers the files in this folder other than itself. The individual source drafts were preserved as produced. The assembled paper adjusts headings, notation, references, and proofs where recorded. Section 20.8 gathers the quantifiers in their order of use. Some earlier partial typesetting versions named by hash in the individual records were transient. Their text is not separately archived here. No reconstruction of those exact bytes is claimed. The two initial working notes and the current mathematical drafts document the arguments available for this checkpoint. Original external texts remain at the pinned sources. No personal material or conversations are included.

The most useful continuation is the review in [ER-09, ER-10 and ER-15](CHECKS.md). Begin at the end of §F1 with the signed calculation and work back to the data needed for its estimates. Then verify that the geometric family chosen using the common prices is the family to which the arithmetic comparison applies.
