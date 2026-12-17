# Lowering the threshold to $2^{32}$

**[Third paper, 34 pages](goldbach-isigma1.pdf)** · [Standalone TeX](goldbach-isigma1.tex) · [Checks](CHECKS.md) · [Components](components.json)

The paper gives the complete argument from the numerical ERH exclusion at the stated indices, including its finite calculation. The supplements below further bound the height and size of the records.

[Finite lemma](components/finite.tex) · [Two sieves](finite/README.md) · [Analytic deduction](../extras/lattice/lattice.pdf) · [Independent review](../extras/finite-review/review.md) · [Research history](../RESEARCH.md)

Let $R(N)$ count ordered prime triples, allowing repetitions, and let $\ell$ be the least nonnegative integer with $2^\ell\ge N$. For odd $N>5$ the two ranges now meet as follows.

1. **Through $2^{32}-1$**, the direct check covers every odd number from 7 through 4,294,967,295 with two short tables. The proof of this finite assertion has no analytic hypothesis.
2. **From $2^{32}$**, use the [shifted lattice proof](../extras/lattice/README.md) with its indicated predecessors. Under the restricted numerical exclusion at $4d^2\le13N$, it gives $4R(N)\ell^3>N^2$. It also gives $R(N)\ell^3>N^2$ from $2^{38}$. The restricted numerical test is part of the very same test in the [ERH proposal](../../isigma1/erh-isigma1.tex). That proposal would exclude every one of these records.

In particular the two arguments give a proof in $I\Sigma_1$ that the failure of ternary Goldbach at $N$ would yield an accepted record of the indicated restricted kind. The deduction of ternary Goldbach itself still uses the proposed proof of ERH. These are mathematical arguments at the level of working papers.

## Reading the analytic argument

[Draft B](../v2/goldbach-isigma1.pdf) contains the first-order setup, the gamma and character estimates, the interpretation of the cyclotomic test and the return to arithmetic. [S](../extras/local/local.pdf) bounds the numerical record. [W](../extras/windows/windows.pdf) estimates the energy near rationals and improves the count from $2^{38}$. [P](../extras/windows/threshold.pdf) treats the interval starting at $2^{32}$. [V](../extras/window-review/narrow.pdf) supplies a smaller gamma estimate and bounds the input in the new range. [Y](../extras/lattice/lattice.pdf) gives the half-period choice, sharpens the range of conductors and combines these estimates. See [the ledger](../extras/lattice/checks/ledger.md) and [the independent review](../extras/finite-review/review.md). Each proof cites the version used in that argument.

To reproduce the finite checks and all the supplementary calculations listed in [the transcript](checks/replay.txt), run `python3 -I -B checks/replay.py` here using Python 3.9.6. It checks every output against its stored hash or its comparison file. The [earlier transcript](checks/early-proof.txt) precedes the alternate [calculation without bands](../extras/finite-review/compact/smooth.tex). The only prime search required by the new finite lemma is [this calculation](finite/checks/cover.py). All other checks support review or record alternative derivations.

