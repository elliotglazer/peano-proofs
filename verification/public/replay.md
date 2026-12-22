# Reproduction of the public edition

[Edition and review scope](README.md) · [Evidence](evidence.json) · [Original checks](../computations.md) · [Open questions and omissions](gaps.md)

Use a clean checkout of `public-v1.49.0`, with the distributed file bytes, CPython 3.11 or later, and assertions enabled. Run the commands from the root of the collection. The default replay uses the Python standard library. It can take a considerable time, especially for the harmonic certificates. The script names the check in progress. To see the mathematical groups individually, use the separate commands below.

~~~sh
python -E -B -X utf8 scripts/protocol_a.py --hashes
python -E -B -X utf8 scripts/protocol_a.py --quick
python -E -B -X utf8 scripts/protocol_a.py
~~~

The first command checks file names, SHA-256 values, command records and output digests. It treats the evidence file itself as the reference. The Git tag fixes that file. The second adds the first eighteen checks in the table. The third includes all nineteen and checks the inventory again at the end. The driver ignores Git administration and Python bytecode cache directories. Build products and unrelated files should be kept outside the checkout. Each program runs from a fixed list of arguments. No command is taken from a historical record.

| Program | What is checked |
| --- | --- |
| [check_coverage.py](../../scripts/check_coverage.py) | All 145 pairs, scope rows, note register, reading copies, digests of distributed PDFs, local Markdown references and recorded PDF destinations. Negative cases include bad locations and incomplete tables. The program uses the recorded PDF annotation and rendering tables. |
| [Elliptic curves](../../research/bsd-rank/check.py) | All 28 papers, their research and review records, labels, volume references and [exact computations](../../research/bsd-rank/computations/LEDGER.md), including three negative tests. |
| [Five colours for at most 467 unit pairs](../../research/hn-468/replay.py) | Source and table checks, degree recurrence and earlier distance estimate. Recompute the [angular bounds](../../research/hn-468/CHECKS.md) separately with `python -E -B -X utf8 research/hn-468/replay.py --angles` and NumPy 2.3.5. |
| [At least 87 vertices](../../research/hn-87/replay.py) | Joint source, rational three-point inequality on closed domains and [crossing comparison](../../research/hn-87/CHECKS.md). |
| [Five colours for at most 465 unit pairs](../../research/hn-86/replay.py) | All 112,901 placements, 21,600 angular intervals, 64,800 endpoint entries, 707 maxima, 41,011 local inequalities and 176 degree calculations. [Exact replay and independent implementations](../../research/hn-86/CHECKS.md). |
| [Planar construction and unit pairs](../../research/hn-459/replay.py) | Weighted rotations, the angular and distance estimates, 307 geometric cases, the order-85 test and an exact 961-vertex prefix. [Instructions](../../research/hn-459/CHECKS.md). |
| [Lower bound for six colours, version 1.46](../../research/hn-85/replay.py) | Two area estimates, 307 geometric cases, triangle and pair inequalities, coefficient transcription and three altered records. [Instructions](../../research/hn-85/README.md). |
| [Six colours, version 1.44](../../research/hn-bounds/replay.py) | The scalar and angular estimates, the lower-bound enumeration and negative tests. See the [reproduction instructions](../../research/hn-bounds/VERIFICATION.md). |
| [check_transfer.py](../../scripts/check_transfer.py) | The ten papers of public edition 1.41, 60 earlier readings, 4,210 inventory entries, eleven output comparisons and the classification manuscript assembly. See [the detailed instructions](transfer/checks.md). |
| [Part VI](../../research/cfsg-abelian/check.py) | Release inventories, chapter expansion, 112 statement locations, closing readings, preserved calculation outputs and the altered-output control. For numerical and image reproduction see below. |
| [Uniform abc](../../research/abc-isigma1/check.py) | Input and release digests, exact rational margins, nine altered numerical inputs, two TeX revisions and a rejected change to a stored revision. |
| [check_history.py](../../scripts/check_history.py) | 494 archive entries, byte ranges, paths, contents and aliases. Use `--show N060` for a single text. |
| [check_density_history.py](../../scripts/check_density_history.py) | Integrity of 4,477 earlier command outputs in 43 records, including the 192 results before consolidation. Earlier inventories concern different input files. The historical commands are not executed. The [stored-output check](../../scripts/check_saved_math.py) also compares every public calculation with its expected digest. |
| [check_density.py](../../scripts/check_density.py) | Assembly of eight drafts and the combined paper, ordered-source passages and link records. See [the R43 comparison](../r43/README.md) for the original and public digests. |
| [check_density_tests.py](../../scripts/check_density_tests.py) | Binary count and prefix tests, including rejection of 561 altered rows and 33 extra-long records. The arithmetic margins for the interpretation in §88 are checked separately from its proof. |
| [check_supplements.py](../../scripts/check_supplements.py) | Three-exponential abc examples, ten historical PG156 paper hashes and the final prime-gap arithmetic **given the stored enclosures**. The program makes no network request and launches no external verifier. |
| [HN-44 article check](../../research/hn-exponential/check.py) | Paper and handoff digests, reconstruction of the first and current TeX, two exact calculations of the twenty rows of Table 1, negative controls and the generator. |
| [HN-44 review replay](../../research/hn-exponential/review/replay.py) | Seven supplementary arithmetic calculations. [The eight reviews](../../research/hn-exponential/review/README.md) distinguish the original and revised manuscripts. |
| [math_replay.py](../../scripts/math_replay.py) | The 175 groups below, including the unit-distance calculations and the checks of the induction arguments. The command output lists the groups. All [432 detailed results](calculations.json) are included. |

The [result file](calculations.json) is keyed by the identifiers in `python -E -B -X utf8 scripts/math_replay.py --list`. The `comparison` values identify the outputs printed with `--show`. A group can have several such outputs. The table stores the precise string used for each comparison, after the normalization described below. For example, the two estimates of the three-dimensional spectral integral can be inspected in `R32-DIMENSION`. The test checks all 432 digests before running the longer calculations.

The [abc rendering check](../../research/abc-isigma1/CHECKS.md) is separate. Run `python -E -B -X utf8 research/abc-isigma1/check.py --pdf` with the listed renderer versions.

The Part VI numerical and rendering checks are separate from the standard-library commands. [Dependencies and intermediate outputs](../../research/cfsg-abelian/COMPUTATIONS.md) include the exact environment, nine mathematical runs, row five of the coset enumeration and the additional polynomial tests.

~~~sh
python -E -B -X utf8 research/cfsg-abelian/check.py --full --pdf
~~~

The [earlier scripts](previous) are retained as readings for their own editions. Several commands embedded in research notes refer to paths and hashes in force when those notes were written. Use the commands on this page for the current distribution. As in the manuscripts, informal verification assumes that the interpreter, operating system and arithmetic libraries behave as specified.

Two historical PDF tests illustrate the difference. The [odd-value archive test](../../research/odd-zeta/bounds-growth/checks/archive.py) compares an earlier Schanuel file hash and URI. The [phase-test checker](../../scripts/check_scales.py) tests earlier polynomial and pair-paper addresses. They are preserved as historical programs. Their address comparisons are specific to their original editions. The public checks use [the present destinations](pdf-targets.tsv), the article text table and the mathematical groups below.

## Exponential graph bounds

The [HN-44 instructions](../../research/hn-exponential/README.md#reproduction) give separate article and supplement commands. The full numerical inputs are included. These two checks are additional to the 175 groups in the earlier mathematical suite. To check the R44 PDF separately, run `python -E -B -X utf8 research/hn-exponential/pdf_check.py` with pypdf 6.21.4, pypdfium2 5.13.0 and Pillow 13.0.0. The print test checks all annotations and compares the concatenated RGB images at 108 dpi against the new record. Other rendering libraries can differ. The PDF comparison is optional and separate from the two integer verifiers.

## Additional calculation for prime gaps

[The PG156 record](../../research/prime-gaps-156/COMPUTATIONS.md) describes the calculation, the earlier regeneration of the intervals, its numerical assumptions and the comparison of endpoints. To repeat just the final arithmetic or to compare against the upstream ZIP, use respectively

~~~sh
python -I -B scripts/prime-gaps-156/verify156.py --offline
python -I -B scripts/prime-gaps-156/verify156.py /path/to/prime-gaps-156-verification.zip
~~~

The earlier public-edition comparison used the [original archive](https://jihaoliu.org/papers/prime-gaps-156-verification.zip) with SHA-256 `356e3b1e6a5bc5b8177694fff1e8a786735658d92a7b67b98186470122a3fbcc` as data. The second command matched the [output of 19 programs](../../research/prime-gaps-156/arithmetic-output.txt), SHA-256 `3a78438e913cfec9ee484bb99398da220a440952f3cf2f96882ddda048049f8d`. The [checkout-only calculation](../../research/prime-gaps-156/offline-output.txt) matched SHA-256 `9ac7ac5051e8ca27cf4d4cc4b03a207f8b6b5836f0ef138f1a75cfeb62a37dcd`. Both comparisons use the [saved enclosure evidence](../../research/prime-gaps-156/data/receipt.json). The external interval programs were not run again for this edition. The full mesh of Theorem 15.2 is specified mathematically.

## Printing and file comparisons

The first 279 entries by date of inclusion in the [print table](page-images.tsv) were produced using pypdf 6.21.4, pypdfium2 5.13.0, PDFium 153.0.7999.0 and Pillow 13.0.0 on CPython 3.12.14. The [51 additions](v141-links.tsv) used CPython 3.12.16 and the versions listed in [the transfer checks](transfer/checks.md). For [Part VI](v142-links.tsv) the [per-page digests](../../research/cfsg-abelian/pages.tsv) also accompany the single-file and chapter sources. For a compressed PDF take the raw PDF after decompression. For each page in order, render at the listed dpi divided by 72, convert the bitmap to RGB and append its bytes to a single SHA-256 calculation for the document. The [public target table](pdf-targets.tsv) records the updated URI annotations. [R43](../r43/README.md) gives the optional typesetting command with Tectonic and Latin Modern. That comparison uses a fresh build and all 561 pages. Font and renderer changes can affect the result.

The [editorial comparison](changes.tsv) gives two hashes for inherited files changed during public preparation. Historical file tables have retained earlier digests. The [article comparison](article-texts.tsv) records the SHA-256 of each distributed TeX file after replacing each repository URL by the ASCII string `PUBLIC-REFERENCE`. The exact expression is in `paper_sources` in [the checker](../../scripts/check_coverage.py). The [separate comparison](transfer/articles.tsv) reports changes to labels and bibliographical text in the earlier classification papers. The mask leaves link labels, citations, TeX macros, white space and all other bytes unchanged. New files, reading copies and changed files are all covered by the [public manifest](evidence.json). See the [archive limitations](gaps.md) before attempting to reconstruct an earlier working environment.

## Standalone mathematical replay

From the checkout root use standard-library Python 3.11 or later, assertions enabled and the distributed LF bytes.

~~~sh
python -E -B -X utf8 scripts/math_replay.py --list
python -E -B -X utf8 scripts/math_replay.py --only SZ-PARITY PA-SZ PC-SZ SC-PARITY SC-TEST --show
python -E -B -X utf8 scripts/math_replay.py
~~~

The full plan has **175 groups and 432 output comparisons**. The script checks 160 complete earlier command outputs, the mathematical portions of 14 mixed checks and the integrated density diagnostics. The other 18 earlier rows concern historical editions, manuscript assemblies, change sets or duplicated calculations. No historical manifest, Git checkout, network, TeX system, external prime-gap executable or compiler is needed. Group names ending in ARTICLE or INVENTORY refer only to the listed examples. These checks do not certify general theorems.

Use `--only` to select IDs from `--list`. Use `--show` for full outputs. The fixed command and SHA-256 tables are in the driver. It checks success and complete normalized transcripts. It accounts for host line endings, path separators in the original command transcripts, unittest timing and test-name formatting, and two interpreter version headers. The single exploratory floating search has a fixed tolerance, three corruptions and a separate exact calculation. All other numerical output comparisons are exact.

* **Original programs.** Keep `scripts/` and the mathematical inputs and receipts under `research/` at their published paths. The first 160 entries include the parity certificates, uniformity and precision examples, the 327 HN unit tests, graph and Fourier records, topology, and the separate ERH, abc, height, Artin and Fermat examples. They also include the quadratic and higher-degree Hales–Jewett suites. No historical command line is read at runtime.
* **Additional calculations.** PS-ARTICLE keeps the three Schanuel examples. ER-WORKING runs the zero, Dwork and crossing tests. PL4-ARTICLE and PL-ARTICLE retain 20 and 22 mathematical comparisons. The R32 groups retain the ordered-array packing, abc controls, induction examples, odd-value arithmetic, 27 dimension checks and the Goldbach arithmetic. The packing calls the functions in `verification/r32/window/pilot.py` without its note inventory. Keep the external certificate data, code and licence in `research/hn-dimension/inputs/uyar/`.
* **Goldbach.** The replay compares the compact and expanded hit words bit for bit and checks the printed bounds. For two table readers the SHA-256 literal for an entire TeX edition is changed in a temporary copy to the digest of the exact text preceding its bibliography. Both versions of each Python source and the complete resulting outputs are pinned. Earlier auxiliary comparisons run through the harmonic reader. The ERH premise is outside these arithmetic tests.
* **Density.** The remaining suites retain finite array calculations, omitting historical metadata checks. DENSITY-TESTS compares the cutoff and trace programs, 33 ordered-source positions, the rank subtotals 240, 464 and 368 and six integrated examples. In particular, the two-site calculation tests 65,792 families and counts 15,732 failures when exterior choices are allowed to differ. The original version-specific source digests in `finite-uniform/checks/counts.py` are excluded. The replay keeps the label and numerical tests. It uses the ordered-squares draft under `join/drafts/02` and `finite-uniform/regressive.tex`.
