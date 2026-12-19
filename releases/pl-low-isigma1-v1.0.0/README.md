# Bistellar moves and integral certificates in dimensions zero, one and two

**pl-low-isigma1-v1.0.0 · 19 December 2026 UTC · Protocol_A tracked author verification**

[Paper](pl-low.pdf) · [Complete TeX](pl-low.tex) · [Mathematical checks](../../research/isigma-transfers/pl/low-EDITION.md) · [Cumulative research handoff](../../research/isigma-transfers/pl/low-RESEARCH.md) · [Release hashes](SHA256SUMS)

Theorem 1.1 gives a common decision test and primitive recursive functions of $d,K$ that supply both witnesses in dimensions $d\le2$. In dimension two on $n$ vertices the bound is $(n-4)+(n-5)_+ +(n-11)_+$ exchanges, without new vertices. The bases and their inverses have entries in $\{-1,0,1\}$.

## Evidence and scope

The proof uses the finite tests from [PL spheres, §1](https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/releases/v1.29.0/pl-spheres.tex#L158-L246). The chord argument in Lemma 4.1 requires four distinct neighbours. This condition was included before the final readings.

The production replay of [tree calculations](../../research/isigma-transfers/pl/L/check_trees.py) and the [second test](../../research/isigma-transfers/pl/Review/low/audit.py) reproduced both files with CPython 3.12.16, in ordinary and optimized modes. The second test included 284 complexes and 4,033 exchanges. These diagnostics check representative cases and reject the invalid ones specified in the record. The general assertion uses the proofs in the paper. Two early versions are known from recorded changes and digests, as explained in the handoff. The other dimensions have separate papers.

Codex prepared the manuscript and performed the author checks. The additional readings named in the linked records are internal. This is an informal mathematical argument. Its status carries no claim of independent refereeing or formal verification. The mathematical record identifies the applications, objections, changes and limits of the checks. The handoff distinguishes original notes, recovered text, alternatives and any missing intermediate versions.

## Edition

The source above is the complete article with its section inputs expanded. The [editable source](../../research/isigma-transfers/pl/low.tex) and all files in the following table belong to this same revision. The source can be typeset from this directory using Tectonic 0.17.0+20260731 with its TeX bundle available. Use the following command with the bundle cached.

```sh
tectonic --untrusted --only-cached --keep-logs pl-low.tex
```

The reading copy has 7 pages. The production check found no undefined references, missing characters, overfull boxes or empty pages. It checked 23 internal and 3 external PDF link annotations for valid targets or URL form. Link checks do not certify the contents of external sites. Rebuilding can change PDF metadata. The hashes here identify the deposited files.

| Component at this revision | SHA-256 of the deposited input |
| --- | --- |
| [low-EDITION.md](../../research/isigma-transfers/pl/low-EDITION.md) | `2412976fc141c765563b64bfc5bd1f3de942f33e6470bcd32d1e528adc6ab71a` |
| [low-RESEARCH.md](../../research/isigma-transfers/pl/low-RESEARCH.md) | `a3dea89db7a387089aeb48947236dfcace3b66a53f24715de8be5dcafcf6c237` |
| [low.tex](../../research/isigma-transfers/pl/low.tex) | `dc650e8c6afda04bff55c8271118d8f35041c172dbba205e4a81f9ecd190eba0` |
| [L.tex](../../research/isigma-transfers/pl/L.tex) | `b518e119f1853a69661385f941725e9f6c3934cb685c5971c2b596de9474e0c3` |
