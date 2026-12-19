# Abelian strongly closed 2-subgroups

Let $A$ be a nonidentity abelian subgroup of a Sylow 2-subgroup
$P$ of a finite group $G$. Strong closure means that $a\in A$
and $a^g\in P$ imply $a^g\in A$. The paper argument has two
outputs.

* If $G$ is nonabelian simple, then $A=\Omega_1(Z(P))$ and
  contains every involution of $P$. Either $P$ is elementary
  abelian as in [AbelianGuide](AbelianGuide.md), or $G$ is
  $\mathrm{Sz}(|A|)$ or $\mathrm{PSU}_3(|A|)$ in even
  characteristic.
* For arbitrary $G$ the normal closure modulo its odd core
  is a central product of its center with the quasisimple
  components in [StrongStructure (1)](StrongStructure.md).
  The only possible nonsimple component is a central cover
  of $\mathrm{Sz}(8)$ by an elementary group of order at
  most four. Section 2 there gives the useful decomposition
  in any subgroup containing $A$.

These are proposed paper proofs in the same arithmetic scope
as Parts I–III. They have no assumption that proper simple
sections have already been classified. The abelian Sylow
reduction uses the actual centralizers in the rank-three
row. The separate identification of the groups in that
row is unnecessary here.

## Proof order

1. Use [AbelianGuide](AbelianGuide.md) through its reduction
   table, [II.12](../../Embedding/12-recognition.tex),
   [III.1–3](../../RankTwo/01-isolation.tex) and
   [III.8](../../RankTwo/08-four-recognition.tex).
   For odd kernels on an elementary eight use
   [OddSpan](../../B4/OddSpan.md). The fixed-component
   comparison used below is
   [LocalTransfer §§1–2](../outer/LocalTransfer.md)
   with [FixedAction](../outer/FixedAction.md).
2. Prove the central case with a proper point stabilizer
   [OddBlocks](OddBlocks.md) by an independent induction.
   Its separated case is [Separated](Separated.md) and
   [FixedLines](FixedLines.md), then
   [SuzukiLines](SuzukiLines.md), [SuzukiForms](SuzukiForms.md),
   [UnitaryLines](UnitaryLines.md) and
   [UnitaryOverlap](UnitaryOverlap.md). The field calculations
   use the explicit models of [II.2](../../Embedding/02-models.tex).
3. Prove the central four case by [FourLocal](FourLocal.md),
   [FourKernels](FourKernels.md), [FourSpread](FourSpread.md)
   and [ClosedEight](../outer/ClosedEight.md). This induction
   only needs its own conclusion on smaller simple sections.
4. For an arbitrary central elementary strongly closed subgroup
   pass to a minimal one using fusion on the center. Rank one
   is impossible by III.1 and rank two is step 3. For rank at
   least three use [ClosedCoordinates](../outer/ClosedCoordinates.md),
   [ClosedMany](../outer/ClosedMany.md) and
   [ClosedThree](../outer/ClosedThree.md). These induct on
   smaller simple sections for this central assertion. They
   give an abelian Sylow group or the subgroup needed in step
   2. In both cases the minimal subgroup already contains
   every involution of $P$ by the transitive torus or Sylow
   normalizer, hence is the original elementary subgroup.
5. Drop centrality in a new induction on simple group order.
   [StrongLocal](StrongLocal.md) supplies the moving coordinates
   and the Suzuki central-kernel calculation.
   [StrongOrbits](StrongOrbits.md) and [StrongMany](StrongMany.md)
   exclude movement and prove fusion control for the action
   on $A$. [StrongBlocks](StrongBlocks.md) counts outside
   fixed sets with possibly several representatives per label.
   Its smaller simple action invokes only the induction and
   step 2. [StrongDisplacements](StrongDisplacements.md) shows
   that all involutions in $P$ centralize $A$.
   [ProjectiveFixed](../outer/ProjectiveFixed.md) uses
   [AffineSinger](../outer/AffineSinger.md) and
   [EvenAffine](../balance/EvenAffine.md) for the projective case.
   [StrongFinal](StrongFinal.md) handles the other two cases by
   the automorphisms of the square maps and the indicated
   portions of step 2. Its last paragraph treats higher exponent.
6. [StrongStructure](StrongStructure.md) proves the general
   normal-closure theorem after the simple reduction. In
   particular when $O(G)=O_2(G)=1$ the generated subgroup is
   a direct product of actual simple components.

No assertion that all Suzuki extensions in the upper bound
occur, and no presentation comparison for an individual
extension, is needed for these statements.
