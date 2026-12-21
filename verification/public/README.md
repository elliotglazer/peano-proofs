# Public edition · 21 December 2026

**Peano Proofs, `public-v1.46.0`.** [Papers by system](../../STRENGTH.md) · [Theorem locations and applications](../papers.md) · [Research guide](../../RESEARCH.md) · [Computation record](evidence.json) · [Replay](replay.md)

The collection reports **Protocol_A tracked author verification** at the scopes specified in the [individual records](../README.md). The work follows the [tracked verification framework, edition 2 with the research handoff amendment](https://github.com/elliotglazer/protocols/blob/ed51f74964c5fcddeb6ce0c517c1c1c4937b332a/Protocol_A.md). The authors are a model team. Multiple checks within that team do not constitute independent peer review. These are informal proofs. A successful run of the software cannot establish the validity of a uniform mathematical inference.

## What the edition includes

| Record | Contents |
| --- | --- |
| [Scope](../../PROJECT.md) and [article index](../papers.md) | 134 current papers, with 12,180 pages, and seven earlier pairs retained for comparison. Each paper has TeX, PDF and a claim or application record. The [classification](paper-systems.tsv) distinguishes a uniform assertion from a conditional reduction, a supplement or an ordinary mathematical result. |
| [Findings](gaps.md) and [release register](../releases.md) | Earlier findings, repairs, review limits and source-access qualifications. The topic records contain the full application arguments. |
| [Research register](../origins.md) and [earlier work](../../research/history/README.md) | The original register, its [continuation](transfer/notes.md), the [Part VI index](../origins.md#part-vi), the [uniform abc index](../origins.md#uniform-abc), [the graph papers](../origins.md#six-colours-in-the-plane) and [the rank papers](../origins.md#rank-of-elliptic-curves) link all 4,729 research Markdown documents. The historical catalogue includes 397 texts in 44 volumes, 95 separate readings and two duplicate pointers. The collections overlap in subject and are counted separately. Code, notes, data and draft manuscripts in other formats are in the [file inventory](evidence.json). |
| [Revisions](revisions.md) and [source comparisons](readings.tsv) | Local references for the original editions and working versions. The earlier identifiers preserve the distinction between the text reviewed and later editorial changes. See the [earlier reading copies](changes.tsv), the [R44 changes](v140-changes.tsv), [1.41](v141-changes.tsv), [1.42](v142-changes.tsv), [1.43](v143-changes.tsv), [1.44](v144-changes.tsv), [1.45](v145-changes.tsv) and [the current changes](v146-changes.tsv). |
| [Computation plan](replay.md) and [numerical evidence](evidence.json) | The command lines, outputs and file hashes for this edition. Earlier [records](../evidence) concern their own versions. The [prime-gap numerical work](../../research/prime-gaps-156/COMPUTATIONS.md) includes a separate external computation. |

The [additional working versions](working-versions.md) preserve 123 earlier file states under 76 names. The recovery adds 99 historical readings and identifies 24 existing copies. The [version table](working-versions.tsv) records the source and current SHA-256 values. The 494-entry catalogue retains its original numbering.

## Elliptic curves

The [rank papers](../../research/bsd-rank/README.md) comprise a synthesis, eleven companions and a series of sixteen volumes. The [source register](../../research/bsd-rank/SOURCES.md) distinguishes manuscript versions, classical background and internal arithmetic proofs. See the [specific qualifications](../../research/bsd-rank/FINDINGS.md).

## The papers on Σ₁ induction

The [34-page abc paper](../../releases/abc-isigma1-v1.0.0/abc.pdf) extends the argument in the Fermat paper to variable $N$. It gives the four-exponential threshold in IΣ₁ and a finite search for the best constant at any positive rational loss. See the [applications](../../research/abc-isigma1/VERIFICATION.md), [research notes](../../research/abc-isigma1/RESEARCH.md) and [checks](../../research/abc-isigma1/CHECKS.md).

The [reading guide](transfer/README.md) gives the order of the eight classification papers and the application to graph isomorphism. It also links the papers on Fermat, odd zeta values, prime gaps, Vojta and PL Poincaré. The ten papers in public edition 1.41 occupy 663 pages. Including eight supporting papers brings that edition’s additions to 1,563 pages. The 126 pages of [Part VI](../../research/cfsg-abelian/EDITION.md) in 1.42 bring the eight current classification papers to 1,068 pages. Its [review](../../research/cfsg-abelian/REVIEW.md) and [computations](../../research/cfsg-abelian/COMPUTATIONS.md) are separate.

Each entry in the [release register](../releases.md) links to the statement, the paper and the checks of its proof. The [version catalogue](transfer/versions.md) includes 60 earlier readings. The [reproduction instructions](transfer/checks.md) describe the calculations and the checks of 43 inventories. See [the qualifications](gaps.md#the-papers-on-σ₁-induction) for the scope of the mathematical claims and the missing drafts.

## Statements and subsequent changes

* [Exponential unit-distance bounds](../exponential.md) extend the planar paper. The [evidence and findings](../../research/hn-exponential/VERIFICATION.md) distinguish the uniform Bessel estimate from the numerical inputs to Table 1. The [eight reviews and addenda](../../research/hn-exponential/review/README.md) are internal model reviews.
* [Polynomial density Hales–Jewett](../../releases/v1.39.0/density.pdf) supersedes the five papers identified in the [assembly report](../r43/README.md). It includes the polynomial Szemerédi application, the two-jump projection result and the corrected arity-514 bound. The sharp counting papers retain their [separate statements](../phase-tests.md). The [D43 ledger](../density.md) connects the announcement to the body, including the repair to the description-size bound.
* The [PG156 series](../../research/prime-gaps-156/README.md) contains a separate paper and [findings](../../research/prime-gaps-156/REVIEW.md). The 256-frequency calculation is used for Theorem 1.5. The 192-frequency implication still has a hypothesis.
* [Smith–Toda](smith-toda.md) includes subsequent local checks, including the [powered comparison](powered-carrier.md). The addition is supplementary to the earlier argument. The [ERH Horner identity](../../research/erh/first-certificate-horner-margin-2026-12-17.md) and [three-exponential abc study](../three-handoff.md) are research notes. The three-exponential conclusion remains open here.
* The [Maxwell correction](../maxwell.md) is needed when reading the revised Primitive Recursive Schanuel paper. See the [comparison of the PA and IΣ₁ proofs](../induction.md).
* **Ternary Goldbach.** The first guide classified the paper by its reduction in Theorem 1.1. The current guide lists the proposed IΣ₁ proof in [Corollary 1.2](../../releases/v1.28.0/goldbach-isigma1.tex#L149-L160), which uses [ERH, Theorem 1.1](../../releases/v1.28.0/erh-isigma1.tex#L76-L100). [TG32-6](../goldbach.md#tg32-6-the-record-used-in-the-corollaries) checks that the numerical statements agree. Both manuscripts are unchanged.

## Editorial verification

The [manifest](evidence.json) covers this checkout. The [change table](v143-changes.tsv) compares the edition with the public tree at `c14ceae7bf61d1821e9f8345e06855e878e6fa06`, omitting the table itself and the manifest. The tag fixes both. The [1.42 comparison](v142-changes.tsv), [1.41 comparison](v141-changes.tsv), [1.40 comparison](v140-changes.tsv) and [original reading-copy table](changes.tsv) retain their earlier records. See [the edition register](revisions.md).

**Article text.** The [TeX table](article-texts.tsv) covers 141 pairs with 12,645 pages. It records 551 project addresses in the source files, including link macros. The ten papers of 1.41 and the supporting PA paper on Vojta have identical PDF and TeX bytes to the versions reviewed. For the seven earlier classification papers see [the source and page comparisons](transfer/articles.tsv) and [editorial changes](transfer/checks.md#text-and-page-comparisons).

**Printed pages.** The [print table](page-images.tsv) covers 364 PDF files with 24,075 pages, including drafts, duplicate copies and one compressed historical paper. The digests use decompressed PDF bytes. The [annotation table](pdf-targets.tsv) identifies 943 retargeted links, 589 from the first edition and 354 from edition 1.41. There are separate tables of web addresses for [the R44 article](v140-links.tsv), [the 51 PDFs added in 1.41](v141-links.tsv), [Part VI](v142-links.tsv), [uniform abc](v143-links.tsv), [the graph papers](v144-links.tsv), [the rank papers](v145-links.tsv) and [the revised graph papers](v146-links.tsv). See [the printing instructions](replay.md#printing-and-file-comparisons).

No claim of complete historical recovery is made. Read the [known gaps](gaps.md), [attribution and notices](sources.md) and [rotation manuscript history](rotations.md) before using the working papers. A surviving draft can contain a claim that was later withdrawn. Cite results at the stated version and theorem.
