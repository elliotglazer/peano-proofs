# Versions, objections and diagnostics

17 December 2026 UTC. [Guide](../RESEARCH.md) · [Mathematical checks](ledger.md). The judgments below are the author's. Additional project review is confined to the draft passages expressly identified here. A program run is only evidence about the finite objects stated.

## OZG-D1. Preserved manuscript states

The original TeX, build log and PDF at each stage are retained together. CG04 and ET04 are the current papers, with byte-identical copies one level above this directory. Older copies are superseded and retain the objections below. Each link is to the source in the corresponding directory. [The full manifest](../SHA256SUMS) covers all artifacts other than the manifest itself.

| ID | SHA-256 of TeX | Change relative to predecessor |
| --- | --- | --- |
| [CG01](../drafts/01/coefficients.tex) | `5c09bc39179933f3c050c09a2bb1a5c371062760bf4e0cda9de99680d3269bce` | Fixed graph, monomial jets, subsets and comparison |
| [CG02](../drafts/02/coefficients.tex) | `4f52bcb868f65f732e66d16e85f9bb7dfe5772b73f57653876cb99032b3055d3` | Lattice and rank wording |
| [CG03](../drafts/03/coefficients.tex) | `9a382b09a8376bb753fb23db5212d869a681e01c5d0c0f42974f8ce6819adfde` | Precision scope, path length and order of jet and point restrictions |
| [CG04](../drafts/04/coefficients.tex) | `2c3ac89a6b6f93d01e5e06d78578fa3492fd42d5dd3d2f76fb59dc524b1e103a` | Page geometry only |
| [ET01](../drafts/et01/tower.tex) | `5e4de514c5dd2cc96c47cbe321be4d7281d20f74aaafb2115d058eea2e7458bb` | Simultaneous one-radius estimates, bounded passes and tower |
| [ET02](../drafts/et02/tower.tex) | `fa097b4077d7da82b40598b02aaab558282750c10c75555689e33c17afc04572` | Auxiliary contraction inequality, terminology and CG04 citation |
| [ET03](../drafts/et03/tower.tex) | `33a3e1567263f1be9b7f3ad558cfa93364e42427ad80f3b6cd78e180a3aa4288` | PS subsection correction and phase-average and arithmetic order details |
| [ET04](../drafts/et04/tower.tex) | `c1d6744d2b1c3d77162b36b9aeff30ecaed2a6bcb74e564149e87d73cbfb5ccd` | Vertical spacing only |

## OZG-F1. Rejected routes for coefficient height

[CG-N1–N2](../notes/choice.md) distinguish a possible weaker dependence on $L$ from a polynomial in its bit length. An entry of size $L$ used in a lattice map could cost a power of $L$ in $K$, too large for the latter target. Free coefficient variables in a jet equation can leave independent first derivatives in the lower step. Projecting such a span need not give the desired line. The proof from CG01 on uses external unit slots, selected power relations and a central integral graph. After the restriction, the residual jet ideal consists exactly of the terms of positive order. CG-02–04 of the [ledger](ledger.md) verify these maps. CG-05–07 check the consequences for the budget, projection and certificate. The direct alternatives are not invoked.

## OZG-F2. Integral diagonals and the size of a lattice operation

In the second project reader's review of CG01 lines 284–285 the statement excluding both diagonals from lattice maps was found false. The exponents $p_S$ in $\mathcal D$ are nonnegative. If every exponent is zero, both diagonals even act by the identity. CG02 corrects this. Integrality alone would not justify a lattice map with the required norm. The proof uses the diagonals only in the active equations. The changes of the central lattice involve the input shears for the power flags, signed maps $L_i,C_i$ and the pairing with unit slots. These maps do have the needed small norm. The order of inverses on the active equations was rechecked, including $p_S=0$, negative power endpoints and all-zero individual coefficient lists. The four residuals have a triangular solution and the inverse on the image with the word slot set to zero has norm at most one on each copy by integrality and nonvanishing of the coefficient vector, with no determinant factor growing with the dimension of the entire subset array. CG-03–06 recheck the retained reference flags, saturation, conditioning, height, index and packet deficit. The projection of a nonzero vector to a word copy is the point where simultaneous vanishing of all the polynomial coefficients is excluded.

## OZG-F3. Rank and special points

The same review of CG01 line 396 located the rank $3m+2$ at the wrong stage. This counts $m$ instances of two multiplicative paths and a shared loop, with the two units, after reduction to the multiplicative system. Full word systems at length $m$ can be much larger. CG02 identifies the correct object. CG-03, CG-05, ET-01 and ET-02 count the expansion back to the ambient word systems before any size estimate is used for them.

The specializations $y=1,2$ were also challenged. Deleting a constant path before differentiation would change the rank test. CG03 makes explicit that one forms the torus jet first and then specializes that flag. The mark and the varying coordinate are separate symbols, even when they have the same value. The case of zero exponent has the same jet calculation. The path to $2^p$ has absolute form length at most $2|p|\log 2$ including for $p<0$. CG-03 and CG-05 check the reparameterization and the estimate in both gauges. CG-06 checks that no independent constraint is added on root lifts. The common packet bound and ET-02's rational exceptions remain valid. A separate ambiguity concerned interpreting polynomial precision as an efficient algorithm. CG03 states the absolute-error meaning, which was rechecked against the actual enormous truncation length in CG-01 and CG-07. The CG04 page adjustment changes no argument.

## OZG-F4. Inherited error times disk radius

The principal objection to the elementary envelope is in [CG-N4](../notes/structural.md). If an inherited omitted-length error $\sigma$ entered with a factor of order $R+1$ in front of $\sqrt{\sigma}$, the putative choice of one radius for all grid diagonals could fail. At PS 11380–11395, 11775–11890 and 11902–11978, distinguish the edge used directly in the disk from comparison arrows assembled from previous stages. The first uses an actual meet or join with an input, and its signed defect and the generating energies have the uniform pre-accuracy bounds. The inherited term comes separately into an eighth root without the radius factor. ET-03 of the ledger gives the recheck for all such edges, band shifts and terminal uses, including the sweep. The review of ET01 by the second project reader also examined these passages, the localization recurrence per diagonal and the delayed enlargement of the localization parameter. ET-04 and ET-05 check its use with the common accuracy, the flags, the cost of frames and the order of choosing the midpoint count. No extrapolation to an arbitrary pasted comparison arrow is used.

## OZG-F5. Auxiliary exponents and the number of observations

ET01 §§4–5 received project review of the interval margin at $v'=200v^3$, the midpoint count and the visible-bit normalization. The suggestion to show $2\delta'+1/(4v')<1/(100v^3)$ is incorporated in ET02. The smallness condition on the midpoint length and the threshold mesh are checked again in ET-04 and ET-05. The tests use the normalized log of the register dimension, including the actual concatenation and placement multiplicities. At fixed $K,n$ each increasing polynomial mode count costs $O_{K,n}(1+\log B)$ in log size, which disappears after the indicated inner scaling and limit. There is no exchange with the later choice of $n$. ET02 also changes a reference to a slit to the cap actually used and cites CG04. CG04 alters no arithmetic input from CG02. ET-01 and ET-02 check the application of the comparison arguments identified in CG-V1, including the CG03 path and exceptional-point details.

## OZG-F6. Source locations and last changes

The two references to PS §19.2 in ET01 and ET02 pointed to a nonexistent subsection. The actual recovery and conversion are in §19.1. Both citations were fixed in ET03 and their uses are addressed by CG-05–07 and ET-05. ET03 also records the adjacent-layer sum and the order of the tables at PS §9.18. ET-04 rechecks the factors for the frame bound and the change of accuracy without changing those quantifiers. The underfull vertical box at a page break was addressed by relaxing only page-bottom alignment in ET04. The author read both final sources, including all changed passages and their consumers, checked the abstract and theorem against each argument, and compared the last changes. No assertion here implies that the second reader reviewed those final states independently.

A proposed strengthening to a global Maxwell identity elsewhere in the project is unnecessary to these arguments. The scope of OZ5 Appendix A controls the application here. No external preprint result has been added to the ledger's inputs.

## OZG-T1. Finite rational diagnostics

[Program](subset.py) SHA-256 `6e8917d50a2937e489c7e038a26759ee540ab115ffd422a3a56b0a3f07c5b5d7` · [Output](subset.txt) SHA-256 `8c14205f092f6041eca90e537e44112920a74292da68b38ecf516dbdcff86b2e`. The input list is literal in the program. The command `python3 checks/subset.py` from the growth directory used Python 3.9.6 with the standard library. Fractions are exact. No random seed or hidden file is used.

Insert and delete signed binary positions directly on the subset basis. For each chosen coefficient list and source vector check every output coordinate in the sum of the two ordered compositions against scalar multiplication. The cases include negative signs, repeated powers at different sites, several nonzero coefficients and an auxiliary all-empty list. The polynomial theorem assumes a nonzero polynomial. This small test of the operator identity permits the all-empty list. The 17,418 matrix entry checks passed. On $(3,-1)$ the intentionally inverted diagonal and the separately omitted exterior signs both produced a failed equality as required.

The second test translates powers at $y_0=2^p$ into polynomials in $y$ and back and checks the product of the solved correction with the truncated logarithm against $y-y_0$. This is the cancellation for $u=1,u'=y_0$. It covers $-5\le p\le6$, $1\le m\le8$ and $1\le l\le m$, including the constant jets. All 432 truncated equalities passed. No test of small instances proves the power flags, simultaneous lattices, dimensions, comparison, tower or general arithmetic theorem.

## OZG-T2. Assembly checks

From the growth directory, for each paper separately, run `tectonic -C --keep-logs --outdir OUTPUT NAME.tex` with Tectonic 0.17.0, a populated package cache, a fresh directory `OUTPUT` and `NAME` equal to `coefficients` or `tower`. The last original logs are [CG04](../drafts/04/coefficients.log) and [ET04](../drafts/et04/tower.log). They show no missing characters, unresolved references or overfull or underfull boxes. Build metadata and environments may affect PDF bytes. The TeX sources define the arguments.

The [archive checker](archive.py) is optional. From the growth directory run `python3 checks/archive.py --pdf --ps PATH` with `PATH` the exact local TeX of PS from CG-V1. The [recorded run](archive.txt) uses Python 3.12.14 and pypdf 6.21.4. It verifies the optional PS file digest and recognized subsection starts, snapshot equality, label and citation consistency, selected log diagnostics, page count, nonempty page streams, internal action targets and the pinned PS URL. It reruns the rational tests ignoring the Python version banner, compares selected ledger digests and checks the relative Markdown destinations in the intended directory layout. It does not establish glyph accuracy, inspect external web availability or evaluate mathematical assertions. Omit `--pdf` to avoid the pypdf dependency and `--ps PATH` to omit the local PS check. An initial run before producing the guide found precisely a pending guide destination. The recorded run is after supplying the final destinations.

Hashes of these checks and the PDFs are in [SHA256SUMS](../SHA256SUMS). Use `shasum -a 256 -c SHA256SUMS` from this directory's parent to verify. Neither the proof nor its interpretation in PA uses a software oracle or a numerical floating-point assumption.
