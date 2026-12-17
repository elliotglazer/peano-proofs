# Smith–Toda complexes at large primes

[Paper](../../releases/v1.0.0/308.pdf) · [TeX](../../releases/v1.0.0/308.tex) · [Claim register](../308.md) · [Further objections and replies](../308-recheck.md) · [Assembly review](../integration.md)

The proposed PA result concerns the finite MU witnesses in (1)–(2), with the height variable and all sufficiently large odd primes at each height. The BP interpretation uses a multiplicative retraction. The paper does not give an explicit prime cutoff. The [original development](../../research/history/README.md#smithtoda-complexes) includes the objections and candidate repairs. [The identification of version D](gaps.md) has a limitation.

## What was checked again

The issue in [(41)](../../releases/v1.0.0/308.tex#L2958-L2986) is equality on the actual powered source before Euler inversion. An equality after localization would be insufficient. In the [additional comparison](powered-carrier.md), one inserts the same neutral pair in both representatives. The inverse Thom classes cancel there. Rotating the anti-diagonal interchanges the two copies of the permuted representation, keeping the distinguished letter and the common free parameter fixed. The unsuspended comparison then restricts to the smaller lens before passing to the quotient.

This calculation uses the signed-word calculus and the positive free-test comparisons of the paper. For those inputs see the [signed-power review](../stfinal-signed.md) and the [four-copy comparison](../stlast-signed.md). The result is a further local check. The review of the moving-weight assertion [(29)](../../releases/v1.0.0/308.tex#L2595-L2615), the selected vertex [(36)](../../releases/v1.0.0/308.tex#L2843-L2858) and the final detector still relies on the paper and the earlier records. The [R32 comparison](../r32/README.md) explains what its later calculations test.

## Mathematical working notes

The fifteen notes below retain their individual hypotheses. A phrase such as “remains to check” in one note can refer to a step handled in another. For the disposition of the questions about the two carriers, consult [ST-L1–L5](powered-carrier.md) together with the assembled argument.

### Representatives and the lens graph

* [Direct audit of the same-representative reduction in (41)](../../research/308-audit-same-representative-reduction-2026-12-16.md)
* [An explicit finite free-parameter test for (41)](../../research/308-audit-finite-lens-graph-2026-12-17.md)
* [Paired Thom corrections on the finite lens graph](../../research/308-audit-paired-thom-correction-on-graph-2026-12-17.md)
* [The unsuspended leg of the lens comparison](../../research/308-audit-unsuspended-lens-comparison-2026-12-17.md)
* [Audit of whole-block augmentation on positive free tests](../../research/308-audit-whole-positive-block-lifting-2026-12-17.md)
* [Direct audit of the truncated lens coefficient argument in §10.2](../../research/308-audit-lens-coefficient-identity-2026-12-16.md)
* [Normalized lens units in the last cancellation](../../research/308-audit-normalized-lens-units-2026-12-17.md)

### Cones, lifts and supports

* [Direct audit of the compatible cone maps in (19)](../../research/308-audit-euler-cone-restriction-2026-12-17.md)
* [The actual path-fiber prism in (19)](../../research/308-audit-path-fiber-prism-2026-12-17.md)
* [Finite odd complement and two-step cone comparison](../../research/308-audit-odd-complement-and-cone-composition-2026-12-17.md)
* [Strict two-layer cube null and the relative lift](../../research/308-audit-finite-cube-null-and-lift-2026-12-17.md)
* [A common graded attachment roof](../../research/308-audit-common-graded-attachment-roof-2026-12-17.md)
* [Transporting the whole fixed-color pullback triple](../../research/308-audit-whole-pullback-triple-2026-12-17.md)

### Moving weights and descent

* [The moving-weight bridge into the Moore layer](../../research/308-audit-moving-weight-moore-vanishing-2026-12-17.md)
* [Descending the same-vertex identity before nilpotent evaluation](../../research/308-audit-same-vertex-descent-2026-12-17.md)

## Further review

A useful independent check would follow one represented generator from the all-weight comparison in §8.2 through the two Euler layers and the detector in §10, with all stabilization paths retained. A separate check concerns the uniform coding of those choices as height varies. These suggestions do not change the claim register.
