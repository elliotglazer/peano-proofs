# Reproducing R31

[Article and scope](../pl4.md) · [Edition files](../pl4-files.json) · [Full record](../evidence/v1.27.0.json) · [Previous edition](../height-articles/reproduction.md)

Use the root of a clean [v1.27.0 tree](../public/revisions.md#edition-v1-27-0), Python 3.11 or later with assertions enabled and the standard library.

~~~sh
python3 -B -X utf8 scripts/protocol_a.py --hashes
python3 -B -X utf8 scripts/protocol_a.py
~~~

The first command checks the recorded files. The second also runs all 171 commands and compares their exit statuses and normalized outputs. Neither requires network or Git access. The [driver](../../scripts/protocol_a.py) uses a fixed list. The [previous-edition checker](../../scripts/check_previous_height.py) restores the [12 original files](previous) in an isolated copy, checks all 1,429 R30 input digests and reruns its coverage and three-article commands at that version. The other earlier commands are included in the current list. The [coverage check](../../scripts/check_coverage.py) compares 70 articles, 2,534 pages and 446 research documents with the registers, retaining two working notes separately. The coverage total uses the page counts in the article register. The number of pages in the new PDF was measured separately below.

## Article and handoff

~~~sh
python3 -B -X utf8 research/pl4/combine.py --verify releases/v1.27.0/pl4.tex
python3 -B -X utf8 scripts/check_pl4.py
~~~

[The assembler](../../research/pl4/combine.py) reads the ordered sources, checks labels, references, bibliography and absence of draft markers, and compares its bytes to the standalone file. The [article checker](../../scripts/check_pl4.py) independently verifies the order, builds the article from its 35 parts and compares both TeX and PDF digests. It checks three earlier [integration snapshots](../../research/pl4/assemble/README.md), the review inventories, local links and numerical line references. It also compares all 70 module ranges from A6 and A7, the 18 [logic review references](../../research/pl4/review/logic/sources.tsv) and the [three final replacements](../../research/pl4/assemble/closing.md). A separate pass checked prose anchors on the changed Markdown. Controls reject malformed paths, omissions, altered content, a different executable in the replay list and mismatched digests.

The [manifest](../pl4-files.json) includes the article, the research directory, the two new checkers, the R30 evidence, this directory and the [author check](../pl4.md). The Protocol A record covers the manifest and the other registers as well. [The concordance](digests.json) gives the locations and citations for each SHA-256 mentioned in the project's Markdown, bibliography sources and `.sha256` records. Earlier drafts retain the bytes on which the comments were made. Use the [history](../../research/pl4/checks/check_history.tsv) to find the version of a module at a given assembly.

## Diagnostics

The article command also runs the [14 listed checks](../../research/pl4/checks/replay.tsv) and eight further checks below, with arguments fixed by the program. For an individual check use `python3 -I -B` followed by the path relative to [research/pl4](../../research/pl4), working there. Pass `assemble/certificate.py` as the last argument for the independent predicate check. The listed program and output digests are in [the replay inventory](../../research/pl4/checks/replay-manifest.txt). Expected output files are compared including line endings normalized to LF. No test samples a nonstandard model or exhausts arbitrary arities, lengths or jet orders.

| Checks | Specification and scope |
|---|---|
| P4-T01–03 | [Geometry](../../research/pl4/checks/geometry-tests.md), [page](../../research/pl4/checks/page-tests.md) and [tracks](../../research/pl4/checks/page-tests.md) cover the slopes, polygon circuits, low-dimensional moves, free pairs, signed paths, closures and matching tests. |
| P4-T04 | [Version checks](../../research/pl4/checks/sources.md) verify the local source table and labels with negative controls. See below for reading the upstream files. |
| P4-T05–06 | [Jets](../../research/pl4/checks/jet-tests.md) include the rank loss from premature matching and tests of the Lie span and simultaneous boundary maps. [History](../../research/pl4/checks/history-tests.md) reconstructs all numbered assemblies from the preserved source modules. |
| P4-T07–08 | [Product chains](../../research/pl4/checks/transfer-tests.md) test the interleaving, retraction and homotopies. [Marked turns](../../research/pl4/checks/page-tests.md) reject an earlier clipped turn that need not reach a prescribed half-turn at every radius. |
| P4-C01–06 | [Local operation tests](../../research/pl4/checks/cloud-tests.md) cover differential signs, signed dots, the invariant form calculation, flags, branching substitutions and the right module comparison. In particular the negative tests include an incorrect unit reduction for the group of order three. |
| `assemble/certificate.py` | [Input format and controls](../../research/pl4/assemble/certificate.md) exercise both witness predicates on standard spheres, including matrix changes, path reductions, all link traces and malformed inputs. |
| `review/energy/check_predicates.py` | [P4E-55–57](../../research/pl4/review/energy/predicates.md) compare the definitions with facet and insertion tests in small cases. In both dimensions the 364 legal moves found among 32,922 proposals all reverse. Reversing vertex order also tests orientation of integral basis changes. |
| `assemble/stellar.py` | [ARL4-L8](../../research/pl4/review/arrays/stellar.md) tests edge subdivisions and relative cone collapses with outside faces and both choices of a punctured daughter facet. Both files are checked against the embedded originals. |
| `assemble/annular.py` | [IC01](../../research/pl4/assemble/review-c.md) uses alternative middles through nine arcs and incidence tests on shorter words. A four-cycle of dot sums defeats an unrestricted neighbor test. |
| `assemble/tubes.py` | [IT01–02](../../research/pl4/assemble/tubes.md) check the signed boundary on nested connected sets of edges and the obstruction from a missing inversion sign. |
| `review/price/check_positive.py` | [PR-V01–09](../../research/pl4/review/price/positive.md) check the geometric markings. A wrong assignment of legs can pass every matrix return but change the number of circuits. |
| `review/price/check_page_order.py` | [PR-J11](../../research/pl4/review/price/page.md) tests meridian order, deck displacement and separation of slopes for the two bank matchings. |
| `review/price/check_laurent.py` | [Laurent and crossing tests](../../research/pl4/review/price/examples.md) include a pole surviving the weaker ordinary tests and failures of the unsigned crossing rule. |

The only evidence used for the general mathematical assertions is the argument in the paper and its [derivation and findings register](../../research/pl4/VERIFICATION.md). In particular, the small standard spheres accepted by both tests are controls. The program does not expand the complex asserted in Theorem 1.1.

## Pinned sources

The [method file inventory](../../research/pl4/source-map.tsv) has 57 entries and 35 specified line ranges. The [geometry check](../../research/pl4/review/energy/lean.md) identifies 19 Lean files, partly overlapping. The [transfer review](../../research/pl4/review/transfer/05-comparison.md) adds [six files](../../research/pl4/review/transfer/source-lean.sha256). The [combined index](sources.json) also covers GitHub references in the project's Markdown and bibliographies, including drafts. It records 86 GitHub objects, 46 distinct links and 29 links with line ranges. A whole-file digest uses the raw bytes. For lines use Python `splitlines()` on the raw bytes, select the one-based inclusive interval, join with LF and append one final LF.

To repeat the comparisons with external files on disk, supply local copies at [OpenAI math](https://github.com/openai/math/tree/d8a83e95f2784780115951f4e26343f0de305676), [Alpöge, Anonymous and Claude](https://github.com/AndrewVSutherland/alpoge-anon-claude/tree/91ea0fd91b5fa65ae27c3b5a743ea0b3a856fb14) and [Protocol A](https://github.com/elliotglazer/protocols/blob/ed51f74964c5fcddeb6ce0c517c1c1c4937b332a/Protocol_A.md). The [earlier arithmetic source](../../releases/v1.24.0/erh.tex) is supplied in this edition.

~~~sh
python3 -B -X utf8 scripts/check_pl4.py \
  --math /path/to/math --alpoge /path/to/alpoge-anon-claude \
  --protocol /path/to/Protocol_A.md
~~~

With all flags the comparison used 80 files, all 35 locations in the method table and all 29 linked ranges. The default run tests the records, release files and range bounds without requiring external texts. Both runs reject moving revisions, unsafe paths and invalid ranges. For a directory the optional comparison verifies its presence and the format of the recorded ID. To compare its actual Git identity use `git rev-parse REV:PATH`, or `git rev-parse REV^{tree}` for a root. The author check used Git objects at the specified revisions. Neither the checker nor the article relies on executing another repository's programs. The published papers BHPW and ETW are method references. Their addresses and hashes in the index identify the consulted copies, which are not redistributed or fetched by the program.

## Typesetting

Copy [the standalone source](../../releases/v1.27.0/pl4.tex) into an empty directory under its existing basename. The build used Tectonic 0.17.0 with its cached default v33 bundle `6ffe055852f8faf66c0acbe1a7fb27f87b869a90bad1204f3bf4d9683f597c7c`. Omit `-C` to allow uncached bundle downloads.

~~~sh
SOURCE_DATE_EPOCH=1797487515 tectonic -C --keep-intermediates --keep-logs pl4.tex
~~~

The [early build log](../../research/pl4/drafts/g0/check.log) records a failed attempt using `fontenc.sty`. The final source uses the supported font setup. At the recorded timestamp the two final builds gave 221 pages. The PDF bytes matched. I compared each rendered page pixel for pixel in RGB with pypdfium2 5.13.0 at scale 1.5 and Pillow 13.0.0 using Python 3.12.14. The two sets of images were identical. The minimum nonwhite margins in pixels were 127 left, 59 top, 126 right and 66 bottom. I checked page counts and searched for unresolved references in extracted text using PDFium and pypdf 6.21.4, then checked both logs for missing glyphs, references and overfull boxes. The numbers below identify the bytes used in this edition. Platform differences may affect other renderings.

| Artifact | SHA-256 |
|---|---|
| Standalone TeX | `8ea1aec35f21a73e214ed06104b75e5b31fed1ce29c278d88ca12a0ad6cd63e0` |
| Released PDF | `d2739618e124c3753101ac45b14ae8464bd3bfa9240680e36f5ae04911008bdc` |
| Concatenated RGB bytes | `eaaa02a822b3afc87a5111788df5df00544dfa6cf969a2b77f8b034a3fc53e02` |


For an optional comparison of the print, install the three rendering and PDF packages at the versions above. Starting at the release root, run the following command. Omit the final option to inspect just the released copy.

~~~sh
python3 -I -B verification/pl4/print_check.py \
  releases/v1.27.0/pl4.pdf releases/v1.27.0/pl4.tex \
  --compare /path/to/rebuilt/pl4.pdf
~~~

Add `--aux /path/to/rebuilt/pl4.aux --index verification/pl4/locations.tsv` to verify [the label table](locations.tsv) as well. With `--aux` alone the program prints the table and exits after checking the label destinations. A rebuild retaining the intermediates supplied the auxiliary file. It reproduced the same PDF. Page numbers and line numbers are one-based. A paragraph target can use the number of its enclosing subsection, with a separate PDF destination. The standard-library article checker verifies all the line locations and the table digest without using TeX or opening the PDF.

[This check](print_check.py) reads the internal destinations, actions and six distinct external URLs without following them. It also checks text availability and renders each page in order. The RGB digest uses raw bytes of every image in page order, without separators. The first PDF comparison, on [A7](../../research/pl4/drafts/a7/pl4.tex) with its front replaced by [g25](../../research/pl4/drafts/g25/front.tex) at epoch 1797487420, found eight missing targets for clicks to Lemma 5.2 and four to Lemma 29.2. Both began with numbered lists. [The two introductory lines](../../research/pl4/drafts/g26) restore those destinations. The comparison then found 680 destinations and all 1,171 internal links resolved. An initial text extraction with pypdf warned of partial Type 1 encoding support without fontTools. The optional program uses PDFium for text and pixels, and pypdf for the internal reference structure. These print tests do not affect the arithmetic argument.
