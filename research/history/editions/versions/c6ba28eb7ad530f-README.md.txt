# Reading reports on the two proposals with $\Sigma_1$ induction

[Questions](../isigma1/REVIEW.md) · [Original inventory](../isigma1/CHECKS.md) · [ERH review](erh/README.md) · [Finite checks](erh-extras/README.md) · [Maxwell formula](schanuel/maxwell-supplement.md) · [Exceptional pairs](exceptional/F08.md) · [Changes and replay](RESEARCH.md)

The [reviewed revision](https://github.com/elliotglazer/peano-proofs/tree/public-v1.39.0/research/isigma1) is dated by its Git identity. All line numbers refer to the original TeX. This is a mathematical review dated 17 December 2026. The two proposed proofs remain research manuscripts. The full ERH report, two specific Schanuel findings and the accompanying checks are available in this first installment. A complete assessment of the Schanuel application requires the remaining review of its assembled text.

## Shared comparison

The ERH reader found no unresolved mathematical objection to **I-01 through I-06**. The main residual uncertainty is the accounting in ERH §11 when the input list, routing data and multiplicities grow together. The following answers follow the order of the notice.

| Question | Finding and location |
| --- | --- |
| Finite errors and elimination | [I-03, I-04](erh/03-comparison.md) trace one derivation of variable length. Fix the preliminary lists before assigning seeds. Bound the transport error and error in the weights separately, retain both square bounds, and extract a finite witness to failure of closed feasibility. The cover is finite for the prescribed comparison. |
| Plane with repeated demands | [I-05](erh/04-plane.md) follows the shared assignments through compression, signed sums, the two rank bounds and determinant. [A second calculation](erh-extras/graph.md) splits 49,152 arcs with 10,634 subdivisions crossing field boundaries. It deliberately tests inconsistent layouts and incorrect sign conventions. The finite test checks these instances only. |
| Places, fields and prices | [I-06](erh/05-adelic.md) obtains one geometric price $H$. A specified tensor, placement, parameter, field and finite list of places form one demand. The local witnesses may depend on that demand. At a selected residue place the price $J$ applies to all the prescribed integral lifts. [The pressure review](erh/09-pressure.md) and [the final comparison](erh/13-end.md) keep the fixed price through changes in the copy count. |
| Induction and model constructions | [I-01, I-02](erh/01-logic.md) and [the second pass](erh/14-rechecks.md) specify bounded prefix tests, witnesses for strict failure and common precisions. Pressure is used through lower cuts. Model extension and conservation are external. Only the stated first-order forms pass through them. |

## ERH

| Question | Finding and location |
| --- | --- |
| §§3–5 | [E-01 and F-01–02](erh/02-input.md), [E-02](erh/06-analytic.md) and [E-04](erh/07-excess.md) cover cyclic norms, characters, multiple zeros, continuation and the simultaneous prime excess bands. The accepting trace is a separate numerical argument. |
| §§13–20 | [E-05, F-04](erh/09-pressure.md) and [E-06](erh/10-obstructions.md) trace the two pressure comparisons, Frobenius, the closed obstruction, the finite difference and the three successive errors. A bound for a fixed scale alone would be insufficient. |
| §§21–27 | [E-07](erh/11-reflection.md), [digit and residue checks](erh/12-clock.md) and [E-08–09, F-05](erh/13-end.md) compare the two estimates on the same replicated tensor. Cutting a letter leaves the cell maps fixed. Positive derivations must be pulled back in the specified order. The error comparisons use the growing lane count. |
| Separate numerical implications | [E-03 and F-03](erh/08-lcm.md) treat both contour estimates, both discriminants, local enlargement and bit bounds. The decision procedure has a dense polynomial and a unary norm bound. Its complexity statement does not apply to a general zero search. |

**Result of the two readings.** The reader found no remaining substantive objection to the proposed uniform numerical exclusion in Theorem 1.1 or to the separate reductions at the reviewed revision. The [three clarifications](suggestions/erh-conventions.patch) specify how to round, how sites move with names and which denominators to clear. Each is used with the conventions in [the rechecks](erh/14-rechecks.md). The [Goldbach comparison](erh-extras/tg.md) traces the first application to the precise record. The [second Goldbach paper](../goldbach-isigma1/v2/README.md) still identifies reliance on the proposed exclusion.

## Schanuel findings available so far

* **S-04, S-05.** The argument at S 9403–9420 proves the identity on localized Maxwell states. Extending it to the whole completed fixed locus requires another argument. Use [SI-X2–X3 and SI-X5–X9](schanuel/maxwell-supplement.md), taking the unfolded construction of SI-X9 in place of SI-X4. [The second reading](cross/maxwell.md) checks this repair conditional on the register and pad constructions. In particular ordinary density and semicontinuity on their own would not suffice.
* **S-11, F-08.** For the specific $F_2(6)$, [this calculation](exceptional/F08.md) rechecks the ordinary input with both stronger margins, using the **corrected** predecessor and its cited earlier results. The old §19 omitted the interval width in a carry estimate. The later version pays that cost inside the existing bound. [The proposed edit](suggestions/schanuel-constant.patch) changes just the references and explanation for this use. The generic constant and the least-constant algorithm are separate. Neither the cutoff nor the least value has been evaluated.

The reports describe informal proof checks and the exact scope of finite diagnostics. They do not assert formal derivations in $I\Sigma_1$ or PRA. No tagged verdict changes.
