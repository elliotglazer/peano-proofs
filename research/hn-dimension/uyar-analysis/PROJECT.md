# Latitude pairs in three-space

17 December 2026. This local supplement concerns the three-dimensional case arising during the dimension-only Hadwiger–Nelson work. Its [manuscript](latitude.tex), [seven-page PDF](latitude.pdf), [verification ledger](VERIFICATION.md), [research guide](RESEARCH.md) and evidence are bound by the [manifest](SHA256SUMS). It is separate from the proposed Corollary 18 and leaves the planar result and earlier release tags unchanged.

## Target

For any eight measurable classes partitioning three-space and periodic under a full lattice, sample a uniform point modulo periods and an independent uniform direction on the unit sphere. The paper proves that the probability of the same label at the two endpoints of the resulting unit segment exceeds $2^{-67}$. The assertion includes ties for the densest class, unused labels, and all integral-period half-open grids of reciprocal integral mesh.

The resulting finite graph has chromatic number exactly nine. It is the induced unit-distance graph of a subset of $\mathbb Q(\sqrt 2)^3$ of order at most $2^{2^{1022}}$. Each coordinate has an integer defining polynomial of degree at most two and height at most the same bound. The graph is specified by a terminating search. The time and storage for carrying it out need not be comparable with the order bound. The paper makes no assertion of minimality, of a nine-colouring of the whole space or of a ten-chromatic graph.

## Scope

The fixed integer witness is Ali Uyar's Stage 2 record. The [companion project](../editor/nine/PROJECT.md) proves the required certificate checks, and the [squarefree-rotation argument](https://github.com/elliotglazer/astra-6-3-math/blob/hadwiger-nelson-v1.0.0/hadwiger-nelson/releases/v1.22.0/hopflight.tex) supplies the finite transfer. These project arguments, ordinary mathematics and the specified exact arithmetic checks give a paper proof with no conjectural assumption. No Lean, PA or other formal verification is claimed here.

The handoff is for local review, with no publication or new tag. The linked source ledger and shared Stage 2 supplement are required for a self-contained research package. Preserve their relative paths or update the links together if the package is moved.

