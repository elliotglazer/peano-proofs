# A descent for competing 2-locals

This note concerns the third obligation in [B7, §§3–4](../../B7/B7.md). It gives a necessary smaller-section test before the uniqueness hypothesis. It does not assume that hypothesis or any classification of the ambient simple group.

## 1. The local question

Fix an odd prime $p$. Call elementary abelian groups of orders $p^2,p^3$ planes and triples. For a Sylow $p$-subgroup $P$ of a finite $G$, put
$$
 A_G(P)=\langle N_G(D):D\le P,\ r_p(D)\ge2,\ r_p(D C_P(D))\ge3\rangle .
$$
Suppose $r_p(G)=3$ and
$$
 A_G(P)\le M<G,\qquad Q=O_2(M)>1,\qquad N_G(Q)=M.                 \tag{1}
$$
Under the competing-core hypothesis of B7, these hold for each selected prime and any maximal 2-local containing its generated core. Indeed $P\le M$ forces equality of full and local rank. For a 2-local $M$ maximal among 2-locals, its nontrivial 2-core has full normalizer $M$. Another choice in (1) is $M=N_G(O_2(A_G(P)))$ by [Graph, §5](../../B7/Graph.md).

Say a 2-local *escapes* if it is not contained in $M$. An escaping 2-local can be enlarged to $X=N_G(R)$ with $R=O_2(X)\ne1$, by taking a maximal 2-local above it. In this note whenever we require $X<G$ we use that $O_2(G)=1$.

**Theorem 1.** Assume (1) and $O_2(G)=1$. If an escaping 2-local meets $M$ in a triple, take $X=N_G(R)$ as above. Then $R\le M$. At least one of the following holds.

* $Q<R$. In particular $M/Q$ contains a nontrivial 2-subgroup normalized by a triple.
* There is a section $Y$ of $X$ with all of the following properties.
  $$
  \begin{gathered}
  r_p(Y)=3,\quad O_{p'}(Y)=1,\quad
  Y=L W T,\quad T\in\operatorname{Syl}_p(Y),\\
  L\triangleleft Y\text{ quasisimple},\quad p\mid |L/Z(L)|,\quad
  C_Y(L)=O_p(Y)\text{ cyclic},\quad Z(L)\le C_Y(L),\\
  1\ne W\triangleleft A_Y(T),\qquad W\text{ a 2-group},\qquad
  [W,L]\ne1 .
  \end{gathered}                                                       \tag{2}
  $$
  In particular $A_Y(T)<Y$, and $Y/C_Y(L)$ is almost simple with socle $L/Z(L)$. The quotient $Y/L$ is a product of a normal 2-group and a Sylow $p$-subgroup.

Here $W\triangleleft A_Y(T)$ includes $W\le A_Y(T)$. The section $L/Z(L)$ has the proper-section catalogue certificate under $K_C(G)$. The theorem does **not** put the rank-three bound on $Y/C_Y(L)$, since a central $p$-quotient need not preserve rank.

The first possibility is absent if $Q$ is Sylow in $M$. If $Q<R$ and $E\le X\cap M$ is a triple, then in fact $R\le A_G(P_1)$ for any Sylow $P_1$ through $E$, by coprime generation. For $P_1=P$ and $Q=O_2(A_G(P))$, $R$ cannot be normalized by $A_G(P)$ in this possibility.

## 2. Passage through a normal subgroup of order prime to $p$

For $J$ finite, $T\in\operatorname{Syl}_p(J)$ and $D\triangleleft J$ of order prime to $p$, write bars for reduction modulo $D$. Then
$$
             \overline{A_J(T)}=A_{\bar J}(\bar T).                    \tag{3}
$$
Indeed $T\to\bar T$ is an isomorphism, preserving both rank tests. If $\bar g$ normalizes $\bar V$ with $V\le T$, then $g$ normalizes $VD$. The groups $V^g,V$ are Sylow in $VD$, so one may multiply $g$ on the right by $d\in D$ to normalize $V$. To see that $d$ suffices, write a conjugator in $VD=DV$ with its $V$-factor last. This proves surjectivity on each generator. If $r_p(T)\ge3$ then also $D\le A_J(T)$ by generation by the centralizers of planes in a triple of $T$, as in [Graph, §§2,5](../../B7/Graph.md).

We shall use the same lifting of normalizers without a coprime kernel in one restricted situation. If $D\triangleleft J$, $V\le T$, and $T\cap D\le V$, then $V$ is Sylow in $VD$ and the proof still lifts $N_{\bar J}(\bar V)$ to $N_J(V)$. The rank tests then need a separate verification.

## 3. The first descent

Take $X=N_G(R)$ as in Theorem 1 and $E\le X\cap M$ a triple. Choose $T\in\operatorname{Syl}_p(X)$ containing $E$. Extend $T$ to a Sylow $P_1$ of $G$. By conjugating inside $M$ we can first arrange $E\le P$. The two Sylows $P_1,P$ contain the same triple, so [Graph, §4](../../B7/Graph.md) gives $P_1=P^a$ for some $a\in A_G(P)$. Thus $T\le M$ and $A_X(T)\le A_G(P_1)=A_G(P)$ by the two rank tests. In particular
$$
 K=O_{p'}(X)\le A_X(T)\le B=X\cap M,\qquad R\le K .                    \tag{4}
$$
Now $Q\le R$ would imply $Q<R$, since equality forces $X=M$. Otherwise $R<QR$ and the normalizer condition in this 2-group gives
$$
 N_Q(R)>Q\cap R,\qquad N_Q(R)\triangleleft B.
$$
If $N_Q(R)\le K$, it is normal in $K$ by (4), so it is contained in $O_2(K)\le O_2(X)=R$, a contradiction. Therefore $N_Q(R)$ has nontrivial image $U$ in $J=X/K$. By (3), $U$ is normalized by $A_J(\bar T)$. It lies in $A_J(\bar T)$ by generation by centralizers of planes of $\bar E$. This gives
$$
 O_{p'}(J)=1,\quad r_p(J)=3,\qquad
          1\ne U\triangleleft A_J(\bar T),\quad U\text{ a 2-group}.      \tag{5}
$$
It remains to reduce (5) to (2). The argument applies to arbitrary finite groups satisfying (5), with no hypotheses on 2-locals.

## 4. Finding a single component

Write $P$ for the Sylow $\bar T$ of $J$ in (5), and $A=A_J(P)$. Put
$$
 D=O_p(J),\qquad C=C_J(D),\qquad Z=Z(D)=C\cap D .
$$
We have $D\le P\le A$, so $U\le C$ by the normal intersection $[U,D]\le U\cap D=1$. The group $Z$ is a central $p$-subgroup of $C$. The quotient $C/Z$ has trivial $p$-core and $p'$-core. For the first assertion use $O_p(C)\le D$. For the second, the full inverse image of a normal $p'$-subgroup has central Sylow $Z$ and hence a unique normal $p'$-complement by transfer, as in [Intersections, §3](../../B7/Intersections.md). Applying this to $O_{p'}(C/Z)$ makes the complement characteristic in $C$, hence trivial by (5).

The socle of $C/Z$ is a direct product of nonabelian simple groups of order divisible by $p$. Here the socle is the product of the minimal nontrivial normal subgroups. The direct-product argument is given in [Overgroups, §3](../../B7/Overgroups.md). A factor of order prime to $p$ would give a minimal normal product of order prime to $p$. The centralizer of the socle is trivial since any nontrivial normal subgroup in it contains a minimal normal subgroup, whereas the socle has trivial center.

For each simple factor take the last derived subgroup $L_i$ of its inverse image in $C$. It is perfect, maps onto the factor and has kernel $Z(L_i)=Z\cap L_i$. Thus it is quasisimple. Distinct $L_i$ commute, since the commutators of the inverse images are central and $L_i$ is perfect. The factors are permuted by $J$, because every automorphism of $C/Z$ permutes the simple direct factors of its socle. Each $L_i$ is subnormal in $J$, so $P_i=P\cap L_i$ is Sylow in $L_i$ by successive normal intersections. There is an element $x_i$ of order $p$ in $P_i$ outside $Z(L_i)$. Otherwise all elements of order $p$ in $L_i$ would be central, giving a normal $p'$-complement by [Intersections, §3](../../B7/Intersections.md), impossible for a perfect group with nontrivial $p$-part.

In fact $U$ normalizes each $L_i$. If $u\in U$ carries $L_i$ to a different factor, then $x_i^{-1}x_i^u$ is a nonidentity element of order $p$ by commutation and projection on the two simple factors. It belongs to $U$ since $x_i\in P\le A$, impossible. Moreover $U$ moves some $L_i$ by conjugation since it lies in $C$ and acts faithfully on the socle modulo $Z$. If $L_i\le A$ then $[U,L_i]\le U\cap L_i=1$, because the intersection is normal in $L_i$ and its center has $p$-power order. Hence some $L=L_i$ satisfies
$$
                         [U,L]\ne1,\qquad L\not\le A.                  \tag{6}
$$

There are at most two factors. Indeed if there were three or more, for each $i$ choose distinct other indices $j,k$. The plane generated by $x_j,x_k$ extends by $x_i$ to a triple in $P$. Hence $L_i\le C_J(\langle x_j,x_k\rangle)\le A$, contrary to (6). Now $P$ normalizes each factor by oddness. Also
$$
                          r_p(C_P(L))\le 1.                            \tag{7}
$$
A plane therein would extend by $x_i\in L$ chosen above, giving $L\le A$. In particular $D$ is cyclic or trivial since $D\le C_P(L)$ and noncyclic odd $p$-groups contain planes. The same holds for $Z(L)$.

## 5. Removing the extra centralizer

Form $J_1=L U P$ using normality of $L$ under $U,P$ and of $U$ under $P$. Write $F=C_{J_1}(L)$. Then
$$
 (F\cap LU)/Z(L)\ \text{is a 2-group},\qquad F/(F\cap LU)\ \text{is a }p\text{-group}.
$$
For the first assertion map $F\cap LU$ into $LU/L$, for the second map $F$ into $J_1/LU$. The central Sylow $p$-subgroup $Z(L)$ therefore has a unique normal $p'$-complement in $F\cap LU$ by the same transfer argument. Call this 2-group $R_1$. It is normal in $J_1$, being characteristic in $F\cap LU$, and $R_1\cap L=1$.

In $Y=J_1/R_1$ the image of $L$ is again $L$, its centralizer is exactly $F/R_1$, and this centralizer is a $p$-group. Indeed a commutator with $L$ killed by the quotient lies in $L\cap R_1=1$. Since $P\cap F$ is Sylow in $F$, (7) implies that $F/R_1$ is cyclic or trivial. The image $T$ of $P$ is isomorphic to $P$ and Sylow in $Y$. Any normal $p'$-subgroup of $Y$ has trivial intersection with $L$ and therefore centralizes $L$, so it is trivial. Any normal $p$-subgroup meets $L$ in its center or a subgroup thereof, so it centralizes $L$ by perfection. This proves $O_p(Y)=C_Y(L)$.

Finally $A_{J_1}(P)\le A_J(P)$, and $U\le A_{J_1}(P)$ by coprime generation. Its image $W$ is nontrivial by (6), normal in $A_Y(T)$ by (3), and still acts nontrivially on $L$. Conjugation on $L$ induces a faithful action of $Y/C_Y(L)$ on $L/Z(L)$ since any automorphism of a perfect group acting trivially modulo the center is trivial. The image contains the inner automorphisms. This proves (2) and Theorem 1.

## 6. The cyclic centralizer when the component is simple

Here is a sharpening that keeps the odd-prime rank of the new section exactly two. For a prime $p$, a strongly $p$-embedded subgroup $B<J$ has $p\mid |B|$ and $p\nmid|B\cap B^g|$ for all $g\in J\setminus B$.

**Theorem 2.** Suppose (2) holds with $C=C_Y(L)\ne1$ and $Z(L)=1$. Then $Y$ has an almost simple section $J$ with socle $L$, $r_p(J)=2$, and a strongly $p$-embedded subgroup $B$ with $O_2(B)\ne1$. More precisely one may take $J=L\bar W$ if $r_p(L)=2$. If $r_p(L)=1$ one may take $J=L\bar W\langle\bar u\rangle$ with $u\in T$ of order $p$ inducing an outer automorphism of order $p$ on $L$. Bars here denote images in $Y/C$. The group $\bar W$ is a nontrivial normal subgroup of $B$ in both cases.

Put $A=A_Y(T)$, $V=T\cap L$, $Z=\Omega_1(C)$. Since $C\triangleleft Y$ is a $p$-group, $C\le T$. Also $W$ centralizes $C$ by normal intersection inside $A$. Thus $Z$ lies in $Z(Y)$ by cyclicity of $C$ and generation by $L,W,T$. The product $VC$ is direct, so $1\le r_p(V)\le2$.

If $r_p(V)=2$, let $Y_1=L W C$. Its Sylow $p$-subgroup $T_1$ is $VC$, since $V$ is Sylow in $L$ and $Y_1/LC$ is a 2-group. Each line of $\bar T_1$ lifts to a line $\langle v\rangle$ of $V$. This line belongs to a plane of $V$ by adjoining a central line or, if the given line is central, a different line. Thus $\langle v,Z\rangle$ is a plane in a triple of $T$.

If $r_p(V)=1$, then $V$ is cyclic. Take a triple $E\le T$. As $r_p(VC)=2$ there is $u\in E\setminus VC$. Its action on $L$ is outer, since $T\cap LC=VC$. Set $Y_1=L W C\langle u\rangle$. This is a subgroup because $u$ normalizes $L,W,C$. Its Sylow $p$-subgroup is $T_1=VC\langle u\rangle$, and $\bar T_1=\bar V\langle \bar u\rangle$ has rank two by cyclicity of $V$ and centrality of $\Omega_1(V)$ in $T$. Every element $\bar x$ of order $p$ in $\bar T_1$ lifts to an element $x=v u^d$ with $v\in V$ and $0\le d<p$. Then $x^p\in L\cap C=1$. If $d\ne0$, $\langle x,Z\rangle$ extends by $\Omega_1(V)$, and if $d=0$ it extends by $u$.

In both cases $J=Y_1/C$ is almost simple with socle $L$ as in §5, and $B=(A\cap Y_1)/C$ is proper because $L\not\le A$. For each line $\langle\bar x\rangle\le\bar T_1$ we have constructed an order-$p$ lift $x$ such that $\langle x,Z\rangle$ extends to a triple in $T$. The plane $\langle x,Z\rangle$ is characteristic in $C\langle x\rangle$. Indeed an order-$p$ automorphism of the cyclic $C$ of order $p^a$ acts by $1+b p^{a-1}$ for $a\ge2$, and for $a=1$ the action is trivial. In either case
$$
                   (c x^i)^p=c^p\qquad(c\in C).
$$
This follows since the sum of the $p$ successive powers of the acting unit is $p$ modulo $p^a$ by oddness. The elements killed by $p$ in $C\langle x\rangle$ are precisely the indicated plane. Its normalizer in $Y$ lies in $A$ by the extension. The preimage of $N_J(\langle\bar x\rangle)$ in $Y_1$ normalizes $C\langle x\rangle$, hence lies in $A$. Therefore all line normalizers in $\bar T_1$ lie in $B$.

Also $N_J(\bar T_1)\le B$ since the full preimage $T_1$ of $\bar T_1$ has rank three in $Y$. This and the line centralizers suffice. If a nontrivial $D_1$ is Sylow in $B\cap B^g$ for $g\notin B$, choose a Sylow $S_1$ of $B^g$ through $D_1$. If $D_1<S_1$, some $s\in N_{S_1}(D_1)\setminus D_1$ centralizes a line of $D_1$ by the fixed point count for its action on $D_1$. The centralizer of this line lies in $B$ by conjugating the line into $\bar T_1$ inside $B$. Thus $\langle D_1,s\rangle\le B\cap B^g$, a contradiction. Hence $D_1$ is Sylow in both $B$ and $B^g$. Conjugacy of the Sylows inside their respective groups now gives $g\in B$ by $N_J(\bar T_1)\le B$. This proves strong embedding. Finally $1\ne\bar W\triangleleft B$ since $W$ has order prime to $p$ and $W\triangleleft A$.

This proof used $Z(L)=1$ both for $VC=V\times C$ and to lift $v u^d$ to order $p$. When $Z(L)>1$, one still has the useful restriction
$$
                 1\ne Z(L)\le (T\cap L)' .                            \tag{8}
$$
Indeed transfer in $L$ to the abelianization of $T\cap L$ kills a central element $z$ by perfection, while it maps $z$ to the class of $z^{[L:T\cap L]}$. The exponent is prime to $p$ and $Z(L)\le C$ is a $p$-group. In particular the nontrivial-center case has nonabelian Sylow $p$-subgroup in $L$.

## 7. Strong embedding and the plane threshold

**Theorem 3.** Assume (1), $O_2(G)=1$, and $M$ strongly $p$-embedded in $G$. In Theorem 1 the threshold for an escaping 2-local can now be lowered to a plane. The first possible outcome is $Q<R\le M$, with $R/Q$ normalized by a plane in $M/Q$. The second possible outcome can be replaced by an almost simple section $J$ of $X$, of $p$-rank two or three, having a strongly $p$-embedded subgroup $B_0$ with $O_2(B_0)\ne1$.

Indeed set $B=X\cap M$ as in §3. The intersection test for strong embedding restricts immediately to $B<X$. For a plane $E\le B$ the centralizers of its lines in $X$ lie in $B$. Thus $K=O_{p'}(X)\le B$ by coprime generation. In particular $R\le M$. As in §3, either $Q<R$ or $N_Q(R)$ maps to a nontrivial normal 2-subgroup of $B_0=B/K$. In the latter case $J=X/K$ has rank two or three and $B_0$ is strongly $p$-embedded. The argument of [Intersections, §2](../../B7/Intersections.md) applies. In brief, $O_p(J)=O_{p'}(J)=1$, the first equality by strong embedding and the second by construction. If a minimal normal product has two factors or two minimal normal products occur, nonidentity $p$-elements from commuting factors can be chosen inside one Sylow of $B_0$. Each puts the other factor in $B_0$ by its centralizer. The whole normal product would lie there, impossible. Thus $J$ is almost simple.

In particular, under strong embedding the full local uniqueness conclusion follows from these two smaller tests.

1. No plane of $M/Q$ obtained from a plane of $M$ normalizes a nonidentity 2-subgroup there.
2. No almost simple section of a proper 2-local of $G$, of $p$-rank two or three, has a strongly $p$-embedded subgroup with a nontrivial normal 2-subgroup.

An elementary sufficient condition for the first test is $Q\in\operatorname{Syl}_2(M)$. The second test involves only almost simple groups with *proper* catalogue socle. If it holds and the first test fails, the proof still forces $Q<R$ in every maximal escaping 2-local through a plane.

Theorem 3 is a reduction of the local uniqueness condition when strong embedding is given. It does not rule out strong embedding in $G$ itself. In particular one may not apply the second test to $G$.

## 8. Checks and limits of the reduction

* The descent uses the exact product $D C_P(D)$ in the core test. In (3) the kernel has order prime to $p$, and hence preserves the Sylow on which the test is made. Later quotients by a $p$-kernel are handled separately. For example an extraspecial group of order $p^5$ and exponent $p$ has rank three, but the quotient by its center has rank four. In the model on $\mathbf F_p^4\times\mathbf F_p$ with multiplication $(v,s)(w,t)=(v+w,s+t+\langle v,w\rangle)$ for a nondegenerate alternating form, the commuting subspaces are exactly the totally isotropic ones, of maximum dimension two. This gives both ranks directly.
* The local condition $N_G(Q)=M$ is used when $Q=R$. Without it, the normalizer of $Q$ could be the escaping 2-local and the normalizer growth argument would give nothing. The conclusion that $N_Q(R)$ survives modulo $K$ in §3 uses $K\le B$, not merely $R\le B$.
* If $L$ is the unique component in (2), $Z(L)=1$ and $C=1$, the outcome is already almost simple of rank three. It imposes the generated-core test, a weaker condition than strong embedding. If $C\ne1$ then the reduction to a rank-two section in §6 does not require a Sylow of the full $Y/C$ to have rank two. These cases should be kept separate.
* All choices can be made by finite subgroup, quotient and conjugator searches. The socle argument uses only normal subgroups of the current quotient and stable terms of derived series, each chain of strict inclusions having length bounded by the ambient order. All spaces and products used in the rank tests are inside the finite groups under consideration. Induction on truth of the catalogue assertion does not enter these arguments.

The unresolved tests after Theorem 1 concern larger normal 2-subgroups, proper almost simple sections with generated or strongly embedded local cores, and the central extensions subject to (8). Even exclusion of these three phenomena would establish only local uniqueness through triples. A further argument is needed for planes not lying on triples and for the alternatives at lines.
