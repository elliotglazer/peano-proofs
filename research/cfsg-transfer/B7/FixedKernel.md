# Iterating the central-commutator obstruction

Assume [Shears.md](Shears.md), in particular the exceptional uniqueness clause with $[U,A]\ne1$. Write
$$
     P_A^*=\langle T\in A^G:[T,A]=1\rangle,\qquad N_A=C_Q(P_A^*).
$$
The star distinguishes this 2-group from the Sylow $p$-subgroup denoted by $P$ in earlier notes. Both groups are normal in $M$, by (1) of Shears.md and conjugation. We prove an extension that works with arbitrary targets fixed by the plane.

**Theorem.** Let $W\triangleleft M$ be contained in $Q$ and centralized pointwise by $U$. If $W\le N_A$, then
$$
                  Z=\{j\in Q:[j,Q]\le W\}\ \le N_A .                   \tag{1}
$$
Thus the entire largest normal subgroup of $M$ inside $Q$ fixed by $U$ lies in $N_A$, and so does the preimage of the center modulo that subgroup.

We give a proof tracking the changes needed in Shears.md. In particular the action of $Q$ on $W$ may be nontrivial. The proof does not assume $W$ abelian, elementary, or central. Subscripts on $P^*,N,W,Z$ or other $M$-invariant groups denote transport to the corresponding conjugate $T$ of $A$.

## 1. The action of a possible moving element

The case $W=1$ is immediate from centrality of $Z(Q)$ and $P_A^*\le Q$. So assume $W\ne1$. Each nonidentity member of $W$ has centralizer contained in $M$ by uniqueness with $U$ (use the characteristic involution for a member of larger order). Distinct conjugates of $W$ intersect trivially, since a common nonidentity element would have centralizer containing $U$ and contained in the other 2-local. This violates the plane test of [ClauseB.md, §4](ClauseB.md). In particular the elementary subgroup
$$
                         W_0=\Omega_1(Z(W))
$$
has normalizer $M$ and its conjugates label the conjugates of $A$ without ambiguity.

For distinct commuting conjugates $A,D$, we have $N_A\le Q_D$ and $N_D\le Q$ by definition and $C_G(D)=Q_D$. Moreover
$$
                        W\cap N_D=1,\qquad [W,N_D]=1.                 \tag{2}
$$
Indeed a common nonidentity element would put $P_D^*$ in $M$ by the centralizer just proved. This is impossible since some conjugate commuting with $D$ does not commute with $A$, by [Shears.md, §1](Shears.md). The second assertion follows since the commutator belongs to both groups by normality in $Q,Q_D$ respectively. In particular $W$ and $W_D$ commute.

Suppose (1) fails. As in [Shears.md, §2](Shears.md) use $Z/W$ and choose one of
$$
                      J_1=C_Z(U),\qquad J_2=[Z,U]W
$$
which does not centralize all neighbors. Both are normal in $M$ since $[Z,Q]\le W$, and $J_2/W$ has no nonzero quotient with trivial $U$-action. Write $J$ for the chosen subgroup. Take a distinct commuting conjugate $D$ and $j\in J$ with $[D,j]\ne1$. Since $[D,j]\le W$ and $W\cap D=1$ by (2), this says exactly that $j$ does not normalize $D$.

The homomorphism $W_D\to W$ given by $w\mapsto[w,j]$ is injective. The homomorphism property follows from (2), and a nonidentity element of its kernel would lie in both $W_D$ and $W_D^j$, which are distinct by the normalizer test. Its image is all of $W$ by equal orders. In fact $W$ is abelian. Both $W_D$ and $W_D^j$ centralize $W$, since $j\in Q$ normalizes $W$. Thus the entire image is in $Z(W)$. From now on $W_0=\Omega_1(W)$. Put $W_{0,D}=\Omega_1(W_D)$, and similarly for other subscripts.

The automorphism $\alpha$ of $W$ induced by $j$ is inversion. Indeed the map for $j^2$ on $W_D$ is $(1+\alpha)$ times the preceding isomorphism, using additive notation in $W$. It cannot be injective since $\alpha$ has a nonzero fixed vector on $W_0$ by 2-group action. Thus $j^2$ normalizes $D$ by the same intersection test and its map on $W_D$ is zero, giving $\alpha=-1$. The argument holds for every member of $J$ moving $D$. Multiplication by one of them shows that every member of $J$ normalizing $D$ centralizes $W$. Such a member also centralizes $W_D$, since it normalizes $W_D$ and its commutators there lie in $W$. Consequently all of $J$ centralizes $W_0$. We have proved
$$
      j\notin M_D\quad\Longrightarrow\quad
      (j-1):W_{0,D}\longrightarrow W_0
                  \text{ is an isomorphism}.                            \tag{3}
$$
Here and below the notation $j-1$ on a commuting elementary subgroup denotes the difference of the induced linear action with the identity. This implication and its zero alternative hold at every distinct commuting pair and every conjugate of $J$ at that pair.

## 2. Two elementary facts about the enlarged groups

Set $B_A=A W$ and $B_D=D W_D$. They are abelian. They commute with one another by (2) and $W\le N_A$, $W_D\le N_D$. Put $W_a=A\cap W$. This is nontrivial since $W\ne1$ is normal in $Q$ and the fixed subgroup of $Q$ on $W$ is nontrivial. The quotient $B_A/W\cong A/W_a$ has nontrivial $U$-action, since $U$ fixes $W_a$ and has odd order. Its kernel in $M$ is $Q$ by the argument for (6) of Shears.md.

First suppose $I\le B_A$ is a complement to $W$, so $B_A=I\times W$. Then $I$ is elementary abelian and nontrivial. For $H=C_G(I)$,
$$
             H\cap M=S_A=C_Q(I)\in\mathrm{Syl}_2(H),\qquad
             P_A^*\le S_A .                                             \tag{4}
$$
Indeed the pointwise centralizer in $M$ acts trivially on $B_A/W$. Also $P_A^*$ centralizes $B_A$ by hypothesis. If $h$ normalizes $S_A$, then $P_A^*\le S_A=S_A^h\le Q^h$. This puts $A$ in $Q^h$, so $A$ and $A^h$ commute, and puts every neighbor of $A$ in $Q^h$ as well. The neighbor argument in Shears.md, §1 forces $A=A^h$. Thus $N_H(S_A)=S_A$, giving (4) by the normalizer condition.

Since $H$ is the centralizer of a nontrivial elementary 2-group, it has characteristic two under the hypotheses here. To justify the centralizer version from the normalizer version, a normal subgroup $Y$ of a characteristic-two group $X$ has characteristic two. Indeed put $R=O_2(X)$, $F=R\cap Y=O_2(Y)$ and $C=C_Y(F)\lhd X$. Then $[C,R]\le C\cap R=Z(F)$. All members of $C$ act trivially on $R/Z(F)$ and fix $Z(F)$ pointwise. This action group is a 2-group since the differences give maps into the abelian 2-group $Z(F)$ under pointwise multiplication. The kernel lies in $C_X(R)\le R$, so $C$ is a normal 2-subgroup of $Y$ and $C\le F$. Apply this to $Y=C_G(I)\lhd N_G(I)$.

Thus $A$ centralizes $O_2(H)\le S_A\le Q$ and lies in $O_2(H)$. The same applies at every $T$ admitting this $I$ as a complement in $B_T$. In particular all members of $\mathcal T=A^H$ commute pairwise. If $I$ is also a complement at $D$, then $D\in\mathcal T$. Indeed $S_D=C_{Q_D}(I)$ is Sylow by the same proof, so $S_D=S_A^h$ and $P_D^*\le Q^h$ forces $D=A^h$ as above. The point stabilizer of $T$ in $H$ is $S_T$.

Second, consider any distinct commuting pair at which $J$ and $J_D$ both move the opposite group. On
$$
                            V_0=W_0\oplus W_{0,D}
$$
their actions consist of upper and lower shears respectively, by (3). Every nonidentity parameter is invertible. If $x,y$ are two opposite nonidentity shears, their product has odd order. Here we need an argument which does not require $Q$ to fix $W_0$ pointwise.

In the dihedral group generated by $x,y$, conjugate $x$ to $x'$ in a common Sylow 2-subgroup with $y$. They have a common nonzero fixed vector by 2-group action. Their fixed spaces within $V_0$ are conjugates of $W_0$, which are disjoint except for zero when distinct. Thus their fixed spaces agree. A lift of the conjugator carries $W_0$ to $W_{0,D}$, hence carries $J$ to $J_D$. Therefore $x',y$ are in the same group of shears. If $x'\ne y$, the nonidentity product $x'y$ is an involution in the cyclic rotation subgroup, hence central in the dihedral group. Its fixed space is $W_{0,D}$ by (3). This would be preserved by $x$, an impossibility. Thus $x'=y$, which implies $xy$ has odd order by the dihedral conjugation formula. In particular there is an element in $\langle J,J_D\rangle$ interchanging $W_0,W_{0,D}$ and hence $A,D$, using the involution interchanging two reflections of an odd polygon.

## 3. Ruling out a two-way action

Assume for now that $J_D$ moves $A$. Set $H_1=\langle J,J_D\rangle$. This group preserves $B_A B_D$ and acts trivially modulo $W W_D$. Indeed $J$ fixes $A$, normalizes $W$ and has commutators in $W$ on $B_D\le Q$, and likewise on the opposite side. Since $H_1$ interchanges $B_A$ and $B_D$ by §2, we have $B_A W_D=B_D W$. Consequently
$$
                      I=B_A\cap B_D,\qquad
                      B_A=I\times W,\quad B_D=I\times W_D .            \tag{5}
$$
For example an element of $B_A$ written in $B_D W$ has its $B_D$-factor in $I$. Also $W\cap B_D=1$ by (2) since $B_D\le N_D$. Here $D\le N_D$ follows directly from the definition of the neighbors. Each member of $I$ in $A W$ has its $W$-component in $W_0$ since $I$ is elementary. Thus $J$ centralizes $I$, and likewise $J_D$ does. We can apply (4) to $H=C_G(I)$.

Take
$$
                    E=\langle W_{0,T}:T\in\mathcal T\rangle
$$
with $\mathcal T=A^H$ as in §2. The groups $W_T$ commute pairwise by (2), so $E$ is elementary abelian and contained in every $Q_T$ for $T\in\mathcal T$. Use bars for the image of $H$ on $E$. The stabilizer of $W_{0,T}$ in $H$ is $S_T$, and $\bar J_T$ is central in $\bar S_T$ since $[J_T,S_T]\le W_T$ centralizes $E$. Each nonidentity $x\in\bar J_T$ has image $(x-1)E=W_{0,T}$ by (3), since $E$ is generated by the displayed subspaces. The restriction of the difference to another subspace is zero or an isomorphism.

The following gives the precise replacements for the action calculations of [Shears.md, §§3–6](Shears.md).

1. For nonidentity $x\in\bar J$, $y\in\bar J_D$ acting nontrivially on the opposite subspaces, the representation of $\langle x,y\rangle$ on $V_0$ is faithful. The rest of $E$ is a common fixed complement, by the direct sum with the common kernel in Shears.md, §3. Thus $xy$ has odd order by §2 here. If $x$ moves $W_{0,D}$ then it cannot commute with any nonidentity $y\in\bar J_D$ by the disjoint image argument there. Each such $y$ must move $W_0$, since otherwise it lies in $\bar S_A$, centralizing $x$. Therefore all members of $\bar J$ moving $W_{0,D}$ are conjugate via a fixed $y$, and the conjugator belongs to $\bar S_A$. As this centralizes $\bar J$, they coincide. Multiplying by a member fixing $W_{0,D}$ proves $|\bar J|=2$. Conjugacy gives the same for every $\bar J_T$. Write $x_T$ for its unique nonidentity element. Then $C_{\bar H}(x_T)=\bar S_T$ since the centralizer preserves its image. As before two noncommuting members have product of odd order.

2. Let $J_T^0$ be the kernel on $E$. For a noncommuting pair $x_T,x_S$, $J_T^0$ lies in $Q_S$ and centralizes $W_S$. Indeed it normalizes $W_{0,S}$ and thus $S$ as a conjugate of $A$, so the zero alternative of (3) applies. The homomorphism on $J_T^0$ taking commutators with a member of $J_S-J_S^0$ has values in $W_S$ by $[J_S,Q_S]\le W_S$. It is a homomorphism because $J_T^0$ centralizes $W_S$. Its restriction to $W_T$ is an isomorphism, by the full-group calculation of §1. But $(J_T^0)'\le W_T$, so $J_T^0$ is abelian. The index-two argument using $P_0$ in Shears.md, §4 now makes $J_T$ abelian. In particular inversion on $W_T$ by a moving member of $J_T$ is trivial, so $W_T=W_{0,T}$.

3. We can now use the common-subgroup calculation of [Shears.md, (8)](Shears.md). Explicitly, $[J_T^0,J_S^0]\le W_T\cap W_S=1$, and the kernel of the homomorphism in step 2 is fixed pointwise by $J_T,J_S$. Conjugating one into the other inside their generated group identifies this kernel with $V_{TS}=J_T\cap J_S$. Thus $J_T^0=W_T\times V_{TS}$ and $J_S^0=W_S\times V_{TS}$. For $J=J_1$ the intersection is trivial by the plane test, giving the impossible $P_0$-invariant quotient $J/W$ of order two.

   Take $J=J_2$. Suppose $x_A,x_T$ are distinct commuting members of the class. We prove $J_A^0=J_T^0$ with a modification of [Shears.md, (9)](Shears.md) accounting for the possible nontrivial action of $Q$ on $W$. Commutation is an equivalence relation on the class by step 1, so $x_D$ does not commute with $x_T$. Also $[J,J_T]\le W\cap W_T=1$, since the mutual centralizer condition on $x_A,x_T$ puts $J\le S_T$ and $J_T\le S_A$. Thus $V_{AD}=V_{TD}$ by the common-kernel description above. For $q\in S_A$ the same argument gives $V_{AD}^q=V_{A,D^q}=V_{T,D^q}\le J_T^0$.

   Put $K=[Q,U]$. It centralizes $W$ since $W$ is normal in $Q$ and fixed by $U$. It also centralizes $A$, hence $K\le S_A$. Therefore
   $$
                   [J_A^0,K]=[V_{AD},K]\le W\cap J_T^0 .
   $$
   The right side is fixed by $U$. As $J/W$ has no trivial quotient of order two, some $U$-conjugate of the index-two subgroup $J_A^0$ is different. Since $K$ is $U$-invariant, this gives $[J,K]\le W\cap J_T^0$.

   Write $J'_{\!U}=[Z,U]$, so $J=J'_{\!U}W$. We claim that $J'_{\!U}$ centralizes $C_Q(U)$. Indeed for $z\in Z$ and $c\in C_Q(U)$ one has $[z^u,c]=[z,c]$ since the commutator belongs to $W$. Thus $(z^u)^c=z^u[z,c]$ and $z^c=z[z,c]$ imply that $z^u z^{-1}$ centralizes $c$. These left differences generate $[Z,U]$ by replacing $z$ with its inverse. Also $Q=C_Q(U)K$ by fixed-coset lifting. Writing the fixed factor first now gives $[J'_{\!U},Q]\le W\cap J_T^0$. Since $[J'_{\!U},W_D]=W$ by §1 and $[W,W_D]=1$, it follows that $W\le J_T^0$. We obtain $J_A^0=J_T^0$ by the common subgroup and equal orders.

4. With such a commuting pair, use $P_A^*,P_T^*$ in place of $Q,Q_T$ on $W\oplus W_T$. They lie in $H$ by (4) and centralize their own summands by hypothesis. The opposite summands lie in $J_A^0=J_T^0$, so the maps are shears with parameters into the indicated targets. Each nonzero parameter is invertible by trivial intersection of distinct conjugates of $W$. The kernel in $P_A^*$ is $P_A^*\cap Q_T$, since the stabilizer of $W_T$ in $H$ is $S_T$. Its index is at least $2^r$ by the witness $D'$ in the proof of [Shears.md, (3)](Shears.md), which lies in $P_A^*$. Here $r\ge3$ is the minimum codimension for the original group $A$. The same holds in the other direction.

   The dihedral proof of §2 applies to these shear groups as well, using the transported subgroups $P_A^*,P_T^*$ in the conjugation step. All nonidentity upper shears are conjugate via one lower shear, inside the stabilizer of the first summand. This stabilizer lifts into the 2-group $S_A$ and normalizes the upper shear group since $P_A^*\lhd M$. Transitivity on the odd number of nonidentity upper shears therefore forces one, contrary to the index bound.

5. Thus $x_A$ has no distinct commuting conjugate. Apply [B3's isolated-involution theorem](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B3/ZStar.md) to $\bar H$ as in Shears.md, §6. It yields an abelian odd normal subgroup $L$ inverted by $x_A$, with $\bar H=L\bar S_A$ and $L\ne1$. A nontrivial weight $\lambda$ of $L$ on $E$ is faithful by the same argument with $v+x_Av\in W$ and the disjoint conjugates of $W$. This time use $\overline{P_A^*}$, which fixes $W$ pointwise, for the action on $\{\lambda,\lambda^{-1}\}$. Its kernel centralizes $L$ and fixes $W$ pointwise, so fixes all $L$-conjugates of $W$ pointwise. They generate $E$, since $\bar S_A$ stabilizes $W$. Thus $|\overline{P_A^*}|\le2$, again contradicting the index bound since the kernel on $E$ in $P_A^*$ lies in $S_D$.

This excludes a two-way action.

## 4. Ruling out the remaining action

Return to $j\in J$ moving $D$. Use $I_0=C_{B_D}(j)$. The map $b\mapsto[b,j]$ on $B_D\le Q$ takes values in $W$, and is a homomorphism since $B_D$ centralizes $W$. Its restriction to $W_D$ is an isomorphism by §1. Thus $B_D=I_0\times W_D$ and $j\in H_0=C_G(I_0)$. Apply §2 at $D$. We get a pairwise commuting family $\mathcal S=D^{H_0}$ and the stabilizer $S_D=C_{Q_D}(I_0)$ is Sylow in $H_0$.

We have $W\le W_D W_D^j$, so every member $T$ of $\mathcal S$ centralizes $W$ since $D,D^j\in\mathcal S$. Hence $T\le M$, so $T\le Q$ by (1) of Shears.md. Also $W_T\le Q$ by mutual containment for distinct neighbors and by definition if $T=A$. Put $E_0=\langle W_{0,T}:T\in\mathcal S\rangle$, an elementary abelian group. We have $W_0\le E_0$ by (3). By $H_0$-invariance, for every $B\in A^{H_0}$ all $W_T$ for $T\in\mathcal S$ lie in $Q_B$ and $W_{0,B}\le E_0$. Two members $B,C$ of this second orbit commute since $B$ centralizes $W_{0,C}\le Q_B$ and hence $B\le M_C$.

Use the graph of [Shears.md, §7](Shears.md) with vertices $(B,x)=(A^h,j^h)$ for $h\in H_0$ and arrows when the next vertex moves $W_{0,B}$. There are no loops by §1. There are no opposite arrows by §3 and the equivalence of moving $W_{0,B}$ and moving $B$ for these conjugated elements. Each arrow gives an isomorphism on the indicated elementary spaces by (3). The shortest-cycle contraction of Shears.md applies verbatim, so transitivity forces no arrows.

On $E_0$ the differences of the vertex elements thus kill one another's images and their own, and the induced group they generate is a normal elementary abelian 2-subgroup of the image of $H_0$. This subgroup lies in the image of $S_D$, so every vertex stabilizes $W_{0,D}$. Since $B,D$ commute for each vertex $(B,x)$, (3) and its zero alternative show that $x$ fixes $W_{0,D}$ pointwise, including when $B=D$ by §1. This contradicts the original choice of $j$. The proof of (1) is complete.

## 5. Iteration

Let $F_0=1$. Given $F_i$ normal in $M$, fixed by $U$ and contained in $N_A$, write
$$
        Z_i=\{j\in Q:[j,Q]\le F_i\},\qquad F_{i+1}=C_{Z_i}(U).
$$
By (1), $Z_i\le N_A$. The next $F_{i+1}$ is normal in $M$ since it contains $F_i$, its commutators with $Q$ lie in $F_i$ and $B$ normalizes $U,Z_i$. The sequence stabilizes in at most $\log_2|Q|+1$ steps. Write $F$ for its last value.

Every $M$-normal subgroup $R\le Q$ centralized by $U$ is contained in $F$. Otherwise $RF/F$ is nontrivial normal in $Q/F$, so meets the center nontrivially by 2-group action. A representative in $R$ then lies in the next $F_i$ by definition, contrary to stationarity. Equivalently $F=C_Q(U)\cap C_Q([Q,U])$. Indeed every normal subgroup fixed by $U$ centralizes $[Q,U]$, by comparing the actions of $q$ and $q^u$ on it. Conversely the displayed intersection is normalized by $B$ and by $Q=C_Q(U)[Q,U]$. Thus $F\le N_A$ and the preimage of $Z(Q/F)$ lies in $N_A$ by (1).

In particular if a member $R$ of the lower exponent-two central series of $Q$ is the last on which $U$ acts nontrivially, its successor $R^2[R,Q]$ lies in $F$, so $R\le N_A$. This is a restriction on arbitrary higher-class examples. It does not prove that $U$ acts trivially on earlier terms. All groups, graph vertices and linear actions in this proof are finite lists as in Shears.md. The iteration length and the dihedral and kernel computations are bounded by the input order in the $I\Sigma_1$ paper interpretation.
