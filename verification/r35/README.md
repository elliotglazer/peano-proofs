# R35 reproduction and scope

17 December 2026 UTC · [v1.31.0](../public/revisions.md#edition-v1-31-0) · [Claims](../four-fillings.md) · [Findings](../../research/polynomial-density-hales-jewett/four/FINDINGS.md) · [Research guide](../../research/polynomial-density-hales-jewett/four/RESEARCH.md)

## Recorded commands

**K35-1.** From a clean copy of the tag, use Python 3.11 or later with assertions enabled. The standard-library replay was recorded with CPython 3.12.14. Its [evidence](../evidence/v1.31.0.json) includes the input hashes, arguments, normalized output, status and SHA-256 of each of the 184 commands. Only the new evidence file itself is excluded from the input hashes. Leave the release files unchanged while running the commands.

~~~sh
python3 -E -B -X utf8 scripts/protocol_a.py --hashes
python3 -E -B -X utf8 scripts/protocol_a.py
~~~

For the current inventory, restoration of the old square checks, and the two new commands separately use

~~~sh
python3 -E -B -X utf8 scripts/check_coverage.py
python3 -E -B -X utf8 scripts/check_previous_squares.py
python3 -E -B -X utf8 scripts/check_four_fillings.py
python3 -E -B -X utf8 scripts/check_filling_tests.py
~~~

**K35-2.** The [coverage check](../../scripts/check_coverage.py) covers 85 editions, 3,887 pages and 1,077 working documents in the register. It verifies all 84 older article pairs against R34. [Restoration](../../scripts/check_previous_squares.py) reconstructs 4,511 R34 inputs, using the [12 replaced versions](previous/) and unchanged copies of the remaining files. The exact R34 receipt is pinned by SHA-256. The R34 coverage and article commands are rerun on those inputs and matched to both earlier outputs. The R34 finite diagnostics also run directly in the current tree.

**K35-3.** The [article checker](../../scripts/check_four_fillings.py) verifies all 471 earlier Hales–Jewett files and the [672 additions](research.sha256), including 129 new working documents. This additive inventory is relative to [the research folder](../../research/polynomial-density-hales-jewett/). The earlier top-level inventory there retains its R34 scope. The [working copy of the R34 TeX](../../research/polynomial-density-hales-jewett/join/build/ordered-squares.tex) is included at its original path for the links in the atom reviews. The checker compares it byte for byte with the earlier release. The [concordance](bindings.tsv) gives the manifest, row number, original hash and filename, then the location of the corresponding historical bytes. It covers 1,542 entries in 84 records, including 1,502 links to actual files in the project and 40 references to source material. Three incomplete states have been [reconstructed and labeled](../../research/polynomial-density-hales-jewett/four/FINDINGS.md). The checker verifies the indicated prefixes and the old hashes.

**K35-4.** The external entries labeled `HJ-H` are two lists referring to the same preprint PDF and nineteen specific pages of local search text. I checked these files against the original listed digests before assembling the archive. They are outside the redistribution scope and are unnecessary for the mathematical proof or the standard replay. The offline command checks the metadata, including the page set and versioned PDF hash, without claiming to hash a missing external file. The actual source is [Hexagon 2612.02600v1](https://hexagonmath.org/pdf/2612.02600v1), SHA-256 `218e4f3b1e3e2061108791120321b50e82fab0000ef7cfe90ff3c32fd45db8f6`. [The search aid](../../research/polynomial-density-hales-jewett/arrays/extract.py) uses Poppler's layout output on a separately obtained copy named `source/hexagon.pdf`. The numbered files use the PDF sequence starting at one. Differences in text extraction versions can change whitespace. The source register and claims refer to the PDF.

**K35-5.** [Assembly](../../research/polynomial-density-hales-jewett/four/assemble.py) rebuilds the article from [the 61 inputs](../../research/polynomial-density-hales-jewett/four/drafts/06/INPUTS.sha256), compares the TeX, digest list and [line ranges](../../research/polynomial-density-hales-jewett/four/drafts/06/lines.tsv), and checks 391 labels, 1,203 references, 55 citations and both bibliography keys. For a standalone check run

~~~sh
cd research/polynomial-density-hales-jewett/four
python3 -I -B -X utf8 assemble.py --check drafts/06
~~~

Return to the root for other commands. The article checker also compares the distributed TeX and PDF to draft 06, checks the page and label records and follows local inline Markdown paths and fragments. It rejects a duplicate inventory row, a changed input hash, an unsafe binding, a false historical digest, a missing module, changed final line, altered source location, omitted web annotation and invalid navigation examples.

## Mathematical controls

**K35-6.** The [diagnostic driver](../../scripts/check_filling_tests.py) lists 40 recorded outputs and the 44 invocations making them. They are executed from the directories of their respective programs. Three need sibling imports and use `-E -s`, the others use `-I`. All use `-B -X utf8`. Concatenation order is part of each record. The driver requires successful exit with no stderr, exact comparison after newline normalization, and rejects added, empty and truncated output. The calculations exercise finite special cases. No search result or program is needed to derive a universal statement in this paper. Earlier working scripts and optimized diagnostics in the research folders are historical material. They need not be executed to reproduce this list.

* **K35-6a.** [Prefix and arity](../../research/polynomial-density-hales-jewett/arity-join/LEDGER.md), [Ramsey](../../research/polynomial-density-hales-jewett/ramsey/RESEARCH.md), [diagonal](../../research/polynomial-density-hales-jewett/diagonal/LEDGER.md), [matching](../../research/polynomial-density-hales-jewett/matches/LEDGER.md), [unit lines](../../research/polynomial-density-hales-jewett/unit-lines/ledger.md), [leaf estimates](../../research/polynomial-density-hales-jewett/leaves/TESTS.md), [common group](../../research/polynomial-density-hales-jewett/common-group/checks.md) and [covering attempts](../../research/polynomial-density-hales-jewett/coverings/RESEARCH.md). These include replay of the conditional assembly, finite maps, moments, trial assignments and a separately checked obstruction.
* **K35-6b.** [Pair calculations](../../research/polynomial-density-hales-jewett/pair-price/checks/REPLAY.md), [diffuse comparison](../../research/polynomial-density-hales-jewett/diffuse-pair/LEDGER.md), [proper summands](../../research/polynomial-density-hales-jewett/energy-pair/README.md), [pure and diagonal controls](../../research/polynomial-density-hales-jewett/compact-pair/checks/controls.md), [atom tests](../../research/polynomial-density-hales-jewett/atom-pair/TESTS.md), [Poisson tests](../../research/polynomial-density-hales-jewett/poisson/RESEARCH.md), [energy comparisons](../../research/polynomial-density-hales-jewett/poisson-energy/README.md) and [field reduction](../../research/polynomial-density-hales-jewett/field-reduction/RESEARCH.md). The false characteristic-two lift and the odd alternating sign issue are distinct. [The orbit test](../../research/polynomial-density-hales-jewett/pair-root/checks/orbits.py) separately checks the support relation and sign over two prime fields. Among 60 and 360 rays respectively, the wrong sign is indistinguishable in characteristic two and is rejected in all 594 distinguishing ternary edits. See [the actual output](../../research/polynomial-density-hales-jewett/pair-root/checks/orbits.txt).
* **K35-6c.** [Finite laws](../../research/polynomial-density-hales-jewett/finite-field/RESEARCH.md), [tail estimates](../../research/polynomial-density-hales-jewett/finite-tail/RESEARCH.md), [field calculations](../../research/polynomial-density-hales-jewett/field-energy/README.md), [simple and linked projections](../../research/polynomial-density-hales-jewett/lagrange/RESEARCH.md), [frames](../../research/polynomial-density-hales-jewett/frames/LEDGER.md), [count criterion](../../research/polynomial-density-hales-jewett/angular/TESTS.md) and [sampling](../../research/polynomial-density-hales-jewett/lower-pair/LEDGER.md). The tests include nullity and parity cases, linkages, incorrect observation rules and prescribed-placement comparisons.
* **K35-6d.** [Block tests](../../research/polynomial-density-hales-jewett/blocks-energy/README.md) and [frequency enumeration](../../research/polynomial-density-hales-jewett/four/checks/frequency.py). The [latter output](../../research/polynomial-density-hales-jewett/four/checks/frequency.txt) counts 64,973 allocations, 6,888 factorizations and 7,152 expanded exteriors. The calculation distinguishes a mistaken completion factor in 623 comparisons and a missing mixed-cell term in 18 cases.

## Optional PDF comparison

**K35-7.** Use Tectonic 0.17.0 with the bundle cache and [these Python packages](print/versions.txt). The [driver](../../scripts/print_r35.py) uses [the earlier comparison routine](../../scripts/print_r32.py) with `SOURCE_DATE_EPOCH=1797490800`. Run from the repository root.

~~~sh
out=$(mktemp -d)
python3 -E -B -X utf8 scripts/print_r35.py "$out" --gallery --offline > "$out/report"
tail -n +2 "$out/report" | diff -u verification/r35/print/build.tsv -
diff -u verification/r35/print/labels.tsv "$out/four-fillings.tsv"
diff -u verification/r35/print/urls.tsv "$out/four-fillings-urls.tsv"
~~~

Use `--cache` with a cache path if necessary. Omit `--offline` to permit new bundle downloads. The [report](print/build.tsv) compares all 222 pages at scale 1.5 with a clean compilation, includes the SHA-256 of the distributed TeX, PDF and rendered page stream, and reports the minimum margins in pixels. The [label table](print/labels.tsv) gives printed numbers, source locations and destinations. The two copies have identical pixel data and 1,311 internal jump records. [Three URL rectangles](print/urls.tsv) cover two references, with a long link wrapped across lines. The author inspected all nine page sheets. Different fonts, bundles or renderer versions can affect these comparisons. The proof assessment is recorded separately in [the ledger](../four-fillings.md).
