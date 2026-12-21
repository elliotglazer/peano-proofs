# Peano Proofs by subject

[Overview](README.md) · [Results by system](STRENGTH.md) · [The complete article index](verification/papers.md) · [Research record](RESEARCH.md)

This repository studies which finite mathematical statements have **one proof in first-order Peano arithmetic**. In a uniform proof, parameters such as dimension, height and polynomial degree are inputs to the assertion. The second aim is to turn existence arguments into explicit finite constructions where possible.

[Current papers](verification/papers.md#articles) · [Research guide](RESEARCH.md) · [Main results](verification/guide.md) · [Scope](PROJECT.md) · [Verification](verification/README.md) · [Releases](verification/releases.md) · [Computations](verification/computations.md)

The [public collection](verification/public/README.md) has **134 current papers**, including [PG156](#prime-gaps), and [ten earlier editions](verification/papers.md#earlier-editions-retained-for-comparison) retained for comparison. **Protocol_A tracked author verification** covers the claims and conditions in the [release register](verification/releases.md), under [edition 2 with the research handoff amendment](https://github.com/elliotglazer/protocols/blob/ed51f74964c5fcddeb6ce0c517c1c1c4937b332a/Protocol_A.md). These are proposed informal arguments. The model author team conducted the recorded checks. They have no independent referee report or machine-checked derivation. The [working notes](verification/origins.md) and [historical catalogue](research/history/catalogue.md) include unsuccessful and superseded arguments.

<a id="cfsg-series"></a>

## Rank of elliptic curves over the rationals

[The Birch and Swinnerton-Dyer rank comparison in Peano arithmetic](releases/bsd-rank-v1.0.0/rank-equality.pdf) · [TeX](releases/bsd-rank-v1.0.0/rank-equality.tex) · [Supporting papers](research/bsd-rank/README.md) · [Author verification](research/bsd-rank/VERIFICATION.md)

Theorem 1.1 compares the rank of $E(\mathbb Q)$ with the order at one. Theorem 1.2 gives a finite search for a basis modulo torsion. For $y^2=x^3+Ax+B$, put $D_*=2^{2^{24}}(1+|A|+|B|)^{30}$. Five successive applications of $x\mapsto 2^x$ to $D_*^{3000001}$ bound the maximum of the absolute numerator and the denominator of the abscissas. The [proof of the bound](releases/bsd-rank-v1.0.0/rank-equality.pdf#page=60) separates the search for rational points from the analytic precision required to detect the first nonzero coefficient. The uniform proof of the rank statement uses PA. The leading coefficient formula is outside its scope.

## Classification, graph isomorphism and Σ₁ induction

The [eight papers on finite simple groups](verification/public/transfer/README.md#finite-groups) occupy 1,068 pages. The arithmetic specification has 78 pages. Parts I–VI have 816 pages, including the 126-page [Part VI](releases/abelian-sylow-v1.0.0/abelian-sylow.pdf). It classifies the simple groups with abelian Sylow 2-subgroups and recognizes the first Janko and small Ree groups from an involution centralizer. See the [proof and research record](research/cfsg-abelian/README.md).

The 174-page [classification paper](releases/cfsg-transfer-v1.0.0/transfer.pdf) gives the transfer argument for the classification. [Graph isomorphism](releases/graph-isomorphism-v1.0.0/graph.pdf) applies it to obtain a deterministic $n^{O(\log n)}$ bound in IΣ₁.

The [number theory and topology papers](verification/public/transfer/README.md#number-theory-and-topology) treat rational abc, Fermat’s Last Theorem, odd zeta values and π, bounded gaps between primes, Vojta’s inequality and PL Poincaré. [PA and IΣ₁ side by side](README.md#proof-comparison) links the corresponding proofs. The [proof records](verification/releases.md) give the hypotheses, author checks and findings for each version.

## Exponential bounds for unit-distance graphs

In the [new paper](releases/v1.47.0/double.pdf), Corollary 18 gives a finite rational graph of chromatic number greater than $2^{d-9}$ on fewer than $2^{2^{7d^2}}$ vertices for $d\ge16$. [Theorem 25](releases/v1.47.0/double.pdf#page=39) treats twenty specific lower bounds. See the [construction and its development](#hadwigernelson), [proof record](verification/exponential.md) and [model reviews](research/hn-exponential/review/README.md).

## Polynomial density Hales–Jewett

**[Polynomial density Hales–Jewett in Peano arithmetic](releases/v1.39.0/density.pdf)** · [TeX](releases/v1.39.0/density.tex) · [Proof review](verification/density.md) · [Research notes](research/polynomial-density-hales-jewett/unified/RESEARCH.md) · [Checks](verification/r43/README.md)

The 561-page paper treats all finite degrees. A letter is assigned to each ordered tuple, including repetitions. A dense family contains every filling on a prescribed number of successive blocks with one fixed exterior. The degree, alphabets, density and number of blocks vary in one PA assertion.

| Result | Location |
| --- | --- |
| Density theorem, including the two and four filling problems | [Theorem 1.1](releases/v1.39.0/density.pdf#page=14) and [Corollary 85.1](releases/v1.39.0/density.pdf#page=408) |
| Polynomial Szemerédi recurrence in every finite abelian group with a bound uniform in the coefficients, and its box form | [§85](releases/v1.39.0/density.pdf#page=408) |
| A dimension bound for a binary square by a single regressive Ramsey number of arity $514$ | [Theorem 86.1 and §§87–90](releases/v1.39.0/density.pdf#page=411) with [Appendix H](releases/v1.39.0/density.pdf#page=466) |
| Two Turing jumps suffice for the directional projections and are necessary in general | [Propositions I.13 and I.14](releases/v1.39.0/density.pdf#page=554) |

The [original bound paper](research/history/editions/regressive.pdf) and the earlier density and recurrence papers are preserved as reading copies in the [research archive](research/polynomial-density-hales-jewett/unified/RESEARCH.md). The sharp counting and phase estimates below remain separate.

The [uniform IΣ₁ paper](releases/abc-isigma1-v1.0.0/abc.pdf) on rational abc uses the explicit scales from the [PA paper](releases/v1.28.0/abc4.pdf). It extends the [argument at $N=3$](releases/flt-isigma1-v1.0.0/flt.pdf) to all $N\ge2$. See the [working notes and drafts](research/abc-isigma1/RESEARCH.md). The [three-exponential problem](research/abc-three/followup/README.md) remains open.

## New in v1.35.0

Three papers sharpen the estimates for the two constant fillings of a principal square. Read the [proof review](verification/phase-tests.md), [research guide](research/polynomial-density-hales-jewett/phase-root/log/RESEARCH.md) and [findings](research/polynomial-density-hales-jewett/phase-root/log/FINDINGS.md) for scope and history.

| Paper | Main estimate |
| --- | --- |
| [Size distributions and polynomial phase tests](releases/v1.35.0/scales.pdf) · [TeX](releases/v1.35.0/scales.tex) | The phase degree has order $n^2/\log n$ in the symmetric square at fixed accuracy. Includes the support cube in higher degree and local tests for other position symmetries. |
| [Boundary gaps](releases/v1.35.0/gaps.pdf) · [TeX](releases/v1.35.0/gaps.tex) | For $t=2^{-d}$ and $d\ge3$, the least positive squared-radius deficit of a finite abelian phase is $(1-2t)\sin^2(\pi t)$. |
| [Square changes and fourth moments](releases/v1.35.0/fifths.pdf) · [TeX](releases/v1.35.0/fifths.tex) | At density $151/500$ a common size law gives a count of at least $1/20000$ in both square models. |

## New in v1.34.0

**[Sharp counts for square changes in binary arrays](releases/v1.34.0/pairs.pdf)** · [TeX](releases/v1.34.0/pairs.tex) · [Proof review](verification/pairs.md) · [Research guide](research/polynomial-density-hales-jewett/phase-root/RESEARCH.md)

In a family of half the binary arrays one can find a principal square where both constant fillings work on at least $1/8-o(1)$ of all exteriors. The same guarantee holds for symmetric arrays with loops. It is sharp even under small correlations with phases of any prescribed fixed degree. For tensors of order $d$ the answer is $2^{-d-1}$. The article gives explicit lower estimates in elementary arithmetic with exponentiation and separate PA arguments for stability and a phase test on the symmetric square.

## Additive recurrence over cyclic rings

**[Additive recurrence over cyclic rings](releases/v1.30.0/paired.pdf)** · [TeX](releases/v1.30.0/paired.tex)

A second PA argument produces differences $(tt^\top,t)$ in dense sets of symmetric matrices paired with columns. The modulus is a variable, the column has a left inverse, and the result also holds with relative density in the relevant cosets.

## New in v1.29.0

**[The combinatorial PL Poincaré problem in Peano arithmetic](releases/v1.29.0/pl-spheres.pdf)** · [TeX](releases/v1.29.0/pl-spheres.tex) · [Proof review](verification/pl-spheres.md) · [Research guide](research/pl-spheres/RESEARCH.md)

For which dimensions does every complex passing the finite sphere tests admit bistellar moves to a simplex boundary? This paper gives a proposed single PA proof for all dimensions, with **four as the only exception**. It uses the linked [four-dimensional counterexample](releases/v1.27.0/pl4.pdf) and gives separate arguments for dimension three, dimension five and the entire range from six onward. The [precise tests](releases/v1.29.0/pl-spheres.pdf#page=4) allow arbitrarily long finite move records.

## New in v1.28.0

| Question | Papers and scope | Record |
| --- | --- | --- |
| How many vertices are needed for six colours in the plane? | [At least 86](releases/v1.48.0/lower.pdf), with at least 466 unit pairs on the point set. The [upper bound](releases/v1.47.0/double.pdf#page=2) is strictly less than $2^{2^{2^{42}}}$. |
| What is the current abc bound? | For $N\ge2$ let $K(N)$ be obtained from $168N+590$ by applying $x\mapsto2^x$ four times. The [IΣ₁ proof](releases/abc-isigma1-v1.0.0/abc.pdf) gives $c^{100N-99}\le\operatorname{rad}(abc)^{100N}$ for $c>K(N)$. The exponent $N/(N-1)$ already holds above $K(N-\lfloor N/100\rfloor)$. | [Proof and scope](research/abc-isigma1/VERIFICATION.md) · [Earlier PA argument](verification/four-level.md) |
| How small can a nonzero polynomial in $\pi$ and odd zeta values be? | [A PA bound](releases/v1.28.0/oddzeta.pdf), [dependence on coefficient length](releases/v1.28.0/coefficients.pdf) and [a fixed-height tower](releases/v1.28.0/tower.pdf) give explicit uniform inequalities for nonzero integer polynomials. | [Exact parameters and reciprocal bounds](verification/odd-values.md) |
| Which argument repairs the PA Schanuel proof? | The [revised article](releases/v1.28.0/schanuel.pdf) and [Maxwell supplement](releases/v1.28.0/maxwell-pa.pdf) supply the passage from localized states to a minimizer in the completed space. Use both in place of the unamended argument in the earlier §9. | [Correction and consumers](verification/maxwell.md) |
| How far can induction be weakened? | [Dedekind ERH](releases/v1.28.0/erh-isigma1.pdf) and [Primitive Recursive Schanuel](releases/v1.28.0/schanuel-isigma1.pdf) present proposed first-order proofs with $\Sigma_1$ induction. The [original review questions](research/isigma1/REVIEW.md) are answered in the linked records. | [Shared argument and qualifications](verification/induction.md) |
| How much finite computation does ternary Goldbach require here? | [The $I\Sigma_1$ proof](releases/v1.28.0/goldbach-isigma1.pdf) uses a 4,096-bit sieve and a 3,152-bit certificate below $2^{26}$. For larger inputs it uses Fourier estimates and [Dedekind ERH](releases/v1.28.0/erh-isigma1.pdf). | [Five versions, arithmetic and analytic checks](verification/goldbach.md) |

[TeX and PDF index](verification/papers.md#articles) · [Development of these arguments](RESEARCH.md#the-v1280-arguments) · [Earlier releases and their replays](verification/r32/history/README.md)

## Prime gaps

For the proposed PA proof of a gap of at most 156, see [the paper](releases/pg156-v1.0.0/prime-gaps-156-pa.pdf), [TeX](releases/pg156-v1.0.0/prime-gaps-156-pa.tex) and [proof inventory](research/prime-gaps-156/CHECKS.md). Theorem 1.5 uses the 256-frequency argument. The 192-frequency comparison is conditional.

## Previous editions

Each paper below has a self-contained LaTeX source. The directory names identify the original release of each listed file. The Git tag identifies its edition.

**New in [v1.27.0](verification/public/revisions.md#edition-v1-27-0)** · [A combinatorial counterexample to the four-dimensional PL Poincaré conjecture in Peano arithmetic](releases/v1.27.0/pl4.pdf) · [TeX](releases/v1.27.0/pl4.tex) · [Author checks](verification/pl4.md) · [Research](research/pl4/RESEARCH.md)

The paper argues in PA for the existence of a finite complex with three-sphere links, simple connectivity and integral four-sphere homology that no finite sequence of four-dimensional bistellar moves and relabelings takes to the simplex boundary. The obstruction compares two independent classes at a puncture with the one-dimensional value for a ball. The paper specifies a generator for the complex and its certificates. The full lists are unexpanded.

**New in [v1.26.0](verification/public/revisions.md#edition-v1-26-0)** · Two uniform arithmetic conclusions and their shared comparison. [Author checks](verification/height-articles.md) · [Sources and replay](verification/height-articles/reproduction.md)

* [Artin holomorphy in Peano arithmetic](releases/v1.26.0/artin.pdf) · [TeX](releases/v1.26.0/artin.tex) · [Research](research/artin/RESEARCH.md). A finite pole test counts zeros of several entire factors on one disk. The argument proves exactness and excludes all accepted records in PA.
* [Fermat's Last Theorem in Peano arithmetic](releases/v1.26.0/flt.pdf) · [TeX](releases/v1.26.0/flt.tex) · [Research](research/flt/RESEARCH.md). The direct proof uses descents at 3, 4 and 5 and a comparison for one row in a plane. The other uses the earlier explicit abc bound for a fixed finite box and Wiles's published theorem to justify a generator of a finite arithmetic proof.
* [Filtered jets and tensor heights in Peano arithmetic](releases/v1.26.0/height.pdf) · [TeX](releases/v1.26.0/height.tex) · [Research](research/height/RESEARCH.md). A volume comparison in one- and two-dimensional blocks supplies the scalar case for Artin and the one-row case for the direct Fermat proof.

**New in [v1.25.0](verification/public/revisions.md#edition-v1-25-0)** · [An explicit abc inequality in Peano arithmetic](releases/v1.25.0/abc.pdf) · [TeX](releases/v1.25.0/abc.tex) · [Author checks](verification/abc.md) · [Research handoff](research/abc/RESEARCH.md). For all positive coprime $a,b$ with $c=a+b$ and all $N\ge2$, Theorem 1.1 gives $c^{N-1}\le\operatorname{rad}(abc)^N$ once $c$ exceeds the number obtained from $10^7 N$ by applying $x\mapsto 2^x$ five times. Corollary 13.1 gives a primitive recursive procedure for the optimal constant at a rational loss. The sharper three-step benchmark remains open here. [R29](verification/releases.md) specifies the review scope.

The proposed PA and $I\Sigma_1$ arguments for Dedekind ERH use primitive recursively interconvertible encodings of the same records. [Goldbach, Corollary 1.2](releases/v1.28.0/goldbach-isigma1.tex#L149-L160) uses the same record format as [ERH, Theorem 1.1](releases/v1.28.0/erh-isigma1.tex#L76-L100). The [earliest missing draft](verification/erh/versions.md) limits the historical record.

**New in [v1.24.0](verification/public/revisions.md#edition-v1-24-0)** · [The extended Riemann hypothesis in Peano arithmetic](releases/v1.24.0/erh.pdf) · [TeX](releases/v1.24.0/erh.tex) · [Author checks](verification/erh.md) · [Research handoff](research/erh/continuation/RESEARCH.md). Theorem 1.2 concerns a single first-order assertion over all number field presentations. Proposition 5.1 proves that a successful rational test is equivalent to the existence of an off-line zero of a Dedekind zeta function. The argument uses the finite comparison in [the preceding paper](releases/v1.23.0/schanuel.tex). See [R28](verification/releases.md) for the review scope and limitations.

**New in [v1.23.0](verification/public/revisions.md#edition-v1-23-0)** · [Primitive Recursive Schanuel in Peano arithmetic](releases/v1.23.0/schanuel.pdf) · [TeX](releases/v1.23.0/schanuel.tex) · [Proof and review](verification/schanuel.md) · [Research handoff](research/primitive-schanuel/RESEARCH.md). This paper treats all dimensions and heights in one arithmetic sentence and tracks the explicit constant $2\uparrow\uparrow6$. See [R27](verification/releases.md) for the original verdict and [the R32 correction](verification/maxwell.md) for the completion argument required in §9. The previous 63 papers retain their texts and verdicts.

## Arithmetic papers

The [uniformity checks](verification/uniform-check.md) treat polynomial recurrence and finite sums and products. The [boundary cases](verification/boundaries.md) distinguish the algebraic and presented forms of the Ramsey problem and delimit the conclusion about the stable Hurewicz image. For the two revised chromatic papers see [the common constructions](verification/integration.md) and [the fixed-point comparisons](verification/fixedpoints.md).

| Paper | What the argument covers | Verification |
| --- | --- | --- |
| [Two quadratic shifts](releases/v1.0.0/parity.pdf) · [TeX](releases/v1.0.0/parity.tex) | A separate explicit window at density **strictly above** $10852/21705$, using a [7,235-term identity](research/quadratic-parity-7235.json). The arbitrary-density result does not need this computation. | [SZ-P and SZ-Q](verification/sz.md) |
| [#164 · Finite sums and products](releases/v1.0.0/164.pdf) · [TeX](releases/v1.0.0/164.tex) | One colour for every nonempty subset sum and product, with divisibility, growth and the stated injectivity and intersection properties. | [SP-C1](verification/164.md) · [Inverse theorem](verification/precision.md#finite-sums-and-products) |
| [#172 · Finite Euclidean Ramsey configurations](releases/v1.0.0/172.pdf) · [TeX](releases/v1.0.0/172.tex) | Algebraic configurations on grids, a separate test with presented exact relations and a counterexample to bounding grid size by the simplest configuration data. Recovering a relation ideal from arbitrary real approximations is outside the statement. | [ER-C1–C3](verification/172.md) |
| [#308 · Smith–Toda](releases/v1.0.0/308.pdf) · [TeX](releases/v1.0.0/308.tex) | At each height, finite attaching maps with the prescribed MU Hurewicz witnesses at every sufficiently large odd prime. No explicit cutoff or unconditional TREE comparison. | [Current proof checks](verification/integration.md) · [ST-C1–C2](verification/308.md) · [Power and detector](verification/308-recheck.md) · [Action and grades](verification/precision.md#smithtoda-complexes) |
| [#314 · Chromatic Smith](releases/v1.0.0/314.pdf) · [TeX](releases/v1.0.0/314.tex) | For a finite $p$-group the arithmetic loss is cyclic length. The sharpness construction has simultaneous witnesses at all subgroups. | [Current proof checks](verification/fixedpoints.md) · [CS-C1–C3 and C5](verification/314.md) · [Shared comparisons](verification/314-recheck.md) · [Gluing](verification/precision.md#chromatic-fixed-points) |
| [#316 · Stable Hurewicz image at two](releases/v1.0.0/316.pdf) · [TeX](releases/v1.0.0/316.tex) | The positive-stem Hopf and Kervaire classification. The separate Kervaire nonexistence cutoff is outside this proof. | [CU-C1–C5](verification/316.md) · [Finite tests](verification/precision.md#stable-hurewicz-image) |

## Smith–Toda complexes and the finite tests

For the scope of the [later checks](verification/public/smith-toda.md), read these alongside the manuscript.

The [proposed proof](releases/v1.0.0/308.pdf) treats height as an input. For every $n\ge0$ there is a bound $P$ such that at every odd prime $p>P$ a finite certificate describes the iterated cofibers, the integral cobordism coefficients and the required homotopies. Its [finite predicate and theorem](releases/v1.0.0/308.tex) are (1)–(2). One identity on the generating sphere determines the ordinary homology action in every degree. This allows a single prime cutoff for the induction record. Section 11 also shows how to take the three clearing factors in (1) equal to one after changing the integral coefficients. The argument gives no explicit prime cutoff.

[ST-32a–g](verification/r32/README.md#st-32-further-work-on-the-filtered-comparisons) revisit seven local comparisons, with the preceding moving-action argument in (29) among their inputs. For the whole induction and the final detector one still needs the [earlier review](verification/integration.md). The arithmetic statement uses integral cobordism witnesses. The Brown–Peterson interpretation requires the additional retraction.

The [assembly review](verification/integration.md) records the comparisons for the signed powers and the detector. In particular the finite search uses equality after one join. The ordinary Brown–Peterson interpretation uses an additional published retraction. The [research guide](RESEARCH.md#smithtoda-complexes) traces the attempts to replace individual steps and explains which of them are needed.

| Further papers | Subject |
| --- | --- |
| [Stabilization by joins](releases/v1.22.0/stages.pdf), [finite lifts](releases/v1.22.0/carriers.pdf) and [signed sphere tests](releases/v1.22.0/rectification.pdf) | Common stages, relative paths and uniform choices at varying primes |
| [Exterior flags](releases/v1.22.0/flags.pdf), [product disks](releases/v1.22.0/collars.pdf) and [marking](releases/v1.22.0/marking.pdf) | Differential algebras, early attachments and filtered powers |
| [Euler classes](releases/v1.22.0/euler.pdf), [Thom frames](releases/v1.22.0/lens.pdf) and [the affine orbit space](releases/v1.22.0/carrierfour.pdf) | Permutation powers, restriction and detection |
| [Block interchange](releases/v1.22.0/swaps.pdf) and [the first Adams–Novikov differential](releases/v1.22.0/may.pdf) | Path obstructions and a separate calculation for a specified comodule |

## Further results

The [recurrence counts](releases/v1.22.0/counts.pdf) give explicit bounds for the two quadratic shifts at density $\delta>11/23$. At density $1/2$ one time in the stated window works at $|G|/128$ or more origins.

The [model spectrum article](releases/v1.22.0/spectra.pdf) proves effective presentation and absoluteness results under the hypotheses stated there. Spectrum preservation for the proposed transfer remains conditional. The [open manifold article](releases/v1.22.0/smoothings.pdf) separates a product splitting from the cardinality of its smoothings. The [Gaussian major arc paper](releases/v1.22.0/zeros.pdf) assumes its stated finite zero hypothesis. The [further questions](RESEARCH.md#further-questions) give the precise outstanding implications. All article sources are indexed [here](verification/papers.md#articles).

## Hadwiger–Nelson

Benjamin Przybocki’s *A finite construction of a six-chromatic unit-distance graph* (unpublished manuscript, 2026, Theorem 1) gives a finite algebraic construction in the plane with fewer than $T_{48}$ vertices. Here $T_1=2$ and $T_{j+1}=2^{T_j}$. Our transfer papers adapt his finite translation and rotation averages. The planar papers develop his geometric argument at simultaneous scales. The [revised construction](releases/v1.47.0/double.pdf) gives an order bound below $2^{2^{2^{42}}}$. It uses two valuations above five to control the number of distinct square roots. The [lower bound](releases/v1.48.0/lower.pdf) combines a recolouring argument with estimates for triples of points and directions of unit segments. See the [proofs, checks and notes](research/hn-86/README.md).

### Six colours in the plane

[The order of six-chromatic unit-distance graphs in the plane and exponential bounds in higher dimensions](releases/v1.47.0/double.pdf) · [TeX](releases/v1.47.0/double.tex) · [Lower bound](releases/v1.48.0/lower.pdf) · [Proof record](research/hn-86/README.md) · [Planar generator](research/hn-459/generate.py)

**The smallest order of a six-chromatic unit-distance graph in the plane is at least 86 and less than $2^{2^{2^{42}}}$.** The construction uses the [five-colour integral bound](releases/v1.16.0/bands.pdf) and a nested list of rational rotations. The [companion paper](releases/v1.48.0/lower.pdf) also proves that the vertices determine at least 466 unit pairs. The [angular estimate](releases/v1.48.0/lower.pdf#page=15) gives the unit-pair bound for every order. The [crossing and distance estimates](releases/v1.48.0/lower.pdf#page=18) then exclude orders through 85.

For $1\le k\le5$ suppose periodic grid colourings with $k$ labels have agreement at least $2^{-e}$ at a random unit step. Put $m=\max(2^{21},3e+1184)$, $h=\lceil\log_2 m\rceil$ and $J=127\cdot2^{35}+2^{33}(h-21)$. Theorem 1 gives fewer than $2^{2^{J+1400m+4}}$ vertices in a common multiquadratic field of degree at most $2^J$. For larger palettes [the previous construction](releases/v1.40.0/double.pdf) supplies the corresponding row in Corollary 17.

Corollary 15 gives a Cartesian square of sums of square roots containing the witness. The following command emits 31 exact coordinates and the 961 vertices of their Cartesian square, including the unit edges to earlier vertices. The [exact checks](research/hn-459/CHECKS.md) count 902 edges and 48 triangles in this prefix. The conclusion about six colours concerns the full construction. Its order is far beyond practical enumeration.

~~~sh
python -B -X utf8 research/hn-459/generate.py --gap-bits 259025 --count 961
~~~

### Exponential lower bounds

For $d\ge16$ put $D=4\lfloor d/4\rfloor$. [Corollary 18](releases/v1.47.0/double.pdf#page=32) gives a rational induced unit-distance graph of chromatic number exactly $2^{D-6}+1$ with fewer than $2^{2^{7d^2}}$ vertices. The same bound applies to the absolute numerators and a common denominator. The proof estimates a symmetric product with prescribed Bessel zeros and then applies [the lattice theorem](releases/v1.17.0/lattice.pdf). [Section 10.7](releases/v1.47.0/double.pdf#page=44) retains the earlier $2d+2$ result for all $d\ge2$.

[Table 1](releases/v1.47.0/double.pdf#page=39) includes $110$ colours in dimension seven, $1\,501$ in dimension eleven and $10\,515\,016$ in dimension twenty-four. [Proposition 26](releases/v1.47.0/double.pdf#page=40) gives an explicit transfer from a derivative and cut certificate. The [research notes](research/hn-exponential/RESEARCH.md), [eight model reviews](research/hn-exponential/review/README.md) and [replay](research/hn-exponential/README.md#reproduction) describe both the analytic and the numerical arguments. The generator prints the full box and a finite deletion rule. Its size precludes direct enumeration.

### Three-dimensional estimates and explicit searches

For the earlier explicit estimates see the [arithmetic constructions](verification/dimension.md) in $\mathbb Q(\sqrt2)^3$. The eight- and nine-chromatic induced graphs have at most $2^{2^{448}}$ and $2^{2^{2044}}$ vertices, respectively. Nine requires a separate eight-label obstruction. Both graphs are specified by generators. The estimates below trace the earlier constructions.

* [Sampling rotations](releases/v1.22.0/planesample.pdf) compares ordered colour matrices at several distances using a single periodic colouring. The construction samples the full spherical variable before the final planar rotation.
* [Rotations of squarefree norm](releases/v1.22.0/hopflight.pdf) treats positive distances with rational squares in three dimensions. The [projection](releases/v1.22.0/spatialplus.pdf), [purity](releases/v1.22.0/purity.pdf) and [great-circle](releases/v1.22.0/tree.pdf) papers give finite eight- and nine-colour applications over $\mathbb Q(\sqrt2)$.
* [Four colours on a radical module](releases/v1.22.0/prefix.pdf) includes a 106-vertex critical graph. [Additive five-colourings of a heptagon module](releases/v1.22.0/directions.pdf) gives sharp extension sizes for three specified graphs. Four new points suffice to exclude every additive five-colouring, and six realize every remaining pair of directions. In each case the supplied ordinary five-colouring extends.
* The [companion distribution](https://github.com/elliotglazer/astra-6-3-math/tree/hadwiger-nelson-v1.0.0/hadwiger-nelson) collects the earlier unit-distance papers, computations and mathematical notes. It predates the exponential bound in this edition. Its reference links point into its own tag.

### Exact graph certificates

[Exact certificates for finite unit-distance graphs](releases/v1.20.0/unit.pdf) · [TeX](releases/v1.20.0/unit.tex) · [Inputs and programs](research/hn-unit/README.md) · [Proof checks](verification/unit.md)

Theorem 1 gives one vertex set for each dimension and accuracy. The examples include a **30-vertex 5-chromatic graph in three dimensions** and a **26-vertex 13-chromatic graph in eight dimensions**. Twelve point sets have certificates for the best minimum monochromatic fraction. On four of these sets, varying the edge weights beats every uniform distribution on a subset of edges.

From the repository root, reproduce the four-label example and check the resulting graph with Python 3.11 or later.

~~~sh
python scripts/hn_extract.py research/hn-unit/angular.json --walk 4 1 --replay research/hn-unit/sphere-output.json
python scripts/hn_read.py research/hn-unit/sphere-output.json
~~~

The second command verifies the coordinate roots, all unit pairs and both chromatic bounds. It reads the saved proof without repeating the search. For the planar five-label input the [enumerator](scripts/hn_domain.py) uses the gap from [Angular bands](releases/v1.16.0/bands.pdf). Its output is a finite construction with explicit bounds. Only initial segments of that large graph have been expanded.

### From labelled Fourier inequalities to finite graphs

[Unit-distance graphs in three dimensions from quaternion rotations](releases/v1.18.0/hopf.pdf) · [TeX](releases/v1.18.0/hopf.tex) · [Proof checks](verification/hopf.md)

**Theorem 15** gives one construction for every dimension $d\ge2$ and every $k\ge1$. The local tests retain every assignment of the $k$ labels. The Fourier test uses the zero-sum subspace at positive frequencies and the whole simplex of colour proportions at zero. A normalized gap $\rho>0$ gives $u=\lceil1/\rho\rceil$. The theorem bounds the order, field degree, heights and isolating data of an induced graph of chromatic number $k+1$. It also gives a graph with selected unit edges of maximum degree at most $2u\lceil\log_2\max(4,k)\rceil$ and monochromatic fraction above $1/(16u)$ in every $k$-colouring. Section 9 includes the simplex convention of the five-label planar example.

**In dimension three**, put $h=\max(2^{664},\lceil\log_2(1024u)\rceil)$ and $X=2^h$. The graph has at most $2^{X^{53000}}$ vertices and coordinates in $\mathbb Q(\sqrt2)^3$. The proof samples the full sphere and compares the two step laws on every character of a group of rank six. Theorem 14 treats finite lists of lengths $|c_s|/b$ with nonzero integer triples $c_s$ and common positive integer $b$, enlarging $h$ to cover the data.

**Proposition 16** identifies the supremum of the normalized certificate gaps, with zero included, with the infimum of periodic grid agreement. A finite linear program on each prescribed box approximates this infimum from below to within $1/(16u)$ in the plane and $1/(32u)$ in higher dimensions. The maximum over the boxes gives the lower bound. The construction can be very large even at small $u$.

[Large Fourier coefficients of lattice points on a sphere in three dimensions](releases/v1.18.0/moments.pdf) · [TeX](releases/v1.18.0/moments.tex) · [Proof checks](verification/moments.md)

A quantitative form of Mudgal’s incidence argument bounds the thirty-second moment. Corollary 2 covers the large coefficients by boxes of side $1/R$. The quaternion argument then gives a simultaneous rational approximation when many rotations visit one box.

### Integer spheres and finite distance graphs

For a nonempty finite list of lengths $s=\sqrt{a_s}/b$ with positive integers $a_s\le B^2$ and $b\le B$, these three papers give singly exponential bounds in the inverse gap parameter $u$. They use James Davies’s method of averaging over lattices. All logarithms are to base two.

| Dimension | Field | Upper bound on the number of vertices | Paper and checks |
| --- | --- | --- | --- |
| $d\ge5$ | $\mathbb Q$ | $2^{dL}$, where $L=2^{26}u+32\lceil\log d\rceil+2\lceil\log B\rceil$ | [Finite rational distance graphs from averages over integer spheres](releases/v1.17.0/lattice.pdf) · [TeX](releases/v1.17.0/lattice.tex) · [Checks](verification/lattice.md) |
| $d=4$ | $\mathbb Q(\sqrt2)$ | $2^{96H}$, where $H=2^{14}u(16+\lceil\log B\rceil+\lceil\log u\rceil)$ | [Distance graphs in four dimensions over a fixed quadratic field](releases/v1.17.0/quaternion.pdf) · [TeX](releases/v1.17.0/quaternion.tex) · [Checks](verification/quaternion.md) |
| $d=3$ | $\mathbb Q(\sqrt2)$ | $2^{X^{53000}}$, where $X=2^{\max(2^{664},\lceil\log(1024u)\rceil,\lceil\log(2B)\rceil)}$ | [Distance graphs in three dimensions for lengths with rational squares](releases/v1.19.0/squares.pdf) · [TeX](releases/v1.19.0/squares.tex) · [Checks](verification/squares.md) |

At each length the graph carries rational edge weights. For every number of colours and every distribution on the lengths, the minimum weight of monochromatic edges approximates the infimum on periodic grids from below to within $1/(32u)$. The comparison also controls the whole matrix of ordered label probabilities. For a lower bound $1/u$ on the grid infimum, one obtains an induced graph of chromatic number $k+1$ and a separate graph of maximum degree at most $2u\lceil\log\max(4,k)\rceil$ with monochromatic edge fraction greater than $1/(16u)$.

Corollary 5 of the first paper gives a sufficient labelled Fourier test in every dimension $d\ge2$. Corollary 2 in each of the other two papers transfers a finite obstruction with $m$ edges and prescribed symmetric allowed label pairs to the indicated fields with $u=km$, or $u=m$ for proper colouring.

In three dimensions the squared distances $\{1,2,3,5,6,7,10,14\}$ cannot all be represented by squared lengths of rational vectors even after a common rescaling. The third paper treats these distances simultaneously. It uses both real embeddings of the quadratic field to obtain one distribution of periodic colourings for the whole list.

### The five-colour integral and earlier graph bounds

[Angular bands and a quantitative obstruction to five-colourings of the plane](releases/v1.16.0/bands.pdf) · [TeX](releases/v1.16.0/bands.tex) · [Proof checks](verification/bands.md) · [Exact integer weights](research/hn-transport/README.md#the-angular-bands-estimate)

The earlier transfer gives an induced six-chromatic unit-distance graph in the plane on fewer than $2^{2^{2^{4144745}}}$ vertices. Its coordinates lie in a common real multiquadratic field of degree below $2^{2^{2^{22}}}$. Put $u=2^{259025}$. A second graph with selected unit edges has maximum degree at most $6u$ and forces a proportion greater than $1/(16u)$ of monochromatic edges in every five-colouring.

On a square of side $8192$, every rectangular five-colouring has monochromatic unit-pair integral greater than $2^{-258999}$, with area on the first point and probability on directions. Two successive averages give a common set of points on which the geometric exclusions hold. Theorem 1 also gives a rational five-label Fourier certificate of normalized gap above $1/u$. Its pair weights come from piecewise quadratic integrals on at most seven intervals. The [examples](research/hn-transport/bands.json) give individual entries with hashes of the full integers. The complete certificate and the two graphs are specified by finite rules.

[Angular transport and monochromatic unit pairs in five-colourings of the plane](releases/v1.14.0/transport.pdf) · [TeX](releases/v1.14.0/transport.tex) · [Proof checks](verification/transport.md) · [Exact integer weights](research/hn-transport/README.md)

The original angular transport argument gives an induced six-chromatic graph of order below $2^{2^{2^{6182603}}}$.

The earlier integral bound was $2^{-386365}$. This paper also proves an exclusion estimate over angular intervals of positive length and gives the algorithm for individual weights used above. Its [sample](research/hn-transport/sample.json) uses $u=2^{386391}$.

[Local packing and the density of monochromatic unit pairs in the plane](releases/v1.12.0/packing.pdf) · [TeX](releases/v1.12.0/packing.tex) · [Proof checks](verification/packing.md) · [Integer weights and examples](research/hn-packing/README.md)

The earlier local packing estimate gives $2^{2^{2^{66992180901}}}$. Theorem 7 gives an integer test for every dimension $d\ge2$. The test counts agreements at specified lattice displacements in a box. A passing test yields an algebraic graph with exact unit edges. In the planar application each weight can be computed separately in time polynomial in $\log(2u)$. Corollary 8 uses the same displacement weights for the Fourier certificate. The [symbolic specification](research/hn-packing/planar-output.json) records the exponents. The proof covers every labelling without enumerating the five-colour instance.

[Reflection parity and the size of finite unit-distance graphs](releases/v1.11.0/reflection.pdf) · [TeX](releases/v1.11.0/reflection.tex) · [Proof checks](verification/reflection.md) · [Compiler and examples](research/hn-reflection/README.md)

Corollary 13 gives the earlier planar bound $2^{2^{2^{14514449264389}}}$ from the entropy estimate. The same transfer applied to the angular bands estimate gives $2^{2^{2^{4144745}}}$.

In dimension $d\ge2$ a labelled Fourier certificate of gap $g$ and unit coefficient $a$ gives $u=\lceil a/g\rceil$. Put $B=2^{64}d^2u^4$ and $Z=2^{41}B^4\lceil\log_2 B\rceil^2$. For any palette of $k$ labels the transfer gives an induced graph of chromatic number $k+1$, of order at most $2^{2^Z}$ and field degree at most $2^Z$. Heights and dyadic isolating data satisfy the order bound. The last $d-2$ coordinates are dyadic. A separate graph has maximum degree at most $2u\lceil\log_2\max(4,k)\rceil$ with the same conflict guarantee. A weighted graph approximates the periodic agreement probability simultaneously for all palette sizes.

* **For a direct graph description**, Corollary 12 gives a union of finite boxes. Every coordinate is a sum of square roots with rational coefficients. The common field bound applies inside one box.
* **For the finite test**, §9 keeps all local label inequalities. Theorems 15 and 16 use one finite torus and an explicit frequency cutoff. The number of frequencies is independent of the distances in the local configurations.
* **For small witnesses**, the [planar](research/hn-reflection/plane2.json) and [spatial](research/hn-reflection/spatial4-u12.json) examples give every vertex and edge of graphs with chromatic numbers four and five. The larger examples use the finite generator.

### Short arcs and denominators

[Short arcs, colour agreement and unit-distance graphs](releases/v1.15.0/arcs.pdf) · [TeX](releases/v1.15.0/arcs.tex) · [Proof checks](verification/arcs.md)

For a lower bound on periodic agreement with $k$ labels, comparison on each sufficiently short arc with any fixed error below $1/k$ suffices. The endpoint fails for general graphs. For spatial mesh $\tau\le 2^{-1024}$ and arcs of width $H\le 2^{-38}\sqrt{\tau}$ in a box of side $T\ge32$ with $T/\tau$ integral, even error $1/50$ fails for arbitrary assignments in one plane. The same obstruction holds for two planes in the weighted test. Theorems 22 and 24 specify the additive allowances.

[Denominators in local comparisons for planar unit-distance graphs](releases/v1.15.0/residues.pdf) · [TeX](releases/v1.15.0/residues.tex) · [Proof checks](verification/residues.md)

Over a totally real field of degree $d$ with $i$ adjoined, a point has at most $6^d$ unit neighbours of no greater denominator norm with denominators coprime to its own. A separate entropy bound applies to local comparisons with prescribed distributions of denominator residues, including prime powers. Both articles leave open the size of the smallest six-chromatic graph. The construction above uses a global average.

### Limits of the rotation method

[Obstructions to short rotation averages for unit-distance graphs](releases/v1.13.0/obstructions.pdf) · [TeX](releases/v1.13.0/obstructions.tex) · [Proof checks](verification/obstructions.md) · [Computations](verification/computations.md#rotation-obstructions)

Let $N$ be the number of points in a full box from the reflection method. At the five-colour parameter above, every box passing the phase tests satisfies $\log_2\log_2 N>2^{2^{33}}$. Before conditioning on the tests, $\log_2\log_2 N>2^{2^{35}}$ with probability greater than $1-B^{-1000}$. Theorem 11 gives a different bound for products with bounded exponents. Theorem 33 exhibits a bipartite example that passes a long range of frequency tests. **None of these lower bounds applies to the smallest six-chromatic graph.**

### Earlier transfer and planar bounds

[Entropy and a finite obstruction to five-colourings of the plane](releases/v1.9.0/entropy.pdf) · [TeX](releases/v1.9.0/entropy.tex) · [Proof checks](verification/entropy.md)

Theorem 1 gives a rational colour-labelled Fourier certificate of normalized gap greater than $1/u$ with $u=2^{907153079000}$. Its weights come from the areas of unit transitions between dyadic cells. Corollary 2 uses the earlier transfer for an order bound of $2^{2^{Z_*}}$ with $Z_*=2^{2^{50}}$. This certificate gives $2^{2^{2^{14514449264389}}}$ by the reflection theorem.

[Finite character averages and multiquadratic unit-distance graphs](releases/v1.8.0/phases.pdf) · [TeX](releases/v1.8.0/phases.tex) · [Proof checks](verification/multiquadratic.md)

**One layer of square roots suffices in every dimension.** Suppose every periodic grid colouring of $\mathbb R^d$ with $k$ colours has agreement probability at least $1/u$ at a random unit step. A finite colour-labelled Fourier certificate with normalized gap at least $1/u$ gives this hypothesis. For $d\ge2$ set $Z=(4096du)^{1224}$.

* There is a finite graph of maximum degree at most $2u\lceil\log_2\max(4,k)\rceil$ on which every $k$-colouring makes more than a fraction $1/(16u)$ of the selected unit edges monochromatic.
* An induced graph of chromatic number exactly $k+1$ satisfies the same order and coordinate bounds. Both graphs have at most $2^{2^Z}$ vertices, with that bound also on polynomial heights and dyadic isolating data. One multiquadratic field of degree at most $2^Z$ contains the coordinates. The last $d-2$ coordinates are dyadic.
* Theorem 2 gives one rationally weighted graph for **all palettes**, with error at most $1/(16u)$. Theorem 7 and Corollary 8 allow a different symmetric constraint on the two labels at each distance with rational square. All finite tests can use points of $\mathbb Q(\sqrt1,\sqrt2,\ldots)^2\times\mathbb Z[1/2]^{d-2}$.
* **Theorem 9** identifies the optimal periodic cost with the supremum of the gaps of labelled matrix certificates, normalized by the coefficient of the cost. The converse uses a rational configuration avoiding the prescribed distances. In the example, the labels are the two-element subsets of a 16-element set. A finite graph in three-space with edge lengths in $\{6,8\}$ and maximum degree at most 3,920 forces intersecting labels on more than a fraction $1/4480$ of the edges.

The transfer uses a common finite list of rotations. A rational planar displacement and the quadratic displacement completing the other coordinates to unit length each have the same length in both embeddings. Averaging over two circles controls the two frequencies of an arbitrary character. The article specifies a terminating construction by exact searches.

[Unit-distance graphs from finite Fourier certificates](releases/v1.1.0/radicals.pdf) · [TeX](releases/v1.1.0/radicals.tex) · [Verification](verification/radicals.md) · [Examples](research/hn-radial/README.md)

For every $n,k\ge2$, a finite **colour-labelled** certificate on algebraic sites with rational data and a strict gap gives a finite graph in $\mathbb R^n$ with no proper $k$-colouring. Edges are exact unit distances. Theorem 4 controls every additive character of the sampled group, including characters discontinuous in the ambient topology. In three dimensions two overlapping plane rotations precede a full spherical average. Rotating all coordinates by one common phase would only sample a circle.

For the earlier graph in Theorem 2 of this paper, let $u$ be any integer at least $ka/((k-1)g)$, where $a$ and $g$ are the unit coefficient and final objective gap. Put

$$
X=65536+16n+u,\qquad h=X^{2^{23}},\qquad Z=16h .
$$

* The graph has at most $2^{2^Z}$ vertices. Each coordinate has degree at most $2^Z$, integer polynomial height and dyadic isolating data at most $2^{2^Z}$.
* All but the first two coordinates are on a dyadic grid. The first two use at most two layers of square roots, just one in the plane. A single list of radicals and a single denominator suffice for an obstructing subset.
* At each $n,u$ one rationally weighted graph approximates the least periodic conflict for **all palettes** to within $5/(32u)$, by Theorem 6, equation (31). A uniform lower bound on periodic conflict can therefore be used directly.

These are terminating generators. The [first transfer paper](releases/v1.0.0/transfer.pdf) · [TeX](releases/v1.0.0/transfer.tex) · [record](verification/transfer.md) gives the earlier triple exponential estimate by a different character argument.

[A quantitative obstruction to five-colourings of the Euclidean plane](releases/v1.0.0/plane.pdf) · [TeX](releases/v1.0.0/plane.tex) · [Verification](verification/plane.md)

Theorem 1 of the planar paper supplies the five-colour inequality (97) in the two-layer transfer paper and (66) in the first one. The two-layer construction gives a planar graph needing at least six colours with fewer than $T_9$ vertices, improving the earlier $T_{10}$ bound. The large graph is specified by a generator. The finite search on 1,939 points checks a local obstruction used in the geometry proof.

[Opposite directions and simultaneous scales in the five-colour problem](releases/v1.5.0/opposite.pdf) · [TeX](releases/v1.5.0/opposite.tex) · [Proof checks](verification/tests.md#opposite-directions)

At a four-cycle or a five-cycle the argument uses a single pair of opposite directions. Two families of exceptional squares suffice. Theorem 1 gives a uniform lower bound $\epsilon$ on the monochromatic integral with $\log_2\log_2(1/\epsilon)<10^{15}$. With $Z_*=2^{2^{2^{50}}}$, Corollary 2 gives an induced six-chromatic graph on fewer than $2^{2^{Z_*}}$ vertices with coordinate degrees below $2^{Z_*}$. This order bound lies strictly between $T_8$ and $T_9$.

[Averages over scales and the five-colour problem in the plane](releases/v1.6.0/shift.pdf) · [TeX](releases/v1.6.0/shift.tex) · [Proof checks](verification/scales.md#averages-over-scales)

For every rectangular step five-colouring of the square of side $8192$, the integral of monochromatic unit pairs exceeds a common $\epsilon$ with $\log_2\log_2(1/\epsilon)<186$. One map works for all the radii. The new covering estimate allows two labels to have large averages at different radii. For $Z_*=2^{2^{212}}$ Corollary 2 gives an induced six-chromatic graph on fewer than $2^{2^{Z_*}}$ vertices in one multiquadratic field. The same strict bound holds for heights and dyadic endpoint data, and the degrees are below $2^{Z_*}$. This order bound lies strictly between $T_7$ and $T_8$.

[Square classes and the size of finite planar rotation averages](releases/v1.7.0/rank.pdf) · [TeX](releases/v1.7.0/rank.tex) · [Proof checks](verification/profiles.md#square-classes)

The earlier inverse test asks for high accuracy on individual scalar phases. For the precise inverse estimate of Definition 5, Theorem 11 shows that the square-class rank must be at least $2^{32506}u^{3090}-1$. Even a single polynomial of degree eight forces this. At the five-colour input the **full translation set** has more than $T_7$ points. The [short-arc construction](releases/v1.28.0/double.pdf) uses a different test and gives order below $T_7$. The size of a smallest critical subgraph remains open.

The [application ledger](verification/applications.md) identifies the proofs and computations used here.

### Sparse graphs and the probability of equal colours

[Sparse unit-distance graphs and the probabilistic Hadwiger–Nelson problem](releases/v1.2.0/sparse.pdf) · [TeX](releases/v1.2.0/sparse.tex) · [Proof checks](verification/sparse.md) · [Generator and examples](research/hn-radial/README.md#sparse-graphs)

For a given dimension and number of colours, consider the smallest probability of equal labels at the ends of a random unit segment in a periodic measurable colouring. Theorem 1 identifies this infimum with the supremum, over finite simple unit-distance graphs, of the least fraction of monochromatic edges. For two or more colours Theorem 2 gives the same value from finite colour-labelled certificates and a rational approximation on one grid. Section 2.4 handles real sites and real coefficients given a positive rational lower bound on the normalized gap. This is the equality asked about in [Bourgeat, Heinrich, Melotti and Robert, §§1–2](https://arxiv.org/pdf/1501.02441v1).

With $u=\lceil1/\rho\rceil$ for a certificate of normalized gap $\rho>0$, Corollary 3 gives a graph of maximum degree at most $24\lceil u\log_2 k\rceil$ on which every $k$-colouring makes at least a fraction $\rho/2$ of the edges monochromatic. One can omit unit pairs. There are no weights or repeated edges. A single graph of degree at most $2^{18}u^2$ also gives additive error at most $1/(32u)$ for every palette.

The [three-dimensional example](research/hn-radial/sphere3-sharp-sparse.json) with six labels has $\rho=1/1572$, maximum degree bound 97,536 and monochromatic fraction at least $1/3144$. It specifies a graph by a terminating search. The examples on [seven](research/hn-radial/plane2-sparse.json) and [nine](research/hn-radial/spatial4-sparse.json) vertices include their entire graphs.

### Choosing a certificate

[Finite Fourier tests for unit-distance graphs](releases/v1.5.0/algorithms.pdf) · [TeX](releases/v1.5.0/algorithms.tex) · [Proof checks](verification/tests.md#fourier-tests) · [Inputs and outputs](research/hn-radial/README.md#optimizing-the-tetrahedron-tests)

The best radial gap of a fixed family of local inequalities is the supremum of the minima of finite trigonometric polynomials. A finite Toeplitz matrix gives rational bounds with error of order $b^{-2}$ in the side $b$ of the box. The same matrix gives a graph estimate. Two rational linear programmes approximate the best gap over **all valid quadratic colour tests on specified sites**.

For six colours take a unit tetrahedron, its centre and the four images of its vertices under dilation by $7/4$ about the centre. The least rounded reciprocal $u$ of the normalized gap on these nine sites is **1,123**, even allowing tests on congruent copies of subsets. The [improved sparse graph](research/hn-radial/sphere3-u1123-sparse.json) has maximum degree at most **69,672** and forces at least **$1/2246$** of its edges to be monochromatic in every six-colouring. The optimality statement concerns the certificates on those sites. The graph bounds may admit further improvement.

### Eight and nine colours in three dimensions

[Unit chords and colourings of the two-sphere](releases/v1.3.0/chords.pdf) · [TeX](releases/v1.3.0/chords.tex)

[Finite unit-distance graphs of chromatic number nine in Euclidean three-space](releases/v1.3.0/space.pdf) · [TeX](releases/v1.3.0/space.tex) · [Proof checks](verification/space.md) · [Generator](research/hn-radial/README.md#three-dimensional-obstructions)

Nico Pelleriti proved the [eight-colour](https://lemmata.iol.berlin/three-space-coloring) and [nine-colour](https://lemmata.iol.berlin/three-space-nine) lower bounds in three dimensions. These papers give quantitative finite versions. The spherical paper bounds the probabilities of monochromatic unit chords with four labels and monochromatic unit triangles with two. For five labels it bounds a sum involving chords and the least colour fraction on a random circle. The spatial paper uses one spherical table for both of its incidence tests. The scale choices and angular arguments also draw on Benjamin Przybocki’s planar construction.

For $k=7,8$ the spatial paper specifies $u$ before seeing a colouring, bounds periodic conflict below by $2/u$, and gives a rational colour-labelled certificate. Its graphs have the size and coordinate bounds above with $n=3$. Only the first two coordinates need radicals. Each row gives a choice of simple unit-distance graph.

| Maximum degree | Least fraction of monochromatic edges in a $k$-colouring |
| --- | --- |
| $5u/2$ | $1/(64u)$ |
| $16u$ | $1/u$ |
| $2048u$ | $15/(8u)$ |

Adding all unit pairs and pruning vertices gives an induced graph of chromatic number exactly $k+1$. The table applies before these operations. Corollary 2 gives short expressions for the parameters in the [seven-label](research/hn-radial/space7.json) and [eight-label](research/hn-radial/space8.json) specifications. The large graphs have not been expanded. Section 12.1 explains how to test a small candidate without expanding the bounds.

### Several distances and the field of construction

[Finite obstructions and the field of construction](releases/v1.4.0/compass.pdf) · [TeX](releases/v1.4.0/compass.tex) · [Proof checks](verification/distances.md)

A unit-distance graph with $m$ edges that excludes $k$ colours gives a constructible one of maximum degree at most $24\lceil m\log_2 k\rceil$. The construction can change the graph. For near-unit lengths in $[1-a,1+a]$ a common dilation gives a loss of order $a^{\min(2,(n-1)/2)}$ in the periodic probability bound. The paper also constructs a finite rational linear programme on a grid with no unit pairs.

[Finite rotation averages for arbitrary real distances](releases/v1.4.0/real.pdf) · [TeX](releases/v1.4.0/real.tex) · [Proof checks](verification/distances.md)

Theorem 3 treats every character on any finite list of real vectors. Corollary 8 keeps all sites of a labelled Fourier certificate under a common rotation. For $r$ prescribed real distances in $[1/L,M]$, Theorem 1 tests every assignment of vectors of norm at most one, simultaneously at all distances, with error $1/(8u)$. A lower bound of $1/u$ on weighted periodic agreement gives a finite graph with monochromatic weight at least $7/(8u)$. Its order is at most $2^{2^h}$, where

$$
h=(65536+16n+r+u+L+M)^{2^{34}} .
$$

The coordinates use rational operations and square roots relative to the input distances. The cardinality bound is independent of their arithmetic complexity. With transcendental lengths one cannot generally ask for algebraic vertices. The graph can be specified on a list of names before identifying coincident points.

[Finite rotation averages with bounds uniform in the ratios of lengths](releases/v1.6.0/branches.pdf) · [TeX](releases/v1.6.0/branches.tex) · [Proof checks](verification/scales.md#rotation-averages)

The number of rotations in Theorem 2 depends only on the dimension, list size and error. It is bounded by one exponential in even dimensions and two in odd dimensions. Corollary 9 retains the configurations of a labelled Fourier test. In Theorem 10, simple graphs of maximum degree at most $2^{18}/\delta^2$ per distance test the ordered colour pairs for all palette sizes. One periodic colouring approximates the edge laws in trace norm to within $\delta/2$ in every direction at once.

[Finite Euclidean Ramsey sets and lacunary distance graphs](releases/v1.4.0/distances.pdf) · [TeX](releases/v1.4.0/distances.tex) · [Proof checks](verification/distances.md) · [Data](research/hn-distance/README.md)

One finite algebraic set in the open disk of radius 100 forces a red unit pair or a blue seven-term unit-step progression. For the first $r$ powers of two, a finite set can force every independent subset to occupy less than $(10/13)^r$ of its points in the plane and $(25/43)^r$ in space. For arbitrary real lengths with successive ratios at least $10^{26}$ in the plane or $10^{11}$ in space, the corresponding bounds are $4.0005^{-r}$ and $6.31^{-r}$.

### Prescribing the colours

[Labelled Fourier certificates and finite Euclidean obstructions](releases/v1.7.0/scores.pdf) · [TeX](releases/v1.7.0/scores.tex) · [Proof checks](verification/profiles.md#labelled-certificates) · [Five inputs and a checker](research/hn-labelled/README.md)

This version retains the names of the colours. A rational certificate separates the allowed laws of whole configurations from the first and second moments of a common matrix of spectral measures. Theorems 3 and 4 give the alternative and the finite witness. These are statements about a moment relaxation. A feasible moment system need not be realizable by a colouring. Section 5 includes a graph in three dimensions with both lengths $6$ and $8$, maximum degree at most $2048$, strict vector chromatic number below $7$ and fractional chromatic number above $8.01$.

If the average of a prescribed pair cost is at least $\alpha$ for every periodic grid colouring, Theorem 10 gives a simple graph of maximum degree at most $d$ on which every $k$-colouring has positive cost whenever $k^2(1-\alpha)^d<1$. Applying this to [a tetrahedron and points on a line](scripts/hn_tetra.py) gives three-dimensional unit-distance graphs of maximum degree at most **60** and **210** requiring at least **six** and **seven** colours, respectively. More than one in a million of the selected edges is monochromatic with one fewer colour.

[Colour distributions on finite distance graphs](releases/v1.7.0/profiles.pdf) · [TeX](releases/v1.7.0/profiles.tex) · [Proof checks](verification/profiles.md#colour-distributions)

One set of points approximates the colour proportions and all the ordered pair distributions for a finite list of lengths. With $K\ge4$ labels the Euclidean error in the square roots of the probabilities is at most $1/(8t)$ at maximum degree $160t^2\lceil\log_2 K\rceil$ per length. In one direction a single periodic colouring works for every direction of every length. The converse uses spherical averages.

[Compact colour spaces and distance constraints on Euclidean trees](releases/v1.7.0/compact.pdf) · [TeX](releases/v1.7.0/compact.tex) · [Proof checks](verification/profiles.md#compact-colours-and-trees)

For a compact metric palette, closed rules on ordered pairs and on tuples of colours on trees can be tested on finite subsets of a countable set. The colouring obtained is Lebesgue measurable, with every constraint satisfied everywhere. Theorems 15 and 17 give finite sets forcing a prescribed colour at every vertex of a tree with sufficiently long edges in any optimal proper colouring. One distance threshold works for paths of **all** finite lengths, even if every edge has a different length. More generally, the threshold can be chosen independently of height with bounded branching or with a bounded number of distinct lengths in each generation.

[Vector colourings of Euclidean space at coalescing distances](releases/v1.7.0/merge.pdf) · [TeX](releases/v1.7.0/merge.tex) · [Proof checks](verification/profiles.md#coalescing-distances)

When three distinct lengths tend to one, the strict vector chromatic number has a positive jump in dimensions at least five. The paper computes the limit and describes the continuous case in dimensions two through four. On an infinite compact set of positive lengths every finite subset gives a smaller strict parameter. A bounded number of lengths suffices for the ordinary vector parameter within a fixed compact interval.

## Reproduce the finite evidence

From the root of the tagged checkout with Python 3.11 or later, assertions enabled and no third-party dependencies, run

~~~sh
python -B -X utf8 scripts/protocol_a.py
~~~

The [replay guide](verification/public/replay.md) explains the [public inputs and outputs](verification/public/evidence.json) and deliberate invalid inputs. For the concrete three-dimensional test with two marked tetrahedra, run

~~~sh
python scripts/hn_programs.py
python scripts/hn_sparse.py research/hn-radial/sphere3-u1123.json --replay research/hn-radial/sphere3-u1123-sparse.json
python scripts/hn_radicals.py research/hn-radial/sphere3.json --replay research/hn-radial/sphere3-radicals.json
python scripts/hn_radicals.py research/hn-radial/spatial4.json --example --replay research/hn-radial/spatial4-radicals.json
~~~

The first command checks the assignment, frequency and optimality calculations for the tetrahedron tests. The second reproduces the sparse bound for six labels with $u=1123$. The third checks the [six-label input](research/hn-radial/sphere3.json) and reproduces its [graph specification](research/hn-radial/sphere3-radicals.json) requiring at least seven colours. The fourth expands a separate [nine-vertex example](research/hn-radial/spatial4-radicals.json) with chromatic number five. See also the [lattice checker](research/hadwiger-nelson-witness.md) and [point queries](research/hadwiger-nelson-root-grid.md).

## Sources and history

The [verification inventory](verification/README.md) links the mathematical papers to their sources, earlier arguments and checks. The [earlier overview](research/history/editions/bd0be1a74740-README.md.txt) is an edited reading copy. Draft calculations in the research directory are retained for comparison. Cite the [public edition](verification/public/README.md).
