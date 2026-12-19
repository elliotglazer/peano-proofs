# Working proofs by assignment

[Research guide](README.md) · [Original questions](../PLAN-30.md) · [Common hypotheses and witness transport](T30/Assembly.md) · [Remaining implications](T30/Cases.md)

The first column links to the statement commissioned in each case. The second gives an entry point to the current argument. The last column identifies an application or a condition that must be checked before using it. All entries have the status of working proofs. The inventory does not convert any of the conditional implications into an unconditional one.

## Shared results

| Assignment | Proof or construction | Use and limitations |
| --- | --- | --- |
| [T01](T01/PROJECT.md) | [Order, action and multiplication](T01/README.md) | Part VI, Chapters 17–18 and 20–22. The last three chapters assume trivial field action. |
| [T02](T02/PROJECT.md) | [Field descent](T02/README.md) | Chapters 19 and 23–26. [The matrix on ordered pairs](T02/05-orbit.tex) finishes the exclusion on the original group. |
| [T03](T03/PROJECT.md) | [Conjugacy of the two actions](T03/README.md) | Chapters 27–29. The [exponent calculation](T03/COMPUTATIONS.md) is uniform in the field degree. |
| [T04](T04/PROJECT.md) | [Model and witnesses](T04/README.md) | Chapters 30–31. [Derivations at five](T04/J1.md) give an additional comparison for Chapter 16. |
| [T05](T05/PROJECT.md) | [Strong closure](T05/README.md) | See the [source applications](T05/SOURCES.md) for the division between the structural proof and the additional use of VI.1.1–2. |

## B5. Components in the quotient of a centralizer

The maximum is by the order of the simple quotient unless an argument expressly chooses a refinement. Write $X_t=C_G(t)/O(C_G(t))$.

| Assignment | Proof or construction | Use and limitations |
| --- | --- | --- |
| [T06](T06/PROJECT.md) | [Classical components and ties](T06/README.md), [boundary cases](T06/Endpoints.md) | Check the order and projected-rank alternatives before using the conclusions about lifts. |
| [T07](T07/PROJECT.md) | [Single maximum with projected rank one](T07/README.md) | The bounds depend on the family, field and hypotheses on other occurrences. See [the tests](T07/Checks.md). |
| [T08](T08/PROJECT.md) | [Selection](T08/01-ProjectedSelection.md), [transfer](T08/03-Transfer.md), [singleton](T08/04-Singleton.md), [multiple occurrences](T08/07-Multiple.md) | Use [the reading of the reciprocal pair argument](T08-review/README.md) with the later [third-point calculation](T08/10-ThirdPoint.md). A largest simple cover and a nonsimple cover need separate arguments. |
| [T09](T09/PROJECT.md) | [Projective-line fusion](T09/README.md), [reciprocal grids](T09/Grid.md) | Apply the [small](T09/TwoGrid.md) and [intermediate](T09/FourGrid.md) tests in their own parameter ranges. |
| [T10](T10/PROJECT.md) | [Central covers of four diagrams](T10/README.md) | Check [displacement](T10/Displacement.md) even for a fixed quotient element. The [nine-node calculation](T10/Nine.md) also enters the presentation comparisons. |
| [T11](T11/PROJECT.md) | [Five signed presentations](T11/README.md) and [Thompson comparison](T11/Thompson.md) | The [orders and ranks](T11/Orders.md) concern the literal positions. Distinguish a test on a supplied witness from the construction of one. |
| [T12](T12/PROJECT.md) | [Quaternion cases](T12/04-Quaternion.md), [projective lines](T12/05-Projective.md), [large crossings](T12/10-LargeCrossing.md) | Compare the [witness hypotheses](T12/06-Witness.md) with T08. [Computations](T12/Checks.md) delimit the signed comparisons. |
| [T13](T13/PROJECT.md) | [Alternating groups](T13/Simple.md), [double covers](T13/DoubleQuotient.md) and [singletons](T13/Singleton.md) | Distinguish the centralizer modulo its odd core from an actual standard component. |
| [T14](T14/PROJECT.md) | [Odd classical groups](T14/README.md), [maximum argument](T14/Maximum.md), [catalogue indices](T14/Indices.md) | Compare the precise lower dimension in each case with T06–T07. |
| [T15](T15/PROJECT.md) | [Even characteristic](T15/README.md), [odd kernels](T15/Signalizer.md), [tensor argument](T15/Tensor.md) | The linear cases have dimension and rank restrictions. |
| [T16](T16/PROJECT.md) | [Exceptional and sporadic components](T16/README.md), [checks](T16/Checks.md) | A comparison on a simple section has a different conclusion from recognition of the ambient group. |

## B6. Odd local rank at most two

The [generation argument](Generation/README.md) concerns every full local over a given Sylow group. The [case ledger](T30/Quasithin.md) separates empty and nonempty sets of faithful local witnesses.

| Assignment | Proof or construction | Use and limitations |
| --- | --- | --- |
| [T17](T17/PROJECT.md) | [Greatest local](T17/Greatest.md), [passive case](T17/Passive.md), [second transport](T17/Transport.md) | [Review](T17/Checks.md) of the premises passed to the cases of the sixteen and the four. |
| [T18](T18/PROJECT.md) | [Orthogonal module](T18/Geometry.md), [moving factors](T18/Moving.md), [diagonal action](T18/Diagonal.md) | Requires the full orthogonal action on a module of order sixteen and the specified kernel data. |
| [T19](T19/PROJECT.md) | [Four-element module](T19/01-four.md), [checks](T19/CHECKS.md), [rank-one factors](T19-review/Line.md) | The [hexagon review](T19-review/Hexagon.md) and [matrix comparison](Triality-review/Review.md) treat one geometric alternative. |
| [T20](T20/PROJECT.md) | [Nonempty local witnesses](T20/Kernel.md) and [the passive-case sieve](T20/Sieve.md) | The latter also enters T17. Preserve the choice of the moving factor and the distinction between one factor and an exchanged pair. |

## B7. Odd local rank three

| Assignment | Proof or construction | Use and limitations |
| --- | --- | --- |
| [T21](T21/PROJECT.md) | [Competing cores](T21/Escape.md), [clause B](T21/ClauseB.md), [degree nine](T21/Nine.md) | Check containment for the selected prime and the hypotheses of the uniqueness step. |
| [T22](T22/PROJECT.md) | [Primitive reductions](T22/OneMore.md), [rotations](T22/Rotations.md) and [two layers](T22/Layers.md) | Distinguish strict displacement from equality. Some estimates use T26. |
| [T23](T23/PROJECT.md) | [Strong embedding at three](T23/Projection.md), [tensor cases](T23/Tensor.md), [checks](T23/Checks.md) | The Sylow image after the specified odd-prime quotient is the abelian one. |
| [T24](T24/PROJECT.md) | [Rank-three models](T24/README.md), [exceptional ranks](T24/Exceptional.md), [calculations](T24/Checks.md) | Model data and compatible subgroup maps have to be forced on each residual input. |

## B8. Larger odd local ranks

| Assignment | Proof or construction | Use and limitations |
| --- | --- | --- |
| [T25](T25/PROJECT.md) | [Soluble signalizers](T25/Soluble.md), [completion](T25/Completion.md), [second proof of the induction](T25-review/Weight.md) | The soluble theorem uses balance and rank at least four. [Review](T25-review/README.md) distinguishes these assumptions from the general weak-core problem. |
| [T26](T26/PROJECT.md) | [Strong embedding](T26/README.md), [quadratic actions](T26/Quadratic.md), [checks](T26/Verification.md) | Record the chosen prime and the module actually available. The treatment of strict displacement does not automatically cover equality. |
| [T27](T27/PROJECT.md) | [Binary extraspecial recognition](T27/README.md), [replays](T27/Replay.md) | Requires a suitable maximal local. [The exceptional cases](T27/ExceptionalClosure.md) still require the passage to the indexed carrier. The proof supplies that passage under its stated local hypotheses. |
| [T28](T28/PROJECT.md) | [Marked linear input](T28/LinearInput.md), [matching](T28/LinearMatch.md), [normalizer](T28/Normalizer.md) | A recognition criterion for a specified linear mark does not cover the other possible standard types. |

## Catalogue and assembly

| Assignment | Proof or construction | Use and limitations |
| --- | --- | --- |
| [T29](T29/PROJECT.md) | [Catalogue comparisons](T29/README.md), [table of literal tests](T29/Catalogue.md), [source record](T29/Sources.md) | For each position, check the direction of the implication and the derivations required. |
| [T30](T30/PROJECT.md) | [Induction and encoding](T30/Assembly.md), [case ledger](T30/Cases.md), [local primes](T30/OddRanks.md) | At the end every surviving case has to produce an accepting answer on the given multiplication table. |

The documents are intended to be read together at the revision of this inventory. Substantial amendments and the records of any further reviews belong with the corresponding proofs.
