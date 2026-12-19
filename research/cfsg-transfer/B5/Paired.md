# B5 · The two-factor case and commuting Sylow subgroups

Keep the assumptions on $J$ in [Components](Components.md) and the attachment notation of [Blocks](Blocks.md). Suppose each block has two factors. For distinct blocks $i=\{A,B\}$ and $j=\{K,L\}$ write $N_i^\circ$ for the subgroup of $N_i$ preserving the two factors individually, and similarly for $j$.

We prove two restrictions.

1. A noncentral involution in a factor of one block cannot interchange the factors of a second block.
2. There cannot be Sylow 2-subgroups $P_A,P_B,P_K,P_L$ of the four factors such that $P_A P_B$ and $P_K P_L$ centralize one another and normalize the opposite factors individually.

The second result uses [B3's finite proof of the isolated-involution theorem](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B3/ZStar.md). It includes even as well as odd centres. We give details since simply applying the generation lemma of Blocks to the two-factor case loses the required containment for centralizers of elements with full support.

## 1. Interchanged factors

Let $x$ be attached to $i$, normalizing $A$ and acting nontrivially on it. If $x$ interchanges $K,L$ then
$$
                  D=\{kk^x:k\in K\}\le C_G(x)\le N_i .
$$
This is a quasisimple image of $K$ with the same simple quotient since $K\cap L$ is central. By perfectness $D$ normalizes $A,B$ individually. Its action on $A$ is inner by the outer order bound of Components and the equal simple quotient orders. If nontrivial, the action is the full inner group, by the same orders. It commutes with the action of $x$. An automorphism centralizing all inner automorphisms induces the identity on $A/Z(A)$ and is trivial by perfectness, a contradiction. Thus $D$ centralizes $A$.

For each noncentral involution $t\in K$ the involution $tt^x$ is nonidentity since $t\notin L$. It centralizes $A$, so $C_G(tt^x)\le N_i$, giving $t\in N_i$. There is at least one such $t$ by [Noncentral](Noncentral.md). All its $K$-conjugates generate $K$ by quasisimplicity. This gives $K\le N_i$, impossible by [factor containment](Blocks.md). In particular the result applies to $x\in A$ noncentral.

## 2. An automorphism lemma for nonabelian actors

Let a nonabelian 2-group $Y$ act on a finite group $X$ centralizing a Sylow 2-subgroup $P$ pointwise. The action may have a kernel. Suppose there is an odd-order subgroup $R\le X$ such that for each involution $t\in Y$
$$
                         [Y,C_X(t)]\le R. \tag{1}
$$
Then $[Y,X]\le O(X)$, where $O$ denotes the odd core.

We argue by induction on $|X|$, keeping $Y$ unchanged. The assertion for $X=1$ holds. It passes from $X/O(X)$ to $X$, and (1) descends with the image of $R$ because any fixed odd coset has a $t$-fixed representative. Thus assume $O(X)=1$. If any involution of $Y$ centralizes $X$, then (1) puts $[Y,X]$ in $R$, hence in $O(X)$ by its normality in $X$. This normality follows by expanding the commutator with a product.

First suppose $Q=O_2(X)\ne1$. Let $C=C_X(Q)$. Since $Q\le P$, $Y$ centralizes $Q$, and therefore $[Y,X]\le C$. If $C<X$ then $C\cap P$ is Sylow in $C$ by normality, and (1) restricts with $R\cap C$. Induction gives $[Y,C]\le O(C)=1$. For $a\in X$ the map
$$
                      Y\longrightarrow Z(C),\qquad
                      y\longmapsto a^{-1}a^y
$$
has the indicated range because $Y$ centralizes $C$ and its conjugates. It is a homomorphism since $Y$ centralizes its values. It has a nontrivial kernel since $Y$ is nonabelian. Choose an involution in that kernel. By (1) the entire image belongs to $R$ and therefore is trivial. This proves the assertion in this case.

If $C=X$, then $Q$ is central. For each involution $t\in Y$, on the preimage of $C_{X/Q}(t)$ the map $a\mapsto a^{-1}a^t$ is a homomorphism into $Q$. It kills $P$, a Sylow subgroup of this preimage, and so is trivial. Thus (1) descends to $X/Q$. The preimage $U$ of $O(X/Q)$ has central Sylow 2-subgroup $Q$, hence $U=Q\times O(U)$. Indeed transfer to $Q$ raised to an inverse of $[U:Q]$ modulo $|Q|$ gives a retraction with odd kernel. As $O(U)=1$, induction gives $[Y,X]\le Q$. The same homomorphism argument for every $y\in Y$ gives $[Y,X]=1$.

It remains to handle $O_2(X)=1$. Fix a central involution $t\in Y$. In the external product $H=X\rtimes\langle t\rangle$, $S=P\times\langle t\rangle$ is Sylow. We claim that no distinct $H$-conjugate of $t$ commutes with it. Otherwise conjugate inside $C_H(t)$ to place that conjugate in $S$. It is $tv$ with $1\ne v\in P$. Write $t^g=tv$ with $g\in X$. The subgroup $P^g$ is Sylow in $C_X(tv)$ since $P$ is Sylow in $X$ and centralizes $t$. Adjusting $g$ on the right by $C_X(tv)$ we can arrange $v\in P^g$. The map by $g$ from $\langle t,v^{g^{-1}}\rangle$ into $S$ then has domain meeting $X$ nontrivially.

Here are the fusion details. Any conjugation in $H$ between subgroups of $S$ meeting $X$ nontrivially is a composite of restrictions of conjugations by $N_H(D)$ where $D\le S$ meets $X$ nontrivially, $N_S(D)$ is Sylow in $N_H(D)$, and the restriction has domain in $D$. For the proof use descending induction on the order of the domain. Choose a conjugate $D$ in $S$ with largest $|N_S(D)|$. Its normalizer in $S$ is Sylow in $N_H(D)$ by conjugating a Sylow subgroup containing it into $S$ and invoking maximality. Take maps from the two given subgroups onto $D$, adjusting on the right by $N_H(D)$ so their respective normalizers in $S$ go into $N_S(D)$. The two maps extend to those normalizers, so induction applies when the subgroups are proper in $S$. The intervening map is induced by $N_H(D)$. For domain $S$ this last step alone suffices. All enlarged domains still meet $X$ nontrivially.

Now $M=N_X(D)<X$ since otherwise $D\cap X$ would be a nontrivial normal 2-subgroup. It is $Y$-invariant since $Y$ centralizes $S$ by our choice of $t$, and $M\cap P$ is Sylow in $M$ by intersection with $N_S(D)$. Thus (1) restricts, giving $[Y,M]\le O(M)$ by induction. Because $t\in Z(S)$, $N_H(D)=M\langle t\rangle$. Whenever $t\in D$ an element of $N_H(D)$ sends it to an element of $S$ differing from it by a member of $O(M)$, hence fixes it. The fusion decomposition cannot send $t$ to $tv$, proving the claim.

By [B3.4](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B3/ZStar.md), $[t,H]\le O(H)=1$, since any odd normal subgroup lies in $X$. This is the case of a centralizing involution already settled above. This proves the lemma.

## 3. Applying the lemma and handling an abelian Sylow subgroup

Suppose now the four Sylow subgroups of statement 2 exist. Let $P_A$ act on $K$. For each involution $x\in P_A$ we have $C_K(x)\le N_i$ by attachment. It contains $P_K$, a full Sylow of $K$ which preserves the factors of $i$ individually. Hence $C_K(x)\le N_i^\circ$ since a homomorphism to a group of order two trivial on a Sylow is trivial. Consequently
$$
                     [P_A,C_K(x)]\le A\cap K,
$$
of odd order by attachment. If $P_A$ is nonabelian, §2 gives $[P_A,K]\le O(K)\le Z(K)$. Perfectness makes the action trivial by the central correction argument, impossible since an involution in $P_A$ cannot centralize $K$. Thus the four Sylow subgroups are abelian. The centres of the factors are odd by [transfer](Quaternion.md), which puts the central 2-part in the derived subgroup of a Sylow 2-subgroup.

We will need the following elementary consequence of B3.4. If $P$ is abelian Sylow in a quasisimple group $X$ of odd centre and an automorphism $t$ of order two fixes $P$ pointwise, its action on $X$ is conjugation by an involution of $P$.

Indeed let $N=N_X(P)$, $C=C_X(P)$. By the same central Sylow transfer as in §2, $C=P\times R$ with $R=O(C)$. Since $t$ centralizes $P$, it acts trivially on $N/C$. Put $E=\{p\in P:p^2=1\}$. In $N/R$ put $d(n)=n^{-1}n^t$ for $n\in N$, identifying $C/R$ with $P$. These values factor through $N/C$ because $t$ fixes $P$ and preserves $R$. They lie in $E$ since $t^2=1$ and $t$ fixes $P$. We have $d(nm)=d(n)^m d(m)$. Taking the product $b$ of $d(n)$ over $N/C$ and using its odd order gives $b=b^m d(m)$. Thus $t$ acts on $N/R$ by conjugation by $b$.

In $H=X\rtimes\langle t\rangle$ the Sylow $S=P\times\langle t\rangle$ is abelian. Every conjugation in $H$ taking an element of $S$ to another one there can be adjusted in the centralizer of the target to normalize $S$, since both Sylow subgroups lie in that centralizer. Now $N_H(S)\le N\langle t\rangle$, so any such normalizing conjugation fixes $tb^{-1}$ modulo $R$, hence exactly since $R\cap S=1$. Any commuting conjugate of $tb^{-1}$ can be put in $S$ inside its centralizer. B3.4 gives $[tb^{-1},X]\le O(H)\le Z(X)$ by quasisimplicity, since $O(H)$ lies in $X$. The central correction argument gives exact centralization, as required.

For each factor $T$ set $E_T=\{p\in P_T:p^2=1\}$. All have size $q=2^s\ge4$. The action of $E_A$ on $K$ is therefore the inner action of $E_K$, with each element of $E_K$ occurring exactly once. Indeed the representing element of $E_K$ is unique by odd centre. The map is a homomorphism, injective by attachment and bijective by orders. The same holds for any two factors from opposite blocks.

## 4. Transitivity on the involutions of a Sylow subgroup

We claim $N_K(P_K)$ is transitive on $E_K-\{1\}$. For any $1\ne v\in E_K$ choose $x\in E_A$ acting on $K$ as $v$. Then $C_K(v)=C_K(x)\le N_i$. Put
$$
       M_0=\langle C_K(v):1\ne v\in E_K\rangle,\qquad
       M=M_0 N_K(P_K).
$$
By factor containment $M_0<K$. It contains $P_K$ and is normalized by $N_K(P_K)$. Thus $M<K$ as otherwise $M_0$ would be proper normal and noncentral. Every involution of $M$ is conjugate in $M$ to a member of $E_K$, so its $K$-centralizer lies in $M$. Every conjugation in $K$ between members of $E_K$ can be effected by $N_K(P_K)$ by the abelian Sylow argument of §3. Consequently if $M\cap M^g$ has an involution, conjugating the source and target into $P_K$ by elements of $M$ and comparing the conjugators in the target centralizer gives $g\in M$.

Take $g\in K-M$. Any involutions in $M$ and $M^g$ respectively have product of odd order, as its involution power otherwise centralizes both and belongs to $M\cap M^g$. They are therefore conjugate. Using the same involution in $M^g$ for each one in $M$ proves transitivity by fusion control. This proof works identically for the other factors. The permutation group of $N_K(P_K)$ on $P_K$ has odd order since $P_K$ is an abelian Sylow.

## 5. Four elementary abelian subgroups force incompatible mates

Use additive notation for the elementary abelian group
$$
                         V=E_A+E_B+E_K+E_L.
$$
It acts on each factor $T$ by inner automorphisms, represented by a homomorphism $e_T:V\to E_T$ as in §3. This is the identity on $E_T$, zero on its mate in the same block and bijective on either coordinate from the opposite block. If $n\in N_T(P_T)$ then
$$
                         v^n=v-e_T(v)+e_T(v)^n ,
$$
since $v-e_T(v)$ centralizes $T$. Thus all four normalizers act on $V$, each through an odd-order group acting transitively on the nonzero vectors of its own coordinate. Let $H$ be generated by these four normalizers in $G$.

Consider the finite family of pairs of subgroups $(E_A^h,E_B^h)$ and $(E_K^h,E_L^h)$ for $h\in H$, forgetting the order within a pair. Each of these coordinates has a unique mate. In fact a nonzero common vector of any two coordinates forces their attached blocks to agree. In a common block the two factors intersect oddly, so the vector identifies the factor as well. All coordinates of that factor lying in $V$ are equal since each is elementary abelian of the maximum rank in the factor and lies in the same elementary abelian $V$. The other factor has a unique coordinate there for the same reason. Thus distinct coordinates are disjoint outside zero.

Write $W=E_A+E_B$. No nonzero vector of any further coordinate lies in $W$. Otherwise such a vector has both entries nonzero, and the action of $N_A(P_A)N_B(P_B)$ makes **every** nonzero vector of $W$ a member of some coordinate. We show that each coordinate $U$ meeting $W$ nontrivially lies in $W$, together with its mate.

To make the containment argument uniform, let $T$ be the factor of any such $U$ and $T'$ its mate. The projection on $T$ induced by $V$ is available by conjugating one of the maps $e_A,e_B,e_K,e_L$ by the element of $H$ defining the pair. It maps $V$ into $U$ of size $q$. On $W$ its kernel has size at least $q$. Every nonzero vector there centralizes $T$ and is a factor involution by the covering of $W$. Hence it must be in the coordinate of $T'$, by attachment and odd centre. That coordinate has size $q$ and is therefore contained in $W$. Applying the argument to $T'$ puts $U$ inside $W$ as well. It follows that the nonzero vectors of $W$ are partitioned by paired coordinates into sets of size $q-1$. Their number is $q+1$, which is odd, a contradiction.

The images of $E_K,E_L$ in $V/W$ are also disjoint outside zero. Otherwise take $0\ne x\in E_K$ and $0\ne y\in E_L$ with $x+W=y+W$. Both projections $e_A,e_B$ are nonzero on $x,y$. By transitivity choose $n\in N_A(P_A)N_B(P_B)$ matching both projections of $x^n$ with those of $y$. The action fixes the quotient by $W$, and $e_A,e_B$ are the coordinate projections on $W$, so $x^n=y$. The unique mate property implies that $n$ interchanges $E_K,E_L$, impossible since the action of this product on $V$ has odd order. Consequently
$$
                     V=E_A\oplus E_B\oplus E_K\oplus E_L .
$$

Choose $0\ne a\in E_A$ and $0\ne k\in E_K$ such that $k\ne e_K(a)$ and $e_A(k)\ne a$. At most two of the $q-1\ge3$ choices are forbidden. By transitivity and the action formula there is $n\in N_K(P_K)$ with $a^n=a+k$, and $m\in N_A(P_A)$ with $k^m=a+k$. Therefore $E_A^n=E_K^m$ and uniqueness of mates gives $E_B^n=E_L^m$. But modulo $E_A+E_K$ their images are the disjoint nonzero images of $E_B$ and $E_L$. This contradiction proves statement 2.

All searches in the group arguments above are over subgroups of the given tables, semidirect products with a 2-group, or permutation actions on those tables. The induction of §2 uses subgroups and quotients of a bounded table with the same actor and the odd subgroup replaced by its intersection or image. Fusion uses descending induction on the order of a subgroup in a fixed Sylow group. The vector spaces of §5 are actual subgroups of $G$. These bounds give the same positive finite-trace interpretation in $I\Sigma_1$ as in Components.
