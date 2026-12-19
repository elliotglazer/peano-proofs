# Involutions on the 56-space and ambient connectivity

Assume [Freudenthal](Freudenthal.md) at width twenty-eight. As in [TenFusion](TenFusion.md), let \(\mathcal X\) be the ambient conjugacy class of \(x\), call its members roots, and join distinct roots \(y,z\) if \(y\in Q_z\), equivalently \(z\in Q_y\) by [Mutual](../../B8/Mutual.md). We distinguish these ambient roots from the Euclidean roots indexing the binary matrices of \(\Gamma=\Gamma_x\). A pure vector means a class vector in \(\mathcal O_x\), with the corresponding convention at every other root.

**Theorem.** The graph on \(\mathcal X\) is connected.

The proof needs no classification of unipotent classes. First we reduce an involution to a Weyl permutation. A decomposition of the weight positions into seven sets of eight then supplies the requisite fixed and difference vectors.

## 1. A maximal length argument

We work with the actual group \(\Gamma\) on the 56 weights. Write \(B\) for the positive triangular group, \(U^-\) for the negative one, and \(n_w\) for the Weyl permutation with label \(w\), as in [E7Closure §1](E7Closure.md). The Weyl permutations multiply exactly because the only nonzero binary coefficient is one.

Every involution \(b\in\Gamma\) is conjugate to a Weyl permutation. To prove this take a conjugate in a cell \(B n_w B\) of largest possible Weyl length. Inversion and disjointness give \(w=w^{-1}\). For any simple root \(\alpha\), if \(w\alpha>0\) then \(w\alpha=\alpha\). Otherwise left and right multiplication by \(n_{s_\alpha}\) carry the whole cell into the cell of \(s_\alpha w s_\alpha\), of length larger by two. Indeed first use \(w^{-1}\alpha>0\) and then \(s_\alpha w\alpha>0\) for the two positive crossings in triangular reduction. This contradicts maximality by conjugation.

Let \(I\) consist of the simple roots fixed by \(w\). The positive roots fixed by \(w\) are exactly those supported in \(I\), and all other positives go to negatives. In fact a simple root outside \(I\) has negative image with some coefficient outside \(I\), since \(w^{-1}\) fixes the span of \(I\). A nonnegative sum involving any such root still has a negative coefficient outside \(I\).

Conjugate by the left triangular factor to write the involution \(n_w u\) with \(u\in B\). Now \(n_w u n_w^{-1}=u^{-1}\). Collect \(u=u_0 u_I\), putting the roots outside the subsystem first. This is possible by the height collection, since positive root sums with a positive coefficient outside \(I\) retain one. Conjugation by \(n_w\) takes the first factor into \(U^-\) and fixes the second one. The equality \(B\cap U^-=1\) gives \(u_0=1\).

If \(u_I\ne1\), conjugate by the longest permutation of the subsystem \(I\). It commutes with \(n_w\) and sends \(u_I\) to a nonidentity member of the negative subgroup of that subsystem. Its triangular reduction within \(I\) has Weyl label \(s\ne1\), since it is outside \(B\). The reduction uses just the positive and negative letters from \(I\), by the rank-one crossings in [RootMatrices §5](../outer/RootMatrices.md). The resulting conjugate of our involution lies in \(B n_{ws} B\) since \(n_w\) centralizes the subsystem letters. But \(\ell(ws)=\ell(w)+\ell(s)\), as \(s\) preserves positivity outside \(I\) and \(w\) fixes the subsystem. This proves \(u_I=1\).

## 2. The seven triples

Use the \(E_7\) coordinates of E7Closure (1). An involution of the Weyl group is conjugate to a product of reflections in a nonempty subset of the seven mutually orthogonal roots
\[
       \theta,\qquad
       \epsilon_1+\epsilon_2,\ \epsilon_1-\epsilon_2,\qquad
       \epsilon_3+\epsilon_4,\ \epsilon_3-\epsilon_4,\qquad
       \epsilon_5+\epsilon_6,\ \epsilon_5-\epsilon_6 .                    \tag{1}
\]
Indeed take a shortest conjugate in the Weyl group, and a simple root \(\alpha\) of descent. Its image must be \(-\alpha\), since otherwise conjugation by \(s_\alpha\) decreases length by two, using the two negative crossings. Transport this root to \(\theta\), possible by the root list and the simple reflections of E7Closure §1. After multiplication by \(s_\theta\) the remaining involution or identity fixes \(\theta\). Its stabilizer is the subgroup of even signed permutations of the six coordinates. To see this, for a simple descent \(\gamma\) of an element \(h\) fixing \(\theta\), one has
\[
                   0\le(\gamma,\theta)=(h\gamma,\theta)\le0 .
\]
Thus each descent uses only the degree-zero system and preserves the stabilizer. The six-coordinate roots give the stated signed permutations. An involution there has disjoint transpositions with equal signs in each transposed pair, together with an even number of single-coordinate sign changes. A transposition with either choice of signs is reflection in the corresponding difference or sum. Two sign changes together are the product of both reflections on that pair. Permuting coordinates puts these disjoint pairs into (1).

The weights of the 56-space in these coordinates are
\[
              \pm\epsilon_i\pm\theta/2,\qquad
         \lambda_J=\sum_{i\in J}\epsilon_i-\tfrac12\sum_{i=1}^6\epsilon_i,
                                     \qquad |J|\text{ odd}.
\]
Indeed \(\epsilon_1+\theta/2\) is the fundamental weight at node 6. The signed coordinate permutations and \(s_\theta\) give the first 24, and reflection at \(\delta\) of E7Closure §1 sends \(-\epsilon_1+\theta/2\) to \(\lambda_{\{2,3,4,5,6\}}\). The even sign changes give the 32 remaining weights, accounting for all of them.

On the seven axes (1) every weight has coefficients \(\pm1/2\) on a triple and zero elsewhere. Each occurring triple has all eight sign choices. There are three triples consisting of the first axis and one of the displayed pairs. The four others choose one member of each pair, with an odd number of differences. This follows by expanding the \(\lambda_J\) in the paired coordinates. Any two axes occur in exactly one triple, each axis is in three triples, and any two triples meet in one axis. We call the triples lines.

For the involution of §1 let \(J_0\) be the subset of axes reflected. Its Weyl permutation interchanges four pairs of weights on each line meeting \(J_0\), and fixes all eight weights of every other line. Thus the difference rank is four times the number of lines met. Opposite weights label pure vectors of binary pairing one. Two weights differing in just one sign on a line, or supported on two different lines with the same sign at the common axis, have Euclidean pairing \(1/2\). Their vectors are adjacent by Freudenthal §3. We use this terminology for two pure vectors whose sum is pure.

## 3. Three module facts

For a nonidentity involution \(b\) write \(W_b=(b-1)V,\ F_b=C_V(b)\).

**(i) \(W_b\) contains a three-space all of whose nonzero vectors are pure.** Conjugate the simultaneous reflections of §2 to the product of the raising letters \(X_\alpha\) for the selected axes. For each axis this is the two-dimensional binary identity conjugating the swap to an addition. The operations on different axes commute by orthogonality of their roots, including either sign, so the conjugation can be simultaneous. In each moved line the position with all positive signs is now in the difference image. Indeed start with one selected negative sign and all other signs positive. The only available arrow changes that one sign. At least three lines are moved, because each axis occurs on three lines. Their all-positive positions are independent and pairwise adjacent. Their span has the claimed property. In general a sum of independent pairwise adjacent pure vectors is pure by adjoining one term at a time. The previous sum belongs to the tangent space of the new term by linearity, and the adjacency criterion of [CubicOrbit §4](CubicOrbit.md) applies.

**(ii) If the rank is less than 28, the kernel of any linear functional on \(F_b\) contains two pure vectors pairing to one.** In the permutation model take an untouched line. Label its eight positions by a tensor basis of three binary two-spaces using the three signs. Every product of three nonzero vectors of these spaces is pure. Indeed the independent letters of the three axes and their negatives act on these eight positions by the three independent groups \(\mathrm{GL}_2(2)\), since a simple shift here changes just the appropriate sign. On this tensor space the polar pairing is the tensor product of the three alternating pairings. In the weight basis each position pairs only with its negative, as follows from the chart at \(\omega\) in Freudenthal and Weyl transport.

For each nonzero pair of first factors \(r,s\), at least one nonzero last factor \(t\) solves the linear equation on \(r\otimes s\otimes t\). Two products pair to one exactly when they differ in all three factors. If no such solutions existed, whenever \(r\ne r',\ s\ne s'\), the two nonempty sets of admissible last factors would have to be the same singleton. The nine pairs of first factors are connected by these changes, since a third first factor and a third second factor can each be chosen distinct from any two prescribed ones. All admissible sets would therefore be the same singleton. Fix a different nonzero \(t\) and a nonzero \(r\). Linearity in \(s\) gives a nonzero solution, a contradiction.

**(iii) At rank 28, \(F_b=W_b\) contains the sum of two opposite pure vectors.** The equality follows from \(W_b\le F_b\). In the permutation model \(J_0\) meets all seven lines and must contain a line. To check the latter assertion, three noncollinear axes meet just six lines by inclusion-exclusion. A set of at most two axes meets at most five. A four-set meeting all lines has complementary noncollinear triple, so contains the line missed by that triple. A larger set contains a line since its complement meets at most five. Now on a line inside \(J_0\), the permutation interchanges each position with its opposite. Their sum is fixed and has binary norm one.

We record a rigidity consequence of (iii). If \(v,u\) are opposite pure vectors, their sum has just one expression as an unordered sum of two pure vectors. Any such expression has one summand pairing to one with \(v\). By Freudenthal (1) this summand is
\[
                       u+t+t^\#+f(t)v.
\]
The other is \(v+t+t^\#+f(t)v\), perpendicular to \(v\). If \(t\ne0\), it must be of rank one by the occupied-fiber test of CubicOrbit. Then the second summand is \(v+t\), impossible since \(t\) itself is pure and outside \(X_v\), by Freudenthal §1 and the adjacency criterion. Thus \(t=0\), proving uniqueness.

Consequently the pointwise stabilizer of \(F_b\) in \(\Gamma\) at rank 28 is \(\langle b\rangle\). Use \(v,u\) from an interchanged pair in (iii). A member fixing \(F_b\) pointwise preserves the unordered pair. Multiply by \(b\) if necessary to fix both. It then preserves each of the two summands \(D,E\) of Freudenthal §1, while \(b\) exchanges them. It fixes every \(d+bd\), \(d\in D\), so is the identity on both summands by the direct sum. This proves the assertion.

## 4. Two different components

Let \(N_\alpha\) denote the setwise stabilizer of a component \(\alpha\) of the ambient root graph. Suppose a root of a different component \(\beta\) belongs to \(N_\alpha\). By [TenFusion §4](TenFusion.md) there are roots \(y\in\alpha,z\in\beta\) central in a Sylow 2-subgroup \(S\) of the intersection of the two stabilizers. Briefly, take \(S\) containing the specified root. Components have odd size because each \(M_y\) contains a Sylow 2-subgroup of \(G\) by [OrthogonalClosure §6](OrthogonalClosure.md). A fixed root in \(\alpha\) commutes with the specified root, hence belongs to both stabilizers, and therefore lies in \(Z(S)\). A fixed root of \(\beta\) then works in the other direction. We have
\[
 \begin{aligned}
       A&=C_{Q_y}(z)=S\cap Q_y=Q_y\cap N_\beta,\\
       B_0&=C_{Q_z}(y)=S\cap Q_z=Q_z\cap N_\alpha,\qquad
       K=Q_y\cap Q_z .
 \end{aligned}                                                         \tag{2}
\]
Indeed each last intersection with a stabilizer is a 2-group normalized by \(S\) and contained in the stabilizer intersection, hence contained in \(S\). The other inclusions use \(M_y\le N_\alpha,\ M_z\le N_\beta\) and centrality in \(S\). In particular \(A,B_0\) normalize one another and \([A,B_0]\le K\), by normality of the two cores in their centralizers. Neither center belongs to \(K\), since the components differ. The image \(K_z\) of \(K\) in \(V_z\) contains no pure vector. Both lifts of such a vector would be roots, so a member of \(K\) above it would join the components.

Put \(a=\pi_z(y),\ a'=\pi_y(z)\), both nonidentity involutions. We claim both have rank 28. Suppose first that \(a'\) has smaller rank. On \(F_{a'}\) there is one linear functional detecting whether a lift commutes with \(z\), since commutators on this inverse image are in \(\langle y\rangle\). Apply (ii) to obtain roots \(u_1,u_2\in A\) with \([u_1,u_2]=y\). They both belong to \(\alpha\). Write \(b=\pi_z(u_1)\) and \(c=\pi_z(u_2)\). These are involutions with \([b,c]=a\).

For any root \(u\in A\) in \(\alpha\) we have \(C_{Q_z}(u)\le B_0\) by (2), since its centralizer preserves \(\alpha\). In particular for \(u_2\) the image of this group has codimension at most one in \(F_c\), by the same lift functional. Since \((c-1)V_z\le F_c\), the subspace \((c-1)V_z\) is contained in \(B_0/\langle z\rangle\) up to at most one extra dimension. But \(b-1\) sends \(B_0/\langle z\rangle\) into \(K_z\) by (2). Interchanging the roots gives
\[
             (b-1)(c-1)V_z\ \le\ K_z+\langle l\rangle,\qquad
             (c-1)(b-1)V_z\ \le\ K_z+\langle m\rangle
\]
for some \(l,m\in V_z\), allowed to vanish. In characteristic two,
\[
       a-1=(bc)^2+1=(bc+cb)bc
                =\big((b-1)(c-1)+(c-1)(b-1)\big)bc .
\]
Thus \(W_a\le K_z+\langle l,m\rangle\). This is impossible by (i), since the three-space of pure vectors has nonzero intersection with \(K_z\). This proves the claim for \(a'\) and exchanging the components proves it for \(a\).

## 5. The full-rank case

For any involution \(u\in M_z\) whose image \(b\) has rank 28, we have
\[
                   C_{Q_z}(u)/\langle z\rangle=F_b\cap\{q=0\} .
                                                                         \tag{3}
\]
Indeed \(F_b=W_b\). Given a vector there, choose its lift in the form \([l,u]\), \(l\in Q_z\), using the difference image. Conjugation by \(u\) inverts this lift, so it centralizes the lift exactly when the square is one, detected by the binary norm. This is independent of the central sign. The form is linear on the totally polar-isotropic space \(W_b\), and is nonzero there by (iii). Thus the right side of (3) has dimension 27.

By (i) and (3) at \(y\) there is a root \(u\in A-\langle y\rangle\), in \(\alpha\), since pure vectors have zero norm. Its image \(b=\pi_z(u)\) is distinct from \(1,a\). In fact both \(u,uy\) are roots in \(\alpha\), so neither belongs to \(Q_z\). We again have \(C_{Q_z}(u)\le B_0\). The fixed space of \(b\) has dimension at most 28 since at most one dimension is lost in passing to its commuting lifts, and \(B_0/\langle z\rangle\) has dimension 27 by (3) for \(a\). Thus \(b\) too has full rank and equality holds in the inclusion of centralizers.

Set \(L=B_0/\langle z\rangle\). Both \(F_a,F_b\) are 28-dimensional totally polar-isotropic spaces with singular kernel \(L\). In \(L^\perp/L\), a hyperbolic plane since \(L\) is totally singular of dimension 27 in the hyperbolic 56-space, each gives the nonsingular line. There is only one such line over the binary field, so \(F_b=F_a\). Now (iii) and its pointwise stabilizer conclusion give \(b=a\), impossible.

We have proved \(N_\alpha\cap\mathcal X=\alpha\) for every component. The last argument in TenFusion §5 applies. For a nontrivial Sylow 2-subgroup \(S\) of an intersection of two different stabilizers take fixed roots in each component, and put \(D=O_2(N_G(S))\). Each fixed root normalizes \(D\). A Sylow 2-subgroup containing \(D\) together with that root has a central root, by the Sylow observation of §4. The central root commutes with the given root and so is in the same component. Hence \(D\) lies in that component stabilizer. This gives \(S=D\) using both components, and characteristic two type forces \(C_G(S)\le S\), contrary to the fixed roots. Different stabilizers therefore intersect in odd order. If there were more than one component, two involutions from distinct stabilizers would have odd-order product, since each centralizer belongs to its stabilizer and the middle power of an even-order product centralizes both. This makes all involutions of one stabilizer conjugate in \(G\) to a root from another, impossible because \(Q_y\) contains involutions above the singular nonclass vectors in \(X_v\), for example rank-two residues of CubicOrbit §2. This proves connectivity.

## 6. Checks

The maximal-length argument concerns a conjugacy class in the binary matrix group. The shortest-length argument that follows it concerns a conjugacy class of the Weyl group alone. Their length inequalities have opposite directions. The simultaneous use of three selected signs in a weight is integral Euclidean notation. The vectors at the corresponding positions are binary basis vectors. For the rank argument the two possible missing dimensions in §4 are retained, one for each lift functional. In §5 the sign becomes the quadratic norm only on the difference image, so the equality \(F_b=W_b\) is essential.

The primary input [Freudenthal](Freudenthal.md) has SHA-256 **F90662CE50D463254D4FFEDEA735F02AE86959AF61D3CE97B590F69FBF549321**. The graph argument uses [TenFusion](TenFusion.md), **CF788418F197810BFAFCBE908978B4962962171BDA519E6D3FE8B44E8B37CF63**, only for the component and Sylow deductions in §§4–5 there. All the individual involution calculations here are on seven axes, their triples and finite triangular actions.
