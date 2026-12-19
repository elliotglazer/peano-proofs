# Reproduction of the Σ₁ induction papers

[Edition guide](README.md) · [Application records](../../releases.md) · [Earlier readings](versions.md) · [Recorded commands](../evidence.json) · [Repository replay](../replay.md)

## From a clean checkout

Use CPython 3.11 or later with assertions enabled and the original LF files. Run these commands at the repository root. The second runs the first check together with the existing public tests, excluding the long mathematical replay.

~~~sh
python -E -B -X utf8 scripts/check_transfer.py
python -E -B -X utf8 scripts/protocol_a.py --quick
~~~

The [transfer check](../../../scripts/check_transfer.py) compares the ten main paper pairs to the source readings, verifies the 60 historical file digests and checks 4,210 entries in [43 inventories](ledgers.tsv). Several inventories cover the same inputs. A second check of an entry in a component inventory is counted separately.

The [print inventory](../page-images.tsv) gives 942 pages for the seven classification papers available in 1.41. With the final Part VI, the eight current papers have 1,068 pages. The ten working supplements add 464 pages. The earlier 126-page draft is counted only as a historical file. See the [Part VI checks](../../../research/cfsg-abelian/COMPUTATIONS.md) for the new manuscript, numerical tests and page comparisons.

The script compares eleven exact calculation outputs. These include the six self-contained [graph tests](../../../research/graph-isomorphism/CHECKS.md), the [tree](../../../research/isigma-transfers/pl/L/check_trees.py) and [surface](../../../research/isigma-transfers/pl/Review/low/audit.py) calculations, the [prime-gap price test](../../../research/isigma-transfers/prime-gaps/Review/sieve.md), and the [normalizer and prime-order tests](../../../research/cfsg-transfer/Work/Transfer/Checks/EDITION.md). It compares LF text and ignores the interpreter version in one runtime header after checking its form. Appending a digit must fail every comparison. The [assembly script](../../../research/cfsg-transfer/Work/Transfer/Prior/reproduce.py) reconstructs all three identified texts of the classification paper.

## Additional checks

The following commands are separate from the standard-library driver. The PDF test uses pypdf 6.21.4, pypdfium2 5.13.0 and Pillow 13.0.0. These checks were run on the public copies with CPython 3.12.16. The CFSG drivers normalize Windows line endings in captured text before comparison.

~~~sh
python -B -X utf8 research/cfsg-mm0/replay.py --pdf
python -B -X utf8 research/cfsg-mm0-progress/check.py
python -B -X utf8 research/cfsg-transfer/Work/T04/replay.py
python -B -X utf8 research/cfsg-transfer/Work/T11/article.py
python -B -X utf8 research/vojta/replay.py
~~~

The first command includes the [earlier CFSG audit](../../../research/cfsg-isigma1/COMPUTATIONS.md). Both source assemblies and the 46- and 78-page render checks passed. The second checks the inventory, syntax and pairings of source and binary documents. For the external proof verifiers and source-specific tests see [the MM0 instructions](../../../research/cfsg-mm0/COMPUTATIONS.md). The Vojta driver compares the PA paper with its parts, the reconstruction of earlier drafts and the local computational inputs. Its [local output](../../../research/vojta/editor/replay-public.txt) is distinct from the original external comparison. The optional source trees are described in [the source record](../../../research/vojta/SOURCES.md).

The classification transfer has its own [calculations and commands](../../../research/cfsg-transfer/Work/Transfer/Checks/EDITION.md). For the public working manuscript on the quasithin case, compile [empty.tex](../../../research/cfsg-transfer/Work/Empty/empty.tex) in a separate directory with Tectonic and `--keep-logs`, then run [check_article.py](../../../research/cfsg-transfer/Work/Empty/check_article.py) with that directory as its single argument. Its 38 bibliography inputs, the PDF and its rejection tests are checked against the local readings. The [T30 index](../../../research/cfsg-transfer/Work/T30/Inputs.sha256) lists 300 inputs. The [higher-rank file ledger](../../../research/cfsg-transfer/HighRank/SOURCES.tsv) preserves the original source hashes and records the current copies. Nineteen of the 79 T17 files now have different bytes because their references and edition descriptions changed.

For arithmetic calculations see [the research guide](../../../research/isigma-transfers/RESEARCH.md), [prime-gap endpoint instructions](../../../research/isigma-transfers/prime-gaps/Review/numerical/RUN.md) and [the FLT record](../../../research/isigma-transfers/flt/EDITION.md). The native prime-gap enclosure runs, external source surveys, formal proof builds and impractically large proof expansions are outside the public replay. The original numerical and software assumptions remain in force.

## Text and page comparisons

[The article table](articles.tsv) records the public file hashes, the hashes of the texts originally read, and pages whose 108 dpi raster changed. The column `label_edits` lists source lines that changed after project addresses are masked. Within the ten new papers all PDF and TeX bytes agree with the reviewed versions. The earlier PA Vojta pair also agrees. In the other seven source papers the project links now name public objects. Five volumes also have changes to their edition labels and the accompanying bibliographical text. The source comparison and checks of the extracted text found no mathematical changes. All 18 page counts are unchanged.

The [PDF table](../page-images.tsv) and [3,538 URL records](../v141-links.tsv) include the reading copies and working papers. The new material accounts for 51 PDF files and 4,436 pages including duplicates. There are 354 retargeted links. For the seven historical PDFs we compared every rendered page at 72 dpi after changing annotation targets. All 930 pages matched. The [edition comparison](../v141-changes.tsv) records each added file and each change to an existing file, excluding itself and the repository-wide evidence file. The public tag binds both.

The original records describe the mathematical arguments as they were read, including earlier versions and failed approaches. Use the edition-specific inventories for file checks. Neither a digest comparison nor a numerical example verifies a uniform mathematical deduction.
