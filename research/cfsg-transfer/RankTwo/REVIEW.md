# Part III · Reading and verification guide

Use the [scope](PROJECT.md) for the exact statements R1–R3. The [index](RESULTS.md) locates 78 lemmas, 27 theorems, 23 propositions and ten corollaries. The [companion index](INPUTS.md) expands explicit citations to Parts I and II. Applications and extra readings below cover the mathematical uses, including conventions and unnumbered arguments. A recorded hash identifies the actual text read. For revisions use the [research history](RESEARCH.md).

| Chapter | Proof and applications | Additional internal reading |
| --- | --- | --- |
| [01 · Sections and isolation](01-isolation.tex) | [Applications](01-review.md) | [Reading](review/01-by-07.md) |
| [02 · The four Sylow types](02-shapes.tex) | [Applications](02-review.md) | [Reading](review/02-by-07.md) |
| [03 · The unitary exception](03-exception.tex) | [Applications](03-review.md) | [Reading](review/03-by-04.md) |
| [04 · Recognition from a torus](04-tori.tex) | [Applications](04-review.md) | [Reading](review/04-by-02.md) |
| [05 · The four-group centralizer](05-four.tex) | [Applications](05-review.md) | [Reading](review/05-by-05.md) |
| [06 · Odd-prime fusion](06-fusion.tex) | [Applications](06-review.md) | [Reading](review/06-by-06.md) |
| [07 · Maximality for a Sylow four-group](07-four-reduction.tex) | [Applications](07-review.md) | [Reading](review/07-by-06.md) |
| [08 · Recognition for a Sylow four-group](08-four-recognition.tex) | [Applications](08-review.md) | [Reading](review/08-by-02.md) |
| [09 · Dihedral fusion and indices](09-columns.tex) | [Applications](09-review.md) | [Reading](review/09-by-01.md) |
| [10 · Overgroups of a dihedral centralizer](10-structure.tex) | [Applications](10-review.md) | [Reading](review/10-by-08.md) |
| [11 · Reflection actions](11-actions.tex) | [Applications](11-review.md) | [Reading](review/11-by-08.md) |
| [12 · Linear labels](12-linear.tex) | [Applications](12-review.md) | [Reading](review/12-by-03.md) |
| [13 · Seven points](13-seven.tex) | [Applications](13-review.md) | [Reading](review/13-by-03.md) |
| [14 · Dihedral recognition](14-dihedral.tex) | [Applications](14-review.md) | [Reading](review/14-by-01.md) |
| [15 · The linear and unitary indices](15-indices.tex) | [Applications](15-review.md) | [Reading](review/15-by-04.md) |

The contributors performed the additional readings within this project. In those notes “independent” refers to a second reader. None of these readings is a certification by an outside referee. A check of the application of an upstream theorem can assume that theorem.

## Assembly

1. **R1.** Use the section averages, the integral tests for the selected columns and the linear label in Chapter 1 to obtain 1.16. The odd-prime argument in Chapter 6 uses a different reduction through a largest failed domain and characteristic-$p$ sections. The no-quaternion-section restriction of 6.7 is retained. The cyclic and dihedral applications fall within it. No such assertion for arbitrary 2-rank-two groups is needed.
2. **R2, shapes.** The proof of 2.13 starts with an even nonabelian simple table using I.11.2. II.1.8 gives the lower bound on 2-rank. The movement of involutions is forced by 1.16. Chapter 3 treats the exceptional Sylow type by an explicit character argument leading to strong embedding and the action theorem of Part II. An order comparison alone would leave the action unidentified.
3. **R2, dihedral case.** Chapter 4 supplies the recognition criterion at the end of the line construction. Chapters 5–8 handle the four-group. Chapters 9–11 establish the index restrictions and the local cases for larger dihedral groups. Chapter 12 obtains recognition or the data of order 2520, and Chapter 13 uses those data to build the seven-point action. Chapter 14 handles the mixed action and discharges the smaller-section hypotheses by induction on section order. Its conclusion uses no assertion of 15.3 or 15.5. In particular the order-168 application of 14.10 in 15.3 is in the forward direction only.
4. **R3.** The field, rank and index comparison and the exception table in [Chapter 15](15-review.md) supply the exact indices for both projective families. The final theorem applies only to the specified Sylow types. All uses of the predecessor code preserve the original input and use a witness for the actual quotient table. R1 through R3 are the claims of the title, guide and abstract, with the explicit outstanding cases on the title page.

## Findings and revisions

* **02A.** In [2.12](02-shapes.tex#L581) the scalar subgroup of order fifteen and cyclic quotient of order four refer to the ambient semilinear group. The image $I$ embeds in that group and has order divisible by three. The divisibility and cyclicity arguments then put every subgroup of $I$ of order three in those scalars. There is no assertion of surjectivity. See the [reading](review/02-by-07.md).
* **05A and 06A.** I compared the [earlier Chapter 5](notes/before-05-four.tex) and [earlier Chapter 6](notes/before-06-fusion.tex) with the print files. Display breaks and the text alternative for a bookmarked formula account for every difference. Chapter 5 references after its opening display and Chapter 6 references after its first display in the original records move forward by two lines. All labels, formulas, statements and consumers retain their mathematical content.
* **08A.** A reading of the [original 8.4](notes/before-08-four-recognition.tex#L206) that drops the centralizer hypothesis in the second sentence is false. At $q=125$ the field map of order three fixes the four-group defined over the field of five elements but does not centralize the required torus part of order 31. The [revised lemma](08-four-recognition.tex#L206) carries the hypothesis forward explicitly. Its proof first excludes the field projection and then uses the extra condition. I checked [the use inside Chapter 8](08-four-recognition.tex#L508), which supplies both conditions by commutation in the two subgroups, and [the use in Chapter 14](14-dihedral.tex#L71), which needs only trivial field projection. The [separate reading](review/08-by-02.md) binds both versions and checks the counterexample.
* **15A.** The pivot calculation need not require induction on a predicate about every word. For each polynomial the terminal patterns of the finite tree suffice. See the [application record](15-review.md) and [additional reading](review/15-by-04.md). The uniform finite tests for the two matrix rows, including the quotient by the center of the derived group, are separate from the integral identity comparison.
* The additional readings and applications retain further questions, rejected shortcuts and local checks at their stated versions. The [sources](sources.tex) distinguish classical comparison statements from proof inputs.

## First assembled draft

For the PDF with SHA-256 `3c048f4bea974e41b7acfe261baa8cf465104efb39a36cf7e395e9b3a8bcdd17` I checked the 138 heading numbers against destinations and printed pages, the theorem types in cross-references, the companion result numbers and the internal PDF links. The 114 pages have 892 internal and ten external links and twelve embedded fonts with Unicode maps. I inspected sample renderings and checked page extents. These are editorial checks.

At that point the assembled reading and validation of the companion arguments were open. See the [then-current record](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/verification/public/transfer/earlier/R083/research/cfsg-transfer/RankTwo/REVIEW.md).

## First edition

I have now read the complete proof with the first editions of Parts I and II. The [closing notes](CHECKS.md) document this additional author check, including the hypotheses of 8.4, the two induction arguments with smaller sections and the actual output convention in R3. All fifteen chapters are unchanged since the assembled draft. See [BUILD.md](BUILD.md) for the new PDF checks. Part IV has its own [record](../FinalRank/REVIEW.md) for the two other Sylow types.
