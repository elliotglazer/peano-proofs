# Reproducing R29

[Article record](../abc.md) · [Handoff](../../research/abc/RESEARCH.md) · [Files](../abc-files.json) · [Examples](../../research/abc/checks/diagnostics.md) · [Detailed source roles](../../research/abc/checks/inputs.md) · [Release evidence](../evidence/v1.25.0.json)

## Offline replay

Use an unmodified tree at [v1.25.0](../public/revisions.md#edition-v1-25-0), LF line endings and Python 3.11 or later with assertions enabled. The standard library suffices. Run at the repository root.

~~~sh
python3 -B -X utf8 scripts/protocol_a.py --hashes
python3 -B -X utf8 scripts/protocol_a.py
~~~

The [driver](../../scripts/protocol_a.py) checks the file set, including the earlier evidence, then runs its fixed commands and compares normalized output. Its record excludes itself as a JSON input and includes the program. The [edition check](../../scripts/check_coverage.py) counts 66 papers and checks the surviving prior bytes. Three commands concern the abc article directly.

~~~sh
python3 -E -B -X utf8 research/abc/checks/test_transport.py
python3 -E -B -X utf8 research/abc/combine.py --verify releases/v1.25.0/abc.tex
python3 -E -B -X utf8 scripts/check_abc.py
~~~

The [diagnostics](../../research/abc/checks/diagnostics.md) give the finite rings, sampling data, changes of basis, controls for common witnesses and other examples. The [article checker](../../scripts/check_abc.py) also regenerates the two texts from the modules, checks the intermediate change to the gluing argument, compares the earlier assessment prefix and checks the exact example output. It rejects an earlier paper substituted for the current one, a wrong intermediate, a missing module, mismatched version hashes and an appended comment in the external assembly check. Its local link test checks paths and numerical line links. It does not test prose anchors, network availability or the record being generated.

The portable [R28 check](../../scripts/check_previous_erh.py) uses [the original record](../evidence/v1.24.0.json), with SHA-256 `ec5a56d47e608f0aef531a2113be17579f1d50b22ced2bd5de97380e8afad8b4`, from [the prior edition](../public/revisions.md#entry-bd42e48ef8c78). It reconstructs the 1,018 input files, using [13 exact prior versions](previous/) where the path has changed. These include the working note about Artin and abc, subsequently enlarged on the main branch. It compares that edition's coverage and ERH article checks to the original outputs. The driver still runs the [R27 replay](../../scripts/check_previous_schanuel.py). The [R28 archive limitations](../erh/versions.md) still apply. The present archive carries the intervening [Artin note](../../research/erh/notes/artin-abc-pa-endpoints-2026-12-17.md) and [Euler cone note](../../research/308-audit-euler-cone-restriction-2026-12-17.md) forward without extending the verdict to their other questions.

## External comparison

The [source index](sources.json) records source file bytes by SHA-256, Git object names for linked directories and line locators. For the latter, split the text into lines, take the inclusive one-based range and include one LF after each selected line. The index also records the corrected end line for the [historical note](../../research/abc/drafts/alpoge-criterion.md). See [ABC-F08](../../research/abc/FINDINGS.md) and the [current note](../../research/abc/notes/alpoge-criterion.md). Directory object names record provenance. The portable check of an optional directory verifies presence, leaving file comparison to the listed individual entries.

Use working trees of [OpenAI math](https://github.com/openai/math/tree/d8a83e95f2784780115951f4e26343f0de305676) and the [readable Alpöge, Anonymous and Claude project](https://github.com/AndrewVSutherland/alpoge-anon-claude/tree/91ea0fd91b5fa65ae27c3b5a743ea0b3a856fb14) with the files in the index, and [the protocol file](https://github.com/elliotglazer/protocols/blob/ed51f74964c5fcddeb6ce0c517c1c1c4937b332a/Protocol_A.md). Set the first two variables below to the respective roots and the third to the protocol file. No downloaded code is executed.

~~~sh
python3 -B -X utf8 scripts/check_abc.py --math "$MATH" --alpoge "$ALPOGE" --protocol "$PROTOCOL"
~~~

This comparison was part of preparing the edition. Without the optional arguments only prior Peano source bytes, the recorded inventory and internal claim and citation references are checked. The optional run rescans the pinned import closure, with 783 modules and 6,845,069 bytes, and compares its [summary](../../research/abc/checks/source-output.txt) and the full sorted list. Both runs reject a moving branch in a source link, a path leaving the tree and two invalid line intervals. The index and the scan are inspection aids. They do not identify which declarations are logically necessary. See the [source applications](../../research/abc/checks/inputs.md) for that assessment.

## Paper and print comparison

[TeX](../../releases/v1.25.0/abc.tex) is standalone. Copy it to a fresh empty directory and run there with Tectonic 0.17.0 and an available default bundle.

~~~sh
tectonic --keep-logs abc.tex
~~~

The author used the cached bundle and `-C`. The clean build gave 50 pages, no reported missing glyphs, unresolved references or overfull boxes. An additional rendering check compared every page with the [archived print](../../releases/v1.25.0/abc.pdf), SHA-256 `afaea2500ae4b1de4a2be8878da5406d4056c9b74cc5d84deb212f21de504ade`. The RGB pixel arrays at scale 1.5 matched using pypdfium2 5.13.0 with PDFium 153.0.7999.0. Their concatenation in page order has SHA-256 `488ed801a961803bebfbf26a090077accb60bb3caba5ee8d27e1300bccad71cb` on this build. For this optional diagnostic install pypdfium2 and Pillow and run in the clean build directory.

~~~python
from hashlib import sha256
import pypdfium2
pdf = pypdfium2.PdfDocument("abc.pdf")
h = sha256()
for page in pdf:
    h.update(page.render(scale=1.5).to_pil().convert("RGB").tobytes())
print(len(pdf), h.hexdigest())
~~~

PDF metadata and renderer details may differ between builds. No print, source comparison or sample calculation establishes a universal claim. The proofs and their [mathematical checks](../../research/abc/VERIFICATION.md) carry that responsibility.
