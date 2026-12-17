# Arithmetic and compactness audit of the proposed proof of \(P_3\)

17 December 2026. This contribution to the Protocol_A tracked author verification concerns [the number assertion in dimension three](PROJECT.md) in the [A4 paper](../low/drafts/a4/three.pdf). It is an additional mathematical reading with a specified scope. The linked texts and mathematical arguments provide the evidence. No formal derivation, external referee report or independent high-dimensional result is claimed.

**Conclusion.** Within the inspected scope I found no remaining need for a stronger induction or selection principle than the one proved in the paper. The argument for a single PA theorem survives the tests with nonstandard input and history lengths. A sentence on diameter in A4 needs the finite-slab interpretation given below. This correction suffices at every use. The audit takes the geometric claims subject to the cited internal proofs and checks their uses, uniformity, and the detailed estimates indicated in the entries. It does not replace a full check of every geometric identity or of the complete joint manuscript.

### Findings and their consequences

* **PL-LA12, mathematical qualification.** [Ancient](../low/drafts/a4/ancient.tex) 398–404 says that the upper bounds extend backwards in the same scaling. A uniform diameter bound all the way back is false, even on a shrinking round sphere. The correction is “The scalar upper bound holds at all earlier times by monotonicity. On each fixed preceding slab the diameter is bounded by terminal diameter times a common metric-comparison factor.” [The calculation and consumer check](notes/models.md) show why the original fixed-slab compactness argument still works. This reading records the qualification separately from the frozen text.
* **PL-LA02, 13–16.** An interpretation in which each restart may take a fresh arithmetical jump in its predecessor would fail. The proof instead transmits numerical indices over fixed data. [The induction and tests](notes/history.md) distinguish the three other arguments that appear to need successive limit choices. The fixed predicates for crossing and persistence, and the single stabilization before the supremum in the no-first-failure argument, suffice. A4's requirement at [distance](../low/drafts/a4/distance.tex) 83–85 of one supplied history with pinching is used here.
* **PL-LA03, 10, 17, 20, explanatory details.** The choices of an ancient flow as a bad example, the compactness of its underlying space, witnesses of smooth embeddings, and the almost-critical paths require real data. [The cube and overlap tests](notes/representatives.md) make the first-order condition on one candidate table explicit. [The variational checks](notes/variational.md) give the closed tests for path selection and the numerical endpoint invariants. These are expansions of the supplied conventions. They do not impose a bound on the sizes of the data.
* **PL-LA23, independent sufficiency check.** Besides checking the application of the new move lemma, [the fixed-dimensional construction](notes/trace.md) identifies an alternative last step already in the project's release v1.27.0, restricted to the positive trace result for a PL three-sphere. It has no dependence on the four-dimensional obstruction.

### Reading order and applications

| Record | What must be available in the model | Where used |
|---|---|---|
| [PL-LA01–03](notes/selection.md) | Countermodel preservation, independent columns, compact arithmetic tests, one common diagonal selection | Every proof by contradiction and every convergent subsequence |
| [PL-LA04–06](notes/evolution.md) | Effective local solver, mixed derivative rates at internal orders, heat and Poisson equations, uniform restart and stop | The cap doubles, positive-Ricci case, entropy estimate and actual smooth continuations |
| [PL-LA07–09](notes/limits.md) | Local length and volumes, injectivity, charts, convergence maps, precise completeness and embedded-image conclusions | All blow-ups and compact-image transfers |
| [PL-LA10–12](notes/models.md) and [PL-LA20](notes/representatives.md) | Arithmetic bad-example tests, strict neighborhoods and order of curvature estimates | Uniform model assertions, limits in the crossing and canonical arguments |
| [PL-LA13–16](notes/history.md) | Indexed outputs and unchanged sets, resets of the estimates on the fixed family, step count | Construction through a preassigned horizon |
| [PL-LA17–19](notes/variational.md) | Dense numerical tests for width and entropy, one-sided integration, cumulative loss | Finite horizon and noncollapse, including both sides of every cut |
| [PL-LA21–23](notes/trace.md) | Smoothing the given data, rational subdivision output, finite move conversion | The original counterexample and its contradiction |

### Version and dependency record

The [reading list](sources.sha256) records SHA-256 for each relevant A4 module, its core dependencies and the move source. In the A4 driver, paths beginning with `../core/` resolve here to [core draft 04](../core/drafts/04/SHA256SUMS) and `../high/` to [high history 02](../high/history/02/moves.tex). All nine dependency digests in [CORE.sha256](../low/drafts/a4/CORE.sha256) agree with those choices. The [A4 inventory](../low/drafts/a4/SHA256SUMS) has SHA-256 `bd5fed2a278bfa388ea49267f629bdb0a2bedfdc848ef52577c8d3b7071d006a`. The core 04 inventory has SHA-256 `a28bf8850a5f7bb0fa932fc3f906ec9a2ca1fe1b6ef0beddfc5d0a4367083bf8`. The linked [PL paper](../../../releases/v1.27.0/pl4.tex) used for its numerical conventions and §3 has SHA-256 `8ea1aec35f21a73e214ed06104b75e5b31fed1ce29c278d88ca12a0ad6cd63e0`. The [framework](https://github.com/elliotglazer/protocols/blob/ed51f74964c5fcddeb6ce0c517c1c1c4937b332a/Protocol_A.md) used for the review has SHA-256 `5171835b01149870c4e49cb547d0f95fb69ad8f4418fd6ff67e971b426f98b75`.

The [method register](../low/SOURCES.md) distinguishes pointers from mathematical premises. I used the explicit calculations in the TeX. The construction of a countable model, the saturation argument, arithmetic compactness and derivative recursion are addressed in PL-LA01–08. The Ricci-flow method references in the Harnack, ancient, positive, standard, persistence, entropy and distance chapters supply no imported theorem here. In particular the completeness distinction is checked from metric domination and the contraction argument for a newly inserted end is checked on the specified end. The energy papers cited for motivation do not supply a compactness or regularity theorem in place of the internal proofs. The interchange argument credited to Lickorish is present in the move lemma, with a separate fixed-dimensional check in PL-LA23. I have not claimed to verify the original source literature anew. The linked PL calculation in §3 is the earlier project argument actually needed. The additional evidence in the [topology reading](../low-topology/RESEARCH.md) and [other mathematical reading](../low-second/README.md) gives complementary coverage, without supplying an axiom.

No computational inequality or finite enumeration stands in for a universal inference. Identity checks from the present folder can be repeated as follows.

```sh
shasum -a 256 -c SHA256SUMS
shasum -a 256 -c sources.sha256
(cd ../low/drafts/a4 && shasum -a 256 -c SHA256SUMS)
(cd ../core/drafts/04 && shasum -a 256 -c SHA256SUMS)
```

This supplement is intended for `research/pl-poincare/logic-audit/` alongside the reviewed project folders. Its scope is the pinned inputs above, independently of later assembly and release decisions.

