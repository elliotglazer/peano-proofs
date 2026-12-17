# The extended Riemann hypothesis and Primitive Recursive Schanuel with $\Sigma_1$ induction

**Working papers under review · 17 December 2026 UTC**

| Paper | Reading copy | Source |
| --- | --- | --- |
| The extended Riemann hypothesis and $\Sigma_1$ induction | [PDF, 181 pages](erh-isigma1.pdf) | [LaTeX](erh-isigma1.tex) |
| Primitive Recursive Schanuel and $\Sigma_1$ induction | [PDF, 230 pages](schanuel-isigma1.pdf) | [LaTeX](schanuel-isigma1.tex) |

[What remains to be reviewed](REVIEW.md) · [Proof inventory](CHECKS.md) · [Agent notes and earlier arguments](RESEARCH.md) · [Source concordance](SOURCES.md) · [Finite checks](COMPUTATIONS.md) · [Scope and sources](PROJECT.md) · [SHA-256](SHA256SUMS)

Both papers propose a single proof in $I\Sigma_1$ with all numerical inputs variable. The proposed consequences in primitive recursive arithmetic use conservation for first-order sentences. The arguments are informal. The joint review under Protocol A is incomplete. This directory is outside the tagged release series.

## The extended Riemann hypothesis

Theorem 1.1 concerns the numerical predicate of the [PA manuscript](../erh/README.md). A record describes a field and a disk on one side of the critical line. Exact arithmetic tests whether a term of positive degree dominates all other terms and the truncation error. The proposed theorem excludes every accepted record.

There are two questions one can review separately. Propositions 4.3 and 4.7–4.10 compare the disk test with a finite zero-free grid and with integer inequalities for the least common multiple of ideals. The argument excluding a record uses a uniform prime excess and two opposing estimates on the same tensor. The comparison of the estimates is on pp. 175–176.

## Primitive Recursive Schanuel

Theorem 1.1 proposes a proof of $\mathcal S(c_0)$ for some standard positive integer $c_0$. For every dimension, height and admissible rational complex input, the choice of a bound, a coordinate tuple and an integral matrix precedes the polynomial tests. Section 2.1 gives the exact sentence. The tensor comparison in the first paper is used here independently of the conclusion about zeta functions.

Proposition 25.5 gives a finite dyadic test at the original height. Corollary 25.6 tests embeddings by integer matrices. Section 27 proposes a reduction for each prescribed positive constant to finitely many ordinary instances. The cutoff and least constant have yet to be computed. The deduction for $c_0=2\uparrow\uparrow6$ uses an additional input from the earlier PA manuscript on the exceptional pairs.

A useful first reading is [the shared comparison](REVIEW.md#the-shared-comparison), followed by [the two uses of it](CHECKS.md). The [archive](RESEARCH.md) includes calculations that were changed, replaced or kept as separate proposals.
