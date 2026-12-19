# Transfer of the classification to $I\Sigma_1$

[Paper](../Papers/transfer.pdf) · [Standalone TeX](../Papers/transfer.tex) · [TeX with sections](transfer.tex) · [Source checks and mathematical examples](Checks/README.md)

[Exact scope](PROJECT.md) · [Claim inventory](INVENTORY.md) · [Source passages](APPLICATIONS.md) · [Findings](FINDINGS.md) · [Research handoff](RESEARCH.md) · [Edition record](EDITION.md) · [Earlier reading](CHECKS.md) · [Earlier results](INPUTS.md)

**Objective 2.** The question is whether the existing proof of exhaustiveness can be carried out with $\Sigma_1$ induction. The proof under examination is [AxiomMath/CFSG](https://github.com/AxiomMath/CFSG/tree/a41915e0ff87cecea74bdae2913db9b498a39c90), at the [classification conclusion](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Statement.lean#L3709-L3724). The arithmetic statement uses the [indexed test](../../../../releases/cfsg-v2.0.0/cfsg.tex#L446-L590). Each simple table must have an accepting answer. Neither simplicity of every catalogue entry nor uniqueness of catalogue indices is required.

An ordinary finite group argument can be cited once its hypotheses, constructions and inductions are covered by the interpretation. A step outside those rules requires a transfer proof or a substitute with the same consequence where used. A statement about finite groups can rely on an arbitrary infinite group, on algebraically closed fields or on induction on a predicate outside the available scheme. A citation alone would then leave a gap.

## What counts as coverage

[The earlier comparison](../../Transfer/Coverage.md) identifies the root, the two catalogues and a sample of 113 argument positions in ten calls. The ten calls omit internal applications as well as other alternatives. The sample helps detect scope errors. It gives no count of the exceptional steps.

For each conclusion needed by the root we track the precise specialization used, the earlier interpretations which apply, and the exceptions. A replacement of a stronger intermediate assertion by a weaker one requires an implication at every retained use. An unused stronger branch can be discarded. The [finite interpretation](../../Transfer/General.md), [choices and induction](../../Transfer/Induction.md), [arithmetic of characters](../../Transfer/Characters.md), [field changes](../../Transfer/Fields.md) and [elimination over fields](../../Transfer/Geometry.md) are starting points for this analysis. The root must deliver all the finite witnesses on the original input with a single induction argument valid for arbitrary input size.

The earlier [independent papers and working notes](../README.md) are available as alternative proofs of specified implications. A gap in an alternative derivation may be immaterial to the transfer. A proof on that route can discharge a transfer obligation only after matching the input and output. This directory records the transfer argument separately.

The [specialization argument](Specialization.md) removes one use of the rank-three model census and explains the induction issue caused by negating an existential catalogue predicate. [The classification assembly](T30.md) states the hypotheses of the induction step.

## Division of the audit

The numbers identify research assignments. Each entry links to the mathematical supplement. The [application inventory](INVENTORY.md#section-applications) links each paper section to its second reading. The earlier [inventory](../INVENTORY.md) concerns the independent mathematical developments.

| Assignment | Source or obligation |
| --- | --- |
| [T01](T01.md) | Induction and choice on varying finite domains |
| [T02](T02.md) | Soluble and general signalizer functors |
| [T03](T03.md) | Algebraic closures, algebraic groups and field changes |
| [T04](T04.md) | Representations and characters |
| [T05](T05.md) | Strong closure and abelian Sylow groups |
| [T06](T06.md) | Component type and the local B theorem |
| [T07](T07.md) | Unbalanced recognition and outer automorphisms |
| [T08](T08.md) | Standard subgroup recognition |
| [T09](T09.md) | Rank-two standard recognition |
| [T10](T10.md) | Sectional two-rank and twin models |
| [T11](T11.md) | The classical involution theorem |
| [T12](T12.md) | Quaternion components |
| [T13](T13.md) | Alternating standard components |
| [T14](T14.md) | Odd classical standard components |
| [T15](T15.md) | Even Lie type, including small cases |
| [T16](T16.md) | Exceptional and sporadic components and multipliers |
| [T17](T17.md) | Quasithin case division and unique maximal local |
| [T18](T18.md) | Several maximal locals but no faithful local |
| [T19](T19.md) | Quasithin recognition from local models |
| [T20](T20.md) | Faithful locals and H13 |
| [T21](T21.md) | Odd local rank three and core exclusion |
| [T22](T22.md) | First rank-three outcome |
| [T23](T23.md) | Prime-three outcome and strong embedding |
| [T24](T24.md) | Rank-three model identifications |
| [T25](T25.md) | Large rank alternatives and local balance |
| [T26](T26.md) | Exclusion of the weak-core alternative |
| [T27](T27.md) | Binary recognition and large extraspecial subgroups |
| [T28](T28.md) | Large rank standard Lie type |
| [T29](T29.md) | Sporadic presentations and witnesses |
| [T30](T30.md) | Assembly, proper sections and catalogue comparison |

## Edition `cfsg-transfer-v1.0.0`

**Protocol_A tracked author verification · 19 December 2026.** See [the final reading](EDITION.md), [later source checks](BOUNDARY.md), [reproduction instructions](Checks/EDITION.md) and [the source concordance](LOCATORS.md).

All four cases are joined in §36 of the [paper](../Papers/transfer.pdf). Theorem 36.1 concludes indexed exhaustiveness in $I\Sigma_1$. We cite the existing ordinary finite group arguments and audit the inductions, infinite constructions and changes of hypotheses required for arithmetic. The [order induction](T01/Root.md) allows every smaller simple table. [The comparison of the cases](T30/RootReview.md) checks that each of the stronger hypotheses used at the final order is available there.

The [replay program](Checks/replay.py) reproduced the recorded outputs of all [33 checks](Checks/COMPUTATIONS.md). A separate [case index](DEPARTURES.md) gives the 96 comparisons with Axiom Math’s [changes to the published arguments](https://cfsg.axiommath.ai/CFSG_errata.pdf), including the Monster identification. The [three additional replays](Checks/FIXED.md) also passed. The [first reading](CHECKS.md) gives the starting point for the additional application checks.
