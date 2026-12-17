# Scope of the odd-frequency supplement

The target is the all-quantified first-order implication in [Theorem 1.1](short.tex). For every odd integer $N\ge 2^{29}$, if no numerical cyclotomic record is accepted at any conductor $d\ge1$ satisfying $d^2\le8N$, then $6R(N)l(N)^3>N^2$. The witness test and its input coding are those of [B §1](../../v2/goldbach-isigma1.tex). It has no height cutoff. $R(N)$ counts ordered prime triples with repetitions and $l(N)$ is the least nonnegative integer $j$ with $2^j\ge N$. The lower bound already holds with odd primes only. This supplement does not assert absence of records. It makes no use of any acceptance, completeness or soundness claim about a proof assistant.

The analytic work is in $\mathsf{WKL}_0$, with the first-order transfer of B Lemma 8.1. The [verification ledger](checks/ledger.md) identifies and checks the project arguments incorporated here and the relevant elementary facts. The displayed comparisons in the paper are elementary rational inequalities with error bounds. The finite scripts are replay aids and diagnostic tests. No numerical table of zeta zeros, large prime list or offline classification of all smaller integers is an input to this supplement.

Intended handoff location is `extras/odd/` of the Goldbach project, as a separate contribution. See [the guide](README.md) for the source, assembled PDF, drafts, notes and computations. The earlier papers retain their original hypotheses, proof ranges and releases. Any versioned release, finite lower interval or integrated article has its own project record.

