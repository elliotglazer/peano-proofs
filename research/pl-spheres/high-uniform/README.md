# Dimension as a number in the PL sphere proof

Additional mathematical review for the 17 December 2026 research handoff. The subject is the [H3 proof](../high/high.tex) as used in [the F4 paper](../high/five-work/higher.tex), with the same [number tests](../high/common/statement.tex) as [low draft A4](../low/drafts/a4/statement.tex). The primary target checked here is the single claim
\[
 \mathsf{PA}\vdash
 \forall d\,(d\ge6\longrightarrow
       \forall K,w\,(C_d(K,w)\longrightarrow\exists r\,M_d(K,r))).
\]

**Result.** I found no remaining mathematical objection to that uniform claim in H3. The PL steps can be given as inductions on number codes, including the Whitney descent with its open-complement hypotheses. I also checked the applications of those steps in dimension five and the identification of the formulas through dimension four. No change to the frozen manuscripts was made. This is a scoped paper review under Protocol A. It is separate from the primary [H3 ledger](../high/VERIFICATION.md), the [F4 ledger](../high/five-work/VERIFICATION.md) and [earlier low-dimensional reading](../low-second/README.md). It gives no formal proof file, classification algorithm for arbitrary complexes or new release tag.

## Reading guide

| Entries | Main challenge | Finding |
|---|---|---|
| [HU-01–04](moves.md) | Can a proof previously used in dimensions at most four be repeated with a variable formula or an implicit compactness assumption? | Rational chart covers, margins, collars, exteriors of supplied balls and the stellar conversion have numerical witnesses. The collar induction with supplied edge charts precedes the complement induction. |
| [HU-05–07](moves.md) | Can a diagonal absent in a residual sphere be present elsewhere in the full manifold? | Yes. A square gives an explicit invalid exchange under the weaker test. The fresh vertex substitution and the unchanged-length unobstructed subcase in H3 handle it. |
| [HU-08–11](whitney.md) | Do the disk, annulus and collapse comparisons supply the required marked pairs? | The annulus only avoids a one-skeleton. The disk argument uses the stronger dimension bound. A free pair off a sheet permits two ball bumps disjoint from the sheet. |
| [HU-12–15](whitney.md) | Does codimension two reappear when both sheets initially have dimension three? | Yes. The lower call needs the complement of a standard disk. The disk is supplied and its exterior test works on each compact loop. The meridian sign check allows a tube creased along its entire core. |
| [HU-16–18](handles.md) | Is a collar missing at the outgoing end, or an overlap inferred only from the two cores? | The old H2 order does fail. H3 restores all outgoing faces. Shrinking and undoing the two separate PL shears identifies both closed tube differences. |
| [HU-19–22](handles.md) | Can the slides and end trades hide a universal group decision, rationalize an integral assertion, or increase the induction parameter? | Finite relation lists suffice. Integral surjectivity gives a unit in one chosen coordinate after slides. The end trades and the middle phase use different decreasing counts. |
| [HU-23–24](join.md) | Does the first five-dimensional use already require the desired filling, or the middle step require a different ambient polyhedron for every tube? | The double already bounds the product. The later relative secant estimate allows the ambient model to stay fixed. The PL middle calculation produces the needed integral and path conditions given F4's preceding smooth conclusions. |
| [HU-25–26](join.md) | Does the negative case concern precisely the same complex and all the same output lists? | The tests match, including exact link equality and changes of integral bases. A finite case distinction suffices after the one variable-dimension proof. |

## Issues and version boundaries

* [H1](../high/history/01/handles.tex) gave a compressed alternative chain contraction. I checked the actual H2 and H3 replacement using stellar acyclicity and integer primitives at HU-19. [H1 disks](../high/history/01/disks.tex) lacked the later explicit open-region support condition. HU-08–10 use [the amended form](../high/disks.tex). The [H2 omission at the outgoing collar](../high/history/02/handles.tex) is a real failure on a vertical edge. HU-16 rechecks the H3 correction and HU-23 both applications of that correction. These issues were already registered as H-F02, H-F04 and H-F06. The [old H3-only scope](../high/PROJECT.md) leaves a general filling construction open. The later [combined F4 argument](../high/five-work/PROJECT.md) contains separate chapters for this step.
* The [earlier PH reading](../high-audit/price.md), [HF reading and correction](../high-fixed-review/RESEARCH.md), [F4 recheck](../high-fixed-review/assembly.md) and [F4 findings](../high/five-work/FINDINGS.md) concern the five-dimensional construction. I used their version and issue history to test the actual applications of H3. In particular HU-24 checks the common-model estimate and use of regular ball cells in this application. I did not independently verify every smooth, homotopy-theoretic or external input of F4. The external standard-instance comparisons are confined to F4. They are not used as a source of results on variable $d$. The proof through dimension four has its own [low](../low/) and [common](../core/) manuscripts. The negative theorem of the earlier PL4 paper is used at its given number sentence, without repeating its obstruction calculation.
* The arguments about clearance and affine cuts, meridian normal signs, PL time interpolation, bend linearity and the ball-push support in HU-02, HU-09, HU-13, HU-17 and HU-20 give local details for possible overreadings of the compact H3 text. In particular, a bare radial projection need not be PL, the chart map of a thickened sheet need not be affine at a crossing on its core, and a homological unit by itself is insufficient for geometric cancellation. The prism and quotient-fan arguments, then removal of opposite pairs, are essential. These notes are original supplements to the review. I found no requirement for a further unproved theorem in those steps.
* No published high-dimensional PL classification theorem has been assumed here. The two published method references are identified at H-B and H-C in the [H3 ledger](../high/VERIFICATION.md). My checks use the actual geometric constructions in H3 and the linked finite PL chapter below. No new independent check of those publications or claim about editions beyond the primary ledger is made.

## Version and reproduction

[Source digests](SOURCE.sha256) bind all sibling inputs by path and SHA-256. This includes the version manifests, the original H1 and H2 mathematical fragments compared to H3, and the particular F4 and A4 interfaces. A manifest or comparison reference does not signify a new full reading of every file under it. The proof portions checked are specified by line ranges in the linked entries above. Additional version anchors are

| Source | SHA-256 |
|---|---|
| [PL4 v1.27.0 at revision da8ec1b7](../../../releases/v1.27.0/pl4.tex), lines 80–155 and 488–1533 for tests and the linked finite arguments | `8ea1aec35f21a73e214ed06104b75e5b31fed1ce29c278d88ca12a0ad6cd63e0` |
| Protocol A framework edition 2 with December 16 research handoff amendment | `5171835b01149870c4e49cb547d0f95fb69ad8f4418fd6ff67e971b426f98b75` |
| [Sibling file digest list](SOURCE.sha256) | `7fe58f05112a7efdf4edca03954d40c3a35653f17fd4a90ceb9f9688b350d66f` |

[ambient.py](ambient.py) and [ambient.txt](ambient.txt) are the new diagnostic and its deterministic output. The experiment uses Python 3.9.6 with the standard library. It checks the full face sets in both directions and deliberately attempts the unguarded exchange. See HU-07 for the construction and meaning. Neither a computed count nor the earlier H3 diagnostics establish a universal theorem. From this directory one can reproduce the file and replay checks with

~~~sh
shasum -a 256 -c SHA256SUMS
shasum -a 256 -c SOURCE.sha256
cmp ../high/common/statement.tex ../low/drafts/a4/statement.tex
python3 ambient.py | diff -u ambient.txt -
~~~

The review files are bound by [SHA256SUMS](SHA256SUMS). For later assemblies compare the source digests, then recheck any changed steps and their consumers. The records above apply to these specific versions.
