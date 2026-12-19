# B3.13 · Overgroups of a dihedral involution centralizer

Assume B1. Work by induction on order among nonabelian simple groups with dihedral Sylow 2-subgroups. The base of Sylow order four is [B3.11](KleinRecognition.md). In this note $G$ has notation $S,A,a,x,t,L,H,U$ from [B3.12](DihedralColumns.md), and every strictly smaller nonabelian simple section with dihedral Sylow group (including a four-group) is an odd $\operatorname{PSL}_2(q)$ or $A_7$.

Take any maximal subgroup $\widehat H\ge H$. If $U=1$, [B3.7](TorusRecognition.md) gives recognition directly with $T=A$, since a nontrivial intersection $A\cap A^g$ forces $t=t^g$, hence $g\in H$. For $U\ne1$ we prove
\[
 \boxed{\quad O(\widehat H)=U,\quad O_2(\widehat H)=C_S(U),\quad
 \begin{cases}
    \widehat H=H,\quad C_S(U)\le A,\ \text{or}\\
    |S|=8,\quad N_G(U)=\widehat H,\quad
    \widehat H/U\simeq S_4,\quad C_S(U)\simeq C_2^2 .
 \end{cases}\quad}                                            \tag{1}
\]
In particular $N_G(U)=\widehat H$ in both cases by simplicity. Compare the [source Theorem 2.6](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/ThirdParty/QiuzhenCFSG/GorensteinWalter/Section2/Theorem26.lean). As in [B3.10](KleinReduction.md), $O$ denotes the normal odd core and $F$ the Fitting subgroup.

## 1. Proper sections with odd core removed

Any subgroup or quotient under consideration has cyclic or dihedral Sylow 2-subgroups, allowing the four-group. Let $J<G$ and write $\bar J=J/O(J)$.

If $\bar J$ is solvable, its Fitting subgroup is a self-centralizing 2-group. Unless it is a four-group the automorphism group of this 2-group is a 2-group, so $\bar J$ is a 2-group. For a four-group $V$ the action quotient embeds in $S_3$. If its order is divisible by three then $\bar J$ is $A_4$ or $S_4$. Indeed a subgroup of order three acts without nontrivial fixed points on $V$. Its $V$-conjugates give four distinct Sylow 3-subgroups, all of them by the Sylow count. The action on this set is faithful because its kernel meets $V$ trivially, hence centralizes $V$ and is trivial. This gives the required permutation model by the orders.

For nonsolvable $\bar J$ we have $O_2(\bar J)=1$. Otherwise the involutions in the centre of the 2-core with 1 give a nontrivial elementary abelian normal subgroup, of order two or four. A central involution gives a normal odd complement by B3.12 §1, impossible. A normal four-group has centralizer with central Sylow four-group by the dihedral structure, so its centralizer is solvable by transfer and B1, and the action quotient embeds in $S_3$. This too is impossible.

A minimal nontrivial normal subgroup $E$ of this $\bar J$ is simple and nonabelian. Its 2-core and odd core are trivial, and the same holds of any minimal nontrivial normal subgroup $E_1$ of $E$ by characteristicity of those cores. Thus $E_1$ contains a four-group, since a group of this Sylow type with cyclic Sylow subgroup and trivial odd core is a 2-group. Distinct $\bar J$-conjugates of $E_1$ would commute and intersect trivially by minimality in $E$, impossible for two groups containing four-groups. Hence $E_1=E$. Also $C_{\bar J}(E)=1$ by the same argument with a second minimal normal subgroup. Therefore
\[
                   E\le\bar J\le\operatorname{Aut}(E).
\]
By induction $E$ is odd $\operatorname{PSL}_2(q)$, $q\ge5$, or $A_7$. The simple section is smaller because $J<G$.

For $A_7$ the automorphism group is $S_7$, as follows directly. The 3-cycles are separated from double 3-cycles by centralizer order (36 versus 9). Their cyclic subgroups correspond to triples, and disjointness of distinct triples is detected by commutation. Two distinct triples meet in two letters exactly when some triple is disjoint from both. Thus automorphisms preserve adjacency by two-letter intersection. The cliques of size five for this adjacency are the five triples through a fixed pair. Indeed for two adjacent triples any further member either contains their common pair or is contained in their four-letter union. In the latter case, if it omits a common letter, all further members must be inside that union. This recovers pairs and their incidence with triples. Pair intersection is then preserved. The six pairs through a point are exactly the cliques of size six for pair intersection, since pairwise intersecting pairs without a common point form at most a triangle. Thus the action on triples is induced by permuting points. Its kernel is trivial because an automorphism acting trivially on triples preserves the action of every member of $A_7$ on triples, which is faithful. The outer extension contains three disjoint transpositions, forbidden by the Sylow type. Hence $\bar J=E$ in this case.

For $E=\operatorname{PSL}_2(q)$ the argument of B3.11 §1 for automorphisms works at every odd $q\ge5$. The quotient by $E$ embeds in the product of a group of order two (determinant square class) and the cyclic field automorphisms. The field projection of $\bar J$ has odd order. Otherwise let $T$ be a Sylow 2-subgroup of $\bar J$. The dihedral group $T$ is generated by involutions since $T\cap E$ contains a four-group. Some involution has nonidentity field projection. Write $q=b^2$ and realize this involution on the two-space by $J_0(v)=M v^{(b)}$, Frobenius taken coordinatewise, modulo scalars. Its square is scalar, necessarily over the field of size $b$ by commuting with $J_0$. Rescale by an element of prescribed norm so that $J_0^2=1$. There is a basis of fixed vectors. Indeed $v+J_0v$ and $c(v-J_0v)$ are fixed for any nonzero scalar with $c^b=-c$, and they span $v$ over the larger field. Such a scalar is obtained by subtracting two Frobenius conjugates. In this basis the involution centralizes the subfield projective group, which has a four-group inside $E$. For example the maps $z\mapsto-z$ and $z\mapsto1/z$ generate one, since base-field determinants are squares over the quadratic extension. This would yield rank three.

Consequently every involution of $\bar J$ acts on $E$ by a projective linear transformation. Either all are in $E$, or $\bar J$ contains $\operatorname{PGL}_2(q)$ of odd index and the Sylow intersection with $E$ has index two. The quotient $\bar J/E$ is abelian in either model.

## 2. The component and the invariant odd subgroup

Suppose $F(J)$ is not self-centralizing. Then $C_J(F(J))$ is nonsolvable by B3.10 §2. Its image in $\bar J$ contains $E$ by the trivial centralizer of $E$, so $J/C_J(F(J))$ is solvable. Let $D$ be the final term of the derived series of $J$. Then $D$ is perfect, maps onto $E$ with kernel $D\cap O(J)$, and centralizes $F(J)$. It also centralizes $O(J)$. Indeed for $z\in O(J)$ and $d\in D$, the discrepancy $z^{-1}z^d$ centralizes $F(O(J))$, so belongs to $Z(F(O(J)))$ by solvability. For fixed $z$ this discrepancy is a homomorphism on $D$ into that abelian group because $D$ fixes it pointwise. It vanishes by perfectness. Thus
\[
                   [D,O(J)]=1,\qquad D/Z(D)=E .
\]
In particular the preimage of $E$ is $D O(J)$. An involution mapping into $E$ centralizes $O(J)$ since its action there is inner by an odd-order element. If $E$ is linear, $Z(D)$ has order a power of the defining prime, by the transfer argument for nondefining primes of B3.11 §1. No assumption of trivial centre at $q=9$ is needed here.

For any proper $J$ and involution $v\in J$, an odd $p$-subgroup $Y\le J$ normalized by $C_J(v)$ satisfies
\[
                             [Y,v]\le O_p(J).                  \tag{2}
\]
As in B3.10 §4 it suffices to prove $[\bar Y,\bar v]=1$. That section's proof then applies unchanged to the odd core, using B1 and the fixed vectors of an involution on an odd prime core. The image of $C_J(v)$ is the full quotient centralizer by Sylow conjugacy through the odd kernel.

In the solvable alternatives of §1, $\bar v$ acts trivially on $\bar Y$ if $\bar v$ is in a normal 2-subgroup, by mutual normalization and coprimality. The only remaining case is a transposition in $S_4$, whose four-group centralizer normalizes no subgroup of order three. For nonsolvable $\bar J$, let $Y_0=\bar Y\cap E$. It is normalized by $C_E(\bar v)$. The commutators of $\bar v$ with members of $\bar Y$ lie in $Y_0$ by the abelian outer quotient. They are inverted by $\bar v$, so it suffices to show that $\bar v$ centralizes $Y_0$.

For $A_7$ the involution moves four points and its centralizer has these four points and the remaining three as its orbits. A nontrivial odd prime-power group normalized by this centralizer has invariant support. For prime three the support has size three or six, hence it consists of the three fixed points. Prime five is impossible by the support sizes, and the normalizer of a Sylow 7-subgroup embeds in the affine group of order 42 by the regular action, so it cannot contain this centralizer of order 24. In the three-point case the involution centralizes the group.

For the linear model $C_E(\bar v)$ is the stabilizer of the eigenline pair of the involution, by the projective description of B3.11 §1, also valid for an outer projective involution. It contains the torus of order $(q\pm1)/2$ and a swap of the two lines. Thus it fixes no point in common, ruling out a nontrivial $Y_0$ of defining characteristic by its unique fixed point. Any other nontrivial $Y_0$ is cyclic in a torus and determines an unordered eigenline pair preserved by $C_E(\bar v)$. If the torus of $\bar v$ has order greater than two, a generator must fix the new pair pointwise, since a swap has order two. Then the pairs coincide and $\bar v$ centralizes $Y_0$. The remaining torus order two occurs at $q=5$ where $C_E(\bar v)$ is a four-group and the only odd nondefining torus has normalizer of order six. This proves (2).

## 3. The central involution fixes the odd core of its overgroups

We claim $[O(\widehat H),t]=1$ for every maximal $\widehat H\ge H$. Suppose otherwise. Then $t$ moves some prime core $O_p(\widehat H)$ with $p$ odd. Indeed if it fixed all of $F(O(\widehat H))$ it would centralize the odd core by the discrepancy argument of §2, since the discrepancies would be fixed and of odd order.

Take a smallest $H$-invariant $Q\le O_p(\widehat H)$ moved by $t$. The proof in B3.10 §5 gives $[Q,t]=Q$ and $[Q,O_p(H)]=1$. To recall the key points, the inverted generators give $[[Q,t],t]=[Q,t]$, so minimality gives the first assertion. The subgroup $[Q,O_p(H)]$ is proper by nonzero coinvariants on $Q/\Phi(Q)$ and is $H$-invariant, so $t$ fixes it. Then $[z^t,y]=[z,y]$ for $z\in Q,\ y\in O_p(H)$, giving the second assertion.

Choose a maximal $J\ge N_G(Q)$, so $H\le J$ and $Q\le O_p(J)$ by (2). Its Fitting subgroup is self-centralizing. Otherwise in §2 the normal subgroup $D$ has $S\cap D$ a nontrivial normal subgroup of the 2-group $S$, hence contains $t$, contradicting $[Q,t]=Q$.

Fix **any** reflection $s$ of $S$. On $Q/\Phi(Q)$ the involution $t$ acts by $-1$, since $[Q,t]=Q$. Hence $a^2$ acts nontrivially. The action of $s$ cannot be scalar, since it conjugates $a$ to its inverse. Thus $s$ has a nonzero fixed vector, which lifts to a fixed element of $Q$ by oddness of the coset. Put
\[
                   X=[C_Q(s),t]\ne1,\qquad [X,t]=X .
\]
Choose $g\in N_G(\langle t,s\rangle)$ taking $t$ to $s$ by B3.12. Applying (2) to $Q\cap H^g$ and $Q\cap J^g$ at $t$ gives $X\le O_p(H^g)\cap O_p(J^g)$ since these intersections are normalized by the respective centralizers of $t$. Thus $Q^g$ centralizes $X$.

Let $M$ be maximal containing $N_G(X)$. It contains $t,s,Q^g$. Applying (2) to $Q\cap M$ at $t$ and $Q^g$ at $s$ gives $X,Q^g\le O_p(M)$. The Fitting subgroup of $M$ is self-centralizing. Otherwise §2 implies that $t$ and $s$ must both map outside the simple group $E$ for $M$, since $t$ moves $X$ and $s$ moves $Q^g$. Then $ts$ maps into $E$ by §1, so $ts$ centralizes $X$. This is impossible since $s$ fixes $X$ pointwise and $[X,t]=X$.

Now B3.10 §3 applies in both directions to $J^g,M$. The first contains $N_G(Q^g)$ with $Q^g\le O_p(M)$, and the second contains $N_G(X)$ with $X\le O_p(J^g)$. Both Fitting subgroups have the odd prime $p$ in their support. Thus $M=J^g$. The conjugate version applied to $J,M$ via $X\le O_p(J)$ gives $J=M$. Consequently $g\in N_G(J)=J$. Since this holds for each reflection $s$, all involutions in $J$ are conjugate to $t$, contradicting B3.12 §4. This proves the claim.

## 4. Excluding a component above $H$

Suppose $\widehat H/O(\widehat H)$ is nonsolvable. By §3 the kernel $Y=O(\widehat H)$ is centralized by $t$. Therefore the subgroup $D_1$ generated by conjugates of $t$ in $\widehat H$ centralizes $Y$. The image of $t$ belongs to the simple group $E$ of §1, since the preimage of $E$ meets $S$ in a nontrivial normal subgroup of $S$. The image of $D_1$ equals $E$. Also $D_1$ is perfect since it is generated by involutions but its abelianization is a quotient of its odd kernel. Thus it equals the final derived group $D$ of $\widehat H$, as the remaining quotient is solvable. In particular §2's conclusions on $D$ hold directly.

If all involutions of the quotient lie in $E$, they are conjugate there by B3.12 or B3.3, and hence conjugate upstairs by Sylow conjugacy through $Y$. This contradicts B3.12 §4. Thus $E=\operatorname{PSL}_2(q)$ and the quotient contains $\operatorname{PGL}_2(q)$ of odd index. Here $S\cap D$ has index two in $S$, so choose an outside reflection $s\in S\setminus D$. Then $t$ is inner while $s$ and $ts$ are outside $E$ in the quotient.

Write $\delta=1$ if $q\equiv1\bmod4$, and $\delta=-1$ otherwise. The two eigenlines of the inner involution are rational exactly for $\delta=1$. Indeed a trace-zero representative has eigenvalues with square equal to minus its determinant, and membership in $E$ is determinant square class. The outside involutions have the opposite type, so the tori of $s$ and $ts$ in $E$ have odd order
\[
                             h=(q+\delta)/2>1 .
\]
The integer $h$ is coprime to $q-\delta$, the order of $C_E(t)$, and to the defining prime. Denote by $R_s,R_{ts}$ the unique lifts of these tori inside $D$ of order $h$. Indeed the preimage of a cyclic torus in the central extension $D$ is abelian, with central kernel of order a power of the defining prime by §2. Its subgroup of order $h$ maps isomorphically onto the torus. For $v=s,ts$ we have
\[
                  v\text{ centralizes }R_v,\qquad
                  t\text{ inverts }R_v .
\]
The first assertion holds on eigenlines in the quotient. For the second, $t$ swaps the eigenlines of $v$ since they are distinct commuting involutions and a cyclic projective torus has only one involution. The actions lift by uniqueness.

Choose for either $v$ an involution $y$ interchanging $t$ and $v$ by B3.12. Then $R_v^y\le H$ is inverted by $v$. Its image in the abelian quotient of $\widehat H/Y$ by $E$ is trivial, since it has odd order. Its image inside $E$ centralizes $t$ and has order dividing $h$, hence is trivial as well. Thus $R_v^y\le Y$. It is normalized by $S$ because $S\cap D$ centralizes $Y$ and $v$ completes $S\cap D$ to $S$. We have proved that
\[
            N_G(R_v)\cap C_G(v)\text{ contains }S^y .          \tag{3}
\]

Put $V=\langle t,s\rangle$. Apply (3) for $v=ts$ and take a Sylow 2-subgroup of that intersection containing $V$, which belongs to the intersection by the actions above. This Sylow subgroup is Sylow in $G$ by (3), with central involution $ts$. In it there is an involution $z$ interchanging $t$ and $s$, obtained by multiplying a rotation of order four by $t$. In particular $z$ normalizes $R_{ts}$. The intersection $\widehat H\cap\widehat H^z$ contains
\[
                         V,\qquad R_s,\qquad R_{ts} .
\]
Indeed $R_s\le C_G(s)=H^z$, and $R_{ts}$ is normalized by $z$.

The subgroup generated by $R_s,R_{ts}$ has even order. Otherwise its image in $E$ is odd and solvable by B1. A minimal normal elementary abelian subgroup in that image either lies in the translation subgroup of one point or is cyclic and determines an eigenline pair, by the two-by-two analysis of B3.11 §6. In the first case the image fixes the point. In the second case the image fixes the two lines individually by odd order. Both are impossible because the two nontrivial tori have disjoint eigenline pairs even over the quadratic extension. Indeed $s$ and $ts$ commute and are distinct, so each swaps the eigenlines of the other.

Hence the group generated by $R_s,R_{ts},t$ inside $D$ has order divisible by four. If its Sylow 2-subgroup had order two, a normal odd complement by transfer would contain both odd groups just shown to generate even order. Adjoining $s$ gives order divisible by eight inside $\widehat H\cap\widehat H^z$, as $s$ lies outside $D$.

This is impossible. A 2-subgroup of the intersection containing $V$ and of order at least eight would have a unique central involution. In $\widehat H$ that involution must lie in $D$, since intersection with $D$ is normal of index at most two in the 2-subgroup. Every four-group of a dihedral 2-group contains its central involution, so this involution is $t$ by $V\cap D=\langle t\rangle$. In $\widehat H^z$ the same argument gives $s$. This contradiction excludes the component. Compare the [projective linear branch in the source](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/ThirdParty/QiuzhenCFSG/GorensteinWalter/Section2/Theorem26ComponentTrivial.lean).

## 5. Completing the structure

By §§1 and 4 the group $\widehat H/Y$ is either a 2-group or $S_4$, since its Sylow subgroup has order at least eight. By §3, $Y\le U$. In the first case $\widehat H=YS$ and $t$ is central in $\widehat H$, so $\widehat H=H$ and $Y=U$. In the second case the image of $t$ is the central involution of a Sylow group of $S_4$, a double transposition, whose centralizer has order eight. Thus $|S|=8$ and $U=Y$ also in that case. Since $U\ne1$, maximality gives $N_G(U)=\widehat H$.

If a reflection $s$ centralizes $U$, then $U\le O(C_G(s))$ because every odd-order element in that centralizer belongs to its odd core. Equality holds by conjugacy. Thus any conjugator from $t$ to $s$ belongs to $\widehat H$, so $s$ cannot be such a reflection when $\widehat H=H$. Also $C_S(U)\ne S$ in either case, since otherwise all involutions in $S$ would be conjugate in $\widehat H$, impossible by B3.12 §4.

If $\widehat H=H$, the normal 2-core is $C_S(U)$. Indeed it centralizes $U$ by coprimality, and conversely $C_S(U)$ is normalized by both $S$ and $U$. It is contained in $A$ by the reflection argument. In the $S_4$ case take the subgroup $V\le S$ mapping isomorphically to the normal four-group. Each involution of $V$ is congruent modulo $U$ to a conjugate of $t$ in $\widehat H$ and hence acts on $U$ by an inner automorphism of odd order. This action is trivial. Thus the preimage $UV$ is a direct product, giving $V\triangleleft\widehat H$ and $V=O_2(\widehat H)$. Since $C_S(U)\ne S$ we have $C_S(U)=V$. This proves (1).

All calculations use the bounded subgroup and quotient tables of a fixed group. The derived series is stopped at equality and the automorphism tests in §1 use finite permutations and at most a quadratic extension of the indicated field. Inner actions, transporters, normal closures and Sylow overgroups can be searched on these lists. The use of smaller simple models in §1 is an order-induction premise on sections of the root group. This note proves the local conclusion (1) with that premise. Recognition above Sylow order four still requires further steps.
