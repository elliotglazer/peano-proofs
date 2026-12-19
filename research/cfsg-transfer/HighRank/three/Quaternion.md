# Excluding 2-rank one in the strongly embedded quotient

**Theorem.** Under the hypotheses of [Cyclic](Cyclic.md), one has
$$
                         r_2(H/O_{3'}(H))\ge2 .                      \tag{1}
$$

Indeed by Cyclic and [II, Chapter 1](../../Embedding/01-reduction.tex), the only remaining possibility of rank at most one is generalized quaternion. We give the changes to the cyclic proof, recording which quotient sizes enter each comparison. Use the same letters as in that proof, except that $T/U=\Sigma$ is now generalized quaternion.

## 1. The lifts and the containment of $A$

Use $P,\Sigma,s,z$ of [QuaternionActor, §1](QuaternionActor.md) in $D=H/O_{3'}(H)$. Lift $P$ in $N_H(U)$ and lift $\Sigma$ to a 2-subgroup $T_1$ of $N_H(U)\cap N_H(P)$ mapping onto it by the two Frattini arguments of Cyclic, §1. Write $T=U T_1$, $Y=UP T_1$, with $P$ now the lifted group. Then $T\in\operatorname{Syl}_2(H)$ and $Y/U=P\rtimes\Sigma$. Members of $U\cap T_1$ centralize $P$ by the injective projection on $P$. Denote by $s$ also a lift in $T_1$ of the unique involution, and put $T_0=U\langle s\rangle$. Thus $[P,s]=P$, the chosen $z$ centralizes $s$ and normalizes $T_0$, and every involution of $T$ lies in $T_0$.

The conclusions (2) of Cyclic hold by the same local normalizer argument. In particular $P$ acts faithfully on $U/\Phi(U)$. Replace (3) there by
$$
       d_{U/\Phi(U)}(b)\ge
          \begin{cases}
                 6& b\in T_0\setminus U,\\
                 9& b\in T\setminus T_0
          \end{cases}                                                \tag{2}
$$
by QuaternionActor, §2. Use $A=\Omega_1 Z(U)$, $Z=\Omega_1 Z(T)$, $F=[A,s]$, $d=\dim F$. The following two elementary observations replace the cyclic hypothesis throughout.
* Every elementary subgroup of $T$ has image of order at most two in $\Sigma$. Every nontrivial subgroup of $\Sigma$ contains the unique involution, which is a square in $\Sigma$.
* Each subgroup of $\Sigma$ is cyclic or generalized quaternion, as follows by intersecting with its cyclic subgroup of index two. Thus a subgroup with quotient isomorphic to such a group loses at most two dimensions on passing to its kernel in any elementary abelian image. The unique involution of each such quotient of order at least four belongs to its Frattini subgroup.

As in Cyclic, §1, $N_G(T)\le H$. In the case $d\le1$ use any cyclic subgroup of order four in $\Sigma$ in [Square, §1](Square.md) to get $P$ centralizing $A$. When $d\ge2$ all largest elementary subgroups of $T$ lie in $U$, since a crossing costs one dimension in the projection and gains $d$ on adjoining $A$ to the intersection with $U$. Take an escaping $X$ with $R,M,C$ as in Cyclic, §2. The conclusion (4) there for an offender is unchanged, using only strong embedding and the primitive action.

We check $A\le R$. Put $R_0=R\cap U$, $A_0=A\cap R$. If $|R:R_0|\ge4$, every member of $A_0^x$ for $x\in X$ belongs to $\Phi(R)R_0$ by the two observations, since it belongs to $R$ and is killed by two. Here $\Phi(R)$ maps onto the Frattini subgroup of the quotient by the powers and commutators formula. Thus $A$ centralizes the image of $\langle A_0^X\rangle$ in $R/\Phi(R)$, since it centralizes $R_0$. Also $[A,R]\le A_0$. The common kernel on the indicated image and its complementary quotient is a normal 2-group in the faithful image of $X/R$, hence trivial by triangularity. This gives $A\le R$.

If instead $|R:R_0|\le2$, an $a\in A\setminus R$ would act as a transvection on $R/\Phi(R)$ and so $|T:R|=2$ by (4) of Cyclic and the full translation offender. Then $|T:U|\le4$, impossible. This proves the containment in all cases.

The replacement observation of Cyclic, §2 remains valid. Indeed $BR=T$ for a largest elementary $B$ meeting $T\setminus R$ in that argument, so $RU=T$ since the image of $B$ is in the Frattini subgroup of $\Sigma$. Denote again by $Z_*=\Omega_1 Z(J_R)$ and $X_*=\langle B^X\rangle$ the groups in its equation (5).

## 2. Normalizing $F$

Suppose $d>0$. To prove $N_G(F)\le H$ only the case $d\ge2$ is needed. If this normalizer escapes it again contains $T$ since $sU$ is central in $\Sigma$, and it contains $z$. Take $X$ there. All $A^x\le U$ as in Cyclic, §3, since their action on $A$ centralizes $A\cap U^x$ of index at most two. Hence $D_0=\langle A^X\rangle$ is elementary abelian, and with $B,j,k$ there we still have
$$
                   d k\le d_{D_0}(B\cap R)\le d_{D_0}(B)\le j+k.
$$
Every elementary subgroup of $R$ acts on each $A^x$ through the unique possible order-two image, giving the lower bound.

Start with $L=R$ and assume $R_0\le L\le R$, $L$ normal in $X$, with nontrivial image $\Delta=L/R_0$ of exponent $2^b$. This time $b$ is taken from the exponent. Put $I=L^{2^{b-1}}$ and let $\ell$ be the nonzero binary functional on $I$ with kernel $I\cap U$. The image of $I$ is the unique subgroup of order two. The group $T$ fixes $\ell$ since it preserves $I$ and $U$. The isomorphism
$$
                  D_0/C_{D_0}(I)=\langle\ell^X\rangle\otimes F
$$
of Cyclic, §3 still holds, because $[A,I]=F$, $F$ is $X$-invariant and $I$ centralizes $F$. Also $R$ fixes $\ell$ and hence all its conjugates, and $B\le U$ centralizes $F$. If the action on the first factor is not through a 2-group we get $d_{D_0}(B)\ge d(j+1)$ by [Square, §3](Square.md), impossible as there. Otherwise $X$ fixes $\ell$.

The function $u\mapsto\ell(u^{2^{b-1}})$ on $L$ is now invariant under $X$. Its fibres are full preimages from $\Delta$. We need an invariant subgroup properly cutting $\Delta$, which is obtained as follows.
* If $\Delta$ is cyclic, take the zero set, the preimage of the subgroup of index two.
* If $\Delta$ has order eight and is quaternion, take the zero set, the preimage of its centre.
* If $\Delta$ is quaternion of order greater than eight, write $\langle a\rangle$ for the cyclic subgroup of index two. Elements outside it have order four and $b\ge3$. Thus the set giving value one is precisely the preimage of the odd powers of $a$. The set of products of two members of this set is the full preimage of $\langle a^2\rangle$. Take that subgroup.

This strictly reduces $L$ while retaining $R_0$. Iteration proves $R_0\triangleleft X$. Hence $k=0$ since $B\cap R\le R_0$ centralizes every $A^x$. The strict estimate on a nontrivial simple factor of $D_0$ now contradicts the upper bound $j$. This proves $N_G(F)\le H$.

## 3. The active and fixed cases

For $d>0$ and $J_T\le U$, apply the replacement with $V=\langle F^X\rangle$ as in Cyclic, §4. Every involution of $R$ lies in every $T_0^x$ and so centralizes $V$. After obtaining $RU=T$, take $I=R^{2^{b-1}}$ with $2^b$ the exponent of $\Sigma$. Then $I$ is normal in $X$ with precisely the involution subgroup as image in $\Sigma$, and lies in every $T_0^x$. Therefore $[A,I]=F$, $[V,I]=1$. As $A\le Z_*$ and $[Z_*,X_*]\le V$, $X_*$ normalizes $F$, contrary to $B\not\le R$.

For $d>0$ and $J_T\not\le U$, we have $d=1$ and $P$ centralizes $A$. The details of Cyclic, §4 for $N_G(J_T)\le H$ require only the three facts that the action of $T/U$ on $A$ is faithful, the projection of a crossing elementary subgroup is $\langle sU\rangle$, and $[P,s]=P$. Faithfulness holds since $s$ moves $A$. Replacement with $V=\Omega_1 Z(R)$ again gives $RU=T$ and the natural module, with $F\le Z=C_V(T)$. The point stabilizer normalizes $T,U,F$ since it preserves $sU$, so the full torus argument gives $q=2$, $F=Z$. For $x\in X$, $A^x$ centralizes $R\cap U^x$. The loss on $U/\Phi(U)$ is at most three since $|U:R_0|=2$ and $R/(R\cap U^x)$ is quaternion. Thus $A^x\le U$ by (2).

The graph in Cyclic, §4 now applies with the full $A$ as there. The edge centralizer is $U$ by faithfulness, and the displacement on $A$ by any elementary subgroup at the edge is at most the line $F=Z$. To choose the plane for [OneLine, §5](OneLine.md), take the inverse image $A_2$ of any nonzero fixed line of $T$ on $A/Z$. It exists because $T$ is a 2-group and $A>Z$. Then $[A_2,R]=Z$ since $RU=T$ and $C_A(T)=Z$. Thus $A_2$ has the two properties used in the final four-dimensional contradiction there. This finishes the active case.

Suppose $d=0$. Put $E=\langle Z^X\rangle$. We spell out the inputs to Cyclic, §5 to ensure the larger quotient does not affect the argument for $J_T\not\le R$.
* As there, $C_G(E)$ has order prime to three. If $J_T\le R$ then $N_G(J_T)$ contains $z$ since $J_T=J_{T_0}$. Thus the strict estimates of Square apply.
* If $E\not\le U$, $E_0=E\cap U$ is a hyperplane and an element $e\in E\setminus U$ acts as $s$ on $U/\Phi(U)$. Restrict to a subgroup of order four of $\Sigma$ in [Square, §1](Square.md) to choose an $s$-inverted $p$ with $E_0^pR/R$ of rank at least three by (1) there. The interchange by $sp$ contradicts the stronger strict estimate just as in Cyclic.
* If $E\le U$, the two reciprocal strict estimates give the elementary abelian $W=\langle E^P\rangle$. It is stable under $T$ since $U$ normalizes it, $T$ normalizes $E$, and $T_1$ normalizes $P$. Thus $Y$ acts on it. A largest elementary $B$ meeting $T\setminus U$ exists as in Cyclic. Its crossing element $b$ acts on the simple factors for $Y$ as $s$, and $|B:B\cap U|=2$. The displacement lower bound on the sum of factors is now six, by (2) with this faithful action of $P$. The comparisons (8) and (9) of Cyclic use just the action of $B\cap U$ on the $E^p$ and $b\in Us$, so give $W=E^p+C_W(B)$ for every nonidentity $s$-inverted $p$. Apply [Square, §2](Square.md) on the dual simple factor after restricting to $P$ extended by a subgroup of order four of $\Sigma$. This restriction need not be simple. The resulting fixed vector lifts in the displacement of $b$ and annihilates $C_W(B)$ and $E^p$ exactly as in Cyclic, a contradiction.

Thus $J_T\not\le R$. The same replacement gives $RU=T$ and the natural $V=\Omega_1 Z(R)$. Every involution of $R$ centralizes $A$, so $A\le Z_*$ and $X_*$ normalizes $[A,R]$. Hence $[A,R]=1$ by (1) of Cyclic since $P$ centralizes $A$, giving $A=Z$, $E=V$. Finally $E\cap U$ has index at most two as before. The torus test, or (2) at $q=2$, gives $E\le U$, and then the proof of (10) of Cyclic gives $E\le Q$ and $3\nmid |C_H(v)|$ for $v\in E\setminus A$.

## 4. Commuting conjugates

Take the notation of Cyclic, §6, so $N=N_H(U)$, $D_1=\langle E^N\rangle$, $W'=\langle E^P\rangle$. Both groups are stable under $T,P$. The free vector argument applying [Free](Free.md) to $s$ gives (11) there, since the actions on the indicated quotients factor through $Y/U$. In particular every element of $T\setminus U$ costs at least $n+2$ on either quotient, since some power acts as $s$.

If $B=E^h$, $h\in N$, fails to commute with $E$, we get $B\cap R=A$ and $U=R_0 B$, $T=RB$ by the same reciprocal natural actions. On $V=R/E\Phi(R)$ each member of $B$ now acts with rank **at most two** because $R/R_0$ is quaternion and $[B,R_0]\le E$. At $q>2$ the lower bound $n$ of [LinearProduction, §1](../../B6/LinearProduction.md) is at least three. Thus a three $c$ in $X$ centralizes $V$ unless $q=2$. If it does centralize $V$, the direct product calculation $R=E\times C_R(c)$ in Cyclic applies without index assumptions, leading to the same contradiction $\dim V_D\le2n$.

Thus $q=2$ and $c$ acts nontrivially. The element $b\in B\setminus A$ cannot centralize $[V,c]$ since it inverts $c$ modulo $R$. The preimage of $C_V(b)$ in $R$ contains $R_0$ and $\Phi(R)$, so contains $R\cap T_0$. Indeed the unique involution of $R/R_0=\Sigma$ lies in its Frattini subgroup. Use
$$
              I=R_0\cap R_0^c\cap R_0^{c^2}\triangleleft X,
                 \qquad L=\langle B^X\rangle .
$$
Again $L$ centralizes $I/E$ and maps onto $S_3$, so $[R,L]$ maps onto $[V,c]$ in the sense that its image contains this space. Thus some $r\in[R,L]$ lies outside $T_0$ and $[I,r]\le E$. In $U/\Phi(U)$ the codimension of the image of $I$ is at most $1+2+2=5$ by the two quaternion quotients following $R_0$. The image of $E$ still has dimension at most one. Consequently $9\le d_{U/\Phi(U)}(r)\le6$ by (2), impossible. This proves that $D_1,W'$ are elementary abelian.

## 5. The common kernel at three labels

Use [Return](Return.md) and Cyclic, §7 to obtain the pair (12) of Cyclic. The edge intersection is $T$ since $M$ is a $3'$-group, $Y$ is defined by $U P T_1$, and $|Y:T|=|P|$. Each elementary subgroup that crosses an edge has image of order at most two in the corresponding $\Sigma$, and $C_T(W')\le U$ by the displacement just proved. Thus all estimates for the closest pair are unchanged. Denote $W=D_1$ and use the $q+1$ labels and $W_*=\bigcap_i W_i$ of Cyclic, §7. The reciprocal displacement gives $W_i\le U_j$ and pairwise commutation as before. All conjugate line-stabilizing groups $B_i$ in (12) give full translations, so $W_j\cap Q_i=W_*$ for $i\ne j$.

In the subspace estimate of [Intersection, §3](Intersection.md), the image of $Q_i\cap U_j$ in $Q_i/\Phi(Q_i)$ now has codimension at most $n+2$, since $R/(R\cap U_j)$ is quaternion. Its total displacement under $W_j$ still has dimension at most $n$. The quadratic action and rank bounds in [Subspace](Subspace.md) give
$$
                         \log_2|W:W_*|\le n+1.                      \tag{3}
$$
Consequently for $R_i=R\cap U_i$ we have
$$
       [W_*,R_i]\le A_i,\qquad
       d_{W_*/A_i}(b)\ge1\quad (b\in R\setminus R_i).
$$
This follows since $E\le W_*$ and displacement on $W_i/A_i$ is at least $n+2$ outside $R_i$. Thus every pair intersection $R_i\cap R_j$ with $i\ne j$ centralizes $W_*$ and lies in every $R_k$. If two kernels agree they all agree by double transitivity. Suppose instead they are distinct, and write $R_*$ for their common pair intersection. The group $R/R_*$ embeds in $\Sigma^2$, so has at most three involutions. The $q+1$ nontrivial subgroups $R_i/R_*$ intersect pairwise trivially, forcing $q=2$.

For $j\ne i$, an element $b\in R_j$ of image of order at least four in $R/R_i$ acts with displacement at least five on $W_i/A_i$. Indeed a power of it squares to the terminal involution modulo $U_i$, whose displacement there is at least three, and the block count of [Square, §1](Square.md) applies. By (3) at most two dimensions are lost on $W_*/A_i$, contradicting $[W_*,b]\le A_j$ of order two. Hence each $R_j/R_*$ has order two by the injection in $R/R_i$ and the unique involution there.

In $L=R/R_*$ these three normal subgroups of order two are central and together form a four-group $Z_0$, because there are only three involutions. For each $i$ the preimage of the centre of $R/R_i$ in $L$ is exactly $Z_0$, since that centre has order two. Now choose $x\in L$ projecting to order four in $R/R_i$. Then $x\notin Z_0$ but $x^2$ is a nontrivial element of $Z_0$, belonging to some $R_k/R_*$. In $R/R_k$ the image of $x$ has order at most two and is therefore central. This puts $x\in Z_0$, a contradiction.

Thus all $R_i$ agree. Their common value centralizes $W_*$, and the last commutator identity of [Intersection, §4](Intersection.md) gives $[W_*,R]\le A$, contrary to positive displacement outside the kernel. This proves (1).

## 6. Boundary and dependencies

The single line lost in replacing the cyclic subspace bound by (3) makes the final quaternion argument necessary at $q=2$. A count of involutions in the square of the Sylow group by itself allows all three kernels. The separate cut at order eight in §2 also matters, since there is then no distinguished cyclic subgroup of index two. The only extra group-theoretic input to the extraction, compared with the cyclic case, is the isolated-involution theorem in [QuaternionActor](QuaternionActor.md). All subgroup and module tests here use finite images and preimages, and each cut in §2 strictly decreases the order of $L$. No claim is made about a quotient containing a four-group.
