# Polynomial density Hales–Jewett: working handoff, 17 December 2026

**Status: the arbitrary-family inverse step is open.** This directory is a research handoff, not a release, author-verification claim, independent audit, or Lean proof. It contains ten original research notes copied intact and one executable extraction of the fixed-density certificate.

## Start here

- **Core target.** Let X be the cube of binary N by N arrays; a legal pair agrees outside B x B for a nonempty B and is respectively all zero and all one on B x B, including both orientations and diagonals. Prove a finite N(delta) for every positive rational density delta, ideally with one PA proof. The independent degree-one letters and general alphabets/arity in [Hexagon Theorem 1.1](https://hexagonmath.org/pdf/2612.02600v1#page=25) are not established here. The preprint is proposed and not independently audited.
- **Known exact bridge.** The one-block PDHJ conclusion implies the coefficient-uniform [Peano recurrence statement (P)](../polynomial-szemeredi-uniform.md) by averaging a translate of the sum-of-cell-coefficients map; each active power contributes a fixed coefficient times |B|^j. This is not a reverse reduction. The present work uses (P) as a finite ingredient, not as a proof of PDHJ.
- **First check.** From this directory run `node replay-ordered-square-047.js`. Expected: `1972 13804 0.47 bound verified at N=127`. The script constructs a fixed-seed pack, independently checks that every reported edge is a legal square flip and the cycles are disjoint, then checks the second moment and density inequality exactly with BigInt. The probability transfer and graph argument are in the note. This replay does not audit the other proofs.

## Proved components

| Component | Scope |
| --- | --- |
| [Fixed-density certificate](ordered-square-047-2026-12-17.md) | Binary square at density 47/100, N=127. The spare diagonal projects an independent set to an induced bipartite subgraph; 1,972 disjoint odd cycles force deletions. A symmetry-mask transfer lifts the small symmetric certificate. |
| [Short cycles](ordered-square-short-cycles-2026-12-17.md) | No odd closed walks shorter than seven; four-cycles are disjoint commuting flips; every seven-cycle is a blow-up of three site classes. Repeating a fixed Cartesian gadget cannot force density to zero. |
| [Torus phase flattening](torus-chart-flattening-2026-12-17.md) and [finite density increment](phase-density-increment-2026-12-17.md) | Uniform approximate phase-constant mixed charts for bounded-degree rational torus polynomials, with no coefficient-denominator dependence. Correlation epsilon forces an epsilon/4 density increment on a prescribed smaller chart. Bounded density drops close the iteration **if** the inverse input below is supplied. |
| [Histogram theorem](histogram-invariant-families-2026-12-17.md) and [common diagonal chain](arbitrary-diagonal-chain-2026-12-17.md) | All-density binary one-block result for arbitrary rules on finitely many cell-class counts. In the square-only case the whole diagonal word may be arbitrary jointly with off-diagonal counts; use one random maximal chain and recurrence of the count vector. |
| [Unate and parity-fiber results](unate-off-diagonal-families-2026-12-17.md) | All-density square-pair theorem for arrangement-sensitive off-diagonal fibers with fixed monotonicity directions, including after conditioning on finitely many linear parity gates and solving for pivots. |
| [Mixed influence](mixed-influence-dichotomy-2026-12-17.md), [parity-conditioned variance](arbitrary-diagonal-chain-2026-12-17.md), and [bidirectional influence](unate-off-diagonal-families-2026-12-17.md) | Necessary conditions for an arbitrary pair-free family in every sufficiently large window. Low mixed influence, low parity-conditioned variance, or low adverse influence for some sign profile gives a common-exterior pair. None establishes an inverse theorem in the complementary regime. |

## Bottleneck and suggested handoff task

The needed **finite inverse lemma** is: for every positive rational delta, produce dimension-independent degree d(delta), epsilon(delta)>0 and N0(delta) so that every pair-free family A of density at least delta above N0 has a rational torus phase P of degree at most d with absolute centered correlation at least epsilon. Equivalently for the proposed route, establish a finite counting inequality for legal pairs under phase decorrelation (or supply a different sufficient quantitative inverse). The bound must preserve the shared exterior, not just the laws of each endpoint.

For a proposed distribution on nonempty B, test the actual forms
```
C_B(f) = E_z[f(z,0 on B x B) f(z,1 on B x B)],
```
where z is one common exterior. A pair-free family makes every C_B zero. Keep these failure controls:
1. [Pair spectral obstruction](pair-spectral-obstruction-2026-12-17.md): every distribution on legal pairs, even with exterior-dependence, has a nonconstant Walsh test giving correlation at most −1/3. Unconditional all-character near-positivity is impossible. The witnesses are individual degree-one phase directions, not an inverse theorem for indicators.
2. [Odd-modulus control](torus-chart-flattening-2026-12-17.md): fixed-order Gowers flatness does not force recurrence at sizes outside a needed residue class. A sampler needs genuine size flexibility. Exact count rules are already covered, so don't substitute another result only about histograms.
3. Pairwise independence does not force the four valid completions in the full quadratic statement. The proposed manuscript's Chapters 3–4 amplify pairs via extra structure; treat that step separately.
4. A fixed square gadget repeated only within disjoint blocks cannot lower the density ceiling arbitrarily; color its Cartesian powers with the sum of a proper coloring modulo the palette size.

**Where to push next:** start with the binary square target. Work with a phase-decorrelated near-extremizer at a bounded density-drop window. Extract a uniformly bounded dictionary from a persistent mixed-cell defect, or give a finite energy increment preserving the common exterior and prefix marginals. The [original route](finite-window-route-2026-12-17.md) identifies the proposed proof's Theorem 1.6 and Chapter 25 as places to look. Establish a uniform window bound for the finite replacement, not just a search that eventually succeeds if the infinitary theorem is true. Stop and reassess if the argument uses only within-block flips, takes density from independent endpoints, or silently turns individual Walsh tests into a structural approximation of an arbitrary indicator.

## Original-note provenance

The second column is the Git blob identifier of the source. The ten mathematical notes are retained locally. The JavaScript check comes from the fixed-density note.

| Local file | Source blob |
| --- | --- |
| [finite-window-route-2026-12-17.md](finite-window-route-2026-12-17.md) | `cf9807d2183041090907a5c2d613c61b6da612d7` |
| [ordered-square-047-2026-12-17.md](ordered-square-047-2026-12-17.md) | `90b4a6ec571a07520b520c1d87aa318606370375` |
| [ordered-square-short-cycles-2026-12-17.md](ordered-square-short-cycles-2026-12-17.md) | `8c9cd4549f07420a52b52bc6b0feb4e426518433` |
| [torus-chart-flattening-2026-12-17.md](torus-chart-flattening-2026-12-17.md) | `cedabd67453d3dba473eabc9967a05888bb789f3` |
| [phase-density-increment-2026-12-17.md](phase-density-increment-2026-12-17.md) | `726fe366f8befadeb3cc3de77ba43d5d50a7105d` |
| [histogram-invariant-families-2026-12-17.md](histogram-invariant-families-2026-12-17.md) | `c49db25cc9f2fe931ff8dec80f0adc326dd254b1` |
| [pair-spectral-obstruction-2026-12-17.md](pair-spectral-obstruction-2026-12-17.md) | `2ce722ea6faf604c7f6e1c210e6bdad54e824498` |
| [mixed-influence-dichotomy-2026-12-17.md](mixed-influence-dichotomy-2026-12-17.md) | `9841c08b8bf908c5c994e61da7e79fef624f7025` |
| [arbitrary-diagonal-chain-2026-12-17.md](arbitrary-diagonal-chain-2026-12-17.md) | `4d098f585dba8476403e37ffe5b25ea9958a6d0c` |
| [unate-off-diagonal-families-2026-12-17.md](unate-off-diagonal-families-2026-12-17.md) | `71eb0a59573301d9036cf4b37d81515f550dd792` |
