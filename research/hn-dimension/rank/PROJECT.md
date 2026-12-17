# A dimension-only corollary for the finite unit-distance construction

**H18-T.** This is a local proposal to amend *Finite six-chromatic unit-distance graphs in the plane*. Keep the certificate version, Corollary 17, and give an unconditional Corollary 18 whose only input is the integer dimension. Recover Corollary 2 exactly in dimension two.

For each integer \(d\ge2\), find a finite set in Euclidean \(\mathbb R^d\) whose graph \(G\) has **all** pairs at distance one as edges and satisfies

\[
\chi(G)=\left\lceil6(19/14)^{(d-2)/2}\right\rceil,\qquad
|V(G)|<\max\{2^{2^{2^{92}}},2^{2^d}\}.
\]

The same strict bound applies to the degree and height, meaning the maximum absolute coefficient, of some nonzero integer polynomial for each coordinate. There is no assumption about a supplied gap, certificate or colouring. The construction concerns one graph for each dimension. It does not determine the chromatic number of the entire space, the least possible order, or the optimal dependence on the dimension. The finite generators do not expand the large graphs.

The base edition is [Astra, Hadwiger–Nelson v1.0.0](https://github.com/elliotglazer/astra-6-3-math/tree/hadwiger-nelson-v1.0.0/hadwiger-nelson), article directory `releases/v1.21.0`. Its paper proofs and their internal dependencies remain linked project arguments. There is no unproved outside theorem added by the revision. The published simplex comparison is credited for provenance.

[Revised manuscript](double.tex) · [Unified diff](cor18.patch) · [Insertion alone](cor18.tex) · [Working notes and replay](RESEARCH.md) · [Verification ledger](VERIFICATION.md)

These files propose an edit to a single paper. No tag, publication, external posting, change of visibility or modification of the original article is part of this proposal.
