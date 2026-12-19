# Review of the assembled odd-order argument

**Closing assessment · `odd-order-v1.0.0` · 18 December 2026 UTC.** See [scope and final checks C1–C7](CHECKS.md). Codex performed the author checks. Other readings were internal and are identified separately. The earlier [second-draft assessment](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/verification/public/transfer/earlier/R081/research/cfsg-transfer/OddOrder/REVIEW.md) and all earlier evidence apply at their own revisions. Use those revisions for their exact sources and numbering.

The [project](../PROJECT.md) fixes the domain and the goal. The [proof index](RESULTS.md) gives 136 lemmas, 36 theorems, 16 propositions and 23 corollaries in manuscript order. The four numbered definitions are left in the text. The counts are reading aids. The tables below concern the actual applications of these results.

## Reading the evidence in order

1. The chapter inventories below concern the [first assembly or earlier identified versions](https://github.com/elliotglazer/peano-proofs/tree/public-v1.41.0/research/cfsg-transfer/OddOrder). They are retained as written. Use their original file hashes or that revision where the wording or numbering has changed.
2. The [second readings](../AuditB1/README.md) trace the connected 172-page manuscript at that revision. The table gives the author’s reading and the internal cross-readings of the assembled version.
3. For the 171-page second draft use this evidence together with [A01–A11](../AuditB1/revision/assembly.md) and the linked [revision checks](../AuditB1/README.md#reading-the-second-draft). The original Chapter 7 treatment with different choices of the nilpotent subgroup, the separate Chapter 8 extension, the earlier Chapter 9 lifting lemmas and nonlinear projection, and the second proof of the intersection criterion in Chapter 10 have been superseded. The [result list](RESULTS.md) gives the surviving statements and their new locations.

4. For the tagged manuscript use the [closing readings](CHECKS.md#how-to-check-the-implication) and [further adversarial examination](../Closure/part1-extra.md). All changes to the mathematical text were in place in the second draft. The [version comparison](BUILD.md) distinguishes editorial changes in the edition.

## Chapter inventories and early readings

| Part | Required conclusion | Inventory | Additional reading |
| --- | --- | --- | --- |
| 1 | Primitive recursive records, admissible induction and least section | [Arithmetic](01-review.md) | [Induction across the book](review/01-by-02.md) |
| 2 | Solvable groups, transfer, coprime action and free automorphisms | [Solvable groups](02-review.md) | [Checks of solvability and fusion](review/02-by-10.md) |
| 3 | Common fields, ordinary characters and integral induction | [Fields and characters](03-review.md) | [Field and module checks](review/03-by-04.md) |
| 4 | Local uniqueness, Hall subgroups and prime length | [Local uniqueness](04-review.md) | [Changing local groups](review/04-by-02.md) |
| 5 | Planes, prime sets, fusion, packet counts and complements | [Planes](05-review.md) | [Cyclic transfer and separation](review/05-by-06.md) |
| 6 | All ordinary or exactly one reciprocal pair with precise actions | [Configuration](06-review.md) | [Both orientations](review/06-by-05.md) |
| 7 | The signed array, orientation lemmas and one-inner exclusion | [One inner group](07-review.md) | [Character and packet applications](review/07-by-03.md) |
| 8 | Moving summands, kernel bound, supporting families, normalizer test | [Both actions](08-review.md) | [Kernel and extension checks](review/08-by-10.md) |
| 9 | Ordinary splitting and all-ordinary noncovering | [Ordinary groups](09-review.md) | [Ordinary argument](review/09-by-07.md) |
| 10 | The last character comparison, field obstruction and pair exclusion | [Elementary pair](10-review.md) | [Checks of the reordered proof](review/10-by-09.md) |
| 11 | Exhaustive case split and the original table conclusion | [Assembly](11-review.md) | [Chapters 5–7 in context](review/05-07-by-07.md) and [final implications](review/01-by-02.md) |

The cross-readings are by other contributors in the same Codex project. Some reviewers also worked on upstream material or earlier versions. The terms “independent” and “author” in those notes describe that division of work. All reviews remain internal to the project. A favorable check on a particular implication is subject to its upstream hypotheses. No model response is taken as an external theorem.

## Findings of special importance

| ID | Question | Resolution and version |
| --- | --- | --- |
| R1 | Can a change of fields, groups or ranks require induction beyond the stated theory? | The [arithmetic audit](review/01-by-02.md) treats the actual predicates. The intermediate fields require a finite certificate of their field structure. Unbounded algebraic-integrality witnesses use existential induction and finite collection. The [field review](review/03-by-04.md) records corrections to these arguments. |
| R2 | Does intersection of a product with a normalizer factor automatically? | No. The [cyclic calculation](05-planes.tex) now lifts a representative and uses conjugacy of Sylow subgroups in a smaller product whose kernel has order prime to the acting prime. The [comparison and negative example](06-review.md) isolate the missing step. |
| R3 | Can all actions be treated as abelian from the outset? | The image of an inner group is abelian before the kernel has been bounded. The kernel may initially be nonabelian. The [corrected variance calculation](08-review.md) uses its abelianization, and the [order-27 test](review/08-by-10.md) makes the correction sharp. |
| R4 | Is the original Hall subgroup still available after regrouping? | The centralizer factor $N$ can move across the decomposition. The [two orientations](review/06-by-05.md) and [diagonal proof](08-reduction.tex) establish $N=1$ before applying the stronger conclusion on the inner primes. The exceptional kernel of order 7 is handled later. |
| R5 | Does the diagonal proof depend on a later ordinary theorem? | The shorter proof uses the separation and packet results in Chapter 5, the Hall alternatives in Chapter 6, and the supporting-family estimate in Chapter 8. It precedes the two-alternative test of Theorem 9.2. See [the final chain](11-review.md). |
| R6 | Is testing orders and cyclic restrictions sufficient for a character assertion? | The [order-nine example](03-example.tex) has integral restrictions to all cyclic subgroups, but a coefficient $2/3$. The original Lemma 8.22 checked whole nilpotent subgroups. This is now [Theorem 3.28](03-packets.tex), applied four times. The [other packet checks](review/09-by-07.md) must be assessed on their own hypotheses. |
| R7 | Which earlier local assumptions were actually removed? | The [assembled reading](review/05-07-by-07.md) checks the changes of Hall subgroups, the two one-inner alternatives, and the sources of the normalizer hypotheses. It distinguishes the conditional earlier configuration from its use after proving the local statements. |
| R8 | Can a rank vary without being part of the failure witness? | [A01](../AuditB1/revision/assembly.md) requires a witness for the joint predicate. The field descent includes its certificate and a decreasing positive integer. The [bounds on character realization](../AuditB1/revision/arithmetic.md) include the lift of the residue calculation. |
| R9 | Could the prime-order assertion of Corollary 2.23(iii) apply to an even complement? | The [counterexample](../AuditB1/revision/objections.md) rules this out. The statement now explicitly imposes oddness on both assertions and [A02](../AuditB1/revision/assembly.md) lists the relevant hypotheses in the applications. |
| R10 | Does descent of irreducible matrices automatically decompose an arbitrary module? | [Proposition 3.25](03-characters.tex#L1509) proves the missing comparison by evaluating intertwining maps on the specified realizations. It does not assume preservation of simplicity for an unrelated coefficient field. |
| R11 | Can the completion argument use odd order without circularity? | [Theorem 4.10](04-uniqueness.tex#L522) obtains oddness from the plane formula and uses a precise section hypothesis. The [two applications](../AuditB1/revision/completion.md) occur on opposite sides of Theorem 11.1. |

The individual ledgers preserve additional objections, changes, examples and scope limits, including those specific to earlier versions. A digest in one of those records refers to the version named there. The [manifest](SHA256SUMS) identifies the files in this edition. The [history](RESEARCH.md) explains the editorial changes and records that the original Chapter 10 file is historical.

## Closing findings

The following checks concern the [second manuscript](https://github.com/elliotglazer/peano-proofs/tree/public-v1.41.0/research/cfsg-transfer/OddOrder) and the unchanged statements in the first tagged edition. The [adversarial examination](../Closure/part1-extra.md) gives the arguments and tests. The author resolution is recorded in C1–C7. These are internal mathematical checks.

| ID | Objection or failure test | Resolution |
| --- | --- | --- |
| R12 | Is the class-function extension valid with fusion only between chosen representatives? | Theorem 3.28 requires every conjugate in the full local subgroup to belong to the local class. [The four uses](../AuditB1/revision/assembly.md) cover the entire order condition or use the normal Hall subgroup to return to it. Conjugating a whole direct factor of a nilpotent test group gives inflation. [C2](../Closure/PartI/03.md), [C5](../Closure/PartI/07.md) and [C6](../Closure/PartI/09.md) give these checks. |
| R13 | Does a freely acting odd group have to be cyclic? | No. The order-63 action over the field of 43 elements in [§7.1](../Closure/part1-extra.md) permutes the eigenspaces of an element of order seven. The weaker cyclic Sylow property suffices for [9.17–9.19](09-ordinary.tex#L810). The subgroup argument in [10.8](10-finish.tex#L589) puts the required complement in the actual normalizer and proves cyclicity for the families in [10.11](10-finish.tex#L791). The eigenvalue proof of 10.1 is used under that stronger premise. |
| R14 | Can an arbitrary cyclic subgroup be counted in the abelianization of the kernel? | No. A central line in the unitriangular group of order $r^3$ can disappear. [The proof by lower central layers](10-finish.tex#L25) uses the order of the abelianization to force irreducibility. Freeness then gives distinct scalar actions on successive nonzero layers. This proves the required bound even when the original image vanishes. |
| R15 | Is an order-$q$ lift available for a specified order-$q$ automorphism? | It need not be, as the action of order nine through a quotient of order three illustrates. [9.19](09-ordinary.tex#L877) only uses existence of an element of that prime order in the normalizer, already implied by divisibility. Its own action is determined by 2.23(iii). See [C6](../Closure/PartI/09.md). |
| R16 | Does a single variance estimate handle all degrees in the norm obstruction? | At degree three over five elements it does not exclude a cell of size one. [10.5](10-finish.tex#L260) counts monic cubics with two prescribed values instead. The argument is valid starting at degree three and the conclusion after doubling requires odd characteristic. |
| R17 | May a difference endomorphism be cancelled on the entire auxiliary group, or the field power map applied to arbitrary group elements? | Neither step is required. [10.6](10-finish.tex#L314) uses a norm sum on the image of the difference and changes only the scalar data, preserving the three prime-field translation exponents. [C7](../Closure/PartI/10.md) checks the noncommuting products, exponents, fixed elements, inversions and degree comparison. |

The [original plan and initial cases](RESEARCH.md) include obligations on routes later replaced. The local proof addresses the missing diagonal normalizer condition in [8.22–8.23](08-reduction.tex#L735) before using 9.2. The earlier coherent-map calculation is unnecessary to the disjunction in [6.17](06-configuration.tex#L896), [7.23](07-one-inner.tex#L1434), [9.23](09-ordinary.tex#L1191) and [10.12](10-finish.tex#L854). Its outstanding source-specific applications have no place as unproved premises of the new argument.

The [author check](CHECKS.md) closes the remaining review identified at the previous revision, including 2.23(iii) and the last paragraph of 3.25. For the applicable standard see [Protocol A, edition 2 with the 16 December amendment](https://github.com/elliotglazer/protocols/blob/ed51f74964c5fcddeb6ce0c517c1c1c4937b332a/Protocol_A.md). The designation records author verification within this edition's stated scope. It carries no claim that further errors are impossible.

The classical theorem is identified at the start of [the published paper by Feit and Thompson](https://msp.org/pjm/1963/13-3/pjm-v13-n3-p.pdf#page=3). Its use here is to identify the target. The [other sources](sources.tex) guide comparisons. No published theorem or software output is invoked to infer the arithmetic result from the ordinary theorem. The intended proof has no essential numerical computation external to the exposition.
