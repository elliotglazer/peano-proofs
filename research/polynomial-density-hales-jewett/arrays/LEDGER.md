# HJ-A claim inventory

17 December 2026. [Scope](PROJECT.md), [history](RESEARCH.md), [findings](FINDINGS.md), [source checks](checks/sources.md), [author checks](checks/author.md), [interfaces](checks/interfaces.md), [artifact hashes](SHA256SUMS). Labels refer to TeX sources so they remain usable in larger documents. The following local statuses concern author-checked paper arguments unless a narrower status is stated. There are no essential numerical or software tests.

## Starting conclusions

| ID | Statement and proof | Dependencies and use |
|---|---|---|
| HJ-A00 | All positive rational densities for the ordered binary square. Wider goal, outside this supplement's conclusion. | [Handoff scope](PROJECT.md). Further work includes the other cases after spectral separation. |
| HJ-A01 | [Symmetry restriction](notes/route.md), proved for ordered arrays with uniform entries and a shared exterior. | HJ-H Lemma 1.3 inspired the finite orthogonality proof. Freezes all mixed oriented cells. |
| HJ-A02 | [Incidence change](notes/route.md), proved for measure-preserving star translations commuting with flips. | HJ-O §4.3 adapted to count one loop per active site. Explains the size congruence and the limitation HJ-AF02. |
| HJ-A03 | [Block multiplier and restriction](flat.tex), identities (1)–(2) for arbitrary refinements. | HJ-AS01. Used again in HJ-AB09. |
| HJ-A04 | [Pointwise selection](flat.tex), lem:point and pr:random. | HJ-A03, elementary packet coloring, variance. A positive supply of tuples without an invariant distribution. HJ-AF04. |
| HJ-A05 | [Elliptic binary Gram obstruction](saturation.tex), impossible at $m\ge3$, with a positive rational margin at $m=3$. | HJ-AS01, HJ-AS02 and finite Fourier idempotence. An alternative at the special boundary, no density-to-Gram implication assumed. |
| HJ-A06 | [Sparse obstruction](notes/sparse.md). | Explicit signed measures under character tests, and a separate example on conditional label atoms. Limits the attempted extension from subgroup shifts. |
| HJ-A07 | [Method comparison](notes/binary-design.md). | HJ-A03, HJ-AA03, HJ-AB05. Development note explaining why a direct binary argument is useful. |

## Shared elementary and Weyl inputs

| ID | Statement and proof | Dependencies and use |
|---|---|---|
| HJ-AS01 | [Finite characters](b-waves.tex), first subsection, also [waves.tex](waves.tex) and [b-statement.tex](b-statement.tex). Extension, annihilators, translations, Parseval and finite product Fourier transforms. | Count possible roots on adjoining a generator. Every character average, Fourier label and collision test below. |
| HJ-AS02 | Finite averages, norm and approximation conventions. [Author checks](checks/author.md), [arithmetic section](b-arithmetic.tex). | Sum identities, triangle and Cauchy–Schwarz, elementary variance and tail bounds, rational approximations. Used throughout. |
| HJ-AS03 | **ar:bsg**, [binary](b-waves.tex) and [additive](waves.tex). Many signed additive quadruples in a group of bounded exponent give a dense intersection with a coset of bounded relative size. | HJ-H Lemma 50.1 reconstructed with constants. HJ-AS02. Used by HJ-AS04 and by the independent atomic-case route when applicable. |
| HJ-AS04 | **ar:pure** in the same sources. A positive Weyl fourth trace moment of $cc^*$ with $\|c\|_2\le1$ gives a positive pure-ray projection, uniformly in dimension. | HJ-AS01–03. HJ-O (G.4) statistic, HJ-H §50 methods. The fixed proof uses finite-order unitary projections. |
| HJ-AS05 | **ar:ray** and following paragraphs in the same sources. The transformed ray has coset support with constant modulus and quadratic phase. | HJ-AS01, stabilizing subgroup from HJ-AS04. Uses conjugation of Weyls by Fourier transform and refinement multiplier. Consumed by both drivers. |

## Additive proof

| ID | Statement and proof | Dependencies and use |
|---|---|---|
| HJ-AA01 | [Quadratic count](generic.tex), ar:gap, ar:indices, ar:count. High polar index controls prescribed scalar patterns, surjectivity and the left inverse exception. | HJ-AS01–02. Index restriction, prime powers and finite union bounds, detailed in the manuscript. |
| HJ-AA02 | [Monotonicity](generic.tex), ar:monotone. Success persists with fixed low characters and the new virtual probability cannot increase. | HJ-AA01 hypotheses and the displayed update ar:update. Uses the image of the smaller subgroup. |
| HJ-AA03 | [Balanced selection](generic.tex), ar:generic. Rational pointwise upper and lower marginals at bounded-index active states. | HJ-AA01–02, buffered disjoint gaps and finite orbit minima. Exceptional states allowed. |
| HJ-AA04 | [Ray covariance and update](selection.tex), ar:cov and orbit computation. | HJ-AS01, HJ-AS05. Homogeneity required for arbitrary scalar columns. Verifies ar:update. |
| HJ-AA05 | [Lower pairing order](application.tex), ar:projection, ar:weyl. A strictly positive pairing independent of the chosen column count and tolerance. | HJ-AA03–04, HJ-AS04–05, fourth moment on the wave. |
| HJ-AA06 | [Simultaneous shifts](application.tex), ar:paired and arithmetic scope. | HJ-AA05 with recentered origin, arbitrary letter translation in the column image. Only the matrix component of the Fourier order is constrained. |

## Binary proof

| ID | Statement and proof | Dependencies and use |
|---|---|---|
| HJ-AB01 | [The selection theorem](b-statement.tex), arb:balance. One common factorial size, marginal norm error at most a prescribed tolerance, exact orbit invariance. | Assumes arb:raw and arb:update. Proved by HJ-AB02–08. Uniform finite search HJ-AB11. |
| HJ-AB02 | [Empirical laws](b-law.tex), arb:law, conditional sampling and raw bits. | HJ-AS02, HJ-AB12. Reserve proof adapted from HJ-H §17.2. Conditioning on prescribed cells retains the law of the reserve. |
| HJ-AB03 | [Finite rows and high rectangles](b-law.tex), finite table test, arb:box and row-sum test. | HJ-AS01–02, HJ-AB02. Applies separately to each bit and the mixed contact. |
| HJ-AB04 | [Counts](b-frequency.tex), arb:lowrows, arb:probs, arb:freq. | HJ-AB02–03. Fix the reserve and finite count modulus before enlarging the factorial. Selection has positive limiting frequency conditional on each word. |
| HJ-AB05 | [Equality across loop types](b-frequency.tex), arb:types and persistence of selection. | HJ-AB03–04 and the finite update law. Covers each color and the mixed contact. |
| HJ-AB06 | [Surjectivity](b-invariance.tex), arb:mixed, arb:onto. | HJ-AB03–05. Further partition the old classes by their contacts. |
| HJ-AB07 | [Frequency comparison](b-invariance.tex), arb:mono. | HJ-AB05–06. Low tests read on common exterior refinement. Fiber bound with explicit new unary equation. |
| HJ-AB08 | [Back to finite weights](b-invariance.tex), proof of arb:balance. | HJ-AB02–07, HJ-AS02, HJ-AB12. Capping, one and two lists at common exterior, orbit minimum, finite approximation and exact eligibility probability. |
| HJ-AB09 | [Binary rays](b-ray.tex), arb:companion and arb:weyl. | HJ-AS04–05, HJ-A03, HJ-AB01. No homogeneity. Uses representative counts to retain subgroup support internally. |
| HJ-AB10 | [Exterior mixtures](b-mixture.tex), arb:mixture and letter Fourier calculation. | HJ-AB09, HJ-AB11, HJ-AS01–02. If the indicated forced laws and separation are supplied, then the fourth trace statistic goes to zero in probability, and in mean under bounded sixteenth moments. |
| HJ-AB11 | [Termination of finite search](b-arithmetic.tex), arb:arithmetic, finite records. | HJ-AB08 and HJ-AB12. Record linear feasibility, exact rational solutions, a common sublist size and dimension monotonicity. |
| HJ-AB12 | [Arithmetic interpretation](b-arithmetic.tex), countable patterns and row classes. | HJ-AS02. Finite layers of arithmetically defined tables, using number induction for lengths and estimates. Independent of HJ-AB11. |
