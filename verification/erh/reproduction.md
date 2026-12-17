# Reproducing the R28 checks

[Verdict](../erh.md) · [Repository evidence](../evidence) · [ERH inputs](../erh-files.json) · [Sources](sources.md) · [Research guide](../../research/erh/continuation/RESEARCH.md)

## R28-K1. Offline replay

Use a clean v1.24.0 tree with LF line endings. From its root, with assertions enabled, run

~~~sh
python3 -B -X utf8 scripts/protocol_a.py --hashes
python3 -B -X utf8 scripts/protocol_a.py
~~~

The [driver](../../scripts/protocol_a.py) uses the standard library and requires Python 3.11 or later. The recording environment was CPython 3.12.14 on Darwin arm64. The full replay compares the files before and after running 155 fixed commands and compares each exit status, invocation and normalized output to the record. The file `verification/evidence/v1.24.0.json` omits its own digest. The driver normalizes separators, line endings, trailing whitespace and the timing and name conventions of unit tests. The saved commands and outputs are data. The code chooses which commands to execute. Do not record new evidence when checking an existing tag.

To isolate the new article and its direct predecessor, use

~~~sh
python3 -B -E -X utf8 scripts/check_coverage.py
python3 -B -E -X utf8 scripts/check_previous_schanuel.py
python3 -B -E -X utf8 scripts/check_erh.py
~~~

* [Coverage](../../scripts/check_coverage.py) checks the paper pairs, application registers and earlier digests. The two separately listed working notes have no new release verdict. The register checks include deliberately duplicated, missing and altered data.
* [R27 replay](../../scripts/check_previous_schanuel.py) takes the [v1.23.0 evidence](../evidence/v1.23.0.json) at a fixed SHA-256. It reconstitutes all 747 prior input files in a fresh temporary directory, using [14 original versions](previous) where a file has changed. It compares both the old coverage result and the Schanuel article check, including exact output, against that record. Use the R27 tag for a complete replay of the earlier edition. R28 preserves the old verdict and evidence.
* [Article check](../../scripts/check_erh.py) compares the [manifest](../erh-files.json) to the release files, reassembles the [20 modules](components.json) independently and with the [archived program](../../research/erh/continuation/combine.py), checks the 342 labels, 767 internal references and ten bibliography entries, and checks local Markdown file targets and line intervals. It also checks source identities available in the tree, [quoted passages](excerpts.json) and the [one documented gap](versions.md) in the historical digests. It reproduces the ten output files below. Invalid inputs include a changed digest, directory escape, duplicate label, missing reference, unknown citation, external TeX input, changed assembly, truncated PDF, reversed interval, out-of-range interval and floating source revision. Prose anchors and mathematical truth require separate inspection.

## R28-K2. Examples and deliberate failures

These tests illustrate particular proof steps and distinguish errors. **No finite example is used to infer the universal theorem.** The programs specify all their small inputs in the files below. The author replay also compared all ten outputs directly between CPython 3.9.6 and 3.12.14. The earlier interpreter suffices for these programs individually. Use the later interpreter for the evidence driver.

~~~sh
python3 -B -E -X utf8 research/erh/check.py
python3 -B -E -X utf8 research/erh/zero_test.py --self-test
for name in zero statement trace height clock activation continuation
do
    python3 -B -E -X utf8 "research/erh/continuation/checks/check_$name.py"
done
python3 -B -E -X utf8 scripts/check_erh_frobenius.py
~~~

| ID and program | Specification and bounds of the check | Saved result |
| --- | --- | --- |
| ER-WORKING · [original](../../research/erh/check.py), [earlier test](../../research/erh/zero_test.py) | The [working record](../../research/erh/COMPUTATIONS.md) and 35 checksums, earlier field and zero examples, 1,005 coefficient checks and 7,524 crossing entries. The reversed sign fails on 4,979 entries. The old zero program is also called directly. | [Working check](examples/seed.txt), [old zero](examples/old-zero.txt) |
| ER-ZERO · [program](../../research/erh/continuation/checks/check_zero.py) | [Record and rational arithmetic](../../research/erh/continuation/checks/zero-tests.md). Twenty-four malformed inputs, the rational example and a [3,447-bit quadratic example](examples/quadratic-hex.txt) with discriminants 20 and 5. Both full test comparisons reject. | [Output](examples/zero.txt) |
| ER-STATEMENT · [program](../../research/erh/continuation/checks/check_statement.py) | [Strict boundaries and the order](../../research/erh/continuation/checks/statement-tests.md). In the index-six example the power order has an ideal of index three and the full ring has none. Using that order multiplies the parameter $B$ by 36. The total error also has other terms. | [Output](examples/statement.txt) |
| ER-TRACE · [program](../../research/erh/continuation/checks/check_trace.py) | [Trace design](../../research/erh/continuation/checks/trace-tests.md). Includes 20,736 proposed memory traces, 6,565 terminal comparisons and 243 dyadic sums. The tied selector, free padding and nonintegral high part are among the negative controls. | [Output](examples/trace.txt) |
| ER-HEIGHT · [program](../../research/erh/continuation/checks/check_height.py) | [Parity and lift choices](../../research/erh/continuation/checks/height-tests.md). Tests 250 cuts and 65,536 pairs of signs and flips. Independent and tied choices have different second moments. Inconsistent resampling changes the trace. | [Output](examples/height.txt) |
| ER-CLOCK · [program](../../research/erh/continuation/checks/check_clock.py) | [Clock design](../../research/erh/continuation/checks/clock-tests.md). The ordered product agrees with 162 recurrence cases. The wrong inverse order loses a distinguished term. The three further small calculations record negative corrections. | [Output](examples/clock.txt) |
| ER-ACTIVATION · [program](../../research/erh/continuation/checks/check_activation.py) | [Local charge and mesh](../../research/erh/continuation/checks/activation-price.md). Tests 804 splitting coefficients, 3,120 diagonal coefficients, 2,048 translations and 30 grids. The unsummed comparisons and a shared translation expose failures. | [Output](examples/activation.txt) |
| ER-CONTINUATION · [program](../../research/erh/continuation/checks/check_continuation.py) | Standalone adaptation of the comparison in [ER-RF-AN9](../../research/erh/continuation/checks/continuation-referee.md), using the current zero program. The rational coefficient estimates agree on 240 comparisons. Omitting the factorial remainder changes 102. | [Output](examples/continuation.txt) |
| ER-FROBENIUS · [program](../../scripts/check_erh_frobenius.py) | [A second method of counting](frobenius.md). The 96 original and 32 additional comparisons agree with stable lattices. Four local fixed-space checks include a ramified prime. Using a power order in place of the maximal one changes two cases. | [Output](examples/frobenius.txt) |

## R28-K3. Source files outside the repository

For the optional full comparison supply the [math tree](https://github.com/openai/math/tree/d8a83e95f2784780115951f4e26343f0de305676) at exactly that revision, the Peano Git history including the review commits and the file [Protocol_A.md](https://github.com/elliotglazer/protocols/blob/ed51f74964c5fcddeb6ce0c517c1c1c4937b332a/Protocol_A.md). A checkout containing the files listed in [sources.json](sources.json) suffices for the math inputs. Set the three paths before running

~~~sh
python3 -B -E -X utf8 scripts/check_erh.py \
    --math "$MATH_ROOT" --peano-git "$PEANO_ROOT" --protocol "$PROTOCOL_A"
~~~

The check uses Git for the earlier Peano objects. It compares file lengths, SHA-256 and Git blob identities and the normalized inclusive LF intervals for cited passages. Directory identifiers are recorded from their trees. The default offline check can verify only the external bytes present unchanged in the release. See [the application ledger](sources.md) for what was read and used. The article does not require the user to run any external development.

## R28-K4. Typesetting and page integrity

The distributed [source](../../releases/v1.24.0/erh.tex) has no include files. Build in an empty directory with Tectonic 0.17.0. Use a populated package cache for the offline command below. A first build without a cache may require fetching packages. Set `BUILD` to a new directory outside the checkout.

~~~sh
mkdir "$BUILD"
cp releases/v1.24.0/erh.tex "$BUILD/"
(cd "$BUILD" && tectonic -C --keep-logs erh.tex)
python3 -B -E -X utf8 scripts/check_erh_pdf.py "$BUILD/erh.pdf"
~~~

The [optional PDF comparison](../../scripts/check_erh_pdf.py) uses pypdf 6.21.4. The separate author rebuild gave the same decompressed page contents, 18 top-level bookmark entries, 670 named targets, 871 internal links and 18 distinct external URLs as [the distributed PDF](../../releases/v1.24.0/erh.pdf). [pages.json](pages.json) records the comparison data. Metadata dates may differ. Other font or package versions may change the page streams. These differences require inspection before comparing digests.

A separate rendering with Poppler 26.11.0 at 750 by 970 pixels per page found visible ink on all 162 pages, with at least 99 pixels of horizontal margin and 48 pixels of vertical margin. The title, statement, contents, comparison and appendix were also inspected visually. These checks concern legibility and file integrity. The proof assessment is in the [mathematical record](../erh.md).
