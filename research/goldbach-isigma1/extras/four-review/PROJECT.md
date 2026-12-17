# Fourth-paper reading and numerical challenges

**Scope, 17 December 2026.** I read the integrated [fourth draft, first assembly](../../v4/drafts/first/goldbach-isigma1.tex) as a separate reader of the assembly, including the portions I developed in the odd-frequency and even-companion notes. This is a Protocol A tracked author review. It does not supply an independent external certification of the proof.

The first assembly proves the following implications in $I\Sigma_1$. For each odd $n\ge2^{28}$ the absence of accepted records with cyclotomic index $d^2\le13n$ implies $6R(n)l(n)^3>n^2$. Here $R(n)$ counts ordered prime triples allowing repetitions, and $l(n)$ is the least $j$ such that $2^j\ge n$. For any failure of ternary Goldbach above five there must be such a record. The arithmetic record has no extra height or length restriction. The unconditional consequence is explicitly contingent on acceptance of the proposed $I\Sigma_1$ proof of the numerical ERH sentence. I review the reduction and do not assess that proposed proof here.

The [reader's ledger](first.md) records the actual applications in the integrated proof. [Exact checks](replay.py) and [output](replay.out) give an independent calculation of the principal bounds and finite cover. All local assertions are paper proof checks. No Lean environment, proof-assistant soundness hypothesis or publication status is needed for them. Additional supplements in this directory apply only to the versions they name.

