# T27 · Binary extraspecial recognition

**Status.** Checked conditional paper theorem for [T27 in the plan](../../PLAN-30.md), with the bounded cases resolved and with explicit witness constructions. The inputs and original task are in [PROJECT](PROJECT.md). This folder supplies one implication to the B8 assembly. It makes no claim of formal verification, of a complete proof for the other B8 branches or of a release verdict.

## The implication

Let $G$ be a finite nonabelian simple group table. A 2-local is the full normalizer of a nonidentity 2-subgroup of $G$. Assume

1. $C_H(O_2(H))\le O_2(H)$ for **every** 2-local $H$.
2. Writing $e_p$ for the maximum elementary abelian $p$-rank of any 2-local, $\max_{p\ {\rm odd}}e_p\ge4$.
3. Some $M$ maximal by inclusion among the 2-locals has both of the following properties. Every characteristic abelian subgroup of $Q=O_2(M)$ is cyclic, and $M$ contains an elementary abelian group of order $3^{e_3}$.

Then $Q$ is extraspecial of order $2^{1+2w}$ with $w\ge4$. For its central involution $x$ we have $M=C_G(x)$. In $I\Sigma_1$ the **original** table has an accepting answer $C(G)$ as defined by [v2 §3](../../../../releases/cfsg-v2.0.0/cfsg.tex#L446-L590). In particular the result applies with $e_3\ge4$ and no further prime or balance assumptions. There is no hypothesis on the answers for proper sections.

For the binary exits in [T25, Theorem R](../T25/Radicals.md), [O1](../T25/OddTest.md) and [the extension alternative](../T25/Constrained.md) take a maximal 2-local through the specified elementary group $E$ **when obtaining** the cyclicity conclusion. This is a maximal 2-local, since any larger one still contains $E$. The rank retained there is $m=e_3\ge4$. Every characteristic abelian subgroup of $Q$ is $E$-invariant, so the stronger cyclicity conclusion where given suffices. This use does not pass cyclicity up from the core of a smaller normalizer. The existence of such an exit is a separate T25 question.

## Table of answers

Weak closure here means $x^G\cap Q=\{x\}$. After the first two rows the cases have even width and are nonclosed. The tensor sign belongs to the **second quadratic form on the factor**. The original core norm has plus type in both tensor cases.

| Case | Tag | Index | Witness proof |
|---|---:|---|---|
| $w=4$ | 3 | $15$ | [Conway §§4–5](Conway.md) |
| $w\ge5$, weak closure | 2 | $(1,w+1,2,1)$ | [Weak §4](Weak.md) |
| $w\ge6$, tensor plus | 2 | $(4,(w+4)/2,2,1)$ | [Orthogonal §4](Orthogonal.md) |
| $w\ge6$, tensor minus | 2 | $(5,(w+4)/2,2,1)$ | [Orthogonal §4](Orthogonal.md) |
| $w=10$, binary determinant | 2 | $(6,0,2,1)$ | [ExceptionalClosure §§1–5](ExceptionalClosure.md) |
| $w=10$, Hermitian determinant | 2 | $(11,0,2,1)$ | [ExceptionalClosure §§1–5](ExceptionalClosure.md) |
| $w=16$, Pfaffian | 2 | $(7,0,2,1)$ | [ExceptionalClosure §§1–5](ExceptionalClosure.md) |
| $w=28$, cubic on 27 coordinates | 2 | $(8,0,2,1)$ | [ExceptionalClosure §§1–5](ExceptionalClosure.md) |

The rows are implications. For $C(G)$ one may stop once there is an accepting answer. In particular there is no need to exclude the plus tensor at six or the binary determinant at ten by an additional odd-rank argument. We do not claim realizability of each line subject to the original rank hypotheses. The weak-core corollary of [BinaryWitness](../../HighRank/large/BinaryWitness.md) is outside this implication.

## Proof and dependency ledger

Read the following notes together with the linked internal lemmas at the [project baseline](../../PLAN-30.md). Revision `a353e318d13a88a08780c78c7e65853d8389bec6` fixes the existing mathematical inputs. The later [Residual](../../HighRank/large/Residual.md) arguments present there allow direct recognition in place of the finite-order reduction in [Bridge](../../HighRank/large/Bridge.md) and the external alternatives of [Published](../../HighRank/large/Published.md). The notes give the interfaces used, corrections and shorter proofs. They do not invoke the classification or a recognition theorem assuming it.

1. [Conway §§1,6](Conway.md) reduce the marked core to extraspecial type and give the width bound. Use §6 when the prime supplying rank four may differ from three. Sections 2–5 handle width four by the local geometry, the two incident stabilizers and their common lifts, both order bounds and signed reductions. The movement inputs use [Part III, isolation](../../RankTwo/01-isolation.tex#L795-L803) and [its corollary](../../RankTwo/01-isolation.tex#L899-L911).
2. [Weak §§1–4](Weak.md) construct the unitary action, exclude exceptional commuting pairs, normalize the additive coordinate and give the label list. The weak-closure hypothesis and §6 in [WeakUnitary](../../B8/WeakUnitary.md) are read in numerical order despite their placement.
3. [OppositePairs §§1–5](OppositePairs.md) use self-centralization at an involution outside the marked class to prove $X_u\cap X_v=0$ for opposite class vectors before knowing their dimensions. Injectivity of the difference on $X_u$ gives the rank bound. This obtains maximal singular spaces and radical-free cubics without preliminary irreducibility.
4. [SharedSelection §§1–4](SharedSelection.md) give a shared element spanning its difference space. For full rank, (3) sharpens the intersection dimension to two at every incident exterior point. This removes the 1701-point alternative including at width six. [Orthogonal §§1–4](Orthogonal.md) then identify the whole component and compare the integral spin arrays. For proper rank the grid is impossible and the seven remaining parameter rows are listed in SharedSelection §4.
5. [ExceptionalPoints §§1–4](ExceptionalPoints.md) exclude widths 18 and 12 and the minus case at width 16. They determine the four cubics and the actual point stabilizer actions. [Charts §§1–4](Charts.md) give the four local class sizes $1395,891,75735,277347807$ respectively, the opposite charts, and a common generation and primitivity proof.
6. [Fusion §§1–6](Fusion.md) prove connectivity in the original table. At widths 16 and 28 the proof establishes equality of three full fixed spaces, including the possibility of a single lost central sign. Section 3 gives the half-spin argument using fixed monomials and natural annihilators. [Lifts §§1–5](Lifts.md) recover the sections, including their central bits, and generation by two extraspecial groups.
7. [ExceptionalClosure §§1–5](ExceptionalClosure.md) compare to the integral carrier, its full fixed group and the two projections of a paired subgroup. Passing to the derived group modulo its center gives the required labels. The controlling arrays are [v2, lines 4114–4273](../../../../releases/cfsg-v2.0.0/cfsg.tex#L4114-L4273), with [the ideal inclusion](../../../../releases/cfsg-v2.0.0/cfsg.tex#L1993-L2002) and [integral contraction](../../../../releases/cfsg-v2.0.0/cfsg.tex#L2168-L2216).

## Arithmetic and evidence

The following internal results also cover the recurring elementary steps in ledger entries 1–7.

* [Part I, Chapter 1](../../OddOrder/01-arithmetic.tex) gives bounded tables and list recursion. [Chapter 2 §§1–3](../../OddOrder/02-solvable.tex#L17-L388) gives orbits, Sylow arguments, the normalizer condition, commutators, Frattini quotients and normal cores throughout. Its [coprime-action and transfer arguments](../../OddOrder/02-solvable.tex#L538-L990) are used especially in entries 1, 3 and 4.
* [Chapter 3 §§1–2](../../OddOrder/03-characters.tex#L22-L240) gives the linear calculations and finite field bounds throughout. For rank and character calculations in entries 1, 2, 4 and 5 use [invariant summands](../../OddOrder/03-characters.tex#L392-L501) and [simultaneous weights](../../OddOrder/03-characters.tex#L502-L564). In particular dual weights are inverses, and in an exterior square only products on distinct basis positions occur.

The notes give the bounds for varying dimensions, searches, graph closures and witnesses. The tag-2 outputs use actual cosets of the derived fixed group modulo its center. The maps use left actions in the displayed multiplication order. Tag 3 uses the literal signed words and individual allowed moves. The deterministic construction proves existence of all $16\lvert G\rvert$ paths by recursion over finite enumeration traces. The full list has not been serialized. The separate explicit sample exhausts the 960 signed transitions of the first subgroup and checks each move individually.

[Replay C1–C7](Replay.md) records code, dependencies, hashes, commands, deterministic results, failure tests and the distinction between fixed calculations used in the proof and diagnostics. The ordinary execution environment is trusted for the reported computations. [The complete Conway log](conway.out) includes the seed and word hashes. The source of row 15 is [Tau Ceti, Conway/One.lean, line 223](https://github.com/TauCetiProject/TauCeti/blob/8da081f38942c3b2b4930ac863f772106d6ef9d8/TauCeti/GroupTheory/SpecificGroups/CFSG/Sporadic/Conway/One.lean#L223), used only as mathematical data via [the compiled table](../../Shared/catalogue_data/README.md). For source-object verification use [T29 S1](../T29/Sources.md) and for an independent comparison use [T29 K1](../T29/Conway.md#k1-the-width-four-comparison-at-15). The doubled bound omits the length-351 word at sorted position 4. The final reductions retain all 45 relators, including the five leading inverse signs.

The [author-review manifest](ProofHashes.txt) gives SHA-256 for these notes and local artifacts with LF line endings, including this ledger. T29 checked the literal presentation separately. The mathematical review here is otherwise by the author of these notes. No residual bounded recognition case or further mathematical premise has been identified inside this implication. Independent review of this proof and assembly with the other branches remain project tasks.
