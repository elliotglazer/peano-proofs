# The exceptional line at local rank three

This is a proof in the finite-table interpretation. It extends the two arguments for the larger rank in [ActiveClosure](../../HighRank/large/ActiveClosure.md) and [InactiveGap](../../HighRank/large/InactiveGap.md). The hypotheses at rank three, the lower bounds on binary displacements, and the terminal torus tests differ. The argument for an inactive centre uses no lower bound of two on the dimension of the minus space of a field involution.

## 1. Statement

**Theorem B.** Suppose $G$ is finite nonabelian simple, of characteristic two type, with $e_3(G)\le3$, no strongly embedded subgroup at two, and $K_C(G)$. Here $e_3$ denotes maximum elementary 3-rank over full 2-locals. Suppose $p\ge5$, $P\in\operatorname{Syl}_p(G)$ has elementary rank three, $M$ is a maximal 2-local, $\Gamma_{P,2}\le M$, and
$$
 H\text{ a 2-local},\qquad r_p(H\cap M)\ge2
                  \quad\Longrightarrow\quad H\le M. \tag{1}
$$
Then [rankThreeClauseB](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Open/RankThreeDefs.lean) at $M,P,p$ is impossible.

Use the notation and hypotheses of [B7 ClauseB, §§1–2](../../B7/ClauseB.md) for the contrary configuration. In particular $M$ is solvable, $P_0$ is a weakly closed line, $L=E(C_G(P_0))\simeq\mathrm{PSL}_2(p^m)$ for $m\ge2$ escapes $M$, and every other line of $P$ has its normalizer in $M$. For $Q=O_2(M)$, $B=N_M(P_0)$ and $V_L=C_G(L)$ we have the Frobenius product
$$
 O_{p'}(M)V_L=QV_L,\quad Q\cap V_L=1,\qquad
                C_Q(v)=1\quad(1\ne v\in V_L).
$$
Here the whole centralizer acts freely. The conclusion is an exclusion with these premises. This does not assert that (1) or any of the line hypotheses follows from the weak core condition.

### Local data

We record how the input to the binary action is obtained. Weak closure makes $P_0$ central in $P$. The intersection $U=P\cap L$ is Sylow in the normal subgroup $L$ of $C_G(P_0)$, and $P_0\le V_L$ is disjoint from $L$. Thus $m=2$ by rank. Put $q=p^2$ and $N=(q-1)/2$. In particular $N_G(U)\le M$ and $V_L\le M$. By [B7 ClauseB, (1)–(2)](../../B7/ClauseB.md),
$$
 \begin{gathered}
 U=(\mathbf F_q,+),\qquad P=U\times(P\cap V_L)\ \text{abelian},
 \qquad E=\Omega_1 P=U\times P_0,\\
 M=Q\rtimes B,\qquad N_G(P_0)=LB,\qquad
 L\cap M=N_L(U)\le B,\qquad
 \ker(B\to\mathrm{GL}(U))=U\times V_L . \tag{2}
 \end{gathered}
$$
Indeed normalizing $U,L$ normalizes the multiplications by squares induced by $N_L(U)$, and these generate the field algebra as $N>p-1$. Thus the action embeds modulo its kernel in $\Gamma L_1(q)$ of order $2(q-1)$, prime to $p$. The action of $P$ on $U$ is trivial. The kernel calculation uses the projective line, where the permutations centralizing translations and fixing infinity are translations. The splitting in (2) uses solvability to put $M=O_{p'}(M)N_M(P)$, weak closure, the Frobenius product, and $V_L\le B$ as proved in that reference. In particular $V_L$ is odd, has cyclic Sylow subgroups, and its elements of prime order centralize $P_0$ by the argument there using the cyclic Fitting subgroup.

Write
$$
 A=\Omega_1 Z(Q),\quad k=\dim_{\mathbf F_2} A,\qquad d=\operatorname{ord}_p(2).
$$
Each elementary section of a 2-subgroup of $M/Q$ has rank at most **two**, by the odd kernel in (2) and the cyclic subgroup of index two in the semilinear group. We have $d\mid k$ and $k\ge d\ge3$, since $P_0$ acts freely on $A^\#=A\setminus\{1\}$. By maximality $N_G(A)=N_G(Q)=M$. Use right conjugation. For a conjugate $D=A^g$, subscript $D$ transports $Q,M$ to $Q_D,M_D$. These groups depend only on $D$.

Two observations will be used repeatedly.

* For distinct commuting labels $A,D$ one has
  $$
                         p\nmid |M\cap M_D| . \tag{3}
  $$
  Indeed [B7 ClauseB, §4](../../B7/ClauseB.md) puts any shared line, after conjugation by $M$, at $P_0$ and gives $D\in A^L$. To recall the line test, a line $Y\le P$ other than $P_0$ in $M^g$ lies in a Sylow $P^{bg}$ for $b\in M$ and both Sylows then lie in $C_G(Y)\le M$. Hence $g\in M$ by conjugacy and $N_G(P)\le M$. For $P_0$, weak closure gives $bg\in N_G(P_0)$. Now $A^L$ is the projective line by (2). Double transitivity would make the entire orbit commute, and the normalizer of its elementary product contains $L$ and meets $M$ in $U$, contrary to (1). This is [Spread, §1](../../B7/Spread.md).
* Each odd prime-order element of $B$ centralizes $P_0$. Indeed the inverse image of the square multiplications in $B$ is $N_L(U)V_L$, by (2). Its index divides four, and its two factors commute and intersect trivially. Apply the prime-order property of $V_L$ above. This assertion does not require every odd element of $V_L$ to have prime order.

## 2. Two estimates on the same orbit of weights

Consider a binary $B$-module $D_1$ with $P_0$ free on its nonzero vectors and $U$ acting nontrivially. Denote by $d_{D_1}(J)$ the codimension of the common fixed space of $J$, and write $d_{D_1}(b)$ for the cyclic version. For every involution $b\in B$ we have
$$
 \begin{split}
 \dim D_1&\ge Nd,\qquad d_{D_1}(b)\ge\delta,\\
 \dim [[D_1,b]^u,b]&\ge\delta\quad\text{for some }u\in U^\#
                                   \text{ inverted by }b,\\
 \delta&=d(N-p+1)/2=d(p-1)^2/4\ \ge16 . \tag{4}
 \end{split}
$$
Brackets in a vector space denote the image of the difference operator. The last lower bound uses $d=4$ at five and $d\ge3$ above five.

To prove (4), split $E$ over a finite field with a primitive $p$-th root of unity. Identify weights with pairs $(\lambda,\tau)$ in $U^*\oplus P_0^*$ over $\mathbf F_p$. There is an occurring weight with $\lambda,\tau\ne0$. At fixed $\tau$ the squares give $N$ distinct labels $\lambda$, since the difference of distinct multiplications is invertible. Their Frobenius orbits have length $d$ and are disjoint because $\tau\ne0$. This gives the dimension assertion. The involution acts nontrivially on $U$ by (2). Take **any** nonzero $u$ in its minus space. At most $p-1$ of the $N$ labels vanish on $u$. The others and all their Frobenius translates are moved by $b$. On an exchanged pair with $\lambda(u)\ne0$, take a vector $v$ of the first weight. The displacement contains $v+v^b$. Applying $u$ and then $b-1$ gives a nonzero scalar multiple of $v+v^b$, because the two eigenvalues for $u$ are reciprocal and unequal. Each exchanged pair thus contributes the dimension of one of its spaces, proving (4) even if both spaces were counted. Scalar extension preserves the ranks. In particular the double displacement estimate needs neither two independent inverted directions nor a probabilistic choice of $u$.

## 3. What will be excluded

We give the data for [the primitive quotient argument](Actors.md). The following notation is common to the two centre actions. There is a subgroup $X$ contained in a proper 2-local, with
$$
 \begin{gathered}
 M_0=X\cap M,\quad R=O_2(X),\quad C=\operatorname{core}_X(M_0),
 \quad Y=X/R,\quad D_0=C/R,\quad Y_*=X/C,\quad M_*=M_0/C,\\
           F=\langle A^X\rangle\le R\quad\text{elementary}.
 \end{gathered}
$$
Here $A\le X$, $M_0$ is proper in $X$, $R\le C$, $D_0$ is odd, and $Y_*$ acts faithfully on the labels $A^x$ with point stabilizer $M_*$. By $X$ lying in a 2-local, $r_3(X)\le3$. Let $W$ be a Sylow 2-subgroup of $Y$ in $M_0/R$, identified with its image in $Y_*$. There is a nontrivial $W_0\le W$ normal in $M_0/R$, and $M_*$ is the unique maximal proper subgroup over $W$.

There are three cases. In each, $J\le W$ is elementary abelian of rank $j\ge3$, and there is an actual binary $Y$-module $V$ with kernel in $D_0$.

| Case | Minimal overgroup test | Module data |
| --- | --- | --- |
| I | $X$ minimal escaping $M$ over a Sylow 2-subgroup of $X$ | $[U,A]=1$, $V=\langle C_A(R)^X\rangle$, $j\ge k$, $d_V(J)\le j$, $r_2(J\cap W_0)\ge j-2$ |
| II | $X$ minimal escaping over $Q$, $W_0=QR/R$ | $[U,A]=1$, same $V$, $J\le W_0$, $\max(k,d_V(J))<8j/7$ |
| III | $X$ minimal escaping over $D=X\cap Q$, $W_0=DR/R$ | $[U,A]\ne1$, $V$ the sum of the layers of $F$ under $R$, $J\le W_0$, $d_V(J)\le 8j/7$ |

In II and III, $Y$ is generated by the conjugates of $W_0$, $D_0$ is central and $M_*$ is the unique maximal over $W_0$. In III, $J$ has an elementary lift $B_1\le X$ with $d_F(B_1)\le 8j/7$. In I and II put $Z=C_A(R)\ne1$. The group $W_0$ fixes $Z$ pointwise, and $C_X(z)\le M_0$ for $z\in Z^\#$. The additional conclusion (1) of [InactiveLinear](../../HighRank/large/InactiveLinear.md) in I will follow from the same comparison below.

## 4. When $U$ acts on the centre

Assume $[U,A]\ne1$. Use [B7 CenterAction, §§1–2](../../B7/CenterAction.md) through (6), all before its class restriction. We describe the checks because protection of sums of two weights from larger rank is unavailable here.

1. $C_G(A)=Q$. The kernel on $A$ in $B$ misses $U$ by irreducibility of the scalar squares, so lies in $U\times V_L$ by normality. Conjugating by the square $-1$ acting on $U$ and centralizing $V_L$ removes the $U$-component. Freeness removes the rest. There is a $d$-space in $A$ all of whose nonzero vectors have centralizer in $M$, using the kernel plane of one $E$-weight and (1).
2. Write $J_2(T)$ for the subgroup generated by elementary abelian subgroups of largest order in a 2-group $T$. For $S\in\operatorname{Syl}_2(M)$, all such subgroups of $S$ lie in $Q$, since one crossing $Q$ gains at most two dimensions over its intersection with $Q$, while adjoining $A$ to that intersection gains at least $\delta$. Thus $J_2(S)=J_2(Q)$ has normalizer $M$, $S$ is Sylow in $G$ by normalizer growth, and $Q_D\le M$ forces $D=A$ by comparing largest elementary subgroups in Sylows of $M$. Every 2-overgroup of $Q$ lies in $M$. Consequently
   $$
           D\ne A\quad\Longrightarrow\quad
           \operatorname{codim}_A(A\cap D)\ge d . \tag{5}
   $$
   Otherwise a nonzero vector in the $d$-space from step 1 would put $Q_D$ in $M$.
3. $D\le M$ implies $D\le Q$. In fact $D\cap Q$ has codimension at most two in $D$, so contains a nonzero member of the transported $d$-space, giving $A\le M_D$. Then $D$ centralizes a subspace $A\cap Q_D$ of codimension at most two, so (4) gives $D\le Q$.
4. If $H\ge Q$ has characteristic two, then $A\le R_H=O_2(H)\le M$ by [CenterAction (5)](../../B7/CenterAction.md). For clarity, the product $Q R_H$ lies in $M$. If all translates under $H$ of $A\cap R_H$ lie in $Q$, their join is centralized by $A$, which acts trivially on the quotient of $R_H$ by this join. All its translates have the same property. Thus their actions generate a 2-group and $A\le R_H$. Otherwise a conjugate involution $y\in R_H-Q$ centralizes a subspace of $A\cap R_H$ of codimension at most two. The product-of-differences bound (2) there forces $[R_H:R_H\cap Q]=2$. That bound follows by counting the $N$ labels in §2 moved by all three semilinear maps, with loss at most $2(p-1)$ labels, and dividing by four for the support of a product. The lower bound $d(N-2(p-1))/4$ exceeds two. The cycle of [B7 CentralInvolutions, §3](../../B7/CentralInvolutions.md) then applies to the central targets $[R_H,A]$ of dimension at least $\delta$ and the functional with kernel $R_H\cap Q$. The cycle yields an elementary section of $M/Q$ of rank at least $\delta-1$, impossible. This uses precisely the 2-overgroup assertion of step 2 and no restriction on the class of $Q$. Thus in either allowed case all translates $A^H$ lie in $R_H\le M$ and hence in $Q$ by step 3.

There must be some subgroup $H\nleq M$ with $\langle A^H\rangle\le Q$. Otherwise step 4 applied to $C_G(a)$ gives $C_G(a)\le M$ for every $a\in A^\#$. Distinct commuting $A,D$ are impossible, since $A\le T=Q_D\cap M<Q_D$ and $N_{Q_D}(T)$ would escape with every translate in $M$, hence in $Q$. If $b\in D^\#\cap M$, choose $1\ne a\in C_A(b)\le M_D$. Then $C_D(a)\le M$ has dimension at least $k/2>2$, so contains a nonidentity member of $Q$. This puts $A$ in $M_D$, forcing commutation. We would have $D\cap M=1$ for all $D\ne A$. The last paragraph of §5 below gives strong embedding at two, impossible.

Choose such $H$ maximizing $|H\cap Q|$, taking $H$ to be the full normalizer of its elementary orbit product. This enlargement preserves the orbit product since it contains $A$ and was generated by the old orbit. Set $D=H\cap Q$, reusing the letter now for this intersection. Follow [ActiveClosure, §§1–2](../../HighRank/large/ActiveClosure.md), with $\delta\ge16$ and section rank two. In detail, $J_2(T)=J_2(D)$ for every 2-group $D\le T\le H\cap M$ by step 2's comparison. If $D<Q$, then $N_G(J_2(D))$ lies in $M$, since $A\le\Omega_1 Z(J_2(D))\le D$ and its intersection with $Q$ contains $N_Q(D)>D$. For $D=Q$ this follows by step 2. Thus every 2-overgroup of $D$ inside $H$ lies in $M$, by normalizer growth at its intersection with $M$.

Choose $X$ minimal over $D$ in $H$ escaping $M$. Then $M_0$ is the unique maximal proper overgroup of $D$, $R D\le M_0$ and $D=X\cap Q\triangleleft M_0$. Also $D\nleq R$, since otherwise $J_2(R)=J_2(D)$ would be normal in $X$. If $T$ is Sylow in $X$ over $D$, then $C\cap T$ is Sylow in $C$ and its normalizer contains $D$. Sylow conjugacy in $C$ gives $X=C N_X(C\cap T)$, forcing the normalizer to be $X$. Thus $C\cap T=R$, giving odd $D_0$. The normal closure of $D$ cannot lie in $M_0$, since then $D\le C$, impossible. Hence $Y$ is generated by conjugates of $W_0$ and $D_0$ is central as it commutes with $W_0$ by normality of both in $M_0/R$.

The elementary product $F\le D\cap R$ has $C_X(F)\le D$, so $C_X(F)\le R$ by normality. Some largest elementary subgroup $B_1$ of $D$ crosses $R$, since otherwise comparison in $DR$ would give $J_2(R)=J_2(D)$ again. Put $B_0=B_1\cap R$, $i=\log_2|B_0:C_{B_0}(F)|$, $J=B_1 R/R$, and $j=\dim J$. Comparison with $C_{B_1}(F)F$ gives
$$
        d_F(B_1)\le i+j,\qquad 8i\le d_F(B_0).
$$
For the second estimate, pass successively to kernels of action inside $B_0$ on the labels $A^x$ on which the current subgroup acts nontrivially. They are invariant under $R$. Each step loses at most two group ranks and gains at least $\delta\ge16$ fixed dimensions already on that label. A member of $B_1-B_0$ moves a label since the kernel on labels in $T$ is $R$. By (5) it displaces at least $d$ dimensions. Hence $d\le d_F(B_1)\le8j/7$, giving $j\ge3$. The direct sum $V$ of successive quotients by repeated commutation of $F$ with $R$ is a $Y$-module. The filtration ends by triangularity of 2-groups. Its kernel in $X$ induces a 2-group on $F$ and has kernel there contained in $R$, so lies in $R$ by normality. Fixed codimension cannot increase on passing to the sum, giving III.

## 5. When $U$ centralizes the centre

Assume $[U,A]=1$. Apply [Inactive, §§1–2](../../HighRank/large/Inactive.md) with (2)–(3) here. We give the details vulnerable to changing the rank.

All $a\in A^\#$ have $C_G(a)\le M$ by (1) with $U$. Distinct conjugates of $A$ meet trivially by the same centralizer containment on both sides and (1). The central involutions in a Sylow $S$ of $M$ lie in $A$ by characteristic two, hence $N_G(S)\le M$ and $S$ is Sylow in $G$. If $Q\le M_D$ then $C_D(Q)\ne1$ and $C_G(Q)\le Q$ by maximality and characteristic two at $M$. Consequently $A\cap D\ne1$, forcing $D=A$. Thus every 2-overgroup of $Q$ lies in $M$.

If an elementary 2-subgroup acts on $A$ through $M$ with positive image rank $v$, then
$$
                    v\le2,\qquad d_A(B')\ge v+1 \tag{6}
$$
for that subgroup $B'$. Its action normalizes the image of $P_0$, through (2). For $v=1$ an involution centralizing that image has nonzero fixed codimension divisible by $d$, and inversion exchanges opposite weights at cost $k/2\ge2$. For $v=2$ there is a nonidentity image centralizing $P_0$, costing at least $d$. In particular $k=3$ forbids any nontrivial 2-action.

If $1\ne b\in D\cap M$, then $C_A(b)\le M_D$ has dimension at least $k/2$, and reversing roles gives the same bound for $D\cap M$. The two intersections normalize one another, so commute by trivial intersection for $D\ne A$. Faithful action of $D\cap M$ on $A$ is impossible by (6). A nontrivial kernel member puts $A\le M_D$, and by symmetry $D\le M$. Thus $D\cap M\ne1$ implies $[A,D]=1$.

There must exist distinct commuting $A,D$. Otherwise, in this case or in the analogous situation at the end of step 4 of §4, every 2-group meeting $A$ nontrivially lies in $M$ by the Sylow assertion and the disjointness $D\cap M=1$ for $D\ne A$. For any 2-local $H$ meeting $A$ in $a\ne1$, $O_2(H)\langle a\rangle\le M$. The commutator of $a$ with the core lies in $A\cap O_2(H)$, and if trivial, $a$ belongs to that intersection by characteristic two. Thus $A\cap O_2(H)\ne1$. Since $O_2(H)\le M^h$ for $h\in H$, we have $H\le M$. Now an involution in $M\cap M^g$ has a centralizer containing nonzero vectors of both $A,A^g$, forcing $g\in M$. This would be strong embedding at two.

## 6. The two choices of subgroup in the inactive case

For a distinct commuting pair as in §5, take a Sylow 2-subgroup $S_D$ of $M_D$ containing $A$. It cannot lie in $M$, by the disjoint central involutions. Then $N_{S_D}(S_D\cap M)$ escapes with every translate of $A$ inside $M$. By §5 those translates commute with $A$, hence commute pairwise. Thus there exists an escape $H$ with $\langle A^H\rangle$ elementary. Maximize $|H\cap M|_2$ among these, enlarging $H$ to the full normalizer of that product as in §4. Take $T$ Sylow in $H\cap M$ with $T\le S$. Every largest elementary subgroup of $T$ contains $A$ by (6), comparing with the product of $A$ and its centralizer in that elementary subgroup. Thus $A\le\Omega_1 Z(J_2(T))$. For $T<S$, the normalizer of $J_2(T)$ lies in $M$, by maximality and $N_S(T)>T$. This also gives $T$ Sylow in $H$ by normalizer growth. When $T=S$ this follows directly.

Choose $X$ minimal over $T$ in $H$ escaping $M$. Then $R\le C$, $C\cap T=R$ by the Frattini argument of §4, and $F\le R$. We have $Z=C_A(R)\ne1$ by 2-group action, $V=\langle Z^X\rangle\le\Omega_1 Z(R)$. The kernel on $V$ in $X$ lies in $C$ by the disjoint labels. Set $W=T/R$ and $W_0=(T\cap Q)R/R$. The latter is normal in $M_0/R$ since $M_0\cap Q\le T$. It fixes $Z$ pointwise.

For any elementary $B'\le T$ put $B'_0=B'\cap R$, $j=\log_2|B':B'_0|$, $i=\log_2|B'_0:C_{B'_0}(F)|$. The following lower bound applies as well to the second choice of $X$ below whenever $B'\le Q$, with its own $R,F,V$ and $j,i$.
$$
 j>0 \qquad\Longrightarrow\qquad
       d_F(B')\ge 3i/2+\max\{k,d_V(B'R/R)\}. \tag{7}
$$
For the term with $d_V$, first impose $B'_0$ on the labels $A^x$ at cost at least $3i/2$ by successive kernels and (6), and then use $V\le C_F(B'_0)$. For the term with $k$, choose $b\in B'-B'_0$ moving at least one label. Pass in $B'_0$ to the simultaneous pointwise kernel $E_0$ on the labels moved by $b$. Passing from $E_0$ to the kernel on all labels costs at least $3/2$ times the rank lost in fixed dimensions, as above. Imposing $b$ inside $C_F(E_0)$ costs $k$ by disjointness of a moved label from its image. For each moved label $D$, the subspace of vectors $v+v^b$ for $v\in D$ is now fixed by $\langle E_0,b\rangle$ and is a $B'_0$-equivariant copy of $D$ by disjointness. The joint kernel of $B'_0$ on these copies is $E_0$, so imposing $B'_0$ costs at least $3/2$ times the rank lost from $B'_0$ to $E_0$. This proves (7), as in [Inactive, §3](../../HighRank/large/Inactive.md).

If a largest elementary subgroup $B'$ of $T$ crosses $R$, put $J=B'R/R$. Then $d_F(B')\le j+i$ by comparison with $F C_{B'}(F)$, giving $j\ge k$, $d_V(J)\le j$. The image $J\cap W_0$ has rank at least $j-2$ by the section bound, giving I. In equality $d_V(J)=j$, (7) gives $i=0$ and $F=C_F(B')+V$ by the fixed-space dimensions. Since every $b\in B'-B'_0$ displaces at least $k$ on $F$, the same lower bound holds on $V$. This is the additional assertion of [InactiveLinear (1)](../../HighRank/large/InactiveLinear.md).

Otherwise $J_2(T)=J_2(R)$, forcing $T=S$ by the normalizer assertion above. Also $J_2(S)\nleq Q$, since otherwise $J_2(S)=J_2(Q)$ would have normalizer $M$ whereas $X$ normalizes it. Choose a **new** $X$ inside the old one, minimal over $Q$ escaping $M$. From now on use the new $R,F,C,M_0,Y,Y_*,D_0,M_*,Z,V$. By §5 every 2-overgroup of $Q$ lies in $M$. Thus $R\le M_0$, $F\le R$, and the same labels give $1\ne Z=C_A(R)$ and the kernel condition on $V$. If $Q\le R$ then $V\le C_G(Q)\cap\Omega_1 Z(R)\le A$, impossible by disjointness of the labels. Thus $W_0=QR/R\ne1$ and the Frattini and generation argument of §4 applies with $Q$ in place of $D$. Again $W_0$ fixes $Z$ pointwise. This justifies (7) for the second choice.

## 7. The changed displacement gap

To force II, suppose for every elementary $1\ne J\le W_0$ we have $\max(k,d_V(J))\ge8j/7$. By (7) and its first kernel bound for $j=0$, for every elementary $B'\le Q$ we obtain
$$
             d_F(B')\ \ge\ (8/7)\log_2 |B':C_{B'}(F)| . \tag{8}
$$
Here $C_{B'}(F)\le R$ by the kernel on labels. The strict inequality in II will result from contradicting this weak bound. We need one small refinement at equality.

Put $F_0=F\cap Q$. If $F\nleq Q$, choose $e\in F-Q$. Its image $b$ in $M/Q$ is an involution and $i_0=\log_2|F:F_0|\le2$. In fact $i_0=1$. For every $x\in F$, $[Q,x]\le F_0$ since $F$ is normalized by $Q$. Since $F$ is abelian, every $y\in F$ centralizes $[Q,x]$. On $Q/\Phi(Q)$ every product $(y-1)(x-1)$ therefore vanishes. Two distinct nonidentity images would violate the product-of-differences bound of §4 step 4, applied now on $Q/\Phi(Q)$. This module has faithful $M/Q$ action by characteristic two and the Frattini kernel test, and $P_0$ is free by coprime lifting. Thus the bound applies.

Choose $u$ for $b$ from (4) on $Q/\Phi(Q)$ and put $B'=F_0^u\le Q$. The image of $F_0$ on this Frattini quotient contains the displacement of $b$, so (4) gives $r=\log_2|B':C_{B'}(F)|\ge16$. The element $eu$ interchanges $F_0,B'$ since $(eu)^2\in Q$ and $F_0\triangleleft Q$. By (8),
$$
             8r/7\le d_F(B')\le i_0+d_{F_0}(B')
                      =i_0+d_{B'}(F_0)\le i_0+r,
$$
contrary even to $i_0\le2$. Thus $F\le Q$.

Two $M$-conjugates of $F$ are now normal in $Q$. If they fail to commute, (8) and its conjugate give opposite strict inequalities on their mutual displacements. Thus $D_1=\langle F^M\rangle$ is elementary in $Q$. It admits faithful action of $U$ by (3), since $F$ contains distinct commuting labels. On the sum of the layers of $D_1$ by repeated commutation with $Q$, the action of $U$ remains faithful by triangularity, and $P_0$ remains free. Also $D_1\ge F\ge A$.

Choose a largest elementary subgroup $B'\le S$ crossing $Q$ as obtained in §6. Set $B'_0=B'\cap Q$, $i_1=\log_2|B':B'_0|\le2$, $r=\log_2|B'_0:C_{B'_0}(D_1)|$. Applying (8) successively on the conjugates of $F$ gives $d_{D_1}(B'_0)\ge 8r/7$. Comparing with $D_1 C_{B'}(D_1)\le S$ gives the upper bound
$$
             16\le d_{D_1}(B')\le r+i_1\le8i_1\le16. \tag{9}
$$
The first inequality uses (4) on the sum of the layers and the fact that passage to layers cannot increase displacement.

Equality requires $i_1=2$ and that the common fixed codimension on that sum for a four-group be at most 16. This is impossible. Its three nonidentity members each cost at least 16, hence have identical fixed spaces. In characteristic two each difference maps into its own fixed space, so the product of differences for distinct involutions vanishes. The product bound of §4 step 4 applies to this sum also, giving the contradiction. This proves II. In particular the proof handles the equality at $p=5$ without increasing the threshold $8/7$.

## 8. Conclusion and arithmetic

The alternatives in §3 all contradict [Actors, §§1–6](Actors.md), proving Theorem B. The proof consumes only certificates on specified nonabelian simple factors of sections of the proper 2-locals containing $X$. There is no affirmative ambient certificate to construct in this exclusion.

The choices of the full normalizers, largest intersections and minimal subgroups above scan at most $2^{|G|}$ subgroup masks for each choice. The tests for eligibility use product, generation, commutation and order, with no predicate of provability or of unbounded certificate existence. Conjugation actions, normal closures, cores and series have tables or lists bounded by the input order and its powers. The label graph and cycle calculation in [CentralInvolutions](../../B7/CentralInvolutions.md) runs on an orbit of size at most $|G|$. The kernel iterations use at most the ambient binary dimension plus the acting group order. Weights of $E$ use a field of size $2^d$ with $d\le p-1\le |G|$ constructed by the polynomial search of [Graph, §2](../../B7/Graph.md) or [I, Chapter 3](../../OddOrder/03-characters.tex). The two bounds on $\delta$ and the displacement ratios are integral comparisons after multiplication by the displayed denominators. These constructions and the finite inductions are primitive recursive in the table and supplied records, with the trace interpretation of [I, Chapter 1](../../OddOrder/01-arithmetic.tex).
