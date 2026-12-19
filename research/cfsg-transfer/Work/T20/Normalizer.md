# Full local normalizers from nonsolvable actions

This note continues [Theorem K](Kernel.md). We reduce the nonempty branch to two separate situations. The first supplies a full normalizer with a nonsolvable action, a unique maximal local over it and a second subgroup for an amalgam argument. In the second situation the solvable-image reductions of the empty branch remain available, but their later uses of the original empty-witness hypothesis must be checked individually.

## 1. Terminology and elementary tests

Use the [project domain](PROJECT.md). Keep $T$ fixed. Put
$$
 Z=\Omega_1Z(T),\qquad \mathcal H=\{H\ge T:O_2(H)>1\},\qquad
 V_H=\langle Z^H\rangle,\qquad P_H=C_T(V_H).
$$
Write $\mathcal M$ for the maximal members of $\mathcal H$. Every $H\in\mathcal H$ is in $N_G(O_2(H))<G$, itself a member. Thus $\mathcal M$ consists exactly of the maximal 2-locals over $T$ in the sense of full normalizers. Every $H$ has characteristic two. Indeed, with $Q=O_2(H)$ the 2-core of $N_G(Q)$ is contained in $T$ by Sylow, thus in $H$, and equals $Q$ by normality. Now $C_H(Q)\le Q$ by the hypothesis on full normalizers. Consequently $Z\le\Omega_1 Z(Q)$ and $V_H$ is an elementary abelian normal subgroup there. In particular $P_H\ge Q$ and $C_{V_H}(T)=Z$.

In this note a *c-component* of a group means a minimal nonidentity perfect subnormal subgroup of it. Call $L$ a *local c-component* if it is such a subgroup of $X=\langle T,L\rangle\in\mathcal H$. The additional nontrivial test on $\Omega_1 Z(O_2(L))$ gives the witnesses in [Theorem K](Kernel.md). Distinguish two properties:
$$
       [Z,L]\ne1
       \qquad\text{and}\qquad
       [V_H,J(T)]\ne1 .
$$
We call the former property **moving $Z$**. The word “active” in [T17](../T17/Greatest.md) refers to the latter. No implication between these two properties is presumed.

For a local c-component, moving $Z$ implies the witness test. Indeed $V_X$ is abelian and normalized by $L$. Perfectness gives $[V_X,L,L]=[V_X,L]$ by the two-factor filtration argument of [K §4](Kernel.md#4-reducing-a-noncentral-radical). Subnormality then gives $[V_X,L]\le L$ by repeated commutation down a subnormal chain. Hence $[V_X,L]\le L\cap V_X\le\Omega_1Z(O_2(L))$, using $O_2(L)=L\cap Q$. The double commutator is nontrivial when $[Z,L]\ne1$. Conversely a witness may require analysis even when $[Z,L]=1$.

## 2. Orbits of c-components, with no outer hypothesis

**Lemma A1.** In any finite group $H$ of elementary odd ranks at most two, an $H$-orbit of c-components has length at most two. In particular every such orbit is also an orbit under a Sylow 2-subgroup.

*Proof.* By the radical correspondence in [B6, Theorem 3](../../B6/B6.md#4-faithful-locals-reduce-to-one-factor-or-two-exchanged-factors), valid for arbitrary ambient groups before the generation condition there, the distinct images in $H/\operatorname{rad}(H)$ are commuting nonabelian simple groups in direct product. Take a full orbit, let $Y$ be its join, and put $D=Y/O_2(Y)$ and $R=\operatorname{rad}(D)$. Then $D/R$ is exactly the product of the chosen simple images since $\operatorname{rad}(Y)=Y\cap\operatorname{rad}(H)$ by normality. The sectional bound three gives orbit length at most three and forces cyclicity of all odd Sylow groups of each simple image for length at least two.

For length two **or three**, the two estimates (K1) and (K2) of [K §2](Kernel.md#2-input-and-two-bounds) apply unchanged to $D$. Indeed $D$ has elementary odd rank bounds two by Sylow lifting, the sectional odd bounds three and trivial normal 2-core. In the argument of [K §3](Kernel.md#3-the-radical-in-d) use $H$ in place of $T$ as the transitive group on the perfect factors. Each $P_p=O_p(R)$ is characteristic in $D$, so if one c-component acts nontrivially there all do. There is at most one plane in any chosen composition series on its Frattini quotient, and all the c-components must act nontrivially on that same plane, contradicting (K2) by the commuting argument with any two of them. Hence $R=Z(D)$ is odd. Transfer as in [K §5](Kernel.md#5-central-kernels-and-indexing) kills the central kernels of **all** the factors, giving an actual direct product in $D$. Three factors give actual elementary rank three at any common odd prime divisor, impossible. Thus every orbit has size at most two. A Sylow 2-subgroup maps onto the transitive image of order two when the orbit has length two. $\square$

If $H\in\mathcal H$, every c-component $L$ of $H$ is a local c-component. Indeed $O_2(H)\le T$ is normal in $\langle T,L\rangle$, subnormality follows by intersecting the chain with that join, and any smaller perfect subnormal subgroup there lying in $L$ would be subnormal in $L$ by intersection and then in $H$. This observation holds without assuming $L$ moves $Z$.

## 3. Sylow reduction and enlargement

Call $H\in\mathcal H$ **reduced** if $P_H=O_2(H)$, and set
$$
                    H^*=N_H(P_H).
$$
This is a subgroup, with no relation intended to generalized Fitting notation. The following is the Sylow reduction of [Empty-soluble, §3](../../HighRank/quasithin/Empty-soluble.md#3-sylow-reduction) and its monotonicity property.

**Lemma A2.** The group $H^*$ contains $T$, is reduced and satisfies
$$
 H=H^* C_H(V_H),\quad V_{H^*}=V_H,\quad
 O_2(H^*)=P_H,\quad |C_{H^*}(V_H):P_H|\ \text{odd}.
$$
For every reduced $X\in\mathcal H$ with $X\le H$, one has $X\le H^*$.

*Proof.* The kernel $D=C_H(V_H)$ is normal in $H$, so $P_H=T\cap D$ is a normal subgroup of $T$ and Sylow in $D$. Sylow conjugacy in $D$ gives $H=H^*D$, proving the orbit equality and the odd-kernel assertion. Also $O_2(H/D)=1$ since it lies in the image of $T$, fixes $Z$ and by normality fixes the generating set of $V_H$. Therefore $O_2(H^*)\le D\cap T=P_H$. The reverse inclusion is normality. Finally $V_X\le V_H$, so $P_H\le P_X=O_2(X)$. This gives the useful identity
$$
                  P_H=O_2(X)\cap C_H(V_H)\triangleleft X .
$$
It proves the monotonicity assertion. $\square$

**Lemma A3.** The following conditions are equivalent.

1. There exists a local c-component moving $Z$.
2. Some $H\in\mathcal H$ has nonsolvable action on $V_H$.
3. Some reduced $H\in\mathcal H$ is nonsolvable.

Moreover in every reduced member, **every** c-component moves $Z$.

*Proof.* A nontrivial action of a perfect group is nonsolvable. Thus 1 gives 2 at $X=\langle T,L\rangle$, and 2 gives 3 by A2. For a reduced $H$, its kernel on $V_H$ is solvable by A2 and [I, Theorem 11.1](../../OddOrder/11-conclusion.tex#L9). A c-component cannot lie in that kernel. If it centralized $Z$, each of its $T$-conjugates would centralize $Z$. By A1 these are all the $H$-conjugates, forcing it to centralize $V_H$, impossible. A nonsolvable group has a c-component by taking a minimum starting with its nontrivial terminal derived group. This proves 3 implies 1. $\square$

## 4. A full normalizer with a unique maximal local

**Theorem A4.** Assume the equivalent conditions of A3. A choice of nonsolvable reduced $X$ of greatest order gives
$$
 V=V_X,\quad P=C_T(V)=O_2(X),\qquad
 X=N_G(P),\quad M=N_G(V)\in\mathcal M .
$$
The unique member of $\mathcal M$ over $X$ is $M$. Every $H\in\mathcal H$ with $X\le H$ satisfies $V_H=V$ and $H^*=X$. Thus
$$
 M=X C_G(V),\qquad C_X(V)/P\text{ is odd},\qquad
 O_2(X/C_X(V))=1.
$$
One may start from **any** reduced nonsolvable member $X_0$ and maximize $|X|$ subject also to $X\ge X_0$.

*Proof.* A2 gives $X\le H^*$. This reduced group is nonsolvable, so equality follows by maximality, also in the version with $X_0$. Thus $V_H=V_X$. In particular $H\le N_G(V)$ for every such $H$. This last normalizer is a member of $\mathcal H$ containing $X$, so is maximal and unique. Taking $H=N_G(P)$ gives $P_H=P$ and $H=H^*=X$. The other statements follow from A2. $\square$

This construction uses a maximal **reduced subgroup**, and makes no assertion about maximality of an individual c-component. It avoids an outer automorphism theorem. It gives a local input to an amalgam argument even when the c-components of the whole group $M$ differ from those of $X$.

## 5. The other vertex and a sharp alternative

Here assume also $|\mathcal M|\ge2$, the conclusion of [Theorem U](../../HighRank/quasithin/Unique.md) on the project domain. Choose $J\in\mathcal H$ minimal under inclusion with $J\not\le M$. Put $R=O_2(J)$ and $J_0=J\cap M$. Then

* $J_0$ is the unique maximal subgroup of $J$ containing $T$.
* No nontrivial 2-subgroup of $T$ is normalized by both $X$ and $J$. In particular $O_2(\langle X,J\rangle)=1$.
* Either $J(T)\not\le P$, or $X\le N_G(B)\le M$ and $J(T)\not\le R$, where
  $J(T)$ is generated by the elementary subgroups of **maximum** order in $T$, and $B=C_T(\Omega_1 Z(J(T)))$.

For the first, every proper subgroup of $J$ containing $T$ contains the normal subgroup $R$, hence lies in $\mathcal H$ and must be in $M$. For the second, the normalizer of any common nontrivial 2-group would lie in a member of $\mathcal M$ containing $X$ and therefore in $M$, whereas $J$ escapes $M$. A nontrivial normal 2-group of the join lies in $T$ since $T$ is Sylow in the ambient group. For the third, $J(T)\le P$ implies $J(P)=J(T)$ and $V\le\Omega_1Z(J(T))$ since $V$ centralizes $P$ and belongs to every largest elementary subgroup by maximality. Hence $B\le C_T(V)=P$, so $B=C_P(\Omega_1 Z(J(P)))$ is characteristic in $P$. This gives $X\le N_G(B)\le M$ and indeed
$$
 N_G(A)\le M
 \quad\text{for every nonidentity characteristic subgroup }A\text{ of }B .
$$
As $J(B)=J(T)$, this includes $J(T)$. If $J(T)\le R$ then $J(T)=J(R)$ and $J$ normalizes $J(T)$, impossible.

**Corollary A5.** If $J(T)\not\le P$ there exists a nontrivial elementary subgroup $E$ in $T/P$ acting faithfully on the actual $V$ with
$$
                  |V:C_V(E)|\le |E|.
$$
If $J(T)\le P$ and $[J,Z]\ne1$, then $J$ is nonsolvable and some local c-component of $J$ moves $Z$. In the latter case (excluded with the additional inputs of [Theorem EC](EscapeCenter.md)) the corresponding test holds at $J$ with $F=\Omega_1 Z(R)$ and $T/R$ in place of $V$ and $T/P$.

*Proof.* In the first case take a largest elementary subgroup $A$ of $T$ outside $P$ and compare it to $(A\cap P)V$. This gives $|V:C_V(A)|\le |V:A\cap V|\le |A:A\cap P|$, as claimed for $E=AP/P$. In the second case $C_J(F)T\ne J$ since $Z\le F$ and $T$ centralizes $Z$. The core $D$ of $J_0$ in $J$ thus contains $C_J(F)$. We have $D\cap T=R$ since $J=D N_J(D\cap T)$ by Sylow conjugacy in $D$ and the normalizer contains $T$, so cannot be proper by uniqueness of $J_0$. Thus $C_T(F)=R$, and the comparison with $(A\cap R)F$ for a largest elementary $A\not\le R$ proves the second test.

Suppose $J$ solvable. Apply the production argument in [Empty-centralizer §2](../../HighRank/quasithin/Empty-centralizer.md#2-producing-one-or-two-blocks-in-an-escaping-subgroup) at its subgroup called $L$ there, here $J$. Its input after (457) consists of solvability and characteristic two of $J$, $T$ Sylow, uniqueness of $J_0$, the elementary odd rank bounds, $[J,Z]\ne1$, $J(T)\not\le R$ and the nonnormality of all nonidentity characteristic subgroups of $B$. They have just been established. In particular neither solvability of $M$ nor $C_G(Z)\le M$ is required after (457). Its (458) gives one or two $T$-permuted $A_4$ groups with fours in $B$, individually normalized by $B$ and moved on those fours by $J(T)$, generating $J$ together with $T$. The two groups when present commute and have different central labels. Apply [Empty-baumann (459)](../../HighRank/quasithin/Empty-baumann.md#1-a-larger-orbit-of-blocks) with the **full** $N_G(B)$, using the rank-three exclusion at prime three in all 2-locals. The orbit of their fours generates a nontrivial elementary subgroup inside $B$ normalized by $N_G(B)$ and by $J$. This contradicts the second bullet since $X\le N_G(B)$. This use of the two block arguments is conditional on the cited production and orbit proofs.

Now $J$ is nonsolvable. Its perfect residual $J^{(\infty)}$ is not in $J_0$, since otherwise it would lie in $D$, which is solvable by $D\cap T=R$ and I, Theorem 11.1. Hence $J=J^{(\infty)}T$. Also $V_J\le F$ and $C_J(V_J)T\ne J$ by the same argument using $Z$. This gives $C_T(V_J)=R$. Lemma A3 at $J$ proves the c-component assertion. $\square$

## 6. Complementary case and arithmetic

When A3 fails, each $H\in\mathcal H$ has solvable image on $V_H$ and
$$
       H^{(\infty)}=C_H(V_H)^{(\infty)}
                     =(H\cap C_G(Z))^{(\infty)} .
$$
This follows by inclusion of the perfect residual as in [Empty-soluble (440)](../../HighRank/quasithin/Empty-soluble.md#4-consequences-for-the-two-branches). If a witness nevertheless exists, then $C_G(Z)$ lies in a **unique** member of $\mathcal M$. Indeed it is in $\mathcal H$ and contains the nontrivial perfect residual of some $X=\langle T,L\rangle$. Every maximal local containing $C_G(Z)$ has the same nontrivial residual $C_G(Z)^{(\infty)}$ by the displayed equality. Its 2-core is nontrivial by characteristic-two inheritance and is normal in all those maximal locals, proving uniqueness. This yields the solvable action hypothesis for the greatest-local analysis. In the four-element case the argument of [T19, §2](../T19/01-four.md) uses more than this hypothesis, specifically to rule out a moving c-component on the conjugates of the four inside $C_G(Z)$.

All minima and maxima can be taken on at most $2^{|G|}$ masks, checking products, normalizers, derived groups, centralizers and the stated rank bounds on the corresponding finite lists. All orbit tests in A1 are on the original table or its quotients. In A2–A4 and the choice of $J$, the number of distinct subgroup inclusions in a strict chain is at most $|G|$. The tests for faithfulness, section action and equality of masks are computed by fixed loops. These deductions use [I, Theorem 1.4](../../OddOrder/01-arithmetic.tex#L180), the arithmetic inputs of [Theorem K](Kernel.md#6-transfer-and-checks) and, only as indicated in §5, the earlier local arguments. No use of the desired ambient catalogue answer occurs.
