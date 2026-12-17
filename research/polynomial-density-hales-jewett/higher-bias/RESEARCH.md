# Bias, phases and comparisons for variable finite degree

17 December 2026 UTC. This is the R37 working contribution for sections 14–22. It includes the proofs, records of their development, author checks and reported repairs. Its scope is the stated input and output of those sections, with the common numerical law machinery and chart conventions supplied by the rest of the article. It does not claim an independent verification of all the other inputs to the density theorem.

## Reading guide

* [Tracked claims, source receipts, revisions and dispositions](LEDGER.md). This is the current author review. [Project](PROJECT.md) and [interfaces](INTERFACE.md) are the initial planning documents. Use the checked TeX statements for exact hypotheses.
* [Finite rank, compact spectrum and counting models](notes/finite.md) records the arguments for sections 14–16, choices of uniform numerical tests, and checks on alternatives which would lose them.
* [Covariance, spectral controls, fields, pins and descent](notes/comparisons.md) covers sections 17–22. The filter uses a total numerical search from an independent spectrum. A preassigned double exponential in the moment order is not asserted.
* [Checks on uses of the lemmas](checks/applications.md) identifies specific downstream hypotheses, adverse cases and responses, including the passage to atom labels and reserve readings.
* [Replay and limitations of the finite diagnostics](checks/README.md), [program](checks/bias.py), [exact output](checks/bias.txt), and [manifest](SHA256SUMS).

## Article order

Use [rank](rank.tex), [phases](phases.tex), [grade](grade.tex), [covariance](covariance.tex), [compare](compare.tex), [bands](bands.tex), [filter](filter.tex), [fields](fields.tex), [pins](pins.tex), [descent](descent.tex) in that order. Bands and filter belong to the same section. The integrator supplies the article preamble, references and bibliography.

## Historical files

[Draft 01](drafts/01) contains the sign error and two early partial proofs. [Draft 02](drafts/02) is the first complete module set and its diagnostics. The two planning documents there have an extra .snapshot suffix, preserving their original bytes and original paths relative to the module root. The earlier texts remain evidence of the development, with the corrected assertions identified in the ledger. The local reading driver and its output are excluded from the package. The manifest covers the current modules, records, checks and preserved drafts.

These are mathematical manuscripts and finite tests for a proposed arithmetical proof. They contain no source pages or private correspondence. No diagnostic run certifies general PA derivability.
