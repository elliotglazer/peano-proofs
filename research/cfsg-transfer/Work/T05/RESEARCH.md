# Research handoff for abelian strong closure

## Coverage and conventions

This is the T05 contribution to the transfer project at
[the target and baseline](PROJECT.md). It covers the present study.
There is no prior T05 release whose tag or review verdict changes.
The substantive working files below are the mathematical notes from
this study, revised in place as the argument was checked. The earlier
development is preserved at its original paths. No missing
original is known among the listed notes. No reconstruction of an
unavailable source, personal material, or transcript excerpt is
included. The source hashes and corrections distinguish the earlier
arguments from the paper now offered for assembly.

In $P\in\operatorname{Syl}_2(G)$, strong closure means that for all
$a\in A$ and $g\in G$, if $a^g\in P$ then $a^g\in A$. A four and
an eight are elementary abelian groups of those orders.
$\mathcal I(P)=\{x\in P:x^2=1\}$ includes the identity.
The subgroup it generates is $\Omega_1(P)$. When it is proved
elementary these two objects agree. The odd core is denoted by $O$.
We use $x^g=g^{-1}xg$, and left conjugation for homomorphisms to
groups of left operators.

## Working notes from this study

| Notes | Material | Manuscript |
| --- | --- | --- |
| [Simple](Simple.md) | Elementary induction, higher exponent, abelian reduction, indices and codes | [1](01-statements.tex), [10](10-conclusion.tex) |
| [Normal closure](NormalClosure.md) | Detection, local factorization, scalar actions, central kernels and generated subgroup | [2](02-closure.tex) |
| [Reduction](Reduction.md) | Moving factors, comparison at intersections, transfer and lifted normalizers | [3](03-reduction.tex) |
| [Three](Three.md) | Seven planes, a central complement and mixed involutions | [4](04-planes.tex) |
| [Four](Four.md) | Four-group kernels, spread, normalizer of order 32 and completion on eights | [5](05-four.tex) |
| [Point action](PointAction.md) | Multiple representatives, smaller simple images, removal of the odd kernel and the fixed-set sizes | [6](06-action.tex) |
| [Projective](Projective.md) | Affine groups with scalars and the projective contradiction | [7](07-projective.tex) |
| [Unitary](Unitary.md) | End planes, norm automorphisms, reflections and the three planes at four | [8](08-unitary.tex) |
| [Suzuki](Suzuki.md) | Shears, polar maps, radicals, exceptional commutators and incidence | [9](09-suzuki.tex) |

The TeX chapters were developed from these notes, with numbered
statements, an introduction and source references. Their assembled
proof is the authoritative version. [FINDINGS](FINDINGS.md) records
the material corrections. The links in the source notes to other
arguments are for provenance and comparison. The current dependencies
are given in the [ledger](LEDGER.md).

## Earlier approach and changes

The [earlier guide](../../HighRank/lifting/StrongGuide.md) separates
several inductions. The following links retain the original work
behind the present argument.

1. [StrongLocal](../../HighRank/lifting/StrongLocal.md),
   [StrongStructure](../../HighRank/lifting/StrongStructure.md) and
   [components](../../B5/Components.md) motivate N1 and N2.
   One cannot assume that a moving component already contains a
   noncentral member of $A$. The semidirect product of order twice
   that of the simple quotient detects its projection. For the
   abelian-Sylow automorphism test, taking an odd orbit product in
   an abelian Sylow group of an automorphism extension avoids
   recognizing the underlying simple group. To bound the central
   kernel one needs both the central pairing and a second transfer
   after killing its image.
2. The central-coordinate notes
   [ClosedCoordinates](../../HighRank/outer/ClosedCoordinates.md),
   [ClosedMany](../../HighRank/outer/ClosedMany.md) and
   [ClosedThree](../../HighRank/outer/ClosedThree.md) are combined
   with [StrongOrbits](../../HighRank/lifting/StrongOrbits.md)
   and [StrongMany](../../HighRank/lifting/StrongMany.md).
   The comparison at a common centralizer works directly with
   the normal moving product and $A\cap O_2$. This bypasses the
   general fixed-component argument in
   [LocalTransfer](../../HighRank/outer/LocalTransfer.md).
   The maps on the odd groups may be taken on all the coordinates.
   Vanishing of their joint kernel is what allows the terminal
   derived lifts in the original group.
3. [FourLocal](../../HighRank/lifting/FourLocal.md),
   [FourKernels](../../HighRank/lifting/FourKernels.md),
   [FourSpread](../../HighRank/lifting/FourSpread.md) and
   [ClosedEight](../../HighRank/outer/ClosedEight.md) give the
   small-dimensional route. Balance at just three involutions
   cannot be submitted to I.11.3. The proof uses an actual eight,
   and when all cosets are active it first produces a sixteen.
   A mixed product of two involutions in §4.4 supplies a common
   last argument here and at seven planes.
4. [OddBlocks](../../HighRank/lifting/OddBlocks.md),
   [Separated](../../HighRank/lifting/Separated.md) and
   [FixedLines](../../HighRank/lifting/FixedLines.md) are the
   earlier central point-action route.
   [StrongBlocks](../../HighRank/lifting/StrongBlocks.md),
   [StrongDisplacements](../../HighRank/lifting/StrongDisplacements.md)
   and [StrongFinal](../../HighRank/lifting/StrongFinal.md)
   handle the wider setting. In the present proof the elementary
   hypothesis on smaller simple sections already puts every Sylow
   involution of the smaller permutation image in its projected
   attachment. This gives strong embedding there. The odd fixed
   point then follows by coprime complement conjugacy on the
   punctured set. This is why the central and noncentral problems
   admit one induction.
5. The projective case uses the calculations of
   [EvenAffine](../../HighRank/balance/EvenAffine.md),
   [AffineSinger](../../HighRank/outer/AffineSinger.md) and
   [ProjectiveFixed](../../HighRank/outer/ProjectiveFixed.md).
   The potential dimension-three exception to the affine lemma
   is handled by lifting the involution and correcting its square.
   The remaining transfer distinguishes odd and even binary
   dimensions.
6. [UnitaryLines](../../HighRank/lifting/UnitaryLines.md) and
   [UnitaryOverlap](../../HighRank/lifting/UnitaryOverlap.md)
   lead to the norm and reflection tests. Use the corrected degree
   in [§8.1](08-unitary.tex), as explained in
   [FINDINGS](FINDINGS.md). The fixed set of the torus is
   considered as a genuine action of a group generated by attachments
   inside a proper centralizer.
7. [SuzukiLines](../../HighRank/lifting/SuzukiLines.md) and
   [SuzukiForms](../../HighRank/lifting/SuzukiForms.md) give the
   torus and square calculations. With zero mixed coefficient,
   a torus fixing one singular vector would stabilize a proper
   nonzero hyperplane on the values. With nonzero mixed coefficient,
   the sum of vectors in the trace radicals supplies a fixed
   singular vector. This avoids having to describe the entire
   isometry group. An extra commutator at eight still needs its
   own normalizer argument.

The [disjointness review](ReviewT08.md) concerns the separate
[T08 argument](../T08/02-Separation.md). Its theorem would give
a shorter contradiction once a strongly closed complement is
available. The paper retains the mixed-involution proof to keep
the two arguments independent.

## Use in further work

For a proper local group, use [N1](02-closure.tex#L13) in its
odd-core quotient, with the indicated Sylow group. For a normal
closure in an arbitrary ambient group, use
[N2](02-closure.tex#L43). Actual simple factors follow under the
two trivial-core hypotheses of [Corollary 2.3](02-closure.tex#L383).
A question about occurrence or presentations of the exceptional
covers requires additional input. The present argument gives only
the bound. For indexed simple outputs, see
[§10.4](10-conclusion.tex#L80). The additional Part VI identification
can be audited independently of the structural results.

To review or assemble the study, verify the source hashes, repeat
the tests in [CHECKS](CHECKS.md), and compare any later edits with
[the claim ledger](LEDGER.md). The next project step is the lead's
review of the assembled part. The output is part of this contribution. The
source files contain no release tag or change to an earlier edition.
