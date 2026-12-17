# Peano Proofs

Which finite statements can be proved in first-order Peano arithmetic, uniformly in their parameters? These papers study that question in number theory, combinatorics, topology and geometry. A second theme is how to extract explicit finite witnesses from analytic arguments.

[**All papers and proof systems**](STRENGTH.md) · [PDFs, TeX and theorem locations](verification/papers.md) · [Research notes](RESEARCH.md) · [Verification and limitations](verification/public/README.md) · [Open questions and corrections](verification/public/gaps.md)

**Public edition · 17 December 2026.** The collection contains [86 current papers](verification/papers.md) (4,109 pages), two earlier editions for comparison and a [register of 1,429 research notes and guides](verification/origins.md). Cite the paper and the tag `public-v1.39.0`.

**Status.** These are proposed informal proofs developed and checked by a model author team. The [Protocol A records](verification/README.md) identify the claims, arguments and computations reviewed at each edition. The proofs have no independent referee report or machine-checked derivation. Some papers prove implications with explicit hypotheses. Earlier working notes include failed arguments.

## Start with the arithmetic system

| System | What the claim means | Where to start |
| --- | --- | --- |
| **PA** | A single first-order proof with all indicated numerical parameters variable. | [Polynomial density Hales–Jewett](releases/v1.39.0/density.pdf) · [Prime gaps at most 156](releases/pg156-v1.0.0/prime-gaps-156-pa.pdf) · [Rational abc](releases/v1.28.0/abc4.pdf) · [Arithmetic guide](verification/guide.md) |
| **IΣ₁** | Induction is restricted to Σ₁ formulas. Two papers give proposed proofs in this system. A third gives a conditional deduction. | [Comparison of the arguments](verification/induction.md) · [Goldbach dependencies](verification/goldbach.md) |
| **ACA₀** | Arithmetical comprehension permits sets of integers. A first-order conclusion transfers to PA when the [conservation argument](verification/conservation.md) applies. Claims about arbitrary sets or processes need their own statement. | [Finite Fourier transfer in all dimensions](releases/v1.18.0/hopf.pdf#page=16) · [Directional projections](releases/v1.39.0/density.pdf#page=545) |
| **Elementary arithmetic and other results** | Some numerical estimates need less induction. Other papers give constructions, comparisons or counterexamples without claiming a new proof-strength bound. | [Sharp binary counts](releases/v1.34.0/pairs.pdf) · [Polynomial phase tests](releases/v1.35.0/scales.pdf) · [Graph constructions](PAPERS.md#hadwigernelson) |

## PA and IΣ₁ side by side

Every proof in $I\Sigma_1$ is also a PA proof. The separate question is whether one can obtain the result using only the restricted induction scheme.

| Problem | PA argument | IΣ₁ argument | Scope |
| --- | --- | --- | --- |
| Dedekind extended Riemann hypothesis | [PA paper](releases/v1.24.0/erh.pdf) | [Restricted induction](releases/v1.28.0/erh-isigma1.pdf) | Uniform rejection of a rational test for an off-line zero. The encodings are primitive recursively interconvertible. |
| Primitive Recursive Schanuel | [Corrected PA paper](releases/v1.28.0/schanuel.pdf) and [Maxwell companion](releases/v1.28.0/maxwell-pa.pdf) | [Restricted induction](releases/v1.28.0/schanuel-isigma1.pdf) | A finite-precision lower bound, uniform in dimension and height. Exact Schanuel remains outside the claim. The [correction](verification/maxwell.md) matters for the explicit constant. |
| Ternary Goldbach | The same implication is available in PA. | [Conditional deduction](releases/v1.28.0/goldbach-isigma1.pdf) | **Conditional on cyclotomic ERH.** The reduction produces a zero-test record from a counterexample. The unconditional conclusion by this route depends on the proposed ERH argument. |

## Reading paths

* **Polynomial density Hales–Jewett.** The [complete manuscript](releases/v1.39.0/density.pdf) treats all finite degrees. [§85](releases/v1.39.0/density.pdf#page=408) deduces polynomial Szemerédi recurrence with a time bound independent of the group and the coefficients. [Theorem 86.1](releases/v1.39.0/density.pdf#page=411) bounds the binary square dimension by a regressive Ramsey number of arity 514. [Appendix I](releases/v1.39.0/density.pdf#page=545) treats the separate two-jump question. See the [proof review](verification/density.md) and [sharp counting papers](verification/phase-tests.md).
* **Arithmetic.** The [prime-gap paper](releases/pg156-v1.0.0/prime-gaps-156-pa.pdf) uses 256 frequencies in Theorem 1.5. The smaller 192-frequency comparison remains conditional. The [abc paper](releases/v1.28.0/abc4.pdf) uses four exponentiations. The [three-exponential target](research/abc-three/followup/README.md) remains open.
* **Topology.** The [Smith–Toda paper](releases/v1.0.0/308.pdf) and its [subsequent checks](verification/public/smith-toda.md) concern compatible representatives and detection, uniformly in height. The [Hurewicz paper](releases/v1.0.0/316.pdf) concerns the image classification. It does not settle a separate Kervaire nonexistence cutoff. See also [chromatic fixed points](releases/v1.0.0/314.pdf) and [PL spheres](releases/v1.29.0/pl-spheres.pdf).
* **Unit-distance graphs.** The [planar paper](releases/v1.28.0/double.pdf) gives a generator for a six-chromatic graph of order below $2^{2^{2^{92}}}$. [Corollary 18](releases/v1.28.0/double.pdf#page=22) gives a finite induced graph of chromatic number $2d+2$ in each dimension $d\ge2$. The full graphs have not been enumerated. The [source record](verification/public/rotations.md) credits Benjamin Przybocki's antecedent construction.

## Check an argument

Each row of the [article index](verification/papers.md) links to the source, paper and application record. The [working-note register](verification/origins.md), [historical catalogue](research/history/catalogue.md) and [coverage report](verification/public/gaps.md) distinguish surviving texts, edited extracts, reconstructions and missing material. The [extended reading guide](PAPERS.md) gives the development by subject.

From a clean checkout, with Python 3.11 or later and assertions enabled, run

~~~sh
python -E -B -X utf8 scripts/protocol_a.py --hashes
python -E -B -X utf8 scripts/protocol_a.py
~~~

The first command checks the public edition's file digests. The second adds the local references, archive, manuscript assembly and finite mathematical tests. See the [replay guide](verification/public/replay.md) for the calculations included, separate native checks, inputs and limitations. A successful run cannot establish the general theorems.

[Project scope](PROJECT.md) · [Publication record](verification/public/README.md) · [Earlier versions](verification/releases.md) · [Sources and redistribution notices](verification/public/sources.md)
