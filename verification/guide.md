# Arithmetic conclusions and finite transfer

The original Schanuel review (R27) predates the discovery of a gap in §9.3, in passing from localized states to a minimizing element in the completion. Use the [revised paper](../releases/v1.28.0/schanuel.pdf) with its [Maxwell companion](../releases/v1.28.0/maxwell-pa.pdf) and the [correction record](maxwell.md). The induction version gives a standard constant. The explicit choice $c_0=F_2(6)$ also uses the corrected argument for the finite exceptions.

[Public edition](public/README.md) · [Scope](../PROJECT.md) · [Release register](releases.md) · [All papers](papers.md) · [Research handoff](../RESEARCH.md)

The [103 current papers](papers.md#articles) include the twelve earlier arithmetic conclusions, a uniform finite transfer theorem and the extensions below. The proofs of PA derivability are mathematical arguments. **Protocol_A tracked author verification** applies to the specified statements. The [article index](papers.md), [integrated checks](integration.md) and [research notes](origins.md) identify their scope. There is no claim of independent peer review or a proof-assistant derivation.

## Proofs with Σ₁ induction

PA is strictly stronger than IΣ₁. Proving the same sentence in IΣ₁ therefore gives the stronger bound on the axioms required. See [the comparison by problem](../README.md#proof-comparison) and the [full list of 19 papers](../STRENGTH.md#restricted-induction). The [classification and graph isomorphism papers](public/transfer/README.md) use a common finite group catalogue. The [number theory and topology papers](public/transfer/README.md#number-theory-and-topology) specify their input conditions and witnesses separately.

## Current additions and corrections

For all papers see the [classification by system](../STRENGTH.md). [Prime gaps](../releases/pg156-v1.0.0/prime-gaps-156-pa.pdf), Theorem 1.5, gives a proposed PA argument for 156. Its [arithmetic comparison](../research/prime-gaps-156/CHECKS.md) uses the 256-frequency estimate. The 192-frequency comparison remains conditional. See the latest [Smith–Toda checks](public/smith-toda.md).

| Topic | Uniform claim and its limits |
| --- | --- |
| [Sizes, gaps and fourth moments](phase-tests.md) | In symmetric squares the degree needed to detect a negative average at fixed accuracy has order $n^2/\log n$. The direct count argument reaches density $151/500$ in both square models. A separate result gives sharp finite group gaps. |
| [Sharp counts for square changes](pairs.md) | At density one half the sharp asymptotic guarantee for the common exterior is $1/8$ on squares and $2^{-d-1}$ at order $d\ge2$. Includes explicit finite lower estimates and PA applications. |
| [Polynomial density Hales–Jewett](density.md) | A PA proof for variable degree, alphabets, block count and rational density, with a fixed-arity regressive Ramsey estimate for a binary square in either model. Includes the site and square choices, the quadratic theorem, positive frequency and finite recurrence. |
| [Additive recurrence over cyclic rings](ordered-squares.md#a-dependencies-and-claims-of-the-additive-article) | The displacement is $(tt^\top,t)$ with $t$ primitive. This is a separate argument for all positive rational densities. |
| [Combinatorial PL spheres](pl-spheres.md) | One PA sentence for the finite tests and arbitrary finite traces, $\forall d\,(P_d\leftrightarrow d\ne4)$. The negative branch imports the [v1.27.0 argument](pl4.md). The comparison in dimension five uses a fixed finite list of ordinary calibrations. |
| [PA Schanuel and the Maxwell supplement](maxwell.md) | Use the [revised article](../releases/v1.28.0/schanuel.pdf) with [the extension](../releases/v1.28.0/maxwell-pa.pdf). The earlier reading had left a step at the completed minimizer unjustified. |
| [Odd zeta values and $\pi$](odd-values.md) | A first-order PA inequality with variable arity, degree and coefficients gives three bounds for the reciprocal at any nonzero integer polynomial. The last bound is elementary. |
| [Four-exponential abc](four-level.md) | The new uniform threshold is $T_4(168N+590)$. Three exponentiations remain a research target. |
| [ERH and Schanuel](induction.md) | Two proposed proofs with $\Sigma_1$ induction. Read the records for the exact numerical assertions, the separate PRA reductions, and the use of the revised ordinary Schanuel proof for the specific constant. |
| [Ternary Goldbach](goldbach.md) | The proposed $I\Sigma_1$ proof applies [Dedekind ERH](../releases/v1.28.0/erh-isigma1.pdf) to cyclotomic fields of index $d$ with $d^2\le12n$. It also gives a lower bound on the number of representations for odd $n\ge2^{26}$. |
| [Distance graphs](exponential.md) | Corollary 18 gives a finite rational graph requiring more than $2^{d-9}$ colours for $d\ge16$. The first-order graph bounds descend to PA. The [earlier construction](dimension.md) gives $2d+2$ for $d\ge2$ and a separate result for dimension three. |

## Arithmetic conclusions

The primary question in the twelve earlier papers is whether one argument works with the relevant parameters as variables. The [arithmetic conservation argument](conservation.md) applies to a first-order conclusion after checking the induction and comprehension used in its proof. A bound need not be practical to have this property.

| Paper | Arithmetic conclusion | Where to check uniformity and scope |
| --- | --- | --- |
| [Polynomial Szemerédi within the density theorem](../releases/v1.39.0/density.pdf#page=409) | The time bound precedes the finite abelian group, rank and coefficients. The box threshold may depend on displacements. | [§85 and Appendix I](density.md). Two jumps are optimal for uniform projection. The separate quadratic window has a strict density condition. |
| [#164 · Finite sums and products](../releases/v1.0.0/164.pdf) | Every finite length and palette, with the stated divisibility, growth and injectivity requirements. | Theorem 1. Check the order of choices in [the inverse theorem](164.md#application-checks-for-the-uniform-inverse-theorem) and [the period and alignment estimates](precision.md#finite-sums-and-products). The assertion concerns finite sets. |
| [#172 · Euclidean Ramsey](../releases/v1.0.0/172.pdf) | A finite classification for algebraic configurations, and a separate result for exact presentations of the relations of real points. | [ER-C1–C3](172.md#claims-and-boundary) and [the two encodings](uniformity.md#euclidean-ramsey-configurations). The second statement assumes the specified prime ideal and, where used, the algebraic realization hypothesis (2). Approximation oracles alone need not determine exact relations. |
| [#308 · Smith–Toda](../releases/v1.0.0/308.pdf) | In each height, finite attaching maps with the specified complex cobordism witnesses at all sufficiently large odd primes. | Equations (1)–(2), §§6–11 and Appendix E. Follow [the power and detector](308-recheck.md), [the common stage](uniformity.md#smithtoda-complexes) and [the changing action](precision.md#smithtoda-complexes). [The final checks](integration.md) include the ordinary interpretation ST-C3, which uses Ravenel’s multiplicative retraction, Theorem 4.1.12. There is no numerical prime cutoff here. |
| [#314 · Chromatic Smith](../releases/v1.0.0/314.pdf) | Cyclic length gives the arithmetic loss for finite $p$-groups, with simultaneous witnesses for the subgroups. | Parts D, T and G. Check [smash nilpotence and gluing](uniformity.md#chromatic-smith-theory), [shared arguments](314-recheck.md) and [the completed probes](precision.md#chromatic-fixed-points). The [revised M.3 and gluing checks](fixedpoints.md) retain the conventions of G.12 for the ordinary interpretation. |
| [#316 · Stable Hurewicz image](../releases/v1.0.0/316.pdf) | The positive-stem image at two has the stated Hopf and Kervaire alternatives. | Theorems 1–2. See [the classification](uniformity.md#the-stable-hurewicz-image) and [the finite comparisons](precision.md#stable-hurewicz-image). The Kervaire alternative is conditional on existence. No separate nonexistence cutoff is proved. |
| [Primitive Recursive Schanuel](../releases/v1.28.0/schanuel.pdf) | A single simultaneous finite projection test in arbitrary dimension and height with an explicit primitive recursive bound. | Theorem 1.1, Corollary 1.2, Proposition 20.1. See [PS-1–8](schanuel.md) together with [PS32-1–3](maxwell.md). |
| [Dedekind ERH](../releases/v1.24.0/erh.pdf) | PA proves the universal rejection of a rational test detecting off-line zeros in the open strip for every number field. | Theorem 1.2, Proposition 5.1, the countermodel argument of §2 and the comparison in §15. See [R28-01–16](erh.md) and the [use of the plane comparison](erh/sources.md). |
| [Rational abc](../releases/v1.25.0/abc.pdf) | Uniform explicit bound for positive coprime triples, with a five-step tower threshold. PA also proves optimality and attainment for the returned rational power at every positive rational loss. | Theorem 1.1 and Corollaries 13.1–2, [R29-01–05](abc.md) and the [earlier comparison used in §7](../research/abc/checks/inputs.md). |
| [Artin holomorphy](../releases/v1.26.0/artin.pdf) | PA excludes every finite record detecting a pole. The proof includes the correspondence with the analytic statement and the case of real central zeros. | §§4–7, [R30-02](height-articles.md) and the [scalar case of the height theorem](../releases/v1.26.0/height.pdf). |
| [Fermat's Last Theorem](../releases/v1.26.0/flt.pdf) | One PA proof for all exponents at least three, with two routes to provability. | Theorem 1.1, [R30-03–04](height-articles.md) and [the finite proof generator](../research/flt/modules/expansion.tex). |
| [Four-dimensional PL Poincaré](../releases/v1.27.0/pl4.pdf) | PA proves existence of the certified complex and excludes every proposed sequence of moves to the standard sphere. | Theorem 1.1, [R31-01–05](pl4.md), the [arithmetic test for pastes](../research/pl4/cloud-cap.tex) and [the proof through arbitrary move lists](../research/pl4/assembly.tex). |

For #308 read §§2 and 6 on the compatible representatives and (19), (24), (28)–(29), (36) and (43)–(44) on the passage to the detector. [IA-A1–A7](integration.md) explain the transfer, two-layer argument and the clearing of denominators. For #314 read the [check on coefficients, nilpotence and simultaneous witnesses](stfinal-consumers.md#chromatic-fixed-points). The [uniformity review](uniform-check.md) gives the tests for the two combinatorial applications. [The boundary cases](boundaries.md) track the new affine-span formulation in #172 and the precise detection conclusion in #316.

## Hadwiger–Nelson

1. [Section 9, Theorem 15 and Proposition 16](../releases/v1.18.0/hopf.pdf#page=16) gives the uniform $\mathrm{ACA}_0$ implication for $d\ge2$, $k\ge1$. The strict gap is normalized by the coefficient of the unit term. The three-dimensional proof in §§2–6 uses [the sphere moment estimate](../releases/v1.18.0/moments.pdf) and controls all lattice characters. The [four-dimensional](../releases/v1.17.0/quaternion.pdf) and [higher-dimensional](../releases/v1.17.0/lattice.pdf) arguments use quadratic and rational coordinates respectively.
2. [Exact certificates](../releases/v1.20.0/unit.pdf) gives the vertex sets, coordinate bounds, finite tests and worked examples. The [instructions and proof files](../research/hn-unit/README.md) include a 30-point 5-chromatic graph in three dimensions and a 26-point 13-chromatic graph in eight dimensions. The tables distinguish the graphs produced by search from the graphs with certified optimal edge distributions.
3. [Angular bands](../releases/v1.16.0/bands.pdf) develops the planar argument of Benjamin Przybocki. Its five-label gap supplies the input to [the planar proof](../releases/v1.40.0/double.pdf). Corollary 2 gives an induced six-chromatic graph of order below $2^{2^{2^{92}}}$. Corollary 15 specifies a Cartesian square containing it, and Corollary 17 gives the order and coordinate table in every dimension. Only an initial part of the large Cartesian square has been expanded. See [DE-C1–C6](double.md).
4. [Sampling rotations](../releases/v1.22.0/planesample.pdf) controls all characters while first sampling the full sphere. [Squarefree norms](../releases/v1.22.0/hopflight.pdf) gives a common comparison in dimension three for several lengths. The [applications](spatialplus.md) produce eight- and nine-chromatic graphs. [The prefix result](prefix.md) and [the heptagon direction calculation](directions.md) admit smaller direct tests.
5. The [integer-sphere theorem](lattice.md) converts periodic agreement to a rational graph in dimensions at least five. [Lemmas 19–24](../releases/v1.40.0/double.pdf#page=23) supply a uniform input through Bessel roots. [Theorem 25](../releases/v1.40.0/double.pdf#page=30) uses twenty other inputs. [The record](exponential.md) distinguishes the real estimates from the integer graph sentences.

## Reproduction and limits

From the root of the tagged repository use Python 3.11 or later, with assertions enabled.

~~~sh
python -B -X utf8 scripts/protocol_a.py
~~~

The [public record](public/evidence.json) binds the TeX, PDFs, proof records, data, programs and outputs. The [computation guide](computations.md#current-edition) gives the commands and the scope of the checks. The finite evidence certifies the stated examples and tests consequences of the arguments. The general conclusions require the proofs themselves.

The release verdicts apply at the scopes above. Improvements in graph size, other Euclidean colouring bounds, separate topological consequences, independent review and formalization are distinct projects. Earlier Markdown drafts under `research/` document the history. Use the papers at the tag and the associated verification records for the statements being claimed.
