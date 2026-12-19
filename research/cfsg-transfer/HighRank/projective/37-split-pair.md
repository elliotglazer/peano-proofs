# The split pair and the next two normalizers

## 1. Statement and notation

Use the second alternative of [34 §3](34-descent.md), \(r\ge5\). We prove that **row I is impossible in this alternative**. Together with [36](36-pair.md) this disposes of the two-factor socle. No selection or catalogue hypothesis is used.

Here is the starting information. We have \(H_c=C_G(c),\ X_c=H_c/O_c,\ Y=X_c/\langle c\rangle\), and \(\mathcal T=t^G\). The socle of \(Y\) is \(\Delta\times\Delta\), \(\Delta={\rm PSL}_2(r)\), and its preimage in \(X_c\) is
\[
                   K_1\times K_2\times\langle c\rangle,
                   \qquad K_i\simeq\Delta
\]
by 36 §2. The involution \(t\) exchanges the factors, identified by this action. In \(Y\) the coordinates are thus the two copies of \({\rm Aut}(\Delta)\) and the interchange. We write \(P\) for the Sylow subgroup at two of \(H_c\) in 36 §3 and identify it with its image in \(X_c\). We use both the projection \(P\to Y\) with kernel \(\langle c\rangle\) and the actual subgroup \(P\le G\). Denote by \(P_0\) the index-two subgroup preserving both factors. Write \(T\) for a Sylow two-subgroup of \(G\) containing \(P\). In particular \(C_T(c)=P\). A conjugacy of involutions in \(X_c\) gives a conjugacy of the actual lifts in \(H_c\) since the kernel has odd order.

Put \(m=(r-\eta)_2\), \(r\equiv\eta\bmod4,\ \eta=\pm1\); thus \((r^2-1)_2=2m\) and \(m\ge4\). The diagonal group at \(t\) contains a Sylow subgroup
\[
                     D=\langle p,s\rangle,\quad
               |p|=m,\quad s^2=1,\quad p^s=p^{-1}
\]
of \({\rm PGL}_2(r)\), by (2) of 34 and 36 §2. Here \(p\) denotes a rotation, not the characteristic. Choose \(s\) inner so that the four \(U\) used in 34 is \(\langle z,s\rangle,\ z=p^{m/2}\); these are the coordinates from 33 on the smaller fixed group, including the change of parity if needed. The involution \(ps\) is outer on the smaller line, but like the other elements of \(D\) lies in the original \(L\) modulo \(O_t\).

There is an important choice of index-two subgroup here. The lifted \(D\) is taken inside the **linear factor at \(t\)**, and we verify that it preserves both factors at \(c\). Its intersection with the smaller \(\Delta\) does so, since the diagonal is simple. If the other coset interchanged the factors, \(y=tps\) would preserve them, acting by an outer linear involution on both. Then \(C_{X_c}(y)\) would be soluble. Indeed the fixed groups of those projectivities in \(\Delta\) preserve an eigenline pair, and the coordinate outer groups, the possible interchange and the kernel \(\langle c\rangle\) are soluble. But in the opposite four-space \(E'=\langle t,c,z,ps\rangle\) we have \(y\in\mathcal T\), and the four at \(y\) corresponding to the larger inner group in 33 §3 is \(U_y=\langle z,ps\rangle\). This follows because the translations on \(t\langle z,ps\rangle\) fix its difference plane pointwise. Hence \(c\) lies outside \(U_y\langle y\rangle\), so is field type at \(y\) by 33 §2. Thus \(C_{X_y}(c)\) has the perfect simple subgroup \(\Delta\) surviving modulo its odd core, contrary to comparison with \(C_{X_c}(y)\) through \(H_c\cap H_y\). The coordinates used for \(E'\) can be taken simultaneously in \(H_c\cap H_t\) by matching the Sylow subgroup there with the one from 33. This proves the required preservation.

In the individual factors let
\[
              D_i=P\cap K_i=\langle p_i^2,s_i\rangle,\qquad
              z_i=p_i^{m/2},\qquad z=z_1z_2,\qquad s=s_1s_2.       \tag{1}
\]
Here \(p_i\) so far denotes a projectivity in the \(i\)-th coordinate; its even powers and \(s_i\) have the indicated individual lifts in \(K_i\). Indeed \(P_0\) contains the diagonal \(D\) and the Sylow subgroups in the two factors, which project onto the Sylow subgroup \(\langle p^2,s\rangle\) in the inner line. The coordinate projections of \(P_0\) are two-groups containing \(D\), so each meets \({\rm PGL}_2(r)\) in exactly \(D\).

We will use the two spaces
\[
           V=\langle z_1,z_2\rangle,\qquad
           W=\langle z_1,z_2,c\rangle.
\]
They are elementary in \(P\). The point of the proof is to determine enough of the action of the **global** Sylow subgroup on these spaces to apply transfer with a full centralizer.

## 2. Restrictions on field coordinates

Each coordinate of \(P_0\) normalizes \(D\), by the last observation in §1. Its projective-linear part is in \(D\). If \(r\) is not square there is no field image at two. If \(r\) is square, use coordinates in which \(p\) is a split dilation of order \(m=(r-1)_2\), and \(s\) interchanges the eigenlines by inversion. This is possible since the coefficient of an inner reflection is a square. The two-part of the field group has a generator, adjusted by \(s\) if necessary, acting on \(p\) by an exponent \(1\bmod4\) and fixing \(s\). This generator normalizes \(D\). The normalizer of \(D\) in \({\rm PGL}_2(r)\) is \(D\): a normalizing projectivity respects the eigenline pair of the characteristic rotations, and its torus part has square in \(\langle p\rangle\). Thus the coordinate group lies in the group generated by \(D\) and the adjusted field generator. The involutory power \(h_*\) of that generator acts by
\[
                      p\longmapsto p^{1+m/2},\qquad s\longmapsto s
                                                                    \tag{2}
\]
by the same valuation calculation as [32 §2](32-field.md). Here \(m\ge8\). In particular an involution with nontrivial field image has trivial determinant label. An odd rotation times \(h_*\) has square a power of \(p\) with exponent of two-part two, and an odd rotation times \(s h_*\) has square \(p^{m/2}\).

**No involution in \(P_0\) has nontrivial field image in both coordinates.** Suppose one did. Multiply it by a member of \(K_1K_2\) so that its image in \(Y\) is the simultaneous coordinate field involution. This uses the trivial determinant labels. The new element commutes with \(t\) in \(X_c\), since the image commutes modulo \(c\) and \(t\not\sim_G tc\). Compare with \(C_{X_t}(c)\) by 36 §2. In the fixed basis at \(c\), a semilinear map inducing an order-two field change on the field of \(r\) elements has field image of order four on the field of \(r^2\) elements. Thus the new element has nonidentity square in \(X_c\). Its square belongs to \(\langle c\rangle\), so equals \(c\). But multiplication by \(K_1K_2\) could not change the square modulo that normal subgroup of the factor-preserving group, which misses \(c\). This contradiction proves the assertion.

Consequently every elementary subgroup of \(P\) of rank at least five lies in \(P_0\). If it contains a swap, the projected elements of its base subgroup form a twisted diagonal, determined by their first coordinates. Their field labels agree because the field group is abelian. Thus the coordinates are projective linear, of elementary rank at most two, and the central kernel and the swap add at most two.

Also,
\[
                        P_0\cap\mathcal T=\varnothing.              \tag{3}
\]
Indeed for a putative member \(y\), each coordinate acting by identity, an inner involution or a field involution has a centralizing inner four. For the field involution use the fixed projective group over \(\sqrt r\) as in 36 §1. For an outer linear involution there is at least a centralizing inner involution, by parity on \(\Delta\). If both coordinates are inner or trivial, these two fours together with \(c\) already give elementary rank five in \(H_y\), by lifting the subgroup with \(y\) through the odd kernel. More explicitly take a Sylow subgroup over the elementary subgroup generated by the indicated groups and \(y\) in \(X_c\), containing the actual \(y\). If at least one coordinate is outer, the element \(y\) itself adds one to the rank of the fixed groups together with \(c\). This again gives rank at least five unless both coordinates are outer linear. Rank five is impossible by 33 §2. In the last case both projections are conjugate to \(ps\) by inner projectivities. In fact the outer reflections are conjugate in \(D\), and a conjugator of odd determinant can be corrected by the target reflection itself. Thus \(y\) is conjugate to \(ps\) or \(cps\). At \(t\) these are inner and field types respectively, neither a label of row I. This proves (3).

## 3. The first enlargement forces independent determinants

By (3) and transfer \(P<T\), for otherwise the action on the pair detects every conjugate of \(t\) in \(P\). Write \(Q=N_T(P)>P\). We claim that
\[
              Z(P)=\langle c,z\rangle,\qquad
              z\text{ is characteristic in }P,\qquad
              |Q:P|=2,\qquad c^g=cz\quad(g\in Q-P).               \tag{4}
\]
The center follows from 36 §3, since both indicated involutions are central in \(P\). For \(z\) this uses that \(P_0\) normalizes the two projective Sylow groups \(D\), hence fixes both \(z_i\) individually, with exact lifts in \(K_i\). To see that \(z\) is characteristic, let \(Z_j(P)\) denote the upper central series, starting with \(Z_1(P)=Z(P)\), and \(\Omega_1\) the subgroup generated by the involutions. Then
\[
                        [P,\Omega_1(Z_2(P))]=\langle z\rangle.       \tag{5}
\]
In fact \(z_1^t=z_2\) gives one inclusion. An involution central modulo the center cannot exchange the two factors, as is seen by commuting it with a noncentral-in-\(P\) reflection \(s_1\) of the first factor. It centralizes \(D_1,D_2\) since each commutator belongs to the individual factor, disjoint from \(Z(P)\). Commutation with \(t\) modulo \(Z(P)\) makes its field labels identical, hence trivial by §2. In \(D\), the centralizer of \(\langle p^2,s\rangle\) is \(\langle p^{m/2}\rangle\) at \(m\ge8\) and the inner four at \(m=4\). Thus this involution belongs to \(K_1K_2\langle c\rangle\). All its commutators with \(P\) lie in \(K_1K_2\), proving (5). Since \(C_T(c)=P\), (4) follows.

Fix \(g\in Q-P\) and put \(y=t^g\), a swap by (3). In the four \(U^g\) the element \(z\) is unchanged. The other two nonidentity elements project to outer linear involutions in both coordinates. To prove this, note that \(U\) lies in the elementary group
\[
                 E_*=\langle c,z_1,z_2,s_1,s_2\rangle
\]
of rank five, so \(U^g\le P_0\). Commuting with \(y\) gives the same field and determinant labels in both coordinates, hence no field change. Suppose all are inner. Then \(U^g\) lies in the simple diagonal
\[
                   \{k k^y:k\in K_1\}.
\]
Indeed the only ambiguity is multiplication by \(c\), and \(y\) times any involution in that diagonal is conjugate to \(y\) by \(K_1\). A shift by \(c\) would give a conjugate of \(yc=(tcz)^g\notin\mathcal T\), although \(yU^g\subseteq\mathcal T\). The diagonal supplies an element rotating the three involutions of \(U^g\), by the quaternion calculation in [22 §1](22-dihedral.md). It fixes \(c,y\) and therefore normalizes
\[
                         E^g=\langle c,y,U^g\rangle,
\]
where \(E\) is the elementary group from 34 §1. Lift this action over \(O_c\) by matching Sylow subgroups over \(E^g\). It moves \(cz\), whereas every element normalizing \(E^g\) must fix \(c^g=cz\) by 34 §1. This proves the assertion. In particular
\[
              (s_1s_2)^g\text{ projects to an odd reflection
                          on each coordinate}.                     \tag{6}
\]

Every element of \(E_*^g\) commutes with this pair of reflections. Neither coordinate of an involution in this elementary group can have a field change, since then it or its product with (6) has the forbidden mixed involutory label of §2. Inside \(D\) the centralizer of each of the two reflections is a four. Since \(E_*^g\) has order 32, the projection has to be the full product of these two fours, and its kernel must contain \(c\). In particular an individual outer reflection in the first coordinate lifts to an involution of \(P_0\). By multiplying by an inner rotation we can take that reflection to be \(ps\), since the lifted reflection inverts the inner rotations. Choose such a lift and its conjugate by \(t\) in the other coordinate. They commute: their product is a lift of the simultaneous \(ps\), differing by at most \(c\) from the known involution, so has square one. Each also commutes with the opposite inner factor, by the faithful projection on that factor.

Multiplying the new reflections by the respective \(s_i\) gives actual lifts \(p_i\) of the individual rotations \(p\). Their squares are the original \(p_i^2\) in (1), since the new reflection acts exactly on \(s_i\) in \(K_i\). Thus we have
\[
             B=D_1^*\times D_2^*\times\langle c\rangle\le P_0,
             \qquad D_i^*=\langle p_i,s_i\rangle\simeq D.          \tag{7}
\]
This is exactly the subgroup of \(P_0\) with no field images. Each projective coordinate in the absence of fields lies in \(D\), and (7) includes the full kernel of projection.

## 4. Action on the two dihedral groups

We claim that
\[
                 Z_2(P)=W,\qquad C_P(W)=P_0.                       \tag{8}
\]
Indeed \(W\le Z_2(P)\). A member central modulo \(Z(P)\) is not a swap and centralizes each \(D_i^*\) after projection into \(Y\). Its projected commutator with an element on one coordinate is supported on that coordinate and cannot be the simultaneous \(z\). Apply the calculation of 36 §3 to the full projective Sylow subgroup on each coordinate. Only the two half-turns are possible, giving \(W\), and the action of \(t\) gives the second assertion.

It follows that every \(g\in Q\) preserves \(P_0\). It preserves \(B\) as well. For an involutory generator \(u\) on one axis in (7), \(u^g\) commutes with its conjugate by the swap \(t^g\). The field labels of \(u^g\) cannot both be nonzero by §2. If just one is nonzero, the product with this commuting conjugate has both field labels nonzero and is an involution, again impossible. Thus \(u^g\in B\). Now \(c^g\in B\), proving the assertion. In particular \(Q\) preserves \(V=\Omega_1(B')\).

Choose \(g\in Q-P\), multiplying by \(t\) if necessary so that \(g\) fixes both \(z_i\), using (4). The action on \(B/W\) respects the two individual factors. More explicitly, a reflection on axis \(i\) has commutator subgroup with \(B\) equal to \(\langle p_i^2\rangle\). Its image is an involution of \(B\) with the same cyclic commutator group up to conjugation, with sole involution \(z_i\) in that commutator group. It must project to a reflection on axis \(i\) and be central on the other axis. A reflection on both axes would give a noncyclic commutator group. This argument includes \(m=4\). Applied to both generating reflections on each axis it proves the assertion. By (6), the image of \(s_i\) is an odd reflection modulo \(W\). Since automorphisms of \(D_i^*/\langle z_i\rangle\) induced here send the rotation generator to an odd power of itself, \(g\) interchanges reflection parity on both axes. For \(m=4\) the same statement follows from the two distinct generating reflections having independent images in the quotient four.

Consequently every \(a\in gP_0\) acts on each axis modulo \(W\) by
\[
                 p_i\longmapsto p_i^{d_i},\qquad
                 s_i\longmapsto p_i^{j_i}s_i,\qquad
                         d_i,\ j_i\text{ odd}.                    \tag{9}
\]
Indeed in \(P_0\) all actions on each coordinate preserve reflection parity, by the projective and field descriptions in §2. We emphasize that (9) concerns the quotient; a central shift in the images of the generators has not been ruled out.

## 5. No longer normalizer chain

We have
\[
               Z(Q)=\langle z\rangle,\quad Z_2(Q)=W,\quad
               C_Q(W)=P_0,\quad V\text{ characteristic in }Q.      \tag{10}
\]
The center lies in \(P=C_T(c)\) and (4) gives it. The action on \(W\) includes the swap \(t\) and the change \(c\mapsto cz\) fixing \(V\) by \(g\), so \(W\le Z_2(Q)\). Every member central modulo \(z\) acts trivially on \(B/W\), excluding the coordinate swap and the parity change (9). Thus it belongs to \(P_0\) and hence to \(Z_2(P)=W\). The centralizer assertion follows. For characteristicity, write \(R=\Omega_1(P_0)\). If \(m=4\), then \(r\) is not square, \(R=B\) and \(V=B'\). At \(m\ge8\) we have
\[
                [R',R]=\langle p_1^4,p_2^4\rangle,\qquad
                V=\Omega_1([R',R]).
\]
Indeed in each coordinate \(R\) uses at most the field involution of (2), so
\[
           \langle p_1^2,p_2^2\rangle\le R'
                               \le\langle p_1^2,p_2^2,c\rangle .
\]
The lower bound follows from \(B\le R\), and the upper from (2) and the dihedral relations in the projection. The even rotations belong to the simple factors, where their conjugations have no ambiguity by \(c\). The next commutators therefore give the stated fourth powers. This proves (10).

Put \(T_1=N_T(Q)\). Its action on \(W\) preserves the flag
\[
                            \langle z\rangle<V<W .
\]
The kernel is \(P_0\), since centralization of \(c\) alone forces membership in \(P\). The full flag stabilizer has order eight, and \(Q/P_0\) has order four. If \(T_1=Q\), then \(T=Q\). Otherwise \(T_1/P_0\) is the whole flag stabilizer, consisting of the two possible permutations of \(z_1,z_2\) and all four changes \(c\mapsto cv\) for \(v\in V\). Its center has two elements and the nonidentity one is the image of \(g\).

In this latter case
\[
                    Z(T_1)=\langle z\rangle,\qquad
                    Z_2(T_1)=V,\qquad \Omega_1(Z_3(T_1))=W.       \tag{11}
\]
For the first equality use \(C_T(c)=P\) and (10). For the second, an element central modulo \(z\) sends \(c\) to \(c\) or \(cz\), so belongs to \(Q\). It lies in \(Z_2(Q)=W\), where the full flag action leaves exactly \(V\) central modulo \(z\). Conversely \(W\le Z_3(T_1)\). An involution in \(Z_3(T_1)\) has commutators with \(T_1\) in \(V\), so its image on \(W\) is central in the flag stabilizer. This leaves \(P_0\) and \(gP_0\); (9) excludes the latter by the action on \(B/W\). Its commutator with \(t\) being in \(V\) makes its two field labels equal. Hence it lies in \(B\) by §2. Its commutator with \(g\) being in \(V\) excludes any reflection component by (9). Thus it is a central involution of \(B\), proving (11). Now \(N_T(T_1)\) also acts on the same flag with the same kernel, so cannot be larger. The normalizer condition gives \(T=T_1\).

In either event \(V\) is normal in \(T\), and \(T/P_0\) acts on \(W\) as the group of order four or the group of order eight just described.

## 6. The transfer obstruction

On the flag action take the binary homomorphism
\[
             \lambda=\epsilon+e_1+e_2,\quad
             c\longmapsto c z_1^{e_1} z_2^{e_2},
\]
where \(\epsilon\) is one if the two axes are exchanged and zero otherwise. The sum of the exponents is invariant under that exchange. The homomorphism detects \(t\). An involution with \(\epsilon=1\) necessarily has \(e_1=e_2\). Thus the only involutions killed by \(\lambda\) are in \(P_0\) or \(gP_0\). By [31 §1](31-transfer.md) and (3), there is
\[
             a\in gP_0\cap\mathcal T,\qquad
                      S_a=C_T(a)\in{\rm Syl}_2(H_a).               \tag{12}
\]
In particular \(a\) fixes \(V\) pointwise and \(c^a=cz\).

We first check the severe restriction
\[
                     \Omega_1(C_{P_0}(a))=V.                       \tag{13}
\]
Suppose \(u\) is an involution of this centralizer. For \(m=4\) we have \(u\in B\), and its image modulo \(W\) is fixed under (9), so neither coordinate is a reflection. This gives \(u\in W\). For \(m\ge8\), write the projective-semilinear coordinate of \(u\) in the form \(d h_*^\alpha\) with \(d\in D\), taking \(\alpha=0\) if the field label is absent. On the corresponding dihedral group modulo its center it acts by conjugation by \(d\), since (2) acts trivially there. Commutation with \(a\) requires that this inner automorphism be unchanged when its inducing element is transformed by (9). A reflection changes parity, and the two images cannot differ by a central element of the quotient dihedral group: its central rotation has exponent \(m/4\), even. Thus \(d\) is a rotation. The square condition and (2) leave just the identity or the half-turn, since \(2+m/2\) has two-part two. In particular \(u\) fixes the actual \(s_i\) on each coordinate, by injectivity on the inner factor. If the field label were nontrivial on axis \(i\), (2) would change the odd reflection in the \(i\)-th projection of \(s_i^a\) by \(z_i\), whereas \(u\) must fix \(s_i^a\) by commutation. This leaves \(u\in W\) also at \(m\ge8\). The fixed part of \(W\) is precisely \(V\), proving (13).

Finally \(a^c=az\) and \(z\) is central in \(T\), so \(c\) normalizes \(S_a=C_T(a)=C_T(az)\). Use the local notation \(J_a,A_a\) of 33 at \(a\), with the Sylow subgroup (12). In these coordinates \(z\) is the inner half-turn. Indeed \(az\in\mathcal T\), and central involutions of \(S_a\) lie in \(A_a\) by centralizing the inner dihedral group, as in 33 §4. In row I only \(a\) and \(a\) times the inner half-turn occur there.

The normal four \(V\le S_a\) is contained in \(J_a\). Its involutions could lie outside \(J_a\) only for split determinant, in which case a diagonal reflection has at least \(m\ge4\) conjugates under the full dihedral rotations, impossible in a normal four. Also \(V\) contains \(z\) and has no member of \(\mathcal T\) by (3). We find in \(S_a\) an elementary group \(E'\) of rank four containing \(a,V\), invariant under \(c\), with
\[
                         [E',c]\le\langle z\rangle.                \tag{14}
\]
If \(V\not\le A_a\), use \(E'=A_aV\); the intersection is exactly \(\langle z\rangle\). The subgroup \(A_a\) is characteristic in \(S_a\) by 33 §2. Also \([T,c]\le V\) by the flag action and \([V,c]=1\). Hence \([A_a,c]\le A_a\cap V=\langle z\rangle\), proving (14). This includes a four made from two opposite reflections when the rotation order is four. If \(V\le A_a\), then \(A_a=V\langle a\rangle\). Extend to \(E'=A_a U'\) with \(U'\) an inner four containing \(z\). Again \(E'\) is \(c\)-invariant since \([T,c]\le V\). It meets \(\mathcal T\) in \(aU'\) by 33. Thus \([aU',c]\) consists of differences in \(U'\cap V=\langle z\rangle\), giving (14) on all generators.

Consequently \(C_{E'}(c)\) has order at least eight. It centralizes \(V\) and belongs to \(P=C_T(c)\), so belongs to \(P_0\). It centralizes \(a\) as well. This contradicts (13), proving the exclusion.

The argument uses bounded normalizers of table subgroups and the three indicated upper central steps. In particular the enlargement in §5 is proved exhaustive in the ambient Sylow group, and the transfer count needs no hypothesis about a conjugate being fully centralized whenever it lies in a given coset.




