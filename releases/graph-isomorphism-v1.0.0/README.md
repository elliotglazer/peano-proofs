# Graph isomorphism with $\Sigma_1$ induction

**graph-isomorphism-v1.0.0 · 19 December 2026 UTC · Protocol_A tracked author verification**

[Paper](graph.pdf) · [Complete TeX](graph.tex) · [Mathematical checks](../../research/graph-isomorphism/EDITION.md) · [Cumulative research handoff](../../research/graph-isomorphism/RESEARCH.md) · [Release hashes](SHA256SUMS)

Theorem 1.1 proves in $I\Sigma_1$ that a single deterministic multitape machine decides isomorphism of simple labelled graphs on $n$ vertices in $n^{O(\log n)}$ time. On success it returns an isomorphism and at most $n^4$ generators of the automorphism group of the first graph.

## Evidence and scope

The machine and a positive integer $c$ are fixed before the input. For every $n\ge0$ the step bound is $2^{cL(n)^2}$, where $L(n)$ is the least $j$ with $n+2\le 2^j$. The proof follows the general graph algorithm of [Hajiaghayi and JafariRaviz](https://github.com/mahdi-jfri/GraphIsomorphismLog2). It uses [the classification on multiplication tables](../cfsg-transfer-v1.0.0/transfer.pdf) and the bounded application of the primitive group order theorem specified in the [source inventory](../../research/graph-isomorphism/SOURCES.md). The [final comparison](../../research/graph-isomorphism/SOURCES.md#release-comparison) checks the 13 passages used from the classification manuscript against this edition.

The [computations](../../research/graph-isomorphism/COMPUTATIONS.md) and [replay record](../../research/graph-isomorphism/CHECKS.md) test the conventions and the proposed corrections on finite instances. The proof of the time bound is mathematical. The edition supplies neither an executable implementation of the complete solver nor a degree-sensitive bound.

Codex prepared the manuscript and performed the author checks. The additional readings named in the linked records are internal. This is an informal mathematical argument. Its status carries no claim of independent refereeing or formal verification. The mathematical record identifies the applications, objections, changes and limits of the checks. The handoff distinguishes original notes, recovered text, alternatives and any missing intermediate versions.

## Edition

The source above is the complete article with its section inputs expanded. The [editable source](../../research/graph-isomorphism/graph.tex) and all files in the following table belong to this same revision. The source can be typeset from this directory using Tectonic 0.17.0+20260731 with its TeX bundle available. Use the following command with the bundle cached.

```sh
tectonic --untrusted --only-cached --keep-logs graph.tex
```

The reading copy has 47 pages. The production check found no undefined references, missing characters, overfull boxes or empty pages. It checked 129 internal and 325 external PDF link annotations for valid targets or URL form. Link checks do not certify the contents of external sites. Rebuilding can change PDF metadata. The hashes here identify the deposited files.

| Component at this revision | SHA-256 of the deposited input |
| --- | --- |
| [EDITION.md](../../research/graph-isomorphism/EDITION.md) | `ae6e27b24b85027beb123d592f3edc4dab3784cf02db55e68ac798e0a037b96e` |
| [RESEARCH.md](../../research/graph-isomorphism/RESEARCH.md) | `7ccae5bdc4fe55aa7257d8e2513fab6d7e567260d302d8f879f88a83f2132432` |
| [graph.tex](../../research/graph-isomorphism/graph.tex) | `583bf1e66dc6c146327f86c89b22aa12d9fc17bf698b1eb1dd06453cd0cffd81` |
| [Sections/G1.tex](../../research/graph-isomorphism/Sections/G1.tex) | `8f0c7d36724883eb5d086794d823560f8188f79e54c58faacfee167a6a3942ce` |
| [Sections/G2.tex](../../research/graph-isomorphism/Sections/G2.tex) | `7802e452bf793c5efd49376277d64f2ae31e5f1e00bfc6d39fed182984de82f5` |
| [Sections/Primitives.tex](../../research/graph-isomorphism/Sections/Primitives.tex) | `f299e686643665b22c3d84d3d41104aa72fb3b05dfb9a816369614320e1ffb59` |
| [Sections/G3.tex](../../research/graph-isomorphism/Sections/G3.tex) | `7cac0fa65e3a332bbbcfa12b4a8f5b810fab8657db6d2f53ead2ed4f9061b392` |
| [Sections/G4.tex](../../research/graph-isomorphism/Sections/G4.tex) | `6a79b938d5104197d29a1f6f77b842f7105f27cd6ad3d1fd1df915769b8dab7d` |
| [Sections/G5.tex](../../research/graph-isomorphism/Sections/G5.tex) | `28fdbe010ae8d5682525eab04a382275f28cfaf765be7784cefd9a5446fd7c63` |
