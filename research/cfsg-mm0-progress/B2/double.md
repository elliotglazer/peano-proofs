# Double transitivity from odd-order solvability

**Theorem D.** Let $G$ be a finite group with a strongly embedded subgroup $M$ and a four-group. Assume solvability of all odd-order sections of $G$, which follows from B1 by [the fixed-section argument](../B4/OddSpan.md). For an even simple input with $K_C$ it also follows by [catalogue parity](../B4/CatalogueParity.md). The assumption passes to every subgroup and quotient used below by taking preimages of nested sections. Using [the rank-one exclusion](../B3/RankOne.md), $G$ is doubly transitive on the left cosets of $M$.

This gives the conclusion of [Theorem4a.lean](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/ThirdParty/QiuzhenCFSG/BenderSuzuki/SE/Theorem4a.lean#L197-L211) without using recognition of smaller Bender groups. The argument draws on the fixed-point method of [Peterfalvi, Chapter I](https://www.numdam.org/item/AST_1986__142-143__141_0.pdf#page=14). We give the details of the finite proof, including the rank-one and odd-order inputs. The action may have a kernel.

Use $\Omega=G/M$ with left action, $G_a$ for a point stabilizer, $D_{ab}=G_a\cap G_b$ for distinct points and $I_a$ for the set of involutions fixing $a$. Every involution has a unique fixed point. By [the basic coset calculations](reduction.md), $k=|I_a|$ is independent of $a$, odd and at least three. For every pair of points there is an involution $t$ interchanging them. Put
$$
J(Y,t)=\{y\in Y:y^t=y^{-1}\},\qquad y^t=t^{-1}yt.
$$
For odd $Y$ normalized by $t$, $|J(Y,t)|=[Y:C_Y(t)]$ by the map $y\mapsto y^{-1}y^t$. In particular $J(D_{ab},t)$ conjugates any chosen involution of $I_a$ to each member of $I_a$ exactly once. Thus $D_{ab}$ acts transitively on $I_a$. Write $\mathrm{Fix}(U)$ for the points fixed by every element of $U$, and $m_p$ for the $p$-part of $m$.

## 1. Two preliminary facts

**Triple products in rank one.** In any finite group $Y$ with involutions and no four-group, every product of three involutions has even order. Indeed any two involutions have product of odd order. Otherwise the middle power of their product is an involution commuting with both and would have to equal both, a contradiction. They are therefore all conjugate in $L=\langle I(Y)\rangle$ by the odd-order dihedral calculation. Every proper normal subgroup of $L$ is odd, so $L/O_{2'}(L)$ is simple. This quotient has even order and no four-group, since a Sylow 2-subgroup maps isomorphically to one in the quotient. The rank-one exclusion for **simple** groups in [B3](../B3/RankOne.md) makes the quotient cyclic of order two. Each involution has nontrivial image. Their triple product therefore has even order. This avoids any assertion about a central involution in the full quotient of $Y$.

**Invariant Sylows.** If an involution $u$ acts on an odd group $Y$, an invariant Sylow $p$-subgroup exists since their number is odd. Every invariant $p$-subgroup extends to one. Indeed a maximal invariant $p$-subgroup $P$ lies in an invariant Sylow subgroup of $N_Y(P)$ by the odd count and normality. If $P$ is not Sylow in $Y$, the normalizer condition gives a strictly larger $p$-subgroup there. Two invariant Sylows are conjugate by $C_Y(u)$. First conjugate one onto the other by $y\in Y$. Then $u^y$ and $u$ are involutions in the normalizer of the second Sylow in $Y\langle u\rangle$. Sylow conjugacy there makes them equal after a further conjugation by an element of $Y$ normalizing the second Sylow, since the normalizer is the product of its odd part and $\langle u\rangle$. This proves the claim. In particular if $P$ is an invariant Sylow then
$$
|C_P(u)|=|C_Y(u)|_p,
$$
by extending a Sylow of the fixed group first.

Fix an odd prime $p$. For $D=D_{ab}$ call the pair *regular at $a$ for $p$* if a Sylow $p$-subgroup of $D$ is normalized by an involution in $I_a$. Conjugacy in $D$ shows that each involution in $I_a$ then normalizes some such Sylow and each such Sylow is normalized by one of these involutions. Interchanging $a,b$ gives regularity at $b$ too.

For $u\in I_a$, suppose $P\le D$ is a $p$-subgroup normalized by $u$ and
$$
[P:C_P(u)]\ge k_p .
$$
Then $P$ extends to a $u$-invariant Sylow of $D$. Indeed extend it first to a $u$-invariant Sylow $R$ of $D\cap D^u$. Its fixed group has order $|C_D(u)|_p$ by the preceding fact. The orbit-index bound
$$
|D|_p=k_p|C_D(u)|_p\le [P:C_P(u)] |C_R(u)|\le |R|\le |D|_p
$$
uses $[D:C_D(u)]=k$ and inclusion of the conjugation orbits of $u$. Thus equality holds throughout. Conversely any $u$-invariant Sylow of $D$ has this index $k_p$, by the same fixed-subgroup calculation on $D\cap D^u$.

## 2. Maximal $p$-subgroups fixing three points

Here and below *fixing three* means fixing at least three distinct points. Let $P$ be maximal by inclusion among such $p$-subgroups of $G$. Put $T=\mathrm{Fix}(P)$ and $N=N_G(P)$.

If a $p$-subgroup of a group acting on a set fixes precisely two points, then any Sylow $p$-subgroup containing it fixes exactly the same pair. Take its normalizer inside the Sylow and repeat. The normalizer preserves the pair and cannot interchange the two points since $p$ is odd. Each step preserves the fixed set and the steps increase strictly until reaching the Sylow.

For $a,b\in T$ distinct, if $P$ is Sylow in $D_{ab}$ then some involution interchanging $a,b$ normalizes $P$. Indeed such an involution normalizes $D_{ab}$, hence some Sylow in it by oddness, and one may adjust by conjugacy in $D_{ab}$. Otherwise $N\cap D_{ab}$ has a $p$-subgroup strictly larger than $P$ by the normalizer condition. That subgroup fixes just $a,b$ by maximality. If $a,b$ are in the same $N$-orbit they can again be interchanged by an involution in $N$. To see this, extend the larger $p$-subgroup to a Sylow of $N$ fixing just $a,b$. Move $a$ to $b$ in $N$, then adjust the transported Sylow by conjugacy in $N\cap G_b$ to the original Sylow. The resulting element interchanges $a,b$. Its cyclic subgroup contains an involution, which cannot fix both points, so also interchanges them.

There is an $N$-orbit in $T$ of length at least three. If all have size at most two, choose $a,b$ in different orbits. Then $P$ cannot be Sylow in $D_{ab}$. The larger $p$-subgroup above moves a third point of $T$ in an orbit of size at least $p$, impossible.

**Some involution of $N$ fixes a point in $T$.** For rank one in $N$, choose three points of the orbit just proved to exist. Compose three interchanging involutions to send the first to the second, the second to the third and the third back to the first. The product fixes the first and has even order by §1. Take an involution in its cyclic group. For rank at least two in $N$, choose any involution of $N$ and its fixed point $c$. If $N\le G_c$, we are done. Otherwise $N\cap G_c$ is strongly embedded in $N$ and contains a four-group. This four-group acts on $P\triangleleft N$, and the fixed subgroups of its three involutions lie in $G_c$. The four-group generation proof in [the reduction, §3](reduction.md) gives $P\le G_c$.

**Propagation.** Suppose in addition that $P$ contains a Sylow $Q$ of some $D_{ab}$, where $a,b$ need not belong to $T$. We claim that for every distinct $c,d\in T$, $P$ is Sylow in $D_{cd}$ and that pair is regular for $p$. Choose $t$ interchanging $a,b$ and normalizing $Q$. Then
$$
|J(Q,t)|=[Q:C_Q(t)]=k_p
$$
by §1 applied in $D_{ab}$ with $t$ acting on it and $|J(D_{ab},t)|=k$.

First take $c\in T$ with an involution $u\in I_c\cap N$ as proved above, and any $d\ne c$ in $T$. If $t$ fixes $c$, the subgroup $Q\le D_{cd}$ already has the required index under $t$, so it extends to a $t$-invariant Sylow $R$ of $D_{cd}$. This Sylow fixes $c,d,td$. In particular $|P|\le |R|$, but $R$ need not contain $P$. To handle this point use regularity just obtained. The given $u$ normalizes $P$, and it normalizes a Sylow of $D_{cd}$ by regularity. Thus $D_{cd}\cap D_{cd}^u$ contains a full Sylow and $P$. Extend $P$ to an invariant Sylow there. It fixes $c,d,ud$, so maximality of $P$ gives equality.

If $t$ moves $c$, then $J(Q,t)\subseteq J(D_{c,tc},t)$ because its elements fix $c$ and are inverted by $t$. The sharp transitivity on $I_c$ gives $[P:C_P(u)]\ge k_p$. The extension criterion of §1 now extends $P$ directly to a $u$-invariant Sylow of $D_{cd}$, again equal to $P$ since it fixes three points. Thus in either case $P$ is Sylow for every pair starting at $c$. There is consequently an involution in $N$ interchanging $c$ and each other point of $T$. Transitivity of $N$ gives the claim for all pairs.

## 3. Consequences of a failure of double transitivity

Assume the action is not doubly transitive. For **every** odd prime $p$, no $p$-subgroup has exactly two fixed points. Otherwise $|\Omega|\equiv2\pmod p$, so every Sylow $p$-subgroup of $G$ fixes at least two points. By §2 and conjugacy they all fix exactly two. If some pair stabilizer has a Sylow fixing three, extend it to a maximal $P$ fixing three. A Sylow of $G$ containing $P$ fixes two points of $T$. Propagation says $P$ is already Sylow in their pair stabilizer, a contradiction. Hence the Sylows of every pair stabilizer fix exactly their pair. They are therefore Sylows of $G$ by the normalizer observation. Conjugacy in $G_a$ of Sylows fixing $a,b$ and $a,c$ then gives an element of $G_a$ moving $b$ to $c$. This is double transitivity, contrary to assumption.

For each $Q$ Sylow in $D_{ab}$ we can therefore choose a maximal $P$ fixing three with $Q\le P\le G_a$, and an involution of $G_a$ normalizing $P$. First choose $R$ maximal in $G_a$ subject to containing $Q$ and fixing three, then extend to a maximal $P$ in $G$. If $P$ does not fix $a$, choose $c\in \mathrm{Fix}(P)$. A Sylow of $D_{ac}$ containing $R$ fixes at least three points by the last paragraph, hence equals $R$. There is then an involution interchanging $a,c$ and normalizing $R$. It transports $P$ inside $G_a$ while keeping $R$, forcing $|P|=|R|$ by maximality there. Thus $P=R$ after all. The desired involution follows from propagation.

We may assume that double transitivity holds in every proper subgroup containing a four-group with a strongly embedded subgroup, for its own coset action. The induction justifying this assumption appears in §6.

For each $D=D_{ab}$ there is an odd prime $l$ for which the pair is not regular. Otherwise for a fixed $u\in I_a$ we could choose one $u$-invariant Sylow of $D$ for each prime dividing $|D|$. They generate $D$ by divisibility of orders. Hence $u$ normalizes $D$ and the group $D\langle u\rangle$ contains all of $I_a$ by transitivity. But it has 2-part two, whereas $I_a$ contains the three nonidentity elements of a four-group. This is impossible.

**Exclusion of a normal subgroup of the pair stabilizer.** There is no nontrivial $A\triangleleft D_{ab}$ invariant under both an involution $t$ interchanging $a,b$ and an involution $u\in I_a$. For the moment assume $N=N_G(A)$ is proper. Then $D_{ab},t,u$ lie in $N$, so all of $I_a$ lies in $N$. The group $N$ has a four-group, and $G_a\cap N$ is strongly embedded in $N$. Hence $N$ acts doubly transitively on $\Delta=N a$ by the inductive assumption. This set contains $a,b$, and the pair stabilizer in $N$ is $D_{ab}$.

Take the prime $l$ of nonregularity and $Q$ Sylow for $l$ in $D_{ab}$. If $Q$ fixed three points of $\Delta$, it would be maximal in $N$ fixing three there, since all pair stabilizers in that action have the same order. Propagation for $N$ would imply regularity. Thus $Q$ fixes just $a,b$ in $\Delta$ and is Sylow in $N$. In the full action choose $P$ with $Q\le P\le G_a$ as in the second paragraph. An involution in $I_a$ normalizes $P$ and lies in $N$, so normalizes $P\cap N=Q$, contrary to nonregularity.

If $N=G$, then $A$ is an odd nontrivial normal subgroup of $G$ contained in $M$ up to conjugacy, and hence in every point stabilizer. Passing to $G/A$ leaves the permutation action unchanged and preserves both strong embedding and the four-group. The smaller-order induction gives double transitivity. This proves the exclusion in both cases.

## 4. A pair-stabilizer test

Assume $D=D_{ab}$ is regular for $p$ and $u\in I_a$. Let $E=D\cap D^u$. Then
$$
O_{p'}(E)\le O_{p'}(D).
$$
Indeed a $u$-invariant Sylow $P$ of $D$ lies in $E$ and normalizes the left side. An arbitrary $p'$-subgroup $Y$ of the odd solvable group $D$ normalized by such a Sylow lies in $O_{p'}(D)$. To prove this, pass to the quotient by the $p'$-core. The image of $Y$ is normalized by the normal $p$-core there. Since both are subgroups of the quotient and the latter is normal, their commutator lies in their trivial intersection. The $p$-core is self-centralizing, being the full Fitting subgroup of this solvable quotient by [B4, Normalizer §2](../B4/Normalizer.md). This kills the image of $Y$.

In the present counterexample, the inclusion must be **strict**. If equality holds with nontrivial $O_{p'}(D)$, that subgroup is normalized by $u$, since $u$ normalizes $E$. It is also invariant under any involution interchanging $a,b$, since it is characteristic in $D$. This contradicts §3. If equality holds with trivial $O_{p'}(D)$, then $P$ is nontrivial since $|D|\ge k>1$. By [the odd normalizer lemma](odd-normalizer.md), $J_0(P)$ is normal in $D$. Its definition using $P$ is characteristic, and Sylow conjugacy and normality show that every Sylow of $D$ yields this same subgroup. Hence $J_0(P)$ is invariant under an involution interchanging $a,b$ and also under $u$. It contains $Z(P)\ne1$, again contradicting §3.

## 5. Finding the opposite inequality

Choose an odd prime $p$ dividing $k$. Take a maximal $P$ fixing three and containing a Sylow $p$-subgroup of some pair stabilizer. Such a $P$ exists by §3. Choose $a\in\mathrm{Fix}(P)$ and $u\in I_a$ normalizing $P$. By propagation, $P$ is Sylow in the stabilizer of $a$ and any other point of $\mathrm{Fix}(P)$. In particular
$$
K=J(P,u),\qquad |K|=k_p>1 .
$$
We now construct a subgroup $F$ containing $u$ and an involution moving $a$, so that for **every** such moving involution $s\in F$, with $b$ its unique fixed point, we have
$$
K\subseteq G_b,\qquad
O_{p'}(D_{a,sa})\le O_{p'}(G_b\cap D_{a,sa}). \tag{1}
$$

First we prove a device for the second containment. Suppose $s\in I_b$ moves $a$, $K$ is contained in $G_a$ and $G_b$, is inverted elementwise by $s$, and
$$
C_G(K)\cap D_{a,sa}\le G_b .
$$
Then $R=\langle K\rangle$ lies in $D_{a,sa}$, and $R\langle s\rangle\le G_b$ acts on $Y=O_{p'}(D_{a,sa})$. We claim $Y$ is generated by $C_Y(R)$ and $C_Y(v)$ for the involutions $v$ of $R\langle s\rangle$. Let $Z$ be the subgroup generated by these fixed subgroups. It is invariant under $R\langle s\rangle$. By induction up the derived series of the odd solvable $Y$ the same assertion on $Y'$ puts $Y'\le Z$. Thus $Z$ is normal in $Y$. Each involution $v$ has no nontrivial fixed coset in $Y/Z$, since an invariant coset has odd size and contains a fixed representative. Hence each $v$ inverts the entire quotient by the bijection $x\mapsto x^{-1}x^v$ on this quotient. Every element of $K$ is a product of two of these involutions, so $R$ acts trivially on the quotient. Each coset has size prime to $p$ and therefore contains a representative fixed by the $p$-group $R$. This proves $Y=Z$, with the trivial subgroup as the base of the derived-series argument. The first kind of generator lies in $G_b$ by the displayed containment. The others lie there by strong embedding since the involutions belong to $G_b$. Hence $Y\le G_b$, and normality in $D_{a,sa}$ proves (1).

**Case 1.** Suppose $C=C_G(K)$ is not contained in $G_a$. Then $F_1=C\langle u\rangle$ is a group with $F_1\cap G_a$ strongly embedded. The element $u$ does not centralize $K$ because $K$ contains a nontrivial odd-order element inverted by $u$. Thus $u\notin C$, and $C$ is odd by involution conjugacy in $F_1$ and normality of $C$. Choose $F$ minimal among subgroups of $F_1$ strictly containing $F_1\cap G_a$. Its point stabilizer $F\cap G_a$ is maximal, so $F$ acts primitively on its orbit of $a$. Indeed any invariant block containing $a$ gives an intermediate subgroup by taking its set stabilizer, which acts transitively on the block.

The action is solvable since $C$ is solvable by the odd-order hypothesis. In its faithful permutation image take a minimal nontrivial normal subgroup $V$. It is elementary abelian by solvability, by taking its derived subgroup and the subgroup killed by a prime. Its orbits are blocks, so it is transitive, and its action is regular by commutativity and faithfulness. The degree is odd by strong embedding, so $V$ is a vector space of odd characteristic. Identify its points using $a$ as zero. The permutation image acts by affine maps, since it normalizes the regular translations.

There is an involution $s\in F$ moving $a$ by strong embedding. Every such involution has a unique fixed point $b$ in this orbit, by the odd size and the uniqueness in $\Omega$. Its linear part acts by $-1$, since the $+1$ eigenspace would give additional fixed points, and the two eigenspaces sum to the whole space by division by two. Hence $b$ is the midpoint of $a$ and $sa$. Every element of $F$ fixing $a,sa$ fixes $b$. Since $C\cap G_a\le F$, the required centralizer containment follows. Also $s$ is conjugate to $u$ by an element of $C$ because all involutions are conjugate in $F_1=C\langle u\rangle$. Thus $s$ inverts $K$ and $K\subseteq G_b$, the latter by transporting $K\subseteq G_a$. Apply the device above.

**Case 2.** Suppose $C_G(K)\le G_a$. Take $F=N_G(P)$. It contains an involution moving $a$ by the pair interchange in §2 and propagation. Its intersection with $G_a$ is strongly embedded. Every involution $s\in F$ moving $a$ is conjugate to $u$ in $F$. Thus $P\le G_b$ for $b$ fixed by $s$. In particular $K\subseteq G_b$. Use the device with $u$ in place of $s$, and with $b,a$ in place of $a,b$. This gives
$$
O_{p'}(D_{b,ub})\le O_{p'}(G_a\cap D_{b,ub}).
$$
The odd-product calculation gives an involution conjugating $u$ to $s$, hence interchanging $a,b$ and carrying $ub$ to $sa$. Conjugating the last inclusion proves (1).

Now choose $s$ among the moving involutions of $F$ to minimize $|O_{p'}(D_{ab})|$, where $b$ is the fixed point of $s$. The group $\langle K\rangle\le D_{ab}$ is normalized by $u$, and $[\langle K\rangle:C_{\langle K\rangle}(u)]=|K|=k_p$ because its inverted elements are exactly $K$. Thus $D_{ab}$ is regular at $a$, hence at $b$. Apply §4 to $s\in I_b$ and use (1) to get
$$
O_{p'}(D_{a,sa})\le O_{p'}(G_b\cap D_{a,sa})
=O_{p'}(D_{ab}\cap D_{ab}^{s}) < O_{p'}(D_{ab}).
$$
But $sus\in F$ is an involution with unique fixed point $sa\ne a$. The last inequality contradicts the minimizing choice. This proves double transitivity.

## 6. Arithmetic scope

Fix one input table $X$ and an order bound $n=|X|$. For each section $U/V$ of $X$ and each strongly embedded subgroup of that section, record whether the four-group condition and double transitivity hold. These are primitive recursive Boolean tests on the masks and permutation lists, irrespective of the proof. Induct on the size bound for such sections using the trace of that fixed test. In §3 the only smaller actions used are those of a proper normalizer and of a quotient by a nontrivial normal subgroup. Both are sections of $X$ by preimage. The odd-order hypothesis is used only on groups of size at most $n$. The rank-one argument uses the paper theorem of B3 on a single simple section. Thus the induction requires no assumption of B2 or of the catalogue conclusion for smaller groups.

All fixed sets, maximal subgroups, orbits, cores and Sylow choices can be obtained by bounded searches on at most $2^n$ masks and $n$ labels per section. The normalizer and derived series have at most $n$ strict changes. In §5 the regular affine group is represented by permutations of at most $n$ labels, and the midpoint calculation uses the finite addition table of its regular normal subgroup. The extra bounds for the normalizer proof are in [odd-normalizer.md](odd-normalizer.md). With the trace convention of v2 these are paper arguments for $I\Sigma_1$. In particular the double transitivity input has been reduced to B1 and the stated paper lemmas. No normal complement or full recognition is obtained in this argument.
