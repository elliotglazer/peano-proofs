# Exclusion of a natural escape at the controlled plane

Under the assumptions of [MovingPair](MovingPair.md), take a minimal escaping $X$ through the Sylow group $T$ as in [Primitive, §4](Primitive.md). Such an $X$ exists by $N_G(T)\le H$, from control at the nonidentity member $z$ of $Z$. Put
$$
           R=O_2(X),\quad M=X\cap H,\quad
           E=\langle Z^X\rangle\le\Omega_1 Z(R).
$$
The kernel on $E$ lies in the core of $M$ since $C_G(z)\le H$. In particular $C_T(E)=R$. We have $E\le U$ by [CrossingAll](CrossingAll.md).

**Theorem.** Every nonzero elementary abelian subgroup $B$ of $T/R$ satisfies
$$
                              d_E(B)>r_2(B).                         \tag{1}
$$

## 1. The three labels

Otherwise [Primitive](Primitive.md) and the argument of [CentralStrict, §1](CentralStrict.md) from the offender alone give $X/R=\operatorname{SL}_2(q)$ with $q=2^n$, $n$ odd, $M=N_X(T)$ and $E/C_E(X)$ natural with $Z/C_E(X)$ the translation-fixed line. Since $|Z|=2$, necessarily
$$
                 X/R=S_3,\quad M=T,\quad |E|=4 .
$$
Take $c\in X$ of order three, and put $v=z^c$, so $E=\langle z,v\rangle$. We have $A\le R$ since $E\le U$ and $C_T(E)=R$. Also $U\not\le R$ since otherwise $E\le A$, whereas $C_G(E)$ has order prime to three. For the last assertion, $C_G(E)$ lies in both $H$ and $H^c$ by control at $z,v$, and these differ since $c\notin H$ and $N_G(H)=H$. Hence
$$
          T=UR,\qquad [E,U]=Z,\qquad [A,R]=Z .
$$
Moreover $E\le Q=O_2(H)$ by the rank-one test on $Q/\Phi(Q)$ from [OneLine, §3](OneLine.md). Explicitly $K/Q$ acts faithfully there by characteristic two and the Frattini kernel test, has trivial 2-core and order prime to three. The displacement by a member of $E$ is at most one since $[E,Q]\le Z$. This is forbidden for a nontrivial involution in the image by [Binary](Binary.md).

The three planes $A,A^c,A^{c^2}$ lie in $R$ and are disjoint off the identity by the three distinct $H$-labels. They commute pairwise. For example $A,A^c$ normalize each other since $R\le T\cap T^c$, so the disjointness suffices.

## 2. The neighboring planes lie in the Sylow kernel

We claim
$$
                             A^c,A^{c^2}\le U .                      \tag{2}
$$
Fix $s\in A^c$. It centralizes $A$, so in $s=ut$ with $u\in U$, $t\in T_1$, the factor $t$ also fixes $A$ pointwise. For $a\in A^\#\setminus\{z\}$ put
$$
                      W_a=\langle E^p:p\in P,\ z^p=a\rangle .
$$
This has a nonempty generating family because $P$ is transitive on $A^\#$. It lies in $U$, satisfies $[W_a,U]\le\langle a\rangle$, and is normalized by $t$ since $t$ normalizes $E,P$ and fixes $A$. In particular $s$ normalizes it. The intersection of the two possible displacement lines shows $[W_a,E]=1$, so $W_a\le R$. Since $[A^c,R]=\langle v\rangle$,
$$
             [W_a,s]\le W_a\cap\langle v\rangle=1
$$
by $[v,U]=\langle z\rangle$.

The action of $P_0=C_P(A)$ on $W_a/\langle a\rangle$ is faithful. Indeed $P_0$ normalizes $W_a$, and an element trivial on the quotient centralizes $W_a$ by odd order. To see the last assertion, it fixes $a$, and the displacement into the central subgroup $\langle a\rangle$ is killed by squaring the operator. But $W_a$ contains a conjugate of $E$, with $3'$-centralizer. Since $u$ acts trivially on this quotient, $t$ acts trivially too and therefore centralizes $P_0$. It also acts trivially on $P/P_0$ since it fixes $A$ pointwise. An automorphism of 2-power order trivial on both groups is trivial on $P$ by coprime fixed-point lifting. Thus $s\in U$ by faithfulness of $\Sigma$ on $P$. Repeat with $c^2$ for the other plane. This proves (2) without a lower bound on all displacements on $U/\Phi(U)$.

## 3. A returning pair

There exists $h\in H$ with $[E,E^h]\ne1$. Indeed suppose otherwise and put $W=\langle E^P\rangle$. Then $W$ is elementary, normalized by $Y=UPT_1$, and
$$
               A\le W\le Q,\qquad [W,U]\le A,\qquad C_P(W)=1 .
$$
These statements use $A=\langle z^P\rangle$, $[E^p,U]=Z^p$ and the $3'$-centralizer of $E$. Also $C_T(W)\le U$ by [MovingPair, §1](MovingPair.md).

Use the cosets of $X,Y$ with edges given by cosets of $T$ in $\langle X,Y\rangle$, and transport $W$ at vertices of the second type. If all transported groups commute, their join is a nontrivial normal 2-subgroup of that generated group. Its normalizer contains $P$ and $X$, contrary to local containment. At a nearest pair with noncommuting groups, each group lies in the final edge stabilizer at the other vertex. Indeed at each intermediate vertex of the second type it centralizes the local $W$ by minimality, so lies in the local $U$ and passes to the next edge. At a vertex of the first type it centralizes the $E$ at the incoming edge as this lies in the preceding $W$, so lies in the local $R$ by $C_T(E)=R$. This proves the edge assertion by following the path in both directions.

By MovingPair the two $H$-labels agree. Since $N_G(H)=H$, the two noncommuting groups are $H$-conjugate after returning to the original label. Taking a noncommuting pair of their generators gives the forbidden $h$. Thus such an $h$ always exists, including when the original $W$ is nonabelian.

## 4. The quadratic form

Both planes $E,E^h$ lie in $Q$, with displacements under $Q$ contained in $Z,Z^h$ respectively. Hence
$$
                 [E,E^h]=Z=Z^h,\qquad Z\le\Phi(Q).
$$
Take $w\in E^h\setminus Z$. Then $[v,w]=z$, $w\in Q\setminus R$. Every input of [OneLine, §5](OneLine.md) now holds, with its $V,V'$ equal to $E,E^h$. For precision, choose $s\in A^c\setminus\langle v\rangle$. We have $s\in U$ by (2) and $[s,R]\le\langle v\rangle$. The transposition induced by $w$ exchanges $A^c,A^{c^2}$ since $T$ normalizes $A$. Thus $[s,w]=ss^w\notin Z$ by the direct product of the two planes and $v v^w=z$. This puts $s$ outside $Q$ since $[w,Q]\le Z$, and $s$ centralizes $z$.

The calculation of OneLine from its (6) uses just these facts and $O_2(K/Q)=1$, $3\nmid |K|$. In particular $[Q,s]Z$ lies in the elementary span of $v,[s,w],z$ and $|Q:C_Q(s)|\le4$. The rank-two test there gives an order-five operator on a four-dimensional quotient of a subgroup with commutators and squares in $Z$. Its two complementary planes are totally singular. The commutative case contradicts the invariant functional obtained by commutation with $w$. The other case gives nine nonzero singular vectors, impossible for the irreducible order-five operator. This proves (1).

### Scope

The transition from the other plane to the Sylow kernel in §2 is essential. The cyclic quotient proof in OneLine used a separate Frattini rank bound there which need not hold here. In §3 normality of $W$ uses the full $Y$, even though in §2 the smaller $W_a$ is used only with $U$, $P_0$ and a lift fixing $A$. No order-five lift normalizing the original $Q$-planes is required.
