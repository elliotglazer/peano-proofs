# B5 · Excluding a noncentral involution in the stabilizer

**Result.** In the crossing obtained in [Interchanges](Interchanges.md), $E_A=Z_A$ and $E_K=Z_K$. In particular in any surviving bidirectional crossing with equal intersection orders, all involutions of the stabilizers are central in their respective factors. This statement does not say that all involutions of those factors are central.

We assume the contrary $e>c$ in the notation of Interchanges §§5–6. Work in the factor $A$ and abbreviate
$$
 S=S_A,\quad H=H_A,\quad P=P_A,\quad E=E_A,\quad
 C=C_A=Z(A)_2,\quad Z_0=Z_A=E\cap C.
$$
Here $Z(A)_2$ denotes the entire Sylow 2-subgroup of the centre. We work with the simple quotient $X=A/Z(A)$ and use a bar for the quotient map. In particular
$$
             W=\bar E,\qquad Q=S/H.
$$
These last two groups are binary spaces. By Interchanges §6, $P$ is abelian and normal in $S$, and $S/P$ is cyclic of order four or quaternion of order eight. The subgroup $H/P$ is its unique subgroup of order two. Every element of $H-P$ has central square and every element of $S-H$ has square in $H-P$, hence noncentral. Every involution of $S$ belongs to $E$, and $E$ centralizes $H$. In particular:

* The 2-elements of $A$ whose squares are central commute with all involutions in any common 2-subgroup.
* No element of $H-P$ projects onto an element conjugate to a nonidentity element of $W$. Otherwise that element would have an involutory lift in $A$. The lift would differ from the given 2-element by a member of $C\le P$ and thus be an involution in $H-P$.

## 1. Transfer excludes the cyclic quotient

For $k\in Z_K-\{1\}$ the action on $S$ fixes $H$ and multiplies each $s\in S-H$ by a nonidentity element of $Z_0$, by (4)–(5) of Interchanges. Indeed §6 there justified the calculation for every such $s$. We prove that no element of $H$ is conjugate in $A$ to a member of $S-H$.

Use the normalizer decomposition of [Paired §2](Paired.md). We can require all fully normalized domains $D$ to contain $C$, since conjugations on subgroups extend over $C$ by centrality. Then $k$ preserves $D$ and acts there as a central addition, fixing $C$ and $D/C$ pointwise. Such automorphisms form a normal 2-subgroup of the automorphism group preserving $C$, by the description as maps $D/C\to C$. The group induced by $N_A(D)$ is normalized by $k$, so the commutator of the action of $k$ with any of its elements belongs to a normal 2-subgroup of that induced group. By full normalization it is induced by some member of $N_S(D)$.

Suppose $n\in N_A(D)$ takes $x\in H\cap D$ to $y\in S-H$. Then $x^2$ is noncentral, so $x\in P$. Comparing the action of $k$ at $x$ with that at $y$ transported back gives a commutator sending $x$ to $xz$ for some $1\ne z\in Z_0$. No member of $S$ can do this. Members of $P$ commute with $x$, those of $H-P$ invert its image modulo $C$, and a member of $S-H$ doing this would have square in $H-P$ fixing $x$. In either latter case $x^2\in C$, impossible. This also excludes the reverse direction, proving the claim.

If $S/P$ is cyclic then $Q$ has order two. Transfer $S\to Q$ to $A$ at an element outside $H$. By the preceding fusion assertion each coset cycle contributes the image of the corresponding power, giving an overall nontrivial image by odd index. This contradicts perfectness. Hence
$$
                             S/P\cong Q_8.
$$

## 2. The normalizer of the involutions

Write
$$
              M=C_A^{\rm group}(E),\qquad N=N_A(E).
$$
For every $p\in E-Z_0$ we have
$$
              C_A^{\rm group}(p)=M=M_A=A\cap N_j .         \tag{1}
$$
In fact $\delta_A(p)=p^{-1}p^w\in Z_K-\{1\}$ by Interchanges §5. The element $p^w\in B$ centralizes $A$, so the centralizer of $p$ equals the centralizer of $\delta_A(p)$ inside $A$, which is $M_A$ by (4) of Interchanges. This applies to every such $p$, proving (1).

All involutions in $N$ lie in $E$, by Sylow conjugacy and normality of $E$ in $N$. Also $E$ and $E^g$ for $g\notin N$ cannot intersect outside $Z_0$. A noncentral common member would give $E^g\le M$ by (1), forcing equality. The preimage in $A$ of $N_X(W)$ is exactly $N$. Indeed the involutions of $E Z(A)$ lie in $E$, since the 2-part $C$ of $Z(A)$ lies in $P$, and the involutions of $S$ lie in $E$. In particular $W,W^{\bar g}$ for $g\notin N$ intersect only in the identity. Every element of $\bar N$ conjugate in $X$ to a nonidentity member of $W$ belongs to $W$, by lifting an involution conjugate into $N$.

We need the action of $N$ on a normal Sylow group after dividing out an odd subgroup. The index-two subgroup $U_A$ of $M$ has abelian Sylow subgroup $P$. The group induced on $P$ by $N_{U_A}(P)$ has odd order and fixes $E$ pointwise, thus is trivial. For an odd-order automorphism fixing $P[2^d]$, its effect on each member of $P[2^{d+1}]$ is multiplication by a fixed involution or identity, hence trivial by odd order. The normalizer controls fusion in the abelian Sylow group by adjusting conjugators in centralizers. Transfer to $P$ therefore restricts to the odd index power on $P$ and has normal odd kernel of index $|P|$. This kernel is the odd core of $U_A$ and also of $M$, since $[M:U_A]=2$. Write it as $R$, normal in $N$. We have $M=RH$.

On $E$, $S$ acts by additions from $W$ to $Z_0$, by Interchanges §§5–6. This group of additions is normalized by $N$, which preserves $E$ and fixes $Z_0$. Therefore the Sylow subgroup $SM/M$ of $N/M$ is normal. It follows that $RS$ is normal in $N$. In $N/R$ identify the image of $S$ with $S$ itself. It is a normal Sylow subgroup and the image of $M$ is $H$. Thus $N$ acts by conjugation on $Q=S/H$ using this quotient. Its action has odd order since $S$ acts trivially on $Q$. In particular the action has order one or three.

For $s\in S$ and $p\in E$ the map
$$
             Q\times W\to Z_0,\qquad (sH,\bar p)\mapsto[p,s]
                                                               \tag{2}
$$
is bilinear with no zero divisors. This follows from (3) of Interchanges and centrality of its values. The map is preserved by $N$, since it can be evaluated in $N/R$ and $N$ fixes $Z_0$ pointwise. Consequently the actions of $N$ on $Q$ and on $W$ have the same kernel.

## 3. Products of involutions from distinct conjugates

Take $g\notin N$, $p\in E-Z_0$ and $q\in E^g-Z_0$. Then $\bar p\bar q$ has odd order. To see this, if $pq$ has even order, its involution power centralizes both $p,q$ and so belongs to $E\cap E^g=Z_0$ by (1). If the order of $pq$ were divisible by four, a power $b$ of order four would have central square and would be inverted by $p$. This is impossible as $\langle p,b\rangle$ is a 2-group and $p$ must commute with $b$ by the first observation of this note.

Thus any two nonidentity elements of $W$ are conjugate in $X$, by using the same nonidentity element of $W^{\bar g}$. There exists $g\notin N$ since $E$ cannot be normal and noncentral in the quasisimple $A$. Moreover any conjugator between nonidentity members of $W$ belongs to $\bar N$, by the trivial intersections of its distinct conjugates. Hence $N$ acts transitively on $W-\{1\}$.

In fact $|W|=4$ and the action on $Q$ has order three. By §2 transitivity already gives $|W|\le4$. If $|W|=2$, take $k\in E_K-Z_K$. For every $s\in S-H$ the commutator $[s,k]\in E$ has nonzero image in $W$ by (5) of Interchanges. But $[s^2,k]=\delta_K(k)\ne1$ is independent of $s$, by $s^2\in H-P$. It equals $[[s,k],s]$ since $[s,k]$ has square one. This contradicts the injectivity in the first variable of (2) for fixed nonzero second variable, since $Q$ has three nonzero members.

We record a refinement for use below. Suppose $b$ is a 2-element of $A$ with central square and $\bar b$ centralizes both $W$ and $W^{\bar g}$ for some $g\notin N$. Then $b$ centralizes $E,E^g$ pointwise, since for each involution $p$ in either group the group $\langle p,b\rangle$ is a 2-group and the first observation applies. The product conjugators in the first paragraph of this section are powers of $pq$ modulo the centre, hence are induced by elements of $C_A^{\rm group}(b)$. Using the same $q$ to join any two choices of $p$ shows that
$$
            C_N(b)\ \text{is transitive on }W-\{1\}
            \ \text{and on }Q-\{1\}.                      \tag{3}
$$
For the second assertion use (2) and the odd action of order three on $Q$.

## 4. Centralizers and squares

For $b\in H-P$ the image of $C_S(b)$ in $Q$ has order at most two. Indeed if $s,t\in C_S(b)$ projected to distinct nonidentity elements then $s^2=b p_s$, $t^2=b p_t$ and $(st)^2=b p_{st}$ for members of $P$. Each $p_y$ commutes with $y\in S-H$ and so belongs to $C$ by (3) of Interchanges. Thus the squares of $s,t,st$ are central in $\langle s,t\rangle$. Their commutator is central there and has square $[s^2,t]=1$, impossible since it belongs to $H-P$ by the quaternion quotient.

Now suppose $\bar b$ for $b\in H-P$ centralizes a second conjugate $W^{\bar g}\ne W$. Then (3) gives the full order-three action of $C_N(b)$ on $Q$. This action preserves the image of $C_S(b)$ in $Q$, since in $N/R$ it fixes $b$ and normalizes $S$. The preceding bound forces this image to be trivial. We have proved
$$
       C_S(b)\not\le H\ \Longrightarrow\
                      C_X(\bar b)\le\bar N
                      \qquad (b\in H-P).                  \tag{4}
$$
In fact if a member of $C_X(\bar b)$ took $W$ to a distinct conjugate it would exhibit the second conjugate just considered, since $\bar b$ centralizes $W$.

For $b\in P-C$ we have $C_X(\bar b)\le\bar N$ as well. Indeed $C_A^{\rm group}(b)\le M$ by (3) of Interchanges, and its involutions together with identity form $E$. Any conjugator preserving $\bar b$ preserves this centralizer, because it moves $b$ only by a central factor.

In particular **every involution in $X$ which is a square centralizes just one conjugate of $W$**, and its centralizer preserves this conjugate. To prove this choose a Sylow subgroup containing a square root, and conjugate the root into $\bar S$. Lift it to $t\in S$. If $t\in H$ then $t^2\in P$ and the preceding paragraph applies. Otherwise $t^2\in H-P$ and $C_S(t^2)$ contains $t$, so (4) applies. In either case the centralizer lies in $\bar N$ and contains $W$. Any conjugate of $W$ lying in $\bar N$ equals $W$ by §2, proving uniqueness.

We will also use a consequence for the location of roots. If a square involution $y$ centralizes $W$, every square root in $X$ belongs to $C_X(y)\le\bar N$. If $y\in\bar S$, it has a square root in $\bar S$. Indeed lift a root to a 2-element $t$ of $N$ by taking the 2-part of a lift. It has image in the normal Sylow group $S$ of $N/R$. For $b\in S$ projecting to $y$ we have $t^2=bz$ with $z\in Z(A)$. Here $z$ has 2-power order as $b$ and $t^2$ commute, hence $z\in C$. Thus the image of $t$ in $S\le N/R$ is a root modulo $C$, as claimed.

## 5. Three different directions for three squares

Choose $t\in S-H$ and put $y=\overline{t^2}$. Choose $g\notin N$ and a nonidentity $v\in W^{\bar g}$. The involutions $y,v$ are not conjugate by the second observation at the beginning of this proof. Thus $yv$ has order $2d$ with midpoint $x=(yv)^d$. This involution belongs to $C_X(y)\cap C_X(v)$, hence lies in $\bar N\cap\bar N^{\bar g}$ by §4 and §2. Every involution of $\bar N$ centralizes $W$, since $\bar S$ does and is Sylow there. Therefore $x$ centralizes both $W$ and $W^{\bar g}$, so is not a square by §4. In particular $d$ is odd, and $xv$ is conjugate to $y$ since $y(xv)$ has odd order. Conjugate $x$ into $\bar S$ by a member of $\bar N$, transporting $g,v,y$ accordingly. The conjugate of $y$ is still a square, which suffices from now on.

Write $x=\bar b$ with $b\in S$. Since $b^2\in C$, we have $b\in H$. It cannot belong to $P$ by the centralizer conclusion of §4. The transitivity argument of §3, using products of $v$ with each nonidentity member $p$ of $W$, shows that $xp$ is conjugate to $xv$ and hence is a square. Also $C_N(b)$ permutes the three choices of $p$ transitively and acts transitively on $Q-\{1\}$ by (3).

For each such $p$ take $a\in E$ with $\bar a=p$. By §4, $xp$ has a square root in $\bar S$. A lift $s\in S$ of this root has $s^2=ba z$ with $z\in C$, so $s\in S-H$ and $s$ centralizes $ba$. Hence the image of $C_S(ba)$ in $Q$ is exactly the line $\langle sH\rangle$ by §4. This line depends only on $p$ and not on the choices of lift or root. The assignment is equivariant for $C_N(b)$, since this group fixes $b$ and preserves $S$ in $N/R$. Thus these three lines are distinct.

Use additive notation on the abelian group $P/C$ and write $T$ for its operator of conjugation by $s$. We have $T^2=-1$ by inversion under $s^2\in H-P$. Also $T$ fixes $W$ pointwise.

For each $s\in S-H$ occurring as a lift of a root of $xp$, no nonzero element of $W$ belongs to $(1+T)(P/C)$. Otherwise choose $h\in P$ with $\overline{h h^s}=p'\in W-\{1\}$. Then $(sh)^2$ projects to $x p p'$. For $p'=p$ this makes $x$ a square. Otherwise $pp'$ is a different nonidentity element of $W$ whose square roots have the same direction in $Q$ as $s$, also impossible.

We claim first that $(P/C)[2]=W$. Take $h\in P$ with $h^2\in C$. Since $P$ is abelian and $h^2$ central, each $[h,s]$ has square one and hence lies in $E$. Its image in $W$ is $(1+T)\bar h$, which is zero by the test. Thus $[h,s]\in Z_0$, so $s^2$ centralizes $h$. As $H=P\langle s^2\rangle$, we have $h\in Z(H)$. Since the lifts of roots above give all three nonzero directions in $Q$, we have $[h,S]\le Z_0$.

Choose in the image of $C_N(b)$ in $N/R$ an odd-order member $n$ acting transitively on the nonzero elements of $Q$, by taking the odd part of a suitable element. Since $n$ preserves $Z(H)$ and fixes $h^2\in C$, all its translates of $h$ differ from $h$ by members of $E$. Replace $h$ by an $n$-fixed element $h_0$ in $h E$: the product of its orbit divided by $h^{m-1}$ works for orbit size $m$, since $h^2$ is fixed and $m$ odd. Thus $h_0\in P\cap Z(H)$ and $[h_0,S]\le Z_0$. The homomorphism $Q\to Z_0$ given by commutation with $h_0$ is constant on nonzero members by the action of $n$. It must therefore vanish since $Q$ has order four. Consequently $h_0\in C$ by (3) of Interchanges. This proves $h\in EC$, as claimed.

If $P/C$ contained an element $v$ of order four, then $2v\in W$ and $T$ fixes $2v$. Thus $(1+T)v$ has order at most two and belongs to $W$. The test forces $Tv=-v$, contrary to $T^2v=-v$. We have proved
$$
                               P/C=W .                    \tag{5}
$$

## 6. An isolated involution

Now $H/C$ is elementary abelian and central in $S/C$. Indeed $P/C=W$ is central, and for generators $s,t$ modulo $P$ the commutator $[s,t]$ lies in $s^2P=t^2P$ and hence is central modulo $C$. It has square one modulo $C$. Thus $[s^2,t]$ is trivial modulo $C$, proving the assertion. The involutions of $\bar S$ all lie in $\bar H$, since every outside member squares into $\bar H-\bar P$.

No distinct conjugate of $x$ belongs to $\bar S$. The nonidentity members of $W$ have involutory lifts, whereas $x$ does not. The other three members of $xW$ are squares, whereas $x$ is not. Since $x\in Z(\bar S)$, any commuting conjugate could be brought into $\bar S$ inside $C_X(x)$. By [B3.4](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B3/ZStar.md) this makes $x$ central modulo the odd core of $X$. This contradicts nonabelian simplicity and proves the stated result.

The argument uses the 2-groups and automorphism groups already bounded in Interchanges and Components. Transitivity uses explicit powers of products of involutions. A direction in §5 is a subgroup of order two in a group of order four, obtained by enumerating a centralizer in $S$ and projecting its members. All searches, adjustments and transfers are bounded on the indicated tables. The isolated-involution input is the same one used in Paired. This is a finite-table paper argument, with no MM0 compilation claimed.
