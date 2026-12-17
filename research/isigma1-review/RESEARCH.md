# Review history and checks

[Findings](README.md) · [Original questions](../isigma1/REVIEW.md) · [Proposal sources](../isigma1/SOURCES.md) · [Inventory](../isigma1/CHECKS.md) · [Report manifest](SHA256SUMS)

## Scope

The object is the pair of [research manuscripts at 9646e970](../isigma1). The task is to check the uniform first-order statements and their supporting arguments at that revision. R denotes the ERH paper, S the Schanuel paper. Distinguish universal assertions within arithmetic from each standard instance separately. No part of this report changes the authors' texts, their manifest or their verdicts. It is a handoff under the research amendment of Protocol A.

| Input | SHA-256 |
| --- | --- |
| [R](../isigma1/erh-isigma1.tex) | `f8f6927801819ec9de5a0f25fda1e1634d3356d689fcdc74740567a151627167` |
| [S](../isigma1/schanuel-isigma1.tex) | `65de1535b2516f7de44c7e2b4fa46ebc923881169331d4c3bca2d01c6b3498e3` |
| [Question list](../isigma1/REVIEW.md) | `84dc90624eec590367086cda0a7ab46aeadc98b16f23d2546a340e9f476019ae` |
| [Authors' inventory](../isigma1/CHECKS.md) | `bda034d73ef2db097416400b84b42846b9cf658050eee8c61f3aa47f00cfc98a` |

## Original mathematical records

1. [The ERH reader's ledger](erh/README.md) links fourteen original reports in proof order. The shared comparison comes first in this assessment. Follow [the second pass](erh/14-rechecks.md) for possible counterexamples to alternative conventions. The [additional diagnostics](erh-extras/README.md) retain two new scripts and exact outputs, including negative tests on the routing and an independent cyclotomic calculation.
2. The first four original records on S cover [arithmetic](schanuel/01-arithmetic.md), [sampled prices](schanuel/02-prices.md), [surfaces](schanuel/03-surfaces.md) and [activation](schanuel/04-activation.md). These are working notes through the first part of the review. [The Schanuel reader's Maxwell supplement](schanuel/maxwell-supplement.md) retains two arguments for a missing extension. SI-X9 is the preferred argument there for the full identity. The later patch only needs an upper estimate on the completion. [A cross-reading](cross/maxwell.md) records its development and checks the details of the last version. This assessment concerns one inference and its uses. It is conditional on the specified earlier constructions.
3. The remainder of [the Schanuel review](schanuel/README.md) checks [marking and common powers](schanuel/05-words.md), [the grade argument](schanuel/06-sheet.md), [the two finite tests](schanuel/07-numerical.md) and [growth](schanuel/08-growth.md). See [the second endgame review](cross/finish.md), including its [separate treatment of infinite height](cross/finish-height.md), and [the finite control program](schanuel/test_numerical.py). These records specify the scope of the positive assessment and the defects in stronger readings.
4. [The additional review of F-08](exceptional/F08.md) identifies the difference between the PA text originally cited and the author's revision. Follow the pinned article and verification references there for the preceding estimates. The local replay of the strengthened induction uses the latter text. The earlier numerical input was considered separately because the assertion for some standard constant does not require evaluation of the exceptional instances.

## Reproduction at this revision

At the repository root use Python 3 with assertions enabled. The original diagnostics require Python 3.10 or newer and were run here with CPython 3.12.14. The additional examples specify their own version in each receipt. No diagnostic is a premise in the uniformity argument.

```sh
(cd research/isigma1 && LC_ALL=C shasum -a 256 -c SHA256SUMS) | cmp - research/isigma1-review/diagnostics/checksums.log
(cd research/isigma1 && python3 -B -X utf8 check.py --examples) | cmp - research/isigma1-review/diagnostics/diagnostics.log
(cd research/isigma1-review/schanuel && LC_ALL=C shasum -a 256 -c SHA256SUMS)
(cd research/isigma1-review/schanuel && (python3 --version && python3 -I -B test_numerical.py ../../isigma1/schanuel_trace.py) | cmp - test_numerical.txt)
(cd research/isigma1-review && LC_ALL=C shasum -a 256 -c SHA256SUMS)
```

The [file check](diagnostics/checksums.log) matches 271 files. The [author diagnostics](diagnostics/diagnostics.log) reproduce 14 commands. The [two supplemental checks](erh-extras/README.md) give their own invocation and file hashes. The first line of [the Schanuel output](schanuel/test_numerical.txt) includes the Python version. Use 3.12.14 for byte comparison. The finite tests detect particular errors in examples. The proof of a result for lists of variable length is the subject of the linked mathematical reports.

## Optional manuscript edits

Test the two Schanuel changes in order on the original file. The ERH change is independent. The following check leaves both manuscripts unchanged.

```sh
git apply --check research/isigma1-review/suggestions/erh-conventions.patch
git apply --check research/isigma1-review/suggestions/schanuel-constant.patch research/isigma1-review/schanuel/amend/schanuel-math.patch
(cd research/isigma1-review/diagnostics && python3 -I -B maxwell.py | cmp - maxwell.txt)
```

[The ERH changes](suggestions/erh-conventions.patch) implement just the three conventions above. [The Schanuel citation change](suggestions/schanuel-constant.patch) implements the F-08 recommendation in the introduction, §27 and the references. It keeps the existing PA edition for other references. The [mathematical changes](schanuel/amend/README.md) give the shorter proof of the Maxwell estimate and restrict the geometric formulas to their needed domains. The [second reading](new-cross/amendments.md) traces these changes through later uses. These are suggested changes to reading copies. Adoption would require updating assembly sources and records consistently.

Here are the SHA-256 values of the resulting TeX files tested on separate copies, using Tectonic 0.17.0 with the v33 bundle, source epoch 1797490800. All patches applied. All three builds resolved references and had no overfull boxes. I checked the internal destinations of the PDFs with pypdf 6.21.4. The original typesetting and page references are unchanged in the archive.

| Test | TeX after its patch | Pages | Resolved internal links |
| --- | --- | ---: | ---: |
| R conventions | `ce13a26680b44cd44eae7d16a865c06948c688772c2e3b2e803f4574eee7a57d` | 181 | 780 |
| S optional constant | `7fc1ae8ac419f653f52350a53d8821804a4d3e213b724b36f6311b15e03dc93a` | 231 | 1035 |
| S with both changes | `b4a298c3d1ea99ac4a00b6f68ae15c29a1b587456d28c9746b510e8f750c5a23` | 233 | 1040 |

### A second proof at §15

[The revised proof](schanuel/amend/schanuel-math.patch) uses clamping between two stops. [The detailed check](new-cross/clamping.md) establishes how to approximate a point in the completion by localized states, with a common band for a prescribed list. The order of the gates matters. First subtract the low part of the source in the shorter cyclic group, then the high part in the full group. Relative to the true shear the resulting permutation has just one possible nonzero carry per coordinate, with probability at most $2^{-i}$. An entropy estimate controls its displacement with no factor growing with the ambient number of digits. This yields the upper estimate for the continuous finite tests and hence for their supremum.

The [additional diagnostic](diagnostics/maxwell.py) checks the auxiliary permutation identity for every permutation on the cyclic groups of orders 2, 4 and 8. It also compares both gate orders at $n=5,i=1$ on all $1,048,576$ pairs of labels. The [output](diagnostics/maxwell.txt) records 258,048 carries and the same number of changes on reversing the order. This illustrates the symbolic calculation. The [proof review](schanuel/amend/README.md) gives the uniform estimate and the distinction between exact localized lengths and an upper bound on the completion.

