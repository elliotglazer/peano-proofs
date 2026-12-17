# Evidence for the density manuscript

R43 · [Claim register](../density.md) · [Findings](../../research/polynomial-density-hales-jewett/unified/FINDINGS.md) · [Research](../../research/polynomial-density-hales-jewett/unified/RESEARCH.md) · [Source](../../releases/v1.39.0/density.tex) · [PDF](../../releases/v1.39.0/density.pdf) · [Public manifest](../public/evidence.json)

## Public edition

The [public check](../../scripts/check_density.py) reproduces the eight working versions and the release from the distributed inputs. Compare [the source digests reviewed](original-drafts.tsv) with [the reading copies](drafts.tsv), and the [earlier print row](print/original-build.tsv) with [the public PDF](print/build.tsv). The only changes in the generated mathematical texts are link destinations. The [public driver](../../scripts/protocol_a.py) and [replay instructions](../public/replay.md) describe the checks for this checkout. The typesetting procedure below applies to the current text.

## Original R43 computation

The next three sections document the earlier checks at their original files. Use the public driver above for this checkout.

In a clean v1.39.0 checkout with LF line endings use CPython 3.11 or later and enable assertions. The ordinary replay uses the standard library. The separately described typesetting check needs additional tools.

~~~sh
python -E -B -X utf8 scripts/protocol_a.py --hashes
python -E -B -X utf8 scripts/protocol_a.py
~~~

The [driver](../../scripts/protocol_a.py) compares every input with the recorded SHA-256 digest. The record itself is pinned by the release. It gives the command lines, runtime version, exit codes, normalized outputs and output digests. Only a fixed program list supplies commands. A historical manifest is data. Run the following checks individually to locate discrepancies.

| ID | Program and purpose | Controls and interpretation |
| --- | --- | --- |
| D43-K1 | [Coverage](../../scripts/check_coverage.py) compares 85 current papers and two earlier editions, 4,272 pages together, and 1,394 research entries. | It checks paths, pairing, the applications and changes to the release set. The page counts are supplied by the print records. |
| D43-K2 | [Assembly](../../scripts/check_density.py) compares the 41 earlier bound files, reconstructs the last binary draft and all nine states of the integrated article, and checks the [90 ranges](../../research/polynomial-density-hales-jewett/unified/ranges.tsv), [references](crosswalk.tsv), [versions](drafts.tsv) and reading links. | Altered text, a wrong label line, an incomplete list of annotations, a path escaping the repository, line zero and an absent heading are rejected. A correct reference supplies a location. Its mathematical use is checked in [the ledger](../density.md). |
| D43-K3 | [Finite tests](../../scripts/check_density_tests.py) run the original [cutoff, trace and count diagnostics](../../research/polynomial-density-hales-jewett/finite-uniform/checks/README.md) and the additional calculations below. | All arithmetic is integer or rational. The tests use small data. The proof uses no computed witness to a Ramsey problem. |
| D43-K4 | [Historical comparison](../../scripts/check_density_history.py) restores the previous inputs in a new temporary directory and compares 16 affected outputs, including the recurrence and sharp counting checks. | The earlier files, command names, arguments, exits and outputs are checked against the [v1.35.0 record](../evidence/v1.35.0.json). The remaining outputs can be rerun with the full command below. |

## What the diagnostics test

* Recompute the three subtotals $240$, $464$ and $368$, the reserve of 32 and the total allowance of 512. One more allocation of 32 beyond the maximum with reserve would give 528. The grouping into simultaneous operations and the restarts require [the proof](../density.md), independently of these sums.
* Decode prefixes of balanced trees from lengths 1 through 33. Reject 561 altered instructions and 33 longer records. Check the closed-term and sharing margins. This tests uniqueness of the specified rows. The proof of the trace implications is separate.
* Check 30,004 ordered multiplicities and 4,734 sums in the stationary calculation. Include failures from using orbit counts for ordered multiplicities, cyclic wrap, and taking too high a density threshold for good words.
* Check 786 binary lifts. Reject a change on just one orientation, a reversed filling and an empty change. Summing over all 65,792 families in the two two-site models gives 16,416 simultaneous completions. There are 15,732 counterexamples to using separate exteriors. Test all 512 indicated matrix prescriptions, coincidences between triple entries and the exact second moment.

## Old inputs and the separately issued paper

The [ordered square](../../research/polynomial-density-hales-jewett/join/drafts/02/ordered-squares.tex), [four fillings](../../research/polynomial-density-hales-jewett/four/drafts/06/four-fillings.tex), [quadratic](../../research/polynomial-density-hales-jewett/letters-root/drafts/03/quadratic.tex) and [higher-degree](../../research/polynomial-density-hales-jewett/higher-root/drafts/08/polynomial.tex) research directories already contain the exact old sources and PDFs. The [earlier recurrence text](previous/releases/v1.0.0/sz.tex.txt) and its [compressed PDF](previous/releases/v1.0.0/sz.pdf.gz) retain the fifth pair for reconstruction. There is no second copy of those five papers in the current article list.

The [prior tree files](previous/tree) supply the 12 replaced editorial or program files and 27 documents whose only change was to pin the earlier article links. The reconstruction checks that restriction and compares 6,992 historical inputs. To compare all 192 earlier outputs, or to recreate just the files in a new directory, use respectively

~~~sh
python -E -B -X utf8 scripts/check_density_history.py --all
python -E -B -X utf8 scripts/check_density_history.py --restore ../peano-v135-recovered
~~~

On Windows the [line-ending adapter](../../scripts/legacy_lf.py) gives the selected older checks their recorded LF and path conventions while running them in the temporary directory. No old checks or evidence are rewritten in place. The current command for checking hashes alone is `python -E -B -X utf8 scripts/check_density_history.py --hashes`.

The [binary paper](../../research/polynomial-density-hales-jewett/finite-uniform/regressive.tex) preserves the text issued under [binary-square-bound-20261217](../public/revisions.md#entry-3911550bed7de). The [four original files](bound) restore the earlier references or invocation for the project, guide, ledger and check guide. The original text is FU04. Its 18 labels are indexed separately. The issue concerned the proof counted and the inherited links, so the 26-page article itself is retained as a research input. The current proof in §§86–90 has the changes in [D43-F5–8](../../research/polynomial-density-hales-jewett/unified/FINDINGS.md). The separate [abc handoff](../../research/abc-three/followup) and its two earlier output comparisons concern a different problem.

## Typesetting

The [typesetting program](../../scripts/print_density.py) places the single source in a fresh directory, compares named destinations and annotations and renders every page of both copies. It uses Tectonic 0.17.0+20260731, Python 3.12.14, pypdf 6.21.4, pypdfium2 5.13.0 with PDFium 153.0.7999.0, and Pillow 13.0.0. Supply `--font-dir` with the Latin Modern OpenType directory if needed. With the TeX bundle cached one may add `--offline`. Choose a destination outside the checkout.

~~~sh
python -B -X utf8 scripts/print_density.py ../density-print --gallery
~~~

The [build row](print/build.tsv) gives the input and output digests and the digest of the concatenated RGB images. The isolated build agreed on every one of the [561 page images](print/pages.tsv) at 108 dpi. The minimum margins in pixels were 116, 80, 115 and 66, in left, top, right and bottom order. There are [1,021 labels](print/labels.tsv), [3,403 internal links](print/jumps.tsv) and [three web destinations](print/urls.tsv). A different renderer or font version may change these digests. The test of equality is between both PDFs in one run. None of these operations verifies an inference of the proof.
