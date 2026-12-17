# Guide to the arithmetic work

This subarchive begins 2026-12-17. [Scope and target](PROJECT.md) specify the uniformity in the degree, the coefficients and the number of odd zeta values.

* [Finite-level idea and the single-line flag](notes/routes.md) gives the working argument and the alternatives considered.
* [Source search](notes/sources.md) separates previous results and proposals from the Peano arguments used.
* [Checks and applications](checks/ledger.md) records the mathematical tests, issues and subsequent changes.
* [First drafts](drafts/01/) retain the initial modules for comparison with later versions.

The checks in this directory apply to the arithmetic work and its stated interfaces. The companion study covers the construction of those interfaces. Any later amendment is dated and kept with the original evidence.


[Direct determinant check](notes/newton.md) gives the triangular proof with an optional finite diagnostic and its reproduction details. The [first arithmetic version](drafts/01/) uses rectangular interpolation followed by a minor argument. The shift found at the first joint read is addressed in the [precision section](scale.tex) and in the companion comparison. The [findings ledger](checks/ledger.md) records the affected versions.


## Handoff for the proposed proof

The intended location is `research/odd-zeta/bounds/` alongside the [proof directory](../proof/). This proposal has no associated release tag. The displayed bound concerns arbitrary finite initial tuples and one universal PA statement. There is no claim about all periods, all multiple zeta values or a derivation checked in a proof assistant. No publication or repository change is part of this directory.

The files here are original arithmetic modules, working notes and mathematical review. The exploratory exponential with a logarithm of a triangular matrix in [routes](notes/routes.md) is superseded by the integral winding rows, direct restriction and moment formula of [§2](../proof/drafts/oz3/loops.tex) as included in [OZ5](../proof/drafts/oz5/oddzeta.tex#L211). In particular the actual proof works on a linear subquotient and takes no 2-adic logarithm. The direct Newton determinant proof is a cross-check on the rectangular interpolation in §4. The alternative induction on period count was dropped because a single rational flag, with the scale chosen after all coefficient data, suffices for the bound requested. The initial shift error would have broken that flag argument. See OZB-F1 in [the ledger](checks/ledger.md) for the correction and its consumers.

[Drafts 01](drafts/01/) preserve the original arithmetic files. [Drafts 02](drafts/02/), [03](drafts/03/), [04](drafts/04/) and [05](drafts/05/) preserve the arithmetic inputs to the respective joint manuscripts. The [verification ledger](checks/ledger.md) binds the versions to SHA-256 digests, compares the revised applications with the linked project proof and gives the reproduction commands. The latter use Python 3 and its standard library only. Neither the source manifest check nor the small diagnostics are used in proving the universal bound.

For further review, first compare [OZ5 §5](../proof/drafts/oz5/oddzeta.tex#L786) with the cited PS constructions on a point, including the actual quotient lattice and both residues. Then check [§6](../proof/drafts/oz5/oddzeta.tex#L1255) against the finite budgets, starting with the order of the outer band, grade list and precision requests. The most delicate linked input for this review is the precision-uniform comparison on full word spaces. Its first-order exponential-graph conclusion alone is insufficient. The ledger treats the specified arguments of the prior Schanuel paper and the included supplemental calculations as part of the proof. The current assessment leaves independent review of the combined proposal open.

