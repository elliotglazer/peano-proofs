# Two readings of the higher-dimensional construction

Eight model reviewers worked separately from a common manuscript. Each received the first text without any other review, produced a report, then read the same revised text. The two rounds concern [D18.2](../drafts/d18-2.tex) and [D18.3](../../../releases/v1.40.0/double.tex), respectively. The reports give the hypotheses taken as inputs. Their common subject is the argument from Bessel roots to finite graphs. The reviews differ in emphasis and in the extent to which they check the numerical applications. They are additional internal checks. No external referee report or formal derivation is claimed.

| No. | First report | Revised argument | Arithmetic |
| --- | --- | --- | --- |
| 1 | [Phase comparison, zero count and endpoints](01-phase.md) | [Constants, energy and cutoff](01-revision.md) | [Solver](01-scalar.py) · [Output](outputs/01-scalar.txt) |
| 2 | [Logarithmic quadrature and a sharper threshold](02-product.md) | [Variation and endpoint product](02-revision.md) | [Solver](02-check.py) · [Output](outputs/02-check.txt) |
| 3 | [Logarithmic radius and comparison of consecutive Bessel orders](03-bessel.md) | [Bessel tail and angle norm](03-revision.md) | Analytic review |
| 4 | [Interpolation on occupied segments](04-lines.md) | [Simplex identity and projection cost](04-revision.md) | [Solver](04-check.py) · [Output](outputs/04-check.txt) |
| 5 | [Lattice parameters, graph specification and deletion](05-lattice.md) | [New target on the same box](05-revision.md) | [Solver](05-lattice.py) · [Output](outputs/05-lattice.txt) |
| 6 | [Arithmetic coding, equality decisions and choice](06-arithmetic.md) | [Finite line and Fourier estimates](06-revision.md) | [Solver](06-series.py) · [Output](outputs/06-series.txt) |
| 7 | [Derivative and cut certificates](07-certificates.md) | [Transfer of the independent margin](07-revision.md) | [Solver](07-direct.py) · [Output](outputs/07-direct.txt) |
| 8 | [Full deduction, including the earlier bounds](08-whole.md) | [Uniform constants and the revised proof](08-revision.md) | [Solver](08-audit.py) · [Output](outputs/08-audit.txt) |

All eight addenda support the improved bound within their stated scopes. [The findings ledger](../VERIFICATION.md#findings) records the changes. In particular, neither the continuum computation nor a plot of the roots proves Corollary 18. The polynomial is estimated analytically in Lemmas 21–24.

## Texts read

| Text | SHA-256 |
| --- | --- |
| D18.2 | `6a71921dbd605ea93b79f211c231714f20e6c1410329afccd03f13c21e895062` |
| D18.3, identical to the release TeX | `9557ef23b3fc7bc37b60a0481875fe29c58fc27fe847e11dca5993790bf9256c` |
| [Rational coefficients](../notes/coefficients.json), both readings | `33eb4c0be7459bb35afc9ca468e7a61f2a7fe88a11bec16fc198f0cf810c349c` |

The [manifest](../SHA256SUMS) binds each report, program and output. The sixteen mathematical reports and seven programs are the original files. Earlier references to local filenames such as `double.tex` refer to the version identified by the digest in that report. The [first witness program](../drafts/witness.py) is from D18.2. The [second](../drafts/witness.py.txt) is the D18.3 version before the final assertion checks. Both used the same coefficient file. The other `*.py.txt` copies preserve pre-guard or earlier working code as described in [the research guide](../RESEARCH.md). Archived instructions reproduce the layouts at the time of the reports.

## Arithmetic checks

Run `python -E -B -X utf8 research/hn-exponential/review/replay.py` at the repository root. The [driver](replay.py) uses CPython with `-I -B -S -X utf8`, with assertions enabled. It passes [the coefficients](../notes/coefficients.json) to programs 1, 2, 4 and 6. Program 8 also receives [the earlier six-shell input](../../hn-dimension/inputs/uyar/harmonics.json). For 5 and 7 it makes a temporary copy of the precise D18.2 layout. These two tests deliberately retain the first manuscript digest. Neither is a test of the strengthened exponent. That exponent is checked in the addenda, the revised [rates](../notes/rates.py) and the [generator tests](../check.py). The two main numerical solvers and all seven additional programs test the same data. Their algorithms and assumptions are documented in the reports.

The output records in [outputs](outputs) are fresh runs under CPython 3.12.14. Comparison normalizes CRLF to LF and the printed Python version, preserving every numerical result. The earlier [fifth](05-lattice.txt) and [seventh](07-direct.txt) run records are also included with LF endings. Their SHA-256 digests before conversion were `198c776eee11d1f2a8c559f2beec2cd75de1b0b3f080605b72e0174a732f1368` and `9dcc023759bfa30c221d9f09fd088253228579f66341a4b89f1081b34f7d8a0f`.
