# A four-dimensional obstruction to bistellar equivalence with $\Sigma_1$ induction

**pl-four-isigma1-v1.0.0 · 19 December 2026 UTC · Protocol_A tracked author verification**

[Paper](pl-four.pdf) · [Complete TeX](pl-four.tex) · [Mathematical checks](../../research/isigma-transfers/pl/four-EDITION.md) · [Cumulative research handoff](../../research/isigma-transfers/pl/four-RESEARCH.md) · [Release hashes](SHA256SUMS)

Theorem 5.3 gives a certified combinatorial homotopy four-sphere for which $I\Sigma_1$ proves the failure of every proposed bistellar trace to the boundary of a five-simplex. Corollary 7.1 combines all four papers into one proof of $\forall d\,(P_d\leftrightarrow d\ne4)$, where $P_d$ is the assertion that every certified input admits such a trace in dimension $d$.

## Evidence and scope

The [original four-dimensional argument](https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/releases/v1.27.0/pl4.tex) supplies the geometric construction. The transfer treats the marked puncture, positive comparison data and the obstruction on the pair of cycles. The first application of witnessing fixes a complex, a certificate and a construction history before any putative trace is supplied. The exclusion is universal in the trace. These two steps avoid changing the order of the quantifiers. The complex and its record are specified by construction. No expansion of their full tables was run.

The positive part of Corollary 7.1 uses the [low](../pl-low-isigma1-v1.0.0/pl-low.pdf), [three-dimensional](../pl-three-isigma1-v1.0.0/pl-three.pdf) and [higher-dimensional](../pl-high-isigma1-v1.0.0/pl-high.pdf) papers. The [joint guide](../../research/isigma-transfers/pl/RESEARCH.md) records their application and the precise scope of the selector.

Codex prepared the manuscript and performed the author checks. The additional readings named in the linked records are internal. This is an informal mathematical argument. Its status carries no claim of independent refereeing or formal verification. The mathematical record identifies the applications, objections, changes and limits of the checks. The handoff distinguishes original notes, recovered text, alternatives and any missing intermediate versions.

## Edition

The source above is the complete article with its section inputs expanded. The [editable source](../../research/isigma-transfers/pl/four.tex) and all files in the following table belong to this same revision. The source can be typeset from this directory using Tectonic 0.17.0+20260731 with its TeX bundle available. Use the following command with the bundle cached.

```sh
tectonic --untrusted --only-cached --keep-logs pl-four.tex
```

The reading copy has 86 pages. The production check found no undefined references, missing characters, overfull boxes or empty pages. It checked 376 internal and 2 external PDF link annotations for valid targets or URL form. Link checks do not certify the contents of external sites. Rebuilding can change PDF metadata. The hashes here identify the deposited files.

| Component at this revision | SHA-256 of the deposited input |
| --- | --- |
| [four-EDITION.md](../../research/isigma-transfers/pl/four-EDITION.md) | `5f39a7f8debb8d8aa72c2ced9c99dea9f1505f07a1f5cabe19baacf4f8a78a74` |
| [four-RESEARCH.md](../../research/isigma-transfers/pl/four-RESEARCH.md) | `2b7f9dabfddb0780723fa5bff1c2b668a8ff6f149afc8701e1948446514bb394` |
| [four.tex](../../research/isigma-transfers/pl/four.tex) | `d1e46e1edae1c5b7aedce51d6cbf4dbc2ac3ba50a57761a3c79452e6806b5bdc` |
| [C.tex](../../research/isigma-transfers/pl/C.tex) | `9a3aa5ac67926c1345b142388a9e0664cc7458ea8fcc0c77189f4ce15b2e55d1` |
| [D.tex](../../research/isigma-transfers/pl/D.tex) | `36be1d79b893ff36aa25a8e0c34ddbcd67adcaefc4074b89905386c9469f6de0` |
| [Review/bars.tex](../../research/isigma-transfers/pl/Review/bars.tex) | `014ea48712dabdc263aba2273eaeb78f371cf22fe68e622a9ca533c774696ba2` |
| [Review/free-pairs.tex](../../research/isigma-transfers/pl/Review/free-pairs.tex) | `8c46c1c07864eabe8859e23a62d909acfbebc84c164e9bbdb2c6a88a114a884b` |
| [Review/width.tex](../../research/isigma-transfers/pl/Review/width.tex) | `12cfc35519a0d4ef2ebdf6debcb6315d0a1ef2e1d852949bece9ff40d6cb765f` |
| [Review/annuli.tex](../../research/isigma-transfers/pl/Review/annuli.tex) | `6ed2ddb3721831a7088455f3a122777a8934dccc2df3f679e80414181c1556b4` |
