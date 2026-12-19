# Connectivity at width sixteen

Use [HalfSpin](HalfSpin.md), with \(\Gamma=\Omega(N)\) on the binary half-spin space \(V\), \(\dim N=12,\ \dim V=32\). The natural space \(N\) is hyperbolic with norm \(Q\) and polar pairing \((\, ,\,)\). For singular \(f\ne0\) put
\[
 n_f(c)u=u+(u,f)c+\big((u,c)+Q(c)(u,f)\big)f,\qquad c\in f^\perp .
\]
The parameters add modulo the line of \(f\). For singular \(c\) independent of \(f\), this is the shear \(s(f,c)\) on the singular plane \(\langle f,c\rangle\). Write \(\rho\) for the spin action and \(C_b=C_V(\rho(b))\).

**Theorem.** At width sixteen the graph on the roots \(\mathcal X\) with edges given by membership in one another's cores is connected.

Unlike the exterior cube, the half-spin module has distinct involutions with exactly the same fixed space. We classify the possibilities relevant to a pair of near inclusions, then use more than one root in the extraspecial group to exclude them.

## 1. Fixed-space preliminaries

For any totally singular subspace \(T\le N\) let \(V_T\) be the common kernel in \(V\) of the Clifford operators \(c(t)\), \(t\in T\), as in HalfSpin §4. For dimension \(j<6\) it has dimension \(2^{5-j}\). Indeed take the first \(j\) insertion vectors for \(T\) in a hyperbolic basis. The monomials containing them all give the kernel. Adapted bases may exchange the two spin parities, which give the same count for \(j<6\). To justify this change, a symmetry at a norm-one vector \(h\) is implemented on the full exterior space by \(c(h)\), by the Clifford identity. The symmetries generate the natural orthogonal group by [SpinModels §4](SpinModels.md). Thus any such change gives the same calculation in one of the two parities. A common spin kernel of two nonperpendicular vectors is zero by the anticommutator identity.

Here is a useful consequence. If \(g\in\Gamma\) stabilizes \(T\) of dimension one or two and
\[
                   \operatorname{rank}(\rho(g)-1)|_{V_T}\le1,
\]
then \(g\) acts trivially on \(T^\perp/T\). Indeed for a singular vector \(p\in T^\perp-T\), the space \(V_{T+\langle p\rangle}\) has dimension at least four and loses at most one dimension on taking fixed vectors. These fixed vectors are also killed by \(c(gp)\). For different residual lines the common kernel has at most half the original dimension, impossible. Such singular lines span the residual hyperbolic space.

For a natural involution \(b\) put \(B=b-1,\ P=\operatorname{im}B,\ K=\ker B,\ r=\dim P\). Thus \(K=P^\perp\), \(P\) is totally polar-isotropic, \(r=2,4,6\) by parity, and \(Q|_P\) is linear. There is a nonsingular symmetric form
\[
             \gamma(Bu,Bv)=(Bu,v),\qquad \gamma(p,p)=Q(p).
\]
These assertions follow directly from self-adjointness of \(B\), \(B^2=0\) and the norm equation, as in [OrthogonalClosure §1](OrthogonalClosure.md). Call \(P\) singular if \(Q|_P=0\).

Suppose \(a,b\) are distinct commuting involutions in \(\Gamma\) and
\[
                    \operatorname{rank}(\rho(a)-1)|_{C_b}\le1 .          \tag{1}
\]
If \(p\in K\) is nonzero singular and \(ap\ne p\), then \(V_{\langle p\rangle}\) is \(b\)-invariant of dimension sixteen, so at least eight dimensions are fixed by \(b\), and at least seven of those by \(a\). The latter are killed by \(c(ap)\) as well. Thus \(T=\langle p,ap\rangle\) is totally singular and \(V_T\) has dimension eight with at least seven fixed by \(b\). The preceding consequence applied to \(b\) gives
\[
                    B(T^\perp)\le T,\qquad r-2\le\dim(T\cap P).          \tag{2}
\]
For \(r=6\) this is impossible, and for \(r=4\) it forces \(p\in P\).

In particular for \(r=4\), \(a\) fixes \(K\) pointwise. The singular vectors of \(K-P\) span \(K\). To verify this take a complement \(M\) to the polar radical \(P\) in \(K\), nonsingular of dimension four. If \(P\) is singular, the singular vectors of \(M\) span \(M\), and one can add any vector of \(P\) to them. For the spanning assertion split off a hyperbolic pair, correcting the norm of any vector of its complement by the sum of that pair. If \(P\) is nonsingular for the linear restriction, choose \(c\in P\) with \(Q(c)=1\). Use \(m+Q(m)c\) for every \(m\in M^\#\), with arbitrary additions from the kernel of \(Q|_P\). A polar dual pair \(m,n\) and its sum give \(c\) in the span. For \(r=6\), (2) implies at least that \(a\) fixes the entire singular kernel of \(Q|_P\), since \(K=P\).

## 2. Singular difference spaces

When \(P\) is singular, \(b\) is a product of shears on the disjoint pairs of a symplectic basis for \(\gamma\). Indeed the sum of the differences of those shears is \(B\) by its defining pairing. With \(P\) in the insertion block, \(\rho(b)\) is exterior multiplication by
\[
                     \prod_{i=1}^{r/2}(1+e_{2i-1}e_{2i}).
\]
Here and below products of letters denote exterior products. In particular at \(r=2\) the spin difference has rank eight. At this rank \(a\) fixes all of \(K\). If a singular \(p\in K\) belongs to \(P\), all of \(V_{\langle p\rangle}\) is fixed by \(b\). If \(p\notin P\), take \(p\) as another insertion letter, so the shear has rank four on \(V_{\langle p\rangle}\). In either case the common fixed subspace there has dimension at least eleven by (1), forcing \(ap=p\). These singular vectors span \(K\) by a hyperbolic complement.

For \(r=2,4,6\) we now have \(a\) fixing \(K\), so its differences are supported on \(P\). They give an alternating matrix from the polar dual of \(P\) into \(P\), by the norm equation. Equivalently \(a\) is a product of plane shears on \(P\) with parameter \(\mu\in\bigwedge^2 P\). In the exterior basis the leading term of its spin difference is multiplication by \(\mu\). Write \(\omega=\sum e_{2i-1}e_{2i}\) for the parameter of \(b\).

At rank two the nonzero choice forces \(a=b\). At rank four take \(c\in\bigwedge^2 P\) with \(c\omega=0\). The products of \(c\) with the remaining two insertion positions in either of the two monomials of the required parity are fixed by \(b\). If \(c\mu\ne0\) they give two independent differences under \(a\). Thus \(\mu\) is proportional to \(\omega\) by nonsingularity of the exterior pairing on \(\bigwedge^2 P\), again impossible.

At rank six condition (1) gives
\[
             \operatorname{rank}\big((\rho(a)-1)(\rho(b)-1)\big)\le1,   \tag{3}
\]
since the image of the second difference is fixed by \(b\). But \(\mu\omega\ne0\) unless \(\mu\) is proportional to \(\omega\), by the rank-fourteen multiplication calculation of HalfSpin §1. Multiplication with this nonzero degree-four leading term has rank at least two on either parity even in the presence of higher terms. Take a nonzero four-index coefficient. On odd degrees use the individual two complementary letters as inputs, and on even degrees use the empty product and the product of those letters. The indicated leading terms are independent. This proves that (1) is impossible whenever \(P\) is singular.

## 3. Nonsingular linear restriction on the difference space

Now \(Q|_P\ne0\). Put \(R=\ker(Q|_P)\), \(j=r-1\), and let \(f\) be the \(\gamma\)-dual vector to \(Q|_P\). Then \(f\in R\), as otherwise \(R\) would be nonsingular alternating of odd dimension for \(\gamma\). Choose \(c\in P\) of norm one. The \(\gamma\)-plane \(\langle f,c\rangle\) has matrix \(\left(\begin{smallmatrix}0&1\\1&1\end{smallmatrix}\right)\) and its perpendicular in \(P\) is nonsingular alternating. A symplectic basis \(e_2,\ldots,e_j\) of that perpendicular, together with \(e_1=f\), gives
\[
                  b=n_f(c)\,s(e_2,e_3)\cdots s(e_{j-1},e_j).            \tag{4}
\]
Indeed the matrix of the difference on the first pair is the inverse of the indicated symmetric matrix in the two pairing coordinates. On the remaining pairs use the singular calculation above.

At \(r=2\), \(a\) fixes \(f\) by commutation since it is the sole nonzero singular vector of \(P\). The spin difference of \(b\) is \(c(f)c(c)\), with \(c(c)\) denoting the Clifford operator of the vector \(c\). This follows by implementing the two symmetries at \(c+f,c\). As \(c(c)\) is invertible the fixed space of \(b\) is \(V_{\langle f\rangle}\) of dimension sixteen. By §1, (1) forces \(a\) to be trivial on \(f^\perp/\langle f\rangle\). The kernel of this action in the stabilizer of \(f\) consists of precisely the additions \(n_f(d)\), by reading the image of a singular dual and then comparing its pairings as in OrthogonalClosure §4. Thus
\[
                  r=2,\ Q|_P\ne0\quad\Longrightarrow\quad
                        a=n_f(d),\quad b=n_f(c).                       \tag{5}
\]

### 3.1. Reducing ranks four and six to a calculation on \(R\)

Suppose \(r=4\) or 6. Choose dual hyperbolic coordinates extending \(R\), with residual hyperbolic space \(H\) of dimension \(12-2j\) containing \(c\). For this choice extend the hyperbolic pairs one after the other. A dual to an insertion can be corrected by \(c\) to be perpendicular to \(c\), then by the insertion to be singular. Both corrections preserve all prescribed pairings with the remaining insertions. Put \(R_0=\langle e_2,\ldots,e_j\rangle\) and \(\omega=e_2e_3+\cdots+e_{j-1}e_j\).

The involution \(a\) fixes \(R\) by §1 and acts trivially on \(R^\perp/R\). To verify the latter assertion, the kernel of this residual action in the pointwise stabilizer of \(R\) is generated by the additions \(n_{e_i}(w_i)\), \(w_i\in H\), and plane shears on \(R\). Indeed a map in the kernel acts on \(h\in H\) by adding \(\sum_i(w_i,h)e_i\). Remove these additions. The remaining map fixes \(R\oplus H\), hence has just an alternating matrix of differences supported on \(R\) by the norm equation. Every generator of this kernel has even difference rank. Lifting a residual isometry by its action on \(H\) alone therefore shows that the parity on \(H\) is even for \(a\). At \(r=6\) the even subgroup on the hyperbolic plane \(H\) is trivial. At \(r=4\), \(a\) fixes \(K=R\oplus(c^\perp\cap H)\) pointwise by §1. The residual isometry fixes the indicated hyperplane pointwise. It is the identity or the symmetry at \(c\), by the one-dimensional difference and the isometry equation, so parity again gives the identity. At \(r=4\) this also gives \(w_i\in\langle c\rangle\).

Use the tensor decomposition of exterior monomials on \(R\) and the residual insertion space for \(H\). Denote the residual Clifford operators by \(C_z\), for \(z\in H\). The spin lift of \(n_{e_i}(w_i)\) is \(1+e_i C_{w_i}\) where \(e_i\) denotes multiplication on the first factor. For a singular \(w_i\) use the shear formula, and for a nonsingular one the two symmetry factors as above. The lift of an alternating matrix on \(R\) has leading difference equal to its degree-two parameter. All these formulas act on the full exterior space and preserve the chosen total parity.

We use the following elementary rank estimate. Suppose an operator has smallest insertion degree \(k\) on \(R\), with coefficient \(D_I\ne0\) of the product \(e_I\), \(|I|=k\). All our coefficients have fixed parity on the residual spinors. If \(k<j\), its rank on either total parity is at least
\[
                        2^{j-k-1}\operatorname{rank}D_I                 \tag{6}
\]
where the coefficient rank is on the full residual exterior space. Indeed take every monomial on the complement of \(I\) with residual inputs of matching total parity. At the first output degree project to the monomials containing \(I\). Only the coefficient of \(I\) contributes here, and different complement monomials give different outputs. Independence across input degrees follows by taking the lowest degree in a proposed relation. There are \(2^{j-k-1}\) complement choices of either parity. If \(k=j\), use instead the coefficient rank on the required input parity. On the full residual space of dimension \(2^{6-j}\), a nonzero vector operator has at least half rank by invertibility or the insertion model for a singular vector.

### 3.2. The product of differences

In (3) the degree-two term on \(R\) has coefficients \(C_{w_i}C_c\) on \(e_i f\) for \(i\ge2\), by (4) and the degree-one part of \(a\). If any \(w_i\ne0\) there, (6) gives rank at least \(2^{j-3}2^{5-j}=4\), impossible. Thus \(a\) is the product of \(n_f(w)\), \(w=w_1\), with the shear for a parameter \(\mu\in\bigwedge^2 R\). Write \(\mu_0\) for its projection on \(\bigwedge^2 R_0\). The degree-three term of the product of differences is
\[
                          f(\mu_0 C_c+\omega C_w).                     \tag{7}
\]
In fact the two degree-one terms now have common insertion \(f\), and their products with any higher terms containing that insertion vanish. This leaves exactly the two mixed terms in (7).

For \(j=5\), any nonzero coefficient in (7) is a nonzero vector operator, giving rank at least two by (6). For \(j=3\), \(w\in\langle c\rangle\) by §3.1. A nonzero coefficient is \(C_c\), invertible, of rank four on the required residual parity. Thus (7) is zero in either case. The vector operators depend injectively on the vector, so \(w=\lambda c,\ \mu_0=\lambda\omega\) for \(\lambda=0,1\), by comparing the individual two-index coefficients.

Consequently either \(a\) or \(ab\) is a plane shear \(s(f,p)\) with \(0\ne p\in R_0\). Indeed if \(\lambda=1\), multiplication by \(b\) removes both the addition at \(f\) and the projected alternating parameter. All operators on \(R\) involved here commute. The remaining parameter lies in \(f\wedge R_0\) and is nonzero since \(a\ne1,b\). At \(r=6\) this too is impossible. We may replace \(a\) by \(ab\) in (1) as their actions agree on \(C_b\). The product of differences then has leading term \(fp\omega\) of degree four, nonzero since multiplication by \(\omega\) identifies the four-space \(R_0\) with its third exterior power. Formula (6) gives rank at least two, contradicting (3).

We have proved that the only further case besides (5) is
\[
        r=4,\quad b=n_f(c)s(p,p'),\qquad
                       a\ \text{or }ab=s(f,p)                         \tag{8}
\]
with \(p,p'\) a basis of \(R_0\). The spin difference of the \(b\) in (8) has rank sixteen. Indeed (4) has leading degree-one difference \(f C_c\), with rank at least \(2^{3-2}2^{6-3}=16\) by (6), which is the maximum for an involution.

## 4. Using both lifts

Suppose \(a,b\) satisfy (1) and also
\[
                       \operatorname{rank}(\rho(a)-1)|_{C_{ab}}\le1 .   \tag{9}
\]
Here \(b\ne1,a\). We have just seen that \(b,ab\) must both be of the nonsingular linear restriction types in (5) or (8), since the test of §2 applies to either. In particular if (8) occurs then \(a=s(f,p)\), because \(ab\) cannot be a singular shear. The same holds with \(b,ab\) reversed. Hence \(a\) is either a plane shear or \(n_f(d)\) with \(Q(d)=1\).

Two consequences will be used.

* If \(a=n_f(d)\) with \(Q(d)=1\), then every \(b\) satisfying both tests has the form \(n_f(c)\) with \(Q(c)=Q(c+d)=1\), so \((c,d)=1\). Indeed (8) cannot occur and (5) at \(b\) gives the same \(f\), the unique singular line of the difference space of \(a\).
* If \(a=s(f,p)\) on the plane \(T\), then every such \(b\) lies in the stabilizer of \(T\) and is trivial on \(T^\perp/T\). In (5) the common center of the two additions is in \(T\), and the assertion follows from the addition formula. In (8) the factors of \(b\) are an addition with center \(f\) and a shear on a plane containing \(p\). Both act trivially on the indicated quotient.

## 5. Fixed roots in an extraspecial core

Suppose two different root components \(\alpha,\beta\) have roots \(y\in\alpha,z\in\beta\) central in a Sylow 2-subgroup \(S\) of \(N_\alpha\cap N_\beta\), where \(N_\alpha,N_\beta\) denote the respective stabilizers. As in [TenFusion (5)](TenFusion.md),
\[
        A=C_{Q_y}(z)=S\cap Q_y=Q_y\cap N_\beta,\qquad
        B=C_{Q_z}(y)=S\cap Q_z=Q_z\cap N_\alpha .                        \tag{10}
\]
Indeed each indicated last group is normalized by \(S\), and lies in the stabilizer intersection because the whole core belongs to its own component stabilizer. The Sylow condition puts it into \(S\), where both roots are central.

Let \(a=\pi_z(y)\), an involution since \(y\notin Q_z\). For each root \(u\in A-\langle y\rangle\), both \(u,uy\) are roots in \(\alpha\). Thus \(b=\pi_z(u)\) is an involution distinct from \(a\), commuting with it. We have
\[
                           C_{Q_z}(u),\, C_{Q_z}(uy)\le B
\]
since the centralizers of these roots preserve \(\alpha\). The image of each indicated centralizer has codimension at most one in its corresponding spin fixed space, by the binary functional detecting the sign on the two lifts. Equation (10) now gives both (1) and (9).

There are always three such roots \(u_1,u_2,u_1u_2\) with linearly independent first two vectors at \(y\). Indeed \(\pi_y(z)\) fixes some class vector \(v\) by odd size. On \(X_v/\langle v\rangle=\bigwedge^2 A_0\) it acts by a linear transformation of a six-space \(A_0\) of order at most two, using the dual coordinates if needed. There is a pointwise fixed three-space in \(A_0\). Its second exterior power has dimension three and all nonzero vectors of rank two. The preimage of that power in \(X_v\) has dimension four, with every nonzero member a class vector by HalfSpin §1. The action there adds multiples of \(v\), so its fixed space has dimension at least three. The lift sign for \(z\) cuts this by at most one. The two independent vectors of a remaining plane give the required lifts since the plane is totally singular.

If \(a=n_f(d)\) with \(Q(d)=1\), the first consequence in §4 requires each of the three parameters \(c_1,c_2,c_1+c_2\) corresponding to these roots to pair to one with \(d\). This is impossible by linearity. Hence \(a\) is a plane shear, and by the symmetric argument \(\pi_y(z)\) is also a plane shear.

## 6. Size contradiction

At \(y\), take \(\pi_y(z)=s(e_1,e_2)\) in the coordinate insertion block. We can use this basis with the chosen spin parity because the shear planes are transitive under the even group by SpinModels §3. In \(V_y\) the spin difference is multiplication by \(e_1e_2\). Write \(W\) for its image, of dimension eight, and \(F=W^\perp\) for its fixed space of dimension 24. The space \(W\) consists of the monomials with both first indices and their sums, while \(F\) consists of those with at least one. We have \(W\le A/\langle y\rangle\). In fact the sign of \(z\) on a vector in the image of a difference is the original norm of that difference. If \(l\in Q_y\), then \([l,z]^z=[l,z]^{-1}\), so the sign on its vector is given by its square. Here \(W\) is totally singular for that norm by the marked rank-two parameter of HalfSpin and Tensor §3.

The class vectors in \(A/\langle y\rangle\) span at least 22 dimensions. To see this, the eight basis monomials of \(W\) are pure. The other two summands of \(F\) are \(e_1\) and \(e_2\) times the residual odd spin space on four positions. In each, all nonzero singular vectors for the residual hyperbolic eight-dimensional form are pure. Here is an elementary check. In the odd exterior space of a four-space write a vector as \(p+r\) of degrees one and three, and use norm \(pr\) in the volume coordinate. If this vanishes with \(p\ne0\), then \(r=p t\) for a bivector \(t\), by taking \(p\) for the first basis vector. Multiplication by the upper spin shear of parameter \(t\) sends \(p\) to \(p+r\), since the remaining terms have degree at least five. A pure degree-three product is decomposable in dimension four by volume duality. Thus after adjoining the single first index these nonzero vectors are obtained from pure monomials by linear changes and spin shears, as claimed. A hyperplane of a nonsingular hyperbolic eight-space is spanned by its singular vectors. It contains a hyperbolic pair since its polar rank is at least six and an anisotropic nonsingular part has dimension at most two. Split off one pair and adjust norms in its complement by adding both members. Therefore in each eight-space even after imposing the one lift sign at least seven dimensions are spanned by class vectors. This gives \(8+7+7=22\).

Put \(K_0=Q_y\cap Q_z\). It contains neither center and is elementary by the two different centers. It centralizes \(A\), since \(A\le M_z\) and commutators with \(K_0\) lie in \(Q_z\cap\langle y\rangle=1\). Its image at \(y\) thus belongs to \((A/\langle y\rangle)^\perp\), a space containing \(W\) with at most one more dimension. Its intersection with \(W\) has dimension at most two. Indeed \(W\cap\mathcal O_y\) consists of the nonzero zeros of the second nonsingular quadratic form by [Movement (4)](Movement.md) for this marked parameter. The image of \(K_0\) contains no class vector since a root in the two cores would join the components. A binary subspace with every nonzero vector nonsingular has dimension at most two by testing three independent vectors and their sums. Thus \(\dim K_0\le3\).

It follows that the subgroup generated by all roots in \(A\) has image of order at least \(2^{23-3}=2^{20}\) in \(\Gamma_z\), using also the center \(y\). Yet by §4 this image is a 2-subgroup stabilizing the natural shear plane of \(a\) and acting trivially on its perpendicular quotient. Such a group has order at most \(2^{18}\). Its action on the plane has order at most two in \(\mathrm{GL}_2(2)\). In the kernel, the action on the residual eight-space adds two binary linear functionals with values in the plane, giving at most \(2^{16}\) choices, and after these are removed just an alternating matrix of size two remains, giving at most two choices. This is the same kernel computation as in §3.1. The contradiction proves impossibility of (10).

Finally the construction in TenFusion §4 shows that if a root belongs to another component stabilizer then some such \(S,y,z\) exist. That construction uses odd component sizes, which follow here as there from the Sylow property of each marked centralizer. We have therefore proved that every component stabilizer contains precisely its own roots. The argument of TenFusion §5 now gives connectivity, using characteristic two type at a nontrivial Sylow intersection and the existence of singular nonclass vectors in \(Q_y/\langle y\rangle\), here the rank-four residues of HalfSpin §1. This proves the theorem.

## 7. Checks

The first fixed-space constraint is too weak by itself. For example all \(n_f(c)\) with \(Q(c)=1\) have fixed space \(V_{\langle f\rangle}\). The second constraint uses the other lift \(uy\), and even together they permit (5). The line of three roots and the size comparison in §§5–6 remove the two remaining configurations. The leading degree computation in §3.2 has a separate full-degree check for the three-dimensional singular kernel. Applying the complementary-monomial count with an empty complement there would give a false parity inference.

Principal inputs are [HalfSpin](HalfSpin.md), SHA-256 **AE6A09E5C95D6B519225AC2021B9F63E2F0FB0482DB8A5E28C471908AB7CC62A**, and [TenFusion](TenFusion.md), **CF788418F197810BFAFCBE908978B4962962171BDA519E6D3FE8B44E8B37CF63**.
