# Public edition · 17 December 2026

**Peano Proofs, `public-v1.40.0`.** [Papers by system](../../STRENGTH.md) · [Theorem locations and applications](../papers.md) · [Research guide](../../RESEARCH.md) · [Computation record](evidence.json) · [Replay](replay.md)

The collection reports **Protocol_A tracked author verification** at the scopes specified in the [individual records](../README.md). The work follows the [tracked verification framework, edition 2 with the research handoff amendment](https://github.com/elliotglazer/protocols/blob/ed51f74964c5fcddeb6ce0c517c1c1c4937b332a/Protocol_A.md). The authors are a model team. Multiple checks within that team do not constitute independent peer review. These are informal proofs. A successful run of the software cannot establish the validity of a uniform mathematical inference.

## What the edition includes

| Record | Contents |
| --- | --- |
| [Scope](../../PROJECT.md) and [article index](../papers.md) | 86 current papers, with 4,122 pages, and three earlier pairs retained for comparison. Each paper has TeX, PDF and a claim or application record. The [classification](paper-systems.tsv) distinguishes a uniform assertion from a conditional reduction, a supplement or an ordinary mathematical result. |
| [Findings](gaps.md) and [release register](../releases.md) | Earlier findings, repairs, review limits and source-access qualifications. The topic records contain the full application arguments. |
| [Research register](../origins.md) and [earlier work](../../research/history/README.md) | The register links all 1,453 research Markdown documents. The historical catalogue includes 397 texts in 44 volumes, 95 separate readings and two duplicate pointers. The collections overlap in subject and are counted separately. Code, notes, data and draft manuscripts in other formats are in the [file inventory](evidence.json). |
| [Revisions](revisions.md) and [source comparisons](readings.tsv) | Local references for the original editions and working versions. The earlier identifiers preserve the distinction between the text reviewed and later editorial changes. See the [earlier reading copies](changes.tsv) and the [R44 changes](v140-changes.tsv). |
| [Computation plan](replay.md) and [numerical evidence](evidence.json) | The command lines, outputs and file hashes for this edition. Earlier [records](../evidence) concern their own versions. The [prime-gap numerical work](../../research/prime-gaps-156/COMPUTATIONS.md) includes a separate external computation. |

The [additional working versions](working-versions.md) preserve 123 earlier file states under 76 names. The recovery adds 99 historical readings and identifies 24 existing copies. The [version table](working-versions.tsv) records the source and current SHA-256 values. The 494-entry catalogue retains its original numbering.

## Statements and subsequent changes

* [Exponential unit-distance bounds](../exponential.md) extend the planar paper. The [evidence and findings](../../research/hn-exponential/VERIFICATION.md) distinguish the uniform Bessel estimate from the numerical inputs to Table 1. The [eight reviews and addenda](../../research/hn-exponential/review/README.md) are internal model reviews.
* [Polynomial density Hales–Jewett](../../releases/v1.39.0/density.pdf) supersedes the five papers identified in the [assembly report](../r43/README.md). It includes the polynomial Szemerédi application, the two-jump projection result and the corrected arity-514 bound. The sharp counting papers retain their [separate statements](../phase-tests.md). The [D43 ledger](../density.md) connects the announcement to the body, including the repair to the description-size bound.
* The [PG156 series](../../research/prime-gaps-156/README.md) contains a separate paper and [findings](../../research/prime-gaps-156/REVIEW.md). The 256-frequency calculation is used for Theorem 1.5. The 192-frequency implication still has a hypothesis.
* [Smith–Toda](smith-toda.md) includes subsequent local checks, including the [powered comparison](powered-carrier.md). The addition is supplementary to the earlier argument. The [ERH Horner identity](../../research/erh/first-certificate-horner-margin-2026-12-17.md) and [three-exponential abc study](../three-handoff.md) are research notes. The three-exponential conclusion remains open here.
* The [Maxwell correction](../maxwell.md) is needed when reading the revised Primitive Recursive Schanuel paper. See the [comparison of the PA and IΣ₁ proofs](../induction.md).
* **Ternary Goldbach.** The first guide classified the paper by its reduction in Theorem 1.1. The current guide lists the proposed IΣ₁ proof in [Corollary 1.2](../../releases/v1.28.0/goldbach-isigma1.tex#L149-L160), which uses [ERH, Theorem 1.1](../../releases/v1.28.0/erh-isigma1.tex#L76-L100). [TG32-6](../goldbach.md#tg32-6-the-record-used-in-the-corollaries) checks that the numerical statements agree. Both manuscripts are unchanged.

## Editorial verification

The [manifest](evidence.json) in each checkout covers its own files. Earlier assessments remain tied to the texts they examined. The [original reading-copy table](changes.tsv) remains unchanged. The [R44 table](v140-changes.tsv) records the digests of inherited files changed since `17aff1f722703291518ceacc1f29e9ef084190a1` and the additions, excluding the table itself and the manifest. The public tag binds both records. For the history preceding `public-v1.39.0` see the [edition register](revisions.md).

**Article text.** The [TeX table](article-texts.tsv) now covers 89 pairs and 240 project addresses. In the preceding 88 pairs, 75 TeX files needed updated references. Replacing the 227 project URLs by the same literal in the originals and the public copies gave identical bytes. The added article is a new mathematical edition. Its verified TeX and released TeX are identical. Its 13 project links include the new numerical inputs and research guide.

**Printed pages.** The [print table](page-images.tsv) covers 279 PDFs, including one compressed historical paper, with 13,008 pages in total. Its PDF digests refer to the decompressed bytes. The earlier [589 retargeted annotations](pdf-targets.tsv) retain their records. The new PDF was built with its public addresses. Its [19 web links](v140-links.tsv), 175 internal links and 36 rendered pages were checked separately. Release pairs are rendered at 108 dpi. See [reproduction](replay.md).

No claim of complete historical recovery is made. Read the [known gaps](gaps.md), [attribution and notices](sources.md) and [rotation manuscript history](rotations.md) before using the working papers. A surviving draft can contain a claim that was later withdrawn. Cite results at the stated version and theorem.
