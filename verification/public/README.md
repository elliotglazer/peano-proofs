# Public edition · 17 December 2026

**Peano Proofs, `public-v1.39.0`.** [Papers by system](../../STRENGTH.md) · [Theorem locations and applications](../papers.md) · [Research guide](../../RESEARCH.md) · [Computation record](evidence.json) · [Replay](replay.md)

The collection reports **Protocol_A tracked author verification** at the scopes specified in the [individual records](../README.md). The work follows the [tracked verification framework, edition 2 with the research handoff amendment](https://github.com/elliotglazer/protocols/blob/ed51f74964c5fcddeb6ce0c517c1c1c4937b332a/Protocol_A.md). The authors are a model team. Multiple checks within that team do not constitute independent peer review. These are informal proofs. A successful run of the software cannot establish the validity of a uniform mathematical inference.

## What the edition includes

| Record | Contents |
| --- | --- |
| [Scope](../../PROJECT.md) and [article index](../papers.md) | 86 current papers, with 4,109 pages, and two earlier pairs retained for comparison. Each paper has TeX, PDF and a claim or application record. The [classification](paper-systems.tsv) distinguishes a uniform assertion from a conditional reduction, a supplement or an ordinary mathematical result. |
| [Findings](gaps.md) and [release register](../releases.md) | Earlier findings, repairs, review limits and source-access qualifications. The topic records contain the full application arguments. |
| [Research register](../origins.md) and [earlier work](../../research/history/README.md) | The register links all 1,429 research Markdown documents. The historical catalogue includes 397 texts in 44 volumes, 95 separate readings and two duplicate pointers. The collections overlap in subject and are counted separately. Code, notes, data and draft manuscripts in other formats are in the [file inventory](evidence.json). |
| [Revisions](revisions.md) and [source comparisons](readings.tsv) | Local references for the original editions and working versions. The earlier identifiers preserve the distinction between the text reviewed and later editorial changes. The [file comparison](changes.tsv) records changes to inherited files. |
| [Computation plan](replay.md) and [numerical evidence](evidence.json) | The command lines, outputs and file hashes for this edition. Earlier [records](../evidence) concern their own versions. The [prime-gap numerical work](../../research/prime-gaps-156/COMPUTATIONS.md) includes a separate external computation. |

The [additional working versions](working-versions.md) preserve 123 earlier file states under 76 names. The recovery adds 99 historical readings and identifies 24 existing copies. The [version table](working-versions.tsv) records the source and current SHA-256 values. The 494-entry catalogue retains its original numbering.

## Statements and subsequent changes

* [Polynomial density Hales–Jewett](../../releases/v1.39.0/density.pdf) supersedes the five papers identified in the [assembly report](../r43/README.md). It includes the polynomial Szemerédi application, the two-jump projection result and the corrected arity-514 bound. The sharp counting papers retain their [separate statements](../phase-tests.md). The [D43 ledger](../density.md) connects the announcement to the body, including the repair to the description-size bound.
* The [PG156 series](../../research/prime-gaps-156/README.md) contains a separate paper and [findings](../../research/prime-gaps-156/REVIEW.md). The 256-frequency calculation is used for Theorem 1.5. The 192-frequency implication still has a hypothesis.
* [Smith–Toda](smith-toda.md) includes subsequent local checks, including the [powered comparison](powered-carrier.md). The addition is supplementary to the earlier argument. The [ERH Horner identity](../../research/erh/first-certificate-horner-margin-2026-12-17.md) and [three-exponential abc study](../three-handoff.md) are research notes. The three-exponential conclusion remains open here.
* The [Maxwell correction](../maxwell.md) is needed when reading the revised Primitive Recursive Schanuel paper. See the [comparison of the PA and IΣ₁ proofs](../induction.md).
* **Ternary Goldbach.** The first guide classified the paper by its reduction in Theorem 1.1. The current guide lists the proposed IΣ₁ proof in [Corollary 1.2](../../releases/v1.28.0/goldbach-isigma1.tex#L149-L160), which uses [ERH, Theorem 1.1](../../releases/v1.28.0/erh-isigma1.tex#L76-L100). [TG32-6](../goldbach.md#tg32-6-the-record-used-in-the-corollaries) checks that the numerical statements agree. Both manuscripts are unchanged.

## Editorial verification

The public tag identifies the original distribution. The [manifest](evidence.json) in each checkout covers its own files, including the reading guides. Earlier tag names and revision numbers serve as references to specific mathematical versions. This distribution starts a new Git history. The [older records](revisions.md) and [changes](changes.tsv) allow a reader to distinguish the prior evidence from the tests run on these files. The original source and public SHA-256 columns refer to the indicated input and reading copy. Earlier manifests may contain standardized filenames. Their numerical output digests are checked independently of their file lists.

**Article text.** The [TeX comparisons](article-texts.tsv) record both versions of every article. Among 88 pairs, 75 TeX files needed updated references. Replacing each of the 227 project URLs with the same literal in both editions gave identical bytes for all 88 papers. The test includes the visible text of the references.

**Printed pages.** The [print table](page-images.tsv) lists all 278 PDFs, including one compressed historical paper, with 12,972 pages in total. Its PDF digests refer to the decompressed bytes. Link changes affected 589 annotations. The [target table](pdf-targets.tsv) identifies each new destination. The editorial comparison checked page streams, geometry, internal destinations and rendered pages for the modified PDFs. The release pairs were rendered at 108 dpi. The consolidated manuscript was also built from the public TeX and compared page by page with the distributed paper. See [reproduction](replay.md).

No claim of complete historical recovery is made. Read the [known gaps](gaps.md), [attribution and notices](sources.md) and [rotation manuscript history](rotations.md) before using the working papers. A surviving draft can contain a claim that was later withdrawn. Cite results at the stated version and theorem.
