# Planar unit-distance graphs, edition 1.47

[Results and papers](README.md) · [Reproduction](CHECKS.md) · [Earlier handoff](../hn-85/proof/RESEARCH.md)

## Origin of the upper estimate

The [review of the rectangular theorem](../hn-bounds/upper/bands-review.md) fixes the normalization of the five-colour input. The finite construction develops Benjamin Przybocki's rotation argument, cited in the [article](../../releases/v1.47.0/double.pdf#page=2). In the following table the last number in each estimate is the $a$ in $n_6<2^{2^{2^a}}$.

| Step | Estimate | What changed | Original record |
| --- | --- | --- | --- |
| [Previous edition](../../releases/v1.46.0/double.pdf) | 63 | Nested lists of rational rotations | [Development and sources](../hn-bounds/RESEARCH.md) |
| [First revision](lower/rotations.tex) and [overlapping intervals](lower/windows.tex) | 54 and 50 | Shorter exponent windows, changes of scale and valuation counts | [Notes R1–R8](lower/NOTES.md) · [Inventory](lower/INVENTORY.md) · [Guide](lower/RESEARCH.md) |
| [Moment estimate](lower/moment/double.tex) and [paired digits](lower/moment/final.tex) | 47 and 46 | Efficient congruencing and digits from both sides of a crossing | [Notes R9–R11](lower/moment/NOTES.md) · [Inventory](lower/moment/INVENTORY.md) · [Guide](lower/moment/RESEARCH.md) |
| [Reviewed final argument](lower/eighty-six/upper.tex) | 42 | Centred lists, a direct exponential tail and two weighted averages | [Derivation](lower/eighty-six/NOTES.md) · [Inventory](lower/eighty-six/INVENTORY.md) · [Guide](lower/eighty-six/RESEARCH.md) |

The last directory name records a question about the lower bound. No lower bound of 86 is claimed. The estimates in each working directory refer to the version there. The article links on the [front page](README.md) give the current statements.

## Origin of the lower estimate

The [preceding edition](../hn-85/README.md) excludes 84 vertices. Its [inventory](../hn-85/proof/INVENTORY.md) includes the source and hypotheses for the crossing inequality. The [pair calculation](lower/pairs.tex) changed the angular cutoff and the resolution of the geometric test. The [complete argument](lower/lower.tex) and [application record](lower/INVENTORY.md#lower-bound) include the revised angular integration and case counts. The [continuation](lower/continuation/PROJECT.md) gives the estimate at order 85. An initial numerical prediction of 463 failed the interval test at short distances. The [working notes](lower/continuation/NOTES.md) record that failure, the correction, the role of the journal crossing estimate and the remaining configurations.

## Research versions and review

The [pinned earlier inputs](lower/BASE-SHA256SUMS) and the [working manifests](lower/eighty-six/FROZEN-SHA256SUMS) fix the sources used in the derivation. The two [review records](single/review46/REVIEW.md) and [final calculation](single/review42/REVIEW.md) have their own input and result digests. They give an independent reading and a second implementation of the finite checks within the author team. The working papers and notes retain their original dates, references to preparatory work and intermediate constants.

The [comparison program](articles.py) incorporates the order-85 argument as Section 9, adds the order-85 bound to the abstract and introduction, and replaces references to the separate manuscript by internal references. In the construction it identifies the new argument in Section 6, gives the exact exponent in Corollary 2 and links the companion. It also records typographic changes. The [edition inventory](../../verification/public/v147-changes.tsv) includes the resulting texts and both PDFs.

These files preserve the available mathematical notes for the published proofs. The [prior account](lower/RESEARCH.md#provenance) identifies missing material on the earlier 74- and 79-vertex estimates. No reconstruction is substituted for either missing item. No unpublished manuscript by another author is distributed here. The separate search for a single-exponential estimate and the unfinished attempt to exclude 85 are outside these proofs.
