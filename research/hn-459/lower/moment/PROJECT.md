# Explicit six-chromatic planar unit-distance graphs

This directory supersedes the *upper* part of [the preceding local proposal](../PROJECT.md). The [full manuscript for publication](final.tex) gives

$$
          85\le n_6 < 2^{2^{2^{46}}}.
$$

Here $n_6$ is the smallest cardinality of a finite subset of the real plane whose induced unit-distance graph requires six colours. Its induced graph has a vertex-minimal subgraph with chromatic number exactly six. The [companion lower manuscript](../lower.tex) supplies the lower bound and proves that every finite point set requiring six or more colours has at least 459 unordered unit pairs. The unit-pair count applies to all unit pairs on those points.

Given any integer $e\ge0$, let $m=\max(2^{21},3e+1184)$, $h=\lceil\log_2 m\rceil$ and $J=63\cdot2^{40}+2^{35}h$. Theorem 1 specifies an algebraic point set and a rational probability on its unordered unit pairs. For $1\le k\le5$, if every periodic half-open square-grid colouring by $k$ labels has probability at least $2^{-e}$ of agreement at a random unit step, every such labelling of the point set has agreement above $2^{-e-21}$. The order, integer polynomial heights and dyadic isolating denominators and absolute endpoint numerators are below $2^{2^{J+1400m+4}}$. All coordinates lie in a common field of degree at most $2^J$. The proof is uniform in $e,k$ under the paper's finite interpretation in $\mathsf{ACA}_0$. Corollary 2 uses the internally proved rectangular five-colour result at $e=259025$. No unresolved rigidity hypothesis is used.

The graph is specified by an exact generator. It has not been expanded. A bound of $2^{\mathrm{poly}(e+2)}$ remains open. The [research guide](RESEARCH.md), [working notes](NOTES.md), [inventory and findings](INVENTORY.md), [verification output](checks46.txt) and [manifest](SHA256SUMS) cover the improved upper proof. The earlier [upper manuscript](../double.tex) attains 50 and the [first congruencing revision](double.tex) attains 47. Both are historical working revisions. The earlier lower manuscript and its evidence are unaffected.

This is a local proposal dated 21 December 2026 for a subsequent Peano Proofs release. The project restriction excludes building or publishing from here. The maintainer must give the final manuscript and companion their release filenames, compile and inspect both PDFs, update the index and published paths, and record the new version and tagged commit. No release identifier or independent referee decision has been assigned here.
