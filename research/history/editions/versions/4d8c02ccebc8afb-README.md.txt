# Ternary Goldbach with $\Sigma_1$ induction

**[Third paper, 34 pages](v3/goldbach-isigma1.pdf)** · [Results and reduced finite verification](v3/README.md) · [98-shift check](v3/finite/README.md) · [Shifted lattice proof](extras/lattice/lattice.pdf)

The analytic argument now starts at $2^{32}$ under a bounded part of the proposed cyclotomic exclusion. Two short prime tables and 98 shifts cover the entire lower range. See the [joint assessment](../isigma1-review/README.md) for the status of the proposed ERH proof.

## Second draft

[Second draft, 29 pages](v2/goldbach-isigma1.pdf) · [TeX](v2/goldbach-isigma1.tex) · [New checks and results](v2/README.md) · [Bounded-record supplement](extras/local/local.pdf)

The second draft brings the analytic threshold down to $2^{38}$, improves the coefficient from 21 to 6 and reduces the direct calculation to 593 shifts. See [its 41-line finite calculation](v2/checks/cover.py). The dependence on the proposed ERH proof in Corollary 1.2 is unchanged. The first draft and all of its evidence are retained below.

## First draft

[Paper, 28 pages](article/goldbach-isigma1.pdf) · [LaTeX](article/goldbach-isigma1.tex) · [Finite check](finite/sparse.py) · [Proof review](CHECKS.md) · [Research guide](RESEARCH.md)

**Theorem 1.1.** In $I\Sigma_1$, a counterexample $n$ to ternary Goldbach gives an accepted numerical ERH record for a cyclotomic polynomial $\Phi_d$ with $1\le d\le2\sqrt n$. The record is the one in [§4.3 of the ERH proposal](../isigma1/erh-isigma1.pdf). This is one implication with $n$ quantified internally.

The paper also proves, under exclusion of such records for this $n$, that the number $R(n)$ of ordered representations satisfies
$$
21R(n)\lceil\log_2 n\rceil^3>n^2
$$
for every odd $n\ge132\cdot10^{12}$. Repetitions of primes are allowed. For smaller integers the prime assertion needs no ERH input. A residue and quotient construction verifies **all odd targets from 7 through 132,216,273,240,065**.

**Status on 17 December 2026.** These are paper arguments for two first-order implications. The deduction of $I\Sigma_1\vdash\mathrm{TG}$ in Corollary 1.2 uses the proposed ERH Theorem 1.1. Its [review questions](../isigma1/REVIEW.md) remain a separate matter. This working paper has no release tag and carries no claim of independent expert review or machine verification.

To check the primary calculation from this directory, run `python3 -I -B checks/replay.py`. Add `--all` for the second sieve, the alternative certificate, negative tests and auxiliary calculations. The full [output](checks/replay.txt), [tool and computation record](COMPUTATIONS.md), [scope](PROJECT.md), [sources](SOURCES.md), [findings](FINDINGS.md) and [hashes](SHA256SUMS) accompany the manuscript.
