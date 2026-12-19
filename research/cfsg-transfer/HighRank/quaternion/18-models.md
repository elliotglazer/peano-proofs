# Three actual centralizers with interchanged factors

Here are finite-group tests of the scope of [17-pair](17-pair.md). In particular one cannot infer the symplectic centralizer from the interchanged factors and the maximal quaternion order conditions. The linear and unitary examples have a nontrivial extra determinant quotient, even when their odd torus is trivial. They have a different fusion of involutions.

## 1. The linear and unitary examples

Let \(q\ge5\) be odd and take one of the following choices. Write \(L_d\) for the determinant-one group before quotienting by scalars, \(\widetilde L_d\) for the corresponding full group and \(F\) for the field of entries.

| Congruence | \(F\) | \(\widetilde L_d\) | Cyclic group \(T\) of possible determinants | \(a=\lvert T\rvert\) |
|---|---|---|---|---|
| \(q\equiv5\bmod8\) | \(\mathbb F_q\) | \({\rm GL}_d(q)\) | \(F^\times\) | \(q-1\) |
| \(q\equiv3\bmod8\) | \(\mathbb F_{q^2}\) | full unitary group for the identity Hermitian form | norm-one elements of \(F^\times\) | \(q+1\) |

Thus \(a_2=4\). Consider
\[
 G=L_4/Z_4,\qquad
 Z_4=\{c I_4:c\in T,\ c^4=1\},\qquad
 z=\overline{\operatorname{diag}(-I_2,I_2)},\quad
 x=\overline{\begin{pmatrix}0&I_2\\ I_2&0\end{pmatrix}} .
\]
Bars here denote passage to the projective group. Scalar matrices are the whole center by the elementary groups acting in the coordinate planes. For the unitary plane one may choose an isotropic basis with Gram matrix \(\alpha\left(\begin{smallmatrix}0&1\\-1&0\end{smallmatrix}\right)\), where \(\alpha\ne0\) and \(\alpha^q=-\alpha\). Such a basis exists by the field norm and subtraction of half the norm of a partner. In that basis the determinant-one unitary matrices are exactly the matrices in \({\rm SL}_2(q)\), by comparing the alternating and Hermitian identities. Thus in either row \(L_2\cong{\rm SL}_2(q)\).

Every involution is conjugate to \(z\). For a lift \(Y\) write \(Y^2=cI\) with \(c^4=1\). If \(c\) is a nonsquare in \(T\), it has order four. In the linear case the irreducible quadratic \(t^2-c\) gives \(\det Y=c^2=-1\), impossible. In the unitary case \(c\) has a square root \(b\) in \(F^\times\) because the index of \(T\) there is even. It has \(b^{q+1}=-1\). Hence both \(b,-b\) eigenspaces are totally isotropic and have dimension two, again giving \(\det Y=c^2=-1\). For \(c\) square in \(T\) we have \(c=\pm1\), and multiplication by a member of \(Z_4\) gives a lift squaring to \(I\). Its two signs have multiplicity two by determinant one and nonscalarity. The eigenspaces in the unitary case are nondegenerate orthogonal planes, equivalent by orthogonalization and surjectivity of the norm. A conjugating matrix in the full group can be adjusted to determinant one by a diagonal entry of a centralizing matrix. This proves the assertion.

## 2. The scalar and determinant quotients

Write \(H=C_G(z)\), \(A,B\) for the two plane groups \(L_2\) in the diagonal blocks and \(D=AB\). Each embeds, and \(A\cap B=\langle z\rangle\) by inspection of the scalars. The lift of a matrix centralizing \(z\) has to preserve or interchange the two eigenspaces, since the scalar multiple of the sign matrix must again have eigenvalues \(\pm1\). Therefore
\[
 H=H^+\rtimes\langle x\rangle,\qquad
 H^+=\{(P,Q)\in\widetilde L_2^2:\det P\det Q=1\}/Z_4 ,
 \qquad H^+/D\cong T/\{\pm1\}.
\]
The determinant on the first block is onto \(T\) before the scalar quotient, and the first determinant of \(cI_4\) is \(c^2\), which accounts for the denominator. The involution \(x\) interchanges \(A,B\).

Centralizing \(D\) requires scalar action on each plane. Indeed the corrections in the scalar kernel from commuting projectively would be homomorphisms on perfect plane groups, hence trivial. It follows that
\[
 C=C_G(D)=\{(bI_2,cI_2):b,c\in T,\ bc=\pm1\}/Z_4
          \ \cong\ T^2
\]
where \(T^2=\{t^2:t\in T\}\) denotes the **subgroup of squares**. The isomorphism sends the two scalars to \(b/c\). Its kernel before quotienting is \(Z_4\), and \(-1\in T^2\). In particular \(C\) is cyclic of order \(a/2\), \(C\cap D=\langle z\rangle\), and \(H^+/DC\) has order two. The latter quotient acts by simultaneous nonsquare determinant on the two plane groups. For the unitary plane, a matrix inducing an inner automorphism would differ from a determinant-one matrix by a unitary scalar, so the same square criterion applies. Moreover \(C_G(A)=B C\). In fact a centralizer element must preserve the two planes and be scalar \(b\) on the first, and on the second its determinant is then \(b^{-2}\).

Since \(a_2=4\), the only involution of \(B C=B\times C_{\rm odd}\) is \(z\). Consequently \(A\) is universal in the sense used in 17-pair. The odd core \(O(H)\) is precisely \(C_{\rm odd}\), cyclic of order \(a/4\). A normal odd subgroup commutes with \(D\) by trivial intersection and normality, and conversely this cyclic subgroup is normal in \(H\). The only components of \(H\) are \(A,B\), since the quotient by \(D\) is soluble and a component of a central product of two quasisimple groups is one of them. For the latter observation intersect its subnormal chain with \(D\), or use the commuting-component lemma and the soluble center. In \(H/O(H)\) their images are still copies of \(L_2\) and they are still the only components. Their canonical lifts are the two original groups. As all involutions are conjugate, the selected maximal orders in both the centralizers and their odd-core quotients are attained by these groups. Every conjugate of \(A\) commuting with \(A\) is a component of \(H\) by universality at \(z\), so the block consists exactly of \(A,B\).

The two-rank is at least four. Indeed \(x,z\) generate a four-group. The image of the diagonal \(\{(P,P):P\in L_2\}\) centralizes both and is a copy of \({\rm PSL}_2(q)\) with a four-group given by a quaternion eight modulo its center. It meets \(\langle x,z\rangle\) trivially. Each noncentral involution of \(D\), including the diagonal four's three letters, is conjugate in \(G\) to \(z\). This also follows directly by multiplying its lift of square \(-I_4\) by a scalar of order four. In particular **both** \(x\) and \(xz\) are centers in the terminology of 17-pair.

The smallest linear example \(q=5\) already has \(O(H)=1\), \(C=\langle z\rangle\), and \([H:D]=4\). Thus excluding odd corrections by itself would not give the index-two premise of the symplectic case.

## 3. A direct simplicity check for the examples

Here are details so the examples do not require any catalogue assumption. A faithful primitive action of a perfect group, in which an abelian normal subgroup of a point stabilizer has conjugates generating the group, gives simplicity. Indeed a nontrivial normal subgroup is transitive by its orbit partition. Modulo it all those conjugates have the same image by point-stabilizer normality. This gives an abelian quotient of a perfect group.

For the linear row use the projective points. Their action is doubly transitive by extending two independent vectors to a basis and adjusting determinant on another basis vector. Its kernel on the determinant-one group consists of scalars. The maps \(I+e\lambda\) with fixed \(e\ne0\) and \(\lambda(e)=0\) are abelian normal in the line stabilizer, and their conjugates include every elementary matrix. These generate by elimination and belong to perfect plane groups \({\rm SL}_2(q)\). For the latter claim the diagonal torus scales the upper translations by squares, with a nontrivial square since \(q\ge5\), and likewise for the lower translations.

For the unitary row use the isotropic lines in the four-space. The group is transitive on ordered pairs of distinct such lines of a given orthogonality type. For nonorthogonal lines take representatives paired to one and extend across their perpendicular planes by equivalence of nonsingular Hermitian forms. Adjust the determinant in the perpendicular plane. For two orthogonal lines extend chosen independent representatives \(e_1,e_2\) to a hyperbolic basis. To do so take partners with cross pairing the identity and subtract half their Hermitian Gram matrix in the \(e\)-directions. Here determinant adjustment can scale \(e_1\) by \(c\) and its partner by \(c^{-q}\), giving every norm-one determinant by cyclicity. Both corresponding graphs are connected. Two nonorthogonal lines have a common orthogonal isotropic line in the perpendicular plane. For two orthogonal lines the sum of their hyperbolic partners is isotropic and nonorthogonal to both. Thus a nontrivial invariant equivalence relation contains one connected graph, proving primitivity. An element fixing every isotropic line scales each hyperbolic basis vector. Sums of two distinct orthogonal basis vectors are isotropic, forcing all four scalars equal.

The transvections with fixed isotropic direction \(e\) have form \(v\mapsto v+t\langle e,v\rangle e\) for the pairing linear in the second variable and \(t^q=-t\). They form an abelian normal subgroup of the stabilizer of that line. In each nondegenerate plane the corresponding transvections from the two isotropic axes generate its determinant-one unitary group, by the special linear model above. These plane groups generate the determinant-one group in dimension four. To check this by induction, in dimension at least three two norm-one vectors can be carried to one another by a product of plane groups. For distinct independent vectors spanning a nondegenerate plane this is transitivity in that plane by determinant adjustment on the perpendicular line. For dependent vectors choose any nondegenerate plane containing them. In the remaining case write the second as \(c u+d\) for the first vector \(u\), with \(c^{q+1}=1\) and \(d\ne0\) isotropic perpendicular to \(u\). Choose a hyperbolic partner \(f\) for \(d\) in \(u^\perp\). The vector \(w=b d+c' f\) can be chosen of norm one with \(N(c')\ne0,1\). First take \(c'\) by the norm and then solve \(\overline b c'+\overline{c'}b=1\). Now \(w\) spans a nondegenerate plane with each original vector, by their pairings. Transitivity reduces generation to the stabilizer on the perpendicular space of a norm-one vector. The initial dimension two was proved above. The plane groups are perfect, so the simplicity test applies also in this row.

## 4. The symplectic example

For every odd \(q\ge5\), in \(G={\rm PSp}_4(q)\) use two isometric nonsingular alternating planes and the same displayed matrices for \(z,x\), now reducing by \(\{\pm I_4\}\). In this case
\[
       H=C_G(z)=D\rtimes\langle x\rangle,\qquad
       D={\rm SL}_2(q)*{\rm SL}_2(q),\qquad C_G(D)=\langle z\rangle .
\]
Indeed a lift preserves or exchanges the two perpendicular planes, and every isometry of a plane has determinant one. The centralizer on one side is just the other plane group by the scalar condition. As in §2 this gives universality, exactly two factors in the block, trivial odd core and two-rank at least four.

An involution lifting to an involution has two nonsingular perpendicular eigenspaces and is conjugate to \(z\) by choice of symplectic bases. The remaining involutions lift to elements whose square is \(-I_4\). This property survives both choices of lift, so they cannot be conjugate to \(z\). In particular \(x\) is conjugate to \(z\), whereas \(xz\) and **every** noncentral involution of \(D\) are in the second case. In the last assertion a lift in the two plane groups must have both squares \(I_2\) or both \(-I_2\). The first choice gives only central elements.

For the maximum comparison let \(Y\) be a matrix with \(Y^2=-I_4\). When \(-1\) is square its opposite eigenvalues have totally isotropic eigenspaces of dimension two paired perfectly. The isometry centralizer is then \({\rm GL}_2(q)\) on one space with the inverse transpose on the other. When \(-1\) is nonsquare let a scalar \(\alpha\) with \(\alpha^2=-1\) act as \(Y\), giving a two-dimensional space over \(\mathbb F_{q^2}\). For the alternating form \(B\),
\[
                  h(u,v)=B(u,Yv)+\alpha B(u,v)
\]
is a nonsingular Hermitian form linear in \(v\). In fact \(B(Yu,v)=-B(u,Yv)\), giving both the conjugation identity and \(h(u,Yv)=\alpha h(u,v)\). Its isometry group is exactly the linear centralizer in the symplectic group. In either case, passing to the projective centralizer permits at most an additional coset taking \(Y\) to \(-Y\), and kills \(-I_2\) in the determinant-one group. Thus the only possible nonsoluble component there, also modulo the odd core, has order at most \(|{\rm PSL}_2(q)|\). Indeed the image of the determinant-one group is simple, normal and of soluble quotient. Consequently the original quaternion component attains both maximal order coordinates.

For completeness the simplicity test of §3 applies to the symplectic point action. All lines are isotropic and the two pair orbits are again distinguished by orthogonality, by extending to symplectic bases. Both graphs are connected by the same common-neighbor choices. The kernel consists of scalars. The abelian groups of transvections \(v\mapsto v+tB(e,v)e\) are normal in the line stabilizers, and those of two nonorthogonal lines generate the perfect plane group on their span. They generate the full symplectic group. Indeed they are transitive on nonzero vectors by plane transitivity and by inserting a vector nonorthogonal to both when necessary. After fixing \(e\) one can carry any partner \(f'\) with \(B(e,f')=1\) to a given \(f\) with that pairing while still fixing \(e\). If \(B(f,f')\ne0\) a transvection of direction \(f-f'\) does this. Otherwise first replace \(f'\) by \(f'+t e\) with \(t\ne0\). The remaining action on the perpendicular plane is already generated. This proves the claim.

## 5. Boundaries of the examples

For the linear and unitary families of §1 the condition \(a_2=4\) is significant.

* If \(8\mid a\), take \(\lambda\in T\) with \(\lambda^4=-1\). Then \(\lambda\operatorname{diag}(-1,1,1,1)\) lies in \(L_4\) and gives a projective involution with a determinant-one three-dimensional subgroup in its centralizer. There is a larger simple section on that side, so the quaternion maximum argument does not follow from the preceding small-centralizer calculation.
* If \(a_2=2\), use a lift squaring to \(-I\). In the linear case this gives field extension centralizer \({\rm GL}_2(q^2)\) subject to the determinant norm being one. In the unitary case the two opposite eigenvalues have norm \(-1\), and their two totally isotropic planes are paired, so the full centralizer is \({\rm GL}_2(q^2)\) on one plane with inverse conjugate transpose on the other. In each case the determinant-one plane over \(\mathbb F_{q^2}\) occurs, with a larger projective simple quotient. These examples outside §1 are not being used as quaternion maxima.

The three tests above concern the actual finite simple groups and the specified local and maximal-order conditions. They neither classify all groups with such centralizers nor require a proper-subgroup catalogue certificate for these example tables. In particular [Fong and Wong, opening hypotheses](https://doi.org/10.1017/S0027763000013180) require index two for \(D\) in the full centralizer. The examples of §1 have \([H:D]=a\), at least four. Applying that index-two premise to them would lose genuine local configurations.
