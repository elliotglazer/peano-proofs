# Mathematical review of the ERH research checkpoint

First reading on 17 December 2026 UTC. These are mathematical review notes on a research checkpoint under the research handoff amendment to Protocol A. They carry no release or certification status. The proposed result concerns one numerical sentence in $I\Sigma_1$ for variable fields and precisions. The argument works inside $T=\mathsf{WKL}_0+\mathsf B\Sigma^0_2$ with set parameters, then applies conservation externally. The use in another argument of any consequence of the proposed result is conditional until the full chain closes.

## Identity of the texts read

The inventory identifiers below refer to [the authors' CHECKS](../../isigma1/CHECKS.md) and [review questions](../../isigma1/REVIEW.md) at revision `9646e970c8aab02bbf7bea8500fd9596e1eccab8`. The following path and digest pairs are relative to `research/` at that revision. R and A mean the two indicated TeX files, with line numbers from those files.

| Short name | File | SHA-256 |
| --- | --- | --- |
| [R](../../isigma1/erh-isigma1.tex) | `isigma1/erh-isigma1.tex` | `f8f6927801819ec9de5a0f25fda1e1634d3356d689fcdc74740567a151627167` |
| [A](../../erh/erh.tex) | `erh/erh.tex` | `1adbee0ade9391ff1dcec426e2300db77e37751b11ff02fc1f772c794adcd6cd` |
| inventory | `isigma1/CHECKS.md` | `bda034d73ef2db097416400b84b42846b9cf658050eee8c61f3aa47f00cfc98a` |
| questions | `isigma1/REVIEW.md` | `84dc90624eec590367086cda0a7ab46aeadc98b16f23d2546a340e9f476019ae` |
| scope | `isigma1/PROJECT.md` | `1c37e823c3912b7a33474b01ebaf8e0eca426639041182c45a959924126f9a50` |
| locations | `isigma1/SOURCES.md` | `647cb27d79d890d383af1c6bc96ebdf5a91e8c1de7f371c737a8154979cf037c` |

A is the cited PA research draft with blob `71150d28b816c1bbf61127aa79af385f6b254f98`. The tagged PA ERH article with another checksum has different section and lemma numbers. References below to analytic and geometric calculations in A are references to the actual arguments, without using the PA conclusion as a theorem of the weaker theory. Conditional status in a local entry includes its indicated dependencies.

## Ledger

* [I-01, I-02](01-logic.md) for the model construction and finite tests.
* [E-01, F-01, F-02 and the grid and bounded search parts of E-03](02-input.md) for the interface between certificates and zeros.
* [I-03, I-04](03-comparison.md) on the finite spectral order, interpolation, square, simulation, trace and elimination steps.
* [I-05](04-plane.md) on the plane, compression and diagonal rank obstruction.
* [I-06](05-adelic.md) on the support, binary gain, common field and residue price.
* [E-02](06-analytic.md) on finite algebra, cyclic reciprocity, ray functions, the explicit formula and internal cyclotomic use.
* [E-04](07-excess.md) on the common bands and quantifier order for prime excess.
* [E-03 remainder and F-03](08-lcm.md) on both contour implications, discriminants, saturation, irreducibility and bit complexity.
* [E-05 and F-04](09-pressure.md) on reads, finite sectors, model pressures, probes, Frobenius and the single comparison length.
* [E-06](10-obstructions.md) on closed failure spectra, activation, three stages and exact output labels.
* [E-07 first part](11-reflection.md) on the fitted price, twist, walls, filtered product and residue tangent.
* [E-07 second part and F-05](12-clock.md) on slot order, widths, path spectra and the residue module, with independent order and sign controls.
* [E-08, E-09 and F-05](13-end.md) on the common tensor, replica pullback, carry, uniform upper and lower estimates and the numerical conclusions.
* [ER-R1–R5](14-rechecks.md) collect further falsification attempts, consequences of alternative conventions and the diagnostics checked here.

## Assessment on this revision

I read R §§1–27 and Appendices A and B as one argument. The checks above give a positive mathematical assessment of I-01–06 and E-01–09, including the corrections in F-01–05. On a second pass I found no unresolved substantive objection to the **proposed** proof at this checkpoint. Three details of convention are recorded with their rechecks at the end of [ER-R1–R5](14-rechecks.md). The main residual review risk is the length and interaction of §§8–12, particularly the resource and multiplicity accounting in §11. This review is a paper argument and includes no independent implementation of those finite graph constructions.

* The shared result in §12 supplies one geometric price, local witnesses per demand, and a residue comparison at a fixed place valid on all integral lifts in the specified field. The interpretation of repeated demands and copy counts is essential. This input to the other manuscript is independent of the proposed ERH conclusion.
* Proposition 4.3, the grid and the two ideal inequalities have a separate argument of equivalence or reduction. The analytic argument runs in $T$. The numerical reductions use external conservation only for their indicated first-order forms. Polynomial time concerns the dense polynomial and unary norm bound in the specified decision problem, with no polynomial time claim for an exhaustive zero search.
* The main assertion in R concerns the universal exclusion of the original `Bad` predicate. The first-order formulation uses a **separate** bounded accepting trace. The contradiction in §27 applies in $T$ with all fields, list lengths and precision inputs variable. The two model arguments support the transfers to $I\Sigma_1$ and PRA for the stated numerical conclusions. Later use of analytic names or zeros still requires the analytic argument in the ambient theory.
* This record does not assess S-01–11, F-06–08 or the numerical choice of the Schanuel constant. It does not change the research status in [the authors' notice](../../isigma1/README.md), SHA-256 `5303141bc23ae7c8b358e7e52903c5c29dc87bb0331df44b92c72ad0bb91f20e`.

