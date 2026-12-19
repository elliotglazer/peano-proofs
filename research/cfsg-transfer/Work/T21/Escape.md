# Maximal escapes, odd kernels and the constrained case

We refine [Descent](../../HighRank/three/Descent.md) and [Maximal](../../HighRank/three/Maximal.md). Throughout, $p$ is odd. Call a finite group $Y$ with $O_{p'}(Y)=1$ constrained here if $C_Y(O_p(Y))\le O_p(Y)$. We do not assume this property for an arbitrary proper section.

## 1. A maximal elementary subgroup lemma

Let $V\triangleleft U$ be a $p$-group. Let $E$ be **maximal by inclusion** among the elementary abelian $p$-subgroups of $U$. If $D$ is any $E$-invariant $p'$-subgroup of $U$, then
$$
                               [D,V]=1.                              \tag{1}
$$

Indeed, choose a minimal $ED$-invariant subgroup $W\le V$ moved by $D$, if there is one. Then $W=[W,D]$. Otherwise $D$ fixes the latter subgroup pointwise, so for $d\in D$ iteration of conjugation by $d$ raises each $[w,d]$ to the $|d|$-th power, forcing $[w,d]=1$. Also $D$ fixes $\Phi(W)$ pointwise. Since $w$ and $w^d$ act identically on $\Phi(W)$ for $w\in W,d\in D$, we have $\Phi(W)\le Z(W)$. The class is at most two, commutators are killed by $p$ because $p$-th powers are central, and powering by $p$ is a homomorphism by the class-two formula at odd $p$. It kills $[W,D]$ as $D$ fixes all $p$-th powers, so $W$ has exponent $p$.

On the underlying set of $W$ use
$$
           x+y=xy[x,y]^{-1/2},\qquad [x,y]=x^{-1}y^{-1}xy ,
$$
where the exponent is modulo $p$. Bilinearity of central commutators gives associativity, commutativity follows from $xy=yx[x,y]$, and repeated sums are powers. This gives an $\mathbf F_p$-space on which $ED$ acts linearly. The averaging projection over $D$ has nonzero $E$-invariant kernel, since $D$ acts nontrivially and $E$ normalizes $D$. Choose a nonzero vector $x$ in that kernel fixed by $E$, using orbit sizes. As a group element, $x$ has order $p$ and centralizes $E$, so $x\in E$. But then $[x,D]\le D\cap V=1$, contradicting membership in the kernel of averaging.

If $L=O_{p'}(U)$, maximality by inclusion passes from $E$ to its image modulo $L$. Indeed an elementary abelian extension would lift in the inverse image to a Sylow $p$-subgroup containing $E$ and mapping isomorphically onto that extension. Consequently
$$
 U/L\ \text{constrained}\quad\Longrightarrow\quad
                  D\le L\ \text{for every such } D .                 \tag{2}
$$
The proof also gives a witness when $E$ is not maximal. If $D$ moves $V$, there exists $x\in C_V(E)$ of order $p$ moved by $D$, extending $E$. In general a plane inside a triple does not satisfy the maximality assumption.

## 2. Normalize a largest escaping core

Let $O_2(G)=1$, $M<G$, $Q=O_2(M)>1$, $M=N_G(Q)$, and $L=O_{p'}(M)$. Use one of the following hypotheses, with an escape meaning a full 2-local not contained in $M$.

* **Triple.** The full $p$-rank is three and $A_G(P)\le M$ for a Sylow $p$-subgroup $P$ of $G$. Some escape contains a triple of $M$.
* **Plane.** $M$ is strongly $p$-embedded in $G$. Some escape contains a plane of $M$.

In the B7 application $M$ is maximal among 2-locals over the given local core. In both cases choose an escape $X$ containing a witness $E$ of the indicated rank, maximizing $|O_2(X)|$. Write
$$
 R=O_2(X),\quad X=N_G(R),\quad B=X\cap M,\quad K=O_{p'}(X),\quad
 Y=X/K,\quad B_0=B/K .
$$
The choice $X=N_G(R)$ is allowed by maximality. We justify the quotient notation. In the triple case take a Sylow $p$-subgroup of $X$ through $E$, denoted by $T$. Then $T\le B$ and $A_X(T)\le B$ by the rank tests and [Graph §§4–5](../../B7/Graph.md). One first conjugates $E$ into $P$ inside $M$, then uses the common triple to identify the two weak generated cores. In the plane case $B$ is strongly $p$-embedded in $X$ by restriction. Every normalizer in $X$ of a nontrivial $p$-subgroup of $B$ lies in $B$, so a Sylow $p$-subgroup $T$ of $B$ through $E$ is Sylow in $X$ by normalizer growth. In both cases $K\le B$ by generation by the centralizers of the hyperplanes of $E$. In the triple case $A_Y(TK/K)\le B_0$, by lifting each normalizer through the $p'$-kernel as in [Descent §2](../../HighRank/three/Descent.md). In the plane case $B_0$ is strongly $p$-embedded, since the intersections in the quotient are images of the intersections before quotienting.

**Claim.** The following sharpenings require no normal Sylow 2-subgroup in $M$.
$$
              |K:R|\ \text{is odd}.                                  \tag{3}
$$
For every nontrivial 2-subgroup $D$ of $Y$ invariant under $EK/K$,
$$
                          N_Y(D)\le B_0 .                              \tag{4}
$$
The assertions hold with any witness $E$ in $B$ of the indicated rank.

Choose an $E$-invariant Sylow 2-subgroup $S$ of $K$, possible as the number of choices divides $|K|$. We have $S\ge R$. If $S>R$ then $N_G(S)\le M$ by maximality, whereas the Frattini argument gives $X=K N_X(S)\le M$. This proves (3). For (4) the inverse image $F$ of $D$ in $X$ has order prime to $p$ and is $E$-invariant. Its $E$-invariant Sylow 2-subgroup $S$ strictly contains $R$ by (3). Hence $N_G(S)\le M$. Since $F=KS$, we have $F\le B$, and $N_X(F)=F N_{N_X(F)}(S)\le B$. Passing to $Y$ proves (4). In particular the local normalizer statement extends from [Maximal §1](../../HighRank/three/Maximal.md) to **all** these 2-groups.

## 3. Matching the two $p'$-cores

Put $D_0=O_{p'}(B_0)$. Suppose $|D_0|$ is odd. Then
$$
\begin{gathered}
 Q<R,\quad R\cap L\in\operatorname{Syl}_2(L),\quad
 BL/L=N_{M/L}(RL/L),\\
 K\cap L\le B\cap L=N_L(R).
\end{gathered}                                                       \tag{5}
$$
Indeed $(B\cap L)K/K$ is normal of order prime to $p$ in $B_0$, hence odd, and $(B\cap L)/(R\cap L)$ is odd by (3). Now $R$ is Sylow in $RL$. Otherwise in a Sylow 2-subgroup of $RL$ through $R$ its normalizer would be larger than $R$, contrary to $N_{RL}(R)=R N_L(R)$ and the preceding parity. This gives the Sylow assertion, whence $Q\le R$. Equality would imply $X=M$. Apply Frattini to $RL$ inside $N_M(RL)$ for the displayed normalizer formula.

Suppose also $R\le L$. Then
$$
 R\in\operatorname{Syl}_2(L),\qquad M=LB,\qquad
 K\le B\cap L,\qquad M/L\simeq B_0/D_0.                              \tag{6}
$$
Indeed $K$ projects to a normal $p'$-subgroup of $M/L$, necessarily trivial. Since $B_0$ maps onto $M/L$ with kernel $(B\cap L)/K$ of order prime to $p$, this kernel is $D_0$. In particular $B$ contains a Sylow $p$-subgroup of $M$. We get $R\le L$ automatically in the triple case when $M/L$ is constrained, by (2). The same holds in the plane case when the witness plane is maximal elementary in $M$.

For example, assume triple containment has been proved, $M$ is strongly $p$-embedded of $p$-rank three, and $M/L$ is constrained. For a maximal escape over a plane the following dichotomy is necessary.

1. $D_0$ is even, giving an almost simple section $Y$ of $p$-rank two with strongly $p$-embedded $B_0$ and even $O_{p'}(B_0)$.
2. $R\not\le L$, (5) holds, and the plane extends to a triple of $M$. Indeed in $M/L$ the image of $R$ moves $O_p(M/L)$, giving the extension witness in §1. It can be lifted to contain the original plane.

Here $r_p(Y)=2$ since $T\le B$ and triple containment was assumed. Strong embedding and $O_{p'}(Y)=1$ give the almost simple description in [Descent §7](../../HighRank/three/Descent.md). To recall the proof, $O_p(Y)=1$ since otherwise it would lie in $B_0$ and all its conjugates. Every minimal normal product thus consists of nonabelian simple factors divisible by $p$. If two commuting factors occur, including in different minimal normal products, put nontrivial $p$-elements of each in the Sylow of $B_0$ by intersecting that Sylow with the normal products. The centralizer of either element puts the other factor in $B_0$. This puts an entire nontrivial normal product there, impossible. The unique simple factor has trivial centralizer. The dichotomy now follows because (6) would put a triple of $M$ in $X$.

## 4. The even kernel over a triple

Keep the triple case. If $D_0$ is even we give a smaller-section test that includes the situation $Q<R$. There is a section $J$ of $X$ with
$$
\begin{gathered}
 r_p(J)=3,\quad O_{p'}(J)=1,\qquad J=F W S,\quad S\in\operatorname{Syl}_p(J),\\
 F\triangleleft J\ \text{quasisimple},\quad p\mid|F/Z(F)|,\quad
 C_J(F)=O_p(J)\ \text{cyclic, possibly trivial},\\
 W\triangleleft A_J(S),\quad W\ \text{an even }p'\text{-group},\quad [W,F]\ne1 .
\end{gathered}                                                       \tag{7}
$$
In particular $A_J(S)<J$, and $J/C_J(F)$ is almost simple with socle $F/Z(F)$. In the B7 setting $F/Z(F)$ has a proper-section index by pulling back through $X<G$. Parity of $W$ does not assert normality of a Sylow 2-subgroup of $W$.

Here is the adaptation of [Descent §§4–5](../../HighRank/three/Descent.md), included to track the change from a normal 2-group to an even $p'$-group. Write $P_1=TK/K$, $A=A_Y(P_1)$. Then $P_1\le A\le B_0$. We have $D_0\le A$ by coprime generation, since the plane centralizers of any triple of $P_1$ are in $A$. Put $U=O_p(Y)$, $C=C_Y(U)$, $Z=Z(U)$. Then $D_0\le C$ by normal intersection in $B_0$. We have $O_p(C/Z)=O_{p'}(C/Z)=1$. The first follows by taking preimages and using $O_p(C)\le U$. For the second, the inverse image of $O_{p'}(C/Z)$ has central Sylow $Z$ and hence a characteristic normal $p'$-complement. Indeed transfer onto $Z$ raises its elements to the index power, coprime to $p$, giving a kernel precisely the set of $p'$-elements. The complement is then normal in $Y$ and trivial. As $D_0$ is even, $C/Z\ne1$.

Take the socle of $C/Z$, a product of nonabelian simple groups permuted by $Y$ as in [Radical §4](Radical.md). The direct-product proof there requires only that the group have no abelian minimal normal subgroup, which follows here since both cores vanish. Each factor has order divisible by $p$, as otherwise its conjugates generate a normal $p'$-subgroup. The socle is self-centralizing in the sense of having trivial centralizer in $C/Z$. For each factor take the last derived subgroup $F_i$ of its preimage in $C$. These are quasisimple with centers in $Z$, and distinct ones commute by perfection since commutation into the central kernel gives homomorphisms. Each $P_1\cap F_i$ is Sylow there by successive normal intersections. It contains an element $a_i$ of order $p$ outside the center. For this use the elementary central-elements-of-order-$p$ argument of [Intersections §3](../../B7/Intersections.md). If all were central, the Sylow normalizer would act by a $p$-group, and the normal complement argument there would contradict perfection.

Every $d\in D_0$ preserves each $F_i$. Otherwise $a_i^{-1}a_i^d$ would have order $p$ by commutation and projection, and belong to $D_0$ since $a_i\in B_0$. Choose an involution of $D_0$. It moves some $F=F_i$ because $C/Z$ acts faithfully on its socle. This $F$ is not contained in $A$. Indeed if it were, $D_0\cap F$ would be normal in $F$, hence trivial by the $p'$ condition and the $p$-power center, and $[F,D_0]\le D_0\cap F$ would be trivial. There are at most two factors, since any two others give a plane on $a_j,a_k$ extending by $a_i$ and centralized by $F$. Hence $P_1$ preserves $F$ by oddness. Also $r_p(C_{P_1}(F))\le1$, since a plane there would similarly extend by $a_i$. In particular $Z(F)$ is cyclic by the odd rank-one argument in [Overgroups §2](../../B7/Overgroups.md).

Set $J_1=F D_0 P_1$ and $V=C_{J_1}(F)$. Then $(V\cap FD_0)/Z(F)$ is a $p'$-group by projection modulo $F$, and $V/(V\cap FD_0)$ is a $p$-group. Remove the characteristic normal $p'$-complement of $Z(F)$ in $V\cap FD_0$ by the transfer just used, calling the resulting quotient $J$. The kernel centralizes $F$ and intersects it trivially, so its image is again denoted $F$ and no new elements centralize it in the quotient. The image of $V$ is a $p$-group which is cyclic by $r_p(C_{P_1}(F))\le1$. Every normal $p'$-subgroup of $J$ centralizes $F$ by normal intersection, and every normal $p$-subgroup centralizes $F$ by perfection and the centrality of its intersection with $F$. This proves both core assertions. The images $W,S$ of $D_0,P_1$ satisfy (7), the chosen involution surviving because it moved $F$. For normality use $D_0\le A_{J_1}(P_1)\le A$ by coprime generation and the rank tests, then pass to the quotient by [Descent §2](../../HighRank/three/Descent.md). The action on $F/Z(F)$ has kernel $C_J(F)$ since a central change on a perfect group is trivial.

## 5. When both quotients are constrained

In the triple case suppose that both $M/L$ and $Y$ are constrained. Then (5) and (6) hold with $D_0=1$. Indeed $O_p(Y)\le B_0$ commutes with $D_0$ by normal intersection, forcing $D_0=1$. Thus
$$
 Q<R\in\operatorname{Syl}_2(L),\qquad B_0\cong M/L,\quad
 K=N_L(R),\quad [K:R]\text{ odd}.
$$
The $p$-Sylow of $M/L$ is normal. More precisely, for $U=O_p(Y)$ we have
$$
\begin{gathered}
 U=J_0 Z(U),\quad Z(U)\text{ cyclic},\quad
 J_0=\Omega_1(U)\text{ extraspecial of order }p^3\text{ and exponent }p,\\
 \operatorname{SL}_2(p)\le Y/U\le\operatorname{GL}_2(p)
 \quad\text{on }J_0/Z(J_0),\\
 B_0/U\ \text{a line stabilizer},\qquad [Y:B_0]=p+1,\qquad
 |P_1:U|=p,\quad P_1=TK/K .
\end{gathered}                                                       \tag{8}
$$

To prove this, $U$ is nontrivial, of rank at most two since otherwise $N_Y(U)\le A_Y(P_1)$. It cannot be cyclic. In that case the $p$-part of the automorphism group is cyclic by the units calculation in [Graph §3](../../B7/Graph.md), so constraint would force $r_p(Y)\le2$. For rank two use that same section to take a normal plane in $U$. If unique, it is characteristic, normal in $P_1$ and hence extendible to a triple there, again putting $Y$ in the core. Two distinct normal planes intersect in their nontrivial commutator since otherwise they generate an elementary group of rank at least three. Their product is $J_0$ as in [Overgroups §2](../../B7/Overgroups.md). The group $U$ acts trivially on $J_0/Z(J_0)$ since it preserves two lines. The action on $J_0$ is inner by its commutator form, giving $U=J_0 C_U(J_0)$. The latter centralizer is cyclic since any additional order-$p$ element would extend a plane in $J_0$. It equals $Z(U)$ and all order-$p$ elements of $U$ lie in $J_0$ by taking powers in the central product.

The kernel of the action of $Y$ on $J_0/Z(J_0)$ is $U$. It contains $U$ and acts by inner automorphisms on $J_0$. On $Z(U)$ it acts trivially on the unique line $Z(J_0)$ and thus through a $p$-group. Its common kernel on $J_0,Z(U)$ is contained in $U$ by constraint. This proves the assertion. The image of $EK/K$ on the two-space is nontrivial since $U$ has rank two, hence has order $p$ and fixes a unique line. If the full image preserves a line, the inverse plane of that line in $J_0$ is normal in $Y$, contradicting extendibility in $P_1$ as before. Two conjugate transvection groups with distinct fixed lines generate $\operatorname{SL}_2(p)$ by row reduction. The line fixed by $P_1$ has normal inverse plane in $P_1$ and hence its stabilizer in $Y$ lies in $A_Y(P_1)\le B_0$. This stabilizer is maximal by double transitivity on lines, proving (8). Its unipotent subgroup of order $p$ is normal of $p'$-index in the triangular image, proving the assertion on the Sylow of $M/L$.

Thus, for example, if the two constrained hypotheses hold and a Sylow $p$-subgroup of $G$ is abelian, no triple escape exists, since $B_0$ would contain $J_0$ and $T\to P_1$ is an isomorphism. The hypothesis on $Y$ here concerns a largest escape, so the assertion applies if that hypothesis is known for every candidate.

## 6. Transfer and remaining limits

All choices in §§1–5 can use masks, finite automorphisms and products on sections of order at most $|G|$, and subnormal series of length at most $|G|$. The vector space in §1 uses exactly the elements of the chosen $p$-group as its additive table. The averaging operator, class-two calculation, transfer on cosets, use of the cyclic units and two-dimensional row operations thus have primitive recursive bounds in $|G|$. Every simple quotient named in §§3–5 under $K_C(G)$ is obtained by preimages in $X<G$ for the simple $G$ of B7. A $p$-rank bound is passed through $p'$-kernels only. In particular we make no claim about the $p$-rank of the simple central quotient in (7).

No relative uniqueness condition, rank-four hypothesis or classifier for almost simple groups with a strongly embedded subgroup was used. Conditions (3)–(8) are necessary restrictions. In the actual B7 setting [Commutator](Commutator.md) excludes (8) when both quotients are constrained, and [Constrained](Constrained.md) treats constraint on just the escaping side. The nonconstrained cases, the possibility of (7), and the plane alternatives of §3 remain to be resolved.
