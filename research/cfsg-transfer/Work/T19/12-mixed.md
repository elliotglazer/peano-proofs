# Mixed orbits and a solvable minimal action

Use [01](01-four.md)–[04](04-primitive.md). Choose $H$ minimal escaping, put $P=O_2(H)$ and assume
$$
       U=U_C\text{ nonabelian},\qquad A=U_H\text{ abelian},
       \qquad H/P\text{ solvable}.
$$
We prove that these hypotheses are incompatible. The notation agrees with [Line §§1 and 4.1](../T19-review/Line.md). In particular $A$ here is the elementary group of translates in $H$, contained in $W=U\cap N$, where $N=T\cap D$ and $D=C_G(V)$. Use [02](02-pair.md) at $C$, with core $Q$, and keep
$$
 W,\quad X=W^c,\quad E=W\cap X,\quad
 W_1=Q\cap N,\quad E_1=W_1\cap W_1^c,\quad I=\langle U,U^c\rangle .
$$
Write $u=vZ$ for the point in $F=A/Z$ and $J=XP/P$, $r=\dim J$, $E_A=E\cap A$, $y=\dim E_A/V$. By (L1) of Line we have
$$
 1\le r,\quad y\le r,\quad J\triangleleft T/P,\quad
 [F,J]\le E_A/Z,\quad [F,J,J]\le V/Z,\quad
 \operatorname{rank}(j-1\mid F)\le r\quad (j\in J).
 \tag{50}
$$
The pairing $E_A/V\times J\to Z^c$ is injective on the left.

## 1. The weight restriction

Use (16)–(17) of [04](04-primitive.md), writing $R$ for the regular odd subgroup of $H/P$ and $W_0=T/P$ for its point stabilizer. Its order is $|R|=p^k$, $k\le2$. Identify $W_0$ with its action on $R$. Each nonzero elementary normal subgroup of $W_0$ contains a central involution by the fixed-point count on the subgroup. The only central involution is inversion, by irreducibility and the two eigenspaces. Thus $J$ contains inversion. By (50) the number $d_*$ of nonzero weights on $F$ satisfies
$$
                       k\,\operatorname{ord}_p(2)\le d_*\le 2r\le2k.
$$
Hence $p=3$, $r=k$, and $d_*=2k$. The nonzero weights comprise both nonzero vectors on each of $k$ independent lines.

If $k=2$ the group $W_0$ embeds in the signed permutation group on these two lines. It contains a four $J$ but is irreducible, so is the full dihedral eight by simultaneous diagonalization of a four. In coordinates along the two weight lines, $J$ either consists of both independent signs or acts regularly on all four nonzero weights. In fact a four not consisting of signs includes an interchange and inversion, and is transitive. In the first case $[F,J]$ has dimension two and $[F,J,J]=0$, by the two disjoint weight interchanges. Yet every member of $E_A/Z$ fixed by $J$ lies in $V/Z$ by the pairing in (50). This is impossible. In the second case the second displacement on the regular four weights is a nonzero line by the product of the two generator differences. It equals $V/Z$ by (50). No trivial weight can occur in $F$, since $u$ would project nontrivially to it by spanning and every displacement projects to zero. Diagonalize $J$ on $R$ over the field of three elements. The four weights must have both coordinates nonzero since their orbit is regular, so they are exactly the four diagonals $(\pm1,\pm1)$ in these coordinates. This is precisely the exclusion of [Line §4.1](../T19-review/Line.md#41-supplement-for-a-regular-nine).

For $k=1$, $W_0=J$ has order two. Its displacement is a line contained in the $J$-fixed part of $E_A/Z$, hence equals $V/Z$. As above there is no trivial weight. We have proved
$$
 H/P=S_3,\quad T/P=XP/P,\quad \dim F=2,\quad |A|=8,\quad E_A=V .
 \tag{51}
$$
For the last equality, $E_A=A$ would make $A$ normal under $c$, since $[E,I]\le V$ and $c\in I$. This contradicts [01 §1](01-four.md#1-notation-and-local-tests). The action on $F$ is the full binary linear group.

## 2. Three translates over the four

Put $K=C_P(A)$, a normal subgroup of $H$ containing $A$. We have
$$
 K\le N,\qquad P=QK,\qquad K=C_H(A).
$$
Indeed $P$ acts on $A$ by functionals on $F$ into $Z$ by (2). The image of $Q$ is a nonzero invariant subspace since $[Q,V]=Z$, hence all the dual plane. The kernel on $A$ is in $P$ by (5).

Take $w\in A\setminus V$, $b=w^c$, $b'=w^{c^2}$. The groups $A,A^c,A^{c^2}$ are three distinct groups. They are permuted as the three cosets of $T$ in $YT$, since $A$ is normal in $T$ and could not be normal under $c$. Thus $N$ preserves each of them, fixing it modulo $V$ by its order. Each lies in $N$. In particular
$$
   [N,w],[N,b],[N,b']\le V,\qquad
   b^a\in b'V\quad(a\in U\setminus W).
$$
Modulo $E$, $WX$ is the sum of two binary spaces acted on by the two opposite shears of [02 §2](02-pair.md#2-bounds-for-the-two-modules). The 3-cycle $c$ has no fixed vector there. Indeed it is, up to inversion and $WX$, the product of the two shears. A vector fixed by this product has the same two shear displacements and they belong to disjoint summands. Each displacement map from the other summand is injective. Thus $1+c+c^2$ vanishes and
$$
    \delta=w b b'\in E,\qquad [a,b]V=w\delta V\quad(a\in U\setminus W).
    \tag{52}
$$
Products of $w,b,b'$ can be rearranged modulo $V$ by the preceding commutator inclusions. We also have $b\notin E$ since $E$ is $c$-stable and $w\notin E$.

The commutator of $w,b$ belongs to $V$ and is fixed by a transposition interchanging the first two translates. Such a transposition exists in the permutation image $S_3$ of $YT$, and any choice of lift interchanges $wV,bV$. On $V$ its unique nontrivial fixed element is $z^{c^2}$, since the $T$-cosets label equally the three conjugates of $z$. Thus either the three translates commute pairwise or
$$
                      [w,b]=z^{c^2}.
$$

## 3. Noncommuting translates

Suppose $[w,b]\ne1$. Then $b\notin P$ since $[P,A]\le Z$. Write bars on subgroups of $H$ for images in $H/Q$. The involution $\bar b$ is central in $\bar T$ by $[N,b]\le V$ and $T=NU$. Its conjugacy class in $\bar H$ has exactly three elements, by $[H:T]=3$ and the three images in $H/P=S_3$. They generate a subgroup $J_0\simeq S_3$ centralizing $\bar P$. Indeed $\bar b$ centralizes $\bar P$ and so do all the conjugates. Two distinct members conjugate one another to the same third member by their images and uniqueness in each fiber. Thus their product has cube one and they generate a group of order six, containing the third. It follows that $\bar H=J_0\times\bar P$.

Consider $\mathcal U=U/Z$ with polar form $\beta$ given by commutation and square form given by squares. The polar form may have a radical. Let $R_0$ be the three-subgroup of $J_0$ and let $\mathcal B=[\mathcal U,R_0]$. This is the complement to its fixed space by averaging and contains $F$ since $R_0$ has no nonzero fixed vector on $F$. The plane $F$ meets the polar radical trivially. Indeed the intersection is $H$-invariant and $[V,U]=Z$. Hence $\mathcal U$ maps onto $F^*$ by the pairing. The $R_0$-fixed part has zero pairing with $F$, so $\mathcal B$ maps onto $F^*$ too, with $F$ in the kernel by the abelianity of $A$.

Consequently $\dim\mathcal B\ge4$. On the other hand the rank of $\bar b-1$ on $\mathcal U$ is at most two by $[W,b]\le V$ and $|U:W|=2$. On $\mathcal B$ its rank is half the dimension, since it interchanges the two nontrivial eigenspaces of $R_0$ over the field of four elements. Thus $\dim\mathcal B=4$ and the kernel of $\mathcal B\to F^*$ is exactly $F$.

Choose $a\in U$ with $aZ\in\mathcal B$ and $\beta(aZ,u)=1$. Then $a\notin W$. Each $x\in X\cap P$ preserves $\mathcal B$ and fixes $F^*$ since it fixes $F$. Therefore $[a,x]\in A$. The displacement isomorphism $X/E\to W/E$ from (10) sends $bE$ to $wE$ by (52). It sends $(X\cap P)/E$ into the same line since $A=\langle V,w\rangle$. As $b\notin P$, this forces $X\cap P=E$ and hence $s=\dim X/E=1$.

We have $e=\dim E/V=1$ as well. Otherwise $E=V$ and (52) gives $b^c=b'\in wb V$. But $V$ is central in $WX$, so squaring this involution gives $[w,b]=1$. Now (15) gives $Q=U$ extraspecial of order $32$ with split form, since $E/Z$ is a totally singular plane. The subgroup $E$ is normal in $M$. Indeed $D$ normalizes $W$ and $X$ since $D$ is normal in $M$, $D\le C$ and $W=U\cap D$. Also $I$ normalizes $E$ and $M=ID$. Thus $N_G(E)=M$ by maximality.

By (5), $C/Q$ embeds in the isometry group of the split four-space, of order at most $72$ and dividing $72$ by the grid argument in [04 §2b](04-primitive.md#2b-when-u-is-nonabelian). The stabilizer of $u$ is a 2-group. Since $H/Q$ has odd part three and contains a Sylow 2-subgroup, any proper enlargement would have odd part nine. A subgroup of order nine must have a nontrivial point stabilizer on the six totally singular planes. In particular the orbit of $E/Z$ has length at most six, so some nonidentity element fixes $E/Z$. It would belong to $(C\cap M)/Q$, which is the stabilizer of $u$, impossible. Hence $C=H$, contradicting the mixed hypotheses.

## 4. An obstruction to an extra three-point module

It remains to consider pairwise commuting translates. Then $b,b'\in K$ and $\delta$ is a $c$-fixed involution or the identity. Here $b,b'$ belong to $K$ because both centralize $A$ and $K=C_H(A)$.

We first record the following test. Let $t\in K$ satisfy
$$
 [N,t]\le V,\quad t^T\subseteq tA,\quad
        t^g Q=tQ\quad\text{for all }g\in H .
 \tag{53}
$$
Then $t^H\subseteq tA$.

To see this, use three representatives $g_0=1,g_1,g_2$ of the right cosets of $T$ in $H$, and put $t_i=t^{g_i}$. The cosets $t_iA$ are permuted as the three points or all equal, by (51) and (53). In the former case take $x\in X\setminus P$, which interchanges $t_1 A,t_2 A$ while fixing $t_0 A$. Let $d=t_0^{-1}t_1$. By (53), $d\in Q\cap K\le W_1$. Hence
$$
            e_0=[d,x]\in E,\qquad
            e_0 A=t_1^{-1}t_2 A\ne A .
$$
Here $[W_1,X]\le E$ follows from $W_1=WE_1$, $[W,X]\le E$ and $[E_1,X]\le Z^c$ by (15). As $x^2\in Z^c$ centralizes $d$, conjugation by $x$ inverts $e_0$; hence it fixes $e_0$ since $E$ is elementary.

For $y_0\in X\cap P$, we have $[y_0,t_i]\in A\cap X=V$ for all three indices. Indeed $P$ fixes all three cosets, $X\triangleleft N$ and $t_i\in K\le N$. Write $y_0=qk$ with $q\in Q$ and $k\in K$ using $P=QK$. Then $q\in N$, so $[q,t_i]\in V$, by $t_i\in tQ$, $[N,t]\le V$ and $\Phi(Q)=Z$. Hence $[k,t_i]\in V$. On the other hand $[K,t_i]\le V^{g_i}$ by (53) and normality of $K$ in $H$. For $i=1,2$ we get $[k,t_i]\in Z$ since $V\cap V^{g_i}=Z$. Thus $[k,e_0]\in Z$ by $e_0 A=t_1^{-1}t_2 A$ and $[K,A]=1$. Also $[q,e_0]\in Z$ by $e_0\in E\le U$. We conclude $[y_0,e_0]\in Z$, hence $[y_0,e_0]=1$ as $[X,E]\le Z^c$. This yields $e_0\in C_E(X)=V$ by $X=\langle x,X\cap P\rangle$, contradicting $e_0\notin A$. This proves the test.

In particular $\delta^H\subseteq\delta A$. Indeed $\delta\in E\le Q$, $[N,\delta]\le V$ by §2, and $[U,\delta]\le Z$, proving (53). Since $K$ centralizes $A$, $[K,\delta]$ is $H$-invariant and contained in $V$, hence contained in $Z$. We obtain
$$
                [P,\delta]\le Z,\qquad [X\cap P,\delta]=1 .
                \tag{54}
$$
The first assertion uses $P=QK$, the second $[X,E]\le Z^c$.

## 5. Closing the two commuting cases

Suppose first that $\delta\notin V$. Then $[X,\delta]=Z^c$ by $C_E(X)=V$, so $C_X(\delta)=X\cap P$ by (54) and index two. As $[W,\delta]\le Z$ and $[X,\delta]\le Z^c$ are in distinct central lines of $WX$, we have
$$
                   C_{WX}(\delta)\le P .
$$
Put $K_0=C_K(\delta)$. This is normal in $H$ by $\delta^H\subseteq\delta A$ and $[K,A]=1$. For $k\in K_0$ the elements $k,k^{c^i}$ centralize $\delta$ for $i=1,2$ since $\delta$ is $c$-fixed. Their quotient belongs to $[D,Y]\le L\le WX$ by (4), (8), (9), hence belongs to $P$. It follows that $K_0^{c^i}\le P$ and $K_0\le P^{c^i}$. Thus $[K_0,b]\le Z^c$ and $[K_0,b']\le Z^{c^2}$. Since $K_0$ centralizes $w$ and $\delta=w b b'$, it centralizes both $b$ and $b'$ by the two distinct lines. It also centralizes $V$, so
$$
                    K_0=K\cap K^c\cap K^{c^2}.
$$
Indeed the reverse inclusion centralizes all three factors of $\delta$. This is the same common-normal-subgroup mechanism as [Line §4](../T19-review/Line.md#4-obstruction-for-the-remaining-five-points), using a new centralizer in place of $E_A$. The intersection contains $A$ and is normalized by $c$ and $H$, impossible by [01 §1](01-four.md#1-notation-and-local-tests).

Finally let $\delta\in V$. Then $\delta=1$ by $c$-fixity. In (53) take $t=b$. The first two conditions hold by §2 and (52), since $T=NU$ and $[W,b]\le V$. For the third consider its action on $\mathcal U=U/Z$. Write $\tilde w=wZ$ and $\beta$ for the polar form as in §3. Then for $l\in\mathcal U$,
$$
      l^b=l+\beta(l,u)\tilde w+\beta(l,\tilde w)u .       \tag{55}
$$
Indeed on $W/Z=u^\perp$ the displacement is in $\langle u\rangle$. For a member $l$ outside that hyperplane it equals $\tilde w+\lambda u$ by (52). This is singular since $F$ is totally singular. Preservation of squares therefore gives $\lambda=\beta(l,\tilde w)$ as $\beta(l,u)=1$. Linearity gives the formula also on the hyperplane by adding two outside vectors. The expression (55) is unchanged by an invertible binary change of basis of $F=\langle u,\tilde w\rangle$, by the determinant-one identity in dimension two. As $H$ preserves $F$ and the form, it centralizes this transformation. Faithfulness of $C/Q$ on $\mathcal U$ by (5) now proves $b^g Q=bQ$ for every $g\in H$.

Thus (53) gives $b^H\subseteq bA$. The nontrivial 2-group $\langle A,b\rangle$ is normal in $H$ and is also normalized by $c$ since $b'=wb$ and $V^c=V$. This is the final contradiction. We have proved the mixed solvable exclusion.

## 6. Arithmetic and checks

The reductions use only the finite operations of [01 §6](01-four.md#6-arithmetic-and-provenance) and the splitting procedure of [04 §3](04-primitive.md#3-finite-computations-in-the-proof). The order-three eigenspaces use a field of four elements. The changes of basis in (55) have determinant one since the field is binary. No splitting of $H$ over $P$ is used. The proof of the extra three-point test uses cosets of the original $T$ and does not identify $K$ with $P\cap N$. In particular an element of $X\cap P$ may act nontrivially by a central displacement on $A$. The adjustment by $Q$ is needed before conjugating the commutator inclusion in (53). All three-point orbit calculations use the given action on $A/Z$ with kernel $P$.
