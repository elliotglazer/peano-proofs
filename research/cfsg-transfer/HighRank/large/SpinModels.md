# The two binary orthogonal entries of the index

**Proposition.** Let \(E\) be a nonsingular binary quadratic space of dimension \(2r\), \(r\ge4\). The group \(\Omega(E)\) of even products of symmetries is isomorphic to the exact tag-two output at \((4,r,2,1)\) in plus type and \((5,r,2,1)\) in minus type. The comparison is uniform in \(r\) in \(I\Sigma _1\), using the [integral equation construction](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/releases/cfsg-v2.0.0/cfsg.tex#L1993-L2002) of v2. No assertion that all fixed points arise from fixed words is needed.

This applies in [OrthogonalClosure](OrthogonalClosure.md) with \(2r=w+4\). We use the precise [arrows, torus and graph operation](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/releases/cfsg-v2.0.0/cfsg.tex#L4138-L4197) and the [derived-then-center convention](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/releases/cfsg-v2.0.0/cfsg.tex#L471-L495).

## 1. A natural action on the full carrier

Use the integral exterior basis indexed by subsets of \(\{0,\ldots,r-1\}\). Let \(c(e_i)\) insert \(i\), and let \(c(f_i)\) delete \(i\), when possible, giving zero otherwise. The sign is \((-1)\) to the number of earlier occupied positions. Extend linearly on the free module with basis \(e_i,f_i\) and form
\[
              Q(a,b)=\sum_i a_i b_i,\qquad (u,v)=Q(u+v)-Q(u)-Q(v).
\]
Composing two operations in opposite orders gives opposite signs at distinct positions. At a single position exactly one insertion-deletion order works. Consequently
\[
  c(u)^2=Q(u)1,\qquad c(u)c(v)+c(v)c(u)=(u,v)1.
\]
The span of these operators is a direct summand as an additive module. Read insertion coordinates from the empty column at singleton rows and deletion coordinates from singleton columns at the empty row. This recovery works after arbitrary scalar extension.

Each node and opposite node in the specification has the form \(1+t c(u)c(v)\) for distinct perpendicular singular coordinate vectors. For adjacent replacement use \(e_j,f_{j+1}\), for paired insertion \(e_{r-2},e_{r-1}\), and for the transposes reverse the order and interchange the two kinds of coordinate. The signs on the two successive operations cancel in every allowed column. Conjugation sends \(c(z)\) to
\[
             c\bigl(z+t((v,z)u-(u,z)v)\bigr).                       \tag{1}
\]
In fact \(N=c(u)c(v)\) has square zero, its commutator with \(c(z)\) is the indicated difference divided formally by the parameter, and \(Nc(z)N=0\). A torus generator multiplies each insertion by a fixed monomial and its deletion by the inverse monomial. This follows from taking the ratio of weights of subsets differing by that bit. The constant term in the fork weight cancels.

Thus preservation of the span under conjugation holds on the **entire** carrier cut out by the integral equations. To see this directly, express conjugation by the variable matrix using the adjugate and the reciprocal determinant coordinate. Subtract the linear combination reconstructed by the indicated coordinate readings and impose vanishing entrywise for every basis operator. Do this also for conjugation by the inverse. These polynomials generate a Hopf ideal in the coordinate ring of the general linear group. The counit kills them and inversion interchanges the two lists. For products apply the two universal conjugations successively modulo the corresponding two lists in the two tensor factors. The error after the second conjugation is zero, proving the coproduct condition. All specified generators kill this ideal by (1) and the torus calculation. Hence it is contained in the largest such ideal used in v2. Conversely every specialized product of the given generators belongs to the carrier, by the coproduct equations. These statements continue to hold on reduction at two.

The induced action on the coordinate space is an invertible isometry by the square formula. Its kernel is scalar. Indeed the products of insertion and deletion in the two orders are the projections to presence and absence of the bit. Joint commuting with these projections forces a diagonal matrix, and commuting with each insertion makes adjacent entries equal on the subset graph.

## 2. Rationality and the two signs

Work now over \(K=\mathbf F_2\) for the split row and \(K=\mathbf F_4\) for the twisted row. In the twisted row the graph operator in characteristic two toggles the last bit. It interchanges the last insertion and deletion and fixes the other basis operators under conjugation. Thus the action on the coordinate space commutes with entrywise squaring followed by interchange of \(e_{r-1}\) and \(f_{r-1}\) for each fixed matrix. In the split row take the identity operation. Write \(E_0\) for the space of fixed vectors. In the twisted case the last pair has coordinates \((a,a^2)\), \(a\in K\), and norm \(a^3\), giving an anisotropic binary plane. The other pairs are hyperbolic over \(\mathbf F_2\). The fixed vectors span over \(K\), as is seen on the last pair by taking \(a=1\) and a primitive cube root of unity. Hence restriction still has scalar kernel, which is actually trivial since the only fixed invertible scalar is one in either row.

Write \(H\) for the full fixed carrier. We have embedded \(H\) into \(O(E_0)\). The space \(E\) of the proposition is identified with \(E_0\) by successively splitting hyperbolic pairs, ending with the anisotropic plane precisely in minus type. A singular vector admits a singular dual by adding that vector to a chosen polar dual if necessary. A binary space with no nonzero singular vector has dimension at most two, since three independent vectors and their pair sums could then all have norm one only if their triple sum had norm zero.

## 3. A fixed lift of every singular plane

Over \(K\) the specified node words act transitively on ordered independent pairs of perpendicular singular vectors. Here are the elimination details. On the first \(r\) coordinates all special linear elementary additions occur, with inverse transpose on the second \(r\). Indeed (1) supplies adjacent elementary additions in both directions, which give the adjacent interchanges in characteristic two by three additions. Permuting coordinates yields all elementary additions. They take any nonzero column to the first coordinate vector. A nonzero pivot can be normalized using a second position by adding a multiple to make a second entry one, clearing the original entry and interchanging. The paired fork and its opposite, conjugated by permutations, give
\[
       (a,b)\mapsto(a,b+t(E_{ij}+E_{ji})a),
       \qquad
       (a,b)\mapsto(a+t(E_{ij}+E_{ji})b,b)
\]
for all distinct \(i,j\). If the first half is zero, make it nonzero using the second operation. Reduce it to \(e_0\) by the elementary additions. The first entry of the second half is now zero by singularity. Clear the other entries by the first operation with \(i=0\). After aligning this first vector, the second has zero \(f_0\) coefficient. Its projection on the remaining pairs is nonzero singular. The same elimination on just those pairs gives \(e_1+\lambda e_0\), and one more elementary addition fixing \(e_0\) clears \(\lambda\).

Therefore for any independent perpendicular singular \(u,v\in E_0\) the element
\[
                              1+c(u)c(v)
\]
is an actual word over \(K\), obtained by conjugation of the paired fork with parameter one. The pair is also independent over \(K\) by the fixed basis above. Both operators are fixed individually by the required graph and field operation, so their displayed product with identity added belongs to \(H\). By (1) its image is the plane shear \(s(u,v)z=z+(v,z)u+(u,z)v\). This rationality argument applies to the resulting matrix even if the conjugating word is moved.

## 4. The derived group

For clarity, these plane shears are exactly a generating set for \(\Omega(E_0)\). By [Tori §4](../../B8/Tori.md) the symmetries at norm-one vectors generate \(O(E_0)\), and parity of the difference rank distinguishes the two cosets, so the shears of rank two belong to \(\Omega(E_0)\). At a singular \(u\) the maps
\[
       z\mapsto z+(u,z)a+\bigl((a,z)+Q(a)(u,z)\bigr)u,\qquad a\in u^\perp,
\]
multiply by addition of parameters and depend only on \(a\bmod\langle u\rangle\). They are generated by singular parameters since the nonsingular quotient of dimension \(2r-2\) contains a hyperbolic pair and is spanned by singular vectors. For the last assertion a vector of norm one perpendicular to the pair becomes singular on adding both members. For perpendicular distinct norm-one vectors \(a,b\) their symmetries have product the displayed map at \(u=a+b\) with parameter \(a\). For a dual pair of norm-one vectors insert twice the symmetry at a norm-one vector perpendicular to both, available in their nonsingular complement. This proves generation by the plane shears.

Every \(s(u,v)\) is a commutator of two such shears. Choose a hyperbolic pair \(c,d\) perpendicular to \(u,v\) by using the nonsingular quotient of \(\langle u,v\rangle^\perp\) of dimension \(2r-4\ge4\) by the plane, lifting both vectors. In the commutator of \(s(u,c),s(d,v)\) only the cross pairing \((c,d)=1\) contributes, giving \(s(u,v)\) by multiplication. Hence \(H'\) maps onto \(\Omega(E_0)\) and into it by parity. The center of this image is trivial. It preserves the difference space of every shear, hence each singular plane and each singular line as an intersection of two planes. The nonzero vectors on these lines span \(E_0\), and the field has just one nonzero scalar. Therefore \(H'/Z(H')\) has the required isomorphism.

All coordinate recoveries, finite-word constructions and table maps use primitive recursive lists. The integral ideal comparison used only products, inversion and the specified maximality result. The inverse of the finite isomorphism, if needed to label the given group by the computed quotient, is found by search in the fixed carrier. The index bounds of v2 hold by its index theorem, or directly here since even the different planes through one singular point give at least \(r\) distinct shears. In the smallest minus case \(r=4\), a totally singular three-space through the point gives three planes and a hyperbolic partner in the residual space gives a fourth. No split assumption on the binary space was made in the last step.
