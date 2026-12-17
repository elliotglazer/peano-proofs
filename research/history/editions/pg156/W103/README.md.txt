# The prime gap bound 156 in Peano arithmetic

[Read the paper](prime-gaps-156-pa.pdf) · [TeX](prime-gaps-156-pa.tex) · [Scope](PROJECT.md) · [Research notes](RESEARCH.md) · [Proof inventory](CHECKS.md) · [Source applications](SOURCES.md) · [Reproduce the calculations](COMPUTATIONS.md) · [Findings](REVIEW.md) · [File digests](SHA256SUMS)

**Working paper, 17 December 2026.** The goal is a single PA proof that for every $b$ there are consecutive primes $p,q$ with $b<p<q\le p+156$. **Theorem 1.3 reduces the remaining question to strict positivity of one fixed integral.** The result remains conditional.

* **The universal sentence K** gives three bounds over all prime fields. The constants and the finite tests are in §8.2. Section 11 and Appendices A–F derive the four distribution estimates T from K. The current paper gives an informal proof of K in arithmetic in §§3–8, including the finite-cover argument and specialization. See the [curve calculations](notes/curves.md) and [author checks](REVIEW.md#third-working-paper-w103).
* **The existential sentence S** says a rational lower sum for the fixed integral (15.1) is positive. By Theorem 15.2 it is enough to prove strict positivity of that integral in ordinary mathematics. The enclosures N in the other reduction, Theorem 1.1, give a proposed margin of **0.000071394337692673** at 192 frequencies. The full computation was repeated through 256. The remaining checks concern analytic errors and the validity of the computed enclosures.

The comparison and the bound are due to [Jihao Liu, version 6](https://jihaoliu.org/abs/2612.0029v6/). The [158 paper](https://github.com/elliotglazer/prime-gaps/tree/0979dbe41a24a2de8b534b9238803fe2bbb59449/bounds/158) supplies the analytic route. This project studies their interpretation in arithmetic. The sources are pinned in [SOURCES.md](SOURCES.md).

For a short reading path use §§1–2, 8.2, 12, 14.7–14.8 and 15–17. For the analytic work start with §§8, 10 and 11 and the [distribution notes](notes/distribution.md). For the finite calculations start with the [arithmetic programs](../../scripts/prime-gaps-156/) and the [replay report](data/receipt.json). The [first draft](notes/first-assembly.tex) is superseded. It states the unconditional target too strongly.

The documents use [Protocol A, edition 2 with the 16 December amendment](https://github.com/elliotglazer/protocols/blob/ed51f74964c5fcddeb6ce0c517c1c1c4937b332a/Protocol_A.md) to track claims, computations, objections and the research handoff. This entry has no release verdict. The repository's prior tags and their claim sets are unchanged.
