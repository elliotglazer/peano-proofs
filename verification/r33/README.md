# Reproducing the uniform PL edition

**R33-K1 · 17 December 2026 UTC.** [Tag v1.29.0](../public/revisions.md#edition-v1-29-0) · [Article](../../releases/v1.29.0/pl-spheres.pdf) · [Claim ledger](../pl-spheres.md) · [Research guide](../../research/pl-spheres/RESEARCH.md) · [Evidence](../evidence/v1.29.0.json)

The PL argument uses no indispensable numerical experiment. Its quantitative examples and deliberate errors test conventions, constants, incidence checks and assembly. They cannot prove the universal geometric or logical assertions. The earlier articles keep their own computation scopes, including essential certificates where identified. All commands here start from a clean copy of this tag. Keep build output outside the copy and leave Python assertions enabled.

## Recorded checks

Use CPython 3.11 or newer, standard library. The recorded run used CPython 3.12.14. To compare the file inventory, then reproduce the command list and its output, run

~~~sh
python3 -E -B -X utf8 scripts/protocol_a.py --hashes
python3 -E -B -X utf8 scripts/protocol_a.py
~~~

The 180 entries include the earlier underlying computations, the cumulative coverage check, a restoration of the previous integrated inventory, and the two new PL commands. The [driver](../../scripts/protocol_a.py) checks SHA-256 of file bytes before and after a full replay. The JSON record excludes itself and has its own identity in the tagged Git tree. Its command rows store the command, normalized output, exit status and output hash. Do not use the recording option on a release.

For the changed coverage and PL checks alone use

~~~sh
python3 -E -B -X utf8 scripts/check_coverage.py
python3 -E -B -X utf8 scripts/check_previous_integration.py
python3 -E -B -X utf8 research/pl-spheres/join/assemble.py --verify releases/v1.29.0/pl-spheres.tex
python3 -E -B -X utf8 scripts/check_spheres.py
~~~

* **R33-K2.** [Restoration](../../scripts/check_previous_integration.py) verifies all 3,510 [R32 inputs](../evidence/v1.28.0.json) in a temporary directory. The 12 changed paths use [byte copies](previous) of their earlier versions. The v1.28.0 evidence digest is `608e781f005fa9966b58ed08369f0e0169a3bad55d08b8fd9c93209b9d2c5744`. Both previous coverage and integrated inventory outputs must agree. The current [coverage check](../../scripts/check_coverage.py) also checks the 81 unchanged pairs, the additional PL pair, earlier evidence, table counts and current claims and note links. The total is 82 article editions with 3,539 pages. The 847 rows in [the research index](../origins.md) include 101 PL Markdown entries.
* **R33-K3.** [The assembly](../../research/pl-spheres/join/assemble.py) verifies the four frozen input inventories, agreement of the common files, the 42 parts, the 13 unique local edits, the converted references and the single source. The [map](../../research/pl-spheres/join/drafts/02/pl-spheres.tsv) records the line ranges and SHA-256 values before and after editing. [The article checker](../../scripts/check_spheres.py) reproduces the map, the saved source and the final pair. It checks the [research manifest](../../research/pl-spheres/SHA256SUMS), nested inventories and review bindings. For the historical `CORE.sha256` tables use C01 for the A1 coding and limits chapters, C02 for the A2 limits and C03 for A3 transfer. The starting record in the low second reading also uses C03 transfer. These lookups recover the old file identities and leave all reviews exactly as written.
* **R33-K4.** The same checker runs the explicit list of 27 programs in their respective directories and compares the saved outputs. It checks the interpreter header separately in the geometry diagnostics at five. See [PL-C09](../../research/pl-spheres/core/VERIFICATION.md), [jets and domains](../../research/pl-spheres/core-second/diagnostics.md), [predicates](../../research/pl-spheres/predicate-audit/CONTROLS.md), [lower calculations](../../research/pl-spheres/low/checks/TESTS.md), [Ricci and cut tests](../../research/pl-spheres/low-ricci/CHECKS.md), [topological cases](../../research/pl-spheres/low-topology/CHECKS.md), [width](../../research/pl-spheres/width-review/CHECKS.md), [higher moves](../../research/pl-spheres/high/VERIFICATION.md), [higher incidences](../../research/pl-spheres/high-uniform/README.md), [diagram enumeration](../../research/pl-spheres/high/five-work/CHECKS.md), [fixed comparisons](../../research/pl-spheres/high-fixed-review/RESEARCH.md), [surgery controls](../../research/pl-spheres/five-skeptical/RESEARCH.md) and [the final join](../../research/pl-spheres/width-review/assembly/RESEARCH.md). The two-node filter has two distinct generators. The older three TeX builds and the auxiliary-label test at F4 were also repeated separately according to C2 of the diagram instructions. No program supplies all the fixed homotopy witnesses. Their finite-witness arguments and generation procedures are in §§27 and 29.
* **R33-K5.** Negative tests include a repeated source row, a path outside the permitted tree, a changed source-map digest, a changed diagnostic output and omissions from the label and source lists. The consumer test also redirects real higher-dimensional references to incorrect existing targets in J1 and J2. The restored navigation tests reject a path outside the tree, an invalid source line and a missing heading. These controls check only those failure modes.

## Print check

**R33-K6.** The [build report](print/build.tsv) records the source and PDF hashes, number of pages, locations of ink relative to page edges, and the SHA-256 of the stream of rendered RGB pixels. [Label destinations](print/labels.tsv), [external link annotations](print/urls.tsv) and the [deduplicated inventory](print/sources.tsv) bind all 166 labels, 490 internal jumps and 28 web links to 26 distinct targets. The author comparison checked all 129 rendered pages against a rebuild. The page overview was also inspected for clipping, unintended breaks and missing material.

To repeat this optional check, use Tectonic 0.17.0 with its TeX bundle, the [listed Python packages](print/versions.txt), and the two scripts [print_r33.py](../../scripts/print_r33.py) and [print_r32.py](../../scripts/print_r32.py). Use an empty external path for the report. For example, with the bundle already cached, run

~~~sh
out=$(mktemp -d)
python3 -E -B -X utf8 scripts/print_r33.py "$out" --gallery --offline > "$out/report"
tail -n +2 "$out/report" | cmp - verification/r33/print/build.tsv
cmp "$out/pl-spheres.tsv" verification/r33/print/labels.tsv
cmp "$out/pl-spheres-urls.tsv" verification/r33/print/urls.tsv
~~~

The print script sets `SOURCE_DATE_EPOCH=1797490800` and accepts `--cache` for a chosen Tectonic cache. Omit `--offline` if a fresh bundle is needed. The graphic comparison uses scale 1.5. A different engine, bundle, font or renderer can affect the result. The standard-library evidence checks consistency of the saved report and release inputs. The optional print run itself performs the raster and link comparison.

