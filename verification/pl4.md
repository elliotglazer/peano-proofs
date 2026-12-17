# R31 · A combinatorial counterexample to the four-dimensional PL Poincaré conjecture in Peano arithmetic

[Paper · 221 pages](../releases/v1.27.0/pl4.pdf) · [Standalone TeX](../releases/v1.27.0/pl4.tex) · [Claim ledger](../research/pl4/VERIFICATION.md) · [Findings and repairs](../research/pl4/FINDINGS.md) · [Reproduction](pl4/reproduction.md)

**Protocol_A tracked author verification** · v1.27.0 · 17 December 2026 UTC. Theorem 1.1 is a paper argument for provability of a number sentence in first-order Peano arithmetic. The model author team checked the mathematics and the release. There has been no independent refereeing or formal verification. Neither the complete list of simplices nor the formal PA derivation has been expanded.

The [project specification](../research/pl4/PROJECT.md) and [§1](../research/pl4/front.tex) fix the predicates in
\[
  \exists K\,\exists w\,[C(K,w)\ \wedge\ \forall r\,\neg M(K,r)] .
\]
Here $C$ checks one finite complex and its supplied certificates. The predicate $M$ tests a candidate trace from that same complex to $\partial\Delta^5$. The quantifier covers arbitrary lengths, intermediate sizes, vertex names and relabelings. The paper also excludes a rational PL isomorphism for the example. The positive conditions use the trivial edge group and integral sphere homology directly. There is no claim of equivalence in PA to a different formulation using homotopy, smooth structures or homeomorphism recognition.

### Guide to the paper

The [index of all 306 labels](pl4/locations.tsv) records PDF page numbers, internal destinations, and the line numbers of both the standalone text and its source modules. These are the main steps.

| Question | Result in the paper | Page |
|---|---|---:|
| What does PA prove? | [Theorem 1.1](../releases/v1.27.0/pl4.tex#L148-L163) | 2 |
| How are the vertex links certified? | [Lemma 3.7](../releases/v1.27.0/pl4.tex#L1096-L1125) | 14 |
| Why does the construction pass the positive tests? | [Proposition 6.2](../releases/v1.27.0/pl4.tex#L2508-L2577) | 31 |
| How are poles excluded? | [Proposition 7.4](../releases/v1.27.0/pl4.tex#L2863-L2939) | 35 |
| Why does one formula suffice? | [Proposition 13.3](../releases/v1.27.0/pl4.tex#L8539-L8656) | 98 |
| Which comparison is inverted? | [Proposition 17.3](../releases/v1.27.0/pl4.tex#L11293-L11308) | 124 |
| What are the two coefficients? | [Equation (27.3)](../releases/v1.27.0/pl4.tex#L18061-L18088) | 190 |
| How is the page tested? | [Theorem 29.1](../releases/v1.27.0/pl4.tex#L18506-L18514) | 194 |
| How do both classes survive? | [Lemma 31.3](../releases/v1.27.0/pl4.tex#L20109-L20121) and [Proposition 31.4](../releases/v1.27.0/pl4.tex#L20337-L20394) | 212–214 |
| Where is independence established? | [Theorem 31.5](../releases/v1.27.0/pl4.tex#L20396-L20493) | 214 |
| How do arbitrary moves enter? | [Lemma 32.3](../releases/v1.27.0/pl4.tex#L20769-L20817) and [Proposition 32.5](../releases/v1.27.0/pl4.tex#L20862-L20926) | 219–220 |
| Where is the contradiction and witness generator? | [§33](../releases/v1.27.0/pl4.tex#L20930-L20981) | 220–221 |

## R31-01. The positive witnesses

The [two decompositions of the closed example](../research/pl4/geometry.tex) must describe one marked PL manifold. Three product bars and one cable bar meet the same eight pieces and eleven torus cuts. The circuits give four boundary components before the last fillings. The edge calculation uses both the fiber and the peripheral word fixed by a transport. Reading only the abelianized matrices would lose that information. Once all vertex groups have trivial image, the four fillings kill the four remaining generators. [The integral chain calculation](../research/pl4/chains.tex) uses the Euler characteristic, dual blocks and the prime tests to obtain simultaneous integer bases. [The link argument](../research/pl4/linear.tex) gives actual moves in dimension three. See [P4-R02–05](../research/pl4/rank-record.md), [the geometric checks](../research/pl4/checks/geometry-review.md) and [wrong-leg and basing tests](../research/pl4/review/price/positive.md).

The generator in [§33](../research/pl4/end.tex) specifies a finite triangulation and terminating searches for its auxiliary choices and certificates. Its choices do not query $M$ on all traces. The [example checker](../research/pl4/assemble/certificate.md) and [independent enumeration](../research/pl4/review/energy/predicates.md) test the definitions on ordinary examples. These programs do not construct the particular complex in the existence proof.

## R31-02. Two classes in one value

Use the puncture on the mapping-torus product. At the empty link with trivial lift, test bidegree $(0,0)$ of the cap. The two classes are the empty placement and one paired torus insertion on polygon $0$. Their images after filling, taking fractions, restricting to arguments off the cuts and projecting to the positive sector agree with the two scalar tests $1,\tau$, where $\tau$ is the ordinary squared trace at that polygon. The arrow from the disjoint arguments must be inverted on cohomology. [The width argument](../research/pl4/cloud-width.tex) proves that equivalence using [the paired parameter test](../research/pl4/pins.tex). The other maps out of the puncture need no general injectivity claim.

The [disk, family and algebra record](../research/pl4/cloud-record.md) supplies the local operation, gluing rule, sweep, annular calculation and graph model. [P4-R07 onward](../research/pl4/rank-record.md) checks their uses at the cuffs, the transfer of charges, the two page tests and the seam restored at the end. On the [polygon side](../research/pl4/polygon.tex) the evaluation at a transcendental squared trace detects the scalar span. The matched tensor is taken with individual fractions on the eleven bands. The units and relative cofiber bounds give an injection into degree zero. On the [other side](../research/pl4/page.tex) an upper bound uniform over lifts is proved for each fixed test module truncated above in $h$, before inverting first jets. The union of these truncations recovers the test over ordinary fractions. The [two algebra maps](../research/pl4/sew.tex) have compatible balancing comparisons. This supplies the second injection after testing by the empty filling. In both bar estimates a lower bound of zero on a new layer suffices for injection from the preceding layer.

The combined degree is $\delta=h+q$. Independence detected in degree $\delta=0$ applies to the original representatives because both have bidegree $(0,0)$. See the [two lines of maps and action order](../research/pl4/assemble/review-i.md), [fixed-power tests](../research/pl4/assemble/review-j.md) and [transfer checks](../research/pl4/review/transfer/README.md). The two-class result gives failure of the dimension-one predicate. The four-ball gives a line by the disk calculation.

## R31-03. Transfer to the move problem

[§32](../research/pl4/assembly.tex) changes a marked product presentation to an assembly by faces. The omitted top face **block** lies inside its facet. This allows a move to act on its supporting ball with the block omitted elsewhere, even when the two facets meet. The comparison across adjacent choices of puncture uses two collars. At a local change the boundary identification carries all later attaching maps and side strips, as checked in [the exterior review](../research/pl4/review/energy/hinge.md). Only an isolated ball uses the freedom of oriented parametrization of its three-sphere boundary. Thus the comparison is available for the whole surrounding expression. The prescribed outer triangulation after closing the puncture uses a boundary refinement with a collapsible facet complement. The cone on this refinement compares back to the given presentation by relative collapse. For a rational PL isomorphism one uses the stellar comparison, separately from the induction on the moves in $M$.

## R31-04. An induction with one formula

The [number convention](../research/pl4/numbers.tex) is justified in an elementary extension of a putative countermodel. Independent arithmetic requests can be collected by the omitted-type argument. That rule could not justify arbitrary dependent selection of successively more complex tables along a trace. [The cap predicate](../research/pl4/cloud-cap.tex) uses fixed presentations for the three-dimensional boundaries and a kernel on represented inputs for each kind of single paste. A simultaneous bar on a finite tree has a single arithmetic test of the differential on finite vectors. The local boundary comparisons survive this bar by filtering the remaining context by total length. See [IG02–05](../research/pl4/assemble/review-g.md), [the induction checks](../research/pl4/checks/arithmetic-review.md) and [tests of the model argument](../research/pl4/review/energy/models.md).

In the resulting formula there must be a cycle of degree $(0,0)$ that is not a boundary, with every other such cycle a multiple modulo boundaries. All variables in this test have number codes. Induction on the given trace now preserves the truth value from its first complex to its last. The two classes contradict the value at the standard sphere. This proves the number conclusion in the stated metatheory without a rule of arithmetic reflection.

## R31-05. Sources, review and release

The [development guide](../research/pl4/RESEARCH.md) preserves the working arguments, substantive versions, counterexamples and qualifications. The [integration record](../research/pl4/assemble/README.md) follows the successive assemblies and [the closing check](../research/pl4/assemble/closing.md) binds the last review to the standalone text. The [source guide](../research/pl4/checks/sources.md) distinguishes the two OpenAI method papers, the Lean statements, the Alpöge archive and the earlier Peano arithmetic convention. The two published terminology comparisons appear at P4-K02 in [the local register](../research/pl4/cloud-record.md). The proof supplies the mathematical variants needed here. No preprint conclusion, proof-assistant output or sampled computation is a premise.

[The findings](../research/pl4/FINDINGS.md) include the mistakes in passing to a quotient, moving the angle loop across an insertion and using only pointwise rational neighborhoods. Each correction was checked at its consumers. The review applies to this formulation and these versions. The author team found no remaining required premise or source check open at release. The paper remains subject to mathematical error. Further checks can start with the mixed geometric rows, the full outside action on a cut, the two filtration comparisons and the induction with arbitrary exteriors.

| File | SHA-256 |
|---|---|
| [Standalone text](../releases/v1.27.0/pl4.tex) | `8ea1aec35f21a73e214ed06104b75e5b31fed1ce29c278d88ca12a0ad6cd63e0` |
| [PDF](../releases/v1.27.0/pl4.pdf) | `d2739618e124c3753101ac45b14ae8464bd3bfa9240680e36f5ae04911008bdc` |

The [edition manifest](pl4-files.json), [source concordance](pl4/sources.json) and [digest references](pl4/digests.json) are covered by the [171-command record](evidence/v1.27.0.json). [The replay notes](pl4/reproduction.md) give all commands, the test scopes and the limits of the comparisons. All 69 pairs of earlier article files remain unchanged.
