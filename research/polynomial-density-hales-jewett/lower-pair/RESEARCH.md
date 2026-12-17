# Guide to the pair geometry

Read [the project scope](PROJECT.md) and [the ledger](LEDGER.md), then [the research note](notes/geometry.md). The note records the distinction between calibration and selection, the use of two untreated sets of sites, and the characteristic-two obstruction. It is a mathematical account written with the final proofs and intermediate drafts at hand. The TeX drafts are the original partial and revised proofs. [Local reader](read.tex) places the three modules in order with their prerequisites through the change-of-basis lemma. For the final application see the sibling diagram and count chapters listed under LP-10.

## Version history

* [Finite masks](drafts/01-select.tex) remains the current text.
* [Working rank proof](drafts/00-unfinished.tex) is incomplete. The [first complete text](drafts/01-profile.tex) was followed by [the present text](drafts/02-profile.tex), specifying how much of the placement is retained, and the timing of the choice of extensions at a prescribed endpoint.
* [Initial symmetry attempt](drafts/00-shear-unfinished.tex) is incomplete and includes a false strengthening. See LP-06 before using it. [Revised sampling](drafts/01-shear.tex) uses the idealizer. [Present sampling](drafts/02-shear.tex) also states the independence of the subspace selection from the placements, and the admissibility of data in assertions about a single conditional marginal.
* [Finite tests](checks/probes.py) and [output](checks/probes.txt) are optional examples and adverse controls. The proof uses the estimates themselves. [Manifest](SHA256SUMS) binds these records, [input hashes](INPUTS.sha256) the direct local source readings. The latter list identifies the versions at this review. A later assembly may incorporate further changes in adjacent chapters.

The earlier idea of forcing a generic block matrix symmetric with all its off-diagonal blocks in $T$ fails. The weaker idealizer conclusion suffices after projection. A continuation should preserve the order in which the joint law is fixed, linear data are kept, and the missing entries of a matching are restored by change of basis. The probability bound here does not handle arbitrary nonlinear probes of the selected positions.
