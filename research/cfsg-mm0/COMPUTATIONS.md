# Reproducing the paper and its proof files

Use the [tagged checkout](https://github.com/elliotglazer/peano-proofs/tree/public-v1.41.0/releases/cfsg-v2.0.0) with both research directories and both manuscript directories present. Run at the root of the research archive. The [driver](replay.py) never downloads software. Turn on Python assertions. For the recorded runs the host was arm64 macOS, with CPython 3.12.14, Git 2.39.5, ripgrep 16.0.0, Apple clang 17.0.0, Node.js 24.24.0 for the second verifier and Tectonic 0.17.0. The PDF check used pypdf 6.21.4, pypdfium2 5.13.0 and Pillow 13.0.0.

~~~sh
python3 -E -B -X utf8 -u research/cfsg-mm0/replay.py
~~~

This self-contained check needs only Python's standard library for the numerical and structural work. It compares the checked-in proof bytes but cannot replace running an external verifier. For the full replay set four absolute paths per the [source ledger](SOURCES.md). The first two require the Axiom and Tau Ceti checkouts with the pinned Git objects. The third may contain just the [five mathlib files](../cfsg-isigma1/editor/mathlib.tsv) at their original paths. The fourth is a checkout of digama0/mm0 at the recorded revision. A case-sensitive volume is preferable for Axiom. Two pairs of unrelated Baby Monster binary paths collide on the author's case-insensitive volume. All tracked Lean file contents were compared with the pinned objects. There was no Lean build or binary-data verification.

~~~sh
python3 -E -B -X utf8 -u research/cfsg-mm0/replay.py \
  --sources "$CFSG" "$TAU" "$MATHLIB" --mm0 "$MM" \
  --survey --pdf --history --js
~~~

The full lexical rescan requires the source paths. The optional second binary check (--js) requires the MM0 path and Node.js. The optional `--history` check compares linked files with their Git objects at `public-v1.41.0`. A source archive suffices for the local edition checks. The PDF check needs the renderer versions above to match the recorded receipts exactly. The verifier option compiles the pinned C files from their Git objects in a temporary directory. The two builds use the ordinary parser-enabled checker and its high-water counters. The public revision guide identifies the earlier mathematical readings. Other context links, DOI resolution and publication checks are not network operations of the driver.

## Evidence used in the proofs and the roadmap

**E1 · Integrity and assembly.** [SHA256SUMS](SHA256SUMS) covers the entire new research folder except the manifest itself and incidental system or Python cache files. It also covers the two release files. The Git tag binds the manifest and records the root indexes. The driver checks both file membership and digest before executing the proof tests, compares [assembly](assemble.py) with the standalone TeX, and requires one unchanged copy of each complete inherited section 02 through 20. The earlier evidence retains its own manifest. The driver resolves local links, including their spelling, and checks source revision identifiers. With source paths it compares the corresponding files with their Git blob identifiers and checks the given line ranges. The source ledger supplies the mathematical comparison. A file name, digest or line count could not supply that comparison.

**E2 · Presentation data.** [Guide and individual commands](catalogue/README.md), [extractor](catalogue/extract.py), [26 lists](catalogue/words.json). With the Tau Ceti checkout the driver compiles the signed words from the pinned Git objects, compares the bytes, and checks the included [license](catalogue/LICENSE). The conditions in S3 of [the source ledger](SOURCES.md) identify the operators and the exceptional enumerations. The compiler is specific to that revision. This fixes the data used by §§3 and 7 without trusting the names or inferring the orders of the groups.

**E3 · Word identities.** Given the lists and the [124 sparse rows](catalogue/inverses.jsonl), the [separate checker](catalogue/verify.py) establishes the unit row combinations over the integers and equality of the freely reduced products of commutators. [Results](catalogue/verify.txt) give 707 words of total length 8,422 and 836 nonzero coefficients, largest absolute value 18. The longest balanced word before reduction has 598 letters. At most 94 pairs are used per generator. This proves the finite calculations consumed by V6.3. The program rejects a changed coefficient with nonzero exponent contribution and a flipped target at every generator. The [search](catalogue/find.py) reproduces the sparse rows. [Two other objectives](catalogue/trials/compare.py) and [their results](catalogue/trials/compare.txt) are exploratory. Neither the search nor any optimality assertion enters the proof.

**E4 · Inherited computations.** The driver runs the [original replay](../cfsg-isigma1/replay.py) with matching source, survey and rendering options. The [original computation register](../cfsg-isigma1/COMPUTATIONS.md) specifies the essential exact calculations, mutations, auxiliary tests and versions. See V7 for the numbering in this paper. These checks include the adjoint $E_7$ matrices, the exceptional and half-Frobenius maps and the lower bounds used in constructing the Lie candidates. They apply at their stated hypotheses. The old 46-page edition remains independently reproducible. The full run compares 293 cited source files and the earlier range and identifier tables.

**E5 · Two MM0 proofs.** Follow the [compiler and replay instructions](proof/README.md). The driver builds both C checkers from the pinned tree. On the stated host each build emitted 24 warning lines, concerning diagnostic formatting and linker alignment. The builds used the source as distributed. With the ordinary checker, the [first replay](proof/replay.txt) accepts the 10,693-byte file and rejects nine damaged pairs. The [second replay](proof/rank.txt) accepts the 46,691-byte file and rejects twelve damaged pairs. The files share the result on addition. [First](proof/size.txt) and [second](proof/rank-size.txt) occupancy measurements use the same specifications and three treatments of proof sharing. The stack and heap counts are implementation measurements. The command without the verifier option compares the regenerated files and application counts only. §28 interprets the 30 common rules and the 31 additions, including the syntactic check on induction. A checker returning success does not establish the admissibility of the rules.

**E5a · Second binary verifier.** The [MM0-JS test](proof/second.mjs) processes the very same binaries that reached the C checker under the original two specifications. [The output](proof/second.txt) records acceptance of the originals with 53 and 86 declarations respectively, and rejection of all 15 damaged binaries. Six text-only alterations are outside the scope of a binary verifier. The [instructions](proof/README.md) give the pinned tree, invocation, temporary files and TypeScript loader. This comparison requires neither a change to the proof objects nor a change to any theorem statement.

**E6 · Statement and example tests.** The [formula reader](tests/contracts.py) checks the actual binders, rank direction, fourteen premises and conclusion, then the case split on 8,192 Boolean assignments. [Results](tests/contracts.txt) concern propositional flags left free of mathematical constraints. [Mask checks](tests/masks.py) compare the two input trees and the literal conclusions with [small examples](tests/masks.txt). [Input evaluation](tests/input.py) includes corrupted tables and ranks in its [output](tests/input.txt). The [group tests](tests/groups.py) cover [14 groups through order 120](tests/groups.txt), with both ordinary and central extensions and pullbacks of sections. The [lift checker](tests/lifts.py) verifies all sixteen transitions of the three-point example and rejects the false or missing lifts listed in its [receipt](tests/lifts.txt). The [layer tests](tests/layers.py) and [receipt](tests/layers.txt) exercise 4,672 systems, including 132 errors after omitting the power in §18.2. They also test one small Sylow tower and a delayed rank increase. Except for the individual examples these are controls on the definitions. The universal arguments are in the manuscript.

**E7 · Branch import counts.** [Program](tests/branches.py), [results](tests/branches.txt). The survey option reads the tracked Lean files at the Axiom revision and compares them to their Git identifiers. It computes nine local reachability sets from the roots listed in the paper. Their sizes sum to 632,207. Their union has 226,258 files, with 188,257 reached at least twice. This quantifies overlap of file imports. It does not measure how many particular declarations a proof needs or how long their arithmetic proofs will be.

**E8 · Display and consistency.** The [edition test](tests/edition.py) compares the numerical tables for the 26 presentations, nine import roots, proof sizes and sharing counts against their records. With the PDF option it also compares the set of external actions in the PDF with the destinations in the TeX. The [renderer](../cfsg-isigma1/editor/pdf-check.py) checks all pages and internal links. The [receipt](tests/pdf.txt) records 78 pages, 272 named destinations, 287 internal links and 146 distinct HTTPS destinations. It does not fetch external sites.

## Rebuilding the manuscript

Run from the root with Tectonic 0.17.0 and the required fonts and TeX packages cached. The manuscript is self-contained. The first comparison tests the assembler. To build from the release TeX alone, copy that file to the empty directory in place of the assembly step.

~~~sh
set -eu
path="$PWD/releases/cfsg-v2.0.0"
out=$(mktemp -d)
python3 -E -B -X utf8 research/cfsg-mm0/assemble.py > "$out/cfsg.tex"
cmp "$out/cfsg.tex" "$path/cfsg.tex"
(cd "$out" && LC_ALL=C SOURCE_DATE_EPOCH=1797578400 tectonic -C --keep-logs --keep-intermediates cfsg.tex)
cmp "$out/cfsg.pdf" "$path/cfsg.pdf"
~~~

The clean build with the same cache matched both files exactly. The TeX log had no unresolved references, overfull or underfull boxes. Changing the engine, fonts or package versions can change the PDF. The mathematical record uses exact integers, finite words and finite fields. Software used for source transcription, computation, verification and display has not itself been formally verified in this project.
