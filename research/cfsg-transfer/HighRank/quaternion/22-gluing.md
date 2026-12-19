# Aligning the four sets of coordinates

Use [21-triangles](21-triangles.md), in particular \(q>5\). Let \(F\) be the entry field and \(T_1\) the cyclic group of possible determinants in [18-models, §1](18-models.md), of order \(a=q-\epsilon\). In the determinant-one group \(L_4(q)\) use the coordinate subgroups \(L_{ij}\cong L_2(q)\) and \(L_{ijk}\cong L_3(q)\) on the indicated indices. Use the notation
\[
                     h_{ij}(b)=\operatorname{diag}(b,b^{-1})
                    \quad\text{on the ordered pair }i,j
                       \quad(b\in T_1).
\]
Write \(s_{ij}\) for the standard signed interchange on this ordered pair with matrix \(\left(\begin{smallmatrix}0&1\\-1&0\end{smallmatrix}\right)\). All these matrices are in the corresponding groups, in both signs.

## 1. Aligning the two adjacent triangles

For each triangle we have an isomorphism onto its subgroup of \(G\) matching the coordinate subgroups \(L_{ij}\) with \(F_{ij}\) and the diagonal tori with \(R_{ij}\). An automorphism on a common rank-one group preserving the stated torus extends to an automorphism of either triangle preserving all three coordinate groups and all three tori.

Indeed an automorphism of the special linear two-dimensional group is determined by its action on the projective quotient, by perfectness. By Part III, r08:automorphisms, the latter is projective semilinear. In the special linear model the entrywise field powers supply the field image. The same is true in the unitary model since the change to the linear model is by a basis change over \(\mathbb F_{q^2}\). Conjugating the entrywise \(p\)-power operation by that basis change gives the \(p\)-power operation on the linear model followed by a matrix conjugation over the extension. Such a matrix, when it normalizes the special linear group over \(\mathbb F_q\), is scalar times a matrix over \(\mathbb F_q\). To see this, applying the \(q\)-power operation changes it by a matrix centralizing the entire special linear group, hence scalar. Normalize one nonzero entry to one. Thus in either sign we may remove the field image by a common entrywise field operation on the triangle.

The remaining cyclic projective torus has order \(a\), containing the image of the given special linear torus of order \(a/2\). In the preserving linear projective group the normalizer of the latter is the preserving torus extended by interchange of its two eigenlines, since \(a/2>2\). In the displayed plane model these operations are induced by diagonal matrices with entries in \(T_1\), and by \(s_{ij}\). The diagonal matrices give the full preserving torus by the order \(a\) of their possible ratios. Their induced action is projective linear also in the unitary case, by the same matrix-normalization test. Inversion on the torus can be implemented by the inverse transpose on the full triangle, since on its determinant-one plane subgroup inverse transpose agrees with conjugation by the signed interchange. Conjugation by a diagonal matrix in the full linear or unitary group extends to the triangle as well. This proves the extension assertion.

In particular an automorphism on a plane fixing its torus pointwise is induced just by a diagonal matrix there. For this assertion the field exponent vanishes because \(p^l\not\equiv\pm1\bmod a\) for \(0<l<f\), as in 20-tori. Hence in an adjacent triangle we can correct such an automorphism on a second plane while fixing the first plane pointwise, by rescaling the one new coordinate.

Choose the isomorphism on \(123\), then the one on \(234\) so that they agree on \(23\). In \(G\) write \(h_{ij}(b)\) and \(s_{ij}\) for the chosen images when unambiguous. We have, for \(b\in T_1\),
\[
       h_{13}(b)=h_{12}(b)h_{23}(b),\qquad
       h_{24}(b)=h_{23}(b)h_{34}(b).
\]

## 2. The remaining overlap

Choose the isomorphism on \(124\) agreeing on \(12\). Its coordinate group on \(24\) is already prescribed by \(234\). These two identifications agree on its torus. Indeed in the chosen coordinates from \(123,234\) we have
\[
             s_{12}h_{24}(b)s_{12}^{-1}
                      =h_{12}(b)h_{24}(b)
\]
because \(F_{12}\) centralizes \(F_{34}\). The corresponding formula in \(124\) has the same left side when its parameter on \(24\) is changed to the unique parameter representing the given element. Cancelling the common factor on the right and using injectivity on \(12\) shows equality of the parameters. Now the final assertion of §1 allows adjustment on \(24\) by scaling coordinate four, fixing \(12\).

Choose the map on \(134\) agreeing on \(34\). The identical argument with
\[
              s_{34}h_{13}(b)s_{34}^{-1}
                            =h_{13}(b)h_{34}(b)
\]
uses commutation with \(12\) and gives agreement on the torus of \(13\). Scaling coordinate one gives agreement on the whole group \(13\). Finally both choices on \(14\) agree exactly. Every element of the model group on \(14\) is obtained from one on \(23\) by conjugating with \(s_{12}\) and \(s_{34}\). The two orders of these conjugations use the two paths through \(13,24\), and the two operators commute in both groups. This proves full compatibility.

## 3. Paired groups and the torus

Let \(Y\le L_4(q)\times G\) be generated by the six paired copies of \(L_{ij}\), pairing a matrix with its chosen image. On any three indices the generated subgroup is the graph of the corresponding triangle isomorphism. Here the three plane groups generate the triangle. For the linear group this is elementary elimination. For the unitary group the following elementary reduction applies also to four indices.

Take a unit vector in the identity Hermitian form. If it has at least two nonzero coordinates, there is a pair of them whose sum of norms is nonzero. This is true immediately if only two occur, and otherwise three nonzero elements of a field of odd characteristic cannot be pairwise opposite. In that plane use a determinant-one isometry to make one of these coordinates zero, by extending a vector of the required nonzero norm to an orthogonal basis and adjusting determinant on the complement. Repeat and use a signed interchange and a diagonal plane matrix for the final coordinate. Thus the plane groups are transitive on unit vectors. The remaining stabilizer acts on the perpendicular space, giving generation by induction.

Consequently \(Y\) projects onto the native group. It projects onto \(G\) by [20-tori, §2](20-tori.md). We identify each paired group with its matrix model when speaking of parameters and actions inside a single triangle. The paired diagonal group is the graph on the full determinant-one diagonal torus. Indeed the three consecutive diagonal groups generate by \(h_{ij}(b)h_{jk}(b)=h_{ik}(b)\), commute by the triangles and opposite-pair commutation, and their three parameters are independent in the matrix group. In particular all paired diagonal elements have the expected action on each paired plane or triangle, by checking one diagonal and one plane at a time.

In what follows it suffices to show that \(Y\to L_4(q)\) has trivial kernel. For then \(G\) is a nonabelian simple quotient of \(L_4(q)\). The center maps to one, and [18-models, §3](18-models.md) gives simplicity after quotienting by that center. This yields \(G\cong L_4(q)/Z(L_4(q))\).

## 4. Linear comparison

In the linear case take the paired upper elementary groups \(X_{ij}\), \(i<j\), and the paired triangular group \(B\) they generate with the diagonal. Its projection to \({\rm SL}_4(q)\) is injective. To check the upper group use the usual filtration by the distance \(j-i\). The commutator of two generators is trivial or a single elementary entry of distance the sum of their distances, with the usual signed product parameter. For three indices this is in a paired triangle, and for four it is opposite-pair commutation. Thus the subgroup generated by distances at least \(h\) is normal in the upper group and is abelian modulo distances at least \(h+1\). Collecting in increasing distance gives at most \(q^6\) products, with at most one parameter for each position. The six positions are independent in the projected upper group, giving injectivity. The paired torus normalizes these groups and intersects the upper group trivially by projection.

The paired signed interchanges act by the ordinary monomial formulas on the plane groups and the torus by the same two- or three-index checks. Modulo the paired torus they satisfy the relations of the three adjacent transpositions of \(S_4\), including the length-three braid in each adjacent pair and commutation of the disjoint pair. To see the order bound without invoking a presentation theorem, with adjacent letters \(s_1,s_2,s_3\) move the largest index through the list. The subgroup on the first \(j-1\) letters has right coset representatives in the group on the first \(j\) letters
\[
          1,\quad s_j,\quad s_j s_{j-1},\ \ldots,\ s_j\cdots s_1 .
\]
For \(r_l=s_j\cdots s_l\), right multiplication by \(s_i\) gives \(s_i r_l\) if \(i<l-1\), \(r_{l-1}\) if \(i=l-1\), \(r_{l+1}\) if \(i=l\), and \(s_{i-1}r_l\) if \(i>l\), using one braid in the last case and \(r_{j+1}=1\). The bounds \(2,6,24\) follow, attained by projection onto permutations. Write \(n_w\) for a paired representative of a permutation.

The union of \(B n_w B\) contains \(Y\). Here the details are particularly short because all monomial conjugations on individual root groups are already paired. For a simple interchange \(s_i\), write \(B=X_{i,i+1} B_i\) with \(B_i\) generated by all other upper positions and the diagonal. This factorization follows by the simple entry homomorphism on the upper group. The subgroup \(B_i\) is normalized by \(s_i\). Hence
\[
                      B n_w B s_i B=B n_w X_{i,i+1}s_i B .
\]
If \(w(i)<w(i+1)\), the elementary group on the right becomes positive under \(n_w\) and is absorbed on the left. Otherwise write \(n_w=n_{w s_i}s_i\) up to the paired diagonal and apply the two by two upper double-coset decomposition to \(s_i X_{i,i+1}s_i\). The upper position before the possible interchange is absorbed using the increasing case for \(w s_i\). This proves the union stable under right multiplication by the generators, since the elementary plane groups are generated by upper positions, diagonals and these interchanges. A kernel element over the first projection must have \(w=1\), as a monomial upper triangular matrix has trivial permutation. It lies in \(B\) and is the identity.

This proves the linear result in the range \(q>5\). For the unitary sign the comparison continues in [23-unitary](23-unitary.md).
