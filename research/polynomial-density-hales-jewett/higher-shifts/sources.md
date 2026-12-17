# Source use for Shifts

17 December 2026 UTC. [Project and trust boundary](PROJECT.md), [verification ledger](ledger.md), [checks of transfers](notes/transfers.md).

## HS-S1. Proposed argument

Ryan Alweiss (submitting contributor), [Polynomial density Hales–Jewett](https://hexagonmath.org/pdf/2612.02600v1), Hexagon preprint 2612.02600v1, 13 December 2026. SHA-256 of the PDF consulted `218e4f3b1e3e2061108791120321b50e82fab0000ef7cfe90ff3c32fd45db8f6`. Locations below are printed pages. For version matching only, SHA-256 of the local text extraction consulted `e721127ff02b2b9715eb8ab7effefb049b782c3752494d4efdbb981e5c0a70b5`. The extraction's lines are optional search aids. The PDF controls mathematical notation. No extraction or page copy forms part of the handoff.

The paper supplies the strategy and the numbered model results listed below. The working manuscript gives the arguments needed in the project, including the uniform arithmetic arguments, in its own text. This manuscript treats the preprint as a proposal throughout and imports no assertion solely on its authority.

|Key|Proposal location|Use in the new proof|
|---|---|---|
|HS-S1a|§§28.1–28.5, pp. 135–143, lines 8566–9085|Charge readings on repeated pin columns, mask blocks, class bound, lower product and fixed contacts. The class argument also handles the case with a joint initial presentation.|
|HS-S1b|§§28.6–28.8, pp. 143–146, lines 9086–9275|Two averaging estimates, comparison of two frequency lists, fourth moment test. The unused-row and absolute-spectrum qualifications are essential.|
|HS-S1c|§§29.1–29.6, pp. 147–152, lines 9277–9638|Adapted projection, double averaging, absolute atoms and signed rectangle test. The finite rank trace uses both diagonal invariance and the whole base module.|
|HS-S1d|§§30.1–30.4, pp. 153–156, lines 9640–9824|Two independent charts, ordered common layouts, conditional positive matrices and recovery from a collision. The finite effects and normalization are given explicitly in the new proof.|
|HS-S1e|§§30.5–30.7, pp. 156–160, lines 9825–10086|Finite derivative dichotomy, interleaved copies of each vertex, reduction of one copy after randomizing the order.|
|HS-S1f|§§31.1–31.3, pp. 161–166, lines 10095–10401|Two tests on the square, finite one-copy transfers, conditional chart data. The new argument specifies the finite grids for whole-chart independence.|
|HS-S1g|§§31.4–31.5, pp. 166–168, lines 10402–10560|Use of the strict one-copy reduction, including harmonic translates, and diffuse projected character laws.|
|HS-S1h|§§63.1–63.4, pp. 350–354, lines 20833–21120|Visible atoms, coverage, masks and the positive spectral part. In the new proof the compression uses a finite matrix of cylinder measures.|
|HS-S1i|Surrounding model in §§15.4, 19.1–19.2, 20.1, 20.3–20.4, 21.1, 23, 24, 27, 38.1, 64, 66.1, 79.1 and 79.3|Checked the intended scopes of bias and transfer, the conditional chart, the enlarged groups, full pin colors and additional reserve tests. Dependencies of Shifts are on the project proofs listed below.|

## HS-S2. Project proofs

[Input fingerprints](INPUTS.sha256) bind the substantive companion versions consulted for the interface and proof checks. The SHA-256 of the list is `7cde0e6cc90be17636a099243012b29304059ecdcb40931120b1aadfe7824b7d`. It includes the root scope and the working interfaces. These denote specifications. The TeX texts, with the qualifications in [HS-T1–7](notes/transfers.md), supply the mathematical implications. Earlier versions remain included so the history of a check is visible. A path to a changing active module denotes the subject of the check. The hash identifies the version checked.

* [Arithmetic](../higher-root/drafts/03/tables.tex) with [the revised dense-list argument](../higher-root/drafts/04/tables.tex) and HS-T7. The conventions for [controls](../higher-root/notes/table-conventions.md) use expression indices with a single arithmetic filter-cost function. [Charts](../higher-arity/charts.tex) supply the stationary restriction and the ancestor convention. These are used throughout and especially in §§30–31.
* [Phase laws](../higher-bias/drafts/01/phases.tex), [symmetric conversion](../higher-bias/drafts/02/grade.tex), [finite comparisons](../higher-bias/drafts/02/compare.tex), [filter](../higher-bias/drafts/02/filter.tex), [bands](../higher-bias/drafts/02/bands.tex), [fields](../higher-bias/drafts/02/fields.tex), [pin operations](../higher-bias/drafts/02/pins.tex), [dominated matrix law](../higher-bias/drafts/02/descent.tex). The later variants of the comparison and domination arguments are bound and rechecked in HS-T7. For the transfer with varying raw prescriptions Shifts explicitly verifies consistency and domination at the matrix level.
* [Dictionaries](../higher-root/drafts/03/dictionary.tex), [class criterion and lower vector](../higher-root/drafts/03/width.tex), [mixed and lower laws](../higher-root/drafts/03/mixed.tex), [primary choices](../higher-root/drafts/03/primary.tex), [pin frame](../higher-root/drafts/04/frame.tex), [shift action and kernel sampling](../higher-root/drafts/04/blocks.tex). See HS-T1–4.
* [Independent kernel argument](../higher-compact/drafts/06/kernel.tex) used in §29. The [profiles](../higher-compact/drafts/06/profiles.tex) and [compact conclusion](../higher-compact/drafts/06/compact.tex) are downstream checks only.
* [Fourth moments](../higher-atoms/drafts/05/fourth.tex) supplies the invariant-local atom enumeration. A preliminary reading used `59ad824a89e13c6501838da82f7a221381b255e5ae9b3294bd48fa4514551a1d` and the draft 05 recheck used `f0e09ddc94832bc7f99b015afddd4ee2f3e31a92a19351ebba1408ffe1c21288`. The [harmonic construction](../higher-atoms/drafts/05/readings.tex), [cutoffs](../higher-atoms/drafts/05/cutoffs.tex) and [support lift](../higher-atoms/drafts/05/supportlift.tex) instantiate the second application of §31 after §63. See HS-T5–6. The ordinary application precedes those chapters.

## HS-S3. Trust boundary and checks

The tracked author review follows Protocol A, framework edition 2 of 13 November 2026, research handoff amendment 16 December 2026, local SHA-256 `5171835b01149870c4e49cb547d0f95fb69ad8f4418fd6ff67e971b426f98b75`. No software, original classical proof or additional published theorem is an assumption for this component. Numerical foundations, Fourier and spectral conventions, finite-dimensional linear algebra, elementary probability and their applications are itemized in the ledger. The [finite checks](checks/README.md) include both expected failures of strengthened claims and positive checks of the retained version. They are diagnostics independent of the general proof.

For the stand-alone typesetting diagnostic the joint arity preamble had SHA-256 `48c18759ac8651165766716ae2f790d87b7e0c0fa32f8d67eb32407dd35e0cbc`. A local harness supplied dummy numbers only for out-of-component labels and an entry for the preprint, then loaded §§28–31 and §63 at their intended section numbers. It served to check TeX syntax, label uniqueness and local formatting. The actual label and bibliography checks belong to the full assembly.
