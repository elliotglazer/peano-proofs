# Abelian Sylow 2-subgroups

The input is a finite nonabelian simple group $G$ with
abelian Sylow 2-subgroup $P$. No catalogue hypothesis on
proper sections is needed. The reduction ends with one
of the following alternatives.

| Rank of $P$ | Conclusion | Where proved |
|---|---|---|
| Two | $P$ is a four, $G=\operatorname{PSL}_2(q)$, $q\ge5$ odd and $q\equiv3,5\bmod8$ | [III.2](../../RankTwo/02-shapes.tex), [III.8](../../RankTwo/08-four-recognition.tex) |
| At least three, all involution centralizers soluble | $P$ is elementary and $G=\operatorname{PSL}_2(|P|)$ | [AbelianSlots §1](AbelianSlots.md) |
| Three, some involution centralizer nonsoluble | $P$ is elementary and every involution centralizer is $\langle t\rangle\times(\operatorname{PSL}_2(q)\rtimes\Gamma)$, with $q$ as in the first row and $\Gamma$ odd field automorphisms | [AbelianSlots §3](AbelianSlots.md), [EightBalance §§1,7](EightBalance.md) |
| At least four, some involution centralizer nonsoluble | Impossible | [AbelianSlots §§2–5](AbelianSlots.md), [AbelianSylow](AbelianSylow.md) |

## Proof order

1. Use Part I, [II.1](../../Embedding/01-reduction.tex),
   [II.12](../../Embedding/12-recognition.tex) and
   [III.1](../../RankTwo/01-isolation.tex) together with
   the rank-two row. The common odd-group input is
   [OddSpan](../../B4/OddSpan.md), with its
   [normalizer lemma](../../B4/Normalizer.md).
   AbelianSlots §1 explains why a single elementary
   eight suffices for completion at any larger rank.
2. Prove EightBalance for an elementary Sylow eight
   separately. Its balanced case uses
   [EightBalanced, corrected](../outer/EightBalancedCorrected.md) and the
   fusion and overgroup calculation through (4) of
   [RankOneEight §4](RankOneEight.md), independent of
   the module estimates there. The other case uses
   [QuadraticAction](QuadraticAction.md) and induction
   on smaller groups with the same local hypothesis.
   No recognition of a rank-three group enters.
3. In AbelianSlots induct on the smaller simple
   sections, **only** for the four rows above. The
   rank-three automorphism argument uses the centralizers
   just obtained. [AbelianFusion](AbelianFusion.md)
   controls two rotations in the odd fusion group.
   This yields the direct summands in AbelianSlots (8).
4. AbelianSylow §§2–4 extend each local torus action
   using [WeakBalance §§1–2](WeakBalance.md) and complete
   the common kernels by OddSpan. Sections 5–8 use the
   resulting normalizer, disjoint supports and actual
   commuting lifts to contradict II.12.

## Recognition after the reduction

The third row supplies an **actual** normal simple subgroup
in the centralizer. Its centralizer there has order two,
and the induced outer action is odd. This is exactly the
entry to the [projective series](../projective/README.md),
which proves $\Gamma=1$ and treats the small Ree groups
and the first Janko group. For a direct treatment at
$q=5$ see [JankoOrder](../balance/JankoOrder.md) and
[JankoModule](../balance/JankoModule.md), with
[DefectLine](../balance/DefectLine.md). The order result
alone supplies the smaller five-case input in projective
09. The comparison with the specified finite presentation
is separate from the reduction.
