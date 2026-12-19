# Confinement from a normal local component

In case SD let $q\ge7$. Assume (C) in [sd-layer.md](sd-layer.md), the identification of the particular smaller simple SD sections specified in [sd-cover.md](sd-cover.md), and solvability of odd-order subgroups. We prove
$$
                 C_G(b)\le H\quad\text{for every }b\in O\setminus\{1\}.
\tag{14}
$$
In particular no further stationarity or normalizer premise is required **after (C)**. Compare the [stationary confinement theorem](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/CharacterTheory/Semidihedral/StationaryConfinement.lean) and [escaping centralizer argument](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/CharacterTheory/Semidihedral/EscapingCentralizer.lean) in the reference development. We derive the Sylow assertion used here by comparing a normal component with two opposite root subgroups.

## 1. Fixed elements and a decomposition of the odd core

Use the notation of [sd-layer.md §§1–4](sd-layer.md), including
$$
 E=\langle z,y\rangle,\quad t=zy,\qquad
 K=A_i\times T_i,\quad |A_i|=a,\quad |T_i|=k=(q-\delta)/2,\qquad
 i\in\{z,y,t\}.
$$
Here $C_G(E)=E\times K$. The $A_i$ are cyclic, disjoint in pairs, and $a\mid k$. Write $D_i$ for the normal perfect lift of $\operatorname{SL}_2(q)$ in $H_i$ centralizing $O_i$. The possible central kernel of order three at $q=9$ will cause no problem. The field quotient is trivial. The element $w_i\in D_i$ acts on $E^\#$ by the transposition fixing $i$ and on $K$ by fixing $A_i$ and inverting $T_i$.

For $i\ne j$, the projections $A_i\to A_j$ along $T_j$ and $T_i\to T_j$ along $A_j$ are isomorphisms. Indeed $A_i\cap T_j=1$. On that intersection $w_i w_j$ acts by inversion, but its cube centralizes $K$ since $C_G(E)$ is abelian. This proves injectivity for both maps and orders agree.

Let $1\ne b\in A_z$. Write $M=C_G(b)$ and $R=O_{2'}(M)$. Then $D_z,E\le M$, and $z$ is isolated in $M$. If another involution commuting with $z$ were conjugate to it in $M$, then $M$ would cover both local layers, since it already contains $D_z$. This contradicts [sd-cover.md (7)](sd-cover.md), since $b$ is a nontrivial central odd element. Thus [B3.4](../../B3/ZStar.md) gives
$$
                          M=R C_M(z).
\tag{15}
$$
Here and below centrality modulo $R$ gives the factorization by conjugacy of the involution lifts in $\langle z\rangle R$.

The group $C_R(z)$ is contained in $O_z$. Its image modulo $O_z$ is an odd subgroup normalized by $L_z\cong\operatorname{SL}_2(q)$ and contained in $L_z$, hence trivial. For $i=y,t$ we have
$$
                           C_R(i)\le O_i T_i.
$$
Indeed $b$ projects to a nontrivial element of the odd torus modulo $O_i$ by $A_z\cap A_i=1$. Its centralizer in $H_i/O_i$ is the torus of [sd-local.md §1](sd-local.md). Thus $C_R(i)$ is centralized by both $T_i$ and $b$. In particular a nonidentity subgroup of $T_z$ centralizes $C_R(i)$. To see this, the action of $K$ on $C_R(i)$ factors through $K/T_i$ of order $a$ and kills the nontrivial image of $b$. Its restriction to $T_z$ therefore has image of order less than $a\le k$. The kernels for $i=y,t$ on $T_z$ coincide, since $w_z$ interchanges them and inverts $T_z$. This element normalizes $M$ since $D_z$ centralizes $b$.

The three $C_R(i)$ generate $R$. For this elementary fact take the derived series of the solvable odd group $R$. On an abelian factor the four sign projections of $E$ with denominator four give generation by the three fixed subgroups, and every fixed coset has a fixed lift by odd size. The argument lifts successively up the series. Thus a nonidentity subgroup of $T_z$ centralizes $R$, since $T_z$ already centralizes $O_z$. Its normal closure in $D_z$ is all of $D_z$ by the simple projective quotient, the noncentral image of the subgroup, and perfectness. In particular $z$ centralizes $R$, proving $M\le H_z$ by (15).

For any $1\ne c\in A_y$, choose $b\in A_z$ projecting to $c$ along $T_y$. Since $T_y$ centralizes $O_y$, we get
$$
                       C_{O_y}(c)=C_{O_y}(b)\le H_z\cap O_y=A_y .
$$
Consequently each nonidentity member of $A_i$ has centralizer exactly $A_i$ in $O_i$. Moreover $N_{O_z}(A_z)=A_z$ when $a>1$. In this case if $u$ normalizes $A_z$ in $O_z$, then $u^{-1}u^y$ centralizes $A_z$ since $y$ fixes $A_z$ pointwise. Thus it lies in $A_z$, but it is inverted by $y$, giving $u=u^y$.

The group $A_z$ is a Hall subgroup of $O_z$. For each prime divisor $\ell$ of $a$ its Sylow subgroup is Sylow also in $O_z$, since its normalizer there lies in the normalizer of its centralizer $A_z$. A larger $\ell$-group would contradict the normalizer condition. Transfer to each cyclic Sylow subgroup is surjective. Conjugations between nonidentity members must preserve $A_z$ by the centralizer formula, hence act trivially. Thus transfer on the Sylow subgroup itself is the index power. Taking the product of these transfers and its kernel gives
$$
     O_z=B_z\rtimes A_z,\qquad |B_z|=e,\qquad (e,a)=1,
                  \qquad B_z\text{ abelian and inverted by }y .
\tag{16}
$$
The kernel is characteristic as the set of elements of order prime to $a$. Its $y$-fixed subgroup is trivial, so inversion and commutativity follow from the surjectivity of $u\mapsto u^{-1}u^y$. When $a=1$ take $B_z=O_z$ directly. Each element of $O_z$ outside $B_z$ is conjugate into $A_z$. Indeed the $e$ conjugates by $B_z$ of any fixed $c\in A_z^\#$ exhaust its coset by the centralizer formula. It therefore remains to treat elements of $B_z^\#$, and from now on we assume $e>1$. The same descriptions apply at $y$ and $t$, with either other involution inverting the corresponding $B_i$.

## 2. Odd radicals and invariant Sylows

Take any nontrivial subgroup $V\le B_z$, write $M=C_G(V)$ and $R=O_{2'}(M)$. We have
$$
                   C_M(z)=B_zD_z,\qquad
                   M=R D_z,\qquad C_R(z)=B_z,\qquad C_R(E)=1.
\tag{17}
$$
The first equality follows from $H_z=O_z D_z\langle y\rangle$ and (16). No element of $A_z^\#$ centralizes a nontrivial member of $B_z$, and an element of the odd group $A_z$ cannot invert such a member, since its square would fix it. The possible odd central kernel of $D_z$ lies in $B_z$ by inversion in [sd-layer.md §1](sd-layer.md). The group $B_zD_z$ has unique involution $z$ by its image in $L_z$ and the odd kernel centralized by $z$. Thus $z$ is isolated in $M$ and (15) applies. The normal odd subgroup $C_R(z)$ of $B_zD_z$ lies in $B_z$ because $B_zD_z/B_z\cong L_z$. Conversely $B_z C_R(z)/C_R(z)$ is an odd normal subgroup of $M/R$ by (15), hence trivial. This proves (17). Notice that $E$ normalizes $M,R$ even though $y$ does not centralize $V$.

For each odd prime $\ell$ there is a unique $E$-invariant Sylow $\ell$-subgroup $Q$ of $R$. The Sylow set has odd size, giving existence. For two such Sylows their transporter in $R$ is an $E$-stable coset of odd size, hence contains a fixed element, necessarily one by (17). Also $Q$ contains every $E$-invariant $\ell$-subgroup of $R$. To check this, take an $E$-invariant $\ell$-subgroup maximal by inclusion. If it is not Sylow, its normalizer modulo it has nontrivial Sylow $\ell$-subgroups by the normalizer condition. One is $E$-invariant by the odd size of that Sylow set, contradicting maximality on lifting.

The group $D_z$ normalizes $Q$. Indeed the $z$-invariant Sylows are permuted transitively by $C_R(z)=B_z$ by the same transporter argument. The action of $D_z$ commutes with this abelian transitive action, since $D_z$ centralizes $B_z$ and $z$. The centralizer of a transitive abelian permutation group is abelian. To check this, any commuting permutation agrees at one point with a member of the transitive group, hence agrees everywhere. Perfectness therefore makes the $D_z$ action trivial.

For $i=y,t$, the group $C_Q(i)$ is abelian and inverted by $z$, since the common fixed group is trivial. Its intersection with $O_i$ lies in $B_i$ by (16). It is normalized by $T_z$, which induces the entire torus $T_i$ modulo $O_i$ by §1. Its image in $H_i/O_i$ lies in $L_i$ by oddness. We have precisely the following alternatives.
* The image is trivial.
* We have $\delta=1$, $\ell=p$ for $q=p^f$, and the image is a full root subgroup of $\operatorname{SL}_2(q)$, meaning all upper or all lower unipotent matrices in the eigenbasis of the split torus $T_i$.

To prove this, a nonidentity odd semisimple element in the abelian image would put it in the unique torus determined by its eigenline pair. The torus $T_i$ normalizes that pair and, being odd, fixes its two lines individually. Thus the image lies in the torus containing $T_i$, centralized by $z$, contradicting inversion. Otherwise a nontrivial image consists of unipotents and has a unique fixed line, necessarily a rational eigenline for $T_i$. Since $k\ge3$, this requires $\delta=1$. All members are translations along this line. The parameter subgroup is invariant under the squares of $\mathbf F_q^\times$, as these are precisely the conjugation multipliers from the torus of order $k=(q-1)/2$ for $q\equiv3\bmod4$. An additive subgroup containing a nonzero parameter and all its square multiples has size at least $(q+1)/2>q/p$, hence is the full field.

In this second case $D_i\cong\operatorname{SL}_2(q)$ since the exceptional kernel at $q=9$ is excluded by the sign. The actual root subgroup $U_{i,z}\le D_i$ lies in $C_Q(i)$. Indeed $T_z\le A_i T_i$ centralizes $B_i$ only up to the $A_i$ action, so lifting just by projection would require care. Instead take a member of $C_Q(i)$ over a nonzero translation. In $H_i$ it is a product of an element of $B_i$ and its lift in the root subgroup, since the projection to $O_i/B_i$ in $O_i D_i$ is fixed by $z$ and the member is inverted. **When $V$ is characteristic in $B_z$**, all of $K$ normalizes $M,R,Q$, so commutation with $T_i$ isolates the translation factor. The resulting commutators give the full root subgroup. **When $\ell\nmid e$**, the $B_i$ factor is automatically trivial by its order and commutation with the root subgroup. These are the only two situations where the lift is used. In both we therefore obtain
$$
                  C_Q(i)=(B_i\cap Q)\times U_{i,z},
\tag{18}
$$
with the convention $U_{i,z}=1$ in the first alternative. The subscript $z$ refers to the centralizer under consideration. The two choices $i=y,t$ are interchanged by $w_z$.

## 3. Stationarity at every prime of the inverted part

Fix a prime $\ell\mid e$. Write $P_i$ for the Sylow $\ell$-subgroup of the abelian group $B_i$. Take $V=P_z$ in §2 and write $R_z,Q_z$ for $R,Q$, with their conjugates at $y,t$. These choices are equivariant under $N_G(E)$ by characteristicity and uniqueness. We prove
$$
                           Q_z=P_z .
\tag{19}
$$
In this situation $P_z\le Z(Q_z)$ and $C_{Q_z}(z)=P_z$ by (17). Hence $Q_z/P_z$ is abelian and inverted by $z$, the fixed cosets lifting by odd size. In particular $Q_z'\le P_z$.

Define
$$
                    W_y=C_{P_y}(P_z)=B_y\cap Q_z .
$$
For the equality, any member of $C_{P_y}(P_z)$ belongs to $C_G(P_z)$ and is inverted by $z$, which is central modulo $R_z$. It thus belongs to $R_z$ and the entire centralizer lies in $Q_z$ by its $E$-invariance. The converse is immediate. Further $W_y=C_{P_y}(P_t)$, since $w_y$ centralizes $B_y$ and interchanges $P_z,P_t$. Define $W_z,W_t$ by permutation of the letters. These three subgroups commute in pairs, and their product $W$ is normalized by $E$.

If no root occurs in (18), generation by the three fixed subgroups gives $Q_z=P_z W_y W_t$. Then $[Q_z,z]=W_y W_t$ is normalized by $D_z$ and $W_z$ is centralized by $D_z$. If roots occur, the root $U_{z,y}\le D_z\cap Q_y$ centralizes $W_z,W_y$. Furthermore
$$
                         [U_{z,y}, W_t]\le P_y\cap Q_z=W_y .
$$
Indeed both factors belong to $Q_y$, whose derived subgroup lies in $P_y$, while $W_t\le Q_z$ and $D_z$ normalizes $Q_z$. Thus $U_{z,y}$ normalizes $W$, and likewise $U_{z,t}$. These are opposite roots since $w_z$ takes one to the other by swapping the two eigenlines of $T_z$. They generate $D_z$ by elementary row reduction. Thus in either case $D_z$ normalizes $W$, and the same holds at $y,t$. If $W\ne1$, the proper normalizer $N_G(W)$ has nontrivial odd core and covers both layers at $z,y$, contrary to [sd-cover.md (7)](sd-cover.md). Hence $W=1$.

It remains to exclude the root case with $W=1$. Then $Q_z\cap Q_y=1$. This intersection is $E$-invariant, and its three fixed groups are trivial. At $z$ and $y$ use (18) and $P_i\cap D_i=1$ in this sign, while at $t$ use that $U_{t,z},U_{t,y}$ are opposite roots. Thus the two root subgroups
$$
                U=U_{z,y}\le D_z\cap Q_y,\qquad
                U'=U_{y,z}\le D_y\cap Q_z
$$
commute, since their commutator lies in both $Q_z,Q_y$. Put $F=C_G(U U')$. It contains $P_z,P_y$ since each centralizes its own component and the other root in its corresponding Sylow group.

Here are details of the common centralizer calculation that will also be useful in §4. The group $F$ is normalized by $E,K,w_t$, with $w_t$ interchanging $U,U'$. For a full root $U\le D_z$ as here,
$$
                     C_{H_z}(U)=O_z\times\langle z\rangle U .
\tag{20}
$$
Indeed inside $\operatorname{SL}_2(q)$ the centralizer is the signed translations by the two-by-two matrix calculation. No element in the other determinant class centralizes the translation group since its projective centralizer consists only of translations. The Sylow order at two in $C_G(U)$ is therefore two. In a Sylow subgroup containing $z$ a central involution must belong to (20), so equals $z$, and the entire Sylow then lies in (20). If $F$ had even order an $E$-invariant Sylow subgroup of order two would exist by odd size of the Sylow set. Its involution would centralize $E$, hence lie in $E$, impossible since $y,t$ invert $U$ and $z$ inverts $U'$. Thus $F$ is odd.

We have $C_F(E)=1$, since its members lie in $K$ and centralize $U,U'$, with kernels on these two groups respectively $A_z,A_y$. Hence $C_F(t)$ is abelian and inverted by $z$. Its image modulo $O_t$ is normalized by $T_t,w_t$ and must be trivial by the torus calculation of §2, since the swap preserves neither root. Consequently $C_F(t)\le B_t$. But $B_t$ need not centralize the opposite root to $U$ in $D_z$ in this prime-specific argument. For members of $P_t$ this centralization does hold, since $U_{z,t}\le Q_t$ centralizes $P_t$. Thus $C_{P_t}(U)=1$, by generation of $D_z$ by the two roots and inversion of $P_t$ by $z$. In particular $|C_F(t)|$ is prime to $\ell$.

Take the unique $E$-invariant Sylow $\ell$-subgroup of $F$ as in §2. It contains both $P_z,P_y$, and $t$ acts fixed-point-freely on it. This Sylow is abelian, giving $W_y=P_y\ne1$, a contradiction. This proves (19).

## 4. Centralizers of individual inverted elements

Take $b\in B_z^\#$ and use §2 with $V=\langle b\rangle$. For every $\ell\mid e$ the $E$-invariant Sylow $\ell$-subgroup $Q$ of $R$ equals $P_z$ in the notation for that prime in §3. Suppose $Q>P_z$. Then $N_Q(P_z)>P_z$ by the normalizer condition. As $C_Q(z)=P_z$, some $u\in N_Q(P_z)$ has $u^{-1}u^z\ne1$. This commutator centralizes $P_z$ since $z$ centralizes $P_z$ and $u$ normalizes it. It is inverted by $z$, so belongs to the odd core of $C_G(P_z)$ by (17). The subgroup generated by all such commutators for $u\in N_Q(P_z)$ is an $E$-invariant $\ell$-subgroup in that odd core. By (19) it lies in $P_z$, impossible for a nonidentity inverted member. This proves the assertion. In particular
$$
        C_{B_y}(b)=1\quad\text{whenever } b\in B_z^\# .
\tag{21}
$$
Indeed the centralizer is $E$-invariant and lies in $R$ by inversion under $z$. Each primary subgroup lies in the corresponding $P_z$, and $B_y\cap B_z=1$. By conjugacy (21) holds for every ordered pair of distinct letters.

If $R>B_z$, some prime $\ell\nmid e$ divides $|R|$. Take its nontrivial $E$-invariant Sylow $Q_z$. Its $z$-fixed subgroup is trivial by (17). Thus it is abelian and inverted by $z$. By generation from fixed subgroups, (18) and the action of $w_z$, both $U_{y,z},U_{t,z}$ occur and $\ell=p\nmid e$, with $\delta=1$. Take $b_y=b^{w_t}$, and $Q_y=Q_z^{w_t}$ for the centralizer of $b_y$. The element $w_t^2=t$ inverts $b$ and preserves $Q_z$, so $w_t$ interchanges the two Sylow subgroups. The intersection $Q_z\cap Q_y$ is trivial as before, since the only possibly common fixed groups are at $t$, where the roots are opposite by $w_t$. Thus $U=U_{z,y}$ and $U'=U_{y,z}$ commute and $F=C_G(U U')$ contains $b,b_y$.

The calculation through (20) still gives odd $F$, $C_F(E)=1$ and $C_F(t)\le B_t$. Indeed $K$ normalizes the two individual root subgroups directly. Neither $K$-invariance of $\langle b\rangle$ nor a choice of $b_t$ is needed. Further $C_F(z)\le B_z U$ by (20) and inversion by $y$, since $O_z/B_z$ is fixed by $y$. Likewise $C_F(y)\le B_y U'$.

Put $V_0=U U'\le Z(F)$ and $\bar F=F/V_0$. Then $C_{\bar F}(E)=1$ by fixed-coset lifting. Each $C_{\bar F}(i)$ lifts to members of $B_i\cap F$ by the preceding paragraph and fixed-coset lifting for $i$. The images of $b,b_y$ are nonidentity because $p\nmid e$. No two nonidentity members from different fixed groups in $\bar F$ can commute. Otherwise their lifts in $B_i,B_j$ commute modulo the central $p$-group $V_0$. Their commutator has order dividing the orders of the lifts by centrality, so is trivial by $p\nmid e$, contrary to (21).

This last situation is impossible for the solvable odd group $\bar F$. Take its last nontrivial derived subgroup $L$, abelian and $E$-invariant. It is generated by its three fixed groups. Only one of them can be nontrivial by the preceding paragraph, so one involution $i$ centralizes $L$. On another nontrivial fixed group $C_{\bar F}(j)$, such a group existing since the images of $b,b_y$ survive, $i$ acts by inversion. Its conjugation action on $L$ is therefore equal to the inverse action, hence trivial by odd order. This gives commuting nonidentity members from two different fixed groups, the final contradiction.

We have proved $R=B_z$. Equation (17) gives $C_G(b)\le H_z$, finishing (14) by the conjugacy statement after (16).

Every Sylow and transporter choice here is a subgroup or coset in the input table. The few derived series have length bounded by the table order, the split-torus calculations take place in the already available field of size $q$, and all odd solvability uses are on proper subgroups or their quotients. The only SD descent is the one identified in [sd-cover.md](sd-cover.md).
