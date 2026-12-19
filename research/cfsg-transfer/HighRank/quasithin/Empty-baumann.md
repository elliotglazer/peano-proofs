# A common overgroup test for the Baumann subgroup

Proposed paper argument, 18 December 2026. This strengthens (456). It can be read independently of the final deduction $C=T$ in [Empty-centralizer](Empty-centralizer.md), using only its block-production argument.

## 1. A larger orbit of blocks

Suppose $T\in\mathrm{Syl}_2(G)$, every 2-local has elementary 3-rank at most two, and use
\[
 J=J(T),\qquad E=\Omega_1 Z(J),\qquad B=C_T(E),\qquad H=N_G(B).
\]
Start with one or two subgroups $L_i\cong A_4$ satisfying the hypotheses of [Empty-blocks](Empty-blocks.md) with fours $U_i$ and central involutions $z_i$. Suppose $T$ permutes the initial subgroups transitively and in the case of two they commute and have distinct $z_i$. Then
\[
       R=\langle U_i^h:\ i\text{ initial},\ h\in H\rangle
       \quad\text{is elementary abelian and normalized by }
       H\text{ and each }L_i.                                      \tag{459}
\]

The full $H$-orbit is eligible for (451), since $H$ normalizes $B$ and its characteristic subgroup $J$. Let $\Lambda$ be the orbit of the central involutions, of size $n\le4$, and let $s$ be the number of initial labels. For an initial central involution $z$, we have $[T:T_z]=s$. Since $T$ is Sylow in $H$, the 2-part $n_2$ divides $s$, with equality precisely when $T_z$ is Sylow in $H_z$.

Suppose two translated fours fail to commute. They have the same central involution by §2 of Empty-blocks. By transitivity, at each central involution the translated fours split into two types such that two fail to commute exactly when they have opposite types. This is the complete bipartite assertion of §5 there. The stabilizer $H_z$ permutes these two types transitively, since it is transitive on the translated fours over $z$. For an initial $z$, $T_z$ fixes the initial four over $z$ and therefore both types. In particular $n_2<s$. The only remaining possibilities are $s=2$ and $n=1$ or 3. The first is impossible since the initial central involutions differ.

## 2. The three-letter obstruction

Now $n=3$ and $s=2$. The induced action of $H$ on $\Lambda$ is $S_3$ by transitivity and the initial transposition in $T$. For an initial $z$ there are two surjective homomorphisms from $H_z$ to $C_2$. One records interchange of the two types over $z$, the other interchange of the two remaining members of $\Lambda$. Both kernels contain $T_z$ of order $|T|/2$. Since $|H_z|_2=|T|$, the kernels cannot have intersection of index four. The homomorphisms therefore agree, and this transports to every $z$ by $H$-conjugacy. In particular,
\[
  \text{an element interchanging two central involutions
        cannot preserve a translated four over the third.}           \tag{460}
\]

Select the two initial labels and one translated label over the remaining central involution. Use (453) for these three labels. The initial pair has no edge since their $A_4$ groups commute. A path of length two with nonadjacent ends is impossible by §4 of Empty-blocks. If there are no edges then the action contains $S_3^3$, also impossible. The only remaining graph consists of one edge and one isolated vertex.

Write $i,j$ for the edge and $k$ for the isolated vertex. The image of $L=\langle B,L_i,L_j,L_k\rangle$ on $U_i U_j U_k$ is $S_5\times S_3$ by the clique calculation. The signs from $B$ are two disjoint transpositions in $S_5$ and a transposition in $S_3$. Take a Sylow 2-subgroup $S$ of $L$ containing $B$. It normalizes $B$. Indeed for any ambient Sylow $T'$ containing $S$, the equality $J(T')=J$ follows by the argument of (450), and $C_{T'}(E)=B$ by order. This last subgroup is characteristic in $T'$.

The image of $S$ is a Sylow 2-subgroup of $S_5\times S_3$ containing the three signs. Its $S_5$ component interchanges the first two transpositions by conjugation. In detail their four has index two in the Sylow group of order eight, and its only transpositions are the indicated two. Their simultaneous centralizer in $S_5$ is just the four, so some element swaps them. Lift such an element to $S\le H$. It swaps $z_i,z_j$, the nonzero vectors in the respective displacement lines of the two signs. It preserves $U_k$ because that plane is invariant under the whole product action. This contradicts (460).

We have proved all translated fours commute. Their product lies in $B$, is nontrivial and is normal in $H$. For an initial $i$, the product lies in $C_B(U_i)$, whose commutators with $L_i$ lie in $U_i$ by (452). This finishes (459).

## 3. Consequences in the multiple-centralizer case

Assume the hypotheses of (454). Suppose $M\in\mathcal M$ contains $C$, and $T\le H_0\le M$ lies in no other member of $\mathcal M$. Then
\[
                 H_0\not\le N_G(B).                                 \tag{461}
\]
Indeed assume the containment. Since $J=J(B)$ is characteristic in $B$, we have $H_0\le N_G(J)$, and all normalizers of nonidentity characteristic subgroups of $B$ lie in $M$. Choose the minimal escaping $L$ as in §2 of Empty-centralizer. The proof of (457)–(458) there uses just these normalizer assertions, $C\le M$ and the solvability and rank assumptions. Thus its one or two blocks satisfy the hypotheses of (459). The resulting $R$ is normalized by $H_0$, which lies in $H=N_G(B)$, and by $L$ since $L$ is generated by $T$ and the initial blocks. This contradicts maximal-overgroup uniqueness for $H_0$ since $L$ escapes $M$.

After (454), every $M\in\mathcal M$ contains $C=T$. For $H_0=M$, write $V=V_M$. Then
\[
           C_G(V)=O_2(M),\qquad [V,J(T)]\ne1 .                      \tag{462}
\]
Indeed $C_G(V)$ is normal in $M=N_G(V)$ and lies in $C=T$, whereas $V\le\Omega_1 Z(O_2(M))$. If $J(T)$ centralizes $V$, maximality of each largest elementary subgroup gives $V\le E$. Thus $B\le C_T(V)=O_2(M)$ and $B$ is characteristic in $O_2(M)$ because it has the same $J$ as $T$. This contradicts (461).

For the same reason every $H_0$ through $T$ contained in a unique $M$ with $C_T(V_{H_0})\triangleleft H_0$ must move $V_{H_0}$ by $J(T)$ under the hypotheses after (454). More precisely $[J(T),V_{H_0}]\ne1$. Also $N_G(B)$ itself lies in at least two distinct maximal 2-locals, since it contains $T$ and would violate (461) if its maximal overgroup were unique.

In the [source ordering](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Quasithin/Background/Ordering.lean) the relation $M_1\le_T M_2$ means $M_1=(M_1\cap M_2)C_{M_1}(V_{M_1})$. By (462) its second factor is already in $T$, so the relation between maximal members reduces to equality. There cannot be a greatest one since there are at least two. This gives all parts of source statement 15.4.11, while (461) has been formulated only for the specified overgroups.

## 4. Check boundary

The argument uses the **full** normalizer $N_G(B)$ in (459), even if the application begins with a smaller $H_0$. This enlargement is needed because the Sylow lift in §2 normalizes $B$ and need not lie in $H_0$. No lifting of the order of the chosen element is needed. Distinctness of the two initial $z_i$ and commutation of the initial blocks give respectively $s=2$ for their orbit and the missing edge. The proof does not assume a corresponding missing edge for arbitrary translates. All graph calculations in this note have at most four central labels. Family sizes and stabilizer, conjugation and Sylow operations are bounded by the subgroup and permutation searches of Empty-blocks.

The input files at this check are as follows, SHA-256.

```
Empty-centralizer.md 347470A4908B46908D7ED2C41059DB0CFC0B1BA61FD494C12C686A3F63008969
Empty-blocks.md 8831D9E19EA186EF2E3864245918BE3B3AA313AA687500F350FC0038D91F1928
Empty-planes.md 7BE1AE6361C240736D0E0532C5E5718A04A43C89606689E55C0569D473F4B3AA
```

Pinned AxiomMath/CFSG revision `a41915e0ff87cecea74bdae2913db9b498a39c90`.

| Source below CFSG, omitting .lean | Git blob |
| --- | --- |
| Quasithin/Background/Ordering | 3c32622fc7789d73b5282bddde62a7d83a97e19e |
| Quasithin/EmptyFaithfulMultiple/Statements | a01e3f5be1d7ad033a7126286036d5f5a894b7ce |
| Quasithin/EmptyFaithfulMultiple/Lemma1546 | 1c2a6d1eeb60be8b6280282e29cfe366b8de6518 |
