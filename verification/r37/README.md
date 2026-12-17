# R37 checks and controls

17 December 2026 UTC · [v1.33.0](../public/revisions.md#edition-v1-33-0) · [Scope and applications](../polynomial.md) · [Findings](../../research/polynomial-density-hales-jewett/higher-root/FINDINGS.md) · [Original research](../../research/polynomial-density-hales-jewett/higher-root/RESEARCH.md)

## Reproduction

**K37-1.** From the top of a clean tagged tree run the following with Python 3.11 or later, assertions enabled. Only the Python standard library is required for this replay. The [record](../evidence/v1.33.0.json) specifies the input hashes except for itself, invocations, expected outputs, statuses and hashes of the normalized outputs of 188 commands. The reference interpreter is CPython 3.12.14.

~~~sh
python3 -E -B -X utf8 scripts/protocol_a.py --hashes
python3 -E -B -X utf8 scripts/protocol_a.py
~~~

For the coverage, restoration and new checks individually use

~~~sh
python3 -E -B -X utf8 scripts/check_coverage.py
python3 -E -B -X utf8 scripts/check_previous_quadratic.py
python3 -E -B -X utf8 scripts/check_polynomial.py
python3 -E -B -X utf8 scripts/check_polynomial_tests.py
~~~

**K37-2.** [Coverage](../../scripts/check_coverage.py) checks 1,225 research documents, 87 article pairs and 4,420 pages. The 86 earlier article pairs are compared to R36. [Restoration](../../scripts/check_previous_quadratic.py) checks the [R36 receipt](../evidence/v1.32.0.json) at SHA-256 `8abbb8d4523b60bccc97c47263bf3cbfe7567f3668748a69f9b9e6962670661a`. It restores 5,549 inputs to a temporary directory, taking [twelve files](previous/) from their saved copies, then reproduces the output and digest of the R36 coverage and article checks. The R36 finite tests still run directly. Earlier verdicts and evidence retain their original scope.

**K37-3.** [The article checker](../../scripts/check_polynomial.py) compares all 1,455 earlier files in the [research folder](../../research/polynomial-density-hales-jewett/) and the [643 additions](research.sha256), including 92 Markdown documents. The [historical inventory](bindings.tsv) checks 1,434 digest rows from 64 records by path, row, hash and original name. For 1,423 rows the final column gives a file of the stated hash in the research archive. It may be the copy under another name when a work in progress was revised. Ten rows are external metadata for the [preprint](https://hexagonmath.org/pdf/2612.02600v1), its working text extraction and [Protocol A](https://github.com/elliotglazer/protocols/blob/ed51f74964c5fcddeb6ce0c517c1c1c4937b332a/Protocol_A.md), checked against the actual files in assembling this edition. They are identified by `HJ-H` and `HG-P`. The replay checks the fixed metadata offline. One additional row marked `HA-OLD` describes an unavailable preliminary version. See [HJ37-F12 and F13](../../research/polynomial-density-hales-jewett/higher-root/FINDINGS.md) for recovered files and limitations. No input to either integrated assembly is missing.

**K37-4.** The [assembler](../../research/polynomial-density-hales-jewett/higher-root/assemble.py) reads the [88 modules](../../research/polynomial-density-hales-jewett/higher-root/drafts/08/INPUTS.sha256), reproducing the TeX, hashes and [source map](../../research/polynomial-density-hales-jewett/higher-root/drafts/08/lines.tsv). There are 709 labels, 2,324 internal references and 129 citations. To repeat this part separately use

~~~sh
cd research/polynomial-density-hales-jewett/higher-root
python3 -I -B -X utf8 assemble.py --check drafts/08
~~~

Return to the root for all other commands. The article test also compares both integrated assemblies to the actual input ranges. Controls include a missing module, altered line, duplicate inventory row, unsafe binding, altered file digest, incorrect label location, omitted web reference, invalid heading, invalid line and a target outside the repository. The article test checks 14 earlier reference locations against R35 print and source records and 12 subsection numbers against the TeX. The destination on the preceding page of Lemma 41.1 is separately identified in HJ37-F11. For optional repetition of the original [print reading](../../research/polynomial-density-hales-jewett/higher-alignment/checks/printed.py) with `pdftotext` (Poppler 26.11.0) run

~~~sh
d=research/polynomial-density-hales-jewett/higher-alignment/checks
python3 -I -B -X utf8 "$d/printed.py" releases/v1.31.0/four-fillings.tex releases/v1.31.0/four-fillings.pdf | diff -u "$d/printed.txt" -
~~~

## Mathematical diagnostics

**K37-5.** [The driver](../../scripts/check_polynomial_tests.py) names 31 programs with 28 saved records. Four programs use a joint record. Run each program from its directory with `-I -B -X utf8`, except for the two programs with local imports in the Alignment checks, which use `-E -s -B -X utf8`. The driver concatenates the indicated outputs, normalizes CRLF and requires an exact match. Three altered output controls must be rejected. These computations can detect mistakes in the test cases. No sampled example or interpreter is needed for an infinite-law conclusion.

* **K37-5a.** [Alignment](../../research/polynomial-density-hales-jewett/higher-alignment/README.md), [arity](../../research/polynomial-density-hales-jewett/higher-arity/checks/controls.md) and [phase checks](../../research/polynomial-density-hales-jewett/higher-bias/checks/README.md) cover finite label and mask tests, rectangles, signed orientation, arithmetic of the class argument, phases and changing the supporting subgroup.
* **K37-5b.** [Shifts](../../research/polynomial-density-hales-jewett/higher-shifts/checks/README.md), [compact comparisons](../../research/polynomial-density-hales-jewett/higher-compact/checks/README.md), [Gaussian comparison](../../research/polynomial-density-hales-jewett/higher-gauss/checks/README.md) and [polarization](../../research/polynomial-density-hales-jewett/higher-polar/TESTS.md) include address and projection losses, dependence on a shared contact, reflection and role counts, and cuts, frames and states.
* **K37-5c.** [Atoms](../../research/polynomial-density-hales-jewett/higher-atoms/TESTS.md) and [additional controls](../../research/polynomial-density-hales-jewett/higher-shifts-review/README.md) include fourth sums, finite quotient tests, address counts, threshold changes and the difference between matched and unmatched compensators.
* **K37-5d.** [Frames](../../research/polynomial-density-hales-jewett/higher-root/notes/sampling.md), [histories](../../research/polynomial-density-hales-jewett/higher-root/notes/histories.md) and [orbits](../../research/polynomial-density-hales-jewett/higher-root/notes/counting.md) give the specifications and outputs for the integrating author's tests. Errors from dividing by the restricted mass and weighting all size lists uniformly are recorded there.

## Optional typesetting comparison

**K37-6.** The [R37 driver](../../scripts/print_r37.py) uses [the R32 print routine](../../scripts/print_r32.py). Use Tectonic 0.17.0 with the cached bundle and [the indicated Python and rendering versions](print/versions.txt). The offline flag requires that the bundle be available. A different bundle, fonts or renderer may change this optional comparison.

~~~sh
out=$(mktemp -d)
python3 -E -B -X utf8 scripts/print_r37.py "$out" --gallery --offline > "$out/report"
tail -n +2 "$out/report" | diff -u verification/r37/print/build.tsv -
diff -u verification/r37/print/labels.tsv "$out/polynomial.tsv"
diff -u verification/r37/print/urls.tsv "$out/polynomial-urls.tsv"
~~~

The [comparison](print/build.tsv) records 358 identical rendered pages at scale 1.5, 2,541 internal jumps and minimum margins of 116, 80, 115 and 66 pixels in the reported order. The [labels](print/labels.tsv) give the printed numbers, source positions and destinations. The [five web rectangles](print/urls.tsv) cover four distinct references. I inspected the 15 sheets of page images. These checks supplement the mathematical [application ledger](../polynomial.md).
