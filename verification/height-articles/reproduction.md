# Reproducing R30

[Scope and findings](../height-articles.md) · [File inventory](../height-articles-files.json) · [Full evidence](../evidence/v1.26.0.json) · [Prior checks](../abc/reproduction.md)

Use a clean checkout of [v1.26.0](../public/revisions.md#edition-v1-26-0), with Python 3.11 or later, assertions enabled. From its root run

```sh
python3 -B -X utf8 scripts/protocol_a.py --hashes
python3 -B -X utf8 scripts/protocol_a.py
```

The first command compares the SHA-256 inventory. The second also reruns all 169 commands with the standard library and compares their normalized outputs. This requires neither Git nor network access. The [driver](../../scripts/protocol_a.py) supplies a fixed command list. The [previous-edition check](../../scripts/check_previous_abc.py) restores 13 archived inputs (12 changed and the original root line-ending rules) from [the saved originals](previous), checks the R29 manifest and its 1,095 file hashes and repeats the old coverage and article checks. The other R29 commands occur in this edition's list. The [current coverage check](../../scripts/check_coverage.py) covers 69 article pairs, 2,313 pages and 332 research documents, and lists two additional working notes separately. The total number of pages uses the recorded counts.

## Three articles

The [article verifier](../../scripts/check_height_articles.py) checks the new files, compares the assembled bytes to the modules and reproduces the successive drafts. It compares the inputs of Height 01 and 02, the addition to the Euler section, the Artin line revision and the Fermat sources from pre-C1 to C4. It rejects wrong hashes, missing modules and changed output files. It checks local paths and numerical line links, leaving ordinary prose anchors outside that test. Run it separately with

```sh
python3 -B -X utf8 scripts/check_height_articles.py
```

The three assembly commands use `python3 -E -B -X utf8 research/NAME/combine.py --verify releases/v1.26.0/NAME.tex`, replacing NAME by `height`, `artin` or `flt`. A difference is an error. The TeX sources in the release directory are standalone files. No draft option is used.

## Numerical controls

The fixed commands below follow `python3 -E -B -X utf8`. The [machine record](../evidence/v1.26.0.json) contains the exact invocations, outputs, Python version and file hashes. All checks in this table are illustrative. The algorithms for arbitrary parameters are justified in the mathematical texts.

| Command | Specification, expected behavior and limitations |
|---|---|
| `research/height/checks/joint_examples.py` | [AJ-6](../../research/height/checks/joint.md) and [output](../../research/height/checks/joint_examples.out) check signed kernels, complex matrices and perturbed edges. Incorrect conjugation fails the symmetry check. |
| `research/artin/checks/classical_examples.py` | [AC-5](../../research/artin/checks/classical.md) and [output](../../research/artin/checks/classical_examples.out) compare character, inertia and strict dominance tests. Invalid degree, multiplicity and disk data are rejected. |
| `research/artin/checks/line_examples.py` | [AL-7](../../research/artin/checks/line-referee.md) and [output](../../research/artin/checks/line_examples.out) cover the normalization error in a superseded diagnostic, carries, ordering, cell separation, class orientation and phases. |
| `research/flt/checks/diagnostics.py` | [FL-C01](../../research/flt/checks/diagnostics.md) covers the residue and rounding tests, rejection of the exponent-five margin, and a small box with an intentionally allowed square identity. |
| `research/flt/extra/packet_check.py 1024` | [FX01–05](../../research/flt/extra/packet-check.md) describe the enclosure problem, control cases and bounded region searched. The calculation on 7,002,411 rectangles supplies no claim outside that region. |
| `research/flt/compare-grid/check_constants.py` and `research/flt/compare-grid/test_small_triples.py` | [CG-01–03](../../research/flt/compare-grid/arithmetic-evidence.md) and [output](../../research/flt/compare-grid/arithmetic-checks.log) concern supplementary estimates. They include invalid constants, zero weights and 2,431,801 coprime positive sums through 4,000. |

No computation here expands the standard finite proof used in the second Fermat argument.

## Source versions and checks

The [source index](sources.json) covers the GitHub references in the three research directories' Markdown files and the three current bibliographies, including the expanded paper and path macros. It contains 59 distinct objects and 88 citations, 65 of them specifying line ranges. For a range, split raw bytes with Python `splitlines()`, take the indicated one-based inclusive range, join with line feeds and add one final line feed. Hash those bytes. For an entire file take its raw bytes. All named repository revisions were checked locally, comparing the Git object IDs to the pinned trees. The file checker needs no executable from an external repository. To repeat the extra comparisons with your own checkouts run

```sh
python3 -B -X utf8 scripts/check_height_articles.py \
  --math /path/to/math --alpoge /path/to/alpoge-anon-claude \
  --protocol /path/to/Protocol_A.md
```

Use [OpenAI math](https://github.com/openai/math/tree/d8a83e95f2784780115951f4e26343f0de305676), [Alpöge, Anonymous and Claude](https://github.com/AndrewVSutherland/alpoge-anon-claude/tree/91ea0fd91b5fa65ae27c3b5a743ea0b3a856fb14) and [Protocol A](https://github.com/elliotglazer/protocols/blob/ed51f74964c5fcddeb6ce0c517c1c1c4937b332a/Protocol_A.md). The comparison with all flags verified 50 file contents including the earlier project sources and all 65 line ranges. The other nine objects are directory or repository references. Check their tree IDs by `git rev-parse REV:PATH` or `git rev-parse REV^{tree}` in the corresponding repository. The portable comparison tests directory presence and recorded ID syntax. It does not authenticate trees. The default replay checks only the supplied release, including validity of the range endpoints against recorded lengths. It also tests rejection of a moving revision, an unsafe path and reversed and overlong line ranges.

The [digest concordance](digests.json) locates each SHA-256 mentioned in these research notes. A location starting with `source:`, `range:` or `paper:` refers to the corresponding entry in the source index. The PDF files and disposable indexes of external papers are not distributed. For [Chen and Liu](../../research/artin/notes/line-sources.md), ALS-1 gives the PDF editions, text extraction recipe and page convention. [FL-W01–02](../../research/flt/checks/wiles.md) distinguish the Wiles journal scan and the Taylor–Wiles companion materials. These four PDFs were compared against the recorded hashes locally. Recompute with `hashlib.sha256(Path(filename).read_bytes()).hexdigest()` on the exact editions. Full source checks and PDF viewing are separate from the offline regression suite.

Seven distinct Lean line references extended past the last line of the pinned file. The corrected copies in [Fermat](../../research/flt/notes/alpoge-ferm.md), [joint costs](../../research/height/notes/joint.md), [prime and null review](../../research/height/checks/null-and-primes.md) and [its earlier text](../../research/height/drafts/null-and-primes-prior.md) narrow the ends to the actual last line. Each carries a link to the unedited original. The latter two contain the same affected reference. No mathematical content was removed. The [Artin version correction](../../research/artin/FINDINGS.md) is separate. Where an earlier hash belongs to a file before a citation correction, the concordance points to the original.

## Typesetting

Copy each TeX file to an empty directory, retaining its name, and build with Tectonic 0.17.0. The checks used its cached default v33 bundle with identifier `6ffe055852f8faf66c0acbe1a7fb27f87b869a90bad1204f3bf4d9683f597c7c`. The command for the first paper is

```sh
SOURCE_DATE_EPOCH=1797481617 tectonic -C --keep-logs height.tex
```

Omit `-C` if the bundle is not cached. With the recorded timestamps all four builds below reproduced the PDF bytes. The [earlier Fermat PDF](../../research/flt/history/c3/rebuilt.pdf) was reconstructed from [C3](../../research/flt/history/c3/flt.tex) and matched the digest in [FL-C02](../../research/flt/checks/diagnostics.md). The released Fermat paper is C4.

| Source basename | Timestamp | Pages | SHA-256 of PDF |
|---|---:|---:|---|
| height | 1797481617 | 174 | `a7973dc474164b37e27978aaf1b1bf4c931f6f285fe52c97c5c10e298678de2c` |
| artin | 1797481797 | 25 | `08d0225cf1931deaa0acfbb96714822950a1ac4bbecae8ebe409d28e0b09ef0a` |
| flt, C4 | 1797480930 | 15 | `328be7dc85d960c4516ecba1bb823873ccba85cefb8e1ddc4d348d1778e878be` |
| flt, C3 | 1797479823 | 15 | `2bbcf45dd4e85657a7b86e6dcaa78d2c6a7a4df6404606f0edc21a3ed25bd255` |

A separate undated rebuild of each release article gave a different PDF metadata hash. The log check found no overfull boxes, missing characters or unresolved references. I checked the page overviews and compared all 214 rendered pages pixel by pixel. The following calculation uses pypdfium2 5.13.0, PDFium 153.0.7999.0 and Pillow 13.0.0.

```python
from hashlib import sha256
from pypdfium2 import PdfDocument
for paper in ("height", "artin", "flt"):
    pdf = PdfDocument(paper + ".pdf")
    h = sha256()
    for page in pdf:
        h.update(page.render(scale=1.5).to_pil().convert("RGB").tobytes())
    print(paper, len(pdf), h.hexdigest())
```

```text
height 174 2672eafb82d164e115843dffd2b8d7b5bde9a0c7dcbb8af6d306296f88a7c0b3
artin 25 9cf335410b914a68f1f00bc506f6c380ea3a8781f32ef17bb76ace315fb16111
flt 15 67d6229a65917b44ca6f0751dd5fea05847046e75be1a9e8f9512ee2d3a18e50
```

Rendering can vary across platforms. The recorded hashes identify the editions and tested environments. These procedures check fidelity and reproducibility. The [application records](../height-articles.md) give the mathematical checks.

## Trial finding R30-K2

The first unrecorded trial stopped at `ER-ARTICLE` because appending three line-ending rules at the repository root changed an input still required by the R28 reconstruction. The failure was a correct rejection of changed bytes. I restored the original root file, retained its archived copy and placed the new rules only under the three R30 project directories. The cumulative inventory includes those local rules. Both previous-edition restorations were rerun against their original digests. No signature, expected output or check in any earlier record was adjusted.
