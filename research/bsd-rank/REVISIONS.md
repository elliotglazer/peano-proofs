# Research notes for the BSD rank comparison

This edition contains 570 mathematical working documents. The 30 numbered directories contribute 532 documents, and `working/` contributes 38 synthesis notes. The original relative paths are preserved under `research/bsd-rank/`. Some notes record failed arguments, provisional hypotheses or objections to earlier versions. Conclusions about an earlier draft apply to that draft.

## Selection and provenance

The original census contained 655 entries. This edition includes the 440 general rank entries, 102 with mixed arithmetic scope and 28 on weaker induction. The 85 separate family investigations are outside its scope. The arithmetic labels describe the work under discussion. They make no claim that the entire comparison has been reduced to restricted induction.

The selection consists of 471 named notes, 38 synthesis notes, 26 mathematical audits, 22 supplements and 13 proposed corrections. It includes arguments in audit form when they supply mathematical reasoning of their own. Separate release reviews, executable files, standalone logs and third-party texts are excluded. The documents come from existing written originals. No missing draft has been reconstructed.

The source census has SHA-256 `0feac3c92d16c78742d1b8eb039b40c5dfb3bc7926eeec19c5afbc83bbefde20`. Every selected original matched the digest recorded there before preparation of this edition. The two digest columns in [SHA256.tsv](SHA256.tsv) identify the text here and its original, respectively. Both use UTF-8 with line endings normalized to LF. Any existing byte-order mark and final newline status are preserved. Digests inside the notes continue to identify the earlier objects the notes examined.

## Editorial changes

| Disposition | Documents | Treatment |
| --- | ---: | --- |
| `unchanged` | 324 | The normalized text is identical. |
| `references` | 231 | Only citations, links or path descriptions changed. |
| `context` | 10 | Command lines or local execution details were removed or shortened. Mathematical methods, test parameters and conclusions remain. Some references also changed. |
| `cut` | 5 | One embedded program or program and replay block was replaced by a single editorial notice. The surrounding text was adjusted where it introduced the omitted block. |

The table below gives inclusive original line numbers. After a cut, subtract the indicated offset from later original line numbers. All other edits preserve line counts.

| Original path | Omitted lines | Offset | Material retained |
| --- | --- | ---: | --- |
| [teams/06/notes.md](teams/06/notes.md) | 210–364 | 154 | Angular windows, propagation and the scope of the residue-field tests |
| [teams/17/calibration-notes.md](teams/17/calibration-notes.md) | 65–248 | 183 | The discarded interpolation choice and subsequent fixed-center calculation resume at line 67 |
| [teams/17/notes.md](teams/17/notes.md) | 83–205 | 122 | Frobenius motion, digit quotients and the distinction between exact and floating-point tests |
| [teams/17/realization-notes.md](teams/17/realization-notes.md) | 83–283 | 200 | Common restrictions, probe calculations and the finite-field test hypotheses |
| [teams/18/realization-notes.md](teams/18/realization-notes.md) | 31–375 | 344 | Mixed masks, column-dependent corrections and the failed split evaluation resume at line 33 |

The line fields in [SHA256.tsv](SHA256.tsv) refer to the original. The omitted ranges and the remaining edited lines are disjoint. The context, history and source-link columns identify subsets of the edits. A dash means no such lines. The table preserves original and edited line counts for each document.

## Using the citations

Links between included notes retain their relative locations. Links to the 28 planned manuscripts and their PDFs use the corresponding filenames in `releases/bsd-rank-v1.0.0/`. A link to the edition is a reading aid. The original page or line reference may describe an earlier revision. Check the cited label, version or digest before applying an old correction to the published text.

For a missing target, a literal locator such as `teams/11/price-extraction-proof.tex` identifies the cited object in the original manuscript directory. A local archive reference now gives its title and version where available. Outside source texts retain their titles or filenames and numbered references. Public mathematical bibliography links remain. A quoted filename does not imply inclusion in this collection.

The five cuts remove 1,008 lines and insert five notices. Of the other 45,830 original lines, 44,859 are unchanged and 971 contain editorial changes. A text comparison found no change to the mathematical expressions identified by the inline and display delimiters outside those cuts. This checks preservation of the notes. It does not verify the mathematics or establish that every older locator still points to the same passage.

## Final Markdown typography

The counts and expression comparison above refer to the first screening. In ten of those files the final edition adds one space between a closing square bracket and an opening parenthesis to prevent mathematical notation from becoming a spurious hyperlink. The [line and digest table](inventory/spacing.tsv) records each such insertion, with the digest before and after it. This changes no symbol or line number. The first hash column of the main register is for the distributed edition.
