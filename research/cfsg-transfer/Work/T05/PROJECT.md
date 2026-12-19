# T05. Abelian strongly closed subgroups at two

This research supplement works from revision
`a353e318d13a88a08780c78c7e65853d8389bec6` of the
[transfer project](../../PLAN-30.md), following the pinned
[Protocol A](https://github.com/elliotglazer/protocols/blob/ed51f74964c5fcddeb6ce0c517c1c1c4937b332a/Protocol_A.md).
The [stand-alone paper](strong-closure.tex), its
[working notes](RESEARCH.md), [ledger](LEDGER.md) and
[check records](CHECKS.md) are offered for assembly after
Part VI. The lead controls assembly and release. No earlier release
or verification status changes here.

## Target

Uniformly in $I\Sigma_1$ let $G$ be given by its multiplication table,
$P\in{\rm Syl}_2(G)$ and $A\le P$ abelian. Assume
$a\in A,\ g\in G,\ a^g\in P\Rightarrow a^g\in A$.

1. For $G$ nonabelian simple, $A\ne1$, establish that $A$ consists of
   all Sylow elements of square one, is central in $P$, and either $P=A$
   or $G$ is $\mathrm{Sz}(|A|)$ or $\mathrm{PSU}_3(|A|)$ in even
   characteristic. Give the exact residual abelian case of
   [VI.1.3](../../Abelian/01-reduction.tex) and isolate the extra
   identification needed for a catalogue answer in that case.
2. For arbitrary $G$ and every $A$, with $K=\langle A^G\rangle$, describe
   $K/O(K)$ and the image of $A$, including the possible exceptional
   central kernels, and prove the more local decomposition in every
   $H\ge A$ of [StrongStructure](../../HighRank/lifting/StrongStructure.md).
   No existence of individual nonsimple extensions is part of this target.

Use bounded finite tables, subgroup masks, quotient maps, action lists and
matrices. State explicit bounds for inductions, searches, new objects and
catalogue witnesses. No assumption on catalogue answers for proper simple
sections is available. The working inputs are Parts I–III, the reduction
of Part VI and the proofs linked from
[StrongGuide](../../HighRank/lifting/StrongGuide.md). Any unresolved
premise will be stated in the result using it. The consumers include the
component and local analyses of B5–B8 and T30. T04 owns the additional
rank-three identification in the abelian case. The bounds and the
induction on the fixed input's sections appear in
[§1.3](01-statements.tex#L72) and [§10.5](10-conclusion.tex#L147).
The [source register](SOURCES.md) records the Part VI uses in the
structural proof separately from the last identification.
