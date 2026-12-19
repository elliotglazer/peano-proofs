# Bistellar moves on three-dimensional homotopy spheres with $\Sigma_1$ induction

**pl-three-isigma1-v1.0.0 · 19 December 2026 UTC · Protocol_A tracked author verification**

[Paper](pl-three.pdf) · [Complete TeX](pl-three.tex) · [Mathematical checks](../../research/isigma-transfers/pl/three-EDITION.md) · [Cumulative research handoff](../../research/isigma-transfers/pl/three-RESEARCH.md) · [Release hashes](SHA256SUMS)

Theorem 14.2 gives a primitive recursive choice of a trace to the boundary of a four-simplex from a finite complex and its accepted link, loop and integral homology certificates. Its correctness for all inputs is provable in $I\Sigma_1$.

## Evidence and scope

The paper treats evolution on compact intervals, local limits and the backward extension before constructing the finite histories. The sweepout and restart proofs apply to one prescribed history. The [review of their order](../../research/isigma-transfers/pl/Review/order.md) and [history argument](../../research/isigma-transfers/pl/Review/history-logic.md) explain which estimates must precede the finite induction. The two parts share the predicates of [PL spheres, §1](https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/releases/v1.29.0/pl-spheres.tex#L158-L258). The [joint guide](../../research/isigma-transfers/pl/RESEARCH.md) describes all four editions.

The estimates and witnessing argument are mathematical. No numerical evolution, exhaustive enumeration of surgery histories, implemented trace selector or practical time bound is claimed. The source checks and the deliberately defective fixture are recorded in the mathematical checks.

Codex prepared the manuscript and performed the author checks. The additional readings named in the linked records are internal. This is an informal mathematical argument. Its status carries no claim of independent refereeing or formal verification. The mathematical record identifies the applications, objections, changes and limits of the checks. The handoff distinguishes original notes, recovered text, alternatives and any missing intermediate versions.

## Edition

The source above is the complete article with its section inputs expanded. The [editable source](../../research/isigma-transfers/pl/three.tex) and all files in the following table belong to this same revision. The source can be typeset from this directory using Tectonic 0.17.0+20260731 with its TeX bundle available. Use the following command with the bundle cached.

```sh
tectonic --untrusted --only-cached --keep-logs pl-three.tex
```

The reading copy has 93 pages. The production check found no undefined references, missing characters, overfull boxes or empty pages. It checked 446 internal and 1 external PDF link annotations for valid targets or URL form. Link checks do not certify the contents of external sites. Rebuilding can change PDF metadata. The hashes here identify the deposited files.

| Component at this revision | SHA-256 of the deposited input |
| --- | --- |
| [three-EDITION.md](../../research/isigma-transfers/pl/three-EDITION.md) | `c0a54d0691c45a39299a3ce11476071002241a106b3a06d24a8106656fb8c68a` |
| [three-RESEARCH.md](../../research/isigma-transfers/pl/three-RESEARCH.md) | `ee8052cd6ee6f4728960081473c16cc68cb64af7d55ce5bf01b0116877f9b2ac` |
| [three.tex](../../research/isigma-transfers/pl/three.tex) | `f6015ad199791f81a4a94dce45ca142d8fefaba0513c1720cfc300eea5ec9b9f` |
| [Review/evolution.tex](../../research/isigma-transfers/pl/Review/evolution.tex) | `414b36bec273e852885a9781526f7423d81563bacd68e3222b66c5eeaa0ff051` |
| [A.tex](../../research/isigma-transfers/pl/A.tex) | `01211923520de18baadadaa34e0aef1f77659f0e01f5c73d5f97fd40301c0919` |
| [Review/rigidity.tex](../../research/isigma-transfers/pl/Review/rigidity.tex) | `b29eb52db874ccdb19eeb96c20f4ebf8078232e260179a1a90e2f41a1751164b` |
| [Review/history-logic.tex](../../research/isigma-transfers/pl/Review/history-logic.tex) | `e311e720371a302f5c3da20a56a8f429ca02e836bd76ad1d8d8371753d4f2bf2` |
| [B.tex](../../research/isigma-transfers/pl/B.tex) | `724f57bf745ef6777e95f53bca77913c7a2a78b23afc2f76418b88ea2a623ee9` |
