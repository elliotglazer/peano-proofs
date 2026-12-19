# Four-letter overlap in the eight-letter centralizer

## 1. Inputs

Use [SmallInterchanges](../standard/SmallInterchanges.md) and [Triangle](../standard/Triangle.md). Thus $G$ is finite nonabelian simple and $t$ is an involution with
$$
 H=C_G(t),\quad B=O_{2'}(H),\quad
 H/B=\langle\bar t\rangle\times T,\qquad A_8\le T\le S_8.
$$
The actual normal $L=A_8$ maps onto the indicated pure alternating group. Thus $[B,L]=1$ and every action of $H$ on $L$ is the permutation action in this display. Use right conjugation. For each double transposition $a$ on a four-set $R$, some $h\in C_G(A_{R^c})$ interchanges $t,ta$. In particular $a^h=a$.

For a five-set $S$ put $K=C_G(A_{S^c})$ and $Y=K/O_{2'}(K)$. Its unique minimal normal subgroup is the simple group $J$ containing the faithful image $A$ of $A_S$. By [Nine §3](../standard/Nine.md#3-the-socle-of-a-smaller-centralizer), $Y$ acts faithfully on $J$ and the image $\tau$ of $t$ satisfies the fixed-group hypotheses of [FiveClassical §1](FiveClassical.md). We use also the following elementary consequences.

* Every element normalizing $K$ induces an automorphism of $J$, since $J$ is characteristic in $Y$. In particular this applies to $N_H(A_{S^c})$.
* The image of $C_K(t)$ in $H/B$ is the product of the central line with the permutations on $S$ of the indicated parity and the spare cycle group $A_{S^c}$. Indeed centralizing the spare three-cycle can be read on $L$ itself. Modulo the odd core its image is therefore $\langle\bar t\rangle\times T_5$, where $T_5=A_5$ or $S_5$ according as $T=A_8$ or $S_8$. The same holds in $C_Y(\tau)$ by lifting through odd fibers. In particular $C_J(\tau)=S_5$ forces $T=S_8$.

## 2. The spare transposition

The two cases $J=\mathrm{PSL}_2(16)$ and $\mathrm{PSU}_3(4)$ are impossible. On the spare three letters take a transposition, and multiply it by a transposition on $S$. This is an involution of the actual $L$. Its induced action $\sigma$ on $J$ commutes with $\tau$ and is an odd permutation on $A$ by conjugation. In particular $\sigma$ has order two. In each of these two rows $\operatorname{Out}(J)$ is cyclic of order four from the field, with $\tau$ projecting to its involution. For the first row this follows from the projective line action. For the second use [Unitary §§1–3](../balance/Unitary.md), with no diagonal quotient since $(3,4+1)=1$. The field of entries has sixteen elements and $\tau$ acts by its fourth power. Thus $\sigma$ or $\sigma\tau$ acts by an inner automorphism of $J$, and still centralizes $\tau$. That inner automorphism is from $C_J(\tau)=A$. It cannot act by an odd permutation on $A$, a contradiction.

## 3. A rotation test on four disjoint flips

Let $R$ be a four-set, $V$ the regular four of doubles on $R$, and $a\in V^\#$. Write $R'=R^c$. Fix $h\in C_G(A_{R'})$ interchanging $t,ta$. The four $V^h$ contains $a$ and lies in $H$, since $V$ centralizes $ta$. Its permutation image centralizes $A_{R'}$ and $a$, so is inside the dihedral group of order eight on $R$ centralizing $a$. Suppose the image is a four. Then it **cannot** be the four on two independent pairs.

Indeed in the latter case $T=S_8$. Use the involutions $p_1,p_2$ of $V^h$ over the two individual flips. They both have the same central coordinate, since $p_1p_2=a$. Extend to
$$
                 E=\langle t,p_1,p_2,p_3,p_4\rangle
$$
with $p_3,p_4$ over two disjoint flips on $R'$, with that same central coordinate. To do so, take a Sylow two-subgroup over the indicated elementary quotient subgroup containing $\langle t,V^h\rangle$. Its intersection with $B$ is trivial, and it projects isomorphically onto the indicated elementary subgroup. The product $p_3p_4=b$ is the actual spare double in $L$: its coset is $bB$, and $b$ is its unique involution as $[b,B]=1$.

The action of $N_G(E)$ on $E$ contains the full $S_4$ on $p_1,p_2,p_3,p_4$ fixing $t$, by the pair permutations and Sylow adjustment through $B$. Put $u=ta=t p_1p_2$. At $u$, use $h$ to transport the centralizer description from $t$. The original $A_{R'}$ on the spare letters is unchanged, and $V^h$ is the regular four on $R$ in these coordinates. Its members have central coordinate zero there. The elements $p_3,p_4$ act on $A_{R'}$ by the two designated spare transpositions. Since $S_4$ acts faithfully on $A_4$, in the coordinates at $u$ they preserve $R'$ and induce exactly those transpositions there. On $R$ they centralize the regular four, so their projections there belong to that four. Hence the image of $E$ modulo $B^h$ is exactly the product of the line of $u$, the regular four on $R$ and two spare pair flips.

A three-cycle of $A_R^h$ therefore normalizes this last image. Lift its action by adjusting through $B^h$ to normalize $E$. This gives an automorphism $\alpha$ of $E$ rotating $V^h$ and fixing $u,b$. All these assertions follow on the quotient and hence on the lift by injectivity. The automorphism takes $t=u a$ to $t p_1$ or $t p_2$. It fixes
$$
                         w=u b=t p_1p_2p_3p_4.
$$
The group generated by $\alpha$ and the $S_4$ above fixes $w$ and has order at least $5\cdot24=120$ by the orbit and stabilizer of $t$.

But $w$ is conjugate to $t$. Indeed $tb$ is conjugate to $t$ by the spare double interchange, and $(tb)^h=tab=w$. At $w$ the image of $E$ modulo the corresponding odd kernel projects to a rank-four elementary subgroup of $S_8$ because $E$ contains $w$. Its orbits are four pairs, two pairs and a regular four, or two regular fours. To see this, a transitive abelian group acts regularly after dividing by its kernel. Thus each orbit of length $2^j$ contributes at most $j$ to the rank, with equality in the bound of half the number of letters only for orbits of length two or four. Equality on all eight letters forces the full direct product. The possible normalizer actions on these products have orders at most $24,12,72$, respectively, by permuting the equally sized orbits and using at most $S_3$ on each regular four. The central line of $w$ contributes no extra actions since the quotient centralizer is a direct product and the image of $E$ contains that line. Consequently the stabilizer of $w$ in the induced action has order at most $72$, a contradiction.

This argument requires no relation between the choices of central coordinate for singletons at different conjugates of $t$.

## 4. Two odd-characteristic rows

Suppose $J=\mathrm{PSL}_2(25)$ or $\mathrm{PSU}_3(5)$, with $\tau$ as in [FiveClassical](FiveClassical.md). Take $R\subset S$ and $V,a,h$ of §3. As $h\in K$, the image of $V^h$ lies in $J$ since $V\le A_S$. The permutation projection of $V^h$ is faithful. Otherwise its kernel contains $t$, because in $H$ the only involution in the coset $tB$ is $t$, and $B$ is odd. This would put the outer $\tau$ in $J$. By §3 the projection is the regular four on $R$. In fact $V^h=V$. Every involution of $H$ projecting to a double on $R$ is that actual double or its product with $t$, by centralization of $B$. The second choice is again impossible in the normal $J$.

In $C_J(\tau)=S_5$ the normalizer of $V$ induces the full $S_3$ on $V$. Thus inside $\operatorname{Aut}(J)$ multiply the action of $h$ by an element of this fixed group so as to centralize $V$. The correction fixes $a$ as $h$ does. The new action still interchanges $\tau,\tau a$. Taking its 2-part yields a 2-element of $C_{\operatorname{Aut}(J)}(V)$ with that property. Together with $V$ and $\tau$ it generates a 2-group, since it normalizes $\langle V,\tau\rangle$. It lies outside this elementary group of order eight. We therefore require
$$
                    |C_{\operatorname{Aut}(J)}(V)|_2\ge16.       \tag{1}
$$

For $\mathrm{PSL}_2(25)$ the centralizer of a projective four in $\mathrm{PGL}_2(25)$ has order four. Indeed a first involution gives the preserving torus and an exchanging coset on its eigenlines. A second commuting involution interchanges those lines, and the only torus elements commuting with it are the two of square one. The exchanging coset contributes at most two more by taking differences. The field factor has order two, contrary to (1).

For $\mathrm{PSU}_3(5)$ represent $V$ by its determinant-one ternary orthogonal matrices over $\mathbf F_5$ as in FiveClassical §3. Their three common eigenlines are nondegenerate and pairwise perpendicular. Indeed each nonidentity member has sign pattern $(-1,-1,1)$ in some order and they admit simultaneous diagonalization. A projective isometry centralizing $V$ must centralize the matrices themselves since the simple eigenvalue is $1$ and the repeated one is $-1$. Thus the linear projective centralizer is diagonal of order dividing $(5+1)^2$. The field factor has order two on the quadratic field. Again (1) fails.

All groups, sets and lifts in §§1–4 are given by the original tables, the sections in the reduction and the fixed five-letter models. The normalizer test of §3 uses only two transports of subgroups of order $32$ and the rank-four actions on eight letters.

## 5. Counting three positions of a rank-four group

Here suppose $T=S_8$. Let $P\le L$ be an elementary abelian group of rank four. Suppose $P$ centralizes three conjugates $t,y,y'$ of $t$. At each axis assume $P$ projects faithfully to the eight letters. The following three positions cannot occur together, in any respective letter coordinates.

1. At $t$ there are two independent regular fours on complementary four-sets.
2. At $y$ there is one regular four and two independent flips.
3. At $y'$ there are four independent flips.

To prove this, put $M=N_G(P)$, $C=C_G(P)$, $\mathcal L=M/C$. The $t$-position gives the full $S_3\wr S_2$ of order $72$ on $P$. The $y'$-position gives the full $S_4$ on the four flips. Here is the check on the central coordinate. No nonidentity member of $P$ is conjugate to $t$, by the pure alternating derived centralizer test of [SmallInterchanges §2](../standard/SmallInterchanges.md#2-from-a-conjugacy-to-an-interchange). Concretely a double or full flip lies in the derived group of its permutation centralizer by commuting two-pair swaps with individual flips. Centralizers lift through odd kernels, so any binary character of its actual centralizer in $H$ kills it. If it were conjugate to $t$ there would be such a character detecting it, obtained by restriction of the transported central coordinate.

At any conjugate of $t$, that axis times a double or full flip is conjugate to $t$, by the interchanges and the argument with $w$ in §3. Hence the central coordinate on $P$ at $y'$ is zero on all even flips. The graph of that coordinate is preserved by every permutation of the four pairs. The indicated actions at $t,y'$ therefore lift to $M$ by odd-kernel adjustment.

The two orbits on $P^\#$ at $t$ have lengths six and nine. The action at $y'$ must join them. Indeed the six-set contains a whole plane from the first position and its complementary plane, with only their zeros omitted. If it is $S_4$-invariant in the last position, it must consist of all six weight-two words, since the other orbit lengths there are $4,4,1$. This is impossible since the weight-two words span only dimension three. Thus $\mathcal L$ is transitive and $360=\operatorname{lcm}(72,15)$ divides its order.

On the other hand take $T_0$ Sylow two in $C$. The group $M\cap N_G(T_0)$ maps onto $\mathcal L$ by Sylow conjugacy. Conjugate $t$ and $y$ separately within $C$ into $T_0$. For either resulting involution $i$,
$$
                      |C_{T_0}(i)|=32 .
$$
Indeed the permutation centralizer of the rank-four projection on the letters is the group itself, so the two-part at $i$ is at most $32$, and $P\langle i\rangle$ already has that order. Here $P\le T_0$ since it is central in $C$. The two involutions lie in different $M$-orbits since their projected orbit types on the eight letters differ. The label type at a conjugate is well-defined by transporting the one at $t$, as conjugation in $H$ acts by permutations. In the $M\cap N_G(T_0)$-orbit of the first involution there are at least $|\mathcal L|/72$ different $T_0$-classes. Namely the stabilizer of its $T_0$-class can be adjusted by $T_0$ to fix the involution, and its image on $P$ then has order at most $72$. For the second involution the same bound is $|\mathcal L|/12$ by the mixed normalizer on the letters. All these classes have size $|T_0|/32$. Hence
$$
                       |\mathcal L|(1/72+1/12)\le32 ,
$$
contradicting the divisibility by $360$. This proves the exclusion with $P\le L$. No choice of compatible bases in the three positions was assumed.

## 6. The scalar root for $\mathrm{PSL}_3(5)$

Suppose now $J=\mathrm{PSL}_3(5)$ in the five-letter test. Then $T=S_8$. All five-sets give this same case by conjugacy under $L$. We record a construction which can also be applied after transporting the entire situation to another conjugate of $t$.

For any four-set $R$ and $a\in V^\#$ with $V=V_R$ there exists $h\in C_G(A_{R^c})$ such that
$$
              [h,V]=1,\qquad h^2=a,\qquad h^t=h^{-1}.        \tag{2}
$$
Moreover $y=t h$ is conjugate to $t$. In the coordinates at $y$ the spare $A_{R^c}$ is still a natural alternating four-letter subgroup, and $V$ now projects to the two independent flips on the remaining four letters.

Choose $S$ by adjoining one spare letter to $R$. Start with the spare-fixing interchange of $t,ta$. It normalizes $V$ by §3 and the outer-$\tau$ argument of §4. Correct its action on $V$ by an element of $C_H(A_{R^c})$ fixing $a$, using the full $S_4$ action on $R$. This gives an interchange centralizing $V$. In the automorphisms of $J$ the outer group has order two generated by $\tau$, since $(3,5-1)=1$. Multiply by $t$ if necessary to make the image inner and take the 2-part. This preserves all the required commutations and the interchange. Denote the result by $h$.

In the ternary orthogonal model the three common eigenlines of $V$ are perpendicular. The three-cycle rotating $V^\#$ permutes the lines, so their norms have the same square class. By scaling the form and choosing bases the form is the identity, $V$ consists of the even sign changes, and $a$ changes the first two signs. The fixed $S_5$ is represented by the determinant-one isometries, the involution $\tau$ acting on $J=\mathrm{PGL}_3(5)$ by inverse transpose. The image of $h$ is diagonal since it centralizes $V$. Its square is $a$ by inversion on this torus and the interchange. Up to a scalar it is
$$
                         \operatorname{diag}(\pm2,\pm2,1).
$$
In the ambient group $h^2$ centralizes $t,V,A_{R^c}$. Thus it projects modulo $B$ into $\langle\bar t\rangle V$ and, being a 2-element, belongs to $\langle t\rangle V$ itself by uniqueness of the 2-elements in these odd fibers. This last group projects faithfully into $Y$, by the fixed $A$ and outer $\tau$. Therefore $h^2=a$. The interchange now gives $h^t=h^{-1}$.

In $Y$ the action of $y=t h$ is duality with the diagonal symmetric form having two nonsquare coefficients and one square coefficient, up to projective scaling. This form is congruent to the identity. Signs can be changed by squaring a scalar on an axis, and on the first two axes the columns $(1,1),(1,-1)$ are perpendicular of norm two. The same argument applies to the inverse diagonal if the opposite matrix convention is used. Hence $y$ is conjugate to $t$ by $J$ in $Y$ and therefore by $K$ in $G$, by conjugacy through the odd kernel.

Under this identification the three axes for $V$ have two different norm classes. This forces its image in the five-letter permutation group to be a four of two flips. In fact a regular four there would have a rotating three-cycle, requiring an isometry cyclically permuting the three eigenlines. These are exactly the eigenlines of the three signed involutions, and projective isometries have determinant-one isometric representatives. Thus rotation is impossible. A four in $S_5$ without a rotating three-cycle must consist of two independent flips and their product by its orbit sizes. This permutation calculation is valid in the transported five-set since the identification of $C_J(\tau)$ with $S_5$ is by its faithful action on $A$, as in §1. Conjugation in $K$ fixes the spare three-cycle, and $V$ centralizes it.

Finally $A_{R^c}$ centralizes $y$ and contains this same spare three-cycle. In the letters at $y$ it is a natural $A_4$. Indeed its permutation projection is faithful as it has no nontrivial normal odd subgroup or central line. The conjugates of that three-cycle and their inverses comprise all its three-cycles. Two distinct cyclic subgroups of order three generate $A_4$. Their supports overlap since they do not commute, and cannot have union five since the group would be transitive on five letters. Their union therefore has size four, proving the assertion on letters. The central coordinate is trivial on this $A_4$ by generation by three-cycles. Since $V$ centralizes it, its two flips must be on the complementary four letters. The projection of $V$ used here really is faithful: it has faithful $J$-image and no element projects to the axis $y$ modulo the odd kernel, since the axis is outer in $Y$. This proves all the claims of (2).

## 7. Two successive changes of position

Keep the case $J=\mathrm{PSL}_3(5)$. Put $R'=R^c$, $V'=V_{R'}$ and $P=V V'\le L$. We will realize the three positions of §5. The first is immediate and the second follows from §6 with $y=t h$. Here the actual involutions of $V'$ are the pure spare doubles at $y$, since these lift uniquely to the direct product of the transported $L$ with its odd kernel. We need a translation at $y$ which fixes $P$.

Set $E=\langle t,P\rangle$. Then $C_G(E)=B\times E$ by projection at $t$, so $B$ is normal in $N_G(E)$. In
$$
                 M=N_G(E)\cap C_G(P)
$$
the image on $E$ consists of translations of $t$ by elements of $P$. We claim that $h$ chosen as in §6 for $a\in V^\#$ commutes modulo $B$ with a lift $l$ chosen by the same construction for any $b\in(V')^\#$.

Indeed in $M/(BP)$ the kernel line of $t$ in the action on $E$ is central. The commutator pairing into that line is bilinear on the translation space. The pairing between the two planes vanishes by rotating one plane with a three-cycle and fixing the other. Thus in $M/B$ these commutators belong to $P$, which is central there. Let $c$ be a three-cycle on $R$. The product
$$
                         h h^c h^{c^2}
$$
belongs to $BE$ since the three translations sum to zero. It centralizes $A_{R'}$, so belongs to $B\langle t,V\rangle$. In fact it lies in $BV$. To see this, use the five-set in the construction of $h$. All three elements have inner image on $J$ there. Every member of $B$ lies in $K$ since $B$ centralizes $L$, and it induces an inner automorphism since the outer group has order two. Only the $t$-coordinate in $B\langle t,V\rangle$ can act as an outer automorphism. This proves the assertion. As $l$ centralizes $c$, projecting the commutator of that product with $l$ to $V'$ modulo $B$ gives three identical summands, with sum zero since $P$ is central in $M/B$. Thus $[h,l]$ projects trivially to $V'$. The reverse argument on $R'$ gives the trivial projection to $V$. This proves the claim.

The group $M/B$ is a $2$-group by its translation action with kernel $E$. Use a Sylow subgroup of $M$ through $E,h$, and lift $lB$ into it. In this group the lifted element $l_0$ commutes with $h$, centralizes $P$, and sends $t$ to $tb$. Hence
$$
                             y^{l_0}=y b .                      \tag{3}
$$

Now apply §6 anew at $y$, using the regular plane $V'$ on its own four letters. This gives $h'$ with square $b$ interchanging $y,yb$ and centralizing $V'$. It centralizes the actual natural $A_4$ on the four complementary letters at $y$, those on which $V$ projects to two independent flips. Denote by $B_y$ the odd kernel of $H_y$. We next ensure that $h'$ centralizes $V$ as well.

Take $p$ one of the two members of $V$ projecting to a single flip at $y$. Since $p$ centralizes $yb$, the element $p^{h'}$ centralizes $y$. It is $H_y$-conjugate to $p$, since $l_0(h')^{-1}\in H_y$ by (3) and $l_0$ centralizes $p$; here conjugation by $h'$ and by $(h')^{-1}$ agree on $p$ because $(h')^2=b$. Thus $p^{h'}$ has the same central coordinate as $p$ and again projects to a single flip. Its action on the complementary $A_4$ is unchanged, since $h'$ centralizes that group. The transposition must therefore be the original transposition and
$$
                           p^{h'}\in p B_y .
$$
The two such $p$ generate $V$. Also $h'$ normalizes $B_y$, since it interchanges $y,yb$ and $B_y$ is the full odd core of their common centralizer by [SmallInterchanges §2](../standard/SmallInterchanges.md#2-from-a-conjugacy-to-an-interchange). In $\langle B_y,y,P,h'\rangle$ the subgroup $B_y$ is consequently normal with 2-group quotient, by the computed action on $\langle y,P\rangle$ modulo $B_y$ and $(h')^2=b$. Choose a Sylow subgroup through $y,P$ and conjugate $h'$ into it by $B_y$. This preserves the construction of §6 at $y$, as $B_y$ centralizes the natural alternating factor there. The new element centralizes $V$ exactly by injectivity of the Sylow projection.

Put $y'=y h'$. By §6 it is conjugate to $y$, it centralizes $P$, and in its coordinates $V'$ projects to two independent flips on four letters. The other four letters support the natural $A_4$ centralized by $h'$ in the preceding paragraph. The two chosen members of $V$ act on this $A_4$ as the same two independent flips as before. Thus their permutation projections on this four-set are precisely those flips. On the first four letters the projection of $V$ can contribute only elements of the two-flip group of $V'$, since it centralizes both independent flips. Hence $P$ projects faithfully onto all four independent flips. These are the three positions excluded in §5.

We have proved that $\mathrm{PSL}_3(5)$ cannot occur. The argument used two opposite four-sets of the eight letters, their enlargements by one letter and actual Sylow lifts. Counting the $T_0$-classes in §5 needs no bound on the odd kernels or on the index of the involution centralizer.

## 8. The upper triangular subgroup for $\mathrm{PSL}_3(4)$

The remaining case of FiveClassical is $J=\mathrm{PSL}_3(4)$ with $\tau$ a duality of a nonalternating symmetric form. We will obtain two actual four-groups over each four-set, with their **unordered pair independent of the enlargement to a five-set**.

For clarity now write $K_S,Y_S,J_S$ for $K,Y,J$ and $I_S=O_{2'}(K_S)$. Write
$$
                      D_S=\langle A_S^{K_S}\rangle .
$$
As in [Nine, §§2–3](../standard/Nine.md#2-moving-the-involution-while-fixing-the-spare-letters), $D_S$ is perfect, maps onto $J_S$ and centralizes $I_S$. Indeed its image is normal in $Y_S$, lies in the normal simple $J_S$, and contains $A_S$. Thus $Z_S=Z(D_S)=D_S\cap I_S$ is odd, and $D_S I_S$ is the full preimage of $J_S$. Every 2-element in this preimage belongs to $D_S$, by the odd quotient. In particular the Sylow 2-subgroup in the preimage **in $D_S$** of any 2-subgroup of $J_S$ is unique and isomorphic to that 2-subgroup: one Sylow subgroup covers the image and the kernel is central. This applies also to the 2-subgroups below, with no assumption about splitting the whole central extension.

Let $F=\mathbf F_4$. The group $A_S$ on the ternary space is $\mathrm{SL}_2(4)$ on a nonsingular alternating plane $M$ and fixes a perpendicular unit vector $w$, as in FiveClassical §3. The automorphisms of $J_S$ are given by projective semilinear maps and their products with this duality, by [Linear §1](../balance/Linear.md). The two labels for field and duality have order at most two and the joint kernel is projective linear. Thus an odd-order automorphism is projective linear. If it centralizes $A_S$ it has a representative commuting with the given linear copy, since scalar displacements on a perfect group vanish. Such a representative is scalar on $M$ and preserves the line of $w$, by the two elementary plane translations. The duality inverts the ratio of the two scalars. Consequently the automorphism centralizing both $A_S$ and $\tau$ must be trivial if it has odd order. Every element of $B$ centralizes $A_S,t$ and lies in $K_S$. By faithfulness of $Y_S$ on $J_S$ we have
$$
                        B\le I_S,\qquad [B,D_S]=1.             \tag{4}
$$

Fix a four-set $R\subset S$ and take $V=V_R$. In $M$ choose a hyperbolic basis $e,f$ with $V$ the group of additions $f\mapsto f+c e$. This is possible by the conjugacy of Sylow fours in $\mathrm{SL}_2(4)$. Use the ordered basis $e,w,f$. Its form matrix is the antidiagonal identity. The projective centralizer of $V$ in $J_S$ is exactly
$$
 \overline U=\left\{
     u(X,Y,Z)=\begin{pmatrix}1&X&Z\\0&1&Y\\0&0&1\end{pmatrix}
                              : X,Y,Z\in F\right\}.           \tag{5}
$$
Indeed a linear representative commutes with the substitutions without a scalar factor by their eigenvalues. Commuting with the matrix unit in position $(1,3)$ gives an upper triangular matrix with equal extreme diagonal entries. In determinant one the middle entry must then equal the same scalar since $|F^\times|=3$. This proves (5), of order $64$. The duality acts by
$$
           u(X,Y,Z)^\tau=u(Y,X,Z+XY).
$$
Write $U_{R,S}\le D_S$ for the unique lift of (5). Inside it use the same parameters. The subgroup
$$
                         W_{R,S}=\{u(X,X,Z)\}
$$
is abelian of order $16$, its squaring map has image $V$ with kernel $V$, and $t$ acts on it by inversion. It is the full set of elements of $U_{R,S}$ inverted by $t$.

### The spare letters centralize $W_{R,S}$

Let $a\in V^\#$. Choose an interchange of $t,ta$ centralizing $A_{R^c}$. Its image in the five-letter section normalizes $J_S$. As in §4 the image of $V$ under this interchange projects faithfully to the permutation coordinates, because $\tau$ is outer. Hence by §3 the interchange normalizes the actual $V$. We can arrange that it centralizes $V$ using an element of $A_R$ or a correction in $H$ centralizing $A_{R^c}$, as follows.

If $T=S_8$, all permutations on $R$ are allowed and the correction is the one in §6. If $T=A_8$, the induced permutation on $V^\#$ fixes $a$, and could in principle exchange the other two. This needs a separate check, given next.

In that case $Y_S$ has no field label. In the coordinates above let $\sigma$ be entrywise squaring and $\delta$ a generator of the projective linear quotient by $J_S$, of order three by determinant modulo cubes. The duality $\tau$ inverts that quotient and commutes with $\sigma$. If a field label occurs in $Y_S$, multiply by $\tau$ as needed to obtain the image $\delta^e\sigma$ modulo $J_S$. Conjugating by $\tau$ gives $\delta^{-e}\sigma$, so $\sigma$ itself belongs to $Y_S$, whether $e=0$ or not. Its action on $A_S$ is outer: it fixes a Sylow four and interchanges two of its three nonzero parameters, while the normalizer in $A_5$ acts by a group of order three. Thus $C_Y(\tau)$ would induce odd permutations of $A_S$, impossible when $T=A_8$ by §1. With no field label, multiply the interchange by $t$ to remove the duality label if necessary. A projective linear transformation preserving $V$ acts on its matrix parameters by multiplication by one scalar, from conjugation on the single matrix unit. Fixing $a$ forces that scalar to be one. This proves the needed assertion.

In either case we have an interchange centralizing $V$ and $A_{R^c}$. Multiply by $t$ if necessary to remove duality and take the 2-part. There is no surviving field operation since a map $c\mapsto \lambda c^2$ cannot fix all $c\in F$. The linear quotient by $J_S$ has odd order, so the resulting 2-element belongs to $D_S$ and then to $U_{R,S}$. Its displacement by $t$ is $a$. By (5) this forces $X=Y$, and then the displacement is its square $u(0,0,X^2)$. Thus for all three $a$ we have obtained elements centralizing $A_{R^c}$, one in each nonidentity coset of $V$ in $W_{R,S}$. It follows that $W_{R,S}$ centralizes the whole spare $A_{R^c}$. Since that alternating group acts transitively on the choices of the fifth letter, by conjugation all these $W_{R,S}$ are the same subgroup $W_R$.

### The spare letters centralize $U_{R,S}$

The group $U_{R,S}$ normalizes $W_R\langle t\rangle$, since in (5) $W_R$ is normal and all displacements by $t$ have $X=Y$. Put
$$
                       C=C_G(W_R\langle t\rangle).
$$
This is a subgroup of $H$ containing $B$ by (4). Its image in $H/B$ lies in the product of the central line, $V$ and the permutation group on $R^c$, since it centralizes $V$. It contains the actual $V$ and $A_{R^c}$. It follows that $B=O_{2'}(C)$, since the spare permutation image is $A_4$ or $S_4$ with trivial normal odd subgroup, and the kernel over it in $C/B$ is a 2-group. Furthermore the subgroup of $C/B$ generated by all its odd-order elements is precisely $A_{R^c}B/B$. This follows by projection onto the central line and $V$, and by generation of $A_4$ by three-cycles.

Thus $U_{R,S}$ normalizes $A_{R^c}B/B$ in this quotient. Its induced 2-group of automorphisms of $A_4$ centralizes a three-cycle since $D_S\le C_G(A_{S^c})$. But the centralizer of a three-cycle in $\operatorname{Aut}(A_4)=S_4$ has order three. It follows that $U_{R,S}$ centralizes the spare $A_4$ modulo $B$. It does so exactly, because it centralizes $B$ by (4): a displacement in $B$ fixed by a 2-element has 2-power order by iteration, hence is trivial. We conclude as above that
$$
                   U_{R,S}=U_R\quad\text{independently of }S. \tag{6}
$$

## 9. Two systems of fours

In $U_R$ consider the two elementary groups
$$
       E_R^+=\{u(X,0,0)\},\qquad E_R^-=\{u(0,Y,0)\} .
$$
For the moment the names of the two groups may be interchanged. The first fixes the plane $M$ pointwise, adding multiples of $e$ to $w$. The second fixes $w$ and adds values of a linear functional vanishing on $e$, times $w$, to vectors of $M$. Their unordered pair is well-defined in each five-set by $A_S,V_R$: the line of $w$ is the full common fixed space of $A_S$ and $M$ is spanned by its displacements. The line of $e$ is the fixed space of $V_R$ in $M$. Semilinear changes preserve these descriptions. Duality interchanges the two groups, and every other change involving a duality reduces to a semilinear change after this interchange. The unique lifts in $D_S$ preserve the description. By (6) and the spare alternating action, the pair is independent of $S$ and transported by $L$. We have
$$
       (E_R^+)^t=E_R^-,\qquad
       [u(X,0,0),u(0,Y,0)]=u(0,0,XY),\qquad
       [E_R^+,E_R^-]=V_R.                                    \tag{7}
$$

In a common five-set, two different four-subsets $R,R'$ give different fixed lines in $M$. Indeed the five regular fours are exactly the Sylow fours of $A_5$, with their five different translation points. Match the two pairs of $E$-groups by using the same description relative to $M,w$. The two groups on the plane-fixing side commute and generate the whole elementary group of additions of plane vectors to $w$. The same applies on the other side by $t$. For two matched groups the regular four $V_R$ acts trivially on their product modulo $E_R$ of the chosen side, by the two-dimensional translation action or its dual. These statements hold on the actual groups in $G$, since all the asserted relations are inside a 2-subgroup on the quotient, with a unique 2-subgroup lift. The matching is preserved under transport: a change by duality exchanges both sides together.

Fix a triple $R_0$ and denote the other five letters by $I$. Use subscripts $i$ for $R_0\cup\{i\}$, $i\in I$. The pair matching just described is defined on each edge $i,j$. Triangles either all preserve the signs or all reverse them, since $A_I$ acts transitively on triples. In the first case choose signs by matching every group with a fixed initial choice. In the second do the same using the opposite of the match to the initial choice. The triangle condition gives respectively a system in which all positive pairs are matched, or one in which all positive pairs are unmatched. In either case there are just two systems, related by overall reversal. The groups $A_I$ and $A_{R_0}$ preserve the chosen signs by perfectness and odd order respectively. A generator $a$ of $A_{R_0}$ acts fixed-point-freely on each $E_i^\pm$ by its action on the fixed line of the corresponding regular four in the plane. More explicitly that line has nontrivial multiplier, since an element of order three with both eigenvalues one in $\mathrm{SL}_2(4)$ is impossible.

### All matched

Choose three different labels $i,j,k$. The subgroup $W=E_i^+ E_j^+ E_k^+$ is elementary abelian. On $W/(E_i^+ E_j^+)$ the regular fours $V_i,V_j$ each act trivially by the preceding translation calculation. They generate the actual $A_{R_0\cup\{i,j\}}$: their action on these five letters is transitive, has order divisible by twenty and cannot have index three in the simple group of order sixty. Thus $a$ acts trivially on the quotient too. Since $[E_k^+,a]=E_k^+$, this shows $E_k^+\le E_i^+ E_j^+$. The same holds for every $k$ off $i,j$. A three-cycle on those other three letters centralizes $E_i^+,E_j^+$ by (6), yet permutes three distinct subgroups of their product. This is impossible.

### All unmatched

Fix two labels $i,j$ and put $S=R_0\cup\{i,j\}$. In $J_S$ the images of $E_i^+,E_j^+$ now generate a plane group $\mathrm{SL}_2(4)$. For example in the basis of the two fixed lines in $M$ and $w$, the first consists of additions to $w$ from the first line, the second of additions to the first line from $w$. These are opposite translations. They fix the second line. Interchange the two labels if the other orientation occurs.

Crucially, the image of $a$ lies in this plane group **projectively**. Indeed in the basis of the first line, second line and $w$, its matrix is $\operatorname{diag}(\omega,\omega^{-1},1)$ for some element $\omega$ of order three. Multiplying by $\omega$ gives $\operatorname{diag}(\omega^2,1,\omega)$, which acts with determinant one on the first line and $w$ and fixes the second line. Thus in the actual group
$$
                 a=l z,\quad l\in\langle E_i^+,E_j^+\rangle,
                              \qquad z\in Z_S .                \tag{8}
$$
We do not assume that $z=1$.

For every $k\in I-\{i,j\}$, both positive groups in (8) commute with $E_k^-$ by the matching rule. Thus $z$ acts on $E_k^-$ as $a$, and $z^t$ acts on $E_k^+$ as $a$. Since $Z_S$ is abelian and normalized by $t$, the element $u=zz^t$ belongs to $H$. It has odd order and centralizes $A_S$ and $A_{S^c}$. Therefore $u\in B A_{S^c}$ by the letter action at $t$. By (4) the factor from $B$ acts trivially on every group in (7). The other factor permutes the three remaining labels preserving their signs. Since $z=u(z^t)^{-1}$, if this permutation moves $k$ to $k'$, $z$ sends $E_k^+$ to $E_{k'}^+$ while preserving $E_k^-$. That is impossible: the latter two groups commute when $k'\ne k$, but (7) gives a nontrivial commutator before conjugation. Thus $u$ acts trivially.

It follows that $z$ acts as $a^{-1}$ on $E_k^+$ and as $a$ on $E_k^-$. These two actions cancel on their commutator group $V_k$. Indeed in the local coordinates (5) the element $a$ acts by the same multiplier on both parameters, since it is diagonal on $e,f$ with reciprocal eigenvalues in a basis chosen on those eigenlines, and fixes $w$. Equation (7) proves $[z,V_k]=1$. The statement includes all three remaining labels, and $z$ already centralizes $V_i,V_j$. The five regular fours together generate $L$, since every pair generates the alternating group on the corresponding five letters and these alternating groups generate on their union by their common triple. For the latter assertion one may use the three-cycles through two fixed points of $R_0$ and each other letter, obtaining all three-cycles by conjugation. Thus $[z,L]=1$.

Now $z$ centralizes both $E_i^\pm$ in $D_S$, so it centralizes their transports by $L$. This contradicts its nontrivial action as $a$ on $E_k^-$ in (8). The reversed case is excluded as well.

## 10. Conclusion

Under the eight-letter hypotheses of §1 the simple five-letter section cannot be a classical row. The proof uses [FiveClassical](FiveClassical.md) for the single-section list, and the displayed elementary transport arguments for the actual overlap. In particular no Schur multiplier computation was assumed for $\mathrm{PSL}_3(4)$. The possible mismatches of central odd lifts in (8) were handled in the original group. All extra choices concern subsets of the eight letters, the specified sections, elementary groups of at most three matrix parameters and ordinary subgroup and action tables bounded in terms of the input. This conclusion is independent of the tests on exceptional, alternating and sporadic rows.

## 11. The alternating rows at all the tested degrees

For completeness the isolated test of [Nine §1](../standard/Nine.md#1-result) itself excludes every alternating row when $s\ge5$. Here we require the conjugacy of $\tau,\tau a$ in $\operatorname{Aut}(J)$ for a double $a$ in the specified $A_s$, as supplied in the eight-letter application. Take $J=A_n$. The fixed quotient there gives $|O_2(C_J(\tau))|\le2$ by simplicity of $A_s$, its trivial centralizer in $S_s$ and injectivity on every 2-subgroup under passage through an odd kernel.

First consider an automorphism induced by a permutation of $n$ letters. The representing permutation is an involution. If it has at least three interchanges then the even flips on its pairs form a normal elementary subgroup of the fixed group of order at least four. At exactly two interchanges, the subgroup fixing all unused letters is normal and contains the four of even double transpositions on the four moved letters. In fact this subgroup is the four, being the even part of the dihedral centralizer on those letters. Thus just one interchange is possible. Its fixed group is $S_{n-2}$ by parity correction. To contain $A_s$ one needs $n-2\ge5$, and its terminal derived group is then $A_{n-2}$. Hence $n=s+2\ge7$. The automorphism group is the ordinary symmetric group by the [alternating automorphism calculation](../balance/Alternating.md). Any involution of the actual $A_s$ acts nontrivially on the unused letters and fixes both moved letters, so multiplying by it changes the cycle type of $\tau$. This contradicts the conjugacy requirement, including at $s=6$ with either labeling of the $A_6$.

The only remaining possible degree for a nonpermutation automorphism is $n=6$. A fixed $A_s$ then has to be $A_5$, since a fixed $A_6$ would give the identity automorphism. Its index in $J$ is six. Act on its six cosets. The action is faithful by simplicity, with image the alternating group by its order and perfectness. An automorphism fixing that $A_5$ pointwise is implemented in this action by the permutation of cosets induced by the automorphism. It fixes the base coset and centralizes the point stabilizer, hence is the identity since $A_5$ on the remaining five points has trivial permutation centralizer. Faithfulness gives a contradiction again. The case $n=5$ already fails by the order and the nonidentity condition on $\tau$.

Together with [AlternatingTest §6](AlternatingTest.md), §§1–10 therefore leave only the separately stated sporadic hypotheses for this eight-letter test. The qualifications on the finite data of [FiveLetters](../balance/FiveLetters.md) and the extra [mixed-four argument](../balance/MixedFour.md) continue to apply.

## 12. The same five-letter test in degree nine

Here suppose $L=A_9$, $A_9\le T\le S_9$, with the centralizer hypothesis of §1 at this degree, and assume the spare interchanges of [SmallInterchanges](../standard/SmallInterchanges.md). Use five-sets $S$ in the nine letters, so
$$
                  K_S=C_G(A_{S^c}),\qquad |S^c|=4.
$$
Assume for the moment the **single** simple section conclusion of Nine §3 for $K_S$. Then no classical or alternating row is possible for that section. We give the adjustments to §§1–11, in particular those concerning which spare letters have to be fixed when the axis moves. The swap alternative for this degree is a separate input.

The spare $A_4$ is centerless and has trivial permutation centralizer on its four letters. Thus the projection of $C_{K_S}(t)$ is the central line times $T_5$ with no spare cycle factor. The spare transposition of §2 normalizes this $A_4$, which is all that was required. For $R\subset S$ of size four the interchange centralizes $A_{R^c}=A_5$. Use four of the five spare letters for the two additional flips in §3. The interchange fixes their product as before. Since $S_5$ acts faithfully on $A_5$, the transported actions on the two additional pairs again force the same permutations on all the spare letters. The rank-four elementary groups in $S_9$ have the same three orbit types, with one added fixed letter. A transitive orbit of size eight would leave just one point and give rank at most three. With remaining orbit sizes two and four the bound of rank four requires eight moved letters, with the full product on them. Thus the normalizer bounds $24,12,72$ and all the arguments of §§3–5 apply literally, including the centralizer of a rank-four subgroup on the letters, since the ninth letter is the sole fixed point. A full flip throughout means four transpositions, with that spare fixed letter.

In §6 the spare alternating group centralized by $h$ is now $A_5$. The conjugation from $t$ to $y$ in $K_S$ fixes pointwise the spare $A_4$ within it. Consequently the $A_5$ acts in the letters at $y$ by natural permutations on five letters. To check this directly, its projection is faithful by simplicity and the solvable kernel. All its three-cycles are natural by conjugacy to a three-cycle of the fixed $A_4$. Its action has an orbit containing the original four letters. We determine that orbit by adjoining supports of three-cycles. In fact two subsets of size at least three with a point in common generate, by their alternating groups, the alternating group on their union. With at least two points in common, use three-cycles through two common labels. With just one point in common, conjugate a three-cycle involving the common point and two new labels by the first alternating group. The resulting three-cycles have the two new labels in common and generate on their union. Adding the rest now uses the first case. Thus enlarging the four-set by a three-cycle by two points is impossible by order. Some three-cycle must enlarge it, since otherwise the four-set would be invariant, forcing the simple group of order sixty into $S_4$ on its nontrivial orbit there. We obtain the natural alternating group on five letters. The $V$ of §6 therefore projects to the two flips on the remaining four.

Use two disjoint four-sets $R,R'$ and a ninth label in §7, with $V,V'$ their regular fours. Each of $h,l$ centralizes the alternating group on the entire complement of the corresponding four-set, in particular the rotations needed for the commutator pairing. The same calculation gives (3). At $y$ the second regular four is still the one on four of its five spare letters, with pure involutions by odd lifting. For the new construction on this regular four, choose the actual alternating five on the other five labels at $y$ as spare. On these five labels the first two individual flips are transpositions. At $y'$ the same group acts naturally on five letters by the preceding paragraph. Its permutation action by conjugation detects the two original transpositions: to see that there is no change of type, the two identifications of $A_5$ differ by a permutation of five letters, since $\operatorname{Aut}(A_5)=S_5$. The comparison of $p^{h'}$ with $p$ still holds. The common centralizer of $y,yb$ has full odd core $B_y$ as required there, since the permutation factors on the double and its complement are the dihedral group of order eight and $S_5$, both with trivial odd core. Thus we obtain the last position of §5 and the same contradiction.

In §8 the normal subgroup $B$ centralizes every $D_S$ exactly as in (4). For $T=A_9$ the field-label correction uses $T_5=A_5$ as before. The subgroup $W_R$ now centralizes the spare $A_5$, which is transitive on the five choices of the extra letter. The image of $C_G(W_R\langle t\rangle)$ on the spare letters is $A_5$ or $S_5$. Again $B$ is its full odd core and the odd-order elements of the quotient generate the spare alternating factor. The induced action of $U_{R,S}$ there centralizes the spare $A_4$ pointwise, so is trivial by $\operatorname{Aut}(A_5)=S_5$. The correction through $B$ is unchanged. This proves (6) at degree nine.

Finally use a common triple and **six** free labels in §9. All triple matchings are again conjugate under the alternating group of the free labels, which has no quotient of order two. In the all-matched case there are at least three free labels off $i,j$, and rotating any three of them gives the same contradiction. In the reversed case $zz^t$ of (8) now belongs to $B$ immediately, since it centralizes both alternating groups on the five-set and its four-letter complement and is odd. Thus the action cancellation on each commutator four is valid, and all the fours on the original triple with one further letter generate $A_9$ as before. This completes the exclusion. The independent alternating-row check of §11 is unchanged.
