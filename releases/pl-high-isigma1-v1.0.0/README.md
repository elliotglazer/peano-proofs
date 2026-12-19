# Bistellar moves and handle cancellation with $\Sigma_1$ induction

**pl-high-isigma1-v1.0.0 · 19 December 2026 UTC · Protocol_A tracked author verification**

[Paper](pl-high.pdf) · [Complete TeX](pl-high.tex) · [Mathematical checks](../../research/isigma-transfers/pl/high-EDITION.md) · [Cumulative research handoff](../../research/isigma-transfers/pl/high-RESEARCH.md) · [Release hashes](SHA256SUMS)

Theorems 5.2 and 11.3 yield one proof in $I\Sigma_1$, uniform in $d\ge5$, that an accepted input admits a trace to the boundary of a $(d+1)$-simplex. The primitive recursive function takes $d$, the entire complex and its certificates.

## Evidence and scope

The proof for $d\ge6$ verifies relative handle cancellation and the nested Whitney constructions with variable dimension. At $d=5$ a separate construction provides a marked six-dimensional filling with the requisite boundary data. This step uses the supplied link paths and the [common PL calculus](../../research/isigma-transfers/pl/Review/common-calculus.md). No positive theorem in dimension four is used. See the [joint guide](../../research/isigma-transfers/pl/RESEARCH.md) for the four editions and [the dimensional check](../../research/isigma-transfers/pl/Review/dimension.md) for the uniformity issue.

The argument gives existence of a provably correct selector. No expansion of this function or decision procedure from the complex alone is claimed. The early H text is a reconstruction checked against the prior digest. Its history and the original E text are identified in the handoff.

Codex prepared the manuscript and performed the author checks. The additional readings named in the linked records are internal. This is an informal mathematical argument. Its status carries no claim of independent refereeing or formal verification. The mathematical record identifies the applications, objections, changes and limits of the checks. The handoff distinguishes original notes, recovered text, alternatives and any missing intermediate versions.

## Edition

The source above is the complete article with its section inputs expanded. The [editable source](../../research/isigma-transfers/pl/high.tex) and all files in the following table belong to this same revision. The source can be typeset from this directory using Tectonic 0.17.0+20260731 with its TeX bundle available. Use the following command with the bundle cached.

```sh
tectonic --untrusted --only-cached --keep-logs pl-high.tex
```

The reading copy has 66 pages. The production check found no undefined references, missing characters, overfull boxes or empty pages. It checked 212 internal and 5 external PDF link annotations for valid targets or URL form. Link checks do not certify the contents of external sites. Rebuilding can change PDF metadata. The hashes here identify the deposited files.

| Component at this revision | SHA-256 of the deposited input |
| --- | --- |
| [high-EDITION.md](../../research/isigma-transfers/pl/high-EDITION.md) | `fe8cdcab74c2fcff6820319eb0f7eb08a9977b1c4b838f4790bdfe60e355e329` |
| [high-RESEARCH.md](../../research/isigma-transfers/pl/high-RESEARCH.md) | `f6b41dd81e28349d42f6235a1f5e78ad9dd11e36609aaad085b4bfd3f77fbfa1` |
| [high.tex](../../research/isigma-transfers/pl/high.tex) | `4bf00a8eb00e79caf32e53024655e6309b3408ae63eeb443bd714487adf7e916` |
| [H.tex](../../research/isigma-transfers/pl/H.tex) | `1bf326e1ad83300edc0595356bd0b72f514a8323b762da3095700836898d46df` |
| [E.tex](../../research/isigma-transfers/pl/E.tex) | `af2be940a5206ae22c27985af24b900ec94831d6280ce30189f3c55746a14888` |
| [H-bib.tex](../../research/isigma-transfers/pl/H-bib.tex) | `63f2afcfe7e65c1792a1a049787fa9dcb3badfec7195b48df8d55170c6d2ebbe` |
| [E-bib.tex](../../research/isigma-transfers/pl/E-bib.tex) | `93c938254b6567718b30f78ef1d62e5f1d6f890a04a1f5107971311355993f9b` |
