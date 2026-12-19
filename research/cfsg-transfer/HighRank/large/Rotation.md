# The rotation and the layer at 1,701 points

Assume the second alternative of [Six](Six.md), with \(\mathcal L\) the 567 planes partitioning the class points into triples, \(L=L_v\in\mathcal L\), and \(\Gamma\) acting on the binary twelve-space \(V\).

**Theorem.** The group \(\Gamma\) has a normal subgroup \(A\) of order three acting freely on \(V-\{0\}\). Its nonzero orbits on class vectors are the triples. It is the entire odd core of \(\Gamma\), and \(E(\Gamma)\) is quasisimple. In particular the fourth source alternative holds in the exceptional case of Six, with the last of its three local descriptions. The proof identifies \(A\) intrinsically from the three point groups at any one of the planes. Its centralizer has index two.

## 1. Three point groups on one plane

Write \(T=\Gamma_{(L)}\) for the pointwise stabilizer of \(L\) and \(\Gamma_L\) for its setwise stabilizer. The subgroup \(B_v\) of [Full](Full.md) is precisely \(D_v\cap T\), since the members of its complementary coset add \(v\) to each other point of \(L\). By [Six (4)](Six.md) the quotient \(T/B_v\) is the group \(H=A_6\) or \(S_6\), acting faithfully on \(B_v\). Indeed \(D_v\) is the kernel on \(B_v\) in \(\Gamma_v\), and represents both possible actions on \(L\) of a member of \(\Gamma_v\). Neither \(A_6\) nor \(S_6\) has a nontrivial normal 2-subgroup. In the natural doubly transitive action its orbits would be singleton sets or the full six-element set, the latter impossible for a 2-group.

Hence \(B_v=O_2(T)\) is the same group \(B\) for all three \(v\in L^\#\). The joint action of \(\Gamma_L\) on \(L\) and \(B\) has kernel \(B\). Each of the groups \(D_v\) acts trivially on \(B\), and together they induce all three transpositions on \(L^\#\). Consequently
\[
        \Gamma_L/B=\mathrm{GL}(L)\times H,\qquad
        C_{\Gamma_L}(B)/B=\mathrm{GL}(L).
\]
The inverse image of the order-three subgroup in \(C_{\Gamma_L}(B)\) is abelian, being cyclic modulo the central subgroup \(B\). It has a unique order-three subgroup \(A_L\). This subgroup is normal in \(\Gamma_L\), acts as the rotations of \(L^\#\), and is centralized by \(T\) since its action on \(L\) is faithful. It is inverted by any element inducing a transposition on \(L^\#\).

## 2. The action on the other eight dimensions

In \(U=L^\perp/L\) put \(U_v=X_v/L\) for \(v\in L^\#\). All three \(U_v\) have dimension four. There is a canonical isomorphism \(U_v\to B^*\), sending \(u\) represented by \(x\) to the functional \(\lambda\) defined by
\[
                         (b-1)x=\lambda(b)v\qquad(b\in B).
\]
This is an isomorphism by the full addition action on \(X_v\) and the definition of \(B\). It is equivariant also under transport to another \(v\), because the vector multiplying \(\lambda\) is transported too. The action of \(H\) on \(B^*\) is irreducible, being transitive on its nonzero members by the symplectic identification of Six §3.

For distinct \(v,p\in L^\#\) the intersection \(U_v\cap U_p\) is zero. Otherwise by irreducibility \(X_v=X_p\). There would be a class vector \(z\) in both outside \(L\), since each has 33 class points. By mutuality \(v,p\in X_z\), so a member of \(D_z\) can add \(z\) to \(v\) while fixing \(p\). It must preserve \(L=L_p\), a contradiction.

The centralizer of \(H\) in \(\mathrm{GL}(B^*)\) is trivial. Indeed take a singular nonzero vector for \(Q_0\) under the symplectic identification. Its stabilizer in the five-letter alternating subgroup fixes no other nonzero vector. On the other four singular points it is transitive, and no unordered pair of the five points is fixed by it, accounting also for all ten norm-one vectors by Shared §2. Now use transitivity of \(H\) on all nonzero vectors.

It follows that under the displayed identifications the third \(U_{v+p}\) is the diagonal in \(U_v\oplus U_p\). Its two projections are invertible \(H\)-maps and so both are the identity on the identified copies of \(B^*\). Thus
\[
                 U=L\otimes B^*,\qquad U_v=v\otimes B^*                 \tag{1}
\]
with the product action of \(\Gamma_L/B\). A generator \(a_L\) of \(A_L\) acts freely off zero on \(L\), on (1), and on \(V/L^\perp\) by duality. Hence \(a_L\) has no nonzero fixed vector on \(V\).

## 3. Comparing the rotations of two planes

Call two planes opposite if their pairing has full rank. The other pairs are perpendicular by Six §5. For any opposite plane \(M\) and \(v\in L^\#\), let \(p_v(M)\) be the unique nonzero member of \(M\) perpendicular to \(v\). It determines the parameter
\[
         \alpha_v(M)=(p_v(M),-)|_{E_v}\in D_v-B,\qquad
                              E_v=X_v/\langle v\rangle .
\]
The parameter lies outside \(B\) since \(p_v(M)\) does not annihilate \(L\). Conversely every class vector in \(v^\perp\) whose parameter is outside \(B\) is obtained exactly once in this way. By [Six §4](Six.md) there are \(6\cdot16+10\cdot32=416\) opposite planes. The action of \(B\) on these planes is free. A member stabilizing one fixes it pointwise by the nondegenerate pairing with \(L\); it would thus fix a vector dual to \(v\), impossible for a nonidentity member of \(D_v\) by [Tensor §2](Tensor.md).

Each of the three labels \(\alpha_v\) is constant on each of the 26 orbits of \(B\), since \(B\) acts trivially on \(E_v\). Among these orbits each of the six minus labels occurs once and each of the ten plus labels twice at any specified coordinate \(v\), using the sign of the refinement in Six §3. Transport the three label sets to one by the unique powers of \(a_L\) carrying their respective points to a chosen point on \(L\). This makes the action of \(T/B=H\) the same in all three coordinates, since \(T\) centralizes \(A_L\).

For any fixed label, its stabilizer in \(H\) has no orbit of length one or two on the **other** labels. For a minus label this follows from the five-letter alternating action on the remaining five and on their ten unordered pairs. For a plus label, use coordinates on its four-space as two-by-two matrices with determinant norm. The subgroup \(C_3\times C_3\) acting by left and right multiplication preserves this form and lies in \(A_6\) by odd order. Its action is transitive on the nine nonzero singular matrices and has orbits of length three on the six invertible matrices. Indeed the first matrices are products of a nonzero column and a nonzero row, and in the second case the order-three subgroup of \(\mathrm{GL}_2(2)\) is normal. These two sets of matrices account respectively for the other plus labels and for the minus labels, by taking differences from the fixed plus form.

Consequently all three transported labels of any \(B\)-orbit agree. Fix the first label and vary the orbit under its stabilizer. There are at most two such orbits with that label, so each other coordinate can only take that same label. Now \(a_L\) cycles the three coordinates and hence preserves the label attached to every orbit. It fixes each orbit setwise since at most two have that label. On one such regular \(B\)-orbit it centralizes \(B\); a permutation centralizing a regular elementary abelian 2-group is a translation, as is seen from the image of one point. Its order divides three, so it is trivial. We have proved
\[
                   A_L\text{ preserves every plane opposite }L .        \tag{2}
\]

For opposite \(L,M\), the group \(A_M\) therefore normalizes \(A_L\) and centralizes it by order. Its generator induces a rotation on \(L\) by the nondegenerate pairing. Choose it to induce the same rotation as \(a_L\). On (1) it acts as that rotation tensored with a member \(h\) of \(H\) of order dividing three. If \(h\ne1\), this action has a nonzero fixed vector. Indeed the rotation on the first factor has both primitive cube roots as eigenvalues over \(\mathbf F_4\), and \(h\) has one of these on the second, giving an eigenvalue one on the tensor. The rank of a binary matrix is unchanged by the scalar extension. This contradicts §2 applied at \(M\). Hence \(h=1\). The chosen generators now agree modulo \(B\), and commute, so their quotient of odd order is trivial.

The graph on the 567 planes with 416 opposite neighbors at each vertex is connected, since any two neighbor sets intersect. Thus all \(A_L\) coincide in one \(A\), normal in \(\Gamma\). The centralizer \(C=C_\Gamma(A)\) has index two by §1. It is transitive on planes since every point stabilizer \(\Gamma_L\) contains an inverting element and \(\Gamma\) is transitive. Moreover \(C_L=A\times T\) because an element centralizes the rotation exactly when it induces a rotation or the identity on \(L\).

## 4. The odd core and the simple normal subgroup

Put \(F=C/A\), identifying \(T\) with its isomorphic image in \(F\). Then \([F:T]=567=3^4\cdot7\) and
\[
                   C_T(B)=B,\qquad T/B=H .
\]
Every even-order normal subgroup \(N\) of \(F\) contains \(B\). Indeed \(T\) contains a Sylow 2-subgroup of \(F\), so \(T\cap N\ne1\). If \(B\cap N=1\), then \([T\cap N,B]=1\), forcing \(T\cap N\le B\) and giving a contradiction. The intersection \(B\cap N\) is \(T\)-invariant, so irreducibility gives \(B\le N\).

Suppose a minimal nontrivial normal subgroup \(N\) of \(F\) has odd order. It is elementary abelian by [I, Theorem 11.1](../../OddOrder/11-conclusion.tex) and minimality. Again \([N\cap T,B]\le N\cap B=1\), so \(N\cap T=1\). Since \(NT\) is a subgroup, \(|N|\mid 567\) and its dimension at its own prime is at most four. The action of \(B\) on \(N\) must be trivial. Otherwise simultaneous diagonalization for commuting involutions in odd characteristic yields a nonzero space for some nontrivial linear character of \(B\), hence for all fifteen by the action of \(T\). This exceeds the dimension bound.

To finish this step we need \(N_F(B)=T\). In \(\Gamma\), the fixed space of \(B\) is exactly \(L\). For a fixed vector its pairing with \(v\in L^\#\) is zero by freeness of \(D_v\) on duals, hence it lies in \(v^\perp\). Its parameter \(\alpha\) at \(v\) satisfies \(\tau_v(\alpha,B,D_v)=0\). Since \(\tau_v=\ell\wedge\beta_0\), first testing two arguments in \(B\) gives \(\ell(\alpha)=0\), then testing one in \(B\) and \(t\) gives \(\alpha=0\). The fixed vector is in \(X_v\), hence in \(L\) by definition. Thus \(N_C(B)=C_L\). In the quotient, a lift of a normalizer of \(B\) normalizes \(AB=A\times B\) and therefore its unique Sylow 2-subgroup \(B\). This proves \(N_F(B)=T\). It follows that \(N\le T\), impossible. Thus \(F\) has trivial odd core, and the odd core of \(\Gamma\) is exactly \(A\), since every odd-order normal subgroup is contained in \(C\).

Take a minimal nontrivial normal subgroup \(N\) of \(F\). It contains \(B\), and cannot be abelian. Otherwise \(N\le C_F(B)=B\), contradicting \(N_F(B)=T<F\). It is a direct product of isomorphic nonabelian simple groups. To recall the finite argument, take a minimal nontrivial normal subgroup of \(N\) and its conjugates under \(F\). Distinct ones commute and they generate \(N\) by minimality. None is abelian, since otherwise \(N\) is abelian, and each has trivial center by minimality inside \(N\). Their product is direct and each is simple since each of its own normal subgroups is now normal in \(N\).

There are at most four factors. Each has order divisible by four by [II, rank-one exclusion](../../Embedding/01-reduction.tex), whereas \(|F|_2=|T|_2\le 2^8\). The subgroup of \(T\) above \(A_6\le H\) preserves each factor. Indeed \(B\) acts trivially on the factors since a nontrivial action would be faithful by irreducibility and the symmetric group on four letters has 2-part only eight. The remaining action factors through \(H\), and \(A_6\) is perfect, with no nontrivial image in the solvable \(S_4\). Perfection follows already by expressing a three-cycle as a commutator of double transpositions with a common disjoint transposition.

For each factor \(D\), a Sylow 2-subgroup of \(F\) inside \(T\) meets \(D\) in a Sylow 2-subgroup of \(D\), by applying the normal-subgroup assertion first at \(N\) then at \(D\). Thus \(D\cap T\ne1\). Since \(B\le N\), we have \([B,D\cap T]\le B\cap D\). If \(B\cap D=1\), this gives \(D\cap T\le C_T(B)=B\), a contradiction. Therefore \(B\cap D\ne1\), and it is invariant under the subgroup above \(A_6\). This subgroup acts irreducibly on \(B\) already, by Six §3. Every factor contains \(B\), so there can only be one. We have proved that \(N\) is simple. It is unique since any other minimal normal subgroup would contain \(B\) and intersect it. In particular \(C_F(N)=1\).

## 5. The layer and the source conclusion

The simple \(N\) is characteristic in \(F\). Its inverse image \(D\) in \(C\) is a central extension by \(A\) and is normal in \(\Gamma\). Since \(N\) is perfect, \(D=D'A\), so \(D'\) is perfect. Its center is its intersection with \(A\), because \(N\) is centerless, and \(D'\) is quasisimple.

Every quasisimple subnormal subgroup \(K\) of \(\Gamma\) lies in \(C\) by perfection. Its image \(\bar K\) is nontrivial and subnormal in \(F\). Any nontrivial subnormal subgroup of \(F\) contains \(N\). Indeed descend along a subnormal chain. If the preceding group contains \(N\), the next subgroup either contains \(N\) or intersects it trivially by simplicity, and in the latter case commutes with \(N\), impossible. Thus \(\bar K\) contains \(N\), and equals \(N\) since any proper normal subgroup of a quasisimple group is central. For this last fact a normal subgroup surjecting modulo the center must be the whole group by perfection. Therefore \(KA=D\), and \(K=K'=D'\). This proves \(E(\Gamma)=D'\).

Finally take the original \(t\) of Full and let \(R\) be the inverse image in \(C_\Gamma(t)\) of \(\Omega(W,Q)\) on \(W\). By Full (1) it is normal there with kernel \(\langle t\rangle\). The even orthogonal group has trivial 2-core since it acts irreducibly in this dimension. Its two orbits on nonzero vectors are the singular and norm-one sets by Shared §2, and each spans by Full §§1–2. Any normal 2-subgroup would have an invariant nonzero fixed space, hence fix everything. Thus \(O_2(R)=\langle t\rangle\), with trivial Frattini subgroup, and \(R/O_2(R)\simeq\Omega_6^-(2)\). This supplies precisely the last local description in the [pinned fourth alternative](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LargeExtraspecial/BridgeConclusion.lean#L97-L112).

## 6. Checks and remaining work

The action in §3 on six labels and ten labels uses the sign of the translated quadratic refinement. The action on a fixed plus form requires care. On the six minus labels a single transposition from one matrix factor is odd, so the entire plus stabilizer cannot be assumed present when \(H=A_6\). The order-nine subgroup suffices. Equality of labels alone need not force equality of planes. The bound of two orbits per label and the regular action of \(B\) are separate steps. In §4 the odd normal subgroup bound uses \(NT\) and the odd index. Merely comparing its order to the permutation degree would be weaker.

The main input is [Six](Six.md), SHA-256 **D46CBDB5A8B4160083410F40B65D4DCC8A5EAEDAB864D0B0B8F41EECFF80F97D**. The result gives the structural output in [the pinned width-six dispatch](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LargeExtraspecial/S14Early.lean#L120-L142). It does not yet prove an ambient isomorphism. Neither group order nor a quasisimple layer alone identifies a particular finite simple group.
