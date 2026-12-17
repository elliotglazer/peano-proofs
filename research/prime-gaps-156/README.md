# The prime gap bound 156 in Peano arithmetic

[Read the paper](prime-gaps-156-pa.pdf) · [TeX](prime-gaps-156-pa.tex) · [Scope](PROJECT.md) · [Research notes](RESEARCH.md) · [Proof inventory](CHECKS.md) · [Source applications](SOURCES.md) · [Reproduce the calculations](COMPUTATIONS.md) · [Findings](REVIEW.md) · [File digests](SHA256SUMS)

**[pg156-v1.0.0](../../verification/public/revisions.md#entry-pg156-v1.0.0) · 17 December 2026 · Protocol_A tracked author verification.** Theorem 1.5 gives an informal PA proof that for every $b$ there are consecutive primes $p,q$ with $b<p<q\le p+156$. The proof has two parts.

* **A uniform argument.** The prime field varies with the sieve scale. Sections 3–8 establish three estimates over every such field, using finite covers and specialization. Sections 9–14 and Appendices A–F give the distribution estimates and sieve comparison. Theorem 1.3 then shows in PA that positivity of a rational lower sum implies the prime gap bound. See the [curve calculations](notes/curves.md) and [distribution estimates](notes/distribution.md).
* **A strict inequality.** The lower bound for the limiting integral (15.1) is **0.000072944011408252**. Appendices G–H treat the unmarked and deleted terms. Appendices I–L treat the signed sum with 256 Fourier frequencies. Lemma 15.3 gives a positive rational lower sum at the explicit index $2^{30}$, so an existential arithmetic statement has a standard witness. See the [quadrature](notes/quadrature.md) and [Fourier calculations](notes/frequencies.md). The proof specifies the full elementary grid by a generator. It does not enumerate it.

Corollary 1.4 is a separate conditional comparison with the smaller cutoff 192. Theorem 1.5 needs none of the remaining 192-frequency hypotheses.

The comparison and the bound are due to [Jihao Liu, version 6](https://jihaoliu.org/abs/2612.0029v6/). The [158 paper](https://github.com/elliotglazer/prime-gaps/tree/0979dbe41a24a2de8b534b9238803fe2bbb59449/bounds/158) supplies the analytic route. This project studies their interpretation in arithmetic. The sources are pinned in [SOURCES.md](SOURCES.md).

For a short reading path use §§1–2, 8.2, 12, 14.7–14.8, 15–17 and Appendix I. For the analytic work start with §§8, 10 and 11 and the [distribution notes](notes/distribution.md). For the finite calculations start with the [stored integer parameters](notes/integers.md), [arithmetic programs](../../scripts/prime-gaps-156/) and [replay report](data/receipt.json).

From the root of this checkout, run the following with CPython 3.11 or later. It verifies the project manifest and recomputes the last comparison from the stored enclosures. To regenerate and check the enclosures see [the full calculation](COMPUTATIONS.md#rebuilding-the-external-inputs).

```sh
python3 -I -B scripts/prime-gaps-156/verify156.py --offline
```

The [release PDF](../../releases/pg156-v1.0.0/prime-gaps-156-pa.pdf) and [release source](../../releases/pg156-v1.0.0/prime-gaps-156-pa.tex) agree byte for byte with the reading copies above. The [first draft](notes/first-assembly.tex) is superseded. It states the unconditional target too strongly.

The documents use [Protocol A, edition 2 with the 16 December amendment](https://github.com/elliotglazer/protocols/blob/ed51f74964c5fcddeb6ce0c517c1c1c4937b332a/Protocol_A.md) to track claims, computations, objections and the research handoff. The [review of this edition](REVIEW.md#first-release) covers Theorem 1.5 and the reductions under their stated hypotheses. It is an author check of an informal proof. No independent review or machine verification of the proof is claimed. The repository's prior tags and their claim sets are unchanged.
