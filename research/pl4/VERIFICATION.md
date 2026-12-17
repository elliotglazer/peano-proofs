# PL4 · Author verification inventory

17 December 2026 UTC. This is the local mathematical inventory for the PL4 manuscript assigned to v1.27.0. It links the [problem](PROJECT.md), [research guide](RESEARCH.md), [findings](FINDINGS.md), the two application records below and the [repository record](../../verification/pl4.md). All references to [the framework](https://github.com/elliotglazer/protocols/blob/ed51f74964c5fcddeb6ce0c517c1c1c4937b332a/Protocol_A.md) concern author verification. Additional readings have their own scopes and versions. They do not constitute external refereeing or mechanical proof.

## P4-V01 · Version and status

**Protocol_A tracked author verification.** The manuscript for v1.27.0 is *A combinatorial counterexample to the four-dimensional PL Poincaré conjecture in Peano arithmetic*. The checked [TeX](../../releases/v1.27.0/pl4.tex) has SHA-256 `8ea1aec35f21a73e214ed06104b75e5b31fed1ce29c278d88ca12a0ad6cd63e0`. The [221-page PDF](../../releases/v1.27.0/pl4.pdf) has SHA-256 `d2739618e124c3753101ac45b14ae8464bd3bfa9240680e36f5ae04911008bdc`. P4-R18–19, P4-K and the [closing comparison](assemble/closing.md) identify the assembled checks. At this version there is no known unresolved mathematical or source premise in the stated proof. The [repository record](../../verification/pl4.md) governs release and tag status.

[Assembly a7](drafts/a7/pl4.tex) carries the explicit working notice. Its SHA-256 is `54f31193a633f7bc67c7a50a367c93839d116e23fae25825c2e1a7e76daa8175`. The [input table](drafts/a7/check_history.tsv), SHA-256 `80dd5ffcf097d476ab55a701eae6538ccaf94dfe7ea5980df6e2e8bb9365afe2`, binds the source of each of its 35 modules and of the seven earlier assemblies to a preserved file, hash and inclusive range. The [history check](checks/history-tests.md) records individual assembly digests and their replay versions. Earlier findings refer to their stated versions only. Follow the linked corrections and later consumer checks when using them. The [project draft](PROJECT-draft.md) has SHA-256 `c2ebb8ce77d1887bc21cb55877984cbad6052f7e138869f517269bae5c9071a4`. The [current brief](PROJECT.md), SHA-256 `174f744ba04e8ac09a9c5fff5841ac90cd0a11062532505e2a6e3bade7be6e12`, clarifies that the statement imposes no bound on the length, intermediate sizes or labels in the universal test. No complexity result about shortest successful traces is claimed. In P4-R02 the empty face belongs to every link complex. Only vertex links are tested in $C$. These clarifications leave the two predicates of §1 unchanged.

The notice in a7 belongs to that working version. The final assembly replaces exactly the opening, motions and page modules by [g25](drafts/g25/front.tex) and [g26](drafts/g26). The [binding at the end of P4-T06](checks/history-tests.md) gives the affected ranges. The claims and scope of the revised opening are checked in P4-R18, including the precise direction of each comparison and the uses of the two original classes. The two short list introductions in P4-F34 repair the PDF destinations. The paper proves its stated finite-move assertion in first-order PA and excludes a rational PL identification with the standard sphere. The verification uses the complete mathematical argument, with no smooth comparison or preprint theorem as a premise.

## P4-V02 · Claim and application ledger

The two detailed ledgers, [P4-R](rank-record.md) and [P4-K](cloud-record.md), form part of this inventory. Each gives the actual application of its inputs, including elementary ones. P4-R01 compares the title, abstract, main statement and extra rational PL assertion with the proofs required. Its subsequent entries cover §§1–7 and §§25–33. P4-K covers §§8–24. The references below give a route from those claims to the more detailed working checks. The labels are in the TeX source. The complete order is also visible in [the a7 input table](drafts/a7/check_history.tsv).

| Inputs and target | Proof, application and checks |
| --- | --- |
| §1, §2. Numerical predicates, arithmetic tables, unbounded finite lists and countable coefficient constructions | `main:formula`, `num:tables` through `num:value`. P4-R01–02, [P4-A01–03](checks/arithmetic-review.md) and [P4E arithmetic](review/energy/arithmetic.md). Applied throughout, especially at `cl:finite` and the final induction. |
| §§3–6. Rational PL charts, changes of local presentation, edge loops, dual blocks, vertex links and integral bases | `pl:chart` through `pl:link-moves`, `pa:paths` through `pa:duality` and `geo:closed`. P4-R03–05, [P4-G01–13](checks/geometry-review.md), [piece and path tests](review/energy/geometry.md), [slope and group challenges](review/price/positive.md). Applied in §§7, 10–13, 16–18, 25–33. |
| §7. Paired trace pin and polar test for three products | `pin:main` through `pole:paired`. P4-R06, [P4-H01–03, H12](checks/handle-review.md), [PR-S01–06](review/price/support.md). Needed for the simultaneous width support, ordinary fractions, discriminants and jet independence in §§17–18 and 25–31. |
| §8. Coherent comparisons, unbounded field complexes, relative bars, colimits and arithmetic construction | `cl:cells`, `cl:coherence`, `cl:forest`, `cl:multibars`, `cl:iterate`, `cl:bound`. P4-K03–06, P4-R07, [P4-A04–12](checks/arithmetic-review.md), [grid review](review/grid/README.md), [tree calculation](assemble/tubes.md). Applied to every subsequent algebraic construction. |
| §§9–13. Disk operations, PL transport, mixed rows, lifts, cap, excision and product | `cl:spatial`, `cl:angletest`, `cl:cap`, `cl:deck`, `cl:product` and `cl:finite`. P4-K07–15, [P4-U01–14](checks/spatial-review.md), [the mixed-row comparison](assemble/rows.md), [excision challenge](review/covers/README.md). Required in all swept, planar, annular and sewing applications and for the exterior comparison of §32. |
| §§14–18. Signed sectors, coefficients, sweep, removal of width and retractions | `cl:bare`, `cl:polynomial`, `cl:sweep`, `cl:width`, `cl:regular` and `cl:volume`. P4-R08 and P4-K, [P4-L01–10, L18–21](checks/read-local.md), [PR-T](review/price/sweep.md), [TR-01–04](review/transfer/01-fractions.md). P4-L18 and [P4-F20](FINDINGS.md) correct the free-letter inference in P4-L08. Applied in §§19–31, including the actual length-zero representatives. |
| §§19–24. Planar labels, representations, annular comparison, graded gauge cochains and torus jets | `cl:planar`, `cl:exact`, `cl:graphs`, `cl:slots`, `cl:torusjet` and their preceding arguments. P4-K, P4-R08, [P4-L10–17, L22](checks/read-local.md), [ARL4-I1–8](review/arrays/inputs.md). Inputs to §§25–31. |
| §§25–28. Full cuff comparisons, the two annular balances, lift and charge tests, the cable | `cl:handle`, `pg:relative`, `cl:torus`, `cl:seam`, `ch:target` and `cl:cable`. P4-R09–10, [P4-H04–11](checks/handle-review.md), [P4-P01–04, P10](checks/page-review.md), [P4-W01–05, W11, W14](checks/sewing-review.md), [PR-H](review/price/strict.md), [TR-05–09](review/transfer/02-charges.md). Used for both coefficients in §§29–31. |
| §§29–31. Page estimate, scalar match, positive sector and survival | `pg:bound`, `pgon:scalar`, `pgon:bound`, `sw:signs`, `sw:survival` and `cl:detect`. P4-R11–12, [P4-P05–12](checks/page-review.md), [P4-W06–16](checks/sewing-review.md), [the ordering challenge](review/arrays/backwards.md), [TR-10–14](review/transfer/03-cable-polygon.md), [TR-15–19](review/transfer/04-restoration.md), [P4-A13](checks/arithmetic-review.md). These prove independence before any change of puncture. |
| §§32–33. Prescribed puncture, arbitrary move contexts and number conclusion | `pl:rules` through `pl:comparison`, `main:conclusion`. P4-R13, [P4-G14–16](checks/geometry-review.md), [P4E-41–47](review/energy/hinge.md) and [the assembly challenge](review/arrays/a0-assembly.md). This use of `cl:finite` tests a single arithmetical predicate after the prescribed exterior has been attached. |

The effects of the revisions are tracked by the [findings register](FINDINGS.md), [CLN35 onward](notes/cloud-findings.md), P4-R14 onward and the additional records linked there. The [integration guide](assemble/README.md) binds complete intermediate readings. The [downstream check](checks/cloud-consumers.md) follows the local obstruction into the additional collar, page, sewing and PL comparisons. The [a5 comparison](assemble/review-i.md) also checks cross-section order, including the two forward references that use only separate preliminary calculations.


## P4-V03 · Mathematical inputs and editions

The foundational metatheory is classical first-order logic. The witness and model steps are given in §2 and P4-R02. P4-R and P4-K identify the elementary finite arguments grouped by application, including the unbounded versions that need a fixed arithmetic test. The two OpenAI preprints, their related Lean sources, the archive of Alpöge, Anonymous and Claude and the earlier Peano manuscript are method or scope references. The [source guide](checks/sources.md) and [inventory](source-map.tsv), SHA-256 `f3a522f5d57782693d1f7fd669a71f133061eb4883c4ccbe1a5c41fc845f4056`, give the precise editions, paths, comparisons and the separate optional source-byte command. [P4-K01–02](cloud-record.md) gives the locations, publication data, versions read and scope of the two published terminology comparisons. Neither an external theorem from a preprint nor a theorem of a particular disk formalism is being assumed. The manuscript gives the arguments for the needed variants, including the arithmetic.

## P4-V04 · Computations

The [offline replay table](checks/replay.tsv) lists the script, working directory, complete command, expected standard output and check ID. Paths are relative to `research/pl4/`. The [program and output hashes](checks/replay-manifest.txt) use SHA-256. For a7 and for the final version the table has digest `9e6eea28887f1581cb12c9fc4b899b0c84d329d718dae550118afa10707a8e44` and the inventory has digest `f2034e3e3039c0c3d483918220cc7c9da2ae7f40690f0630d390a919afff74b6`. The [a7 copies](drafts/a7) preserve this binding. Each command uses `python3 -I -B` and standard-library modules. On the final files all 14 commands were rerun under Python 3.9.6 with a successful exit, empty standard error and exact byte agreement on standard output. The additional comparison of all 57 supplied upstream files also matched P4-T04. Records below give the input definitions, expected properties and adverse tests.

| ID | Check | Scope |
| --- | --- | --- |
| [P4-T01](checks/geometry-tests.md) | Piece, move and polynomial examples | Seam circuit words, selected stellar changes, projection of free pairs and Fricke expansions. |
| [P4-T02](checks/page-tests.md) | Page geometry | Four paths, signs, winding counts, long chord and terminal integer bounds. |
| [P4-T03](checks/page-tests.md) | Cyclic matching words | Through six arcs, including the downward test at a valley. |
| [P4-T04](checks/sources.md) | Version inventory | 57 records, 35 line intervals, 57 target labels and rejection controls. External comparison is separate. |
| [P4-T05](checks/jet-tests.md) | Truncated jets and gauge | Includes a premature merger, exceptional gauge tests and parallel axes. |
| [P4-T06](checks/history-tests.md) | Assembly history | Byte comparisons and SHA-256 of the preserved source occurrences. |
| [P4-T07](checks/transfer-tests.md) | Stationary bars | Normalization, shuffle and contraction, including incorrect conventions. |
| [P4-T08](checks/page-tests.md) | PL angular marks | Refined displacements, inverse maps and the old half-turn defect. |
| [P4-C01–04](checks/cloud-tests.md) | Local and coherent calculations | Shift signs, planar surgeries, current-algebra Laplacian and suspended kernel comparisons. |
| [P4-C05–06](checks/cloud-tests.md) | Reordered operations and modules | Oriented trees, permutation signs, signed cuts, block differential, shifted module projection and wrong-unit controls. |

The [repository replay instructions](../../verification/pl4/reproduction.md) also include the supplemental [integration diagnostics](assemble/README.md), [Laurent tests](review/price/examples.md), [positive-data challenges](review/price/positive.md) and [ordering checks](review/price/page.md). The [witness examples](assemble/certificate.md) and [predicate tests](review/energy/predicates.md) test the two predicates on small cases. The [relative collapse analysis](review/arrays/stellar.md) gives a further comparison with edge subdivisions. None of the numerical examples supplies the complex of §33, all its move traces, or an unlimited verification of the algebra. The proof gives finite rules with termination arguments for its objects. The full witness lists for that specific example have not been expanded. No software assertion, sampled check, formal axiom from a proof assistant or numerical approximation is used as a mathematical premise.

## P4-V05 · Reproduction and scope of review

The [assembler](combine.py), SHA-256 `faa629f66e6ee222aa8e8d6444315b92e9cd822f80d6128e2f3f5e007345a08f`, reads the TeX modules under this directory. Run these from `research/pl4/` to check a standalone release against those released inputs. The second command checks the local replay file hashes, with commands and byte comparisons as above.

```sh
python3 -I -B combine.py --verify ../../releases/v1.27.0/pl4.tex
LC_ALL=C shasum -a 256 -c checks/replay-manifest.txt
```

For an assembly with the working marker, use `--draft` before `--verify` and the corresponding working inputs. The historical reconstruction in P4-T06 uses the preserved module copies in [drafts](drafts), so it still compares them when the main sources have changed. On a7 and on the final inputs the assembler reported 35 modules, 306 labels, 1,101 references and six bibliographic sources. To reproduce the typesetting, take `pl4.tex` with that exact name into a clean directory. Using Tectonic 0.17.0 with populated TeX resources, run

```sh
SOURCE_DATE_EPOCH=1797487515 tectonic --only-cached --keep-logs pl4.tex
LC_ALL=C shasum -a 256 pl4.tex pl4.pdf
```

This produced 221 pages and the digests in P4-V01. Different font or package resources may change PDF bytes. The build and link checks address references and typography only.

The [repository checker](../../scripts/check_pl4.py), [repository inventory](../../verification/pl4-files.json) and [repository record](../../verification/pl4.md) bind the released files and complete offline replay separately. The [handoff](RESEARCH.md) distinguishes original working sources, alternative arguments, superseded verdicts and later checks. The [objections](FINDINGS.md) and [other readings](review) record scope-specific reviews. A favorable test in one of these records does not resolve a different application or a later objection. No claim of formalization, external refereeing, or historical coverage beyond the files described there is made.

