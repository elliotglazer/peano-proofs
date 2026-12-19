# Odd zeta values and $\pi$ with $\Sigma_1$ induction

**odd-zeta-isigma1-v1.0.0 · 19 December 2026 UTC · Protocol_A tracked author verification**

[Paper](odd-zeta.pdf) · [Complete TeX](odd-zeta.tex) · [Mathematical checks](../../research/isigma-transfers/odd-zeta/EDITION.md) · [Cumulative research handoff](../../research/isigma-transfers/odd-zeta/RESEARCH.md) · [Release hashes](SHA256SUMS)

Theorem 1.1 proves the rational nonvanishing test in $I\Sigma_1$ for every $k\ge0$ and every nonzero integral polynomial, at $R=F_9(\max\{10F_2(6),H\})$ in the notation of §1. Its ordinary consequence is algebraic independence of $\pi,\zeta(3),\zeta(5),\ldots$ over $\mathbb Q$. Theorem 1.2 replaces the variable iteration by a fixed number of $F_8$ iterations, without computing that number.

## Evidence and scope

The proof uses the finite comparison constructions of the earlier arithmetic papers. It works with the image lattice under reduction and checks compatibility of the cut and the two projections. The [exact examples](../../research/isigma-transfers/odd-zeta/RESEARCH.md#small-exact-checks) reproduced the winding and rational checks and 2,078 monomial cases in CPython 3.12.16. Removing the decrement in the exponent recurrence failed the image equality as required. No computer calculation establishes the quantified assertion.

The earliest draft identified by the digest beginning `46342251` has not been recovered. The handoff distinguishes it from the preserved early and pre-edit versions. The final mathematical reading applies to the present texts.

Codex prepared the manuscript and performed the author checks. The additional readings named in the linked records are internal. This is an informal mathematical argument. Its status carries no claim of independent refereeing or formal verification. The mathematical record identifies the applications, objections, changes and limits of the checks. The handoff distinguishes original notes, recovered text, alternatives and any missing intermediate versions.

## Edition

The source above is the complete article with its section inputs expanded. The [editable source](../../research/isigma-transfers/odd-zeta/odd-zeta.tex) and all files in the following table belong to this same revision. The source can be typeset from this directory using Tectonic 0.17.0+20260731 with its TeX bundle available. Use the following command with the bundle cached.

```sh
tectonic --untrusted --only-cached --keep-logs odd-zeta.tex
```

The reading copy has 23 pages. The production check found no undefined references, missing characters, overfull boxes or empty pages. It checked 117 internal and 5 external PDF link annotations for valid targets or URL form. Link checks do not certify the contents of external sites. Rebuilding can change PDF metadata. The hashes here identify the deposited files.

| Component at this revision | SHA-256 of the deposited input |
| --- | --- |
| [EDITION.md](../../research/isigma-transfers/odd-zeta/EDITION.md) | `41d6c579bba627085bcae7117b0222617f53144cacb07c9718cf43f9af210033` |
| [RESEARCH.md](../../research/isigma-transfers/odd-zeta/RESEARCH.md) | `6e71decd8dd816405776e119c6eda2e78ef4337a47fcc1b123ffeb5ee97e51a7` |
| [odd-zeta.tex](../../research/isigma-transfers/odd-zeta/odd-zeta.tex) | `45b2298f26fddc4c9448a939a5ddfb749d1e37c91563754919e33a6b2a4f7213` |
| [Z.tex](../../research/isigma-transfers/odd-zeta/Z.tex) | `d6858fd8425d2bfa281cceb1c23f3b0373ddbb817a751b3020fa03e6b3dfe8f5` |
| [Z-bib.tex](../../research/isigma-transfers/odd-zeta/Z-bib.tex) | `b196200298d36bfb6117e687804306fa25fd607ed2487b1f0b9860bac8b51f1d` |
