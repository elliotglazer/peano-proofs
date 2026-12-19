# Opposite roots and a complement in each centralizer

Assume one of the width-ten rows of [Bridge](Bridge.md), with the conclusions of [TenLayer](TenLayer.md). We work in the ambient group \(G\). Call the members of \(\mathcal X=x^G\) roots, and write \(a\sim b\) for distinct roots with \(a\in Q_b\), equivalently \(b\in Q_a\) by [Mutual](../../B8/Mutual.md). The third root of this line is \(ab\). Use right conjugation \(a^g=g^{-1}ag\), with matrix actions on the left as in [Commuting](Commuting.md).

Call the pair of roots \(x,d\) opposite if there are roots \(y,z\) such that
\[
       x\sim y\sim z\sim d,\qquad [x,z]=y,\qquad[d,y]=z .                \tag{1}
\]
This definition only uses the indicated witnesses. No assertion about arbitrary pairs of roots of product order three is needed here.

**Theorem.** Opposite pairs exist and form one orbit. For each such pair,
\[
 \begin{gathered}
          |xd|=3,\qquad
          \pi_x:C_G(x,d)\ \xrightarrow{\ \sim\ }\ \Gamma_x=M_x/Q_x,\\
          M_x=Q_x\rtimes C_G(x,d).
 \end{gathered}                                                          \tag{2}
\]
The group \(Q_x\) acts regularly on the opposites of \(x\). Each vector of \(\mathcal O_x\) has a unique lift \(y\) occurring in (1) for this fixed \(x,d\). The corresponding \(z\) is \(y^{dx}\).

We first obtain a subgroup of the centralizer mapping onto a full point stabilizer. The subsequent step, moving that point, uses the root geometry in a third centralizer. In particular the splitting in (2) is a conclusion.

## 1. The ordered quadruple

Fix \(y\sim z\) and put
\[
  T=\langle y,z\rangle,\quad K=Q_y\cap Q_z,\quad
  A=C_{Q_y}(z),\quad B=C_{Q_z}(y),\quad R=AB,\quad C=C_G(y,z).
\]
Then \(K\) is elementary of rank \(w+1\), \(A,B\) are normal in \(C\), and \(R\) is a 2-group of order \(2^{3w-1}\), where \(w=10\). In \(\Gamma_y\), let \(v\) denote the vector of \(z\). Recall from Commuting §1 that \(C\) maps onto \((\Gamma_y)_v\) with kernel \(A\) and \(R\) maps onto \(D_v\). Thus
\[
                C/R=H\simeq(\Gamma_y)_v/D_v .
\]
Its action on \(K/T=E_v\) is that of [Ten](Ten.md), dual to the point group. Its actions on \(B/K\) and \(A/K\) are the dual action to that on \(K/T\), by the two extraspecial pairings. Neither representation has a fixed nonzero vector, by transitivity on each nonzero rank with more than one member. Also \(Z(H)=1\). In plus type an interchange does not commute with the two independent linear factors, and their centers are trivial. In minus type use the faithful action on the 21 projective points. The subgroup \(\mathrm{PSL}_3(4)\) is doubly transitive there by choosing two basis vectors and correcting the determinant on a third, so its centralizer on those points is trivial.

There are \(2^w\) choices for \(x\) and independently \(2^w\) for \(d\) in (1), by [TenOrbit](TenOrbit.md) at \(y,z\), counting both lifts. The group \(R\) acts transitively on these pairs. On the vectors of \(x\) at \(y\), \(B\) acts through the regular group \(D_v\) and \(A\) trivially. The roles reverse on the vectors of \(d\) at \(z\). The two remaining choices of lifts can be toggled independently, by \(z\) at \(x\) and \(y\) at \(d\). This also proves global transitivity on quadruples, since ordered adjacent pairs are transitive by the class orbit and lift toggles.

Put
\[
                J=C_G(x,y,z,d),\qquad P=J\cap R .
\]
Then \(J/P\simeq H\), and \(P=C_K(x,d)\) is elementary of rank \(w-1\) projecting isomorphically onto \(K/T\). Indeed a stabilizer in \(R\) lies in both \(A,B\) by regularity on the two sets of dual vectors. Its order follows from transitivity, and its intersection with \(T\) is trivial by the two toggles.

The elements \(x,d\) act by two different transpositions on \(T^\#\), so normalize \(C\). For \(c\in C\) we have \(c^{-1}c^x\in Q_y\cap C=A\) since \(x\in Q_y\), and similarly \(c^{-1}c^d\in B\). Hence \(x,d\) normalize \(R\) and induce the identity on \(C/R\). The element \(h=(xd)^3\) belongs to \(C\) and maps into \(Z(H)=1\). It is therefore in \(R\) and is centralized by \(J\). The latter has no nonzero fixed vector on the two summands of \(R/K=A/K\oplus B/K\), nor on \(K/T\). Thus \(h\in T\). Since \(h\) centralizes \(xd\), which acts without nonzero fixed vector there, \(h=1\). We have \(\langle x,d\rangle\simeq S_3\) with its natural action on \(T\).

## 2. Injection and the point stabilizer

We claim that \(\pi_x\) maps \(J\) isomorphically onto the stabilizer of the vector \(p\) of \(y\) in \(\Gamma_x\). For injectivity take \(g\in J\cap Q_x\). Its image in \(\Gamma_y\) lies in the point group at the vector of \(x\) and fixes the dual vector of \(z\). Hence \(g\in Q_y\) by freeness. We now have \(g\in J\cap A\le P\), so \(g\in Q_x\cap Q_y\cap Q_z=\langle y\rangle\) by [Opposites](Opposites.md) at \(y\). As \(d\) does not centralize \(y\), \(g=1\). The orders coincide by §1 and the conjugacy of adjacent pairs, proving the claim. In particular \(P\) maps to \(D_p\), since \(P\le Q_y\) and its order is \(2^{w-1}\).

Write \(S=C_G(x,d)\). Then
\[
                     S\cap Q_x=1,\qquad
                     (\Gamma_x)_p\le\pi_x(S).                          \tag{3}
\]
Indeed \(S\cap Q_x\) misses \(x\) and its image in \(V_x\) is invariant under \(D_p\). If nontrivial, it contains \(p\) by parity and the unique fixed line of \(D_p\) from [Shears](Shears.md). Neither lift centralizes \(d\). For \(y\) this is (1), and for \(yx\) the product \(yxd\) has order three, since \(xd\) cycles the three nonidentity members of \(T\) and their product is one. Here \(yx\ne d\) as their commutation with \(x\) differs. This proves (3).

The action of \(\Gamma_x\) on \(\mathcal O_x\) is primitive. It suffices to use the simple subgroup in TenLayer. The stabilizer of its coordinate three-space \(A_0\) is transitive on the other three-spaces of any fixed intersection dimension \(i\) with \(A_0\). In plus type use independent bases of \(A_0\) and the opposite three-space \(B_0\), then remove the graph map. In minus type use precisely the stabilizer calculation of TenLayer §3. For any \(i<3\), two members of that orbit meet in dimension two. Take the space with the first \(i\) basis vectors of \(A_0\) and last \(3-i\) of \(B_0\), then add \(a_{i+1}\) to \(b_{i+1}\). Thus a nontrivial invariant equivalence relation identifies some pair meeting in dimension two and hence all such pairs. This graph is connected, as the coordinate interchanges above give a path from \(A_0\) to each orbit representative. Consequently a subgroup in (3) moving \(p\) is the whole group, since its orbit of \(p\) would otherwise be a proper nontrivial block.

## 3. A third centralizer

View \(P\) inside \(Q_y\). Its vectors are precisely the points of \(X_v\cap u^\perp\) including zero, where \(u\) is the vector of \(x\) and \((u,v)=1\) in \(V_y\). This follows by commuting with \(x\) and the isomorphism \(P\to K/T\). In these coordinates take a rank-one member \(a\in P\), meaning that its vector in this nine-space has rank one. It is a root by TenOrbit. Thus \(y,z\in Q_a\) by mutuality. We now work in \(M_a\).

The images \(\bar x,\bar d\) in \(\Gamma_a\) are rank-one transvections in the natural six-space model of its simple subgroup. For \(\bar x\) observe that \(x\in C_{Q_y}(a)\). Its image in the point group at \(y\) in \(\Gamma_a\) is the functional on \((Q_y\cap Q_a)/\langle y,a\rangle\) defined by commutation in \(Q_y\). At \(y\) this is exactly the fiber parameter of \(x\) at the vector of \(a\). That parameter is nonzero because \(x\) does not commute with \(z\in Q_y\cap Q_a\). By TenOrbit it has rank one in the coordinates on the dual of this common nine-space. To check agreement of the ranks at \(y,a\), the class residues in the common space are the same on both sides. They are exactly the rank-one residues in both descriptions, since the four lifts of each such residue in \(Q_y\cap Q_a\) are roots by the two independent toggles. The evaluation counts of TenLayer §1 recover the dual rank from this set. Consequently \(\bar x\) is the image of a rank-one matrix in the upper unipotent group of TenLayer (3), a transvection. The same argument at \(z,a\) applies to \(\bar d\).

On the plane spanned by the vectors of \(y,z\) in \(V_a\), \(\bar x,\bar d\) act as distinct transpositions, so their product has order three. In the natural six-space the two transvections act on a common two-space \(B_1\) as the natural \(S_3\) and fix a complementary four-space \(B_2\) pointwise. In plus type a product of two transvections has order three only if both cross evaluations of the defining functionals on the two center vectors are one. Otherwise their product is unipotent by simultaneous triangularization, for one center line is then fixed by both. With both cross evaluations one, take the span of the centers and the intersection of the axes. In the Hermitian case the two centers are singular lines with nonzero pairing, since perpendicular centers commute. Use their nonsingular span and its perpendicular. After normalizing the pairing to one, the two transvections are the binary elementary additions on those lines, since the only nonzero scalar fixed by conjugation is one. These arguments use the actual rank-one lifts from TenLayer, and scalar projectivization does not affect the exterior cube.

Put \(g=xd\) and \(U=C_{V_a}(\bar g)\). Over the coefficient field of the natural space the fixed part on the exterior cube is
\[
             \bigwedge^3 B_2\ \oplus\
                    \bigl(\bigwedge^2 B_1\bigr)\otimes B_2 .
\]
Indeed the other summand is \(B_1\otimes\bigwedge^2 B_2\), with no fixed vector for the three-cycle. Thus \(U\) has binary dimension eight and \(x,d\) act trivially there, since ranks are unchanged on extending scalars and TenLayer gives a binary form spanning the exterior cube. The original polar form is nonsingular on \(U\), by perpendicularity to the image of \(\bar g-1\) and averaging over the odd-order group.

## 4. Vanishing of the lift obstruction

The group \(D=C_{Q_a}(g)\) maps onto \(U\) with kernel \(\langle a\rangle\). In fact conjugation by \(g\) fixes the two lifts of each fixed vector individually since its order is odd. As \(x\) normalizes \(D\) and acts trivially on \(U\), there is a linear functional
\[
                   \lambda:U\to\mathbf F_2,\qquad
                   b^x=b\,a^{\lambda(\bar b)}\quad(b\in D).              \tag{4}
\]
It is invariant under \(J_a=C_J(a)\). We claim \(U\) has no nonzero invariant functional for this group.

Consider the totally singular subspace
\[
                         U_0=(P\cap Q_a)/\langle a\rangle\le U .
\]
It is totally singular since \(P\) is elementary. We verify that it is a four-space with neither nonzero fixed vectors nor invariant linear functionals. Return to \(V_y\) with \(v,u\) opposite and choose the coordinates of TenLayer §2, so \(v=a_1a_2a_3\), \(u=b_1b_2b_3\) there. The vector \(a'\) of \(a\) can be taken to be \(a_2a_3 b_1\), corresponding to \(e_{11}\) in \(E_v\), by the linear subgroup of \(J/P\). In the six-space the three-spaces for \(v,a'\) are
\[
                 \langle a_1,a_2,a_3\rangle,\qquad
                 \langle b_1,a_2,a_3\rangle .
\]
Their point groups consist of the shears with image of the difference inside the three-space and kernel of the difference containing it, with the additional unitary condition in minus type. This is (3) of TenLayer and transitivity there. A shear in \(D_v\) is therefore also in \(D_{a'}\) exactly when its parameter is supported on the lower two-by-two block. In the projective case equality of two such unipotent matrices up to scalar is actual equality since their eigenvalues are one.

By [Lift (1)](Lift.md), the annihilator of this common group in \(E_v\) is \((X_v\cap X_{a'})/\langle v\rangle\). It consists of the first row and column. The isomorphism \(P\to K/T\) takes \(P\cap Q_a\) to this annihilator, since \(y,z\in Q_a\) and the condition on a representative in \(K\) is precisely membership in \(X_{a'}\) at \(y\). Thus \(U_0\) is this five-space modulo the line \(e_{11}\). The stabilizer \(J_a\) induces the full stabilizer of this rank-one vector in \(J/P\), since \(P\to K/T\) is equivariant and bijective. In plus type this includes the two independent linear two-groups \(\mathrm{GL}_2(2)\) on the two remaining row and column pairs. In minus type it includes \(\mathrm{SL}_2(4)\) on a two-space over \(\mathbf F_4\), given by the off-diagonal entries in that column or their conjugates. Both descriptions have no fixed vector or invariant functional except zero, by linear transitivity on the nonzero columns and also on the duals. For the binary dual of the latter use the field trace pairing.

It follows that \(U_0\) is its own perpendicular in \(U\) and \(U/U_0\simeq U_0^*\). This proves the claim and makes (4) zero. In particular \(x,d\) centralize \(D\) elementwise. A dimension count on \(V_a\) alone would not have sufficed for this conclusion.

## 5. Moving the point

Inside the natural group of \(\Gamma_a\) take the subgroup acting trivially on \(B_1\) and by \(\mathrm{SL}_4(2)\) or \(\mathrm{SU}_4(2)\) on \(B_2\). It centralizes \(\bar x,\bar d\). Some odd-order member moves the vector of \(y\) in \(V_a\). Indeed this vector is nonzero and lies in \(B_1\otimes\bigwedge^2 B_2\), since its three translates under \(g\) sum to zero. In minus type the diagonal determinant-one phases in an orthonormal basis of \(B_2\) have no fixed vectors on its exterior square. For each pair of basis indices use a nonidentity phase on one index and its inverse on an index outside the pair. In plus type the subgroup generated by the odd-order elements contains all elementary additions. For example it is nontrivial and normal in the simple group \(\mathrm{GL}_4(2)\), whose simplicity follows by the transitive additions argument of [Grassmann §4](Grassmann.md) in dimension four. A bivector fixed by every elementary addition has all coefficients zero, by adding a fresh index to one member of each pair. Thus odd-order elements cannot all fix this vector in either type.

Choose one such element \(b_0\in\Gamma_a\). It has a lift \(b\in M_a\) centralizing \(g\) and of odd order. For this, start with any lift. The conjugate of \(g\) has the same image as \(g\), so conjugate it back using \(Q_a\) by Sylow conjugacy in \(Q_a\langle g\rangle\). This restores the element itself since the two generators have different images. Kill the 2-part of the resulting lift by a power congruent to one modulo \(|b_0|\), which is possible since the kernel is a 2-group.

Now \(x^b=x c\) for \(c\in Q_a\), and \(c\in D\) since \(x,x^b\) both invert \(g\). The two involutions centralize \(D\) by §4 and \(b\in C_G(g)\cap M_a\). Hence \(c\in Z(D)=\langle a\rangle\) by nonsingularity on \(U\). As \(b\) fixes \(a\) and has odd order this forces \(c=1\). Thus \(b\in S\). It moves the vector of \(y\) at \(a\), so \(y^b\ne y\). Also \(y^b\in Q_a\) and \(yx\notin Q_a\) since \(\bar x\ne1\). It follows that \(\pi_x(b)\) moves \(p\). By §2 we have proved the isomorphism in (2).

## 6. The opposite orbit

Global transitivity on (1) gives transitivity of \(M_x\) on its opposites. Now \(S\) maps onto \(\Gamma_x\), so \(Q_x\) is transitive and it acts freely by (3). For the fixed pair \(x,d\), \(S\) is transitive on the possible intermediate pairs \(y,z\), again by §1. Their stabilizer \(J\) maps to exactly \((\Gamma_x)_p\). Thus they project bijectively to \(\mathcal O_x\) by \(y\mapsto p\). Finally \(y^{dx}=z\) follows from \(y^d=yz,\ z^x=zy\). This proves the theorem.

The principal input [TenLayer](TenLayer.md) has SHA-256 **3D9015D60D806F21F2BFFC41F1491C1A18702FF7FED9478FE6E9A95837F3D638**. The quotient by \(R\) in §1 precedes the proof that \(xd\) has order three. One cannot assume that the cube already centralizes \(x,d\) at that stage. The additional splitting in (2) is proved at the level of actual elements, and §5 requires odd-order lifts only for a point-moving subgroup, with no assertion of a splitting for its whole preimage in \(M_a\).
