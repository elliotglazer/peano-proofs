# The Frattini subgroup must move

Use the strong hypotheses and notation of [Active](Active.md). Thus $G$ is in the rank-three situation of [Primitive, §4](Primitive.md), $H$ is a strongly 3-embedded maximal 2-local with the local containment condition there, and
$$
     K=O_{3'}(H),\qquad H/K=P\rtimes\Sigma,\qquad
                   \Sigma=C_2^s,\qquad 2\le s\le3 .
$$
Take $U$ Sylow at two in $K$, with $P$ lifted in $N_H(U)$, as in [Bridge, §1](Bridge.md). In this notation $P$ is a Sylow 3-subgroup of $H$ and of $G$.

**Theorem.** We have
$$
                             [\Phi(U),P]\ne1 .
$$
There is no assumption on the action on $A=\Omega_1 Z(U)$. Under the hypotheses with an elementary complement, neither a module with a fixed Frattini subgroup nor any family of such local groups can realize the strong embedding alternative.

We suppose $[\Phi(U),P]=1$. If $[A,P]=1$, the theorem of [Crossing](Crossing.md) already gives a contradiction. Thus write $A'=[A,P]\ne1$ in this note. This prime on $A$ indicates the moving summand of the abelian module, not a derived subgroup. The proof uses the full fixed-centre exclusion only for this initial reduction.

## 1. Three labels, with the possibility of fixed vectors

Use the escaping subgroup of [Active, §§2–3](Active.md) and the reduction of [Field](Field.md), which uses [Equality](Equality.md). We have
$$
            X/R=S_3,\qquad M=T,\qquad T=RU,\qquad E\le U,
                 \qquad Z=\Omega_1 Z(T)=C_A(\Sigma) .
$$
Write $i,j,k$ for the three labels, with $i$ the original one. Transport notation as in Field. In particular $R_i=R\cap U_i$ and $\pi_i:R\to\Sigma$ is the projection with kernel $R_i$. The maps are well defined and surjective. Write
$$
                  J=\bigcap_i R_i,\qquad
              S=\pi_i(R_j),\qquad h=\dim S .
$$
The two other labels give the same $S$ by conjugation under $T_i$, since $T_i$ fixes its own projection and interchanges the other two labels. The subspace $S$ is independent of $i$ by transport. The intersection of any two different $R_i$ is elementary by (2) of Active. In particular $J$ is elementary. We will use the following consequence of (1) in Field:
$$
 \begin{gathered}
   Z=\langle z\rangle\oplus C_E(X),\qquad
        \langle z\rangle=[E,U]\le\Phi(U),\quad |z|=2,\\
   \text{no nonzero member of }A'\cap Z
                      \text{ is centralized by a plane of }P .       \tag{2}
 \end{gathered}
$$
Indeed if such a member existed, its component in $C_E(X)$ would be nonzero by the fixed action of $P$ on $z$ and $C_{A'}(P)=0$. That component would be fixed by the same plane, contrary to local containment since $X\not\le H$.

We suppress subscript $i$ on groups belonging to the original label. As in Active let
$$
         F=[U,P],\qquad V=F/Z(F),\qquad U=F C_U(P)
$$
with commuting factors. We claim
$$
                         F'\le J,\qquad F\not\le R .                 \tag{3}
$$
For the first assertion every square of $F$ is the square of a member of $F\cap R_i$. Indeed take the map $\lambda:F\to U/R_i$ to the group of order two. For $x\in F$ the sum $\sum_{p\in P}\lambda(x^p)$ is zero, since it is a $P$-invariant homomorphism on $F=[F,P]$. The number of terms is odd, so some $x^p$ belongs to $R_i$. As $P$ fixes all squares, $x^2=(x^p)^2\in\Phi(R)\le J$. Squares generate $F'$ by the exponent-two quotient and $\Phi(F)=F'$.

Suppose $F\le R$. Write $B=R_i\cap R_j$, $\bar P=P/C_P(V)$ and $f=r_2(S/C_S(\bar P))$. Since $E\le U$, $A$ centralizes $E$ and lies in $R_i$. By [Code, §§3–4](Code.md) for $L=R_j$,
$$
                 \log_2|A:A\cap B|\ge h-f.
$$
Now $|R_i:B|=2^h$, so $|F:F\cap AB|\le2^f$. If $f=0$ then $F$ is abelian, contrary to [Lifts, §3](Lifts.md). Otherwise $F\cap AB$ projects onto a totally singular subspace of codimension at most $f$ in $V$. This is excluded by the quadratic argument in [Active, §2](Active.md) with $S$ as here. Its additional condition for $f=2$ is that the element inverting both chosen order-three axes has totally singular displacement. This follows from $[F,R_j]\le F\cap J$ because $F\le R$ and $R'\le J$. This proves (3).

## 2. The common intersection and the action on the centre

Take $x\in F\setminus R$. It interchanges labels $j$ and $k$ but centralizes $R_i$ modulo $J$ by $[U,F]\le F'\le J$. Thus $\pi_j$ and $\pi_k$ agree on $R_i$. It follows at once, and by transport, that
$$
       R_i\cap R_j=J,\qquad |R_i:J|=2^h,\qquad R_j\le R_iR_k .
                                                                    \tag{4}
$$
For the last assertion, match the coordinate at $i$ using $R_k$ and the remaining difference lies in $R_i$. For $y\in R_j$, the element $y^{-1}y^x$ belongs to $F\cap R_i$ since $F$ is normal in $T_i$. Its image at $j$ runs over $S$, since $\pi_j(y^x)=\pi_k(y)=\pi_i(y)$. Consequently
$$
              R_i=(F\cap R_i)J,\qquad U=FJ,\qquad
                               [J,R_i]\le F'.                       \tag{5}
$$
This uses only the elementarity of $J$, (3) and $U/R_i$ of order two.

The group $A_i\cap J$ centralizes every $R_j$. Indeed for $a\in A_i\cap J$, the commutator with $y\in R_j$ belongs to $F_j'$ by (5). Write $y=u v$ with $u\in R_i$, $v\in R_k$ by (4). Since $a$ centralizes $u$, the same commutator belongs to $F_k'$. These derived subgroups meet trivially by (2) of Active. This proves the assertion.

We claim
$$
              [A,S]=[A_i,R_j]\le Z,\qquad
                \log_2|A:A\cap J|\le h-1 .                         \tag{6}
$$
For the first assertion $[A_i,R_j]\le A_i\cap J$ since $A_i$ is normal in $T_i$ and $R'\le J$. Every such commutator $[a,y]$ is fixed by $R$. Indeed conjugation by $R$ changes $a$ by a member of $A_i\cap J$, which centralizes $R_j$, and changes $y$ by a member of $J$, which centralizes $A_i$. These changes commute with $[a,y]$ as well. The commutator is fixed by $U_i$ as it lies in $A_i$, proving the claim since $T_i=RU_i$.

For the index assertion, $F$ contains a quaternion subgroup of order eight. In detail $F$ is nonabelian by Lifts, so $V\ne0$ with zero radical for its vector-valued polar form. Choose a cyclic subgroup of order three of $\bar P$ acting nontrivially. Its moving summand on $V$ is orthogonal to the fixed part, hence has a vector of nonzero square, yielding the quaternion subgroup as in Active, §2. Thus any elementary subgroup of $U$ has index at least four. Apply this to $AJ$, using $|U:J|=2^{h+1}$ from (4). This proves (6), in particular $h\ge1$.

## 3. The rank of $S$ is one

The group $S$ centralizes $A'$. To see this, choose an $S$-invariant triple of $P$ by Code, §1 and use the binary spaces for opposite pairs of ternary weights of the triple on $A'$. If $h\le2$, every element of $S$ has displacement rank at most one on $A$ by (6) and the centralization of $A_i\cap J$ just proved. Thus it cannot exchange two distinct weight-pair spaces, which would cost at least two. Any nonzero displacement could therefore be chosen inside a single weight-pair space or the trivial space. This displacement would belong to $A'\cap Z$ by (6) and be centralized by a plane of the triple, contradicting (2).

If $h=3$, take the triple from the order-three layer of an invariant self-centralizing abelian normal subgroup of $P$. Its three signs are independent since $S$ is faithful there by [Elementary, §1](Elementary.md). The element of $S$ inverting the whole triple interchanges the two weights on each nontrivial opposite pair. Such a pair would give the same contradiction to (2). If no such pair occurs, the triple acts trivially on $A'$, and a nonzero $\Sigma$-fixed member exists by the fixed-vector argument, again impossible.

If $h\ge2$, the subgroup $[P,S]$ contains a plane obtained by taking two independent sign lines with nontrivial signs in the faithful order-three layer just used. But $[P,S]$ centralizes $A'$ by the preceding paragraph. A nonzero $\Sigma$-fixed member of $A'$ contradicts (2). Hence
$$
             h=1,\qquad A\le J,\qquad |U:J|=4.                      \tag{7}
$$

If $s=2$, the group $D=[P,S]$ is nontrivial cyclic. Indeed it centralizes $A'$ and so cannot contain a plane, and we use the odd rank-one lemma of [Graph, §3](../../B7/Graph.md). The involution in $S$ inverts $D$ since $D=[D,S]$ and $D$ is cyclic. Thus
$$
                     P=D\rtimes P_0,\qquad P_0=C_P(S)
$$
by coprime action. The order-three subgroup of $D$ is central in $P$, so $P_0$ has elementary rank at most two. Its rank is at least two by projecting an elementary triple modulo $D$. The remaining sign $\beta$ generating $\Sigma/S$ acts by inversion on the top of $P_0\cong P/D$, since there is no trivial sign on the top of $P$. By [Equality, §4](Equality.md) a nonzero member of $A'$ fixed by $\beta$ has a nontrivial stabilizer in $P_0$. It is fixed also by $S$ and by the order-three subgroup of $D$, contradicting (2). Thus only $s=3$ remains.

## 4. Two quaternion planes

Suppose $s=3$. The action of $\Sigma$ on the top of $\bar P=P/C_P(V)$ has at least two different signs. Indeed at least three signs occur on the top of $P$ since they span the dual of $\Sigma$. Any sign missing in the quotient has its whole top summand covered by the kernel $C_P(V)$, by the formula for the Frattini subgroup of a quotient. But
$$
                           [U,C_P(V)]\le A
$$
by $U=F C_U(P)$ and $Z(F)\le A$. If two distinct signs were missing one could apply Lifts, §3 to this pair, choosing the required three-power element with nonzero fixed coordinate inside $C_P(V)$ by coprime lifting. Its commutator subgroup with $U$ would be abelian, impossible. This proves the assertion.

In particular $\bar P$ is noncyclic, so take an elementary plane of it. The faithful action on $V$ requires at least two independent nontrivial weight pairs for this plane. We show that
$$
                  \dim V=4,\qquad |F'|=2 .                          \tag{8}
$$
The image $D_1$ of $F\cap J$ in $V$ is totally singular of codimension two by (5), (7) and $Z(F)\le A$. Take two different nontrivial weight-pair summands $H_1,H_2$, including all multiplicities, and choose a nonzero square $z_2$ on $H_2$ as in Active, §2. For any binary functional $\lambda$ on $F'$ nonzero at $z_2$, the scalar polar form $\lambda\beta$ has rank at most four because $D_1$ is totally singular. Its rank on $H_2$ is at least two by the plane through the chosen vector. We claim $D_1\cap H_1=0$. Indeed the scalar form on $H_1$ has rank at most two by orthogonality. If it has rank two, on the quotient by its radical the order-three action on $H_1$ is still fixed-point-free. Its scalar quadratic form descends there, since on the radical this form is an invariant linear map and hence zero. The three nonzero vectors in the quotient plane have equal nonzero square. Consequently $D_1\cap H_1$ lies in the scalar radical in either rank. This holds for every functional nonzero on $z_2$, which span the full dual, so $D_1\cap H_1$ belongs to the zero radical of the original form. This proves the claim.

Thus $\dim H_1=2$ by the codimension of $D_1$. Similarly $\dim H_2=2$. The intersection of $D_1$ with their sum has dimension at least two and is disjoint from each plane, so is the graph of an isomorphism. The two planes therefore have the same nonzero square value. Any functional nonzero on that value gives rank four on their sum, hence zero polar form on its orthogonal complement. Varying the functional shows this complement is zero by the original zero radical. All squares now lie in the common line, proving (8).

In fact $V=U/A$. For clarity, project $U=F C_U(P)$ to $V$ by killing $C_U(P)$ and taking the canonical map on $F$; this is well defined since the factors commute. The image of $J$ centralizes $D_1$ for the polar form and hence equals $D_1$, a maximal totally isotropic plane. Since $|U:J|=|V:D_1|$, the entire kernel lies in $J$. The kernel centralizes $F$, and it centralizes $J$ since $J$ is elementary. By (5) it therefore lies in $A$. The reverse inclusion follows by the zero radical, as required.

## 5. Two mixed involutions lift

The 3-part of $|\operatorname{GL}_4(2)|$ is nine, so $\bar P$ is the plane just considered. Choose a sign basis on it for the two independent signs from §4. Its two occurring opposite weight pairs are either the two coordinate pairs or the two pairs of full support. The square map on $V$ now takes values in the binary field by (8), and $T$ preserves it. Write $Q$ for this form and $D_0$ for the image of $F\cap R_i$ in $V$. It is a hyperplane since $Z(F)\le J$ and $F\not\le R$. For any $\sigma\in\Sigma$ the function
$$
                  v\longmapsto Q(v^\sigma+v)
$$
is a linear functional, since its polar form is zero by invariance and $\sigma^2=1$. It vanishes on $D_0$ since $\sigma$ lifts to $R$ and $[F\cap R_i,R]\le F\cap J$. Thus all nonzero such functionals coincide. The coordinate case is impossible. Indeed inverting one coordinate alone gives a nonzero functional on the corresponding plane and zero on the other. This is because the centralizer of the cyclic group of order three on a binary plane has odd order, and every nonzero vector in that plane has nonzero square. The other coordinate inversion gives a different functional.

Thus the two pairs have full support. Over $\mathbf F_4$ the four individual weight lines form a regular orbit for the simultaneous two signs. In particular every member $\sigma$ acting nontrivially on the two signs has
$$
                           C_V(\sigma)=[V,\sigma] .
$$
Indeed such an element interchanges two pairs of lines and squares to the identity. This gives the equality also over the binary field.

By [Both](Both.md) there are involutions of $T$ in each of the two mixed types for these two top signs. For either type write $y=u t$ with $t\in T_1$ normalizing $P$ and $u\in U$, in the original notation of Bridge. Then $t^2\in C_U(P)\le A$ by §4, so $uA$ is fixed by $t$ since $y^2=1$. By the last displayed equality conjugation in $U$ puts $y$ in $A t$. Write this conjugate as $a_0 a_1 t$ for $a_0\in C_A(P)$, $a_1\in [A,P]$. Both factors of this coprime decomposition are $t$-invariant. Projecting the square to $C_A(P)$ gives $(a_0 t)^2=1$, since $t^2\in C_A(P)$. Therefore $a_0t$ is an involution in $N_H(P)$ of that very mixed type. The two resulting types are incomparable, contradicting [Lifts, §2](Lifts.md). This proves the theorem.

## 6. Checks and scope

* The initial exclusion for fixed $A$ is used before this proof. All uses of Active, Code, Equality and Field here permit moving $A$. In particular (2) is weaker than pointwise centralizer containment on all of $Z$.
* Pairwise elementary intersections in (4) were not assumed to equal $J$. The conjugation by $F\setminus R$ is needed to prove this. Likewise neither $J$ nor its image $D_1$ has been assumed invariant under $P$.
* The argument for (8) works with a vector-valued square map until its last step. A single scalar form need not be nondegenerate. The use of all functionals nonzero on one given value is essential to control arbitrary multiplicities.
* This result excludes fixed $\Phi(U)$ for the indicated elementary complement after strong embedding and local containment. It gives no contradiction yet for a moving Frattini subgroup and does not prove those two global hypotheses.
