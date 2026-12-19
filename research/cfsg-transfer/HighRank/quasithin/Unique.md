# The unique maximal 2-local case of quasithin recognition

## 1. Statement and source boundary

Use the simple-table assertion and the indexed predicate \(C\) of [v2 §3](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0/parts/03-target.tex). The condition \(K_C(G)\) supplies that predicate for every nonabelian simple section of a proper subgroup of \(G\). A 2-local is an **entire normalizer** \(N_G(B)\) of a nonidentity 2-subgroup \(B\). A maximal 2-local is maximal by inclusion in that collection. It need not be maximal in the lattice of all proper subgroups. Write \(\mathsf T(G)\) for the condition that \(C_H(O_2(H))\le O_2(H)\) for every 2-local \(H\). Use the maximum \(e(G)\) of the elementary abelian ranks at odd primes within all the 2-locals, with zero included.

**Theorem U.** Let \(G\) be a finite nonabelian simple group with \(K_C(G)\), \(\mathsf T(G)\), \(e(G)\le2\), \(r_2(G)\ge3\) and no strongly embedded subgroup. Then for **each** Sylow 2-subgroup \(T\) of \(G\) there are at least two distinct maximal 2-locals containing \(T\).

**Corollary U1.** In the combined paper route, assuming the results of Volumes I–IV, a nonabelian simple \(G\) with \(K_C(G),\mathsf T(G), e(G)\le2\) and a unique maximal 2-local over a Sylow 2-subgroup satisfies \(C(G)\). Indeed low rank is handled by [IV, Chapter 22](../../FinalRank/22-catalogue.tex), and strong embedding by [II, Chapter 12](../../Embedding). Theorem U excludes the remaining case. In the four remaining implications of IV, Corollary f22:rest, the connectedness premise is available as well. It is not needed separately in Theorem U.

The source split in [QTKEAssembly](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/QuasithinUnique/QTKEAssembly.lean) has this unique-overgroup case and two cases according to faithful local data. The nonempty alternative there is stated without requiring two maximal 2-locals. After U one can add that hypothesis in both alternatives. The definitions checked are [LocalVocabulary](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Open/LocalVocabulary.lean#L12-L38) and [QuasithinDefs](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Assembly/QuasithinDefs.lean). The latter's even-characteristic premise only tests a 2-local containing an ambient Sylow group. **U uses the stronger hypothesis of the paper** in [v2 §6](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0/parts/06-induction.tex). In particular no deduction here establishes the full source theorem at the weaker premise. We use the arithmetic predicate \(C\) itself throughout, avoiding a transfer of the complete source catalogue or a source-only block production theorem.

## 2. Producing a minimal parabolic

Fix \(T\). Some maximal 2-local contains \(N_G(T)\), since \(T\ne1\) and there are only finitely many subgroups. Suppose that only one maximal 2-local \(M\) contains \(T\). Every 2-local containing \(T\) lies in it. Simplicity makes all these locals proper. Also \(N_G(O_2(M))=M\), since \(O_2(M)\) contains the nonidentity 2-group first normalized and the new normalizer contains \(M\).

Here are the objects we require from [B6, Theorem 1](../../B6/B6.md) and [Unique §1](../../B6/Unique.md). A nonidentity 2-group \(S\le M\) is confining if \(O_2(M)\cap C_G(S)\le S\) and all \(N_G(Y)\), \(S\le Y\le M\) with \(Y\) a 2-group, lie in \(M\). Say it is a witness if it also lies in a group \(H_*\nleq M\) with nontrivial self-centralizing 2-core. Here self-centralizing means that the centralizer is contained in the core. Every 2-overgroup of a confining subgroup lies in \(M\), since otherwise the normalizer of its intersection with \(M\) would escape \(M\) by normalizer growth.

To obtain a witness first choose \(g\notin M\) maximizing \(|M\cap M^g|_2\), and let \(P_*\) be Sylow in that intersection. Its order is strictly between 1 and \(|T|\) by absence of strong embedding, uniqueness of \(M\) and \(N_G(M)=M\). Both copies of the local have normalizer growth at \(P_*\). Thus \(D_*=N_G(P_*)\nleq M\) and \(N_M(P_*)/P_*\) is even. This last group is strongly embedded in \(D_*/P_*\) by maximality of the intersection. In particular \(O_2(D_*)=P_*\). The centralizer of \(P_*\) in \(G\) lies in \(P_*\) by \(\mathsf T(G)\). A Sylow subgroup of \(N_M(P_*)\) has order larger than \(|P_*|\), and all normalizers required for confinement therefore lie in \(M\) by maximality of the intersection. This gives the first witness.

Choose a witness of greatest order. Extend the normalizer of the 2-core of its \(H_*\) to a maximal 2-local \(H\). A Sylow subgroup of \(H\) containing that witness is still confining and is itself a witness by \(\mathsf T(G)\). After conjugating within \(M\), call it \(S\le T\). We have \(S=H\cap T<T\), since \(H\nleq M\). Any 2-local containing \(S\) but escaping \(M\) has 2-part \(|S|\). Choose \(J\) minimal by inclusion with \(S\le J\le H\) and \(J\nleq M\), and set
\[
   P=O_2(J),\qquad M_0=M\cap J,\qquad C=\operatorname{core}_J(M_0).
\]
We have \(1<O_2(H)\le P\le S\) and \(C_J(P)\le P\), by centralizing \(O_2(H)\). Moreover \(M_0\) is the unique maximal proper subgroup of \(J\) over \(S\). If \(1\ne A\triangleleft J\) and \(A\le S\) then
\[
           S\in\operatorname{Syl}_2(N_G(A)),\qquad N_T(A)=S .
                                                               \tag{U2}
\]
Indeed \(N_G(A)\) contains \(J\) so escapes \(M\), and its 2-part is bounded by the witness maximality. This proves both conclusions. Since \(N_T(S)>S\), no nontrivial characteristic subgroup of \(S\) is normal in \(J\). Sylow conjugacy inside \(C\) gives \(J=C N_J(S\cap C)\). The normalizer contains \(S\), so would be contained in \(M_0\) if proper. Thus \(P=S\cap C\) and \(C/P\) is odd.

The hypotheses supplied here are precisely those maintained in the earlier B6 notes. In particular \(J\) is a proper subgroup of \(G\), lies in a 2-local with all odd elementary ranks at most two, and has the maximality property (U2) in the ambient group. We make no assertion that every subgroup of a group of characteristic two has characteristic two.

## 3. Primitive quotient and residual action

Put
\[
   D=J/P,\quad R=C/P,\quad \overline D=J/C,\quad
   W=S/P,\quad X=\Omega_1 Z(P).
\]
Identify \(W\) with the Sylow 2-subgroup it gives in \(\overline D\). The kernel of the \(D\)-action on \(X\) lies in \(R\). In fact \(C_J(X)S=J\) would centralize the nontrivial \(\Omega_1 Z(S)\), which is contained in \(X\) by \(C_J(P)\le P\). This contradicts (U2). Otherwise \(C_J(X)\le M_0\) and hence lies in \(C\).

Some elementary abelian subgroup \(A\) of maximum order in \(S\) is not contained in \(P\). Otherwise the join of all such subgroups is also the corresponding join for \(P\), contradicting (U2). For every such \(A\) projecting nontrivially to \(E=AP/P\), comparing \((A\cap P)X\) with \(A\) gives
\[
              d_X(E)=\operatorname{codim}_{\mathbb F_2} C_X(E)
                       \ \le\ \log_2 |E|.                    \tag{U3}
\]
In particular \(W\) acts faithfully and has a nontrivial elementary subgroup satisfying (U3).

We need the following proved reductions. The [local audit](Local-review.md) specifies their exact order of use and the commutator convention clarification.

1. If a minimal normal subgroup of \(\overline D\) is abelian, [Solvable](../../B6/Solvable.md) gives the signed two-plane action. Its preliminary eliminations are the [normal \(A_4\) argument](../../B6/Unique.md) and [index-two argument](../../B6/Dihedral.md). [Production](../../B6/Production.md), using the [binary translate lemma](../../B6/Translate.md), supplies the commuting \(A_4\) pair in this case. [Double](../../B6/Double.md) eliminates it by applying \(\mathsf T(G)\) again in the smaller escaping centralizer. Thus no minimal normal subgroup is abelian.
2. By [Socle §§1–3](../../B6/Socle.md), \(\overline D\) has a unique minimal normal subgroup \(N=A_1\times\cdots\times A_m\), a direct product of isomorphic nonabelian simple groups permuted transitively by \(W\). We have \(\overline D=NW\), \(C_{\overline D}(N)=1\), \(m=1\) or 2, and \(D^\infty\) is a perfect central extension of \(N\) with center \(R\). For two factors all odd Sylow subgroups of \(A_1\) are cyclic and \(R=1\). The cyclic odd Sylow conclusion \(R=1\) also holds for one factor when its odd Sylows are cyclic.
3. The rank input here is [B6 Lemma 2](../../B6/B6.md). The elementary odd rank bound two on \(H\) passes to \(D\) because \(P\) is a 2-group, but only its **sectional** bound three is used on arbitrary quotients. For instance transitivity of \(W\) makes \(m\) a power of two. Taking an odd prime divisor of \(|A_1|\) shows \(m\le3\), and two copies of a noncyclic odd Sylow subgroup would give an elementary section of rank at least four. The proofs of the central-kernel and odd-rank tests address the possible nontrivial extension at odd primes.

## 4. Selecting a catalogue row

Because \(A_1\) is a subgroup of \(J/C\), taking its full preimage in \(J\) exhibits it as a simple section of a proper subgroup of \(G\). Apply \(K_C(G)\) to this section and transport its witness along the quotient isomorphism. Tag zero is impossible because \(A_1\) is nonabelian. In the two-factor case a single catalogue witness suffices by conjugacy. In particular the two choices of model or of field need never be made independently.

One common exclusion in these proofs is worth isolating. Let \(W_1\) be the induced group on \(A_1\) of the stabilizer in \(W\), and identify \(A_1\) with its group of inner automorphisms. Then \(W_1\cap A_1\) is Sylow in \(A_1\). No two proper \(W_1\)-invariant subgroups \(B_1,B_2\) containing that Sylow subgroup generate \(A_1\). Otherwise in the two-factor case choose any \(w\in W\) interchanging the factors and put \(F_i=B_i B_i^w\). The subgroup fixing both factors preserves each part, and \(w^2\) preserves \(B_i\), so \(F_i\) is \(W\)-invariant. In the one-factor case simply put \(F_i=B_i\). Then \(F_i W\) is proper in \(\overline D\) because its intersection with \(N\) is exactly \(F_i\). Together these two proper overgroups of \(W\) generate \(\overline D\), contradicting uniqueness of \(M_0/C\). This is (42) in [OddLinear](../../B6/OddLinear.md). It includes the case where the \(B_i\) are normalizers of characteristic subgroups of the Sylow subgroup, so no automorphism-group calculation is then needed.

The following table is the exhaustive case split. In its Lie rows the indices are zero-based and the dimensions and omissions are the ones in [v2 §23](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/releases/cfsg-v2.0.0/cfsg.tex#L4103-L4522). Here “linear” as a remaining candidate means the two-dimensional simple linear group in even characteristic. The [alternating and Lie audit](Lie-review.md) includes the numerical records and small fields. The [sporadic audit](Sporadic-review.md) lists all 26 positions individually or in disjoint sets.

| Tag and indices | Cases | Elimination or reduction |
|---|---|---|
| 1 | \(A_d,\ d\ge5\) | [Classical §2](../../B6/Classical.md). At five use \(\mathrm{SL}_2(4)\), at six [OddLinear](../../B6/OddLinear.md), at seven and eight invariant overgroups, from nine on the odd-rank sign test. |
| 2, row 0 | \(A_r\) | Rank one in odd characteristic by [OddLinear](../../B6/OddLinear.md), in even characteristic the remaining linear case. Higher ranks by [Classical §3](../../B6/Classical.md), [EvenThree](../../B6/EvenThree.md) and [OddThree](../../B6/OddThree.md). |
| 2, row 1 | \({}^2A_r\) | [Classical §3](../../B6/Classical.md) and the same dimension-three arguments, with [ThreeModules](../../B6/ThreeModules.md) for the binary rank bound. |
| 2, rows 2–5 | \(B,C,D,{}^2D\) | [Classical §§4–5](../../B6/Classical.md) on the specified subset and symplectic tables, with [EvenFour](../../B6/EvenFour.md) for \(B_2\) in even characteristic. |
| 2, rows 6–9, 11 | \(E_6,E_7,E_8,F_4,{}^2E_6\) | [Exceptional §§1–3](../../B6/Exceptional.md), using fixed letter products, independent signs and commuting rotations. |
| 2, rows 10, 12 | \(G_2,{}^3D_4\) | [Exceptional §4](../../B6/Exceptional.md) for odd characteristic. [RankTwo](../../B6/RankTwo.md) for even characteristic, with [Specialization](Specialization.md) for the simple output. |
| 2, rows 13–14 | \({}^2B_2,{}^2G_2\) | [Special](../../B6/Special.md), using [Vol. II model equations](../../Embedding/02-models.tex) and the separate prime-power calculation for Suzuki. |
| 2, rows 15–16 | \({}^2F_4\), Tits | [Octagon](../../B6/Octagon.md), [Specialization §3](Specialization.md). Unequal invariant overgroups, with a flag divisor calculation when \(q=2\). |
| 3, rows 0–25 | All presentations | [SporadicRank](../../B6/SporadicRank.md), [SmallActors](../../B6/SmallActors.md), [BinaryActors](../../B6/BinaryActors.md), [Held](../../B6/Held.md) and [J4](J4.md). The last row treated in this sequence is index 8, via the odd-index divisibility test. |

In particular the only factor type whose contradiction requires producing the nonsolvable blocks is \(A_i\cong \mathrm{SL}_2(2^n)\), \(n>1\). The cases giving this type through the alternating tag have the same simple factor and the same action constraints.

## 5. Discharging production and finishing U

Assume now \(A_1\cong\mathrm{SL}_2(q)\), \(q=2^n>2\). Its odd Sylow subgroups are cyclic, since the coprime torus orders \(q-1,q+1\) account for all odd prime powers in the group order. Thus \(R=1\), and \(D\) acts faithfully on \(X\). In particular the first displacement inequality (U3) has the faithfulness needed for the full binary module analysis. The automorphism descriptions in [Socle §4](../../B6/Socle.md) apply once this type has been selected.

Use the proofs of [LinearProduction](../../B6/LinearProduction.md) for one factor and [PairedProduction](../../B6/PairedProduction.md) for two. We state the actual output under these hypotheses. For each \(i\) take \(L_i\) to be the last derived subgroup in the preimage of \(A_i\) in \(J\). Then
\[
 \begin{gathered}
     J=(\prod_i L_i)S,\qquad [L_i,L_j]=1\quad(i\ne j),\\
     L_i=L_i',\quad Q_i=O_2(L_i),\quad L_i/Q_i\simeq\mathrm{SL}_2(q),\\
     U_i=[Q_i,L_i]\le\Omega_1 Z(Q_i),\qquad Z_i=C_{U_i}(L_i).
 \end{gathered}
\]
The action on \(U_i/Z_i\) is natural on \(\mathbb F_q^2\), or \(q=4\) and it is the even-weight binary subspace of the five-letter permutation module. The two factors, if present, are exchanged by a member of \(S\) and have the same type.

To see precisely why the proof of these facts covers both uses, the full translation images or the disjoint transpositions at four are found from the displacement bound on **all** largest elementary groups with nontrivial image. For two factors the image is the product of its projections, by the independent odd-torus and fixed-space comparisons in PairedProduction §§1–2. This gives the elementary groups supported on single coordinates. Put \(D_0\) equal to the join of the largest elementary groups of \(S\), \(Z_0=\Omega_1 Z(D_0)\) and \(B=C_S(Z_0)\). In the natural case the translate argument is applied on \(B\) to \(Z_0[X,L_i]\) for each \(i\), including the opposite translation group in the kernel when present. This is the full fixed-line hypothesis of [FieldTranslate](../../B6/FieldTranslate.md), and the projection hypothesis follows from the splitting just described. In the deleted case the [binary translate](../../B6/Translate.md) is applied on the triple of letters in the chosen coordinate. A characteristic subgroup of \(B\) normal in the group of either application would be normal in \(J\) because the relevant group and \(S\) generate \(J\). Thus (U2) supplies the nonexistence hypothesis. These arguments identify the elementary commutator module \([X,L_i]\) with \([Q_i,L_i]\), rather than only producing a composition factor of \(X\). In taking displacements \(f(g)=x^{-1}x^g\) into a central-action quotient use \(f(g)^{-1}\) for the homomorphism when the target is nonabelian, as detailed in [Local-review](Local-review.md).

These outputs discharge every property of the production assumption **used** by [Blocks §§1–4](../../B6/Blocks.md). That argument takes only perfectness, the join and commutation, and the stated module and quotient. The deleted cocycle calculation used earlier in production is an independent lemma on the permutation module in Blocks §1. There is no dependence of production on the block exclusion. In particular the following end of the proof uses no unproved classification of minimal parabolics.

Choose \(x\in N_T(S)-S\) with \(x^2\in S\), possible by normalizer growth. With \(U=\prod_i U_i,\ V=U^x\), one has \(C_J(U)=P\), \([U,V]\ne1\) and
\[
                    |VP/P|=|U:C_U(V)|.
\]
If the commutator vanished, the product \(UV\le P\) would be normalized by \(J\) and \(x\), contradicting (U2). In the natural case the image of \(V\) is the product of the full translation groups. In the deleted case it is the product of disjoint-transposition fours. In every paired or deleted case Blocks §§3–4 identifies the separate coordinates by the order of the images of the commutator maps in \(UV\). Adjustment by \(S\) lets \(x\) preserve each commutator coordinate. An escaping normalizer of a proper coordinate group now has a confining subgroup of order \(|S|\), hence a Sylow subgroup of precisely that order by witness maximality. Its 2-core forces a nontrivial action on the opposite simple quotient where the core intersection argument requires triviality. This gives the contradiction for those cases.

For the single natural case use [Natural](../../B6/Natural.md) with its two possible central extensions. Write \(R_0=UV\), \(B_0=U\cap V\). We have \(P=Q_1=U\), \(R_0=S\cap L_1\), \(Z(R_0)=B_0\), \([T:S]=2\) and \(T/R_0\) abelian. The only largest elementary groups of \(T\) are \(U,V\). The possible commutator forms in the two cases \(Z_1=1\) and \(|Z_1|=q\) are respectively \(bt\) and \((bt,b\sqrt t)\). [Fusion §§1–5](../../B6/Fusion.md) gives \(M=N_G(R_0)\), fusion closure of the involutions of \(R_0\) within \(T\), and an involution \(i\in T-R_0\). Its proof treats the exceptional graph of the additive map \(b\mapsto c b^{-2}\) at \(q=4\), and distinguishes the TI subgroup \(B_0\) of the first case from the TI subgroup \(Z_1\) of the second.

Now transfer \(G\to T/R_0\) is trivial since \(G\) is perfect. The odd number of fixed cosets of \(i\) all contribute nontrivial involutions by fusion closure. This contradicts triviality when \(T/R_0\) is cyclic. Otherwise \(Z_1=1\), \(n\) is even, and the quotient has three involutions. Cancellation of an odd number of nonzero contributions in a four requires each of these three to occur an odd number of times. But by [Fusion §6](../../B6/Fusion.md) the three corresponding cosets, when all occur, have involution counts \(q^2,q^{3/2},q^{3/2}\) and a single \(R_0\)-class each. Each fixed-coset contribution count is its involution count times \(|C_G(i)|/|T|\). The first count is therefore an even multiple \(\sqrt q\) of the second, impossible. This finishes Theorem U.

## 6. Arithmetic and scope

The subgroup and quotient arguments are on finite tables. Inductions on smaller subgroups can be made over the bounded list of masks or section pairs in increasing order of size. Subnormal and derived chains have at most \(|G|\) strict inclusions, respectively decreases. The precise index bounds of v2 §§3, 23–24 give primitive recursive bounds on every field and chart needed after the supplied answer. The finite module and orbit calculations use the bounds in the linked papers, including the uniform extension bound in [Specialization §4](Specialization.md). Presentation paths are **supplied** in the witness. Evaluation and traversal are bounded by their own coded lengths. No search for a complete presentation, no unbounded search for a field, and no induction on the truth of \(K_C\) enters the argument.

For source comparisons, computations and findings use [Local-review](Local-review.md), [Lie-review](Lie-review.md), [Sporadic-review](Sporadic-review.md) and [J4-review](J4-review.md). The result is a paper argument under the stated earlier arithmetic results and the recorded finite checks. The several-maximal-local alternatives, including both possibilities for faithful data, are **not** consequences of U. They remain separate recognition problems for B6.
