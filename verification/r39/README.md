# Reproducing the common sizes, gaps and fourth moment edition

**K39 · 17 December 2026 UTC · [v1.35.0](../public/revisions.md#edition-v1-35-0)** · [Claims and sources](../phase-tests.md) · [Research](../../research/polynomial-density-hales-jewett/phase-root/log/RESEARCH.md) · [Findings](../../research/polynomial-density-hales-jewett/phase-root/log/FINDINGS.md)

## Starting with the tagged tree

**K39-1.** Use CPython 3.12.14 with assertions enabled and its standard library, from the root of a clean tree. The scripts target Python 3.11 and later. [The record](../evidence/v1.35.0.json) gives the input files except itself, exact commands, exit codes, normalized output and output digests for 192 checks. The first invocation below compares input hashes. The second also repeats the commands.

~~~sh
python3 -E -B -X utf8 scripts/protocol_a.py --hashes
python3 -E -B -X utf8 scripts/protocol_a.py
~~~

The affected checks can also be run separately.

~~~sh
python3 -E -B -X utf8 scripts/check_coverage.py
python3 -E -B -X utf8 scripts/check_previous_pairs.py
python3 -E -B -X utf8 scripts/check_scales.py
python3 -E -B -X utf8 scripts/check_scales_tests.py
~~~

**K39-2.** [Coverage](../../scripts/check_coverage.py) checks 1,377 registered research documents, 91 TeX and PDF pairs and 4,581 pages. [Restoration](../../scripts/check_previous_pairs.py) uses the [R38 receipt](../evidence/v1.34.0.json) at SHA-256 `54b6a8ec548496d94f6ffc06bee4ff3acf70e58c739419d13457d748da44d7bf`. It restores the 6,542 inputs in a temporary directory, using the [twelve earlier copies](previous/) for the edited central files, then reruns the earlier coverage and article checks and compares the outputs and hashes. The sharp-count diagnostics still run directly. The new article check also verifies the full set of changes against R38, including a deliberate name collision. This keeps the [earlier rotation ledger](../scales.md) separate from [the new one](../phase-tests.md).

## Working records and assemblies

**K39-3.** [The new comparison](../../scripts/check_scales.py) matches all 2,394 earlier files in [the project](../../research/polynomial-density-hales-jewett/) against the R38 inventory. The [415 additions](research.sha256) include 85 Markdown documents. Each row in the [historical index](bindings.tsv) gives the manifest, row number, SHA-256, name at the time and location of the retained copy. The comparison reads 805 such rows in 51 records, checking local bytes for 804. For the `PR-P` row it checks the metadata of [Protocol A](https://github.com/elliotglazer/protocols/blob/ed51f74964c5fcddeb6ce0c517c1c1c4937b332a/Protocol_A.md) as previously read. No download is needed. For example, the two checkout paths in [F-10's input list](../../research/polynomial-density-hales-jewett/phase-audit/fifths/notes/inputs-02.sha256) identify the R37 and R38 papers by the hashes of the same research copies that the article comparison checks. Use the historical index in the release layout instead of expecting a second checkout beside the project. Different paths for identical files allow earlier readings to be reconstructed without overwriting subsequent corrections. The two preliminary weight revisions have full matching article digests. The [early sparse-module reconstruction](../../research/polynomial-density-hales-jewett/phase-ordered/log/drafts/01/sparse-provenance.md) is supported only by a recorded eight-character prefix and the later text. The check verifies the stated edits and that prefix. The articles use the full successor text.

**K39-4.** To reassemble the sources separately, start at the root and run

~~~sh
(
  cd research/polynomial-density-hales-jewett/phase-root/log
  for name in scales gaps fifths
  do
    python3 -I -B -X utf8 assemble.py "$name" --check "drafts/04/$name"
  done
)
~~~

The [assembler](../../research/polynomial-density-hales-jewett/phase-root/log/assemble.py) registers the [prior printed numbers](../../research/polynomial-density-hales-jewett/phase-root/log/pairs.tsv), removes trailing whitespace from each module, converts earlier label names inside citations, joins modules by blank lines and terminates the paper by a newline. It compares the actual TeX, the ordered input hashes and the line and citation maps. The [combined check](../../scripts/check_scales.py) separately joins each of twelve integrated texts at its own snapshot with 246 total number substitutions. It compares all 180 R38 reference locations with TeX, checks four cited R37 locations, tests printed labels against the new source lines and visits the relative Markdown targets. Controls include a repeated path, different digest, binding outside the inventory, wrong hash, incorrect reconstruction, omitted module, altered final line, missing reading, relocated label, missing external annotation, nonexistent heading, invalid line and path outside the repository. These checks test assembly and consistency. The [mathematical comparisons](../phase-tests.md) verify the actual applications.

| Source | Lines | Modules | Labels | Internal reference commands | Citations |
| --- | ---: | ---: | ---: | ---: | ---: |
| [Sizes](../../releases/v1.35.0/scales.tex) | 4,335 | 25 | 115 | 249 | 28 |
| [Gaps](../../releases/v1.35.0/gaps.tex) | 1,317 | 6 | 33 | 61 | 18 |
| [Fourth moments](../../releases/v1.35.0/fifths.tex) | 2,106 | 13 | 54 | 102 | 24 |

## Finite diagnostics

**K39-5.** [The comparison driver](../../scripts/check_scales_tests.py) fixes the scripts, working directories, flags and 36 expected output files. It uses `-B -X utf8` with `-I` or, for the listed local imports, `-E -s`. Run from the program directory, except for the three additional fourth moment tests and the checks named `pins` and `order`, which run from its parent. It requires zero exit, empty standard error and equality after CRLF normalization. Three altered outputs must fail. The test data are given in the files. The results are finite controls on calculations, with the large-parameter assertions proved on paper.

* **K39-5a.** The integrating author's [rational calculations](../../research/polynomial-density-hales-jewett/phase-root/log/checks/sizes.py) cover [8,072 disk points with multiplicity](../../research/polynomial-density-hales-jewett/phase-root/log/checks/sizes.out), 40,328 dyadic tests, 132 biased convolutions, 2,921 overlap estimates, the weighted minimum, 6,336 isotropic pairs and the binary cubic equality counts. [The example check](../../research/polynomial-density-hales-jewett/phase-root/log/checks/extreme.py) tests [608 paired labels and 104 sign averages](../../research/polynomial-density-hales-jewett/phase-root/log/checks/extreme.out) with insufficient frequency and duplicate controls.
* **K39-5b.** The [finite estimates](../../research/polynomial-density-hales-jewett/phase-audit/log/TESTS.md), [product tests and selector](../../research/polynomial-density-hales-jewett/phase-review/log/review/controls.md), [row approximations](../../research/polynomial-density-hales-jewett/phase-weighted/log/checks/diagnostics.md) and [prediction checks](../../research/polynomial-density-hales-jewett/phase-symmetric/log/TESTS.md) include an exterior-law distinction, the secant exponent, conjugation and moment signs, two versions of the mixed-order path test, the joint sample, finite urn, rounding, rank and interpolation. Replaying the [scoped D01 comparison](../../research/polynomial-density-hales-jewett/phase-review/log/results/assembly.txt) verifies the earlier reading separately.
* **K39-5c.** [Finite phase classes](../../research/polynomial-density-hales-jewett/phase-bias/log/RECORD.md) include 118,928 normalized tables with repeated lower degrees. [Derivative, projection and input controls](../../research/polynomial-density-hales-jewett/phase-gram/log/checks/README.md) check the scalar in the new derivative law, the maximal toggle, exact degree and trace calculations, and the relation to the earlier sources.
* **K39-5d.** [Fourth moments](../../research/polynomial-density-hales-jewett/phase-ordered/log/checks/ledger.md), [wave tests](../../research/polynomial-density-hales-jewett/phase-walsh/log/checks/README.md), [weights](../../research/polynomial-density-hales-jewett/phase-bias/log/checks/weights.txt) and [additional author controls](../../research/polynomial-density-hales-jewett/phase-audit/fifths/LEDGER.md) cover isotropic tuples, rectangle splitting, scalar multiples, the full sign law, covariance, affine binary fibers and small groups. The additional computations show, among other adverse cases, that the same pair data can permit fourth moments 40 and 64 and that a proposed universal gain $1/6$ fails at cyclic order four.

## Optional print comparison

**K39-6.** The [print driver](../../scripts/print_r39.py) uses [the R32 routine](../../scripts/print_r32.py), Tectonic 0.17.0 and the [recorded versions](print/versions.txt). The offline option assumes a populated Tectonic cache. Fonts, bundle and renderer can change this optional comparison. With the same environment, run

~~~sh
out=$(mktemp -d)
python3 -E -B -X utf8 scripts/print_r39.py "$out" --gallery --offline > "$out/report"
tail -n +2 "$out/report" | diff -u verification/r39/print/build.tsv -
for name in scales gaps fifths
do
  diff -u "verification/r39/print/$name.tsv" "$out/$name.tsv"
  diff -u "verification/r39/print/$name-urls.tsv" "$out/$name-urls.tsv"
done
~~~

[The recorded result](print/build.tsv) compares all 88 rendered pages at scale 1.5. The three articles have 299, 85 and 138 internal jumps respectively. There are nine web annotations for two destinations, since some references wrap. The least margins in pixels in the reported order are 116, 80, 115 and 66. The final four sheets of page images were inspected in the [assembly review](../../research/polynomial-density-hales-jewett/phase-root/log/notes/final.md).
