# Peano Proofs

Which finite statements can be proved in first-order Peano arithmetic, uniformly in their parameters? These papers study that question in number theory, combinatorics, topology and geometry. A second theme is how to extract explicit finite witnesses from analytic arguments.

[**All papers and proof systems**](STRENGTH.md) · [PDFs, TeX and theorem locations](verification/papers.md) · [Research notes](RESEARCH.md) · [Verification and limitations](verification/public/README.md) · [Open questions and corrections](verification/public/gaps.md)

**Public edition · 19 December 2026.** The collection contains [103 current papers](verification/papers.md) (5,639 pages), four earlier editions for comparison and [3,970 research notes and guides](verification/origins.md). Cite the paper and the tag `public-v1.41.0`.

**Status.** These are proposed informal proofs developed and checked by a model author team. The [Protocol A records](verification/README.md) identify the claims, arguments and computations reviewed at each edition. The proofs have no independent referee report or machine-checked derivation. Some papers prove implications with explicit hypotheses. Earlier working notes include failed arguments.

## Start with the arithmetic system

| System | What the claim means | Where to start |
| --- | --- | --- |
| **PA** | The induction axioms cover every first-order formula of arithmetic. | [Odd zeta values and π](releases/v1.28.0/oddzeta.pdf) · [PL Poincaré](releases/v1.29.0/pl-spheres.pdf) ([except dimension 4](releases/v1.27.0/pl4.pdf)) · [Artin holomorphy](releases/v1.26.0/artin.pdf) · [Fermat’s Last Theorem (FLT)](releases/v1.26.0/flt.pdf) · [Polynomial density Hales–Jewett](releases/v1.39.0/density.pdf) · [Prime gaps at most 156](releases/pg156-v1.0.0/prime-gaps-156-pa.pdf) · [Rational abc](releases/v1.28.0/abc4.pdf) · [Arithmetic guide](verification/guide.md) |
| **IΣ₁** | Induction is limited to Σ₁ formulas. | [Classification of finite simple groups](releases/cfsg-transfer-v1.0.0/transfer.pdf) · [Graph isomorphism](releases/graph-isomorphism-v1.0.0/graph.pdf) · [Number theory and PL Poincaré](verification/public/transfer/README.md#number-theory-and-topology) · [All 19 papers](STRENGTH.md#restricted-induction) |
| **ACA₀** | Arithmetical comprehension permits sets of integers. A first-order conclusion transfers to PA when the [conservation argument](verification/conservation.md) applies. Claims about arbitrary sets or processes need their own statement. | [Finite Fourier transfer in all dimensions](releases/v1.18.0/hopf.pdf#page=16) · [Directional projections](releases/v1.39.0/density.pdf#page=545) |
| **Elementary arithmetic and other results** | Some numerical estimates need less induction. Other papers give constructions, comparisons or counterexamples without claiming a new proof-strength bound. | [Sharp binary counts](releases/v1.34.0/pairs.pdf) · [Polynomial phase tests](releases/v1.35.0/scales.pdf) · [Graph constructions](PAPERS.md#hadwigernelson) |

## Finite simple groups and graph isomorphism

[The classification paper](releases/cfsg-transfer-v1.0.0/transfer.pdf) follows the existing proof and supplies the arguments needed to carry it out with Σ₁ induction. Theorem 36.1 gives an isomorphism from each finite simple multiplication table to a model in the catalogue. The [reading guide](verification/public/transfer/README.md#finite-groups) links the seven current papers (942 pages), the supporting drafts and [the 576 source applications](research/cfsg-transfer/Work/Transfer/APPLICATIONS.md).

[Graph isomorphism](releases/graph-isomorphism-v1.0.0/graph.pdf) uses that classification to prove an $n^{O(\log n)}$ time bound in IΣ₁. For isomorphic graphs the algorithm returns an isomorphism and generators of the automorphism group of the first graph.

<a id="proof-comparison"></a>

## PA and IΣ₁ side by side

**PA is strictly stronger than IΣ₁.** For a given theorem, provability in IΣ₁ is therefore the stronger claim.

| Result | IΣ₁ proof | Separate PA papers |
| --- | --- | --- |
| Fermat’s Last Theorem | [All exponents](releases/flt-isigma1-v1.0.0/flt.pdf) | [FLT](releases/v1.26.0/flt.pdf) |
| Algebraic independence of the odd zeta values and π | [Uniform nonvanishing](releases/odd-zeta-isigma1-v1.0.0/odd-zeta.pdf) | [Odd zeta values](releases/v1.28.0/oddzeta.pdf) |
| Consecutive prime gaps at most 156 | [Theorem 1.1](releases/gaps156-isigma1-v1.0.0/prime-gaps.pdf) | [Theorem 1.5](releases/pg156-v1.0.0/prime-gaps-156-pa.pdf) |
| Truncated Vojta inequality | [Uniform search](releases/vojta-isigma1-v1.0.0/vojta.pdf) | [Vojta inequality](releases/vojta-v1.0.0/vojta.pdf) |
| PL Poincaré (except dimension 4) | [0–2](releases/pl-low-isigma1-v1.0.0/pl-low.pdf) · [3](releases/pl-three-isigma1-v1.0.0/pl-three.pdf) · [5 and higher](releases/pl-high-isigma1-v1.0.0/pl-high.pdf) | [PL spheres](releases/v1.29.0/pl-spheres.pdf) |
| PL obstruction in dimension 4 | [Dimension 4 and joint theorem](releases/pl-four-isigma1-v1.0.0/pl-four.pdf#page=85) | [Dimension 4](releases/v1.27.0/pl4.pdf) |
| Dedekind extended Riemann hypothesis (ERH) | [ERH, Theorem 1.1](releases/v1.28.0/erh-isigma1.pdf) | [ERH](releases/v1.24.0/erh.pdf) |
| Primitive Recursive Schanuel (finite precision) | [Schanuel, Theorem 1.1](releases/v1.28.0/schanuel-isigma1.pdf) | [Schanuel](releases/v1.28.0/schanuel.pdf) · [Maxwell correction](releases/v1.28.0/maxwell-pa.pdf) |
| Ternary Goldbach | [Goldbach, Corollary 1.2](releases/v1.28.0/goldbach-isigma1.pdf) using [ERH, Theorem 1.1](releases/v1.28.0/erh-isigma1.pdf) | — |

The [four PL papers](research/isigma-transfers/pl/RESEARCH.md) use the same finite tests for the input certificates and for sequences of bistellar moves. The [edition guide](verification/public/transfer/README.md) gives the scope, research notes and checks for all ten new IΣ₁ papers.

## OpenAI’s October 6, 2026 release

We selected six results from [OpenAI’s release](https://openai.com/index/sharing-ai-progress-in-mathematics/) because their conclusions admit finitary formulations and the original proofs use infinitary methods. For each result, the aim is a single PA proof uniform in the parameters. The numbers follow the [original catalogue](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/CONTENTS.md) and link to the source manuscripts.

| OpenAI family | Paper | Finitary statement in this collection |
| --- | --- | --- |
| [158](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/The-Euclidean-plane-is-not-five-colorable-September-23-2026/paper.pdf) | [Hadwiger–Nelson in the plane](releases/v1.40.0/double.pdf) | A [five-colour obstruction](releases/v1.16.0/bands.pdf) and finite Fourier transfer give a finite six-chromatic unit-distance graph in the plane. |
| [164](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/Monochromatic-finite-sums-and-products-in-the-positive-integers-September-23-2026/paper.pdf) | [Hindman’s finite sums and products conjecture](releases/v1.0.0/164.pdf) | Given $r,k\ge 1$, there is an $N$ such that every $r$-colouring of $[1,N]$ admits a $k$-element set whose nonempty subset sums and products all lie in $[1,N]$ and share one colour. |
| [172](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/A-classification-of-finite-Euclidean-Ramsey-configurations-September-23-2026/paper.pdf) | [Euclidean Ramsey configurations](releases/v1.0.0/172.pdf) | A finite nonempty set of real algebraic points lies on a sphere if and only if, for every number of colours, some finite algebraic grid forces a monochromatic isometric copy. |
| [308](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/Finite-Smith-Toda-Complexes-at-Varying-Primes-September-23-2026/paper.pdf) | [Smith–Toda complexes](releases/v1.0.0/308.pdf) | For each height $n$ and every sufficiently large odd prime, finite attaching maps and cobordism calculations certify a complex $V(n)$. |
| [314](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/Cyclic-Length-and-Chromatic-Fixed-Point-Loss-September-24-2026/Cyclic-Length-and-Chromatic-Fixed-Point-Loss-September-24-2026.pdf) | [Chromatic fixed points](releases/v1.0.0/314.pdf) | For a finite $p$-group $G$, the sharp chromatic loss for $H\le G$ is the minimum length of a subnormal chain from $H$ to $G$ with cyclic quotients. One finite $G$-complex attains the bound for all $H$. |
| [316](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/The-Stable-Hurewicz-Image-of-the-Sphere-at-Two-September-25-2026/paper.pdf) | [Curtis’s conjecture](releases/v1.0.0/316.pdf) | In positive degrees, a stable map of spheres with nonzero mod-two Hurewicz image has Hopf invariant one or Kervaire invariant one. |

## Reading paths

* **Polynomial density Hales–Jewett.** The [complete manuscript](releases/v1.39.0/density.pdf) treats all finite degrees. [§85](releases/v1.39.0/density.pdf#page=408) deduces polynomial Szemerédi recurrence with a time bound independent of the group and the coefficients. [Theorem 86.1](releases/v1.39.0/density.pdf#page=411) bounds the binary square dimension by a regressive Ramsey number of arity 514. [Appendix I](releases/v1.39.0/density.pdf#page=545) treats the separate two-jump question. See the [proof review](verification/density.md) and [sharp counting papers](verification/phase-tests.md).
* **Arithmetic.** The [prime-gap paper](releases/pg156-v1.0.0/prime-gaps-156-pa.pdf) uses 256 frequencies in Theorem 1.5. The smaller 192-frequency comparison remains conditional. The [abc paper](releases/v1.28.0/abc4.pdf) uses four exponentiations. The [three-exponential target](research/abc-three/followup/README.md) remains open.
* **Topology.** The [Smith–Toda paper](releases/v1.0.0/308.pdf) and its [subsequent checks](verification/public/smith-toda.md) concern compatible representatives and detection, uniformly in height. The [Hurewicz paper](releases/v1.0.0/316.pdf) concerns the image classification. It does not settle a separate Kervaire nonexistence cutoff. See also [chromatic fixed points](releases/v1.0.0/314.pdf) and [PL spheres](releases/v1.29.0/pl-spheres.pdf).
* **Unit-distance graphs.** The [paper](releases/v1.40.0/double.pdf) gives a six-chromatic graph in the plane with fewer than $2^{2^{2^{92}}}$ vertices, building on [Benjamin Przybocki's work](verification/public/rotations.md). For every $d\ge16$, [Corollary 18](releases/v1.40.0/double.pdf#page=23) gives a rational graph with more than $2^{d-9}$ colours on fewer than $2^{2^{7d^2}}$ vertices. [Table 1](releases/v1.40.0/double.pdf#page=30) gives separate bounds in dimensions 5 through 24. See the [graph generator and checks](research/hn-exponential/README.md).

## Check an argument

Each row of the [article index](verification/papers.md) links to the source, paper and application record. The [working-note register](verification/origins.md), [historical catalogue](research/history/catalogue.md) and [coverage report](verification/public/gaps.md) distinguish surviving texts, edited extracts, reconstructions and missing material. The [extended reading guide](PAPERS.md) gives the development by subject.

From a clean checkout, with Python 3.11 or later and assertions enabled, run

~~~sh
python -E -B -X utf8 scripts/protocol_a.py --hashes
python -E -B -X utf8 scripts/protocol_a.py
~~~

The first command checks the public edition's file digests. The second adds the local references, archive, manuscript assembly and finite mathematical tests. See the [replay guide](verification/public/replay.md) for the calculations included, separate native checks, inputs and limitations. A successful run cannot establish the general theorems.

[Project scope](PROJECT.md) · [Publication record](verification/public/README.md) · [Earlier versions](verification/releases.md) · [Sources and redistribution notices](verification/public/sources.md)
