# R36 checks and controls

17 December 2026 UTC · [v1.32.0](../public/revisions.md#edition-v1-32-0) · [Claims](../quadratic.md) · [Findings](../../research/polynomial-density-hales-jewett/letters-root/FINDINGS.md) · [Original research](../../research/polynomial-density-hales-jewett/letters-root/RESEARCH.md)

## Reproduction

**K36-1.** Use a clean copy of the tag and Python 3.11 or later with assertions enabled. Use only the standard library for the replay. The [record](../evidence/v1.32.0.json) includes the file list and digests, the invocation, exit status, normalized output and output digest for 186 commands. The file itself is excluded. The recorded interpreter is CPython 3.12.14. From the top of the release run

~~~sh
python3 -E -B -X utf8 scripts/protocol_a.py --hashes
python3 -E -B -X utf8 scripts/protocol_a.py
~~~

To run the coverage check, the R35 restoration and the two new tests separately use

~~~sh
python3 -E -B -X utf8 scripts/check_coverage.py
python3 -E -B -X utf8 scripts/check_previous_fillings.py
python3 -E -B -X utf8 scripts/check_quadratic.py
python3 -E -B -X utf8 scripts/check_quadratic_tests.py
~~~

**K36-2.** [Coverage](../../scripts/check_coverage.py) checks the register of 1,133 research documents and the 86 article pairs, totaling 4,062 pages. It checks the 85 earlier pairs against v1.31.0. [Restoration](../../scripts/check_previous_fillings.py) checks the [R35 receipt](../evidence/v1.31.0.json) at SHA-256 `c73a38f0aa0a7b699c9e61d6e6512ef806c475f6f0e28a3f61faa290b2a4dec5`. It restores the 5,210 inputs in a temporary directory, including the [twelve earlier versions](previous/), and matches the output and digest of the earlier coverage and article tests. The R35 finite calculations still run directly. The earlier verdicts retain their original dates, filenames and scope.

**K36-3.** The [article checker](../../scripts/check_quadratic.py) compares the 1,143 earlier Hales–Jewett files and the 312 new entries, including 56 new working documents. The [additive manifest](research.sha256) is relative to the [Hales–Jewett directory](../../research/polynomial-density-hales-jewett/). The [historical references](bindings.tsv) match 974 rows from 32 records by path, line, SHA-256 and original name. The final column identifies the retained file with the corresponding contents when the naming or grouping changed. There are 972 references to actual files and two external references. The latter are the [preprint](https://hexagonmath.org/pdf/2612.02600v1) and [Protocol A](https://github.com/elliotglazer/protocols/blob/ed51f74964c5fcddeb6ce0c517c1c1c4937b332a/Protocol_A.md). I compared the two actual files to the recorded hashes at assembly. These are identified by `HJ-H` and `HG-P` respectively. The offline replay checks the metadata against the [project](../../research/polynomial-density-hales-jewett/letters-root/PROJECT.md) and pinned digests. It does not retrieve the external files.

**K36-4.** [The assembler](../../research/polynomial-density-hales-jewett/letters-root/assemble.py) reads the [55 identified modules](../../research/polynomial-density-hales-jewett/letters-root/drafts/03/INPUTS.sha256). It reproduces the TeX, hashes and [source map](../../research/polynomial-density-hales-jewett/letters-root/drafts/03/lines.tsv), checking 314 labels, 970 references and 83 citations. Run separately with

~~~sh
cd research/polynomial-density-hales-jewett/letters-root
python3 -I -B -X utf8 assemble.py --check drafts/03
~~~

Return to the root for other commands. The article test checks the source ranges against the actual modules, both copies of the final article, the page and label records and the internal Markdown destinations and fragments. It rejects a duplicate path, modified contents, unsafe and false historical references, omitted module, altered line, false source location, missing web annotation and invalid navigation examples. It also recovers the [first 242 lines](../../research/polynomial-density-hales-jewett/letters-root/drafts/01/ghost-partial.tex) of the earlier product proof by digest and compares 17 reported and four additional references to [the R35 labels](../r35/print/labels.tsv). With Poppler `pdftotext` 26.11.0 on the path I additionally obtain the archived printed-page comparison by

~~~sh
d=research/polynomial-density-hales-jewett/letters-arity/checks
python3 -I -B -X utf8 "$d/references.py" releases/v1.31.0/four-fillings.pdf | diff -u "$d/references.txt" -
~~~

## Mathematical diagnostics

**K36-5.** The [driver](../../scripts/check_quadratic_tests.py) specifies 22 programs and 22 records by exact path. Use the program's own directory with `-I -B -X utf8`, except for `verify_counts.py` which imports the neighboring marked calculation and uses `-E -s -B -X utf8`. The driver compares stdout after newline normalization and requires exit zero and empty stderr. It rejects an added character, empty output and an omitted byte. The mathematical assertions are proved in the papers. The numerical examples check particular calculations and sensitivities. No computation in this edition is a universal certificate. Earlier variants and optimized runs in the working material are retained at their original scope.

* **K36-5a.** [Prefix and block tests](../../research/polynomial-density-hales-jewett/letters-arity/LEDGER.md) and the [class checks](../../research/polynomial-density-hales-jewett/letters-classes/README.md) test restriction, available colors, crossings, and orientation. A logical entry with two distinct indices can require two independently variable rectangles.
* **K36-5b.** [Activation and product checks](../../research/polynomial-density-hales-jewett/letters-activation/FINDINGS.md), [Gaussian comparison](../../research/polynomial-density-hales-jewett/letters-gauss/LEDGER.md) and [counting tests](../../research/polynomial-density-hales-jewett/letters-poisson/RESEARCH.md) test partial edge tables, conditional averaging and spectral identities. The [marked outputs](../../research/polynomial-density-hales-jewett/letters-poisson/checks/marked.txt) check the missing-edge and transpose errors. The [counts](../../research/polynomial-density-hales-jewett/letters-poisson/checks/counts.txt) exercise the nonzero self term in characteristic two.
* **K36-5c.** [Geometry](../../research/polynomial-density-hales-jewett/letters-geometry/LEDGER.md), [ray comparisons](../../research/polynomial-density-hales-jewett/letters-ray/LEDGER.md) and [projection and selection](../../research/polynomial-density-hales-jewett/letters-orbit/LEDGER.md) test relation transport, alignments and small group examples. The [projection cases](../../research/polynomial-density-hales-jewett/letters-orbit/checks/projection.log) distinguish a genuine lift from a spurious one and show why the full correction group is used.
* **K36-5d.** The [block and translate test](../../research/polynomial-density-hales-jewett/letters-root/checks/patterns.py) and [record](../../research/polynomial-density-hales-jewett/letters-root/checks/patterns.txt) check 64,973 allocations, 27,552 counts of exteriors and 111,104 subset comparisons, detecting 2,631 mixed-pair errors and 15 symmetry errors. The [earlier control](../../research/polynomial-density-hales-jewett/letters-root/notes/patterns.md) did not detect the latter.

## Optional typesetting and printed comparison

**K36-6.** Use Tectonic 0.17.0 with the bundle cache and [these package versions](print/versions.txt). The [R36 driver](../../scripts/print_r36.py) uses [the print comparison routine](../../scripts/print_r32.py) with `SOURCE_DATE_EPOCH=1797490800`. A cache path can be specified using `--cache`. Omit `--offline` if bundle downloads are needed.

~~~sh
out=$(mktemp -d)
python3 -E -B -X utf8 scripts/print_r36.py "$out" --gallery --offline > "$out/report"
tail -n +2 "$out/report" | diff -u verification/r36/print/build.tsv -
diff -u verification/r36/print/labels.tsv "$out/quadratic.tsv"
diff -u verification/r36/print/urls.tsv "$out/quadratic-urls.tsv"
~~~

The [comparison](print/build.tsv) records 175 identical rendered pages at scale 1.5 and 1,097 matching internal jumps, with minimum margins of 116, 80, 115 and 66 pixels in the reported order. The [labels](print/labels.tsv) include printed numbers, source positions and destinations. The [four web rectangles](print/urls.tsv) cover three distinct references. I inspected the seven sheets of rendered pages. Different bundles, fonts and renderers may affect this optional comparison. The mathematical assessment is in the [application ledger](../quadratic.md).
