> **Historical proposal, incomplete.** The RankFilters note mentioned below could not be located. The current [binary reduction](../HighRank/large/Bridge.md) uses a different argument and gives its remaining hypotheses. Do not rely on any occurrence of RankFilters below.

# B8 paper route and remaining implications

This note separates the paper arguments here from the results used by the [pinned larger-even assembly](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Assembly/LargeEven.lean#L2692-L2727). The target is [v2 §30, B8](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/releases/cfsg-v2.0.0/cfsg.tex#L5511-L5526). In all statements assume $G$ is finite nonabelian simple, $K_C(G)$, characteristic two type, and $e(G)\ge4$. A source reference below identifies a mathematical result to be supplied on paper. It is not an additional assumption on $G$ and does not by itself prove that result in the manuscript's setting.

## 1. Retain the rank in the reduction

Write $\beta_m=\{p\text{ odd prime}:e_p\ge m\}$, with $e_p$ the maximum elementary $p$-rank in a 2-local. Let $W(p)$ mean that every Sylow $p$-subgroup has its specified weak core contained in a 2-local. The extra requirement of global rank at least three holds for $p\in\beta_4$. For each elementary $B$ of order $p^{e_p}$ in a 2-local and each elementary plane $D\le B$ put
$$
                 \Delta_p(D)=\bigcap_{1\ne d\in D} O_{p'}(C_G(d)).
$$
Use the [source condition](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Open/GLADefs.lean#L200-L214) $\Delta_0(p)$ that for all such $B,D$ the group $\Delta_p(D)$ has odd order for $p\ge5$, and $[\Delta_p(D),B]$ has odd order for $p=3$.

The [rank reduction](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Assembly/PretrichotomyRankFourReduction.lean#L19-L99) uses the following two implications for $m\ge4$.

* **GL theorem B.** If $W(q)$ holds throughout $\beta_{m+1}$, then $W(q)$ or $\Delta_0(q)$ holds for every $q\in\beta_m$.
* **GL theorem A.** Suppose the preceding premise and conclusion hold, and some $q\in\beta_m$ has $e_q=m$ and $\Delta_0(q)$. Then some $p\in\beta_m$ with $e_p=m$ and $\Delta_0(p)$ has either $p=3$ and the $\mathrm{GF}(2)$ witness, or the full marked standard-type configuration at $p$.

Here is the finite selection step. If some $W(q)$ fails on $\beta_4$, choose $m$ maximal among the $e_q$ at failing primes and keep one such $q$. This is a maximum of a nonempty finite set bounded by $e(G)$. Now $W$ holds throughout $\beta_{m+1}$. Theorem B at $m$ gives its conclusion and forces $\Delta_0(q)$, so Theorem A applies. The prime $p$ it supplies need not be the selected $q$. In particular one need not and cannot infer failure of $W(p)$ solely from this argument.

**Useful strengthening for B8.** On this route the $\mathrm{GF}(2)$ recognition step is needed only when
$$
                           e_3=m\ge4,\qquad \Delta_0(3).
$$
These conditions are absent from the standalone $\mathrm{GF}(2)$ milestone. Accordingly a solution with this restriction suffices in the assembled argument after carrying along the witnesses. It does not prove the more general standalone statement.

The source proves [Theorem A](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Milestones/LC_GL_theorem_A.lean#L1146-L1171) separately. Its [construction of Theorem B](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Yardstones/M67c2c3e09a6b/Assembly.lean#L39-L110) combines the local balance theorem with the moving-around argument and Proposition 9.8. The inputs include local balance at 3, local two-balance at 3, 5 and larger primes, component tables, sporadic and Lie centralizers, and the pumping-up and uniqueness facts named there. The [pretrichotomy milestone](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Milestones/LC_GL_constructed_pretrichotomy_rank_four.lean#L1268-L1292) supplies these inputs. The paper work in this directory does not yet prove either GL implication in full.

## 2. Universal weak-core exclusion

The [source deduction](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Assembly/PreuniquenessExclusionRankFourReduction.lean#L24-L44) has two distinct steps.

1. [GL theorem C at rank four](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Milestones/LC_GL_theorem_C_rank_four.lean#L1969-L1975) takes the assertion of $W(q)$ for every $q\in\beta_4$ to the [full uniqueness conclusion](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Open/GLBDefs.lean#L54-L95). For a maximal 2-local $M$ let $\sigma(M)$ contain the selected primes at which $M$ contains an elementary group realizing $e_p$. For every $M$ with this set nonempty, the assertion requires almost strong embedding at every $p\in\sigma(M)$, and containment $H\le M$ for each 2-local $H$ with $r_p(H\cap M)\ge2$ at any such prime. Almost strong embedding includes Sylow and generated-core containments. It allows a solvable alternative only at $p\ge5$, with abelian Sylow group and the exceptional line, layer, Frobenius and normalizer requirements in the linked definition.
2. [Uniqueness exclusion](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Milestones/LC_GL_uniqueness_exclusion_rank_four.lean#L2344-L2365) disproves that conclusion. It uses the rank-four forms of the two AGL results, the $\mathrm{GF}(2^n)$ and pushing-up inputs, the catalog exclusion, and the uniqueness-case results of §§6, 8, 16, 19, 22 and 23 identified there.

The contradiction gives some failing $W(q)$ as required in §1. The [B7 graph criterion](../B7/Graph.md) turns the weak core into a component stabilizer. [Fusion](Fusion.md), [Saturated](Saturated.md) and [UnitGraph](UnitGraph.md) give actual failures in particular $\mathrm{GF}(2)$ cases. These are insufficient when the input has no such witness. The universal implications above or a replacement giving a failing prime remain necessary.

## 3. Recognition of the remaining extraspecial cases

The [source dispatch](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Yardstones/M3aba7dc4b8a8/Assembly.lean#L81-L187) takes the central involution $x$ in the local witness, $M=C_G(x)$, and the generalized Fitting subgroup $Q$ of $M$. In the characteristic two setting $Q=O_2(M)$ by v2 §5. The papers here deal with the two nonextraspecial alternatives, width four, weak closure for $w\ge5$ and full elementary 3-rank for $w\ge5$. By §1 the unresolved part on the assembled route therefore has
$$
    |Q|=2^{1+2w},\quad 4\le e_3<w,\quad \Delta_0(3),\quad
    x^G\cap Q\ne\{x\}.
$$
These conclusions use [HigherCenter](HigherCenter.md), [CenterFour](CenterFour.md), [Recognition](Recognition.md), [WeakUnitary](WeakUnitary.md), [Blocks](Blocks.md) and Width §1. In this remaining case [Mutual](Mutual.md) supplies the symmetric intersection with every other class point in $Q$, and [Linear](Linear.md) excludes a class vector outside an invariant maximal singular space.

The missing classification of possible quotients $\Gamma=M/Q$ is precisely where the source calls the [model-valued Timmesfeld theorem](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Milestones/CL_LIT_Timmesfeld_1978_large_extraspecial.lean#L451-L496). Its [inductive source proof](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LargeExtraspecial/S14Main.lean#L613-L762) leads to a list containing two ambient-group conclusions and several conclusions about the quotient. A group order alone does not give the required quotient isomorphism. Even the full list still needs ambient recognition for the latter conclusions.

| Timmesfeld conclusion at width above four | Further source result or paper reduction |
|---|---|
| $G\simeq PSL_{w+2}(2)$ or $PSU_{w+2}(2)$ | RankFilters (unavailable) excludes the first by the witness rank and the second by weak closure in its actual involution centralizer. |
| $w$ even, $w\ge6$, $\Gamma\simeq S_3\times\Omega(q)$ or $S_3\times O(q)$ for a nonsingular binary form in dimension $w$ | [Orthogonal case](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Yardstones/M3aba7dc4b8a8/Definitions.lean#L81-L92) gives the corresponding sign of $P\Omega_{w+4}(2)$. [Orthogonal](Orthogonal.md) concerns the distinct natural action in dimension $2w$. The plus-sign width-six quotient is excluded by RankFilters. |
| $w=6$ with the [fourth alternative](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LargeExtraspecial/BridgeConclusion.lean#L97-L112) involving the quasisimple layer and local data at an involution | The [width-six result](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Yardstones/M3aba7dc4b8a8/Definitions.lean#L41-L50) has possible outputs $PSL_8(2)$, $PSU_8(2)$, $P\Omega_{10}^{\pm}(2)$, $J_4$ and $Fi_{24}'$. The actual implication is [WidthSixAlternativeFourCase](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Yardstones/M3aba7dc4b8a8/Definitions.lean#L74-L80). RankFilters leaves the minus orthogonal and Fischer candidates, subject to its stated model comparisons. |
| $w=10$ and $F^*(\Gamma)$ of index at most two, isomorphic to $PSL_6(2)$ or $PSU_6(2)$ | [WidthTenE6Case](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Yardstones/M3aba7dc4b8a8/Definitions.lean#L93-L100) gives $E_6(2)$ or $\,{}^2E_6(2)$. RankFilters excludes the split input here. |
| $w=11$ with $\Gamma\simeq Co_2$, or $w=12$ with $\Gamma\simeq Co_1$ | [The two sporadic recognition statements](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Yardstones/M3aba7dc4b8a8/Definitions.lean#L117-L139) give Baby Monster and Monster. The stronger auxiliary centralizer witnesses in those statements are dropped by the B8 assembly after recognition. |
| $w=16$ or $28$ with $\Gamma$ simple and the specified extraspecial involution-centralizer data inside $\Gamma$ | [WidthsSixteenTwentyEightCase](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Yardstones/M3aba7dc4b8a8/Definitions.lean#L101-L116) gives $E_7(2)$ or $E_8(2)$. These even-field groups do not follow from the odd-field automorphism calculation. |

The [GF(2) milestone](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Milestones/LC_GL_GF2_recognition_rank_four.lean#L1671-L1690) names the specific proofs passed into this dispatch. The paper residual is to prove an adequate list under the restricted hypotheses above and the remaining ambient recognitions, or give a different direct argument.

## 4. Standard type and the final choice

The input must include the [local component, plane and neighbor definitions](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Assembly/GL83LocalCore.lean#L74-L146) and all [marking, normalization and odd-order requirements](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Assembly/GL83LieDefs.lean#L560-L578). The [standard-type milestone](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Milestones/LC_GL_standard_type_recognition_rank_four.lean#L180-L213) uses the following structure.

* The [two recognition inputs](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Yardstones/M3f9567aba59d/Reduction.lean#L1198-L1237) are subassembled from marked standard-subgroup tables, Coxeter labels, Weyl and type-specific steps, the configuration and root centralizers, and the rank-two Seitz input. They produce the root data and recognized central quotient of a nontrivial subgroup $G_0$ containing $L$, and the conclusion that its normalizer is the whole group or satisfies the indicated unique-fixed-point condition.
* In the [normalizer deduction](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/StandardType/GGCharTwoClosing.lean#L247-L319), if $N_G(G_0)=G$, simplicity gives $G_0=G$ and the recognized central quotient is $G$. Otherwise a 2-central involution fixes just one coset of this proper normalizer. The source uses Holt's result to obtain strong embedding or an alternating group. For the B8 target a valid B2 result gives $C(G)$ in the first case, and an alternating group of degree at least five already gives tag 1 in the second. This deduction does not need the stronger assertion that all such groups lie in the characteristic-two Lie subcatalogue.

[E7](E7.md) supplies the odd-field adjoint-model step addressed in v2 §30. The standard-type root-data construction and the normalizer alternative are additional obligations. A use of $K_C(G)$ in any of these arguments must remain confined to the allowed proper sections. Where the source uses its own catalog models one still needs the comparison with the exact output tables or presentations of v2 §3.
