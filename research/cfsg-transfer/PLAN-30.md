# CFSG in $I\Sigma_1$ · 30 parallel research assignments

**Internal working plan · 19 December 2026**

[Project index](README.md) · [Parts I–V](../../verification/releases.md) · [Part VI draft](Abelian/README.md) · [Higher-rank notes](HighRank/README.md) · [Starting revision](https://github.com/elliotglazer/peano-proofs/tree/public-v1.41.0/research/cfsg-transfer)

The objective is to prove the indexed classification for every finite simple group table in $I\Sigma_1$. Prove general transfer theorems for recurring kinds of finite reasoning. Give separate mathematical proofs of the exceptions. The deliverables are paper proofs and reproducible evidence for the computations they use.

**All 30 assignments have work that can start now.** The four main cases can proceed independently. Within a case, one person can prove a conditional recognition theorem while another derives its hypotheses. Those arguments meet when the hypotheses are checked on the same objects. The final assembly waits for all four cases. There is no basis for expecting a thirtyfold speedup.

The estimate of **20–40 papers in total** includes the five existing editions. Thirty is a planning midpoint. The 30 rows below divide the remaining work by mathematical dependency. Several rows may become one paper, and a difficult row may require several papers. This is an assignment plan, with no claim that the proposed proofs are complete or that 30 workers are running.

## The common target

Use [IV, Corollary 22.5](FinalRank/22-catalogue.tex#L426) and the [indexed test at the pinned specification](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/releases/cfsg-v2.0.0/cfsg.tex#L446-L590). Write $C(G)$ for an accepting catalogue answer with the required witnesses. In the four main cases $G$ is nonabelian simple of 2-rank at least three, its graph of commuting involutions is connected, it has no strongly embedded subgroup at two, and $K_C(G)$ holds. This last hypothesis supplies answers only for nonabelian simple sections $U/V$ with $U<G$.

A 2-local is the **full** normalizer of a nonidentity 2-subgroup. The number $e(G)$ is the maximum elementary abelian rank at an odd prime in a 2-local. In B6–B8 each 2-local $H$ must satisfy $C_H(O_2(H))\le O_2(H)$. Use $O(H)$ for the largest normal odd-order subgroup. In B5 put $X_t=C_G(t)/O(C_G(t))$.

| Scope | Assignments | What the group of assignments must deliver |
| --- | --- | --- |
| Shared arguments | T01–T05 | Abelian Sylow classification, the local eight and strong closure |
| B5 · A component in some $X_t$ | T06–T16 | Pass from a quotient component to an ambient identification with witnesses |
| B6 · $e(G)\le2$ | T17–T20 | Exhaust the empty and nonempty faithful-local alternatives |
| B7 · $e(G)=3$ | T21–T24 | Prove the local alternatives and force the rank-three models |
| B8 · $e(G)\ge4$ | T25–T28 | Obtain and resolve the weak-core, binary and standard-type alternatives |
| Shared verification and assembly | T29–T30 | Match catalogue inputs and outputs, then close the four implications |

## How to start

Give each worker one ID. Use the linked input to establish the exact local statement first. The last column is the test for accepting the contribution. Dependencies there are checks before use. A worker can start with an explicitly conditional statement whenever its input is still open.

Keep new work in a separate `Work/Tnn/` directory under this plan's directory, replacing `Tnn` with the assigned ID. Begin with a short statement of hypotheses, output and intended consumers. Preserve the proof, cited versions, checks, unsuccessful approaches that affect the conclusion and any remaining conditions. Reuse the existing notes by reference. Only the assembler edits shared manuscripts, the main ledger and release records. Check for newer working copies before repeating a calculation.

### T01–T05 · Shared theorems

The [Part VI review](Abelian/REVIEW.md) covers Chapters 1–16 at the starting revision. Theorems 1.1 and 1.2 are targets there. Use the [Ree dependency check](HighRank/projective/ree/Dependencies.md) to separate the group law, field descent, uniqueness and the actual model.

| Assignment | Starting point | Required result and check |
| --- | --- | --- |
| **T01 · Order and group law** | [Moving torus](HighRank/projective/05-moving.md), [order equations](HighRank/projective/11-order.md), [group law](HighRank/projective/ree/03-law.md) | Starting above field size five, force characteristic three. For trivial field image derive the order, two-point action, translation centralizers and Sylow three-group law. Give T02 the law before determining its exponent. |
| **T02 · Eliminate the field image** | [Subfield data](HighRank/projective/16-fixed.md), [endomorphism argument](HighRank/projective/19-rank-two.md) | Prove triviality of every odd field image, including $q=27$, $g=3$. Apply T01 only on strictly smaller eligible sections during descent. Keep the full common centralizer and distinguish the induced field group from its subgroup in the simple section. |
| **T03 · Ree uniqueness** | [Nine-point action](HighRank/projective/ree/04-thompson.md), [exponent](HighRank/projective/ree/05-exponent.md), [recognition](HighRank/projective/ree/06-uniqueness.md) | From the T01 action determine the exponent uniformly, replay both finite tests and prove that two such actions are conjugate. Handle the smallest field separately. Do not assume a catalogue model has these properties. |
| **T04 · Ree model and witness** | [Fixed cells](HighRank/outer/FixedCells.md), [model proof](HighRank/projective/ree/07-model.md), [opening targets](Abelian/01-reduction.tex) | Independently construct the indexed group, prove its local hypotheses and match the characteristic-three matrices. Apply T01–T03 to get the actual isomorphism at tag 2, index $(14,0,3,f)$. Join the [case at five](Abelian/16-janko.tex) and verify both opening theorems. |
| **T05 · Strongly closed abelian subgroups** | [Strong closure guide](HighRank/lifting/StrongGuide.md) | Prove the simple case and the structure of the normal closure modulo the odd core for an arbitrary ambient group. Record exactly where the reduction in VI.1.3 suffices, and distinguish possible Suzuki central kernels from an assertion that they all occur. |

### T06–T16 · B5, component selection and recognition

Keep three objects distinct throughout this branch. A component in $X_t$, the final derived subgroup of its full preimage, and an actual quasisimple component in $C_G(t)$ need separate justification. T08 owns the passage between them. A family-specific proof may bypass that passage if it starts in the quotient itself.

| Assignment | Starting point | Required result and check |
| --- | --- | --- |
| **T06 · Classical components and ties** | [Marked pairs](HighRank/lifting/MarkedPairs.md), [classical signs](HighRank/lifting/MarkedClassical.md) | Prove lifting at a maximum of the simple quotient order when several components occur or the projected centralizer is larger. Cover ties and the small signs at three. Give T07 the precise remaining singleton configuration and T14 the dimension ranges proved. |
| **T07 · Rank-one centralizer at the maximum** | [Single displacement](HighRank/outer/SingleDisplacement.md), [classical maximum](HighRank/outer/ClassicalMaximum.md) | For the singleton with centralizer of 2-rank one, prove that the canonical lift centralizes its odd core. Check paired signs and determinant corrections. Test the proposed dimension thresholds 17 for linear and unitary, 18 for symplectic and 33 for orthogonal groups. Send uncovered ranges to T14. |
| **T08 · General selection and odd kernels** | [Selection](HighRank/lifting/Selection.md), [universal lift](HighRank/lifting/Universal.md) | Prove an exhaustive split of selected lifts. For each exit derive actual standardness, obtain a quotient hypothesis accepted by another row, or dispose of the obstruction directly. Account for commuting conjugates, multiple active components and ties. Check every passage to T06–T07 and T12–T16. |
| **T09 · Projective-line fusion** | [Field action](HighRank/projective/32-field.md), [four-groups](HighRank/projective/33-fours.md) | At $m=(q-1)_2/2\ge8$ settle the translation case of row III, the determinant images and larger field images. Attempt direct transfer with an arbitrary odd kernel. State the exact residual single-support case if T10–T11 are needed. |
| **T10 · Central covers of the four diagrams** | [Single support](HighRank/projective/39-support.md), [diagrams](HighRank/projective/48-diagrams.md) | For literal indices 19, 20, 24 and 25, control the lift of the involutions, their squares and commutators, and the possibility that a fixed quotient element changes an involution by a central element. Give an exclusion or a precise bound needed from T11. |
| **T11 · Orders and ranks in the projective-line tests** | [Order comparisons](HighRank/projective/45-orders.md), [diagram inputs](HighRank/projective/48-diagrams.md) | Verify the actual signed presentations and the upper divisors or rank bounds needed at 19, 20, 23, 24 and 25. Separate direct arguments from source-dependent calculations. Give T06–T07 and T09–T10 exactly the tests valid on a supplied witness. |
| **T12 · Quaternion and projective-line recognition** | [Quaternion cases](HighRank/quaternion/README.md), [standard components §§2–4](HighRank/standard/Guide.md) | Handle the rank-one maximum, interchanged pairs, small fields and remaining projective-line rows. Match each hypothesis from T08, combine T04 and the surviving T09–T11 results, and produce exact ambient indices and maps. |
| **T13 · Alternating components** | [Standard components §5](HighRank/standard/Guide.md), [balance tests](HighRank/balance/README.md) | Distinguish the simple alternating cases from the double covers of Part V. Check the fixed-subgroup and conjugacy tests at degrees 8, 9, 10, 11 and above. Supply all small-degree identifications or exclusions with T29’s literal comparisons. |
| **T14 · Odd classical recognition** | [Classical charts](HighRank/outer/ClassicalCharts.md), [dimension bounds](HighRank/outer/README.md) | Prove ambient recognition and convert the chart constructions to the specified matrix quotients. Compare the hypotheses with T06–T08, close the lower dimensions and small fields, and account for all gaps between the lifting and recognition ranges. T12 owns the projective line. |
| **T15 · Components in even characteristic** | [Generation at a four](HighRank/standard/Four.md), [remaining cases §6](HighRank/standard/Guide.md) | Treat classical and exceptional components in even characteristic beyond T12. Separate centralizer ranks, handle failure of fixed-subgroup generation, and identify the ambient group or prove impossibility. Include the exceptional isomorphisms in the case split. |
| **T16 · Odd exceptional and sporadic components** | [Outer actions](HighRank/outer/README.md), [fixed-section tests](HighRank/balance/README.md) | For exceptional types in odd characteristic and sporadic components, prove recognition or exclusion under the exact T08 exits. Treat occurrence as an ambient component separately from occurrence as a proper section in someone else’s test. Use T29 for literal comparisons. |

### T17–T20 · B6, quasithin groups

Use the [branch statement](B6/B6.md) and the later [unique-maximal-local argument](HighRank/quasithin/Unique.md). For a Sylow 2-subgroup $T$, put $Z=\Omega_1 Z(T)$. The [faithful-local test](HighRank/quasithin/Empty-soluble.md) splits the branch. T18 and T19 can work from their stated action hypotheses before T17 proves that these exhaust the empty case.

| Assignment | Starting point | Required result and check |
| --- | --- | --- |
| **T17 · Empty faithful-local reduction** | [Centralizer case](HighRank/quasithin/Empty-centralizer.md), [pushing up](HighRank/quasithin/MS93.md) | Check the reductions with one or several maximal locals over $C_G(Z)$. For the surviving maximal local $M$, control its action on $V=\langle Z^M\rangle$, including the passive case. Prove the exact alternatives sent to T18 and T19 or settle additional exits. |
| **T18 · Orthogonal action on 16 points** | [Empty-case hypotheses](HighRank/quasithin/Empty-soluble.md), [module tests](HighRank/quasithin/MS93.md) | Assume the full $O_4^+(2)$ action on $V$ of order 16. Exclude the configuration or give its catalogue output. List each condition used on the centralizer kernel so T17 can check it. |
| **T19 · The four-element module** | [Centralizer analysis](HighRank/quasithin/Empty-centralizer.md), [local checks](HighRank/quasithin/Local-review.md) | Under the precise greatest-local and centralizer hypotheses, handle $\lvert V\rvert=4$ with full $\mathrm{GL}_2(2)$ action. Force the model alternatives, check small parameters and give witnesses. Record any hypothesis still owed by T17. |
| **T20 · Nonempty faithful locals** | [Faithful factors, Theorem 3](B6/B6.md), [local checks](HighRank/quasithin/Local-review.md) | From a faithful witness force the ambient model for one factor or an exchanged pair. Check the kernel, actual module action and any sporadic cases with T29. Supply an indexed conclusion in each surviving case. |

### T21–T24 · B7, odd local rank three

Retain the distinction between the largest rank inside a 2-local and the rank in the whole group. Preserve the selected primes of [B7 §§1–4](B7/B7.md) throughout the reduction.

| Assignment | Starting point | Required result and check |
| --- | --- | --- |
| **T21 · Competing cores and uniqueness** | [Competing cores](B7/B7.md), [clause B](B7/ClauseB.md) | Prove the passage from a local competing core to the required containment and uniqueness assertions. Treat disconnected cases and clause B at primes at least five. Give T22–T23 the strong-embedding hypotheses actually obtained, and T24 the complementary exits. |
| **T22 · Strong embedding beyond the abelian case** | [Primitive reductions](HighRank/three/Primitive.md), [rank comparison](HighRank/three/Twice.md) | Exclude strong embedding at selected primes at least five in B7 and treat the nonabelian Sylow 2-subgroup case of $H/O_{3'}(H)$ at three. If a model survives, specify it for T24. Do not assume a rank-four hypothesis from B8. |
| **T23 · Strong 3-embedding with abelian Sylow image** | [Abelian case](HighRank/three/Abelian.md), [elementary case](HighRank/three/Elementary.md) | For $D=H/O_{3'}(H)$ with abelian Sylow 2-subgroups, handle both odd and even $C_D(O_3(D))$. Resolve separated simple factors and the extraspecial case. Check involution lifts and class counts through the kernel without assuming it splits. |
| **T24 · Rank-three models** | [Four output rows](B7/B7.md), [compatible maps](B7/Recognition.md) | Force compatible subgroup maps from the hypotheses in all four rows or prove the exceptional outputs. Match field parameters, measured prime sets, $F_4(2)$ and the sporadic presentations. Verify the T21–T23 exits exhaust this branch. |

### T25–T28 · B8, larger odd local ranks

Use the [rank reduction](B8/SourceRoute.md). Preserve the chosen prime, its local rank and any extra hypotheses used to distinguish binary from standard type.

| Assignment | Starting point | Required result and check |
| --- | --- | --- |
| **T25 · Prime selection and weak cores** | [Rank reduction §§1–2](B8/SourceRoute.md), [uniqueness comparison](HighRank/large/UniqueThree.md) | Establish both rank-reduction implications or a direct replacement. Derive uniqueness when all relevant weak cores are local. Pass a proved strong-embedding, binary or standard-type hypothesis to T26–T28, tracking any change of selected prime. |
| **T26 · Higher-rank strong embedding** | [Exceptional line](HighRank/large/ExceptionalClosure.md), [plane normalizer](HighRank/large/PlaneNormalizer.md) | Resolve the strict and equality cases for the local module at primes at least five with $e_3\le3$. Treat the quotient with a nontrivial layer separately. Also close the prioritized prime-three alternative when $e_3\ge4$ or supply an explicit reduction. |
| **T27 · Binary extraspecial recognition** | [Widths and closure](B8/README.md), [binary reduction](HighRank/large/Bridge.md), [source status](HighRank/large/Published.md) | Cover width four, weakly closed cases and the remaining nonclosed widths. Prove the ordinary assertion for every residual bounded case or bypass it. A finite order bound alone gives no catalogue answer. Check the exact presentations with T29. |
| **T28 · Standard type at high rank** | [Standard-type route §4](B8/SourceRoute.md), [adjoint comparison](B8/E7.md) | Construct the root groups and their relations, identify the generated central quotient, and prove the normalizer alternative. In a proper-normalizer case justify the step to strong embedding or the alternating family. Convert every outcome to the specified index. |

### T29–T30 · Catalogue evidence and assembly

| Assignment | Starting point | Required result and check |
| --- | --- | --- |
| **T29 · Literal catalogue tests** | [Signed words](Shared/catalogue_data/words.json), [fixed-instance theorem](HighRank/transfer/Fixed.md), [Part V replay](Double/COMPUTATIONS.md) | Maintain one table of the literal tests needed by the other rows. Reuse T11’s projective input estimates. Check relator orientation, upper bounds, lower bounds, generation and the required word derivations separately. Record reproducible positive and negative checks and exact sources. |
| **T30 · Exhaustive assembly** | [Four implications](FinalRank/22-catalogue.tex#L426), [review ledger](REVIEW.md), [release register](../../verification/releases.md) | Start now by mapping every hypothesis and unresolved exit. Join B5–B8 only when every case has a proved route to $C(G)$. Recheck proper-section induction, witness transport and the assembled proof after corrections. Record which results were used and explain any discharged or bypassed alternatives. |

## Integration order

1. **Start all four branches together.** T29 can inventory literal tests immediately. T30 can write the case split immediately. For each conditional proof, state exactly which hypothesis is borrowed.
2. **Check the short dependency chains first.** For Part VI, T01 feeds T02 and T03. T04 can build the model immediately and then compare the actions. In B5, T10 and T11 are alternative ways to discharge some T09 inputs. If one suffices, record where it replaces the other. T17 checks the premises of T18 and T19. T20 is independent of that split.
3. **Check the joins.** T21 supplies the local premises in B7. T24 checks that the remaining cases all reach models. T25 supplies the hypotheses used by T26–T28 in B8. For B5, compare each T08 exit to its actual consumer. A theorem about a component in a quotient cannot silently become a theorem about a subgroup of the original table.
4. **Close the argument.** For every case give a proof location, exact hypotheses, arithmetic bounds, catalogue output and remaining conditions. T30 checks that the four implications hold on the original domain. Record a narrower conditional result wherever a premise is still open.

T01–T04 were arranged in proof order. T30 tracked outstanding cases. The [completed transfer](Work/Transfer/EDITION.md) records how the arguments were assembled.

## Acceptance and provenance

Follow [Protocol_A at the project revision](https://github.com/elliotglazer/protocols/blob/ed51f74964c5fcddeb6ce0c517c1c1c4937b332a/Protocol_A.md). For each assignment distinguish a candidate argument, a checked conditional theorem and a closed application. Bind readings and computations to revisions or hashes. Verify each external theorem at its actual statement and record source-access limitations. Retain the inputs, commands, outputs and failure tests of essential computations. Recheck affected consumers after repairs.

The starting revision contains five editions and part of a sixth. The linked research notes include conditional claims, earlier approaches and open questions. This plan assigns those questions. It grants no new verification verdict and changes no release.
