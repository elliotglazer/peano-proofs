# The prime gap bound 156 in Peano arithmetic

[Read the paper](prime-gaps-156-pa.pdf) · [TeX](prime-gaps-156-pa.tex) · [Scope](PROJECT.md) · [Research notes](RESEARCH.md) · [Proof inventory](CHECKS.md) · [Source applications](SOURCES.md) · [Reproduce the calculations](COMPUTATIONS.md) · [Findings](REVIEW.md) · [File digests](SHA256SUMS)

**Working paper, 17 December 2026.** Theorem 1.1 is an informal first-order PA reduction. We seek a single PA proof that for every $b$ there are consecutive primes $p,q$ with $b<p<q\le p+156$. The open part is to discharge both arithmetic hypotheses in the same theory or a conservative extension.

* $\mathcal T$ concerns weighted discrepancies on four families of convolutions. The paper supplies the small-conductor argument, develops the geometric estimates and checks the exponent ranges. The proof beyond the square root uses parts of the 158 manuscript still under review.
* $\mathcal N$ concerns integrals for a fixed witness. The arithmetic gives a margin of **0.000071394337692673** for 192 frequencies. The computations were repeated through 256 frequencies. The remaining numerical question concerns the uniform validity of the enclosures. Checking representative values only addresses those values.

Theorem 15.2 also gives an alternative. A proof by any rigorous method of strict positivity of the spatial integral in (15.1) would discharge the numerical part of that reduction, via a single existential arithmetic sentence.

The comparison and the bound are due to [Jihao Liu, version 6](https://jihaoliu.org/abs/2612.0029v6/). The [158 paper](https://github.com/elliotglazer/prime-gaps/tree/0979dbe41a24a2de8b534b9238803fe2bbb59449/bounds/158) supplies the analytic route. This project studies their interpretation in arithmetic. The sources are pinned in [SOURCES.md](SOURCES.md).

For a short reading path use §§1–2, 12, 14.7–14.8, 16 and 17. For the analytic work start with §§8, 10 and 11. For the finite calculations start with the [arithmetic programs](../../scripts/prime-gaps-156/) and the [replay report](data/receipt.json). The [first draft](notes/first-assembly.tex) is superseded. It states the unconditional target too strongly.

The documents use [Protocol A, edition 2 with the 16 December amendment](https://github.com/elliotglazer/protocols/blob/ed51f74964c5fcddeb6ce0c517c1c1c4937b332a/Protocol_A.md) to track claims, computations, objections and the research handoff. This entry has no release verdict. The repository's prior tags and their claim sets are unchanged.
