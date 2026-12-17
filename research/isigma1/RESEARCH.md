# Research notes on $\Sigma_1$ induction

[Manuscripts](README.md) · [All working files by subject](NOTES.md) · [Source concordance](SOURCES.md) · [Proof inventory](CHECKS.md) · [Review questions](REVIEW.md)

The [checks directory](checks/) preserves the mathematical working files of the research agents. It contains 23 review notes, 225 LaTeX fragments and six programs. Three further programs accompany the papers at the top level. The notes below describe the scope of each reading. The manuscripts give the current statements.

The two papers share a comparison of tensors, even though their arithmetic conclusions concern different objects. The first use needs one geometric price with local prices available for each target. The second also needs the comparison over fields obtained by sampling embeddings. A review of these two uses should begin with the same argument in the first paper. Section references in the following tables are to the assembled edition.

## Common arguments and ERH

| Sections | Mathematical working notes |
| --- | --- |
| §§2–5, Appendices A–B | [Finite algebra, analytic continuation and prime excess](checks/analytic-audit.md). [Pointwise coding of the PA record, local norm calculation and the ordered factorization](checks/jfinal-interface.md). |
| §§4.5–4.8 | [The least common multiple of ideals, the discriminant bound and computation](checks/msat-computation.md). The local calculation explains why reduction in the original power basis can give a wrong answer. |
| §§6–10 | [Finite comparisons, simulation and the height bound](checks/height-coverage.md). [Uniformity in a derivation and the two error estimates](checks/cross-audit.md). |
| §§7, 11–12 | [Metric, plane and place prices](checks/plane-audit.md). [Closed spectral data, paths and witnesses](checks/geocross-coverage.md). [Signs, routing and the packed diagonal calculation](checks/dicross-coverage.md). [The two rank tests](checks/ifcross-coverage.md). |
| §12 and Schanuel §4 | [The adelic comparison in both papers](checks/adcross-audit.md). This reading distinguishes the geometric price from the local prices chosen for a demand. |
| §§13–17 | [Finite reads, pressure and probes](checks/pressure-audit.md). [Sector and coefficient comparisons](checks/pcross-coverage.md). [Place choices and the strength of naming a pressure](checks/final-cross-pressure.md). The last note contains a separate argument encoding the range of an injection and an example concerning change of scale. |
| §§18–20 | [Virtual spectra and normalized charges](checks/virtual-coverage.md). [From a failed local certificate to the upper estimate](checks/axcross-audit.md). |
| §§21–27 | [Reflection and filtered digits](checks/geodigit-coverage.md). [The common tensor, multiplicity and replication](checks/mcross-coverage.md). [Growth, prices and the final comparison](checks/endcross-audit.md). The characteristic-dependent use of the ordered product is also examined in the [interface note](checks/jfinal-interface.md). |

## Primitive Recursive Schanuel

| Sections | Mathematical working notes |
| --- | --- |
| §§1–10, 23–25 | [Dependence of the choices and the order of the argument](checks/lcross-structure.md). The common number field input is examined in the [adelic note](checks/adcross-audit.md). |
| §§11–18, 27 | [Moving disks, energy, first variation, bands and gauges](checks/rfinal-surface.md). The calculation studies the effect of changing precision on the same requested objects. |
| §§19–24, 26–27 | [Words, charts, packets and joint grades](checks/kfinal-grades.md). The relevant counts are different for distinct requests and repeated copies. |
| §§2, 25–27 | [Selection, arithmetic induction, the exact grid and two trace forms](checks/qfinal-numerical.md). [Fixed dimension, height and the exceptional pairs](checks/lfinal-height.md). |

## Reading earlier calculations

The [file index](NOTES.md) includes earlier arguments, proposed replacements and alternatives, including files with no separate prose report. In particular the files beginning with **basecross** examine the logical reductions and several versions of the two analytic cutoffs. The **geoend** files treat the high-position calculation. The **hcross**, **rcross**, **qfinal** and **rfinal** files develop the surface estimates and the comparison at fixed dimension.

The [level-four calculation](checks/lfinal-level3.tex) and the subsequent [level-three calculation](checks/lfinal-level2.tex) are proposals to lower the iteration bound in Schanuel §26. They must be read in that order. The [corresponding tail calculation](checks/lfinal-tail.tex) is also exploratory. No conclusion of either paper relies on those improvements. The earlier [growth calculation](checks/sc-growth-3.tex) and [named-constant draft](checks/sc-named.tex) retain their original status. For the argument now in the paper use [§26](schanuel-isigma1.tex#L19655) and [§27](schanuel-isigma1.tex#L20275).

## Provenance and limits

The files in [checks/](checks/) are the surviving mathematical drafts and reviews at this checkpoint, with their filenames and text preserved. The standalone manuscripts include the edited contributions of the authors of the individual sections. Their 33 and 31 components can be located using the [source concordance](SOURCES.md). It gives the coordinates in this edition even where a note used a local filename. The [source register](PROJECT.md) identifies the earlier PA texts cited in these notes.

Earlier line ranges, file hashes and instructions for inserting a passage refer to the copies used for that reading. Successive proposals can overlap. Some have been integrated with changes, and others are superseded. Applying them all to the current source would corrupt the argument. Intermediate copies of every chapter at every historical hash and every transient calculation have not been retained. No missing text has been reconstructed. There are no redactions within the included working files. Conversations, personal information, local setup and build products are outside this mathematical archive. The [computational record](COMPUTATIONS.md) distinguishes the programs that can be replayed here from observations reported only in earlier notes.
