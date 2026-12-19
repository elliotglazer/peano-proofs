# Odd extensions and field coordinates for the two hexagons

We use the ordinary untwisted $G_2(q)$ with $q=2^k\ge4$ and triality $\,{}^3D_4(q)$ with $q=2^k\ge2$. Write $F=\mathbb F_q$ in the first case and $F=\mathbb F_{q^3}$ in the second, $f=\log_2|F|$ and $K=\mathbb F_q$. By [RankTwo §§1–5](../../B6/RankTwo.md) we can use the group $G=H_0$ of fixed root matrices for the prescribed simple output. We assume simplicity as supplied by the simple quotient in PUHyp. In particular triality at two is included by the perfectness argument with the $CD$ bracket, without any ambiguity in the derived group. The group $G_2(2)'$ is a separate case.

Use the ordered positive root labels $A,B,C,D,E,L$ of that note. Here they denote **root groups**, not sections in PUHyp. Roots $A,C,D$ have their parameters in $F$ and $B,E,L$ in $K$. Write $U$ for the positive Sylow, $T$ for the torus, and $s,r$ for the Weyl interchanges on the first and second simple roots. Thus $s$ exchanges $B,E$ and fixes $L$, while $r$ exchanges $A,C$ and fixes $D$. The coordinates are the ordinary ones on simply laced roots in triality, with the displayed orbit representative in RankTwo for the parameter. The maps on parameters in the preceding exchanges are the identity, by simple reflection on the representative roots. Write $X_{-B}$ and similarly for opposite roots.

## 1. Rank one and a linear subgroup

For each signed simple pair the group is $\mathrm{SL}_2$ over its root field. Indeed the one-node formulas (51), with the weight torus on that node, hold on the fixed groups by the commuting legs in the folded case. Root lifts from the ordinary node products have the stated additive law, diagonal conjugations and interchanges. Compare words on the paired generators here and in the standard two-by-two group. Both admit the same two-cell reduction as in (156) of [MS-linear-factors](MS-linear-factors.md). Uniqueness in (52), including the torus coordinates, gives injectivity in the comparison in both directions. In particular the diagonal group from either rank-one subgroup and the one from the other give independent coordinates in $T$.

The long roots $B,E,L$ and their negatives give a subgroup
$$
                    J\simeq\mathrm{SL}_3(K),                     \tag{388}
$$
where $B,E,L$ correspond to upper positions $12,23,13$. Indeed the commutator of $B(u)$ and $E(v)$ is $L(uv)$, with no further terms. The Weyl group of the long roots has order six, interchanging the coordinates as in $\mathrm{SL}_3$. The diagonal coordinates of $B,E$ are independent. To see this, the coroot of $E=sB$ is the sum of the coroot of $B$ and that of $A$ in the split case, or of $B$ and the three outer coroots in triality. This follows by reflecting the simple coroot, since the long simple against the short coroot has pairing $-3$ in the split case and each ordinary adjacent pairing in triality is $-1$. More explicitly the coefficient added to the $B$ **coroot** is given by the opposite pairing, $-\langle A,B^\vee\rangle=1$. Thus its diagonal word has the $B$ coordinate and the common outer parameter in $K$. The conjugation rules on these three root groups are those of the two-by-two diagonal blocks in $\mathrm{SL}_3$. All other required nonopposite relations follow by this Weyl group from the positive ones, using (50). The same paired Bruhat reduction now has six cells and coordinates detected in both groups, proving (388). In particular the subgroup in (388) retains its center when $3\mid q-1$.

The element $s$ induces inverse transpose followed by reversal on $J$, since it exchanges $B,E$ and their negatives and fixes $L$ and its negative. The subgroup $I=\langle A,X_{-A}\rangle\simeq\mathrm{SL}_2(F)$ centralizes $L$ by the root strings, and contains $s$. These two facts will be used together. The first holds also in the folded case since no ordinary outer simple can be added to or subtracted from the highest root.

## 2. Lifting through an odd central kernel

A perfect group mapping onto $G$ with odd central kernel maps isomorphically.

To prove this, every 2-subgroup has a unique lift of the same order, so all relations within a signed positive group hold on its lift. The opposite simple pairs lift to their rank-one groups without kernel by the rank-one argument for (156). Recall why it is valid also for $q=2$. The scaled interchanges are involutions with uniquely prescribed images. Their products with the unit interchange give diagonal lifts inverted by the unit interchange. Such a lift is unique in the abelian preimage of the cyclic diagonal by odd centrality, so they multiply by the parameter law. This gives the two-cell proof using (156), with trivial diagonal when the parameter field has order two.

Each element over $T$ normalizes either lifted rank-one subgroup since it normalizes the two opposite root groups. It therefore centralizes their diagonal subgroups by injectivity on each rank-one subgroup. So the two lifted diagonal groups give a torus mapping isomorphically to $T$. The lifted $s,r$ are involutions, and $(sr)^6$ is central and inverted by $s$, hence trivial. They give precisely the dihedral Weyl group. They normalize the lifted torus. Indeed for a diagonal $h$ in the lifted torus, $hsh^{-1}s$ is in the first lifted rank-one subgroup, projects into its diagonal, and therefore belongs to the lifted torus. Use the analogous calculation for $r$. Conjugation on root groups is the prescribed one by uniqueness of the 2-lifts.

Now run the positive-cell reduction (52) on these lifts. The fixed group form of that reduction also follows by moving all roots other than the first simple row past its interchange, and using (156) if the image of that simple row has negative sign. The lifts generate because their images generate and the extra kernel is central in a perfect group. A kernel element must lie in the upper cell of the identity. That lifted upper group maps injectively by its torus and positive factors. This proves
$$
            D_{\rm PU}=L_{\rm PU}Q/Q\simeq G                     \tag{389}
$$
whenever its simple quotient is one of the two rows here, since the kernel in that application is odd by (310).

## 3. Recovering the two signed simple groups

For use with outer involutions we show directly that every automorphism is inner times a field automorphism. The opposed-chamber method is related to [Crossing §§1–3](../outer/Crossing.md) and [Polygon](../outer/Polygon.md). Only the tables of RankTwo and the formulas just proved are needed in these two rows.

Use the set of Sylow 2-subgroups, with $U$ and $U^-$ the standard pair. Since $N_G(U)=UT$, the $U$-orbits correspond to the twelve cells (52) with sizes the products of the simple row sizes in reduced words. Indeed a reduced word in $s,r$ alternates, and the roots made negative in the inverse are the successive prefix images of the next simple root by the six-label table in RankTwo §4. Their positive product acts regularly on the cell. The opposite cell is the unique one of size $|U|$, so after an inner adjustment an automorphism preserves $U,U^-$ and $T=N_G(U)\cap N_G(U^-)$.

The simple cells at $U$ are intrinsic as a set. In the split case they are the two smallest nonidentity orbits. In triality their sizes $q,q^3$ are distinct and every longer word has size at least $q^4$. In the split case the cell of $s$ preserves the center of $U$ in the following sense. Its representative $s$ lies in the normalizer of $Z(U)=L$, and $r$ does not, as $r$ sends $L$ to $E$. This distinction is unchanged on the respective double cosets since $UT$ normalizes $L$. Thus the two labels are preserved separately. The identical distinction applies at $U^-$.

The union of $UT$ and its simple double coset at $s$ is the subgroup $P_s$ generated by $UT$ and $s$, by the two-cell calculation. Its opposite is $P_s^-$. We have $U\cap P_s^-=A$ and $U^-\cap P_s=X_{-A}$. Indeed the $P_s^-$ orbit at $U^-$ has $|F|+1$ points. The $\lvert F\rvert$ translates by $A$ are distinct by $U\cap N_G(U^-)=1$, and $sU^-s^{-1}$ is not opposite to $U$, by the length of $s$ times the longest element. Thus any element of $U\cap P_s^-$ gives one of those $|F|$ translates and already lies in $A$. The other assertion follows by reversal. The proof with $r$ recovers $B,X_{-B}$.

## 4. Field and torus adjustment

The action of $T$ by multiplication on the two simple parameters identifies it with $F^\times\times K^\times$. It is faithful since any element in the kernel centralizes both signed simple pairs and $G$ is centerless, and the orders agree. Thus an automorphism preserving $U,U^-$ acts on the positive simple groups by scalar times a field power. Indeed a linear map normalizing all multiplications, divided by its value at $1$, preserves multiplication and addition. Adjust the two scalars simultaneously by $T$.

For each simple pair, the map on the negative group now has the same field exponent by inversion of the multiplier characters. The scalar there is one. In fact the image of the unit interchange in the rank-one group must swap the two opposite groups. A product $x(1)y(c)x(1)$ can do so only when its diagonal entries $1+c$ vanish. Hence both unit interchanges are fixed, including when a root field has order two.

The field powers on the simple pairs agree on $K$. For $u\in F,v\in K$ the first component of $[A(u),B(v)]$ modulo groups of height at least three is $C(uv)$ by RankTwo §5. The higher groups are preserved since they are Weyl translates of the two signed simple groups, and $C=rAr^{-1}$ with unchanged parameter. Taking $u=1$ proves compatibility. Thus the adjusted automorphism is the single field power acting on $F$, as these groups generate. Such entrywise powers act on the fixed group since they commute with the diagram and field maps. A field power giving an inner automorphism fixes the standard pair, so comes from $T$ and is trivial on the parameters by evaluation at one. Therefore
$$
                  \operatorname{Aut}(G)=G\rtimes C_f,            \tag{390}
$$
with the indicated generator the field squaring.

If an elementary 2-subgroup in this automorphism group has nontrivial field component, it can be put inside $U\rtimes\langle\sigma\rangle$ by Sylow, where $\sigma$ is the unique field involution. An involution $u\sigma$ there is $U$-conjugate to $\sigma$. Indeed filter $U$ by height. Each successive quotient is a sum of additive root groups over $F$ or $K$, on each of which $\sigma$ is a field involution because $f/k=1$ or $3$ and $k$ is even. At the first nonzero layer the involution condition gives a fixed vector. The map $x\mapsto x+\sigma x$ fills the fixed field by counting its kernel. Conjugation removes the layer, and iteration proves the assertion. Thus the inner part of the elementary group lies in the positive group over the fixed subfields, with parameter sizes $\sqrt q$ and $\sqrt{|F|}$. This also holds when the resulting split field is binary, since the calculation concerns just the positive products.

## 5. Input checks

* The use of a perfect lift in §2 is necessary. A direct product with an odd group would have the same canonical lifted root groups, which would not generate that extra factor.
* The two simple orbit sizes in triality include $2$ and $8$ at $q=2$. The two-step sizes begin at $16$. Thus the intrinsic signed simple argument has no exceptional tie there.
* All rank-one expressions and opposite words use finite groups from the matrix tables. Filtering by positive height takes at most five steps. The order of each intermediate scalar field is at most $q^3$. The ordinary root identities and finite replays are those in RankTwo and [Lie-review](Lie-review.md).

Local SHA-256 inputs follow.


```
RankTwo.md D78B2E70C06B6ED21A897D3EDBF259938FEF61B27F6FF32FD44E75BCC6A13EE3
MS-linear-factors.md 35170DAAE6771481301B575B08387D14586F614B95386E55DE0EA9175E111066
MS-offenders.md A6DF3EA16BD090A77A380F4BB58B1F33DFB935B19B1550323872A379929F7BB6
Crossing.md E0DC3C84677F904B54274A68C6B8D0C71B80EA3D9E5B6418965B8EB2C3269D90
Polygon.md FF475CB392CC7E22E011CE5F41582ADF163E03893775279A0B5D03F21E59CB19
Lie-review.md 4A5AC204CCAA10371DE523271D44A360932076D02C42458963579105D700DEDC
```
