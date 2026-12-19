# B3.23 · Normalizing an odd Sylow subgroup in the semidihedral case

Use [the semidihedral centralizer](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B2/lowrank/centralizer.md) with $q=p^f\ge7$, $h=\delta q\equiv-1\bmod4$, $k=(q-\delta)/2$. Assume B1 and the halved semidihedral induction input in [sd-cover](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B2/lowrank/sd-cover.md). For an involution $i$ let
\[
 H_i=C_G(i),\qquad O_i=O_{2'}(H_i),\qquad
 \pi_i:H_i\to H_i/O_i=Y_i\rtimes\Gamma,\qquad
 L_i=\operatorname{SL}_2(q)\triangleleft Y_i.
\]
Here $|Y_i:L_i|=2$, $Z(Y_i)=\langle\pi_i(i)\rangle$, $Y_i/Z(Y_i)=\operatorname{PGL}_2(q)$ and $\Gamma$ is the odd field group. A subgroup of $H_i$ **covers** $L_i$ if its image contains $L_i$. Fix a four-group $E\ni i$.

**Theorem.** Suppose $r$ is a prime divisor of $|O_i|$ with $r\nmid |H_i/O_i|$, and $P$ is an $E$-invariant Sylow $r$-subgroup of $O_i$. If
\[
                             A=C_P(E)\triangleleft P ,
\tag{1}
\]
then $C_{H_i}(P)$ covers $L_i$. In particular (1) holds for abelian $P$. No restrictions on the other primes of $O_i$ are imposed in this assertion.

Thus [the normal component condition (C)](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B2/lowrank/sd-layer.md) follows if every prime of $O_i$ satisfies these hypotheses. In this case $C_{O_i}(E)=1$, since its order divides $k$ by [sd-layer §4](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B2/lowrank/sd-layer.md) and the primes of $O_i$ avoid the quotient. Thus $O_i=1$ by [sd-confine](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B2/lowrank/sd-confine.md) and [sd-inverted](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B2/lowrank/sd-inverted.md). The theorem also gives local coverage prime by prime when the other primes remain open.

Compare the prime-wise objectives of [ABGTheoremB/Setting](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/ABGTheoremB/Setting.lean). We use the [two module lemmas](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B3/DihedralModules.md) to handle a dihedral normalizer, followed by a maximality argument on odd Sylow subgroups.

## 1. Preliminary actions

The group $N_G(E)$ induces $S_3$ and $C_G(E)=E\times K$ with $K$ odd by [fusion](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B2/lowrank/fusion.md) and the centralizer of an outer involution in [sd-local §1](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B2/lowrank/sd-local.md). In detail $C_{Y_i}(\pi_i(E))$ is the four-group times a cyclic subgroup of order $k$. The centralizer lifts by conjugacy under the odd kernel, and a central Sylow four-group gives a normal odd complement by transfer. In $Y_i$ the normalizer of this four-group maps onto the entire projective torus normalizer of order $2(q-\delta)$. Its Sylow subgroup at two is dihedral of order eight. A determinant-one swap of the eigenlines has square $-I$ and conjugates the outer involution to its product with $-I$, as in [sd-local §1](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B2/lowrank/sd-local.md).

For a 2-group acting on an odd group, invariant Sylow $r$-subgroups exist by oddness of the Sylow count. They are conjugate by the fixed subgroup since the transporter is an invariant coset of odd size. Each invariant $r$-subgroup extends to one of them. Indeed if it is not Sylow then its normalizer modulo it has nontrivial $r$-part by the normalizer condition, and an invariant Sylow subgroup of that quotient enlarges it. These facts also show $C_P(E)$ is Sylow in $C_{O_i}(E)$, by extending a Sylow subgroup of the latter and conjugating. It is Sylow in $K$ by $r\nmid |H_i/O_i|$. Every Sylow $r$-subgroup of $K$ is contained in each $O_j$ for $j\in E^\#$. By the same transporter argument and conjugation by $N_G(E)$, condition (1) holds for every such choice at any $j$.

When $A=1$, the other involution $j$ of $E$ acts fixed-point-freely on $P$, hence by inversion. This follows by surjectivity of $u\mapsto u^{-1}u^j$ and implies that $P$ is abelian. When $A=P$, $j$ acts trivially. In either case the action of $j$ is central in $\operatorname{Aut}(P)$. By the Frattini argument $N_{H_i}(P)$ maps onto $H_i/O_i$. The image of its commutators with $j$ generates $L_i$ under conjugation. Indeed the projective outer involution acts nontrivially on the simple special projective group, and a normal subgroup covering that simple group in $L_i$ equals $L_i$ by perfectness. This gives the conclusion in both cases. Assume henceforth $1<A<P$.

## 2. The normalizer of the fixed subgroup

Put $M=N_G(A)$, a proper subgroup with nontrivial odd core $R$. Its normalizer of $E$ induces $S_3$ by adjusting each representative by a member of $K$ conjugating two Sylow $r$-subgroups. For $j\in E^\#$ the image $\pi_j(C_M(j))$ contains the full normalizer of $\pi_j(E)$ in $H_j/O_j$. First lift a permutation of $\pi_j(E)$ to the normalizer of $E$ using Sylow conjugacy in the preimage of $\pi_j(E)$. Then adjust by $C_{O_j}(E)$ to restore $A$, since $A$ is Sylow there. If $C_M(j)$ covered $L_j$, conjugacy in $M$ would give two covers and contradict [sd-cover (7)](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B2/lowrank/sd-cover.md).

We need the following elementary maximality observation. A subgroup $B\le\operatorname{PGL}_2(q)$ containing the normalizer of a torus of order $q-\delta$ either equals that normalizer or contains $\operatorname{PSL}_2(q)$.

For $\delta=1$ use the split coordinate pair $0,\infty$. If an image of this pair overlaps it in exactly one point, multiply on the two sides by swaps and a diagonal to obtain a nontrivial translation. As in [B3.21 §3](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B3/LinearPlane.md), this suffices. If all images are disjoint or equal and the pair moves, the orbit partitions the line because the torus is transitive outside the pair. The remaining pairs must be $\{a,-a\}$ by invariance under the full multipliers. A transformation $g(x)=(a x+b)/(c x+d)$ preserving that partition then satisfies $g(x)+g(-x)=0$ for all nonzero $x$ except at most two. Thus $bd-ac x^2=0$ at two distinct squares since $q\ge7$. Hence $bd=ac=0$, giving just a diagonal or a swap times a diagonal, contrary to movement of the coordinate pair.

For $\delta=-1$ the nonsplit torus acts regularly on the $q+1$ rational points. Write $se$ for the order of a rational point stabilizer in $B$, with $s$ its translation order and $e$ its multiplier order. There are $(q+1)(s-1)$ nonidentity unipotents, fixing one point each. Every other nonidentity element fixes two points over the quadratic extension. The two nonsplit eigenlines belong to one $B$-orbit with stabilizer order $q+1$, since a rational matrix fixing one also fixes the other. Subtracting the contributions of this orbit and the rational points from the total fixed point count leaves
\[
              2(|B|-1)-(q+1)(s-1)-(q+1)(se-1)-qse
                   =s(e-q-1)+2q .
\]
For $s>1$, $e\le s-1$ by the free scalar action on the nonzero translations. Nonnegativity implies $(s-2)(q-s)\le0$, hence $s=q$ and we have full translations at every point. For $s=1$ the remainder is $q+e-1>0$, so another orbit with nontrivial stabilizer contributes at least $|B|/2=(q+1)e/2$. Thus $e\le2$, giving precisely the normalizer by order.

Apply the observation to the projective image of $\pi_j(C_M(j))\cap Y_j$. The second alternative is excluded since $j\in M$ supplies the central involution as well. Thus $C_M(j)$ has Sylow 2-subgroups dihedral of order eight by §1 and oddness of the field group and kernel. A Sylow 2-subgroup of $M$ containing $E$ has its central involution in $E$ by the 2-rank bound. Consequently $M$ itself has dihedral Sylow 2-subgroups of order eight.

## 3. When $P$ survives modulo the odd core

We have $P\le M$ by (1). Suppose $P\not\le R$ and put bars on images in $M/R$. The group $\bar P$ is inverted by $j\in E^\#\setminus\{i\}$ since $P/A$ has no fixed points under $j$, by lifting fixed cosets, and $A\le R$. In particular $\bar P$ is abelian and lies in the derived group.

Use the structure argument of [B3.13 §1](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B3/DihedralStructure.md), now with the completed [dihedral theorem](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B3/DihedralRecognition.md). In the solvable case $M/R$ is a 2-group or $S_4$ by its Sylow order. In $S_4$ the involution centralizers have order four or eight. These cases cannot accommodate $\bar P$ centralizing $\bar i$. In the nonsolvable case there is a normal simple subgroup
\[
                  D\simeq \operatorname{PSL}_2(t)\quad\text{or}\quad A_7
\]
with abelian outer quotient. Therefore $\bar P\le D$ and also $\bar E\le D$ since the three conjugate involutions must have equal image in the abelian quotient. In the linear case the odd subgroups of $C_D(\bar i)$ are cyclic of order dividing $t-1$ or $t+1$ by the torus calculation. The fields 5, 7 and 9 have involution centralizers of orders 4, 8 and 8 and are excluded. In the alternating case the centralizer has order 24, so $\bar P$ has order three.

In particular $R/A$ has no $r$-factor. To prove this, take a chief series inside the soluble normal section $R/A$. On any elementary abelian $r$-factor the four-group $E$ has trivial fixed space, since fixed cosets lift over odd kernels and $A$ contains the full $r$-part of $C_R(E)\le K$. This contradicts Lemma 1 of [B3.22](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B3/DihedralModules.md) applied to the preimage of $D$ in $M$. Its characteristic restriction holds because $r$ divides $t-1$ or $t+1$ in the linear case, and $r=3$ in the alternating case. Hence $P\cap R=A$ and $P/A$ is cyclic.

Set $V=P/\Phi(P)$ with its natural additive structure over $\mathbf F_r$. Since $P/A$ is cyclic and $j$ centralizes $A$, the negative dimension of $j$ on $V$ is at most one. Let $J=N_{H_i}(P)\cap\pi_i^{-1}(Y_i)$. By Frattini, $J$ covers $Y_i$. Let $B$ be the kernel on $V$. Its image in $\operatorname{PGL}_2(q)$ is normal. If nontrivial it contains $\operatorname{PSL}_2(q)$, hence $\pi_i(B)$ contains $L_i$ since $i\in B$. The automorphisms of $P$ trivial on $V$ form an $r$-group. Indeed they act freely on the ordered lifts of a fixed basis of $V$, since the lifts generate by the Frattini property, and the number of lifts is a power of $r$. Thus $B=P C_B(P)$ since $P\le B$ is Sylow in $J$. This gives the required coverage by $C_{H_i}(P)$.

If the image of $B$ in the projective group is trivial, $J/B$ maps onto $\operatorname{PGL}_2(q)$ with odd kernel, since $i\in B$. Its order is prime to $r$ since $P\le B$. The involution $j$ lies over the outer involution class by [sd-local §1](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B2/lowrank/sd-local.md). Lemma 2 of [B3.22](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B3/DihedralModules.md) contradicts the bound of one for its negative dimension.

## 4. When $P$ lies in the odd core

It remains to exclude $P\le R$. In this case for every $j\in E^\#$ **every** $E$-invariant Sylow $r$-subgroup of $O_j$ containing $A$ lies in $R$. Indeed transport the chosen $P$ by the lifts in $N_M(E)$. Two choices at $j$ are conjugate by $C_{O_j}(E)$ by §1, and a conjugator between them normalizes their common fixed group $A$, so belongs to $M$.

Maximize $|U|$ among the $E$-invariant $r$-subgroups of $R$ which contain $P$ and for which $N_{H_i}(U)$ covers $L_i$. The choice $U=P$ works by Frattini. Choose an $E$-invariant Sylow $r$-subgroup $Q$ of $R$ containing $U$. If $U=Q$, each member of $N_M(E)$ can be adjusted by $C_R(E)$ to normalize $Q$, by the invariant Sylow transporter in §1. The normalizer of $U$ thus covers two layers while having nontrivial odd core, a contradiction.

Otherwise $W=N_Q(U)>U$ by the normalizer condition. Put $N=N_G(U)$ and $B=O_{2'}(N)$. The involution $i$ is isolated in $N$. Indeed any other commuting conjugate in $N$ gives another cover by conjugacy, whereas $U$ is nontrivial and normal there. Thus [B3.4](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B3/ZStar.md) gives
\[
              N=B C_N(i),\qquad C_B(i)\le O_i.
\]
For the second assertion the image of $C_N(i)$ contains $Y_i$ since it covers $L_i$ and contains $j\in E^\#\setminus\{i\}$. The odd normal subgroup coming from $B$ is trivial there by the trivial odd core of that projective semilinear overgroup, as in [sd-cover §1](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B2/lowrank/sd-cover.md).

We have $W\le B$. Indeed $i$ acts trivially on its image modulo $B$, so $W=(W\cap B)C_W(i)$ by lifting fixed cosets. But $C_W(i)=P$ since $P$ is Sylow in $H_i$, and $P\le U\le B$. Choose an $E$-stable Sylow $r$-subgroup $V$ of $B$ containing $W$. Its normalizer in $H_i$ covers $L_i$. For each $g\in C_N(i)$ the $i$-stable Sylow subgroups $V,V^g$ of $B$ are conjugate by $C_B(i)\le O_i$, giving the needed correction without changing the image modulo $O_i$.

For each $j\in E^\#$ the $E$-invariant group $C_V(j)$ lies in $O_j$ by $r\nmid |H_j/O_j|$ and contains $A$. Extend it to an $E$-invariant Sylow $r$-subgroup of $O_j$. By the first paragraph of this section it lies in $R$. These three fixed subgroups generate $V$. One can lift along the derived series of the odd group and use the four sign spaces on each abelian factor, lifting fixed cosets as before. Thus $V\le R$. This contradicts maximality since $|V|\ge|W|>|U|$. The theorem follows.

## 5. Combining the primes

If the conclusion $C_{H_i}(P)$ covers $L_i$ holds for each prime dividing $|O_i|$, let $D$ be the perfect residual of $H_i$. For any $H_i$-chief factor inside $O_i$, elementary abelian at $r$ by B1, a Sylow $r$-subgroup of $O_i$ meets the upper term in a subgroup mapping onto the factor. Thus $C_{H_i}(P)$ acts trivially on this factor. The image of $D$ on it lies in the image of the solvable group $O_i$, since $\pi_i(D)=L_i$. Hence $D$ acts trivially on every such factor.

The group of automorphisms trivial on the factors of this series is solvable. Induct on the series length, first acting on the penultimate term. In the kernel the change $g\mapsto g^{-1}g^\alpha$ takes values in that term and composition is pointwise multiplication up to the convention for composing actions. This embeds the kernel or its opposite in a direct product of solvable groups. Therefore $D$ centralizes $O_i$, proving (C).

The open prime-wise cases here include primes of the quotient and primes where the fixed subgroup in (1) is not normal. All choices of maximal subgroups and series are bounded by masks in the input table, including the searches for normalized Sylow subgroups. The additional module bounds are detailed in B3.22. This is a paper argument in the arithmetic framework of v2.
