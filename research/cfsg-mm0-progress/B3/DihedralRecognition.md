# B3.17 · The mixed action and full dihedral recognition

**Theorem.** Assume B1. Every finite nonabelian simple group with dihedral Sylow 2-subgroups, including Sylow order four, is an odd $\operatorname{PSL}_2(q)$ or $A_7$. It consequently has a catalogue witness by [B3](B3.md).

Use order induction through simple sections with these Sylow groups. The base is [B3.11](KleinRecognition.md). For larger Sylow groups the fusion, character and local analysis is in [B3.12](DihedralColumns.md) and [B3.13](DihedralStructure.md). With no mixed reflection, [B3.14](DihedralActions.md), [B3.15](DihedralLinear.md) and [B3.16](SevenPoints.md) finish the proof. This note rules out the mixed reflection. The second maximal subgroup is treated by a specialization of the [source linear analysis](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/ThirdParty/QiuzhenCFSG/GorensteinWalter/Section4/SecondCaseLinearAlignedSylowLeComponent.lean), using the graph argument already proved for a four-group.

## 1. The centralizer must be maximal

Retain $S=\langle a,x\rangle$ of order $2L$, $A=\langle a\rangle$ of order $L\ge4$, $t=a^{L/2}$, $H=C_G(t)=US$, $U=O(H)$, $r=[G:H]$, and write $F=F(U)$ and $A_p=O_p(U)$. Suppose $1<X=C_{A_p}(s)<A_p$ for a reflection $s$ and odd prime $p$. In particular $U\ne1$. B3.13 gives a unique maximal overgroup $\widehat H=N_G(U)$ of $H$, since every such maximal subgroup has $U$ as its odd core.

If $\widehat H>H$, write $V=O_2(\widehat H)$. Then $L=4$, $V$ is a four-group centralizing $U$ and $\widehat H/U=S_4$. One reflection class centralizes $U$ and $s$ represents the other. Put $m=[U:C_U(s)]$. We claim $m\le7$ **even before** showing the inverted elements form a subgroup. Indeed the three signed degrees $a_1,c,d$ in B3.12 have magnitudes at least four. Their $U$-fixed traces at $t$ are their full values by B3.12 §2. The same holds at the other two involutions of $V$, conjugate to $t$ in $\widehat H$ which normalizes $U$. Thus the nonzero complement of the $U$-fixed space restricts to a multiple of the regular representation of $V$. The two inequalities of B3.15 §5 therefore apply, using just $k=2(m+1)$ and $l^2=4(m-1)^2$ in B3.12:
\[
                 3/5<2(k^2-l^2)/r\le \frac{4m}{(m+1)^2}
                                            \frac{32}{21}.
\]
Consequently $m$ is an odd prime, since it exceeds 1 and is at most seven. But $N_U(X)$ contains $C_U(s)$ properly. Indeed $C_U(s)$ normalizes $X$, and $N_{A_p}(X)>X$ by the normalizer condition. Thus $N_U(X)=U$. Also $N_S(\langle t,s\rangle)=S$ normalizes $X$. Hence $N_G(X)$ contains $H$, contrary to the maximal subgroup different from $\widehat H$ in B3.14 (1). This proves $\widehat H=H$.

## 2. A projection into the odd torus

Consider a maximal subgroup $M$ of the type in B3.14 (1). More generally suppose $M$ is maximal with a nonsolvable final derived subgroup $D$ satisfying
\[
     t\in D,\qquad [D,Y]=1,\qquad D/Z(D)=E,\qquad
     Z(D)=D\cap Y,\qquad Y=O(M),
\]
where $E$ is the simple group of B3.13 for $M$. In particular $\bar M=M/Y$ embeds in $\operatorname{Aut}(E)$ and $Y\le U$. We use bars for this quotient. Write $\bar K=O(C_E(\bar t))$. For $A_7$ it has order three. In the linear case $E=\operatorname{PSL}_2(q)$ write
\[
     q=\ell^f,\qquad \delta\in\{1,-1\},\quad q\equiv\delta\bmod4,
     \qquad k_1=|\bar K|=(q-\delta)_{\rm odd}.
\]
Here the subscript denotes the odd part. The centralizer in $D$ maps onto $C_E(\bar t)$ since a lift of a centralizing element sends $t$ to an involution in $tZ(D)$, necessarily $t$.

We claim
\[
                          \overline{F\cap M}\le\bar K .        \tag{1}
\]
For $A_7$ this follows from $\bar M=E$. In the linear case the preimage of $\bar K$ inside $D$ is abelian, since the kernel is central and the image cyclic. Its subgroup $K$ of order $k_1$ is unique, since $Z(D)$ has order a power of the defining prime by B3.13 §2. Thus $K\le U$ and is normalized by $C_M(t)$. For a $p$-element $v\in F\cap M$ the $p'$-part of $K$ commutes with $v$, since the commutators lie both in that part and in $A_p$.

Suppose $\bar v$ has nontrivial field projection. Taking powers we can arrange the field projection has order $p$ and acts as raising to the power $b$, where $q=b^p$. The action on the torus of $\bar t$ raises eigenvalue ratios to the power $b$ or $-b$ by the two eigenlines, hence $(k_1)_{p'}\le b+1$ as in B3.11 §1. But $b\equiv q\bmod4$ and
\[
                    j=(b^p-\delta)/(b-\delta)
\]
is odd and divides $k_1$. If $p\nmid b-\delta$, then $p\nmid j$ by reduction modulo $p$. Otherwise $j$ has $p$-part exactly $p$ by binomial expansion. For $b\ge5$,
\[
                    (k_1)_{p'}\ge j/p\ge
                    (b^3-1)/(3(b+1))>b+1 .
\]
For $b=3$ we have $\delta=-1$ and $p\nmid b-\delta$, so $j=(3^p+1)/4\ge7>b+1$. This is impossible. With trivial field projection $\bar v$ has odd order in $\operatorname{PGL}_2(q)$, hence belongs to $E$ and to $\bar K$. This proves (1).

The maximal subgroup of B3.14 (1) satisfies $F\cap Y\ne1$. To see this, use there $X=C_{A_p}(s)$ and $N_{A_p}(X)\le M$. In the linear case $s$ inverts $\bar K$, since it is a projective involution distinct from $\bar t$ centralizing $\bar t$. In the $A_7$ case $s\in D$. If it centralizes $\bar K$ then by (1) it centralizes $N_{A_p}(X)$ modulo $Y$, and it centralizes $Y$ itself. Its commutators on $N_{A_p}(X)$ would lie in $Y$, fixed and inverted by $s$, so would vanish, impossible since $N_{A_p}(X)>X$. Thus in either case (1) gives $X\le Y$.

## 3. Maximizing the perfect subgroup

Among the maximal subgroups of §2 with $F_0=F\cap Y\ne1$ choose $M$ with $|D|$ largest. Then
\[
                     N_G(Z)\le M\qquad(1\ne Z\le F_0).         \tag{2}
\]
Indeed $N_G(Z)$ contains $D$. A maximal $M'$ containing this normalizer cannot have self-centralizing Fitting subgroup. Apply the comparison from $H$ in B3.10 §3 via $Z$. The primes of $F(H)$ include 2 and an odd prime, and the corresponding prime cores of $M'$ lie in $H$. The other prime cores meet $H$ trivially and are inverted by $t$. Thus $t$ acts centrally on $F(M')$ in the sense of its automorphism group. If $F(M')$ were self-centralizing then $[D,t]\le F(M')$, impossible since its image in $E$ is the whole simple group.

Therefore B3.13 §2 supplies $D',Y',E'$ as in §2 for $M'$. Since $D$ is perfect and $D'$ the final derived subgroup, $D\le D'$. In particular $t\in D'$. By (1) the image of $Z$ modulo $Y'$ is in $E'$ and centralizes the image of $D$. That latter image is nonsolvable, since $Y'$ is solvable. But a nonidentity element of the odd torus in the linear model has cyclic centralizer, and an element of order three in the indicated odd subgroup for $A_7$ has centralizer of order 36, solvable directly from its action on the three moved points and four fixed points. Thus $Z\le Y'$. The choice of $M$ gives $D=D'$ and $M'=N_G(D)=M$, proving (2).

Choose a Sylow 2-subgroup of $M$ centralizing $t$. This is possible because $t$ is conjugate in $D$ to the central involution of a Sylow subgroup of $M$. In detail, each such Sylow subgroup meets $D$ in a Sylow subgroup of $D$, of index at most two in the larger 2-group. A central involution can be taken inside $D$, and all its involutions are conjugate by conjugacy in $E$ and the odd kernel. By Sylow conjugacy in $H$ we may conjugate our choice of $M$ to arrange
\[
            T=S\cap M\in\operatorname{Syl}_2(M),\qquad
            T_0=T\cap D\in\operatorname{Syl}_2(D) .
\]
The choice of largest order is preserved by this conjugation. Now $T_0$ is dihedral or a four-group containing $t$. Choose a reflection $s\in T_0$ inverting $\bar K$. For the linear group every reflection of $S$ inside $T_0$ does so. For $A_7$ take one of the transposition lifts in the involution centralizer as in B3.14 §3.

Let $K$ in either model denote the subgroup inverted by $s$ in the preimage of $\bar K$ in $D$. It is cyclic and maps isomorphically onto $\bar K$. Indeed the preimage is abelian of odd order and the kernel is central, so splitting into the fixed and inverted subgroups gives this assertion, even if the kernel has order divisible by three for $A_7$. In the linear case this agrees with §2. We obtain
\[
       F\cap M=F_0\times J,\quad J=K\cap F,\qquad
       C_{F\cap M}(s)=F_0 .
\]
For this, use (1) and decompose an element of $F\cap M$ into its $s$-fixed and inverted parts inside $F\cap M$. The former lies in $Y$, and the latter in $D$ because $s\in D$ and inverted odd elements are commutators with $s$. It therefore lies in $K$.

In fact $C_F(s)=F_0$. Otherwise the nilpotent normalizer condition inside $C_F(s)$ would contradict (2). Hence
\[
      B_s=C_U(s)\le M,\qquad N_S(\langle t,s\rangle)\le M,
      \qquad U\cap M=K B_s .                                  \tag{3}
\]
The first two groups normalize $F_0$, and the last assertion uses the same decomposition into fixed and inverted factors, with the inverted factors again in $D$ and hence in $K$. In particular $|T|\ge8$. We also have $N_G(F_0)=M$. Indeed $H\cap M$ normalizes $F_0=F\cap Y$, while $D$ centralizes $F_0$, and $M=D C_M(t)$ by conjugacy of the involutions of $D$.

A 2-element of $H\cap M$ centralizing $F\cap M$ centralizes $U$. To see this, on each prime core $A_b$ of $U$ apply the coprime observation of B3.10 §2 with the acting $b$-group $F_0\cap A_b$. Its fixed subgroup lies in $C_F(F_0)\le M$ by (2), using the commuting prime factors of $F$. Hence the 2-element centralizes $F$, and then $U$ by the fixed-discrepancy argument of B3.13 §3. This excludes the $A_7$ model. Indeed one reflection of $T_0$ centralizes $\bar K$, hence centralizes $F\cap M$ by (1) and centralization of $Y$, as in §2. Thus it centralizes $U$, contradicting $C_S(U)\le A$ by §1 and B3.13.

From now on $E=\operatorname{PSL}_2(q)$. Every reflection of $T_0$ gives the same fixed group $F_0$ by the above proof. Every rotation in $T_0$ centralizes $F\cap M$ by the torus action and centralization of $Y$, hence centralizes $U$. The cyclic torus $K$ is normal in $H\cap M$ by its characterization in §2.

## 4. The prime lines

Each prime dividing $|F|$ divides $k_1=|K|$. To prove this take first $p\mid |F_0|$ and put $X=F_0\cap A_p$. We have $X<A_p$ since otherwise $H\le N_G(X)\le M$, impossible by maximality of $H$. By (2) and the normality of $F_0$ in $M$,
\[
           N_{A_p}(X)=A_p\cap M=X\times J_p,\qquad
           J_p=J\cap A_p\ne1
\]
by the normalizer condition. For a prime $b\mid |F|$ outside the support of $F_0$, $A_b$ centralizes $F_0$, so $A_b\le J$. This proves the claim. In particular $k_1>1$.

The group $X$ is cyclic. As in B3.11 §3, distinct $H$-conjugates of $X$ intersect trivially. If $1\ne z\in X\cap X^g$ with $g\in H$ then $D^g\le C_G(z)\le M$ by (2), whence $D^g\le D$ by perfectness. Thus $g\in N_G(D)=M$ and $X^g=X$. If $A_p\le M$ take $g\in H\setminus M$. Otherwise take $g\in N_{A_p}(X\times J_p)\setminus(X\times J_p)$. In either case $X^g$ is inside $X\times J_p$ and projects injectively onto a subgroup of $J_p$, proving cyclicity. Since $p$ was arbitrary, $F_0$ is cyclic.

Write $P,P_0$ for the unique order-$p$ subgroups of $X,J_p$ respectively, and put $E_0=P\times P_0$. Then
\[
 N_G(P)=M,\qquad N_U(P)=U\cap M,\qquad
             p_0=[N_U(E_0):N_U(P)]\le p .
\]
Indeed $P$ is characteristic in $F_0$ and (2) applies. The group $N_U(P)$ preserves $E_0$ as the subgroup killed by $p$ in $A_p\cap M$. The orbit of $P$ under $N_U(E_0)$ has odd length and is stabilized by $s$, whose only two fixed lines are $P,P_0$. Thus $P_0$ is excluded from that orbit.

Put $Z_0=F\cdot (U\cap M)$, a subgroup of $U$ by normality of $F$. We claim that for some prime $p\mid |F_0|$ one has
\[
                            [U:Z_0]\le p .                     \tag{4}
\]

Suppose first that $P\le Z_2(A_p)$, the second centre of $A_p$. If $A_p\le M$ then $E_0$ is characteristic in $A_p$ and $[U:U\cap M]=p_0$. Otherwise $Z(A_p)\cap X=1$ by (2), and $Z(A_p)$ is inverted by $s$, hence lies in $J_p$. Now apply the calculation in B3.11 §4 to the elements $Q$ killed by $p$ in $Z_2(A_p)$. Explicitly, they form a characteristic subgroup containing $E_0$, their commutators with $A_p$ lie in $P_0$, and $C_Q(P)=E_0$. Thus either $Q=E_0$ and again $[U:U\cap M]=p_0$, or $|Q|=p^3$, $p_0=p$, and $[U:N_U(E_0)]\le p$ by counting the planes through $P_0$ in $Q$. In the latter case $Q\le F$ realizes the entire $N_U(E_0)$-orbit on $P$, hence $N_U(E_0)=Q N_U(P)\le Z_0$. This proves (4) and also
\[
                 [U:U\cap M]\le p p_0                          \tag{5}
\]
in all these cases.

Suppose instead that for every such prime $P\nleq Z_2(A_p)$. For each prime in question $s$ inverts $Z_2(A_p)$, since a nontrivial fixed subgroup would contain $P$ by cyclicity of $X$. Therefore $W=[U,s]$ centralizes $Z_2(A_p)$, by the centrality of inversion on the abelian group $Z_2(A_p)$ and the inverted generators of $W$. But $P$ cannot centralize $Z_2(A_p)$. Otherwise $Z_2(A_p)\le N_G(P)=M$, so it is contained in $J_p$, hence centralized by $X$. Since $A_p=X[A_p,s]$, this would place $Z_2(A_p)$ inside $Z(A_p)$, impossible since $A_p$ is nonabelian.

It follows that $F\cap W$ has trivial fixed subgroup under $s$, since any nontrivial fixed subgroup would contain one of the $P$. Hence $s$ inverts $F\cap W$, and $W$ centralizes this abelian subgroup by the same inverted-generator argument. But $W$ is normal in $U$ and $F(W)\le F\cap W$. Thus $W\le F(W)$ by solvability. Consequently $W$ is abelian inverted by $s$, equals $I_s$, and lies in $F$. This gives $U=W B_s=Z_0$, proving (4) as well. We retain the stronger conclusion of this last alternative for §6.

## 5. There is no outer reflection

Suppose $T_0<T$. Then $T_0$ has index two in $T$. Choose a reflection $v\in T\setminus T_0$. The odd torus of $\bar v$ in $E$ has order $h=(q+\delta)/2$ by B3.13 §4. Its unique lift of order $h$ inside $D$ is centralized by $v$ and inverted by $t$. Transport by an involution swapping $t,v$ as in B3.12. We obtain a subgroup $R\le U$ of order $h$ inverted by $v$.

We show $R\cap Z_0=1$. First $C_Y(F_0)$ has prime support contained in the prime support of $F$, hence of $K$. Indeed an element there of prime order outside the support of $F$ centralizes both $F_0$ and $J\le D$. It centralizes $F$ by the same argument as in §3, which used just coprimality with the prime cores of $U$. Since $Y\le U$, this forces the element into $F$ by solvability, impossible.

The group $\operatorname{Aut}(F_0)$ is abelian by cyclicity. Therefore
\[
              [U\cap M,v]\le (U\cap M)\cap DY\cap C_G(F_0)
                             = K C_Y(F_0).
\]
The first inclusion uses the abelian quotient $M/DY$. For equality project to $E$ and use that the odd subgroup centralizing $\bar t$ there is $\bar K$, with $K$ centralizing $F_0$. The subgroup $K C_Y(F_0)$ is normal in $U\cap M$ by the intersection formula. Hence $F\cdot K C_Y(F_0)$ is a subgroup normal in $Z_0$, and
\[
                   [Z_0,v]\le F\cdot K C_Y(F_0).
\]
Its order has primes only from $k_1$. But every element of $R\cap Z_0$ is inverted by $v$, hence belongs to $[Z_0,v]$ by odd order. Since $h$ is coprime to $k_1$, this proves disjointness.

Now $h\le[U:Z_0]\le p$ by (4), while $p\mid k_1$ and $4k_1\mid q-\delta$ imply $h\ge2p-1>p$. This excludes the outer case. Compare [the source disjointness step](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/ThirdParty/QiuzhenCFSG/GorensteinWalter/Section4/SecondCaseLinearOuterDisjoint.lean).

Thus $T=T_0$. By §3 every reflection of $T$ has the same fixed group $F_0$ in $F$. Since $T$ has order at least eight, its rotations are characteristic and its reflections are exactly its noncentral involutions. Thus $N_S(T)$ normalizes $F_0$, so lies in $M$ and equals $T$. The normalizer condition forces
\[
                    S=T=T_0\le D,\qquad [A,U]=1 .             \tag{6}
\]
The centralization follows from §3.

## 6. The graph contradiction

Since $A$ centralizes $U$, every reflection acts on $U$ like $s$. If $I_s$ is an abelian subgroup, then $U=I_s\rtimes B_s$, $I_s=[U,S]\triangleleft H$, $B_s=C_U(S)$ and $I_s\ne1$ since $J\ne1$. The proof in B3.15 §§1–4 applies directly. In its maximal-centralizer case that proof needs just these conditions, with no hypothesis on centralizers of elements of $I_s$ until §5 there. It would give $B_s=1$, impossible since $F_0\le B_s$. Thus the last alternative of §4 is excluded. Choose the prime $p$ there with $P\le Z_2(A_p)$, so (5) holds.

Set $d_0=[U:U\cap M]$. We have
\[
               3\le p_0\le p,\qquad d_0\le p p_0 .
\]
Indeed the only new point is the lower bound. In §4 either $p_0=p$ or $p_0=d_0$, and $d_0>1$ by (6) and maximality of $H$. Since $S\le D$, the full linear centralizer torus has order $L k_1=(q-\delta)/2$, and $q\ge4p-1\ge11$. In particular $q\ne9$. By the odd extension argument of B3.11 §1, $D=E$. That calculation for the defining prime uses only $q>9$ in the case of more than one field dimension.

Write $R_0=q(q+\delta)/2$, the number of involutions of $D$. As in B3.11 §1, the subgroups of order $p$ in $D$ correspond bijectively to these involutions, by their even tori. This uses $p\mid k_1$ and coprimality of the two torus orders. For any four-group $V'$ of $D$ we have
\[
                            C_G(V')\le M .                     \tag{7}
\]
Move it into $S$ by $D$-conjugation. There it has the form $\langle t,s'\rangle$ and its centralizer is $V' C_U(s')$ by $H=US$ and the dihedral centralizer in $S$. This lies in $M$ by §3 for every reflection $s'$.

We spell out why the graph proof of B3.11 §§4–6 applies. Use the vertices $P^g$, with $P$ the order-$p$ subgroup of $F_0$, and the groups $P^g\times D^g$. First the $G$-conjugates of $P$ in $E_0$ are precisely its $N_U(E_0)$-orbit. For $P^g\le E_0$, $t\in M^g$ and all involutions of $M$ are conjugate in $D$ by (6). Thus $P^g=P^a$ for some $a\in H$. Then $E_0\le A_p\cap M^a=(X\times J_p)^a$, giving $E_0=E_0^a$ by taking elements killed by $p$. The group $S$ normalizes $P$ and $E_0$ by (6) and §4, so $a$ can be taken in $U$.

The degree is therefore $(p_0-1)R_0$ as in B3.11 §5, and the two projections of each neighboring line are nontrivial. The centralizer inside $P\times D$ of such a line is $P$ times the even torus, whose order is now $L k_1$. It has exactly one order-$p$ subgroup in its torus factor and has order prime to $\ell$. The exclusion of four-groups in both centralizer tests of B3.11 §6 uses precisely (7). In the present case a subgroup of $D$ with no four-group has cyclic Sylow 2-subgroups, so is still solvable by cyclic Sylow transfer and B1. The same proof by a minimal normal subgroup therefore shows that two distinct order-$p$ subgroups in it force a nontrivial translation kernel and a common affine point, and that there are at most $q$ such subgroups. The count of minimal invariant translation groups and the second centralizer test are unchanged. Consequently B3.11 (8) yields
\[
  [G:M]\ge(p_0-1)R_0\left((p_0-1)(R_0-1)-q(q-1)/p\right)
                    >8p^4p_0^2 .
\]
The strict inequality uses $R_0\ge6p^2$ and $p_0\ge3$ as in B3.11 §7.

But both reflection indices in B3.12 are $k_1 d_0$ by (3) and (6), so $r\le(15/4)(L k_1 d_0)^2$ by its equation (4). Also $[M:C_M(t)]=R_0$. Thus
\[
      [G:M]=\frac{r d_0}{R_0}
           \le\frac{15(q-\delta)^2}{8q(q+\delta)}\,d_0^3
           <3d_0^3\le3p^4p_0^2 ,
\]
a contradiction. This finishes the mixed case, hence the dihedral theorem.

## 7. Realization and scope

As in B3.11 §8, order induction uses the finite list of simple sections of the root table. At each stage the induction premise is restricted to smaller sections with dihedral Sylow groups. Maximal subgroup and normalizer tests, field projection tests, Sylow choices and the graph count use the same bounded tables and mask searches as B3.10–16. All inequalities are products and comparisons on their lengths or the bounded character data, with denominators cleared. In particular no recognition of other simple types or classification of arbitrary subgroups of a linear group enters. This is a paper proof with the stated B1 input in the $\mathsf I\Sigma_1$ proof strategy. No MM0 proof is asserted.
