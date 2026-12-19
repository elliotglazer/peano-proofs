# Excluding the double $A_3$ case in characteristic two

The following argument uses the stronger hypothesis of [B6.md](B6.md) that **every** 2-local has characteristic two. The crucial involution centralizer has Sylow order strictly below the ambient Sylow order. This gives a short alternative in our domain to the [source double-block analysis](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/QuasithinUnique/Constrained/DoubleA3.lean).

**Theorem.** For the unique-local branch after B1–B3, every minimal parabolic $J$ chosen in [Unique.md](Unique.md), §1, is nonsolvable. In particular its primitive quotient by the core of $J\cap M$ has no nontrivial abelian normal subgroup.

## 1. A pair of Sylow subgroups

Write $S\le T$ as in Unique.md, $S<T$, $P=O_2(J)$. Recall two features of the choice of $S$ in Theorem 1 of B6.md. It has **largest witness order**, and
$$
                  |S|>\max_{g\notin M}|M\cap M^g|_2 .       \tag{16}
$$
Indeed the initial witness there was a strict 2-overgroup of a Sylow subgroup in a maximizing intersection. Thus any subgroup of $T$ of order $|S|$ already meets the normalizer part of the confinement test. The remaining centralizer test must still be checked.

Suppose $J$ solvable. By [Production.md](Production.md) and [Solvable.md](Solvable.md) we have a normal subgroup $L=L_1\times L_2$ with $L_i\cong A_4$, $J=LS$ and $S$ interchanging the two factors. Write $U_i=O_2(L_i)$ and $U=U_1\times U_2$. We have $U\le\Omega_1 Z(P)$, and $S/P$ is the full signed permutation group of order eight. Neither $L_i$ lies in $M$, since $S\le M$ interchanges them and $J\nleq M$.

Put $D=C_J(L)$. Since $L$ is centerless, $D$ embeds in the 2-group $J/L$, hence $D\le P$ by normality. Also $P=U\times D$. To see this, $P$ fixes $U$ pointwise, so preserves each factor. An automorphism of $A_4$ fixing its four pointwise is conjugation by a member of the four, by the adjustment with the three-cycle in [Unique.md](Unique.md), §2. Cancel those two actions separately.

Conjugation on $L$ therefore realizes $S/D$ as a Sylow subgroup of
$$
         (\operatorname{Aut} L_1\times\operatorname{Aut} L_2)
                              \rtimes C_2 .
$$
Indeed $|S/D|=16\cdot8=128$. The automorphism group of $A_4$ is $S_4$. Conjugation by $S_4$ embeds since its common centralizer of the normal four and a three-cycle is trivial, and the action on the four has kernel of order four and image of order at most six. We may thus use coordinates
$$
        W=(K_1\times K_2)\rtimes\langle t\rangle,\qquad
        K_i\cong D_8,\qquad t^2=1,
$$
where $t$ interchanges coordinates, and the image of $U$ is the product of the distinguished normal fours of $S_4$ in those coordinates. Let $z_i$ be the nonidentity central element of $K_i$, identified with its unique lift in $U_i$. The unique nonidentity element of $U$ fixed by $S$ is $z=z_1z_2$.

Choose $x\in N_T(S)-S$ with $x^2\in S$ and set $V=U^x$. Then $V\triangleleft S$ and $V^x=U$. We must have $[U,V]\ne1$. Otherwise $V\le C_S(U)=UD$, so $UV$ is normalized by $L$ since $D$ centralizes $L$ and $U$ is normal. It is also normalized by $S$ and $x$, contradicting (5) of Unique.md. Here $C_S(U)=UD$ follows from the same action on the two fours as above.

Consequently $U\cap V$ is a nontrivial normal subgroup of $S$ and contains an involution fixed by $S$ by parity. The unique choices in $U$ and $V$ must agree, so $z=z^x$. Now $V\cap D=1$, since a nontrivial intersection would likewise contain $z$. Thus the image of $V$ in $W$ is a normal elementary abelian subgroup of order sixteen distinct from the image of $U$.

## 2. The two dihedral factors

Every such elementary sixteen in $W$ lies inside $K_1\times K_2$. Indeed an involution interchanging the two coordinates has centralizer in the base isomorphic to $D_8$ by first projection. An elementary sixteen containing that involution would intersect the base in an elementary eight centralizing it. Inside the base, each projection has order at most four, so the elementary sixteen is a product of two fours. Each dihedral group of order eight has exactly two fours. Invariance under interchange forces the corresponding choice in both positions. Thus the image of $V$ uses the other four in each factor.

Let $R=UV$. Its image is the base $K_1\times K_2$, and $[U,V]\le U\cap V$ maps onto the center of that base by direct calculation in $D_8$. The intersection maps injectively into that center. It follows that $|U\cap V|=4$, $|R|=64$, and the projection of $R$ to the base is an isomorphism. In particular
$$
       Z(R)=U\cap V=\langle z_1,z_2\rangle,\qquad
       S_0=RD=C_S(z_1)=C_S(z_2),\qquad [S:S_0]=2 .
$$
Since $x$ normalizes $R$ and fixes $z$, it either fixes or interchanges $z_1,z_2$. In the latter case multiply $x$ on the right by an element of $S-S_0$. The resulting $x$ still normalizes $S$, still has square in $S$, and still transports $U$ to $V$. It now fixes both $z_i$. Therefore $x^2\in S_0$, and
$$
                     S_1=S_0\langle x\rangle
$$
is a subgroup of $T$ of order $|S|$, contained in $C_G(z_1)$.

We record an action that will obstruct normality. **Some element of $U_2^x$ acts nontrivially on $L_2/U_2$.** Indeed $[U_2^x,R]=[U_2,R]^x=\langle z_2\rangle$. Thus the image of $U_2^x$ in the base has a noncentral second projection. Since $U_2^x\le V$, this projection lies in the other four of $K_2$, and a noncentral element of that four is outside the distinguished four. In $K_2\le S_4$ the kernel of the action on $A_4/U_2$ is exactly the distinguished four. For example an odd permutation inverts the quotient, as seen from a transposition and a three-cycle, and all even permutations act trivially. This proves the assertion.

## 3. The involution centralizer

Set $C_1=C_G(z_1)$, a 2-local since it is the normalizer of $\langle z_1\rangle$. It contains $L_2$, so escapes $M$. We claim $S_1$ is Sylow in $C_1$. First it is confining for $M$. Its normalizer condition follows from (16). For the centralizer condition, $O_2(M)\le T$ and
$$
                 C_T(S_1)\le N_T(U)=S
$$
by $U\le S_1$ and (5) of Unique.md. Since $z_1\in S_1$ we then have $C_T(S_1)\le S_0\le S_1$. Every 2-overgroup of $S_1$ lies in $M$ and is confining, by Theorem 1 of B6.md. Taking such an overgroup Sylow in $C_1$ gives a witness, since $C_1$ has nontrivial 2-core and characteristic two. Maximal witness order proves the claim.

Let $Q=O_2(C_1)\le S_1$ and $A=Q\cap S_0$, of index at most two in $Q$. Since $S_0$ normalizes $L_2$,
$$
                      [A,L_2]\le Q\cap L_2\le U_2 .
$$
In particular $L_2$ normalizes $A$ as well as $Q$. If $Q\cap L_2\ne1$, it is all of $U_2$, since a nontrivial normal 2-subgroup of $A_4$ is its four. Normality under $x\in C_1$ then gives $U_2^x\le Q$, and $U_2^x\le R\le S_0$ puts it in $A$. This contradicts the action in §2, since every element of $A$ acts trivially on $L_2/U_2$.

Hence $Q\cap L_2=1$. An element $c$ of order three in $L_2$ centralizes $A$ and acts trivially on $Q/A$ by its size. For $q\in Q$, the factor $q^{-1}q^c$ belongs to $A$ and is fixed by $c$, so its cube is one. Therefore $c$ centralizes $Q$. This contradicts $C_{C_1}(Q)\le Q$, which is precisely where characteristic two at this smaller centralizer is essential.

We have excluded solvable $J$. The argument of [Solvable.md](Solvable.md), §2, showed that a nontrivial abelian normal subgroup of its primitive quotient already implies solvability of $J$, proving the final assertion.

The argument uses conjugations and intersections of subgroups of the original finite $G$, fixed permutation groups on four letters, and the bounded maximum in Theorem 1. It adds no unbounded induction to the preceding arithmetic reductions.
