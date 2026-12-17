# Fermat's Last Theorem · Verification inventory

[Project brief](PROJECT.md) · [Research handoff](RESEARCH.md) · [Findings](FINDINGS.md) · [C3](history/c3/flt.tex)

This inventory uses [Protocol_A, edition 2 with the handoff amendment](https://github.com/elliotglazer/protocols/blob/ed51f74964c5fcddeb6ce0c517c1c1c4937b332a/Protocol_A.md). The mathematical checks are tracked author checks by model contributors. The argument is a paper proof about derivability in first-order PA. Neither an expanded formal proof nor external peer review is claimed.

## Claims and dependencies

The two routes meet at Theorem 1.1. In the following ledger each link into the third assembly leads to the actual module reviewed. The early versions retain their original checks. An effective family of separate arithmetic proofs for ordinary exponents is weaker than the target.

| Claims and consumers | Proof and application check |
| --- | --- |
| FL-01. Single number sentence, arithmetic coding and powers. All sections. | [Statement](drafts/flt/c3/front.tex), [§2](drafts/flt/c3/notation.tex), [FL-A01](checks/applications.md). The needed arithmetic tables, uniform witnesses and elementary calculus are in [Peano ERH §2](../../releases/v1.24.0/erh.tex#L334-L724). |
| FL-02. Norm division, prime lists, cubic and quartic descents. Used in §§4, 6 and 7. | [§3](drafts/flt/c3/small.tex), [FL-SM01–05](checks/small.md) and [FL-A02](checks/applications.md). Integer arithmetic, least number induction and ring identities give the argument. |
| FL-03. Fifth-power descent. Used in §6 only. | [§4](drafts/flt/c3/five.tex), [FL-F01–03](checks/small.md), [FL-A02](checks/applications.md). The integral basis, order comparisons, Euclidean calculation, units and transformed descent are proved directly. |
| FL-04. Arithmetic evaluation ring, local volume and change of coefficients over the Gaussian field. Used by the one-row inequality in §5. | [§5](drafts/flt/c3/rational.tex), [FL-R01–03](checks/rational.md), [FL-A03–04](checks/applications.md). The companion article is needed for the local filtered volume rules, including real shifts and the different term at two. |
| FL-05. Single packet with two equal leaves, admissibility, scalar energy and frame. Used at §6. | [§5](drafts/flt/c3/rational.tex), [FL-R04](checks/rational.md) and [FL-A04](checks/applications.md). Inputs are the companion article's arithmetic comparison, with the nonspanning frame permitted, and its signed energy formula. |
| FL-06. Simultaneous flags, metric and contact integral, giving the direct proof at arbitrary exponents. | [§6](drafts/flt/c3/triangle.tex), [FL-R05–06](checks/rational.md), [FL-A05](checks/applications.md), FL-01–05. |
| FL-07. Maximum and multiplicative implications internal to PA. Used in the second proof. | [§7](drafts/flt/c3/bound.tex), [FL-A06](checks/applications.md), [FL-W05–06](checks/wiles.md), FL-01–02. The multiplicative variant is an additional implication. |
| FL-08. Proof generation for a fixed standard box and its external correctness criterion. | [§8](drafts/flt/c3/expansion.tex), [FL-W01–06](checks/wiles.md), [FL-A06](checks/applications.md). The published input is Wiles, Theorem 0.5, May 1995, applied only to ordinary rationals. The companion Taylor–Wiles reference documents the proof history. |
| FL-09. Application at a closed cutoff, giving the second proof. | [§9](drafts/flt/c3/conclusion.tex), [FL-A06](checks/applications.md), [FL-W06](checks/wiles.md), FL-07–08, [arithmetic abc, Theorem 1.1](../../releases/v1.25.0/abc.tex#L186-L211) with its [own verification inventory](../abc/VERIFICATION.md). |
| FL-10. Source methods and quantitative comparisons, including hypotheses unused at the proofs. | [Bibliography](drafts/flt/c3/bibliog.tex), [FL-SR01–05](notes/alpoge-ferm.md), [FL-SR06–08](notes/source-route.md), [FL-TG01–03](notes/triangle-grid.md). No theorem of a preprint or proof library is assumed. |
| FL-11. Diagnostic arithmetic and assembly. | [FL-C01–02](checks/diagnostics.md). The checks are reproducible examples. Both mathematical arguments stand independently of the programs. |

## Versions and review scope

* [C1](history/c1/flt.tex) `8c908de11d3f03d6aecb462543ed62bac23d47aeb0e739eeee543d947753308f` and [components](drafts/flt/before-c2/SHA256SUMS). The [earlier module set](drafts/flt/c1/SHA256SUMS) gives the [pre-C1 text](history/pre-c1/flt.tex) as described in FL-O07. The initial single-box reduction was conditional on a closed arithmetic bound.
* [C2](history/c2/flt.tex) `152ba60eed9c6dd2e2a7dc96a5ef78ccfdea6ccfc704245cf96e0399087f1d91` and [components](drafts/flt/c2/SHA256SUMS). The first direct assembly uses the companion comparison. Its separate reduction permits either a maximum or a multiplicative constant.
* [C3](history/c3/flt.tex) `f31780c33ddaeb56ad1a81e482f6f5f148b7fc39eba1fa52fe52594d38247d2b` and [components](drafts/flt/c3/SHA256SUMS). The second route now uses [R29](../../releases/v1.25.0/abc.tex), SHA-256 `7b2fff0ef3c37731635c62eda8ab6ea8688be4722cc173e1d957c81d7e186bd0`. C3 changed the statement of scope, comparison at index two, final application and bibliography. All other proof sections are unchanged from C2. The additional check of this assembly is [FL-A01–06](checks/applications.md).

The remaining review at the C3 stage is a match to the final assembled height theorem and its internal arithmetic proofs, with recheck of the first route and the final article. The linked second proof has no dependency on that theorem. This inventory preserves those two distinct scopes.


## Fourth assembly and application match

[C4](history/c4/flt.tex), SHA-256 `3b58349c5ad5239e04e11c47e77d8f2379a377d7282be4aa22196c3391696de9`, with [component hashes](drafts/flt/c4/SHA256SUMS), is the assembled Fermat text of 17 December 2026. The version-specific FL-01–11 inventory above is carried forward with these checks.

| Claims | C4 proof locations and verification |
| --- | --- |
| FL-01–03 | [Statement](drafts/flt/c4/front.tex), [arithmetic](drafts/flt/c4/notation.tex), [orders three and four](drafts/flt/c4/small.tex), [order five](drafts/flt/c4/five.tex). [FL-V01–02](checks/final.md) and [FL-C4G01–02](checks/c4-grid.md). Only the integration-domain convention changed. |
| FL-04–06 | [One row](drafts/flt/c4/rational.tex) and [triangle](drafts/flt/c4/triangle.tex). [FL-R07](checks/rational.md), [FL-V03–04](checks/final.md) and [FL-C4G03–04](checks/c4-grid.md). FL-V03 identifies the named statements, exact TeX identifiers, source locations and hypotheses in the companion [height project](../height/PROJECT.md). See also [FL-O08](FINDINGS.md). |
| FL-07–09 | [Bounds](drafts/flt/c4/bound.tex), [finite expansion](drafts/flt/c4/expansion.tex), [conclusion](drafts/flt/c4/conclusion.tex). [FL-W01–06](checks/wiles.md), [FL-V04](checks/final.md) and [FL-C4G05–06](checks/c4-grid.md). The prime reduction was made explicit in the separate index-two comparison. |
| FL-10–11 | [References](drafts/flt/c4/bibliog.tex), unchanged. The [source comparisons](notes/alpoge-ferm.md), [other preprints](notes/source-route.md) and [published theorem](checks/wiles.md) retain their versions. [FL-V05](checks/final.md) records reassembly, diagnostic output and visual review. |

This is Protocol_A tracked author verification of the Fermat article. Both contributors read the assembled paper. These are model author checks, without a claim of independent human review or mechanical verification. The direct argument uses the linked arithmetic height proof and the second uses the linked arithmetic abc proof. The application check in this ledger does not stand in for either project's own review of its internal proofs. No additional external conjecture is assumed.


## FL-V06. Integration into R30

[FL-AR1–5](checks/reader04.md) cover C4 after the last substantive revisions. I checked the closed prime reduction and bases, the three descents, the ramification calculation, the frame and metric, the numerical contradiction, the Wiles application on the fixed finite box, and the final quantifiers against [the full height text](../height/drafts/assembly-02/height.tex) and [abc](../../releases/v1.25.0/abc.tex). See [HR34–37](../height/checks/assembly02.md) for the affected height interfaces. The outcome remains Protocol_A tracked author verification of the two arguments. The second uses an unexpanded finite proof generator. [FX01–05](extra/packet-check.md) and [CG-01–03](compare-grid/arithmetic-evidence.md) are additional diagnostics outside the proof. The [edition record](../../verification/height-articles.md) and [replay](../../verification/height-articles/reproduction.md) identify the final artifacts and commands.
