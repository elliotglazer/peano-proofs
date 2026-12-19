# Distinguishing the two covers of a swapped pair

Use the second alternative of [34 §3](34-descent.md), with \(r\ge5\). We prove that **row II is impossible in this alternative**. We make no maximality assumption and require no classification of proper simple sections.

## 1. A double cover test

Write \(\Delta={\rm PSL}_2(r)\), \(r\) odd. A central extension of \(\Delta\) by a group of order two is either the direct product or \({\rm SL}_2(r)\), with the usual map on each factor. Here is the elementary proof needed below. A Sylow subgroup of \(\Delta\) at two is dihedral of order \(m=(r-\eta)_2\) for \(\eta=\pm1,\ r\equiv\eta\bmod4\), including the four at \(m=4\). All involutions are conjugate. Hence either every lift of every involution is involutory, or every such lift squares to the central involution.

In the former case the extension splits on the Sylow subgroup. Lift two reflections generating it. Both square to one and their product has order \(m/2\), since its power \(m/4\) lifts an involution. These relations give a complement. The homomorphism on the extended Sylow subgroup projecting to the central involution then transfers to a homomorphism on the full extension detecting that involution, by odd index and centrality. Its kernel gives the splitting. In the latter case take the fiber product with \({\rm SL}_2(r)\) over \(\Delta\). In the special linear group the sole involution is \(-I\), by the eigenvalues. Divide the fiber product by the diagonal central involution. Its central extension of \(\Delta\) by order two is of the former case, hence split. The inverse image of a complement in the fiber product projects bijectively to each original group. This identifies the two extensions.

The Sylow subgroup at two of \({\rm SL}_2(r)\) is generalized quaternion of order \(2m\). Indeed the two lifted reflections now square to \(-I\), and their product has order \(m\) and is inverted by either. We need one more property. If an automorphism \(\alpha\) of this special linear group induces an involution of \(\Delta\), then
\[
          \text{there is }g\in{\rm SL}_2(r)\text{ with }g^\alpha=-g.
                                                                    \tag{1}
\]
The group \({\rm SL}_2(r)\) is perfect, by elementary matrices and diagonal scaling, so that the lift of any given automorphism of \(\Delta\) is unique if it exists. Use the semilinear description of [III.8](../../RankTwo/08-four-recognition.tex). For a linear projective involution use a representing matrix in the basis \(v,Pv\), so \(P\) has columns \((0,1),(\lambda,0)\) for some nonzero \(\lambda\). Then
\[
                g=\begin{pmatrix}a&-\lambda b\\ b&-a\end{pmatrix},
             \qquad a^2-\lambda b^2=-1
\]
works by anticommutation. The equation is soluble by the norm map or by the two distinct linear factors. In the semilinear case, \(r\) is a square. Rescale a representative to have square one by taking a norm, then pass to a basis of fixed vectors, as in [35 §1](35-sections.md), using \(\beta^{\sqrt r}=-\beta\ne0\) in place of the degree-two calculation over three. Take \(g=\beta B\) with \(B\) over the fixed field and determinant \(\beta^{-2}\). This proves (1).

## 2. Which cover occurs

In \(Y=X_c/\langle c\rangle\) write \(R=J_1\times J_2\), with \(J_i\simeq\Delta\). Identify these groups by the action of \(x\), the image of \(t\). The embedding by conjugation puts \(Y\) in
\[
          ({\rm Aut}(\Delta)\times{\rm Aut}(\Delta))\rtimes\langle x\rangle
\]
where \(x\) just exchanges coordinates. The centralizer of \(x\) lies in the diagonal automorphisms times \(\langle x\rangle\) and contains the diagonal \(\Delta\). Hence \(O_{2'}(C_Y(x))=1\). The image of \(C_{X_c}(t)\) is \(C_Y(x)\) by 34 §2. By that section and its odd-kernel argument the group \(C_{X_c}(t)\) itself, modulo its odd core, is \(C_{X_t}(c)\). Its odd core is trivial since its kernel on \(C_Y(x)\) is \(\langle c\rangle\). In particular the simple diagonal has a unique perfect lift in \(C_{X_c}(t)\), and the images of \(U\) there lie in this lift by 34 §2.

Let \(K_i\) be the terminal derived subgroup over \(J_i\) in \(X_c\). These two groups are interchanged by \(t\), and commute because they commute modulo a central subgroup and are perfect. By §1 they are both simple or both special linear with common central involution \(c\). The map \(g\mapsto gg^t\) on \(K_1\) has perfect image and kernel \(K_1\cap\langle c\rangle\), and gives precisely the lifted diagonal. For \(u\in U^\#\) write its image as \(gg^t\). Then
\[
          t^g=t u\quad\text{in the simple case},\qquad
          t^g=tcu\quad\text{in the special linear case}.            \tag{2}
\]
These conjugacies lift through \(O_c\) by Sylow conjugacy over the target involution. In row I, \(tcu\notin\mathcal T\), and in row II, \(tu\notin\mathcal T\), by the choice of \(E,c\) in 34 §1. Hence row I requires the simple pair and row II requires the two special linear groups.

## 3. A Sylow center

Let \(P\) be Sylow at two in \(H_c\), containing \(t\) and a Sylow subgroup of \(H_t\cap H_c\). Identify \(P\) with its image in \(X_c\). By (2) of 34, \(C_P(t)\) acts on the simultaneous diagonal \(\Delta\) by a group containing a Sylow subgroup \(D_*\) of \({\rm PGL}_2(r)\). This group \(D_*\) has rotation order \(m\) and total order \(2m\).

We record a useful centralizer calculation in \({\rm Aut}(\Delta)\). A two-element centralizing \(D_*\) is the identity or the half-turn of \(D_*\). Indeed the ratio of eigenvalues of a generating rotation has order \(m\) in the field of \(r^2\) elements. A commuting semilinear transformation must fix this ratio or invert it under its field power. This condition is independent of the choice of extension of the field power, since \(r\equiv\eta\bmod m\). If the field image were nontrivial, take a power with field image of order two. This requires \(r\) square and \(\sqrt r\equiv\pm1\bmod m\). But then \(m=(r-1)_2\), and the two adjacent even numbers \(\sqrt r-1,\sqrt r+1\) have two-parts \(2,m/2\), a contradiction. For a projectivity the eigenlines are individually preserved since \(m>2\). Commuting also with their interchange leaves only order dividing two in the cyclic torus, proving the calculation.

Any element of \(Z(P)\) centralizes \(t\), and cannot exchange the factors since it centralizes the Sylow subgroups in the factors. Thus modulo \(c\) it is a diagonal automorphism of the two factors centralizing \(D_*\), hence trivial or the diagonal half-turn. In row II the latter is impossible. Its lifts are products of one member of each special linear group. The factors belong individually to the corresponding Sylow subgroups of \(P\), since the intersection of \(P\) with the normal product is the product of its intersections with both factors. For the latter assertion one can first take a Sylow subgroup through a product of Sylow subgroups of the factors and conjugate back, allowing exchange of the factors. A lift of a projective half-turn is not central in a generalized quaternion Sylow subgroup, whose center has order two. This contradicts centrality in \(P\). Thus
\[
                          Z(P)=\langle c\rangle
                               \qquad\text{in row II}.             \tag{3}
\]
In particular \(P\) is Sylow in \(G\) by the normalizer condition.

## 4. The base has no conjugate in row II

Continue in row II. Suppose \(y\in P\cap\mathcal T\) preserves both factors at \(c\). Then \(y\ne c\) and it acts nontrivially on at least one factor, since \(C_Y(R)=1\). On that factor (1) supplies a conjugacy of \(y\) to \(yc\) in \(X_c\), hence in \(G\) by lifting through the odd kernel. Thus \(yc\in\mathcal T\).

At \(y\) the field action is pure at two by 33. If \(c\) projects to the inner subgroup or its coset by \(y\) in \(X_y\), then the two commuting involutions \(c,yc\) have images of inner type and inner times \(y\), in some order. Neither can belong to \(\mathcal T\), by row II and the single class of inner involutions. The image cannot be \(y\) or the identity since projection is injective on \(\langle c,y\rangle\). Hence \(c\) acts by an involutory field change at \(y\). It follows as in 34 §2 that
\[
               C_{X_y}(c)\text{ has trivial odd core and
                    terminal derived subgroup }\Delta.           \tag{4}
\]
Indeed a Sylow conjugation puts the field action in the coset of \(h\), and we may use the fixed basis proof in §1 for any projective semilinear involution.

Now \(C_{X_y}(c)\) and \(C_{X_c}(y)\) have the same quotient by their respective odd cores, via \(H_y\cap H_c\). If \(y\) centralizes one special linear factor, this factor is normal in \(C_{X_c}(y)\) because the other is acted on nontrivially. It survives injectively modulo the odd core, and being perfect must then lie in the terminal derived subgroup, impossible by (4). Otherwise \(y\) acts nontrivially on both. The image in \(Y\) of \(C_{X_c}(y)\), after restricting to the subgroup preserving factors, is contained in the direct product of the centralizers in \({\rm Aut}(\Delta)\) of these two nonidentity automorphisms. In each coordinate the intersection with \(\Delta\) is a proper subgroup of \(\Delta\), and the outer quotient is abelian. Thus none of the simple sections has order \(|\Delta|\): use the coordinate kernel and image, then the intersections with the inner groups. The possible extra interchange and the central kernel \(\langle c\rangle\) do not change this conclusion. This too contradicts (4).

Therefore every \(G\)-conjugate of \(t\) in \(P\) exchanges the factors. Transfer from \(P\) to its order-two permutation image gives a nontrivial value at \(t\). The fixed cosets are odd in number by (3), each contributes the interchange, and the two-cycles contribute identity. This contradicts simplicity of \(G\) and proves the assertion.

These are bounded operations on tables, quotients and Sylow subgroups, with the only comparison of extension classes made by a fiber product of two finite groups. Neither transfer assumes that the odd kernels split over subgroups of odd order.


