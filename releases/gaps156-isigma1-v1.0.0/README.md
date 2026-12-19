# Gaps of at most 156 between primes with $\Sigma_1$ induction

**gaps156-isigma1-v1.0.0 · 19 December 2026 UTC · Protocol_A tracked author verification**

[Paper](prime-gaps.pdf) · [Complete TeX](prime-gaps.tex) · [Mathematical checks](../../research/isigma-transfers/prime-gaps/EDITION.md) · [Cumulative research handoff](../../research/isigma-transfers/prime-gaps/RESEARCH.md) · [Release hashes](SHA256SUMS)

Theorem 1.1 gives an $I\Sigma_1$ proof that for every sufficiently large integer $x$ there are consecutive primes $x<p<q<2x+156$ with $q-p\le156$. The complete-sum theorem and the implication to this eventual assertion use different conservation arguments.

## Evidence and scope

The argument uses the fixed [PG156-1 enclosure and replay](https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/research/prime-gaps-156/CHECKS.md) with its stated numerical and software assumptions. In the production replay with CPython 3.12.16, the [independent price test](../../research/isigma-transfers/prime-gaps/Review/sieve.md) recovered all 3,189 shell inequalities and detected 174 underpriced shells on omission of the correction. The [endpoint test](../../research/isigma-transfers/prime-gaps/Review/numerical/RUN.md) verified 55 release entries and 612 internal archive digests and repeated the exact recombination, including rejection tests. In units of $10^{-18}$ the lower margin is $72944011408252$, leaving $62944011408252$ after the mesh loss. This exceeds $1/20000$ in the original units. The native enclosure computation was previously run in the PG project. The present replay reads its evidence as data.

Codex prepared the manuscript and performed the author checks. The additional readings named in the linked records are internal. This is an informal mathematical argument. Its status carries no claim of independent refereeing or formal verification. The mathematical record identifies the applications, objections, changes and limits of the checks. The handoff distinguishes original notes, recovered text, alternatives and any missing intermediate versions.

## Edition

The source above is the complete article with its section inputs expanded. The [editable source](../../research/isigma-transfers/prime-gaps/prime-gaps.tex) and all files in the following table belong to this same revision. The source can be typeset from this directory using Tectonic 0.17.0+20260731 with its TeX bundle available. Use the following command with the bundle cached.

```sh
tectonic --untrusted --only-cached --keep-logs prime-gaps.tex
```

The reading copy has 72 pages. The production check found no undefined references, missing characters, overfull boxes or empty pages. It checked 128 internal and 2 external PDF link annotations for valid targets or URL form. Link checks do not certify the contents of external sites. Rebuilding can change PDF metadata. The hashes here identify the deposited files.

| Component at this revision | SHA-256 of the deposited input |
| --- | --- |
| [EDITION.md](../../research/isigma-transfers/prime-gaps/EDITION.md) | `9b1b3e13588fa9d78e70547568dfff09dfc1702880404a8553f38756b390d13d` |
| [RESEARCH.md](../../research/isigma-transfers/prime-gaps/RESEARCH.md) | `e469dee8a83453aedceef5b7a0fe01f1c961d85a9bb9f2fe38a4818c699b401f` |
| [prime-gaps.tex](../../research/isigma-transfers/prime-gaps/prime-gaps.tex) | `0fccbdbfd4f1ec336ff441d7e73746287c8b74f856a348a7321de52ee540368e` |
| [G1.tex](../../research/isigma-transfers/prime-gaps/G1.tex) | `4019719898dd8f67322f2f60d3113914da89323cdb4cda06d15954065d95caa4` |
| [G2.tex](../../research/isigma-transfers/prime-gaps/G2.tex) | `bf33921d7ea52ec4a6fb22c6843d70c6f11dbf3eb48953dc4672cd17d35ec410` |
