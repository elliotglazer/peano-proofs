# HP-F · Findings and revision log

## D1 · 17 December 2026

The initial complete modules are preserved under [drafts/01](../drafts/01/SHA256SUMS), manifest `618073256197b4e75b8bd48181e3f37ff8fb2af30d7aff3d00edc5ae14152c1e`. The [source and interface inventory](input-01.sha256) at this review has digest `43dcfaa5e99b9fac92a5e2b516fad123639e7f91be3a6ada9ae7cab5e6cd641f`. Decisions here are scoped to that draft. Later notes record the result of checking the edits.

### HP-F01 · Vanishing groups

In `polar.tex` 338–390, `comparison.tex` 16–18 and `points.tex` near the end of the replacement proof, can an orbit-small discarded component produce a nonvanishing value at the distinguished point if its whole group is discarded? The preliminary enlargement at `points.tex` is then unavailable because there is no retained high-norm entry to bound its physical vertical dimension. Before the change of frame each discarded span still has a bounded list of rays with bounded amplitudes and Gram eigenvalues separated above zero on our tight pieces. The minimum Euclidean norm coefficients for a vector of vanishing norm therefore tend to zero, which controls every point by the amplitude bound. This resolves the issue for the original point even before naming. The synthetic experiment uses just the retained components. Inserting this argument after the discard and specifying the retained list in `comparison.tex` makes the scope explicit. No additional hypothesis.

### HP-F02 · Restriction reference

`transfer.tex` 601 called `hg:2.2` a lemma. The arity statement is a theorem, applied with zero parameters, which identifies fixed maps with words. Only the term and this numerical parameter need clarification.

### HP-F03 · Number of selected probes

A literal sequential selection of a new limiting convex combination at each of a variable number of stages would not be justified by repeated invocation of arithmetic compact choice. The neighboring `higher-gauss/sampling.tex` at digest `7b336536…` uses a common table of finite recipes, chooses all probes with finite inputs simultaneously and substitutes them in a second indexed list. Each positive-overlap structured contraction uses a fixed first-list recipe. Its approximation need only preserve positive pairing with the true contraction. The ray comparison, polar identification and tests in §§55–58 all use the actual recipe at this role throughout. The restricted-array approximation in `transfer.tex` 138–158 and 273–329 therefore uses the same finite recipe, the same level and the same true-error gate. No choice is recomputed on the restricted array. This alternative to iterated limiting constructions is incorporated in D1. The neighboring author separately checked the joins at 55, 56 and 61 through the lower-measurability step. Convergence of higher moments on the final slow diagonal should be included in the record of that construction.

### HP-F04 · Auxiliary binary labels and phase sign

A frame law on the original spans does not supply the law for newly adjoined independent labels. In `exclusion.tex` the enlargement uses a fresh reference field at the larger dimension and pulls all multipliers back by restriction to the old dual. Fourier inversion then supports the new transition kernels on the old spans. Restriction of the larger reference field gives the old law by the uniform choice of all coefficients. The two Fourier exchanges preserve physical support parity even when the increment in dimension is odd. With the stated inner product, linear in the first variable, the coefficient vector must be multiplied by the same negative phase as the field to remove the phase of a pure coefficient. This sign is fixed in D1. An independent alignment review at `geometry.tex` 89874628 and `fields.tex` ad7d89c3 confirmed the application of `hg:32.1`, `hg:32.pivot` and `hg:33.1–2`, including the auxiliary extension.

### Pending D1 checks

At the first dependency snapshot, `hg:22.3` and the trajectory rules of §27 were still under development. Their uses are conditional. The checks of the other home proofs are recorded separately by their authors. The supplemental arithmetic review and finite diagnostics remain to be completed.

## D2 · 17 December 2026

The amended modules are preserved under [drafts/02](../drafts/02/SHA256SUMS), manifest `6fb2126ec0151c04b8bacc2ddb2d2725d97d2bda424ee99a71fc508b5451fec8`. The [source and interface inventory](input-02.sha256) at this review has digest `a935375fbe4db18493bdb1b03c5ae36fd53071f9646a1087a50bb79f746aab7d`. The TeX harness processed the eight modules successfully, with one underfull vertical box. Assembly review is separate.

### HP-F05 · Cost of dropping whole groups

HP-F01 now appears in `polar.tex` 357–363 and `comparison.tex` 16–17. Outside a set of arbitrarily small limiting probability, the list lengths, inverse nonzero Gram eigenvalues and ray amplitudes have common bounds. For coefficient vectors orthogonal to the kernel, squared norm is bounded by the inverse eigenvalue bound times squared norm of the represented function. At a point the absolute evaluation is bounded by the largest amplitude times the square root of list length times the coefficient norm. This holds on any group even when every component there vanishes. First send the represented norms to zero and then exhaust the bounds. The same retained list is used in the comparison moment law. No downstream change at `points.tex`.

### HP-F06 · Descent on the common lower field

In D2 `transfer.tex` 348–442 uses a single free forced switch in `hg:21.1`. At one block row \(A\), choose the same random \(M\) outside \(A\). Both \(M\) and \(M\cup\{A\}\) yield errors tending to zero in expectation. Commutation bounds the distance squared to the intersection by the sum of the two errors for each \(M\). The two-step path puts this intersection inside the field for \(A\) with \(M\) prescribed zero and hence inside a fixed increasing-zero join. Distance to that fixed join is therefore zero. On this marked invariant vector there are no additional ordinary shift rows supported within the marks. `hg:20.4` supplies the free projection. The zero-cost additional block interpretation of the untranslated vector uses `hg:27.2–3`, approximating by observations avoiding that block. The transfer of membership uses `hg:20.3`, where conditioning has a fixed positive probability. All shorter pins split because the remaining arity exceeds the grade. The hypotheses of `hg:22.3` in descent.tex `d3d916e0…` are now met.

For the numbered list of lower generators the moment order per vector and finite bounds per test suffice. `hg:weakfamily` in tables.tex `d1d3c1c2…` uses the weak compact ball, imposes each finite span and earlier equality by the corresponding linear conditions and extracts a norm-dense list by closed balls around rational cylinder tests. Extra marks, cutoffs and placements run through numerical parameters. The contact convention is finite and common across the entire list used in any one application. No arbitrary realization-dependent bounds are substituted for the fixed dictionary bounds.

### HP-F07 · The sampled marginal

`hg:sampled` in blocks.tex `d0cea1b2…` gives conditional law \(\mu\) for each output index and each fixed word on the stable field. It applies by first adjoining a fresh chart off a finite list of generator marks. At the current word the paired tests against this list have the same mean as on the fresh chart by raw stability and disjoint replicas. Extremality then gives a constant conditional expectation on the whole generated field. Since the forcing pullback commutes with its projection, this extends to settings using previously marked sites. The coupled law of the entire chart need not remain constant. The application in `hg:eq61.3` uses only the marginal for each index and word while sampling the whole legal chart per index. This has been made explicit in D2. HP-F02 is corrected with the zero-parameter instance of Theorem `hg:2.2`.

### HP-F08 · Scope of the assumptions

The Gauss update at `ordinary.tex` `20604eab…` distinguishes the free multiplier \(M_b\) from the common-zero field \(D_b^\circ\) used to join the two copies in `hg:eq46.1`. The hypothesis in §62 refers to that exact equation. It asks for vanishing after applying the free multiplier on the indicated square. In the finite-window approximation at §61 the moment controls in `tests.tex` `f2436d49…` and `sampling.tex` `3a3855d4…` include the higher even exponents for retained quantities. These address the need in HP-F03. The §§55–62 argument still requires all the other inputs of §46. This is a check of the joins and does not decide the antecedents of §46.

## Final adjacent versions · 17 December 2026

### HP-F09 · Joint spectral projections and moment diagonals

The [third inventory](input-03.sha256) has SHA-256 `e21d8d59d3dc93f5f8f1a59cd0e66c44afd000fce11aff2a18981ded42f21e26`. Compared with the second inventory only mixed.tex and transport.tex changed. Mixed.tex `8372d507…` 499–515 specifies joint spectral projections on the conditional space, which commute with primary forcings since the comparisons and their adjoints do. The extraction of \(Q\) in §61 uses joint comparison bands and the static sample lemma on earlier fields, so it does not require an arbitrary commuting projection. Transport.tex `0f15c80d…` 271–303 spells out the slow diagonal through successive even orders, with the \(L^p\) contraction bound for the target. Taking the limit before the moment estimate, or that simultaneous slow diagonal, is exactly the use in HP-10, HP-17–18 and HP-20. These clarifications preserve all their applications. The D2 manuscript bytes still agree exactly with the live eight modules.
