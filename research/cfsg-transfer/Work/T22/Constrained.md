# 22.17. The case of a self-centralizing normal odd core

Use [PROJECT](PROJECT.md) at $p\ge5$. In the notation
$$
       K=O_{p'}(H),\quad D=H/K,\quad N=O_p(D),\quad
       \Sigma\in\operatorname{Syl}_2(D)
$$
we have $r_p(D)=3$ by strong embedding and Sylow lifting. The module and primitive inputs are those of [22.15](Plane.md) and [22.16](PlaneLines.md).

**Theorem 22.17.** $C_D(N)$ is even, and $D$ has a nontrivial component. More explicitly, there is a subnormal perfect central extension of a nonabelian simple group of order divisible by $p$, with central $p$-kernel.

The first part of the proof gives a useful criterion for eliminating visible actions when the normalized $p$-subgroup has rank only two. It is enough to have an invariant triple for each elementary group of operators separately.

## 1. A local form of the active calculation

Write $T\in\operatorname{Syl}_2(H)$ over $\Sigma$, $U=T\cap K$, $A=\Omega_1 Z(U)$ and $\widehat D=N_H(U)/U$. The epimorphism $\widehat D\to D$ has odd $p'$-kernel by Sylow conjugacy in $K$. We identify $\Sigma$ with $T/U$ in $\widehat D$. Suppose the following hold.

* Each subgroup of $\Sigma$ needs at most three generators and $r_2(\Sigma)\le2$.
* For every nonidentity elementary $B\le\Sigma$ there is a $B$-invariant $p$-subgroup $P_B\le\widehat D$ of elementary rank three, with $B$ acting faithfully on $P_B/C_{P_B}(A)$.

Then the situation is impossible. Here $A$ carries the actual $\widehat D$-action, since $U$ centralizes $A$. Each plane in a $P_B$ lifts over the $2$-group $U$ to a plane of $H$ with that same action, by Sylow lifting.

To verify this criterion, $\Sigma\ne1$ by [N](../T26/Normalizer.md). For $B$ as in the hypothesis use [22.6 §1](Active.md) with $P_B$. This gives $d_A(B)\ge m r_2(B)$ for $m=\min\{j>0:2^j\equiv\pm1\bmod p\}\ge2$. Every nonidentity involution has a nonzero displacement subspace normalized by a plane, and the fixed-space test at equality with twice the rank holds for each $B$. All these individual tests, including the weight-orbit estimate, require only the indicated $B$, with the plane lifts just specified. Every largest elementary subgroup of $T$ is therefore in $U$, and $J(T)=J(U)$ has its normalizer in $H$ by the full rank of $N_H(U)$ at $p$. Choose $X$ as in N and put $R=O_2(X)$, $M=X\cap H$.

We spell out the small rank version of the crossing argument. Suppose $A\not\le R$. By 22.6 §2 the odd-generated subgroup $O=O^2(X)$ centralizes $\Omega_1 Z(R)$, so that space contains no nonzero controlled subspace of $A$. In particular for **every** choice of $P_B$ the kernel on $A$ has elementary rank at most one, since $\Omega_1 Z(T)\le A\cap\Omega_1 Z(R)$. The same section gives $a=\dim A/(A\cap R)\le3$, using the generator bound on the projection of $R$.

Take $x\in X$ with $\langle A,A^x\rangle$ not a $2$-group as in 22.6 §3. Set $A_0=A\cap R$, $B$ the image of $A_0^x$ in $\Sigma$, and $B'$ the image of $A_0$ in the reverse projection. Put $b=r_2(B)$ and $c=r_2(B')$. As there $b,c$ are not both zero. Equations (5)–(6) there give for $b>0$
$$
   m b\le d_A(B)\le a+c\le5,\quad
   0<d_{A_0}(B)\le c,\qquad [A,B]\le A_0 .
$$
Also $A_0\cap U^x$ has codimension $c$ in $A_0$, contains no nonzero controlled subspace, and centralizes $B$ in its action on $A$. Each of these assertions has its reverse. On an invariant elementary triple in $P_B$ with faithful $B$-action only weight orbits of length one or two occur on $A$, since larger ones cost at least four on $[A,B]$, contradicting $d_{A_0}(B)\le2$.

If $b=2$, necessarily $p=5$. Since the kernel on the triple has rank at most one, some occurring weight of the triple is moved. A pair of independent weights exchanged by $B$ costs at least four by Frobenius. As the total is at most five the multiplicity is one, so its rank-one stabilizer fixes all these weight spaces. Its own cost at least two on the remaining space is impossible. Therefore there is an opposite pair. Its displacement contains a nonzero $B$-fixed subspace of binary dimension at least two after adjoining the Frobenius translates, and every member is fixed by the plane killing the weight. This is the opposite-pair calculation of 22.6 §5. The subspace intersects $A_0\cap U^x$ trivially. Its span with that intersection now fills $A_0$ since $c\le2$, contradicting $d_{A_0}(B)>0$. Thus $b,c\le1$ by reversal. For $b=1$ the positivity gives $c=1$, so $C_{A_0}(B)=A_0\cap U^x$. But $[A,B]\le C_{A_0}(B)$ contains a controlled subspace. This proves $A\le R$.

The final comparison of 22.6 §6 now applies. Its tests of a nonzero involution displacement and of a fixed space at twice the rank are on one elementary group at a time. The plane normalizing $A$ and the triple normalizing $U$ needed in that section are supplied by $N_H(U)$, without requiring either to be normalized by $T$. Thus the contradiction follows in the local form stated.

## 2. The rank-two kernel in the constrained case

Suppose $C_D(N)\le N$. If $r_p(N)=3$, the full rank-three argument of [K §1](../T26/KernelRank.md) applies to the faithful action of $\Sigma$ on $N$. The verification in that section uses only $r_3(X)\le3$, the normalized rank-three group and the common maximal-local hypotheses. These are available directly in B7.

Assume then $r_p(N)\le2$. The group-theoretic argument of [K §2](../T26/KernelRank.md) yields $|D/N|_p\le p$. Hence $r_p(N)=2$ and $|D/N|_p=p$, by intersecting an elementary triple with $N$. Recall the abelian normal subgroup $F$ of $N$ maximal subject to normality in $D$, and $A_N=\Omega_1 F$ in that argument.

In its first case $C_D(A_N)\le N$ and $D/C_D(A_N)$ embeds in $\operatorname{GL}(A_N)$. Since $|D/N|_p=p$, the order bound forces $\dim A_N=2$ and $N=C_D(A_N)$. All order-$p$ elements of $N$ are now in $A_N$ by its centrality and rank. A triple in $D$ must intersect $N$ in $A_N$, hence centralize $A_N$, a contradiction.

In the second case K §2 gives a subgroup $J$ of order $p^3$ and exponent $p$, normal in $D$, with $Z(J)=J'$ of order $p$. The kernel on $J/Z(J)$ lies in $N$. In fact it is $N$ by the order argument once more. Thus
$$
                  D/N\ \le\ \operatorname{GL}_2(p)
$$
acts on $J/Z(J)$ and has order divisible by $p$. It contains $\operatorname{SL}_2(p)$. Indeed its Sylow $p$-subgroup cannot be normal since $O_p(D/N)=1$. Each of two different such Sylows is a full translation group at its fixed line, and the lines are different since the unipotents fixing a given line form one group of order $p$. In the corresponding basis the two elementary matrix groups generate $\operatorname{SL}_2(p)$ by elimination.

An elementary group $B\le\Sigma$ has rank at most two and is simultaneously diagonalizable on $J/Z(J)$. It normalizes a translation group in $\operatorname{SL}_2(p)$ at either coordinate line. Its full preimage in $D$ is a Sylow $p$-subgroup of $D$ containing $J$, normalized by $B$. Also every subgroup of $\Sigma$ has at most three generators. For $p\equiv3\bmod4$ use the quadratic field normalizer of [22.1](Sectional.md). For $p\equiv1\bmod4$ the diagonal Sylow at two extended by interchange is Sylow in $\operatorname{GL}_2(p)$ by the order formula. Intersecting any subgroup with its diagonal group gives at most two generators there and at most one more outside.

## 3. Lifting the local triples

Lift $J$ to a Sylow $p$-subgroup $\widehat J$ of its full preimage in $\widehat D$. The normalizer of $\widehat J$ maps onto $D$ by the Frattini argument. We may choose the Sylow group $T$ over $\Sigma$ so that its image in $\widehat D$ normalizes $\widehat J$, by Sylow conjugacy. The kernel on $A$ in $\widehat J$ projects to a normal subgroup of $D$ in $J$. If it is not all of $J$, it lies in $Z(J)$. Indeed its image modulo the center is invariant under the natural special linear group and hence zero or the whole space. A subgroup surjecting onto that plane contains the commutator line as well.

Suppose first this kernel is proper. For each elementary $B$ of §2 take the preimage of the indicated Sylow $p$-subgroup of $D$ in $N_{\widehat D}(\widehat J)$. The number of Sylow $p$-subgroups there divides the order of its odd $p'$-kernel. Thus the $2$-group $B$ fixes some Sylow $p$-subgroup $P_B$. It contains the normal $\widehat J$ and maps isomorphically to the indicated Sylow, so has elementary rank three. The action of $B$ on $P_B/C_{P_B}(A)$ is faithful already by the natural plane quotient of $\widehat J$. This is impossible by §1.

Therefore $\widehat J$ centralizes $A$. Lift $\widehat J$ over $U$ and adjust $T$ as in 22.2 §2. We have exactly the rank-two hypotheses of [22.15](Plane.md) with $K_0=K$ and $P$ isomorphic to $J$. To check the normal quotient condition, $D$ acts on $J/Z(J)$ through a subgroup of $\operatorname{GL}_2(p)$ with $p$-group kernel. A plane at two acts faithfully by its three nonidentity diagonal signs, one of them the scalar $-1$. No conjugation normalizing that plane can cycle all three since it fixes this scalar. Thus 22.16 requires $J$ to be cyclic by cyclic. But its exponent is $p$ and its order $p^3$, so that is impossible.

We have excluded $C_D(N)\le N$. Apply [K §3](../T26/KernelRank.md) to obtain the component and even centralizer. For the divisibility assertion, in the indicated minimal normal subgroup modulo $Z(N)$ the product of simple factors must have order divisible by $p$, since otherwise the preimage with central Sylow $p$-subgroup has a unique normal $p'$-complement. The latter follows by transfer to that central Sylow as in [CL §2](../T26/Constrained.md). Its factors are isomorphic, giving the desired divisibility.

## Verification boundary

The kernel argument uses the explicit low-rank proof K §2 and does not import its contradiction at rank four. Each elementary operator group is lifted in the normalizer of one fixed copy $\widehat J$. The selected Sylow $p$-group $P_B$ can vary with $B$, including in the reverse comparison. All searches use the finite masks, linear spaces, coset actions and power layers of 22.1, 22.6, 22.15 and K. No classification of a section of $G$ with numerator $G$ is used.
