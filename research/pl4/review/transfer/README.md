# Review of the two-class argument for the punctured four-sphere

17 December 2026 UTC. These are original mathematical notes for the author-side review under Protocol A. They start with [assembly A3](source-a3.sha256), SHA-256 `c4d408c1df103b1f10c9ede0b6a9c96302c7f6f8d3dcfb59eb293a1ebd4eb0c1`, and record [the intervening changes](source-changes.sha256) and [the A6 recheck](source-a6.sha256), SHA-256 `b3cb9215c4a5cc6e0e8cd48fbb8407648ac9d73dbb9beef8661506174b1d9748` for the A6 manuscript. The earlier [review of diagrams and gluing](../covers/README.md) is a separate record.

**Outcome in scope.** I found no unresolved objection in these revisions to the transfer of the two classes, assuming the specified input lemmas of the manuscript. The key direction is from punctured words to the final tested vector space. Filling by a ball need only *send* those words to the closed ones. The localizations and projections need only send them to the two images computed by the scalar test. The reverse arrow for the zero-width inclusion has a proof of equivalence. The independent scalar calculation requires injections on the selected vectors and supplies them by two nonnegative relative bars. See [TR-20](04-restoration.md) for the table of maps.

## Guide to findings

| IDs | Mathematical questions and outcomes |
|---|---|
| [TR-01 through TR-04](01-fractions.md) | Which joint denominators are required, which preserve the prescribed assignment, how support is passed through an unbounded bar, and why the width equivalence may be inverted. TR-01 records the ambiguity about individual fractions and the clarification in `g17/charge.tex`. |
| [TR-05 through TR-09](02-charges.md) | Displacement of lifts, ordering and descent of the two roots, translated charges, repeated parameters, the transverse-axis test and orthogonality in both directions. The projection on slots precedes the projection on matches. |
| [TR-10 through TR-14](03-cable-polygon.md) | Signs in the cyclic trace, the cable cofiber, regular unit, matched scalar ring and its injection. TR-13 records the distinction between eleven individual match rings and the joint fractions on coefficients, now explicit in `g20/polygon.tex`. |
| [TR-15 through TR-22](04-restoration.md) | Paths through the omitted seam, normalization of the positive sign, bar estimates, the puncture and variable-length constructions. TR-17 records why the order of the angle loop matters and checks both repairs in `g20/sew.tex`. TR-22 checks the specified lifted retracts and the front matter of A5. |
| [TR-23](05-comparison.md) | Checks against named passages in the cited OpenAI/math preprint and Lean sources, including changes of scope, matching assignments and the extra puncture comparison. |
| [TR-24](06-a6.md) | A6 includes the explicit extension to lifted perfect objects, clearance of red corrections and the uniform upper bound on a fixed summand. I checked the affected applications as well as the three changed passages. |

## Version keys

The letter followed by a line number in TR-01 through TR-22 refers to the A3 module, counted from its own first line. Revised passages use their own snapshot names and line numbers. The following table gives inclusive line numbers in the assembled manuscripts for cross-reference.

| Key | A3 snapshot | A3 lines | A6 snapshot | A6 lines |
|---|---|---:|---|---:|
| W | `cloud/02-cloud-width.tex` | 10421–11060 | same | 10880–11519 |
| C | `g9/charge.tex` | 16717–17659 | `g22/charge.tex` | 17191–18159 |
| B | `g4/cable.tex` | 17662–17948 | same | 18162–18448 |
| P | `g8/polygon.tex` | 19058–19342 | `g20/polygon.tex` | 19563–19852 |
| S | `g13/sew.tex` | 19345–19922 | `g20/sew.tex` | 19855–20460 |

The A3, changes and A6 lists use paths relative to the numbered drafts. The assemblies' `check_history.tsv` tables give module and assembly SHA-256, range and snapshot. I checked these for all 35 ranges in each of A3 through A6, comparing bytes after trimming final whitespace. The [preprint](source-exotic.sha256) and [Lean](source-lean.sha256) lists use the roots linked in TR-23. Hash checks identify the texts and their order. None of the mathematical arguments depends on a numerical search or executable result.

## Extent of the review

The four main source modules are C, B, P and S. I examined the preceding width reduction, the connected cuts, and relevant uses of the planar, collar, angle, sweep, bar and jet constructions. The notes identify the local results used at each application. Standing inputs include the manuscript's arithmetic coding, PL cap and cutting operations, bare and planar calculations, regular-fiber retractions, relative resolution, handle estimates and the page theorem `pg:bound`. For that theorem I checked the statement, the application with the ordinary algebra, and indicated uses of lifts and upper bounds. This review does not rederive the full page theorem, audit all earlier input lemmas, verify all topological certificates, or establish the final arithmetic theorem independently. No external theorem is added by these checks. These notes are a sectional review of working drafts and carry no release designation.

