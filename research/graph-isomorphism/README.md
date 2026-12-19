# Graph isomorphism in $I\Sigma_1$

Theorem 1.1 gives a deterministic $n^{O(\log n)}$ algorithm for arbitrary pairs of graphs. A successful computation also returns an isomorphism and generators of the automorphism group of the first graph. The group-theoretic input is the [classification theorem in this repository](../cfsg-transfer/Work/Papers/transfer.pdf).

**Edition `graph-isomorphism-v1.0.0` · 19 December 2026 · Protocol_A tracked author verification.** [Paper](graph.pdf) · [TeX](graph.tex) · [Integral and affine computations](Sections/Primitives.tex)

The following five parts give the main argument.

1. [Simple groups and permutation quotients](Sections/G1.tex)
2. [Primitive quotients and alternating actions](Sections/G2.tex)
3. [Inherited decompositions and exact transporters](Sections/G3.tex)
4. [An integer bound for the recursion](Sections/G4.tex)
5. [A single machine on pairs of graphs](Sections/G5.tex)

[Exact target](PROJECT.md) · [Application inventory](INVENTORY.md) · [Findings and repairs](FINDINGS.md) · [Research notes](RESEARCH.md) · [Reproduction and review](CHECKS.md) · [File hashes](SHA256SUMS)

[The edition record](EDITION.md) follows one machine and one time constant through the proof, including the affine transporter and the conversion to bit operations. The [source register](SOURCES.md) records the mathematical applications, including the comparison with the current classification paper. The [version register](../../verification/releases.md) gives the standalone release files.

The article specifies the machine by construction and proves its time and output guarantees. There is no packaged graph solver or formal proof of the arithmetic theorem in this edition.
