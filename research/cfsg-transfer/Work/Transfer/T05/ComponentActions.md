# Component actions after the central quotient

A uniform choice $m=5$ suffices at [AS81QbarMain 266–284](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/ComponentClassification/AS81QbarMain.lean#L266-L284). The same product argument gives the singular-element exclusion at [RankTwoAltFiveQbar 89–101](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/ComponentClassification/RankTwoAltFiveQbar.lean#L89-L101). Both are specializations of the [strong-closure proposition and its action paragraph](section.tex), with the output of [VI.1.3](../../../Abelian/01-reduction.tex#L103-L115) sufficient for the abelian Sylow case.

## The action on the whole product

Write $C=C_G(z)$, $Z_0=\langle z\rangle$ of order two, $Z_0\le Q\le T\in\operatorname{Syl}_2(C)$. In both applications $Q'\le Z_0$ and $Q$ is strongly closed in $T$ relative to $C$. Thus $Q/Z_0$ is abelian and strongly closed in $T/Z_0$ since the latter has full inverse image $T$. Take $M=\langle(Q/Z_0)^{C/Z_0}\rangle$, $Y=M/O(M)$, $A$ the image of $Q$ under $\iota:Q\to Y$, and $R$ the image of $(T/Z_0)\cap M$. Then $\ker\iota=Z_0$ by oddness. In particular $|A|=|Q|/2$.

By [N1a](../../T05/02-closure.tex#L13-L32) and [N2](../../T05/02-closure.tex#L357-L381), $D=Z(Y)=O_2(Y)\le A$ and
\[
   Y/D\simeq\prod_{i=1}^r L_i,\qquad
   A/D=\prod_{i=1}^r W_i,\quad
   L_i=J_i/Z(J_i),\quad
   W_i=\Omega_1(R_i),\quad R_i=(R\cap J_i)/Z(J_i).
\]
Indeed use the actual components $J_i$ of $Y$ as indices. The intersection $A\cap J_i$ contains $Z(J_i)$ and maps onto $W_i$ by [S](../../T05/01-statements.tex#L26-L49) on the nonabelian simple $L_i$. It is the full inverse image of $W_i$ in $J_i$, also for a cover over $\mathrm{Sz}(8)$. This gives both directions of [InducesOmega1](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Goldschmidt/Basic.lean#L34-L38) and representatives in $A\cap J_i$ inducing the same conjugation on $J_i$ as the prescribed member of $A$. They centralize every other component. Multiplying these representatives realizes **every tuple**, even for isomorphic factors sharing center. The common kernel on $A$ is exactly $D$ since $Y=D\prod_i J_i$. This proves the [product assertion](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/ComponentClassification/AS81QbarComp.lean#L300-L348) without any choice of compatible model labels or invariant complements.

## The uniform derived term

Each $W_i$ is elementary of order at least four. On $W_i^\#$ the inner normalizer acts transitively, and automorphisms of $L_i$ preserving $W_i$ induce a metabelian group.

* If $R_i$ is abelian, $W_i=R_i$. On a four the automorphism group is $S_3$ and transfer excludes a trivial odd automizer. On a binary projective line the inner normalizer induces the full multiplicative group. In the remaining case VI.1.3 gives the order-21 action on the eight, with characteristic cyclic subgroup of order seven.
* Otherwise $W_i=Z(R_i)$ in a Suzuki or unitary root group. The Sylow subgroup containing $W_i$ is unique since different root groups intersect trivially by the regular action off their points. Its [torus](../../T05/02-closure.tex#L193-L215) gives the full cyclic scalar image.
* In each cyclic case the induced automorphisms normalize a regular cyclic group on $W_i^\#$, whose permutation centralizer is itself. The quotient embeds in its abelian automorphism group. This proves the required [individual action bound](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/ComponentClassification/AS81QbarType.lean#L262-L278) for the retained marks. No recognition from a Ree order is needed.

For [AS81GoldschmidtQO 11–20](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/ComponentClassification/AS81GoldschmidtQO.lean#L11-L20) we have $4^r\le |A|\le256$. The given $N\le C\cap N_G(Q)$ acts on $Y$ preserving $A$, possibly moving $R$. Its third derived group fixes every component since $S_4^{(3)}=1$. It therefore preserves $W_i=(A\cap J_i)/Z(J_i)$ on each one. The preceding bound implies $N^{(5)}$ fixes $A/D$ pointwise. If $r>0$, the subgroup $B=\iota^{-1}(D)$ is proper in $Q$, contains $Z_0$ and is $N$-invariant. For every $k\in N^{(5)}$, $x\in Q$ we get $k^{-1}xkx^{-1}\in B$, contradicting the hypothesis at five.

## Five singular elements

For [RankTwoAltFiveQbar 232–277](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/ComponentClassification/RankTwoAltFiveQbar.lean#L232-L277), $O(C)=1$ gives $O(M)=1$. Indeed $O(M)$ is characteristic in $M\triangleleft C/Z_0$. Its inverse image in $C$ has central Sylow subgroup $Z_0$, so its characteristic odd complement is normal in $C$. Thus $A=Q/Z_0$ inside $M$, of order 16. The ten involutions of $Q$ outside $Z_0$ give five nonidentity singular images. Conjugation in $N_Y(A)$ preserves singularity since its lifts normalize $Q$ and the two lifts of a point have the same square.

For each $i$ lift $N_{L_i}(W_i)$ in $J_i$. These lifts normalize $A$ by the full inverse image property and fix all other coordinates. For $r=2$ we have $D=1$ and both $W_i$ of order four. Independent transitivity gives orbit sizes $3,3,9$ on nonidentity elements, incompatible with five singular ones. For $r=1$ put $w=|W_1|$. The nonzero fibers have equal singular counts, so $5=s+(w-1)b$ with $0\le s\le16/w-1$ counting nonidentity singular elements of $D$. Only $w=4,s=2$ works. Then $D$ is invariant under the given $T$ and its preimage has order eight with four involutions outside $Z_0$, excluded by [the marked orbit condition](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/ComponentClassification/RankTwoAltFiveQbar.lean#L421-L457). Thus $r=0$ in both applications.
