# Dimension-only amendment to the finite planar paper

**HS-T.** Keep Corollaries 2 and 17 of *Finite six-chromatic unit-distance graphs in the plane* intact. Add one corollary whose only free input is an integer dimension \(d\ge2\). Find a finite set of points in \(\mathbb R^d\) for which the graph \(G\) of **all** unit-distance pairs satisfies
\[
 \chi(G)=\lceil 6(19/14)^{(d-2)/2}\rceil,\qquad
 |V(G)|<\max\{2^{2^{2^{92}}},2^{2^d}\}.
\]
Each coordinate is a root of a nonzero integer polynomial of degree and height below that same bound. Height means the maximum absolute coefficient. The plane specialization is exactly the paper's headline. The assertion is unconditional. No supplied agreement bound, certificate or colouring is needed. There is no optimality claim or statement of equality for the chromatic number of an entire Euclidean space.

[Complete TeX](double.tex) · [Patch](cor18.patch) · [New corollary](cor18.tex) · [Rationale and reproduction](RESEARCH.md) · [Tracked verification](VERIFICATION.md)

The local proposal starts from the [Astra collection at hadwiger-nelson-v1.0.0](https://github.com/elliotglazer/astra-6-3-math/tree/hadwiger-nelson-v1.0.0/hadwiger-nelson). Its existing internal proof archive and compatible transfer theorems remain the starting point. The proposal adds one page in the test build. It modifies no external repository, release, tag or access setting.
