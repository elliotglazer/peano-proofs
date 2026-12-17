# Replaying the two square articles

**R34-K1 · 17 December 2026 UTC.** [Edition](../public/revisions.md#edition-v1-30-0) · [Claims](../ordered-squares.md) · [Authors' files](../../research/polynomial-density-hales-jewett/RESEARCH.md) · [Recorded checks](../evidence/v1.30.0.json)

No finite example or external computer result is used as a premise in the new all-density proofs. The two finite computations that test the earlier $47/100$ example have a separate, explicitly limited scope below. Earlier proof certificates retain their original scope.

## Standard-library verification

Start at the root of a clean copy of the tag. Keep generated output outside the copy. Use CPython 3.11 or later with assertions enabled. The author runs used CPython 3.12.14. The full replay can take tens of minutes.

~~~sh
python3 -E -B -X utf8 scripts/protocol_a.py --hashes
python3 -E -B -X utf8 scripts/protocol_a.py
~~~

The [replay](../../scripts/protocol_a.py) checks the bytes of every file other than the current evidence file, executes the 182 fixed commands and verifies the recorded results, including the earlier computations. The tag binds the evidence itself. The following commands exercise the new work and the immediately affected inventories separately.

~~~sh
python3 -E -B -X utf8 scripts/check_coverage.py
python3 -E -B -X utf8 scripts/check_previous_spheres.py
python3 -E -B -X utf8 scripts/check_squares.py --article
python3 -E -B -X utf8 scripts/check_squares.py --diagnostics
~~~

* **K1a · Scope.** [Coverage](../../scripts/check_coverage.py) accounts for 84 article editions, 3,665 pages and 948 documents in the working register. The 101 square documents include the 11 inherited ones. Earlier historical material and the seven separate Smith–Toda reviews have their own accounting. [The R33 check](../../scripts/check_previous_spheres.py) reconstructs all 4,026 input bytestrings by SHA-256, using the 12 earlier versions under [previous](previous/) and unchanged files elsewhere. It reruns coverage and PL checks against the exact R33 record. The PL assembly itself still runs on the current tree.
* **K1b · Source and print identity.** [The R34 check](../../scripts/check_squares.py) verifies the [470-entry inventory](../../research/polynomial-density-hales-jewett/SHA256SUMS), 51 lists and 1,252 file uses in total. Twelve earlier bindings use five preserved source files. The checker invokes the two fixed TeX generators, verifies 23 ranges of the [binary map](../../research/polynomial-density-hales-jewett/join/drafts/02/ordered-squares.tsv) and [the ten additive parts and wrapper](../../research/polynomial-density-hales-jewett/arithmetic/drafts/06/paired.tsv), and checks the clean copy against the three-line editorial change. It verifies the label positions and printed web references, scans Markdown destinations and rejects altered evidence. The six occurrences of a bracketed subscript applied to an argument in [HE-14](../../research/polynomial-density-hales-jewett/bridge-energy/conditioning.md) are mathematical notation. Absolute web addresses are checked against the stated pins separately from local navigation.
* **K1c · Diagnostics.** The same checker runs 22 fixed programs once and three more in ordinary and optimized mode and compares the outputs, including a deliberate mismatch. These examples test exact arithmetic, paired endpoints, failed extensions and special cases. The script gives the invocation of each file, and the [research manifest](../../research/polynomial-density-hales-jewett/SHA256SUMS) binds their sources and outputs. For the additional interpretation and controls use the records below.

| Checks | What they test |
| --- | --- |
| [Initial binary](../../research/polynomial-density-hales-jewett/pilot-audit/finite.md) and [earlier and current samplers](../../research/polynomial-density-hales-jewett/price/checks/replay.md) | Small ordered and symmetric models, effects and prediction, all cube subsets and sign choices, changed multipliers, multiple-block means and clipping. |
| [Cube control](../../research/polynomial-density-hales-jewett/root/checks/cubes.py) and [orbit control](../../research/polynomial-density-hales-jewett/root/checks/orbits.py) | The [development note](../../research/polynomial-density-hales-jewett/root/notes/separation.md) explains the anchor refinements, 2,112 failures of pointwise clipping in 6,144 rooted charts and all 405 perturbed energy comparisons. |
| [Additive controls](../../research/polynomial-density-hales-jewett/arithmetic/checks/finite.md) and [version comparison](../../research/polynomial-density-hales-jewett/arithmetic/checks/assembly.md) | Projection, parity, image and rectangle comparisons. Recovery of all embedded parts and drivers of additive versions 04, 05 and 06. |
| [Obstruction and Weyl controls](../../research/polynomial-density-hales-jewett/bridge-energy/README.md), [joined sample](../../research/polynomial-density-hales-jewett/bridge-join/README.md) and [transfer](../../research/polynomial-density-hales-jewett/bridge/RESEARCH.md) | False simultaneous extensions, marked contractions, finite powers and reassembly of the short transfer argument. |
| [Subgroups and atoms](../../research/polynomial-density-hales-jewett/rank-recurrence/TESTS.md), [selection](../../research/polynomial-density-hales-jewett/rank-recurrence/joins/REVIEW.md), [moments](../../research/polynomial-density-hales-jewett/moments/README.md) and [loops](../../research/polynomial-density-hales-jewett/loops/RESEARCH.md) | Composite groups, binomial terms, coset shifts, complete image requirement, marked counts, subgroup contractions, sign and variance errors. |

## Earlier 47 percent example

**K1d.** The [received proof](../../research/polynomial-density-hales-jewett/ordered-square-047-2026-12-17.md) separates a spare diagonal lift and an ordered symmetry mask. At density $47/100$ a 5-clique in any of three pools provides a graph on $2^{15}$ vertices. An independent set in its product with the spare bit projects injectively to a bipartite induced graph, hence misses a vertex from each disjoint odd cycle. For the 42-site pools the second moment bound on failure in one pool is $136998/987666$. On total failure one still has density at most $1/2$. See also [the previous replay](../r32/README.md#hj-32-ordered-binary-squares).

[The new Python implementation](../../research/polynomial-density-hales-jewett/root/checks/packing.py) uses the original seed and bit order. Its checker infers each square from the changed diagonal, verifies both directions, tests vertex disjointness, and checks the final comparison over the integers. It rejects five bad cases including a nonconstant change and too few cycles. See [the results](../../research/polynomial-density-hales-jewett/root/checks/packing.out). The [original script](../../research/polynomial-density-hales-jewett/replay-ordered-square-047.js) uses a list of all masks. The author also replayed it with Node v24.24.0 and [this suffix](../../research/polynomial-density-hales-jewett/root/checks/digest.js). From the root one can repeat that optional check by running

~~~sh
cd research/polynomial-density-hales-jewett
(cat replay-ordered-square-047.js && echo && cat root/checks/digest.js) | node | diff -u root/checks/digest.out -
~~~

The two lists have identical SHA-256 when each vertex in cycle order is written as two little-endian bytes. They contain 1,972 cycles on 13,804 distinct vertices. The [recorded Node output](../../research/polynomial-density-hales-jewett/root/checks/digest.out) is compared with the fresh Python digest in the standard-library replay. The pilot bound at $N=127$ is separate from the PA proofs at arbitrary density.

## Optional print comparison

**K1e.** Both final papers were recompiled and compared to the copies distributed here. [The report](print/build.tsv) gives the SHA-256 of TeX, PDF and rendered output and the minimum margins. [The label table](print/labels.tsv) links the 209 labels to their source line, print number and PDF target. There are 438 internal jumps and [eight web link annotations](print/urls.tsv) at three distinct destinations. The sources of ideas are the two pinned preprints and the pinned project note under [B1–B9 and A1–A4](../ordered-squares.md). Repeated PDF annotations can arise from line breaks.

Use Tectonic 0.17.0 with a populated bundle cache and [the reported Python packages](print/versions.txt). [The driver](../../scripts/print_r34.py) uses [the earlier renderer](../../scripts/print_r32.py), sets `SOURCE_DATE_EPOCH=1797490800` and compares each page at scale 1.5. From the root run

~~~sh
out=$(mktemp -d)
python3 -E -B -X utf8 scripts/print_r34.py "$out" --gallery --offline > "$out/report"
tail -n +2 "$out/report" | diff -u verification/r34/print/build.tsv -
(cat "$out/ordered-squares.tsv" && tail -n +2 "$out/paired.tsv") | diff -u verification/r34/print/labels.tsv -
(cat "$out/ordered-squares-urls.tsv" && tail -n +2 "$out/paired-urls.tsv") | diff -u verification/r34/print/urls.tsv -
~~~

Use `--cache` for an explicit cache directory and omit `--offline` if a new bundle is needed. Engine, renderer, fonts or bundle changes can affect the comparison. The author also inspected all six sheets covering 126 pages for layout. No blank page, broken local link, cropped display or unresolved reference was seen. A successful build does not assess the validity of a proof.
