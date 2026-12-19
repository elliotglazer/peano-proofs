# Fermat’s Last Theorem with $\Sigma_1$ induction

**flt-isigma1-v1.0.0 · 19 December 2026 UTC · Protocol_A tracked author verification**

[Paper](flt.pdf) · [Complete TeX](flt.tex) · [Mathematical checks](../../research/isigma-transfers/flt/EDITION.md) · [Cumulative research handoff](../../research/isigma-transfers/flt/RESEARCH.md) · [Release hashes](SHA256SUMS)

Theorem 1.1 gives a single $I\Sigma_1$ proof for all integer exponents $m\ge3$ and positive bases. Theorem 1.2 gives the uniform inequality $c^2\le\operatorname{rad}(abc)^3$ for coprime $a,b>0$ with $c=a+b>2^{2^{2^{2^{1094}}}}$.

## Evidence and scope

The final section reduces prime exponents at least five to one fixed finite box. The generator of the numeral proof uses [Wiles, Theorem 0.5, p. 448](https://sites.math.rutgers.edu/~zeilberg/EM22/AW1995.pdf#page=7) externally to justify every true-antecedent leaf. Each would otherwise give a rational triple $(X,Y,-Z)$ with zero sum of the three odd powers and no zero entry. The classical theorem is not an axiom of the arithmetic proof. No expansion of this impractically large derivation was attempted.

The production replay in PowerShell 7.7.0 reproduced the 15 lines of [the main calculation](../../research/isigma-transfers/flt/F/check.txt) and the 33 lines of [the additional calculation](../../research/isigma-transfers/flt/Review/contacts/output.txt), after line-ending normalization. Both rejected their invalid margins. The exponent in the theorem remains 1094. The smaller exponent investigated in the notes is outside this edition.

Codex prepared the manuscript and performed the author checks. The additional readings named in the linked records are internal. This is an informal mathematical argument. Its status carries no claim of independent refereeing or formal verification. The mathematical record identifies the applications, objections, changes and limits of the checks. The handoff distinguishes original notes, recovered text, alternatives and any missing intermediate versions.

## Edition

The source above is the complete article with its section inputs expanded. The [editable source](../../research/isigma-transfers/flt/flt.tex) and all files in the following table belong to this same revision. The source can be typeset from this directory using Tectonic 0.17.0+20260731 with its TeX bundle available. Use the following command with the bundle cached.

```sh
tectonic --untrusted --only-cached --keep-logs flt.tex
```

The reading copy has 32 pages. The production check found no undefined references, missing characters, overfull boxes or empty pages. It checked 88 internal and 6 external PDF link annotations for valid targets or URL form. Link checks do not certify the contents of external sites. Rebuilding can change PDF metadata. The hashes here identify the deposited files.

| Component at this revision | SHA-256 of the deposited input |
| --- | --- |
| [EDITION.md](../../research/isigma-transfers/flt/EDITION.md) | `bb748de6ddd76c44b457dca62dd030ed9033450c72b741dfd3bc0b1a324eb6f8` |
| [RESEARCH.md](../../research/isigma-transfers/flt/RESEARCH.md) | `7e71cfd0a2da08143536443a2ea86c93aee24200eab69dbfc8e84384ff89a345` |
| [flt.tex](../../research/isigma-transfers/flt/flt.tex) | `d69446654f1879d80b3c1335346572bcfeeecacc0592678a5d8127784165b0ca` |
| [F.tex](../../research/isigma-transfers/flt/F.tex) | `d0ca211781e709035d00130e162b37231fc7a6320cd03b81acee3ad0236b6ce0` |
| [F-bib.tex](../../research/isigma-transfers/flt/F-bib.tex) | `5bc7d62b3090ddac1f0a2740cbeb87b40436aedcc094c203ed8d67c8a96e0c3e` |
