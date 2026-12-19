# The simple layer and its action at width ten

Use [Ten](Ten.md), [TenOrbit](TenOrbit.md) and [Socle](Socle.md), with \(L\) the simple normal subgroup of \(\Gamma\).

**Theorem.** In plus type \(L=F^*(\Gamma)\simeq \mathrm{PSL}_6(2)\). In minus type \(L=F^*(\Gamma)\simeq \mathrm{PSU}_6(2)\). The action of \(L\) is the exterior cube in plus type and a binary form of the exterior cube in minus type, explicitly described below. The class vectors correspond to the three-spaces, totally isotropic in the Hermitian case. Two opposite point groups generate \(L\).

## 1. The two charts

Choose \(v,u\in\mathcal O\) with \((v,u)=1\). The maximal singular spaces \(X_v,X_u\) are complementary by [Opposites](Opposites.md). Use the coordinates
\[
         V=\langle v\rangle\oplus E\oplus D\oplus\langle u\rangle,\qquad
         E=X_v\cap u^\perp,\qquad D=X_u\cap v^\perp .
\]
The middle spaces are in perfect duality. Identify \(D_v=D\) and \(D_u=E\) by their addition functionals on \(X_v/\langle v\rangle\) and \(X_u/\langle u\rangle\), respectively. Give \(D\) its three-by-three matrix coordinates of Ten and \(E\) the dual coordinates via \(\operatorname{tr}(dt)\) as in TenOrbit. Write \(\mathcal M\) for either matrix space and use ordinary matrix adjugates, including at singular matrices.

For \(t\in D\), write \(h_t\) for the corresponding member of \(D_v\). We claim
\[
                  h_t u=u+t+\operatorname{adj}(t)+\det(t)v .            \tag{1}
\]
In [Tensor (2)](Tensor.md), the vector \(a_t\) is \(t+c(t)\) for \(c(t)\in E\) by the evaluation formula, and \(q(a_t)=\det(t)\) by Ten. The polarization of \(c\) is \(T\) in that formula. This is also the polarization of the adjugate under the trace identification. Indeed the coefficient of \(xyz\) in \(\det(xt+ys+zd)\) is
\[
               \operatorname{tr}\big((\operatorname{adj}(t+s)+
                           \operatorname{adj}(t)+\operatorname{adj}(s))d\big),
\]
by the cofactor expansion, and the same coefficient is the third binary polarization since the total degree is three. Thus \(c-\operatorname{adj}\) is linear.

The stabilizer of the ordered pair \(v,u\) induces every member of \(\Gamma_v/D_v\) on \(D\), since \(D_v\) is transitive on the opposites by TenOrbit. It acts dually on \(E\). Thus \(c(t)\) is fixed by the stabilizer of \(t\) in the linear subgroups of Ten. At \(t=e_{11}\) there is no nonzero such fixed vector in \(E\). In the binary case the subgroup on the first matrix factor fixing \(e_1\) has no fixed covector. The additions of \(e_1\) force vanishing there, and the linear group on the remaining two labels forces the remaining entries to vanish. In the Hermitian case a fixed form must be invariant under adding arbitrary multiples of \(e_1\) to \(e_2,e_3\). Testing the pairings with \(e_1\) and between \(e_2,e_3\) puts \(e_1\) in its radical. On the two-dimensional quotient the group contains \(\mathrm{SL}_2(4)\), transitive on nonzero columns. A Hermitian form of constant norm on nonzero columns in dimension two is zero. A nonzero such form would have norm one everywhere off zero, hence have an orthonormal basis, whose sum contradicts that property.

Therefore \(c\) vanishes on the rank-one matrices, which span \(D\), and the adjugate also vanishes there. This proves (1).

For rank-one \(t\), (1) makes \(u+t\) a class vector in \(X_u\), so \(t\) itself is a class vector by the addition action there. The number of such residues \(t\) equals the entire number of class residues at \(u\) by TenOrbit. Hence in the coordinates chosen for \(D=X_u\cap v^\perp\), its rank-one matrices are exactly the class residues there.

We must check that the dual coordinates on \(E=D_u\) give determinant for \(f_u\). The rank of any nonzero form \(s\in E\) is recovered from the number of rank-one \(t\)'s with \(\operatorname{tr}(st)=1\). In rank \(i=1,2,3\) these numbers are
\[
 \begin{array}{ll}
     4(8-2^{3-i})=16,24,28 &\text{in plus type},\\[2pt]
     4^{3-i}(4^i-(-2)^i)/6=16,8,12 &\text{in minus type}.
 \end{array}
\]
In the first case choose the first column factor outside the kernel, then one of four second factors giving value one. In the second, for a diagonal form of rank \(i\) count columns with an odd number of nonzero entries in the first \(i\) positions and divide by three. The numbers are distinct in each sign. Comparing with the native coordinates of Ten at \(u\) shows that the two dual rank functions agree. Thus \(f_u=\det\) in our coordinates and its polarized form gives the adjugate polarization as above. The fixed-vector argument for the rank-one parameters holds at \(u\) in its native coordinates, so it gives the required vanishing in our coordinates as well. Consequently the member \(k_s\) of \(D_u\) satisfies
\[
                  k_s v=v+s+\operatorname{adj}(s)+\det(s)u .            \tag{2}
\]

## 2. Exterior cube coordinates

Let \(\mathbf F\) be \(\mathbf F_2\) or \(\mathbf F_4\) according to the sign. In the six-space \(A\oplus B\) over \(\mathbf F\), use bases \(a_1,a_2,a_3\) and \(b_1,b_2,b_3\). In the second case take the Hermitian form with Gram matrix \(\left(\begin{smallmatrix}0&1\\1&0\end{smallmatrix}\right)\) in blocks of size three. Products of basis letters below denote exterior products. Put \(a_{\hat i}\) for the product omitting \(a_i\), and use the same convention with \(b\).

Identify the binary space \(V\) with the following subspace of \(\bigwedge^3(A\oplus B)\) by its four coordinates.
\[
 \begin{aligned}
   v&\longmapsto a_1a_2a_3,\qquad u\longmapsto b_1b_2b_3,\\
   t\in D&\longmapsto P(t)=\sum_{ij}t_{ij}a_i b_{\hat j},\\
   s\in E&\longmapsto Q(s)=\sum_{ij}s_{ji}a_{\hat i} b_j .
 \end{aligned}
\]
The two mixed summands pair by \(\operatorname{tr}(ts)\) under the exterior product. This binary subspace spans the entire exterior cube over \(\mathbf F\). For the second case each pair of Hermitian off-diagonal coordinates spans both individual positions over \(\mathbf F_4\), by using \(1\) and a nonidentity unit.

For \(t,s\in\mathcal M\) take
\[
              U_t=\begin{pmatrix}1&t\\0&1\end{pmatrix},\qquad
              V_s=\begin{pmatrix}1&0\\s&1\end{pmatrix}.                 \tag{3}
\]
These lie in the respective special linear or special unitary group. The exterior cube action of \(U_t\) on \(u\) gives (1) by expansion along the three columns. A term with two \(a\)'s has the two-by-two minor with row \(i\) and column \(j\) omitted, exactly the entry \(\operatorname{adj}(t)_{ji}\). The action fixes \(v\) and adds \(\operatorname{tr}(st)v\) to \(Q(s)\). On \(P(d)\) the added terms are
\[
              Q(\operatorname{adj}(t+d)+\operatorname{adj}(t)+
                      \operatorname{adj}(d))
                         +\operatorname{tr}(\operatorname{adj}(t)d)v .
\]
For instance the terms with one added \(a\) come from the mixed minors, and those with two added \(a\)'s use the corresponding cofactors of \(t\). These are exactly the other actions of \(h_t\) by Tensor (2). Interchanging \(a,b\) and \(P,Q\) gives the same calculation for \(V_s\) and \(k_s\). Thus the subgroup of matrices generated in (3) preserves the displayed binary space and has image \(\langle D_v,D_u\rangle\).

## 3. Generation and the kernel

In plus type the cross-block elementary matrices in (3) generate all elementary matrices by commutators with an intermediate index in the other block. Row reduction gives \(\mathrm{SL}_6(2)\).

In minus type the products \(U_t V_{t^{-1}} U_t\) with \(t\) nonsingular Hermitian interchange the blocks by \(t,t^{-1}\). Composing with the interchange at the identity gives the block diagonal matrices
\[
                   M_g=\operatorname{diag}(g,(g^*)^{-1})
\]
for \(g=t\). In particular the generated group contains \(M_g\) for all \(g\in\mathrm{SL}_3(4)\). Indeed if \(g=1+\lambda e_{ij}\) with \(\lambda\ne0\), take \(t\) with the two-by-two block on \(i,j\) equal to \(\left(\begin{smallmatrix}0&\lambda\\\bar\lambda&0\end{smallmatrix}\right)\) and remaining diagonal entry one. Both \(t\) and \(gt\) are nonsingular Hermitian. Use \(g=(gt)t^{-1}\) and elementary generation by row reduction. For clarity, diagonal corrections of determinant one can be made on pairs of rows by composing two scaled interchanges
\(\left(\begin{smallmatrix}0&a\\a^{-1}&0\end{smallmatrix}\right)\),
each a product of three elementary additions as in (3).

The full stabilizer of \(A\) in the special unitary group consists of \(U_t M_g\) with \(g\in\mathrm{SL}_3(4)\). This follows from the two diagonal blocks being inverse adjoints, the upper shear being Hermitian, and the determinant condition \(\det g=\overline{\det g}\), which forces determinant one. Also the interchange of \(a_i,b_i\) alone is \(U_{e_{ii}} V_{e_{ii}} U_{e_{ii}}\). These operations are transitive on the totally isotropic three-spaces \(J\). For \(d=\dim(J\cap A)\), first move the intersection to the first \(d\) basis lines using \(M_g\). The projection of \(J\) onto \(B\) is its annihilator there by dimension. Modulo the intersection \(J\) is the graph on the remaining \(3-d\) coordinates of a Hermitian matrix by the form equation. Remove it by \(U_t\) and use the single-pair interchanges. Containing the stabilizer and transitive on its orbit proves generation of \(\mathrm{SU}_6(2)\).

In either case a matrix acting trivially on the displayed binary space acts trivially on the entire exterior cube by spanning. It fixes every three-space, since a product of three independent vectors determines their span as its annihilator under exterior multiplication by vectors. Hence it fixes every line by intersection, so is scalar by testing sums of basis vectors. Conversely every scalar in the indicated group has cube one and acts trivially. The respective images are precisely \(\mathrm{PSL}_6(2)\) and \(\mathrm{PSU}_6(2)\).

## 4. Passage to the whole simple subgroup

The orbit of \(v\) under \(\langle D_v,D_u\rangle\) contains at least one vector for each three-space, totally isotropic in minus type, by the preceding actions. In plus type group the three-spaces by \(d=\dim(J\cap A)\). For each choice of intersection and projected space in \(B\) the maps from that projection to the quotient of \(A\) give \(2^{(3-d)^2}\) graphs. Thus the count, in order \(d=0,1,2,3\), is
\[
                      512+49\cdot16+49\cdot2+1=1395.
\]
In minus type the projection is determined and the Hermitian graph again has \(2^{(3-d)^2}\) choices. The count is
\[
                      512+21\cdot16+21\cdot2+1=891 .
\]
Distinct three-spaces give distinct vectors by the annihilator test. As these are the entire class sizes from TenOrbit, the subgroup is transitive and each three-space occurs exactly once.

By equivariance this subgroup contains \(D_z\) for every \(z\in\mathcal O\). It is therefore generated by the full family of point groups and normal in \(\Gamma\). It lies in \(L\) since a point group lies in the corresponding \(R\le L\) of Socle. This proves equality by simplicity. Finally \(\Gamma/L\le S_3\) up to isomorphism, so every perfect component of \(\Gamma\) belongs to \(L\). The simple normal subgroup \(L\) is itself a component, and the nilpotent normal subgroups of \(\Gamma\) are trivial by uniqueness of the minimal normal subgroup. Thus \(F^*(\Gamma)=L\).

## 5. Source comparison and scope

The [pinned definitions of the layer, generalized Fitting subgroup and projective unitary group](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Open/TimmesfeldLargeExtraspecialMilestoneDefs.lean#L16-L58) use the join of the normal nilpotent subgroups and subnormal quasisimple components, and the projective image of the determinant-one group for the identity Hermitian matrix over \(\mathbf F_4\). For the latter, switching from the form of §2 is conjugation by an orthonormal basis, obtained by splitting off norm-one lines as in Ten. Projectivization removes exactly the scalar kernel found here.

This proves the local premises used in the [two width-ten recognition implications](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Yardstones/M3aba7dc4b8a8/Definitions.lean#L93-L100), with no use of the ambient recognition. The separate [Timmesfeld alternative 5](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LargeExtraspecial/BridgeConclusion.lean#L37-L39) adds an index bound of two, which those implications do not require. In plus type it follows from Ten and transitivity of \(L\). In minus type Ten permits a diagonal factor of order three, so the argument here alone gives only the index bound six.

The new input [TenOrbit](TenOrbit.md) has SHA-256 **97B1869835E96628FED80F0FA7BC9EAE7B3F99F6BFDB69DA76A34BF14791EE58**. In §1 the adjustment to a pair stabilizer requires transitivity on all the opposite **class vectors**. Knowing the action is regular on just one orbit of the correct length would not supply it. The rank check on the reverse chart also avoids assuming an identification of the two native determinant functions before comparing their class residues.
