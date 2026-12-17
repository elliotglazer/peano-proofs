# Nine-chromatic graphs in three-space

This is a research supplement to the dimension-only corollary work, dated 17 December 2026. The files are [the TeX manuscript](nine.tex), its [PDF](nine.pdf), [the proof of the certificate inputs](BASE.md), [verification records](SOURCES.md) and [research guide](RESEARCH.md). Their hashes appear in [SHA256SUMS](SHA256SUMS).

For every colouring of $\mathbb R^3$ by eight measurable classes periodic under a common full-rank lattice, draw a uniform point modulo the lattice and an independent uniform unit direction. The target is a probability strictly greater than $2^{-136}$ that the two endpoints have the same label. A largest class may be chosen regardless of empty labels or ties. The result applies to every positive integral grid period and every reciprocal positive integral mesh.

The geometric target is a finite set in $\mathbb Q(\sqrt 2)^3$ whose induced unit-distance graph has chromatic number exactly nine. Order and integer defining polynomial height are at most $2^{2^{2044}}$, and polynomial degree is at most two. A generating construction suffices. The result gives no comparable running-time estimate and makes no claim that all of three-space is nine-colourable. No assertion about an exact 10-chromatic graph is needed or obtained.

The proof uses a programmed integer check of the linked Stage 2 certificate and a linked project proof of the squarefree-rotation construction. It has no conjectural hypothesis. There is no Lean or other formal verification claim for this extension. The supplement is local review material. It does not replace the recommended Corollary 18, alter an earlier release, authorize publication or constitute a new tag.
