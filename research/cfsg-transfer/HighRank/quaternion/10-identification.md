# Recognition of the unequal-field case as the native triality row

**Theorem.** Under the hypotheses of [07-tori](07-tori.md), if \(q>r\ge5\), then \(q=r^3\) and
\[
                              G\simeq{}^3D_4(r).
\]
This is the exact matrix index of the [v2 catalogue, lines 473–495](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/releases/cfsg-v2.0.0/cfsg.tex#L473-L495), with row 12, rank coordinate zero and prime power \(r=p^h\). In particular the comparison is with the 24-dimensional row over \(\mathbb F_{r^3}\), taking its derived group and then its central quotient.

The parameter conclusion is [08-parameters](08-parameters.md). This proof compares [09-triality](09-triality.md) to the fixed matrix group, using a finite word calculation and no abstract recognition theorem for root groups.

## 1. The native input

We use the [24-weight prescription at lines 4199–4237](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/releases/cfsg-v2.0.0/cfsg.tex#L4199-L4237). The central node is 2 and the outer nodes are cycled \(3\mapsto1\mapsto0\mapsto3\). The signed root letters of either sign have coefficient one on each simple arrow and square-zero derivative. The following are the precise inputs from the accompanying proofs of the exceptional rows.

* [RootMatrices, §§2–5](../outer/RootMatrices.md) gives the rank-one matrices with \(n(t)=x(t)x_-(-t^{-1})x(t)\), the torus \(h(t)=n(t)n(-1)\), root parameters transported up to signs by the matrices \(n(1)\), their torus multipliers, and unique triangular coordinates.
* [IntegralSaturation](../outer/IntegralSaturation.md) and [FixedCells, §§1–4](../outer/FixedCells.md) give equality of the fixed group of the integral carrier with the fixed subgroup of the split letter group over a bounded finite extension. They give independent torus parameters, the two fixed rank-one groups, the fixed cell decomposition and the unique fixed point of the upper group on the cells. In §4 of that note use only the ordinary-row assertion through the proof of \(H'=H\) and the central-element test, before the conditional assertion about a simple quotient. These inputs do not require simplicity of the target.
* The relative reflection group and its absolute lengths are the \(D_4\) calculation at the start of [FixedCells, §6](../outer/FixedCells.md). That calculation uses only the reflection matrices and is independent of the field size.

Here \(F=\mathbb F_r\) and \(Q=\mathbb F_{r^3}\). Denote the fixed group by \(H\). The two rank-one groups in it are a copy of \({\rm SL}_2(Q)\) on the outer orbit and a copy of \({\rm SL}_2(F)\) on the central node. For the first group take the product of the three commuting simple-node copies with entries \(g,g^{(r)},g^{(r^2)}\) in the indicated cyclic order. The homomorphisms are injective. Their kernels avoid the translation groups and the full central involutions by the actual letters and independent torus parameters, or directly by the rank-one matrices on the weight strings. In detail, a kernel containing a noncentral element of \({\rm SL}_2\) would project onto its simple projective group at these odd sizes, hence be the whole group by perfectness. One may also use elementary row elimination and the two rank-one cells to exclude any nonidentity matrix in a kernel. We use the names \(X_i,U_2\) for their positive translations and \(h(t),l(y)\) for their diagonal tori, \(t\in Q^\times,y\in F^\times\). Their product is the full fixed torus \(T\).

The positive group \(P\) in \(H\) and the two rank-one groups generate \(H\) by the fixed cell decomposition. Here \(H'=H\) also follows directly from that decomposition. Each positive or negative simple translation belongs to \(H'\) by nontrivial square scaling, and all other positive groups are conjugates of these as below. The torus and the reflection representatives are products of the rank-one elements. A central element of \(H\) fixes the base cell, since \(P\) has that unique fixed point. By transitivity it fixes the opposite one too, hence belongs to \(T\). The multipliers of \(h(t)l(y)\) on \(X_i,U_2\) are \(t^2/y\) and \(y^2/N(t)\) from the Cartan entries, \(N(t)=t^{1+r+r^2}\). If both are one then \(t^2=y\in F\), so \(t\in F\) by the odd extension degree. Then \(t^4=t^3\) gives \(t=y=1\). Thus \(H'/Z(H')=H\).

## 2. The root groups in the positive half

Let \(\beta\) be the central simple root and let \(a_0,a_1,a_2\) be the three outer simple roots in cyclic order. Write \(I=\{0,1,2\}\) and \(b_S=\beta+\sum_{l\in S}a_l\). The twelve positive absolute roots are
\[
                  a_l,\qquad b_S\ (S\subseteq I),\qquad
                        \theta=2\beta+\sum_l a_l .
\]
For instance the outer reflections toggle membership on \(b_S\), and reflection in \(\beta\) carries \(b_I\) to \(\theta\). This gives the full positive list by the \(D_4\) count. The six fixed root groups in \(P\) are
\[
\begin{array}{c|c|c}
\text{root orbit} &\text{name}&\text{parameter size}\\ \hline
\{a_l\}&X_i&q\\
b_\varnothing&U_2&r\\
\{b_S:|S|=1\}&X_j&q\\
\{b_S:|S|=2\}&X_k&q\\
b_I&U_1&r\\
\theta&U_0&r
\end{array}                                                       \tag{9}
\]
Each orbit consists of mutually commuting root groups, and the coordinate product on these orbits is unique. For the nonsimple roots the signs in cyclic transport need not be stipulated. The product of the signs around an orbit is \(+1\), since the graph permutation has order three and the parameters have odd characteristic. For a singleton its sign is already \(+1\). Thus each triple has one free parameter in \(Q\) with successive signed field conjugates, giving (9).

The reflection \(s\) in the outer orbit is the product of the three standard rank-one interchanges, and \(d\) is the standard interchange of the central group. The first negates its simple orbit, fixes \(\theta\), and takes \(b_S\) to \(b_{I-S}\). The second negates \(\beta\), exchanges \(a_l,b_{\{l\}}\) and \(b_I,\theta\), and fixes the three roots with \(|S|=2\). These assertions follow by pairing the listed roots with the simple coroots. Thus all groups in (9) are conjugates of the two simple groups. The subgroup generated by the two rank-one groups is all of \(H\). As in 09-triality the lifts have squares \(h(-1),l(-1)\), and \((sd)^6=1\). For the last assertion \((sd)^3\) acts by inversion on \(T\), using the absolute half turn, and \((sd)^6\in T\) by the Weyl word calculation. Hence this sixth power is in the order-four group of torus elements killed by two, where \(sd\) has no nonidentity fixed point, by the two simple reflection matrices modulo two. More explicitly \(s\) fixes \(h(-1)\) and sends \(l(-1)\) to \(h(-1)l(-1)\), with \(d\) interchanging the roles. The torus actions are precisely (8) of 09-triality by the same reflection formulas.

Let \(O\) be the subgroup generated by the last five groups of (9). It is normal in \(P\) and invariant under the whole outer rank-one group. For the positive letters use triangular collection, and for the opposite letters use the interchange \(s\), which preserves these five groups as a family. It centralizes \(U_0\) in the sense that the outer rank-one group centralizes this root group, since \(\theta\pm a_l\) are never roots. Within \(O\) the only possible nontrivial commutators are between \(b_S,b_{I-S}\), and they belong to \(U_0\). Indeed the sum of the central simple coefficients must be at least two, and \(\theta\) is the only such root. By rank-one root conjugation these commutators have unit structure constant up to sign on the absolute root parameters. For a direct check, for two roots \(a,b\) with \(a+b\) a root in this simply laced list the pairing is \(-1\). Conjugate \(a\) to a simple root. Its string through \(b\) has length two. In the rational derivatives, the lowering bracket kills the first vector and the raising bracket followed by lowering gives that first vector by the rank-one relation. The rank-one interchange therefore carries the primitive first derivative to the raising bracket up to sign. This bracket is primitive in the sum direction. The group commutator is exactly the exponential in this one direction with parameter \(\pm uv\), since all further brackets vanish. This polynomial identity compares integral coefficients before reduction, as in RootMatrices, §§3–4. In particular \([U_1,U_2]=U_0\), even at characteristic three.

It follows that \(O\) has exponent \(p\), by the class-two formula, and order \(r^9\). The torus involution \(i=h(-1)\) acts trivially on \(U_0\) and by inversion on the other four groups in \(O\), because its weight on \(b_S\) has parity \(-3+2|S|\). Hence the additive construction and the actual complement in 09-triality, §2 apply.

## 3. Matching the positive law and both reflection actions

The order of \(O/U_0\) gives prime-field dimension \(8h\). The central involution on the outer \({\rm SL}_2(Q)\) acts as minus one. The dimension argument in 08-parameters, §4 with \(f=3h\) therefore shows that this module is irreducible and has exactly the tensor description of (1) there. Its invariant commutator pairing is onto \(U_0\). Use verbatim the additive and tensor coordinates of 09-triality, §2, including its normalization of the central parameter by the pairing.

The weights of \(b_I,b_\varnothing\) at \(h(t)\) are \(N(t),N(t)^{-1}\) respectively. Thus \(U_1,U_2\) give the two pure tensor lines with precisely the signs in 09-triality, §3. The weights of the two other orbits in \(O/U_0\) have full order \(q-1\). The element \(j=h(-1)l(-1)\) acts by \((-1)^{1+|S|}\) on \(b_S\), by the two Cartan pairings. It changes the sign of the upper translation parameter of the outer group. Therefore the two mixed spaces are the indicated \(X_j,X_k\), using the span argument of 09-triality. The \(X_i\)-parameter is that of the outer translation on its natural module. In particular the two trace formulas (5) in that note are identical for \(H\) and \(G\).

We spell out the residual rank-one coordinate choice at \(U_2\). In parameters \(x,y,z\) on \(U_1,U_2,U_0\) from the tensor and pairing, the commutator of the first two is \(u_0(xy)\). In the absolute letters of the matrix row it has parameter \(\pm XY\) on the third group. Thus the three changes of additive coordinates are a common field substitution and three nonzero multipliers, by the product identity in 09-triality, §3. We may choose the rank-one identification of the central \({\rm SL}_2(F)\) so that the positive parameter is exactly \(y\). This uses a field substitution followed by conjugation by a diagonal matrix, which multiplies the upper parameter by any prescribed nonzero scalar. We retain the names \(l(y),d\) for the torus and the standard interchange in this identification. The coset of the interchange modulo \(T\) is unchanged.

For an explicit sign check, on \(U_0 U_1\) with coordinates \((-z,x)\) the element \(u_2(y)\) acts by the ordinary upper translation of parameter \(y\), since conjugation changes \(z\) to \(z-xy\). The new \(l(y)\) acts as \({\rm diag}(y,y^{-1})\) on these two coordinates by the absolute pairings \(1,-1\) and the common field change. The new \(d\) exchanges the axes, acts \(F\)-linearly there by the same coordinate change, and squares to \(-1\). Write its action as
\[
           D=\begin{pmatrix}0&c\\-c^{-1}&0\end{pmatrix}.
\]
For \(Y=\left(\begin{smallmatrix}1&1\\0&1\end{smallmatrix}\right)\), the rank-one word gives \(D=YDYD^{-1}Y\). Comparison of the diagonal and upper right entries gives \(c^{-2}=1,\ c=1\). Thus (6) of 09-triality holds exactly.

The full central rank-one group centralizes \(X_k\), since on \(b_S\) of size two both additions and subtractions of \(\beta\) are absent. The interchange \(d\) transports \(X_i\) to \(X_j\) by the reflection formula. The proof of §4 in 09-triality now gives all its actions on the positive groups other than \(U_2\), and all the torus actions. In particular (8) follows again in the **new** coordinates. This last check is important since the change of the \(U_2\)-coordinate may have involved a field automorphism. We have obtained the same subgroup \(B=(O\rtimes X_i)\rtimes T\) with the same coordinates, the same two rank-one laws, and the same conjugation data for \(s,d\) in both groups.

## 4. A finite comparison of words

Here is the common calculation that suffices for identification. Use paired elements in \(H\times G\). Take the diagonal copy of the identified \(B\), together with the two pairs of representatives \(s,d\) from the rank-one groups. Let \(Y\) be the group they generate. This is finite and projects onto both factors, by §2 here and 09-triality, §1. The two rank-one matrix identities in each factor are paired identities since the positive group, torus and interchange have identical parameters.

Use the dihedral group \(W_0\) of order twelve on the following six positive labels and their negatives:
\[
          A,\quad C,\quad A+C,\quad 2A+C,\quad
                         3A+C,\quad 3A+2C .
\]
The labels refer in order to (1) of 09-triality. The two reflections act by
\[
       s(A)=-A,\quad s(C)=3A+C,\qquad
       d(C)=-C,\quad d(A)=A+C .
\]
These are exactly the permutations of the axes, including interchanges of opposed groups, given by §§2–3 and 09-triality, §4. On an opposed pair the interchange at its own rank-one subgroup exchanges the two roots. On the other pairs a conjugate of one root determines the opposed choice, by transport of the rank-one subgroup and its torus. These permutations also show that the only positive label negated into the negative half by a single reflection is its own simple one.

Choose one shortest alternating word for each element \(w\in W_0\), of length at most six, and let \(n_w\) denote its paired lift. Every word in the two interchanges reduces modulo the paired \(T\) to one of these, by their squares, the paired torus action and \((sd)^6=1\). In particular the two alternating words of length six have the same coset because the inverses differ by known torus elements.

We claim
\[
                         Y=\bigcup_{w\in W_0} B n_w B              \tag{10}
\]
with every group and representative on the right paired. This assertion requires no alignment of arbitrary conjugations outside the positive half. Right multiplication by \(B\) is automatic. For a simple reflection \(c\in\{s,d\}\), let \(X_c\) denote its own positive group and \(B_c\) the subgroup of \(B\) given by the other five and the torus. Then \(B=X_c B_c\) and \(c\) normalizes \(B_c\) with exactly the paired action, by 09-triality, §5. Hence
\[
                          B n_w B c B=B n_w X_c c B.
\]
If the length increases on appending \(c\), the group \(X_c\) stays positive at every step as it is conjugated leftward by \(n_w\), and is absorbed into the first \(B\). Directly, starting with \(A\) and applying \(d,s,d,s,d\) in order gives the subsequent labels
\[
                    A+C,\quad 2A+C,\quad 2A+C,\quad A+C,\quad A .
\]
Starting with \(C\) and applying \(s,d,s,d,s\) gives
\[
                    3A+C,\quad 3A+2C,\quad 3A+2C,\quad 3A+C,\quad C .
\]
These are all increasing cases. Each step uses the paired action already proved. If length decreases, write \(n_w=n_{w'}c\) up to a paired torus factor, where \(w'\) is shorter. Inside the corresponding paired rank-one group, \(c X_c c\) lies in the union of the upper subgroup and its upper double coset of \(c\), by elementary two by two elimination. In either case the upper factor to the left is in \(X_c T\), and \(n_{w'}\) absorbs the \(X_c\) as in the increasing case. This proves stability of (10) and hence (10).

The projection of \(Y\) to \(H\) is injective. Indeed an element of the kernel has \(w=1\) in (10) by the native disjoint cells, and the paired copy of \(B\) projects injectively. For the projection to \(G\), if \(n_w\) were in the \(B\) of \(G\) for \(w\ne1\), take the simple positive label of the last letter of a shortest word for \(w\). Its image is negative by the two lists just given applied to the shorter prefix. Hence conjugation by this member of \(B\) puts the opposed root group of a positive label in \(B\). In \(G\) these are the two opposed translation groups in the corresponding \(J_l\) or \(K_l\), with \(l\in E^\#\), by the transport of tori of 09-triality, §1. Their generated subgroup is the full special linear group by elimination, impossible inside the solvable \(B\). Thus this projection is also injective. The two projections identify \(G\) with \(H\).

## 5. Arithmetic scope

The matrix construction uses the degree \(h\) of \(r\) in the index and degree \(3h\) in the matrix entries. It uses the integral ideal interpretation in the native input, independent of any simplification of point equations. The size \(r\le |G|\) already follows from the existence of \(K_i\). The groups in the simultaneous calculation can be listed in the direct product of the two tables, with at most \(|G|q^{576}\) pairs since the matrices have size 24. One can take successive products with the generators until the subset stabilizes in that bound. The word argument (10) is a closure proof for this finite set and does not require a presentation with an unbounded word problem. The native invariance equations and fixed-field computations use the bounds of the three native input papers. The conclusion is a paper transfer of the stated local hypotheses, with no assumption that the ambient simple group already has a catalogue witness.
