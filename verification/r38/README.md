# Reproducing the sharp-count edition

**K38 · 17 December 2026 UTC** · [v1.34.0](../public/revisions.md#edition-v1-34-0) · [Paper and inventory](../pairs.md) · [Research guide](../../research/polynomial-density-hales-jewett/phase-root/RESEARCH.md) · [Findings](../../research/polynomial-density-hales-jewett/phase-root/FINDINGS.md)

## Reference replay

**K38-1.** From the top of a clean tagged tree, use CPython 3.12.14 with assertions enabled. The comparison uses the standard library only. The code targets Python 3.11 and later. The [receipt](../evidence/v1.34.0.json) gives input hashes except for itself and records the commands, exit codes, normalized output and output digests for 190 checks. Run

~~~sh
python3 -E -B -X utf8 scripts/protocol_a.py --hashes
python3 -E -B -X utf8 scripts/protocol_a.py
~~~

To run the affected checks separately use

~~~sh
python3 -E -B -X utf8 scripts/check_coverage.py
python3 -E -B -X utf8 scripts/check_previous_polynomial.py
python3 -E -B -X utf8 scripts/check_pairs.py
python3 -E -B -X utf8 scripts/check_pairs_tests.py
~~~

**K38-2.** [Coverage](../../scripts/check_coverage.py) checks 1,292 registered research documents, 88 TeX and PDF pairs and 4,493 pages. [Restoration](../../scripts/check_previous_polynomial.py) uses the [R37 receipt](../evidence/v1.33.0.json) at SHA-256 `c4fbd6340598567e0a514a8107d6f850579adac1dcd07379a7ed67e0cc23ff64`. It restores all 6,219 inputs to a temporary directory, including [twelve prior files](previous/) whose current copies changed. It then repeats the coverage and article checks and compares their normalized output and digests. The R37 diagnostic tests still run directly. Previous publications and verdicts remain separate.

**K38-3.** [The article check](../../scripts/check_pairs.py) compares all 2,098 earlier files in the [research folder](../../research/polynomial-density-hales-jewett/) to their R37 digests. The [296 new files](research.sha256) include 67 Markdown documents. The [historical index](bindings.tsv) gives the original file, row number, SHA-256, name and present location of 489 digest rows in 34 records. In 488 cases it verifies local bytes, sometimes under another name to keep an older version. The row marked `PR-P` gives metadata of [Protocol A](https://github.com/elliotglazer/protocols/blob/ed51f74964c5fcddeb6ce0c517c1c1c4937b332a/Protocol_A.md), checked against the actual file in preparing this edition. Its pinned digest is compared offline. The four reconstructed input copies specified in [HJ38-F14](../../research/polynomial-density-hales-jewett/phase-root/FINDINGS.md) have the exact original digests. Search for the relative path in the first column of the table to reconstruct any named reading.

**K38-4.** The [assembler](../../research/polynomial-density-hales-jewett/phase-root/assemble.py) reads the [26 modules](../../research/polynomial-density-hales-jewett/phase-root/drafts/04/INPUTS.sha256), removes trailing whitespace from each, joins by blank lines and ends with one newline. It regenerates 6,421 source lines, the input hashes and [the line map](../../research/polynomial-density-hales-jewett/phase-root/drafts/04/lines.tsv). There are 180 labels, 426 internal reference commands and 30 citations. To reproduce this stage alone run

~~~sh
cd research/polynomial-density-hales-jewett/phase-root
python3 -I -B -X utf8 assemble.py --check drafts/04
~~~

Return to the repository root for the remaining checks. The article check also compares all four assemblies to their original module ranges, matches the six prior print numbers and TeX positions used for the R34 and R37 references, checks the edition copies and follows the relative Markdown targets. Controls include a duplicate path, changed digest, binding outside the inventory, wrong hash, omitted or altered source, relocated label, missing external reference, nonexistent heading, invalid line and path outside the repository.

## Finite calculations and controls

**K38-5.** [The comparison driver](../../scripts/check_pairs_tests.py) fixes 32 Python invocations and the 32 corresponding records. Each program runs from its own directory, except `locations.py`, which runs from the enclosing project. The flags are `-I -B -X utf8` or, for the five listed programs importing local modules, `-E -s -B -X utf8`. Nonzero exit status, standard error or an unexpected result fails the test. The driver normalizes CRLF, compares 31 outputs exactly and separately verifies one historical decimal diagnostic. It prints comparison digests and rejects three deliberately altered outputs. The proof's large dimensions and laws are finite specifications. The samples are useful for diagnosing a false identity or change of convention. They establish no universal conclusion by extrapolation.

* **K38-5a.** [Matrix scores](../../research/polynomial-density-hales-jewett/phase-root/checks/measurement.py) give integer real and imaginary parts on two sites with one, two and six physical pair bits. For each instance compare the two-score and four-score constructions, marginalizing all outcomes with the common normalization. The [output](../../research/polynomial-density-hales-jewett/phase-root/checks/measurement.txt) records 714 conditional tests, 216 products and six rejected transpositions. [The independent filter check](../../research/polynomial-density-hales-jewett/phase-review/review/controls.md) includes three-site cases.
* **K38-5b.** [Rational margins](../../research/polynomial-density-hales-jewett/phase-root/checks/gain.py) check the first acceptable $k$ and downstream error inequalities in [90 cases](../../research/polynomial-density-hales-jewett/phase-root/checks/gain.txt). Controls include the preceding dimension at each $k$ and the altered final exponent for the separately checked square threshold. [Interval checks](../../research/polynomial-density-hales-jewett/phase-audit/TESTS.md) include the orientation of the subset operator and unit versus disk inputs.
* **K38-5c.** [Ordered arrays](../../research/polynomial-density-hales-jewett/phase-ordered/checks/controls.md), [balanced sets](../../research/polynomial-density-hales-jewett/phase-symmetric/TESTS.md) and [pair laws](../../research/polynomial-density-hales-jewett/phase-weighted/checks/diagnostics.md) cover masks, interpolation, selector failure, support identification, balance, classification and the trace test.
* **K38-5d.** [Finite groups and moments](../../research/polynomial-density-hales-jewett/phase-bias/RECORD.md), [Gram and column tests](../../research/polynomial-density-hales-jewett/phase-gram/checks/README.md), [sign controls](../../research/polynomial-density-hales-jewett/phase-walsh/checks/README.md) and [pattern tests](../../research/polynomial-density-hales-jewett/phase-review/review/controls.md) include finite alphabets, group gaps, placements, false rank predictions, odd integer matrices, the two rational improvements and the need for both incidence factors.
* **K38-5e.** The [original floating search](../../research/polynomial-density-hales-jewett/phase-walsh/notes/initial-search.py) and its [CPython 3.9.6 output](../../research/polynomial-density-hales-jewett/phase-walsh/notes/initial-search.txt) are retained as written. The [independent search](../../research/polynomial-density-hales-jewett/phase-root/checks/fifth.py) orders the values exactly in integer pairs representing $5I$ in $\mathbb Z[\sqrt5]$. For the [winning vector](../../research/polynomial-density-hales-jewett/phase-root/checks/fifth.txt) it also compares the second form to one. Consecutive integer square bounds put the optimum within $10^{-16}$ of $0.9278640450004207$. The driver tests the vector, the second form, agreement of the two printed occurrences of the optimum and an absolute tolerance of $10^{-14}$ from that decimal for both the archived and rerun search. The digest for this row is of the fixed comparison summary. It rejects changes to the vector or either value. See [HJ38-F09](../../research/polynomial-density-hales-jewett/phase-root/FINDINGS.md).

## Optional rendering comparison

**K38-6.** [The comparison](../../scripts/print_r38.py) uses [the R32 print routine](../../scripts/print_r32.py), Tectonic 0.17.0, its cached bundle and the [recorded rendering versions](print/versions.txt). The offline option requires the bundle. Different fonts, bundle or renderer may affect this optional check.

~~~sh
out=$(mktemp -d)
python3 -E -B -X utf8 scripts/print_r38.py "$out" --gallery --offline > "$out/report"
tail -n +2 "$out/report" | diff -u verification/r38/print/build.tsv -
diff -u verification/r38/print/labels.tsv "$out/pairs.tsv"
diff -u verification/r38/print/urls.tsv "$out/pairs-urls.tsv"
~~~

[The recorded comparison](print/build.tsv) covers 73 identical rendered pages at scale 1.5. It found 480 internal jumps and minimum margins of 116, 80, 115 and 66 pixels in the reported order. The [labels](print/labels.tsv) identify the print numbers, source lines and destinations. The [six web annotations](print/urls.tsv) point to four references. I inspected all three sheets of page images. These publication checks supplement the [mathematical review](../../research/polynomial-density-hales-jewett/phase-root/notes/review.md).
