# No external root in the stabilizer of a component

Under the width-ten hypotheses of [TenLayer](TenLayer.md), form the graph with vertex set \(\mathcal X\) and edges \(y\sim z\) for distinct roots in one another's cores. Write \(N_\alpha\) for the setwise stabilizer of a component \(\alpha\).

**Theorem.** This graph is connected.

The key is a linear test on two commuting involutions in an exterior cube. The centralizer at a suitable root forces an inclusion of fixed spaces with possible loss of one dimension. This one dimension must be retained because the centralizer acts on an extraspecial group.

## 1. Linear and dual actions

Write \(N\) for the natural six-space over \(\mathbf F=\mathbf F_2\) or \(\mathbf F_4\) of TenLayer, and \(V\) for the binary exterior cube or its binary form there. We use the following realization of the entire local action \(\Gamma\).

* In plus type the group acts on the three-spaces by linear transformations or by projective correlations, the latter sending a space to an annihilator in the dual followed by a linear identification with \(N\).
* In minus type the group acts on the totally isotropic three-spaces by unitary or conjugate-linear unitary transformations, projectively. The conjugation is the nonidentity automorphism of \(\mathbf F_4\).

Call the first part in either description the linear part. It is a normal subgroup of index at most two. On extending \(V\) to the coefficient field, the second part in **both** signs acts linearly on \(\bigwedge^3 N\) by a scalar times a correlation. Here a correlation on the exterior cube is induced by the map to \(\bigwedge^3 N^*\) given by exterior multiplication into a chosen volume, followed by the exterior cube of a linear isomorphism \(N^*\to N\).

For details, the simple subgroup \(L\) is transitive on the class vectors and contains each \(D_v\), which acts transitively on the opposites of \(v\) in this orbit. It therefore suffices to consider the stabilizer of two opposite vectors. In the coordinates \(v,E,D,u\) of TenLayer §1 this fixes \(v,u\) and acts on \(D\) as in [Ten](Ten.md), with the dual action on \(E\). In plus type the two independent factors are block diagonal changes. In minus type a congruence by \(g\in\mathrm{GL}_3(4)\) is obtained by taking the exterior cube of \(\operatorname{diag}(g,(g^*)^{-1})\) and dividing by \(\det g\), which is also the determinant of the second block. Indeed this fixes both end vectors and acts on \(D\) by \(t\mapsto gtg^*\).

The additional operation in plus type is transposition in each matrix space. In minus type entry conjugation has the very same formula on Hermitian matrices, and on the isotropic spaces it is field conjugation. After extension this operation is the correlation given by the block pairing with zero diagonal blocks and identity off-diagonal blocks. Taking complementary indices in a basis product and interchanging the two triples fixes the end vectors and transposes each middle matrix. These calculations give the assertions. The linear and correlation actions on the full exterior cube over the coefficient field are distinct even projectively. For example the images of all three-spaces containing one fixed line are respectively all spaces containing a line, or all spaces contained in a hyperplane. They cannot coincide. The natural projective actions used here have scalar kernel, by taking intersections of three-spaces on the full exterior cube as in TenLayer §3.

In particular an involution in the linear part has a unique unipotent matrix representative \(1+B\) with \(B^2=0\), and acts on the extended exterior cube by \(\bigwedge^3(1+B)\). Indeed its square is scalar, and all nonzero scalars in the field have a unique square root. In the Hermitian case those scalars have norm one, so the representative is unitary. A scalar multiplier on the exterior cube is also removed by squaring. The image of \(B\) in the unitary case is totally isotropic, since \(B\) is self-adjoint.

## 2. The fixed-space test

**Lemma.** Let \(a,b\in\Gamma\) be commuting involutions with \(b\) in the linear part. If
\[
                      \operatorname{rank}(a-1)|_{C_V(b)}\le1,           \tag{1}
\]
then \(a=b\).

The rank and fixed-space dimensions are unchanged on extending scalars to \(\mathbf F\). Write \(1+B\) for the natural representative of \(b\), and let \(R=\operatorname{im} B\), \(K=\ker B\), \(r=\dim R\in\{1,2,3\}\). Take bases \(e_i\) of \(R\) and \(f_i\) of a complement to \(K\) such that \(B f_i=e_i\), and a middle space \(M\) with \(K=R\oplus M\). We write juxtaposition for exterior products.

If \(a\) is linear its unipotent representative commutes with \(1+B\), since a scalar multiple of a unipotent matrix is unipotent only at scalar one. If \(a\) is a correlation it is given by a nonsingular symmetric bilinear form \(H\) on \(N\) up to scalar. In fact the square of a correlation given by a matrix \(H\) acts projectively by \(H^{-1}H^T\) or its inverse according to the choice of identification. It is the identity only if \(H^T\) is proportional to \(H\), which gives symmetry in characteristic two. Commutation with \(b\) implies \(1+B\) preserves this form up to scalar, hence exactly by squaring. Thus \(B\) is self-adjoint for \(H\) and \(K^{\perp_H}=R\).

### 2.1. Correlations and ranks one and two

For a correlation and \(r=1,2\), all products in \(\bigwedge^3 K\) are fixed by \(b\). A decomposable product there is sent to a product for a three-space containing \(R\). The original space modulo the space of products containing \(R\) has dimension
\[
                  \binom{6-r}{3}-\binom{6-2r}{3-r}=4,\ 2
\]
respectively, by counting basis products. This contradicts (1).

Suppose now \(a\) is linear. At \(r=1\), it must act trivially on \(K\). Indeed any nontrivial unipotent involution on a five-space has difference rank at least three on its third exterior power. To see this split off a moved two-space with two basis vectors exchanged and an invariant three-dimensional complement, by Jordan pairs. On products with one letter of the first and two of the second the interchange has rank three, by the graph of the induced invertible map between two three-spaces. The same argument on \(R\wedge\bigwedge^2(N/R)\), fixed by \(b\), forces trivial action on \(N/R\), now using the second exterior power of a five-space, with one letter from each summand. Hence the natural representative of \(a\) is \(1+\lambda B\).

At \(r=2\) its matrix has shape
\[
                     \begin{pmatrix}
                         P&X&Y\\0&H_0&Z\\0&0&P
                     \end{pmatrix}
\]
relative to \(R,M,\langle f_1,f_2\rangle\), by commutation with \(B\). The \(b\)-fixed products include
\[
                \sum_{i,j=1}^2 c_{ij}e_i m f_j,\qquad
                    c=c^T,\quad m\in M.                               \tag{2}
\]
The component with one letter in each summand transforms by \(c\mapsto PcP^T\) and \(m\mapsto H_0 m\). If \(H_0\ne1\), choose a basis interchanged by it, giving rank at least three on these products. If \(H_0=1\) and \(P\ne1\), the action on symmetric matrices is nontrivial by testing column squares, giving rank at least two. Thus \(P=H_0=1\).

Projecting the differences on (2) to the component with two \(e\)'s and one \(f\) gives
\(\sum c_{ij} e_i(Xm)f_j\).
If \(Xm\ne0\), the resulting coefficients cover the full two-space as \(c\) varies. Indeed symmetric matrices applied to a fixed nonzero column give all columns, either by a basis change or direct solution. Similarly projection to one \(e\) and two middle letters gives
\(\sum c_{ij}e_i m(Z f_j)\),
of rank at least two for some \(m\) if \(Z\ne0\), by taking \(m\) independent of a nonzero column of \(Z\). Hence \(X=Z=0\).

The differences on (2) are now \(\sum c_{ij}e_i m(Y f_j)\), of rank two as \(m\) varies unless the coefficient of the two \(e\)'s is zero for every symmetric \(c\). The two diagonal tests force \(Y f_i\in\langle e_i\rangle\), and the off-diagonal test equates the two coefficients. Thus again the matrix is \(1+\lambda B\).

### 2.2. Rank three

Now \(R=K\). Filter the exterior cube by the number of letters outside \(R\). The part with at most one such letter has quotient by the top product \(e_1e_2e_3\) equal to
\[
          \bigwedge^2 R\otimes(N/R)\ \simeq\ R^*\otimes R
                               \simeq\operatorname{End}(R),
\]
using the volume of \(R\) and \(B:N/R\to R\). On this part \(b-1\) is precisely the trace into the top product. Thus every trace-zero matrix gives a fixed vector.

A correlation induces on this quotient a scalar times \(X\mapsto P X^T P^{-1}\) for an invertible symmetric \(P\). Indeed \(H\) pairs \(R\) with \(N/R\) by the symmetric nonsingular matrix \((H(e_i,f_j))\), symmetric since \(B\) is self-adjoint. A product of two letters in \(R\) and one outside determines a plane in \(R\) and a line in \(N/R\). Orthogonal complementation interchanges their annihilators under this pairing, giving this transpose formula on pure tensors up to a common scalar. For the common scalar one can compare two rank-one tensors with one fixed factor and their sum, then vary the other factor. The induced map squares to one, so the scalar is one. Its fixed matrices form a space of dimension at most six since \(P^{-1}X\) must be symmetric. This gives rank at least two on the trace-zero eight-space, impossible.

If \(a\) is linear, it acts on \(R\) and \(N/R\) by the same unipotent \(P\) in these coordinates and hence by conjugation on the matrix quotient. A nontrivial such involution in dimension three has difference similar to \(e_{12}\). Its commutant imposes the four independent conditions \(X_{21}=X_{23}=X_{31}=0,\ X_{11}=X_{22}\) even on trace-zero matrices. Therefore \(P=1\). Write \(a f_i=f_i+Y_i\) on the natural space, with columns \(Y_i\) of a matrix \(Y\) in \(R\). On the trace-zero part the differences into the top product are the functional \(X\mapsto\operatorname{tr}(YX)\), which is zero there only for scalar \(Y\).

One more \(b\)-fixed vector is
\[
                 e_1 f_2 f_3+e_2 f_3 f_1+e_3 f_1 f_2+e_1e_2 f_3 .
\]
Replacing \(f_i\) by \(f_i+e_i\) cancels the terms with one replacement among the first three products, and their three top terms cancel against the last replacement. Its difference under \(a\) has one-\(f_k\) coefficients \(e_iY_j+e_jY_i\) for the complementary pair \(i,j\). Vanishing of all three coefficients forces \(Y\) scalar, by first removing the off-diagonal entries and then equating the diagonal entries. Thus for nonscalar \(Y\) we have two independent differences, one in the top line and one outside. This proves \(a=1+\lambda B\) on the natural space in this case too.

In all linear cases \(\lambda\ne0\). In the split case it must be one, and in the unitary case self-adjointness of \(B\) and \(\lambda B\) forces \(\lambda=\bar\lambda\), again one. This proves the lemma.

## 3. Finding a second fixed root with a prescribed image

Let \(y,z\) be commuting roots in different components. In particular \(z\notin Q_y\), \(y\notin Q_z\). After interchanging them if necessary, we claim the existence of a root
\[
       u\in Q_y-\langle y\rangle,\qquad [u,z]=1,\qquad
             \pi_z(u)\text{ in the linear part of }\Gamma_z.            \tag{3}
\]
Both \(u\) and \(uy\) will then lie in the component of \(y\). We first treat the case where \(\pi_y(z)\) is linear. If just one of the two projections is linear, use this orientation.

On \(F=C_{V_y}(\pi_y(z))\) there is one binary linear functional detecting whether the lifts commute with \(z\), since each commutator is a power of \(y\). On the subgroup of commuting lifts the map to the quotient by the linear part of \(\Gamma_z\) is another binary homomorphism. If nontrivial on \(y\), the second condition can always be achieved by choosing the lift. Otherwise it factors through a functional on the kernel of the first functional in \(F\), which can be extended linearly to \(F\). Thus it is enough to find a class vector of \(F\) killed by at most two prescribed functionals.

In the natural space for \(\Gamma_y\) the representative \(1+B\) lies in the upper unipotent group at some three-space represented by \(v\in\mathcal O_y\). Choose this space containing \(\operatorname{im} B\) and contained in \(\ker B\). In unitary type extend the totally isotropic image to a maximal totally isotropic three-space in its perpendicular by splitting off hyperbolic pairs. This extension is possible since the remaining even-dimensional nonsingular Hermitian space has orthonormal coordinates, with the sum of any two coordinate vectors isotropic. Thus \(\pi_y(z)\in D_v\). In \(X_v\) the fixed vectors are those whose matrix residue \(s\in E_v\) satisfies one equation \(\operatorname{tr}(ts)=0\) for \(t\in D_v\), by the addition formula.

If \(v\) satisfies both prescribed equations we are done. Otherwise eliminate the coefficient of \(v\) using a prescribed equation nonzero there. It remains to find a rank-one residue satisfying at most two binary linear equations in its entries, one from the addition formula and one remaining prescribed equation. To express the latter on all residues one may extend from the fixed hyperplane first. In plus type set \(s=ab^T\), choose any nonzero \(a\), and solve the two homogeneous equations in the three coordinates of \(b\) with \(b\ne0\). In minus type set \(s=aa^*\). The equations become two binary polynomials of degree at most two on the six binary coordinates of \(a\), vanishing at zero. Their common zero count is even, since the product of one plus each polynomial has degree at most four and its sum over the six-space is zero modulo two, term by term. Thus there is a nonzero solution. Every lift in \(X_v\) of such a rank-one residue is a class vector by [TenOrbit](TenOrbit.md). This proves (3) for the indicated orientation.

Suppose both projections are in the other coset. We need only the first functional, since multiplying by \(y\) changes the second value. In plus type the correlation of §2 gives a nonsingular symmetric space of dimension six over the binary field. In minus type a conjugate-linear unitary lift \(\sigma\) of the involution squares to a scalar which is fixed by conjugation, since it commutes with \(\sigma\), so \(\sigma^2=1\). The fixed binary subspace spans the six-space over \(\mathbf F_4\). Indeed \(a+\sigma a\) and \(\omega a+\bar\omega\sigma a\) are fixed, for a nonidentity unit \(\omega\), and together span \(a\). A basis of fixed vectors over \(\mathbf F_4\) is then also a binary basis of the fixed subspace, by comparing coefficients. The Hermitian form on it is nonsingular symmetric over the binary field.

In either binary symmetric space take a totally isotropic plane \(J\) with \(J^\perp/J\) alternating. In the alternating case any totally isotropic plane works. Otherwise let \(e\) represent the functional \(p\mapsto H(p,p)\). Then \(H(e,e)=0\), since otherwise \(e^\perp\) would be nonsingular alternating of odd dimension. Adjoin to \(e\) any independent vector of \(e^\perp\). The resulting plane works. The three three-spaces between \(J\) and \(J^\perp\) are self-dual. They give fixed class vectors in plus type, and after extension to \(\mathbf F_4\) they give invariant totally isotropic three-spaces in minus type. In the latter case the corresponding class vectors are fixed since there is exactly one per isotropic three-space by TenLayer. These three distinct vectors are on a binary line. Indeed their exterior products share the two letters of \(J\) and span at most a two-space over the coefficient field, and ranks are unchanged on scalar extension. At least one vector lies in the kernel of the first functional. This proves (3).

## 4. The intersection argument

We first prove
\[
                             N_\alpha\cap\mathcal X=\alpha.             \tag{4}
\]
For \(y\in\alpha\) we have \(M_y\le N_\alpha\). A Sylow 2-subgroup of \(M_y\) is Sylow in \(G\) by [OrthogonalClosure §6](OrthogonalClosure.md), since its center is \(\langle y\rangle\). The stabilizer of a component is transitive on its vertices, by global conjugacy, so each component has odd size.

Suppose a root in another component \(\beta\) belongs to \(N_\alpha\). Choose a Sylow 2-subgroup \(S\) of \(N_\alpha\cap N_\beta\) containing it. There is a root \(y\in\alpha\) fixed by \(S\) by odd size. It commutes with the chosen root of \(\beta\), hence belongs to \(N_\beta\), and therefore to \(Z(S)\) by the Sylow property. Take a root \(z\in\beta\) fixed by \(S\), which similarly lies in \(Z(S)\). Use the orientation of §3, interchanging \(\alpha,\beta\) too if needed.

Now
\[
                    Q_z\cap N_\alpha=Q_z\cap S=C_{Q_z}(y).              \tag{5}
\]
Indeed \(Q_z\cap N_\alpha\) is contained in \(N_\beta\) and normalized by \(S\), since \(S\) centralizes \(z\). Thus it lies in \(S\) by the Sylow property. The rest follows since \(S\) centralizes \(y\) and \(M_y\le N_\alpha\). In particular for the root \(u\) from (3),
\[
                           C_{Q_z}(u)\le C_{Q_z}(y)
\]
because \(u\in\alpha\). Write \(a=\pi_z(y)\) and \(b=\pi_z(u)\). These are commuting involutions, distinct since \(yu\) is a root of \(\alpha\) and cannot lie in \(Q_z\). The image of \(C_{Q_z}(u)\) in \(V_z\) has codimension at most one in \(C_{V_z}(b)\) by the lift functional for an involution. Its image is fixed by \(a\) by (5). This gives (1), contradicting §2 because \(b\) is linear. Thus (4) holds.

## 5. Connectivity

For completeness apply the last step of OrthogonalClosure §6. If \(\alpha,\beta\) are distinct and \(1\ne S\) is Sylow in their stabilizer intersection, there are fixed roots \(y,z\) in the two components by odd size. Put \(D=O_2(N_G(S))\). Each of \(y,z\) normalizes \(D\). A Sylow 2-subgroup containing \(D\langle y\rangle\) has a central root \(b\) by the Sylow observation above. It commutes with \(y\), so \(b\in\alpha\) by (4). Thus \(D\le M_b\le N_\alpha\). Using \(z\) gives \(D\le N_\beta\) as well, whence \(D=S\). Characteristic two type gives \(C_G(S)\le S\), forcing \(y,z\) to belong to both stabilizers, contrary to (4).

Thus a proper \(N_\alpha\) would be strongly embedded. For involutions in two distinct component stabilizers, each centralizer is contained in the corresponding stabilizer since otherwise two such stabilizers would have even intersection. Their product has odd order since otherwise its middle power would be an involution in both centralizers. Hence they are conjugate by the dihedral action. This puts every involution of \(N_\alpha\) in the root class, impossible since \(Q_y\le N_\alpha\) contains lifts of nonzero singular vectors outside \(\mathcal O_y\), for example the rank-two residues in \(X_v\) of TenOrbit. The theorem follows.

## 6. Scope and checks

Equation (5) uses a Sylow subgroup of the two stabilizers' intersection and two **central** roots there. An arbitrary commuting pair need not give that equality. A root's commuting lifts lose at most one dimension, as allowed in (1). For the color condition in (3) it is only the second projection at \(z\) that has to be linear. Treating a semilinear action on the natural unitary space as a linear action on its full exterior cube before taking the binary form would give a different operator. Section 1 computes its scalar extension from the actual action on binary coordinates.

This argument needs [TenLayer](TenLayer.md), SHA-256 **3D9015D60D806F21F2BFFC41F1491C1A18702FF7FED9478FE6E9A95837F3D638**. It is independent of the stronger opposite-pair result in [RootPairs](RootPairs.md).
