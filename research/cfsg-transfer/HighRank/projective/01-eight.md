# A local elementary abelian eight

## 1. A Sylow argument without a centrality assumption

Let \(G\) be a finite perfect group, \(t\) an involution and \(E\) a Sylow two-subgroup of \(H=C_G(t)\). Suppose \(E\) is elementary abelian of order eight and some member of \(N_H(E)\) acts on \(E\) with order three. Then
\[
                         E\in {\rm Syl}_2(G).                     \tag{1}
\]
In particular \(t\) cannot have a square root in \(G\), because a root belongs to \(H\). A comparison for the method is the first proposition of [V. D. Mazurov, *On centralizers of involutions in simple groups*, §1](https://www.mathnet.ru/eng/sm3474). Here the dimension-three case allows a short normalizer argument using only the group results of Part I. We do not require the later parts of that paper.

Put \(S_0=\langle t\rangle,\ S_1=E\), and take successively \(S_{i+1}\) Sylow at two in \(N_G(S_i)\). Each contains the preceding one, and the inclusions are strict until reaching a Sylow subgroup of \(G\), by the normalizer condition. Write \(\Phi_i=\Phi(S_i)\). We claim at each step \(i\ge1\) that
\[
 \begin{gathered}
 S_i/\Phi_i\cong C_2^3,\quad S_{i-1}=\Phi_i\langle t\rangle,\\
 N_G(S_i)\cap H\text{ induces a transformation of order three on }S_i/\Phi_i .
 \end{gathered}                                                     \tag{2}
\]
The initial case holds. For each step where (2) holds,
\[
                      t^{S_i}=t\Phi_i.                             \tag{3}
\]
Indeed the class lies in this coset and has size \(|S_i|/8\), since \(E\le S_i\) is already Sylow in \(H\).

Suppose \(S_i\) is still proper in a Sylow group. Let \(A\) be the image of \(N_G(S_i)\) on \(S_i/\Phi_i\), writing \(t_0\) for the image of \(t\). The stabilizer of \(t_0\) has preimage
\[
                N_G(S_i)\cap N_G(S_{i-1})
\]
by (2). It has Sylow subgroup \(S_i\), so both this stabilizer and the kernel after dividing out \(S_i\) have odd order. The stabilizer contains an element of order three and divides the order 24 of the vector stabilizer in \({\rm GL}_3(2)\). It has order three. Since \(S_{i+1}>S_i\), the image \(A\) has even order.

The cyclic stabilizer of order three has orbits \(\{t_0\},D^\#,t_0+D^\#\) on the seven nonzero vectors, where \(D\) is its invariant complementary plane. The \(A\)-orbit of \(t_0\) has even size, hence size four. It cannot be \(\{t_0\}\cup D^\#\), since then the invariant remaining triple would sum to \(t_0\). Thus \(A\) preserves the plane \(D\) and is transitive on its complementary coset. Its order is 12. The kernel of its action on \(D\) is a subgroup of the four translations \(t_0\mapsto t_0+u,\ u\in D\), with \(D\) fixed pointwise. It is nonidentity by the order of \({\rm GL}_2(2)\) and is invariant under the order-three stabilizer, hence is the full four. This four is the image of \(S_{i+1}/S_i\), isomorphically, and normal in \(A\).

Let \(V_i\) be the inverse image of \(D\) in \(S_i\). All of \(t V_i\) consists of conjugates of \(t\) by (3) and the action of \(A\). The map induced on \(S_{i+1}/S_i\) by a suitable element of \(N_G(S_{i+1})\cap H\) has order three. Indeed lift the element of order three of \(A\) fixing \(t_0\) by an element of \(N_G(S_i)\cap H\). It normalizes the preimage of the translation four. Its conjugate of \(S_{i+1}\) is a Sylow two-subgroup of this preimage, hence is conjugate back by the kernel of the action on \(S_i/\Phi_i\), since the preimage is the product of that kernel with \(S_{i+1}\). The resulting normalizer element fixes \(t_0\), and can be adjusted by \(S_i\) to fix \(t\) by (3). These corrections do not alter the action on the translation four.

We have \(V_i\triangleleft S_{i+1}\). The quotient \(S_{i+1}/V_i\) has order eight, central involution \(tV_i\), and quotient the translation four. If a member squared to \(tV_i\), an element of \(t V_i\) would have a square root in \(G\), impossible. Hence this group is elementary abelian. In particular \(\Phi_{i+1}\le V_i\). Conversely \(\Phi_{i+1}\) contains \(\Phi_i\) and the commutators of \(S_{i+1}\) with \(t\), which cover \(V_i/\Phi_i\) by the translations. Thus \(\Phi_{i+1}=V_i\). This proves (2) at the next step, as well as \(|S_{i+1}:S_i|=4\).

Suppose now the final Sylow group is \(S=S_j\) with \(j\ge2\), and put \(\Phi=\Phi_j\). Lift the invariant complementary plane of (2) to \(V\) in \(S\). By transfer some conjugate \(b\) of \(t\) lies in \(V\). Otherwise in transfer of \(S\to S/V\) to \(G\), the odd number of fixed cosets at \(t\) give nontrivial value and the two-cycles give zero. This contradicts perfectness.

The coset \(t\Phi\) consists of involutions, so \(t\) inverts \(\Phi\), which is therefore abelian. If \(b\in\Phi\) then \(C_S(b)\) contains \(S_{j-1}=\Phi\langle t\rangle\). At \(j\ge3\) this already exceeds eight. At \(j=2\), \(\Phi=V_1\) is central in \(S_2\) by the translation action, again impossible. Hence \(b\notin\Phi\). The class \(b^S\) fills \(b\Phi\) by the same size argument as (3), using \(|C_S(b)|\le8\). Thus every element of \(V-\Phi\) is an involution by the order-three automorphism. Each inverts \(\Phi\), as does the product of two whose images modulo \(\Phi\) are distinct. This forces \(\Phi\) to have exponent two. Now \(V\) itself is elementary abelian of order at least 16, and centralizes \(b\), the final contradiction. This proves (1).

## 2. The local projective subgroup

Now \(G\) is finite nonabelian simple. We use the following exact local assumptions for this and the next two sections. In \(H=C_G(t)\) there is an actual normal subgroup
\[
                 L\cong{\rm PSL}_2(q),\qquad
                q=p^f\equiv 3,5\bmod8,\quad q\ge5.
\]
The Sylow two-subgroup of \(C_H(L)\) is \(\langle t\rangle\), and the image of \(H\) in \({\rm Out}(L)\) has odd order \(g\). These assumptions apply, in particular, to a standard component as in [Four, §1](../standard/Four.md) with centralizer of two-part two and odd outer image, since then \(H\) normalizes the component by the uniqueness of the attachment of \(t\). An arbitrary odd kernel in the preimage of a projective group would not by itself give the actual subgroup assumed here.

Let \(K=O_{2'}(H)\). The central Sylow subgroup of \(C_H(L)\) has a characteristic odd complement. It equals \(K\), since normality and trivial intersection imply \([K,L]=1\). Thus \(C_H(L)=\langle t\rangle\times K\). By [III, r08:automorphisms](../../RankTwo/08-four-recognition.tex) the outer group is the product of the determinant class and the field group. Therefore \(g\mid f\), and \(f\) is odd. A Sylow two-subgroup of \(H\) is
\[
                          P=\langle t\rangle\times V
\]
for \(V\) Sylow in \(L\) of order four. Here \(C_L(V)=V\) by the projective torus calculation in III. Consequently \(N_L(V)/V\) has order three, since it is odd in \({\rm GL}_2(2)\) and cannot be trivial by the normal complement theorem. Thus (1) applies.

The group \(N_G(P)/C_G(P)\) is odd in \({\rm GL}_3(2)\). Its stabilizer of \(t\) has order three as in §1. Its orbit on \(t\) has odd size, thus one or seven by the orbit list there. Fusion in the abelian \(P\) is controlled by \(N_G(P)\). Indeed after a conjugation into \(P\), adjust the two Sylow subgroups in the centralizer of the target. The singleton case would make \(t\) isolated, contrary to [III, r01:isolated](../../RankTwo/01-isolation.tex). Thus
\[
   |N_G(P):C_G(P)|=21,\quad
      \text{all involutions of }G\text{ are conjugate}.            \tag{4}
\]
Transport \(H,L,K\) to \(H_i,L_i,K_i\) at each involution \(i\). This is unambiguous since \(L\) is normal in \(H\).

## 3. The odd kernels vanish

For every \(i\in P^\#\), \(P=\langle i\rangle\times V_i\) with \(V_i=P\cap L_i\) of order four. This holds by Sylow conjugacy inside \(H_i\), where \(i,L_i\) are invariant. In particular \(K_i\) centralizes \(P\).

Take a four \(F\le P\), write \(D=C_G(F)\), and set \(\epsilon=1\) for \(q\equiv5\bmod8\), \(\epsilon=-1\) for \(q\equiv3\bmod8\). For each \(i\in F^\#\) write \(F=\langle i,u_i\rangle\) with \(u_i\in V_i^\#\). By the linear torus calculation
\[
 C_{L_i}(u_i)=T_i\rtimes V_i,\qquad
              T_i\text{ cyclic of odd order }d=(q-\epsilon)/4.
\]
Here the inner projective torus has order \(2d\) and the additional reflection gives the full centralizer. The subgroup \(T_i\) is characteristic in this centralizer. The group \(D\) normalizes the centralizer and induces trivial action on its quotient by \(T_i\). For this last statement the quotient is a four, one of its nonidentity elements is fixed, and the two-part of \(D\) is accounted for by the abelian \(P\) acting trivially there. Thus
\[
                         T_i=[P,D]\quad(i\in F^\#).                \tag{5}
\]
In fact \([P,D]=[V_i,D]\le T_i\) since \(D\) centralizes \(i\), and \([V_i,T_i]=T_i\) by inversion.

For distinct \(i,j\in F^\#\), \(K_i\) centralizes the same \(T_j\). Its image on \(L_j\) has trivial field part. Otherwise take a power with field action \(p^{f/r}\) for a prime \(r\mid f\), \(r\ge3\). On the preserving torus an element with this field part acts with exponent \(\pm p^{f/r}\) if it centralizes \(T_j\), by comparing the two eigenvalues of a generator up to inversion. This is impossible since
\[
                         d>p^{f/r}+1
\]
by \(q\ge (p^{f/r})^3,\ p^{f/r}\ge3\). When \(f=1\), in particular at five where \(T_j=1\), the field part is trivial from the start. The remaining image is odd inside \(C_{L_j}(V_j)=V_j\) since \(K_i\) centralizes \(P\). It is trivial. Thus \(K_i\le C_{H_j}(L_j)\), and \(K_i\le K_j\). Interchanging the endpoints gives equality.

Any commuting pair extends to a Sylow group. The commuting graph on involutions is connected by Part II, e12:graph and e12:strong, since a component stabilizer would be strongly embedded and contain a nonsoluble \(H_i\). Hence all \(K_i\) coincide and are trivial by simplicity.

## 4. A necessary divisibility for the field group

Conjugation identifies
\[
 H_i=\langle i\rangle\times(L_i\rtimes\Gamma_i),
      \qquad \Gamma_i\cong C_g .
\]
Indeed the image on \(L_i\) contains all inner automorphisms and exactly the prescribed odd field group over them. A preimage of a pure field generator can be adjusted by \(i\) to have order \(g\), since the kernel is the central group \(\langle i\rangle\). The action on \(L_i\) gives a field homomorphism \(\lambda_i:H_i\to C_g\), identified at every letter by transport.

Write \(C_G(P)=P\times R\) with \(R\) the normal odd complement, available by the central Sylow subgroup. The restriction of \(\lambda_i\) to \(R\) is an isomorphism. Indeed the normalizer of \(P\) in \(H_i\) covers the field group by Sylow conjugacy in \(L_i\), and its whole action on \(P\) is already realized by \(N_{L_i}(V_i)\), of image order three. The kernel inside \(C_G(P)\) is exactly \(P\) since \(C_{L_i}(V_i)=V_i\).

Moreover \(R\) is central in \(N_G(P)\). The subgroup \(N_{L_i}(V_i)\) centralizes \(R\), since their commutators lie in \(L_i\cap R=1\). The image of order 21 in (4) is generated by the conjugates of such a subgroup of order three. Indeed its subgroup of order seven is normal, and an element of order seven acts regularly on \(P^\#\). Its centralizer on the seven points is cyclic of order seven, so the subgroup of order three acts nontrivially. This proves the assertion about \(R\). In particular transport by \(N_G(P)\) makes all \(\lambda_i|_R\) equal.

For \(i,j\in P^\#\) distinct and \(F=\langle i,j\rangle\), the group \(D\) in §3 equals \(T_i P R\). The contained product has order \(8dg\), the upper bound obtained from the kernel \(\langle i\rangle\), the inner group \(C_{L_i}(u_i)\) of order \(4d\), and the field group. By (5) the two field maps agree on this product. They also agree on the intersection of any two involution centralizers. For a pair with product of odd order a conjugator in their dihedral group centralizes that intersection. For product of even order insert the involution power of the product and use the commuting comparisons.

Now transfer of \(\lambda_t\) to \(G\) restricts on \(H\) to \(\lambda_t^{[G:H]}\), since each coset cycle contributes the value on the corresponding power by this agreement on intersections. Perfectness gives
\[
                                g\mid [G:H].                      \tag{6}
\]
The index is the number of involutions by (4). The argument does not remove an odd field part dividing that index.

## 5. Bounds

Each normalizer step above is performed on a larger subgroup of the original table. At most \(|G|\) steps are possible. Frattini groups, conjugacy tests, transfer and the linear actions in dimension three use the table searches of Parts I–III. The field order \(q\) is bounded by \(|L|\), and the dihedral and semilinear formulas can be tested in the corresponding bounded fields and matrices. No invocation of a classification of simple groups with abelian Sylow subgroups is made in this proof.
