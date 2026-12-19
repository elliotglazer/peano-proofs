# Excluding two exchanged simple factors with eight local labels

## 1. The local group and the base of the permutation action

Suppose the two factors in [39 §4](39-support.md) are simple. We prove this impossible for \(r\ge5\), without a size maximum on components or a secondary selection. We retain the hypotheses of 39 §1, in particular the transitivity criterion of [38 §1](38-eight-labels.md). The proof below uses the flag argument of [37](37-split-pair.md) but allows a larger action kernel. Neither the assertion there that simultaneous field images are excluded nor its proof by nonconjugacy of \(t,tc\) is used here.

Write \(X=X_c\) and let \(K_1,K_2\) be the two simple components. Each is \(\Delta={\rm PSL}_2(r)\), and we identify the factors by the interchange \(t\). Their product \(K=K_1\times K_2\) is normal in \(X\). Indeed another component conjugate to either could not be interchanged by \(t\), by uniqueness of the support. If fixed, it has a nontrivial involution fixed by \(t\), since its involutions are odd in number. This involution centralizes the diagonal \(\Delta\) of the supporting pair. By (1) of 39 the only two-elements of \(C_X(t)\) doing this belong to \(\langle t,c\rangle\), since that group is central in \(C_X(t)\) and the reduction has odd kernel. Neither \(t\) nor \(tc\) centralizes \(K\), and \(c\) cannot belong to a centerless component. This proves the assertion. Thus \(X\) acts on \(K\) through the two automorphism coordinates and their interchange.

Let \(P\) be Sylow at two in \(H_c\), through the chosen Sylow subgroup of \(H_t\cap H_c\) in 39. Identify \(P\) with its copy in \(X\) and let \(T\) be Sylow at two in \(G\) through \(P\). Thus \(C_T(c)=P\). Write \(P_0\) for the index-two subgroup of \(P\) preserving both factors and \(R=C_P(K)\) for the kernel. Then
\[
                        C_R(t)=\langle c\rangle .                  \tag{1}
\]
This again follows from (1) of 39. As in 37 the involution labels \(\mathcal T=t^G\) are unambiguous in \(X\) since all lifts of an involution to involutions through the odd kernel are conjugate. We claim
\[
                       P_0\cap\mathcal T=\varnothing .             \tag{2}
\]

For \(y\) in this intersection, any identity, inner involution or field involution on a coordinate has an inner four centralizing it. For the last case use the fixed basis over \(\sqrt r\) as in 36 §1, giving \({\rm PGL}_2(\sqrt r)\); an involutory semilinear projectivity can be rescaled to have square one by the norm map. An outer linear involution centralizes an inner involution by parity. The two inner groups so obtained, together with \(c,y\), give elementary rank at least five unless both projections are outer linear. Indeed the two fours together with \(c\) suffice whenever both are available, and any outer projection makes \(y\) independent of the inner groups and \(c\). The elementary group lifts over the odd kernel containing the given \(y\), contradicting 33 §2 at \(y\).

In the remaining case \(C_{K_i}(y)\) has a cyclic normal odd subgroup of index two. In fact the outer linear involution has eigenline pair of torus order \(r+\eta\) in the projective group, where \(\eta=\pm1\) and \(r\equiv\eta\bmod4\). For a representative of trace zero this follows by testing whether the negative of its nonsquare determinant is a square. Its centralizer in the projective group consists of the torus and its inverting coset. The inner torus has order \((r+\eta)/2\), odd, and the inverting coset meets the inner group. Hence in
\[
             C_X(y)/O(C_X(y))\simeq C_{X_y}(c)/O(C_{X_y}(c))        \tag{3}
\]
the normal group \(C_K(y)\) gives a normal four \(F\), disjoint from \(\langle c,y\rangle\). Indeed \(C_K(y)\langle c,y\rangle\) is their direct product, with characteristic odd core the product of the odd tori. We use throughout the marked isomorphism via the two surjections from \(H_c\cap H_y\) with odd kernels.

The elementary group \(F\langle c,y\rangle\) has rank four. By 33 §2 the action of \(c\) at \(y\) is therefore field or inner. Field is impossible since then the group on the right of (3) has a normal simple group \(\Delta\) with centralizer \(\langle c,y\rangle\), as in 39 (1). Its normal four \(F\) would centralize \(\Delta\). In the inner case \(c\) itself lies in \(L_y\) since \(y\) times an inner involution is a label by row III. Use a Sylow subgroup at \(y\) centralizing \(c\) and containing the displayed rank-four group via (3), in which \(c\) is the inner half-turn. This can be done by first placing \(c\) at the central half-turn of the standard Sylow subgroup and then using Sylow conjugacy in its centralizer. In this Sylow subgroup the rank-four group contains an inner reflection by 33 §2. Conjugation by the quarter-turn in the inner dihedral group changes that reflection by \(c\). But the commutators of \(F\langle c,y\rangle\) with the Sylow subgroup lie in \(F\), which misses \(c\). This proves (2), including when the rotation order is four.

## 2. Coordinates and the first enlargement

We adopt the notation of 37 §1:
\[
 \begin{gathered}
       m=(r-\eta)_2,\qquad D=\langle p,s\rangle,\quad
       |D|=2m,\qquad z=p^{m/2},\quad U=\langle z,s\rangle,\\
       D_i=P\cap K_i=\langle p_i^2,s_i\rangle,\qquad
       z_i=p_i^{m/2},\qquad s=s_1s_2,\quad z=z_1z_2 .
 \end{gathered}                                                     \tag{4}
\]
Here \(D\) consists of the small projective linear coordinates in \(C_P(t)\), on the \(L_t\) side of the common centralizer. The letters \(p_i\) initially denote individual projective rotations only. The group \(D\) preserves both factors. Its inner part is in the diagonal. If \(ps\) interchanged the factors, \(tps\) would preserve both and be a label by row III on the opposite four-space, contrary to (2). The two coordinate images of \(D\) are the full small dihedrals by its action on the diagonal simple group in (1) of 39. This proves (4) since \(P\cap K\) is a Sylow subgroup of the direct product and each coordinate of \(P_0\) meets the projective group in exactly the indicated Sylow subgroup. We write
\[
                 V=\langle z_1,z_2\rangle,\qquad W=V\langle c\rangle .
\]
Every coordinate of \(P_0\) normalizes its projective dihedral subgroup, preserves reflection parity and fixes \(z_i\). For the field coordinates use the first paragraph of 37 §2. In particular an involution has no mixed determinant and field labels. If its field label is nonzero then \(m\ge8\) and its coordinate is \(d h_*\), \(d\) in the projective dihedral group, where
\[
                         p_i^{h_*}=p_i^{1+m/2},\qquad
                         s_i^{h_*}=s_i .                            \tag{5}
\]

By (2) transfer using the permutation of the factors gives \(P<T\), since otherwise every fixed coset at \(t\) would contribute the interchange. Put \(Q=N_T(P)>P\). We claim
\[
         Z(P)=\langle c,z\rangle,\quad z^g=z,\quad c^g=cz
               \ (g\in Q-P),\qquad [Q:P]=2 .                       \tag{6}
\]
Indeed a central element of \(P\) cannot exchange the factors. It centralizes \(D\) on both coordinates and acts identically on the two since it commutes with \(t\). By 36 §3 its coordinates are both trivial or both half-turns. Now (1) and the centrality of \(z\) give the center.

For \(g\in Q-P\), write \(y=t^g\), an interchange by (2). In \(C_X(y)\) there is the normal simple diagonal \(C_K(y)\), containing \(z\) since \(z_1^y=z_2\). Thus in (3) the element \(c\) has field type at \(y\): projective centralizers are soluble. Moreover \(C_K(y)\) maps to the simple \(\Delta\) of the fixed group, by its perfectness and order. The group \(C_P(y)=C_P(t)^g\) is Sylow in \(C_X(y)\). Indeed writing \(d_0\) for the two-part of the **pure** field image (field projections with trivial determinant), the two-part on the right of (3) is at most \(2\cdot2m\cdot d_0\) by the kernel on \(L_y\), the projective fixed group and the pure field image. Indeed in a basis fixed by the quadratic change, a centralizing semilinear element has projective part over the small field, hence square determinant over the large field, a property unchanged under semilinear conjugation. For a cyclic determinant twist the pure image has index two in the total field image. Equality holds at \(t\) by 38 §1. In the Sylow group at \(y\) so obtained, \(z\) is central and lies in the inner group \(L_y\). It is thus the inner half-turn, since a full Sylow subgroup of this inner group is present.

In these coordinates the subgroup generated by the elementary groups of rank four in \(C_P(y)\) is \(J_y\) of 33, whose derived group has sole involution this half-turn. For explicit verification, put \(c\) by Sylow conjugacy at \(y\) in the semilinear field coset. Its involution action has a fixed basis. In that basis its projective fixed group is \({\rm PGL}_2(r)\), containing a Sylow subgroup of \(L_y\); the rank-four groups generated from its fours and \(c,y\) already generate their product with that Sylow subgroup. They account for the whole subgroup generated by rank-four groups by 33 §2, on embedding in a Sylow subgroup of \(H_y\). Thus \(g\) transports the half-turn at \(t\) to this very \(z\). The rest of (6) follows because \(C_T(c)=P\).

## 3. Independent determinant changes

Take \(g\in Q-P,\ y=t^g\). Then \(s^g\in P_0\), since
\[
                   s^g=s_1^g(s_1^g)^y .
\]
Its two coordinates are interchanged up to automorphism by \(y\). We claim they are outer linear involutions. First, there is no field projection. The action of \(C_X(y)\) on the normal simple \(C_K(y)\) passes through (3), since its odd core centralizes this simple group. On identifying the simple diagonal with its first coordinate, the action of \(s^g\) is the first coordinate action. But an involution centralizing the field change \(c\) at \(y\) acts by a projectivity on the smaller line. Indeed in the fixed basis its projective semilinear matrix has projective part over the fixed field of order \(r\), and its field power on the field of order \(r^2\) is the identity or the quadratic change, both trivial on that fixed field. This proves the assertion. The choice of identification of the simple group is immaterial because the field and determinant labels factor through the abelian outer group.

If the action were inner, \(E^g=\langle y,c,z,s^g\rangle\) would be of the parity with intrinsic nonlabel \(c\) at \(y\). To check this, the action kernel in (3) is \(\langle c,y\rangle\); the four generated by the actions of \(z,s^g\) would be in the inner simple group on the smaller line. Thus \(E^g\) maps onto that four with full kernel, and is its full two-group preimage in the fixed group. In the notation of 33 §2 the intrinsic nonlabel of this space is \(c\), since \(yc\) is a label. But \(c^g=cz\). This contradiction proves the claim. In the coordinate groups of (4), the two images of \(s^g\) are therefore odd reflections, meaning elements \(p_i^j s_i\) with \(j\) odd.

The involution \(w=s_1^g\) cannot exchange the factors. Otherwise \(s^g=(w y)^2\) would act on each factor with trivial determinant label. In \(P_0\) the two determinant labels of \(w\) are unequal, since the action of \(y\) interchanges those labels. Its field labels are equal for the same reason, and must both be zero since the coordinate with outer determinant cannot also have a field change. The two involutions \(s_1^g,s_2^g\) commute, so \(w\) centralizes the odd reflection on each coordinate. Hence on one coordinate it is an odd reflection, on the other either the identity or the half-turn, by the centralizer of a reflection in a dihedral group. Change \(g\) to \(gt\) if necessary so the odd reflection for \(s_i^g\) is on axis \(i\).

Now \([s_i,s_i^g]\) generates the cyclic subgroup \(\langle p_i^2\rangle\) of order \(m/2\), since conjugation on \(K_i\) is exact and the product of opposite reflection parities is a generating rotation. Its image under \(g\) is \([s_i^g,s_i^{g^2}]\), where \(g^2\in P\) by (6). If \(g^2\) exchanged the factors, the last commutator would be trivial since the opposite coordinate of \(s_i^g\) centralizes the opposite \(D_j\). Thus \(g^2\) preserves both factors. The commutator is again a generator of \(\langle p_i^2\rangle\), since \(s_i^{g^2}\) is an inner reflection there. In particular
\[
                      z_i^g=z_i,\qquad
               B=\langle D_1D_2,(D_1D_2)^g\rangle
                          \triangleleft Q .                         \tag{7}
\]
For normality, \(D_1D_2=P\cap K\) is normal in \(P\), and \(g\) interchanges the two generating subgroups. This includes \(m=4\).

Correct each \(s_i^g\) on the opposite coordinate by multiplying by the corresponding half-turn if necessary. The resulting involutions commute with each other and with the opposite \(D_j\). On each axis the corrected reflection and \(s_i\) generate a dihedral group \(D_i^*\) of order \(2m\) mapping isomorphically to the projective dihedral subgroup: the product has square generating \(\langle p_i^2\rangle\), and has order \(m\). This gives
\[
                  B=D_1^*\times D_2^*,\qquad B\cap R=1,\qquad
                     V=\Omega_1(B') .                              \tag{8}
\]
Here \(\Omega_1\) denotes the subgroup generated by involutions. We may now use \(p_i\) for the actual rotation of \(D_i^*\) lifting that projectivity, since its even powers agree with the original ones. None of these arguments depends on the order of \(R\).

## 4. The action kernel

The kernel now satisfies
\[
       R\text{ elementary of order two or four},\qquad
       [P_0,R]=1,\qquad C_P(B)=V\times R.                            \tag{9}
\]
Indeed \(R\) centralizes \(B\), by normality in \(P\) and trivial intersection. A centralizer element cannot interchange the axes. Its projections centralize the actual full projective dihedral subgroups, leaving only the two half-turn choices by 36 §3. Thus the centralizer formula holds. This group is normal in \(Q\) by (7), so its Frattini subgroup \(\Phi(R)\) is normal in \(Q\). If nontrivial, it contains a nonidentity \(t\)-fixed element by parity. This element is \(c\) by (1), whereas \(c^g=cz\notin R\). Hence \(R\) is elementary. Since \(t\) acts on it with a fixed line, its order is at most four. Finally \(P_0=C_P(V)\) is normal in \(Q\) by (7)–(8). Its action on \(R\) fixes \(c\), so \([VR,P_0]\le\langle c\rangle\), using that it centralizes \(V\). This commutator subgroup is normal in \(Q\) and must again be trivial.

We describe the action of \(gP_0\) on the dihedral factors in (8). On \(B/V\), each axis is preserved and every \(a\in gP_0\) acts there by
\[
               p_i\longmapsto p_i^{d_i},\qquad
               s_i\longmapsto p_i^{j_i}s_i,\qquad
                          d_i,j_i\ \text{odd}.                     \tag{10}
\]
For \(g\), the reflection images follow from §3. Also \(p_i^g\) has square generating \(\langle p_i^2\rangle\), commutes with \(D_j^g\) and has order \(m\). More directly, an involution in \(B\) projecting to reflections on both axes has noncyclic subgroup of commutators with \(B\). For a generating reflection of \(D_i^*\) that commutator subgroup is cyclic with sole involution \(z_i\), fixed by \(g\). Thus each generating reflection maps to a reflection on the same axis, central on the other. Their product must be an odd rotation modulo \(V\) since its square generates \(\langle p_i^2\rangle\), also when \(m=4\). This proves (10) for \(g\); the remaining assertion follows from reflection parity preservation by \(P_0\) and its normalization of the individual projective groups.

We will use the following consequence. If an involution \(u\in P_0\) commutes with \(a\in gP_0\) in its action on \(B\), then
\[
                                  u\in VR .                        \tag{11}
\]
For \(m=4\) the field images are trivial, so \(u\in BR\). The image of its \(B\)-part under \(a\) agrees with that part modulo \(V\) by (8)–(9). No reflection is possible by (10). For \(m\ge8\) write its coordinate action as \(d h_*^\alpha\) by (5), taking \(\alpha=0\) if needed. On \(D_i^*/\langle z_i\rangle\) the action is conjugation by \(d\). The image of \(d\) under (10) must differ from \(d\) by a central element in this quotient. A reflection changes parity whereas the central rotation of the quotient has even exponent \(m/4\), so \(d\) is a rotation. Its exponent must be divisible by \(m/2\) by the involution condition and (5), since \(2+m/2\) has two-part two. In particular \(u\) centralizes the actual \(s_i\), which belongs to \(K_i\). It must therefore fix \(s_i^a\). A field involution would change the projected odd reflection there by \(z_i\), impossible. This proves (11) by (9).

## 5. The normalizer chain

We claim
\[
       Z(Q)=\langle z\rangle,\qquad Z_2(Q)=W,\qquad
       C_Q(W)=P_0,\qquad V\text{ characteristic in }Q .             \tag{12}
\]
The center lies in \(P=C_T(c)\), so (6) applies. Both the swap \(t\) and the change \(c\mapsto cz\) by \(g\) act trivially on \(W\) modulo \(z\), giving \(W\le Z_2(Q)\) and the asserted centralizer. Conversely a member central modulo \(z\) acts trivially on \(B/V\). This excludes interchange and the parity change (10), hence puts it in \(P_0\). Its commutator with any member of one dihedral factor projects only to that coordinate and therefore cannot equal \(z\). It centralizes \(B\), so belongs to \(VR\). Its commutator with \(t\) must lie in \(\langle z\rangle\), forcing its \(R\)-part to belong to \(\langle c\rangle\) by (1).

For characteristicity let \(F=\Omega_1(P_0)\). At \(m=4\) we have \(F=BR\) and \(V=F'\). At \(m\ge8\) each coordinate of \(F\) uses at most the field involution of (5), so
\[
        \langle p_1^2,p_2^2\rangle\ \le F'\ \le\
                              \langle p_1^2,p_2^2\rangle R .
\]
The first inclusion uses (8), the second follows on projecting the commutators. By (9) the extra kernel is central in \(P_0\); on the even rotations, which lie in the individual \(K_i\), conjugation is exact. Thus \([F',F]=\langle p_1^4,p_2^4\rangle\) by (5) and reflection inversion, and \(V=\Omega_1([F',F])\). This proves (12).

Now \(T_1=N_T(Q)\) preserves \(\langle z\rangle<V<W\), acting with kernel \(P_0\), since any member centralizing \(c\) belongs to \(P\). The full stabilizer of this flag has order eight. Its elements either fix or interchange the two \(z_i\), and send \(c\) to \(cv\) for \(v\in V\). The image of \(Q\) has order four. If \(T_1=Q\) then \(T=Q\). Otherwise \(T_1\) induces the full group and we have
\[
       Z(T_1)=\langle z\rangle,\qquad Z_2(T_1)=V,\qquad
                          \Omega_1(Z_3(T_1))=W .                   \tag{13}
\]
For the first equality use (12) and \(C_T(c)=P\). An element central modulo \(z\) sends \(c\) to \(c\) or \(cz\), hence belongs to \(Q\). It lies in \(Z_2(Q)=W\), where exactly \(V\) is central modulo \(z\) for the full flag group. Also \(W\le Z_3(T_1)\). For the reverse bound take an involution \(u\in Z_3(T_1)\). Its action on \(W\) is central in the full flag group since \([u,T_1]\le V\). This leaves only the actions \(1,g\), as is seen by commuting with the two independent shifts and the swap. The parity change is excluded by the action on \(B/V\). Thus \(u\in P_0\) and \([u,g]\in V\) centralizes \(B\), giving \(u\in VR\) by (11). The requirement \([u,t]\in V\) now forces \(u\in W\) by (1). This proves (13). Since \(N_T(T_1)\) then preserves the same flag with the same kernel, normalizer growth gives \(T=T_1\).

Consequently \(z\) is central in \(T\), and \(V,W\) are normal in \(T\). The two field nonlabels \(c,cz\) of 38 each have centralizer two-part \(|P|\), by (6). In particular
\[
              z\not\sim_G c,\qquad z\not\sim_G cz .                 \tag{14}
\]

## 6. A fully centralized label

Apply [31 §1](31-transfer.md) to the binary homomorphism on \(T\) used in 37 §6. On the flag action it is the interchange sign plus the sum of the two exponents in \(c\mapsto cz_1^{e_1}z_2^{e_2}\). For involutions interchanging the axes the exponents agree. Hence the only involutions in its kernel belong to \(P_0\) or \(gP_0\). By (2) there is a label
\[
             a\in gP_0,\qquad S_a=C_T(a)\in{\rm Syl}_2(H_a).
\]
For this involution,
\[
                          \Omega_1(C_{P_0}(a))=V .                  \tag{15}
\]
Indeed (11) puts each fixed involution \(u\) in \(VR\). Its commutator with \(t\) lies in \(\langle z,c\rangle\), and must be fixed by \(a\), since \(t^a\in tP_0\) by the action of \(Q/P_0\) on \(W\) and \(u\) centralizes \(P_0\) by (9). Now \(c^a=cz\), so \([u,t]\in\langle z\rangle\). This puts \(u\) in \(W\) by (1), whose fixed part under \(a\) is precisely \(V\).

We have \(a^c=az\) and \(z\in Z(T)\), so \(c\) normalizes \(S_a\). In the notation of 33 at \(a\), write \(J_a,A_a\) for the subgroup generated by the rank-four elementary groups and its center. The involution \(z\) is the inner half-turn at \(a\). Indeed it lies in \(Z(S_a)\le A_a\), by the centralizer of the inner dihedral group as in 32 §3. It is a nonlabel by (2). The three nonlabels in \(A_a\) are the inner half-turn and the two field nonlabels transported from \(c,cz\), both excluded by (14).

The normal four \(V\le S_a\) belongs to \(J_a\), since an involution outside \(J_a\) would be a diagonal reflection with at least \(m\) conjugates by the rotations in \(S_a\), impossible in a four. It contains \(z\) and has no labels by (2). If \(V\not\le A_a\), put \(E'=A_a V\). This is an elementary group of rank four normalized by \(c\), with \([E',c]\le\langle z\rangle\), since \(A_a\) is characteristic in \(S_a\), \([T,c]\le V\) and \([V,c]=1\).

If \(V\le A_a\), we use one further consequence of the **simple** pair at the starting space \(E\). Its normalizer preserves the original inner four \(U\). In fact \(M_t\) preserves it by 33 (2), the kernel action \(t\mapsto tc\) fixes it by 38 §1, and the individual involutions in \(K_1\) projecting to the first coordinate of \(u\in U^\#\) send \(t\) to \(tu\), centralizing \(U,c\). These actions lift from \(X\) over the odd core; together they are transitive on the labels, proving the assertion for the whole normalizer. Transport this space to \(a\), adjusting by \(H_a\) to take the original Sylow subgroup at \(t\) to \(S_a\). We get \(E'=A_a U'\), where \(U'\) is the transported inner four and \(U'\cap A_a=\langle z\rangle\). Now \(A_a=V\langle a\rangle\), and \([T,c]\le V\) shows that \(c\) normalizes \(E'\). It must preserve \(U'\), so \([U',c]\le U'\cap V=\langle z\rangle\). Together with \(a^c=az\) and \([V,c]=1\), this gives the same bound \([E',c]\le\langle z\rangle\).

In either case \(C_{E'}(c)\) has order at least eight. It belongs to \(P=C_T(c)\), centralizes \(V\) and so belongs to \(P_0\). It centralizes \(a\), contradicting (15).

The proof has used two steps of the normalizer chain, three upper central groups and the finite flag group on a three-space. The conclusion of the transfer count preserves the Sylow order at the chosen label; no assertion of full centralization for arbitrary labels in a coset was needed. The new kernel bound (9) and the coordinate tests (5), (11) take place inside the given finite table or its homomorphic images. In particular the computation does not require listing the possible extensions of the simple pair.



