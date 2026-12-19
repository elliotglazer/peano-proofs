# T12 · Quaternion and projective-line recognition

Internal mathematical work for [PLAN-30](../../PLAN-30.md).
The baseline and initial objectives are in [PROJECT](PROJECT.md).
The claims below are paper proofs in the finite-table framework
of $I\Sigma_1$, with the upstream results and fixed comparisons
identified where used. [15 R1–R4](15-Selection.md) gives the
joined theorem for a maximum with a rank-one largest cover
or a projective-line simple quotient, with all ambient indices.

Let $G$ be finite nonabelian simple of two-rank at least three.
For each involution $t$ put $H_t=C_G(t)$, $B_t=O_{2'}(H_t)$
and $X_t=H_t/B_t$. In the selection branch maximize simple
quotient order among components of all $X_t$, then cover order
over one fixed tied simple type. The centralizer rank of a
selected component is taken **in the quotient**.

## Usable results

| Input | Conclusion and proof |
| --- | --- |
| Largest cover of rank one over the indicated maximal simple type | [04 Q](04-Quaternion.md) gives the five tag-two alternatives with exact parameters and graph maps. No prior normality or actual lift. Both the preserved and interchanged cases are included. |
| Actual quaternion component normal in the centralizer of its central involution, with full component centralizer of rank one | [04 A](04-Quaternion.md) gives the preserved-plane alternatives in this ambient rank range. No maximum. |
| Simple line component in $X_t$ with projected centralizer of rank one | [05 P1–P4](05-Projective.md) gives the six rows of P1. The large-field single support uses the order bound and proper-section witness of [T09 F1](../T09/Fusion.md), available from selection and $K_C(G)$. |
| Actual standard quasisimple subgroup with line quotient, including $A_5,A_6$ | [05 P5](05-Projective.md) gives the rank-one joins and the $A_9,J_2,A_{10}$ outcomes at higher rank. For a nonmaximal line see the single-support qualification there. |
| Singleton maximal simple line type at odd $q$, $n=(q-\eta)_2/2\ge4$, $q\equiv\eta\bmod4$, $\eta=\pm1$, all projected ranks at least two | [10 L1–L6](10-LargeCrossing.md) excludes $q\ne9$, including seven. [11 N1–N4](11-NineGrid.md) and [12 N5–N10](12-NineRecovery.md) give $A_{10}$ at nine, with no standardness premise. |
| Same singleton input at $n=2$, including $q=4$ after identification with the five-letter group | [T09 K](../T09/TwoCrossing.md), [J](../T09/TwoGrid.md) and [M](../T09/TwoTori.md) with [09](09-GridCompletion.md) exclude $q\ge11$. At five [13 F1–F5](13-FiveGrid.md) gives $A_9$ with reciprocal membership and [14 J1–J4](14-SharedFive.md) gives $J_2$ with a shared four. |
| Same singleton input at $q=2^f\ge8$ | [T08 L](../T08/12-EvenLine.md), [its second part](../T08/13-Axes.md) and [L+](../T08/14-EvenShears.md) give exclusion. |

Use [06 W1–W4](06-Witness.md) for the maps and signed
transitions at the exact indices. The table distinction
between a component in $X_t$, the perfect lift and an
actual standard subgroup is essential throughout.

## New reductions and dependencies

* [01](01-SparseSignalizer.md) proves odd completion on
  selected points of an elementary space, including the ten
  pairs among five symbols. [02](02-RedKernels.md) and
  [03](03-PairedTransport.md) use it to prove cyclicity
  of the odd kernel for a simple odd line with projected
  centralizer of rank one and two-part at least four. This
  supplies the actual lift needed from LinePair §4 onward.
* [07](07-ReciprocalGrid.md) develops the internal pair,
  the two independent four actions and the mixed-point
  exclusion. [08](08-Swaps.md) excludes conjugacy to a
  swap by a direct conjugation between diagonal reflections.
  [09](09-GridCompletion.md) gives the mixed-centralizer
  condition for odd completion. [T09 G](../T09/Grid.md)
  and [T09 H](../T09/FourGrid.md) supply this condition,
  with the modifications in 11 at nine. [T08 C](../T08/04-Singleton.md),
  [G](../T08/05-Reciprocal.md) and [H](../T08/06-Pairs.md)
  give the selection, propagation and pair tests. The
  nonisolated square case also uses T05 on proper subgroups.
* [10](10-LargeCrossing.md) reaches a grid by restricting
  once to a conjugacy class closed under matching. At nine
  a marked field centralizer comparison replaces the large
  subfield test. [12](12-NineRecovery.md) forces the field
  orientation at a regular four and recovers an actual
  standard six-letter group after completing ten odd cores.
* [13](13-FiveGrid.md) handles independent and simultaneous
  exterior signs before obtaining standardness. Its mixed
  centralizer and two-class argument use [T09 J](../T09/TwoGrid.md).
  [14](14-SharedFive.md) uses the other Sylow configuration
  of [T09 K10](../T09/TwoCrossing.md) and
  [L](../T09/TwoCentralizer.md). Its normalizer criterion
  recovers an actual standard five-letter group after completion
  on all fifteen points. The strong closure results used by
  the shared case include [T05 S](../T05/01-statements.tex)
  on $G$ itself.
* [Checks](Checks.md) records the replay, input hashes,
  observed counts, mutation tests and the remaining
  fixed-model dependencies. The checked programs are
  [replay.py](replay.py), [local_tests.py](local_tests.py) and
  the separate [grid_tests.py](grid_tests.py).
  The captured output is [replay.txt](replay.txt).

## Boundary

The selection arguments at higher projected rank above
assume a singleton occurrence at each supporting involution.
Multiple occurrences use [T08 J++](../T08/10-ThirdPoint.md).
For the maximum in [15](15-Selection.md) the singleton
and rank conditions are derived or split into cases.
The standard and rank-one conclusions in 04–06 cover
their own inputs independently. No automatic passage from
an arbitrary quotient component to standardness, no
unconditional nonmaximal large-field exclusion and no
proof of the full ambient classification are claimed.

## Research record and manuscript

The [research handoff](Review.md) records the development
of these proofs, the applications A1–A9, the findings
F01–F08 and the distinction between the earlier partial
checkpoint and the joined draft. See the
[manifest](SOURCES.sha256) and its [checker](inventory.py)
for the files used at this stage.

The self-contained XeLaTeX source file
[projective-lines.tex](projective-lines.tex) includes all
fifteen papers, the parameter tables and a numbered
register of the companion sources. It is generated by
[article.py](article.py). [Checks](Checks.md) gives the
build and replay instructions. The companion results remain
mathematical inputs to this draft.
