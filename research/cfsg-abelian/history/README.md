# Part VI · The sixteen-chapter draft

[Read the sixteen chapters](abelian-sylow.tex) · [Find a statement](RESULTS.md) · [Later manuscript](../../cfsg-transfer/Abelian/README.md)

This is the **18 December 2026 partial draft** of *Abelian Sylow $2$-subgroups*. It reaches the reduction in Proposition 1.3 and the first Janko group in Theorem 16.4. Theorems 1.1 and 1.2 are targets here. With an elementary abelian Sylow group of order eight and a nonsoluble involution centralizer, the case $q>5$ remained open in this draft. The [later Part VI](../../cfsg-transfer/Abelian/abelian-sylow.tex) has 31 chapters and a separate review record.

## Reading the old argument

The [original guide](DRAFT.md) and [project statement](PROJECT.md) set the scope. The [result index](RESULTS.md) links all 56 headings to this edition of the TeX. The [earlier inputs](INPUTS.md), [reading record](REVIEW.md), [finite checks](COMPUTATIONS.md) and [research handoff](RESEARCH.md) document the arguments and revisions known at that stage. Statements of progress and open problems in these seven notes refer to the original date.

The following differences are useful when comparing the two manuscripts.

| Earlier argument | Later clarification |
| --- | --- |
| [Chapter 4](abelian-sylow.tex#L834-L854) | [Simplicity of the projective factor](../../cfsg-transfer/Abelian/04-quadratic.tex#L26-L37) is proved before passing to quotients. |
| [Chapter 7](abelian-sylow.tex#L1517-L1557) | [The transitivity lemma](../../cfsg-transfer/Abelian/07-rotations.tex#L19-L61) assumes $r\ge1$ and defines the scalar field before the nonabelian Sylow case. |
| [Chapter 8](abelian-sylow.tex#L1910-L1932) | [The common-centralizer formula](../../cfsg-transfer/Abelian/08-components.tex#L195-L214) records a separate projection $u_J$ for each simple factor. |
| [Chapter 11](abelian-sylow.tex#L2640-L2645) | [The proof of Lemma 11.1](../../cfsg-transfer/Abelian/11-columns.tex#L76-L90) gives the coset product explicitly. The calculation uses agreement on intersections and avoids the extra Sylow and fusion hypotheses in the power formula of I.2.18. |

## Provenance

The Abelian tree `7fb7bcaed04683b3add3462387f011a59ccb1532` is identical at source revisions `47c57dbcd5e6b6a695d95b0c669e58785ef170f6` and `a353e318d13a88a08780c78c7e65853d8389bec6`. These identifiers distinguish the earlier source used in comparisons from the later manuscript. The [source inventory](SOURCES.tsv) records the original SHA-256 values for the 20 TeX files and seven notes, checked against the original manifest.

* The master file was expanded in its own input order. Each of the sixteen chapter ranges is byte-identical to the corresponding original. Only the title marker, the description of source links and the link targets in the surrounding TeX were edited. The earlier papers and catalogue in the TeX point to `public-v1.41.0`. The original short revision identifiers remain in the source notes.
* The old README appears as [DRAFT.md](DRAFT.md). Each of the seven notes has a dated heading link. Internal references now lead to the expanded text or to the relevant public files. The inventory lists the other editorial changes. The original page numbers are retained for comparison.
* The computational record refers to the shared programs, data and outputs. This reading includes no separate typeset copy or duplicate execution records. The historical comparisons do not certify the later manuscript.

[Reading-copy hashes](SHA256SUMS) cover every other file here, in UTF-8 with LF line endings.
