# A shear from the two pairs of long roots

Use [26-orbits](26-orbits.md) after the odd kernels at centers have been removed. In particular at a center \(z\) there are two actual factors \({\rm SL}_2(q)\) with common center \(\langle z\rangle\), interchanged by a center \(x\). Allow the full residual odd field image \(B\) of 26, §4. Set \(v=zx\), a noncenter. This proof uses [PairedTorus](../outer/PairedTorus.md) at \(v\).

The strategy of comparing the two translation pairs and enlarging them in a long-root centralizer also appears in [W. J. Wong, *A characterization of the finite projective symplectic groups*, §4, pp. 16–24](https://scispace.com/pdf/a-characterization-of-the-finite-projective-symplectic-3xvk66e11p.pdf#page=16). The theorem of that paper assumes the exact involution centralizer. [26-orbits, (3)](26-orbits.md) still permits the odd field extension. Here we use the preceding local results and derive the shear relation directly. In particular the argument does not need an identification of the whole normalizer of the three-dimensional translation group.

## 1. Coordinates and inputs

Use \(F=\mathbb F_q\), \(q=p^f\) odd, \(q\ge5\), and write \(g\cdot h=ghg^{-1}\) for **left** conjugation in this and the next note. Use \(U(a),V(b)\) for the upper translations in the first and second factor at \(z\). Identify the second factor with the first by \(x\). Correspondingly use \(h_1(t),h_2(t)\) for the diagonal matrices \(\operatorname{diag}(t,t^{-1})\), and \(J_1,J_2\) for the matrices
\[
                              J=\begin{pmatrix}0&1\\-1&0\end{pmatrix}.
\]
For a factor name used without a parameter, such as \(U\), we mean the whole indicated additive subgroup.

At \(x\) take the analogous two coordinates identified by \(z\), using primes. We choose them so that the diagonal groups agree with exactly the same parameters,
\[
                   g_1 g_2=g'_1g'_2 \qquad(g\in{\rm SL}_2(q)).     \tag{1}
\]
Indeed both sides give the same actual simple diagonal \(\Delta\) by 26, §6. Any difference of identifications is an automorphism of \({\rm PSL}_2(q)\). By Part III, r08:automorphisms it is a projective semilinear action, which acts on the special linear double cover by the same field and matrix operations. Thus it can be corrected on the primed coordinates.

Write
\[
 \begin{split}
 P_z&=U V,\qquad P_x=U'V',\\
 D(a)&=U(a)V(a)=U'(a)V'(a),\\
 W(c)&=U'(c)V'(-c).
 \end{split}
\]
We state explicitly the local inputs from PairedTorus. The group \(Q=P_zP_x=U V W\) is elementary abelian of order \(q^3\), with the three displayed additive coordinates independent. We have
\[
   C_G(P_z)=Q\langle z\rangle,\quad C_G(Q)=Q,\quad
   Q=O_p(C_G(D)),\qquad C_G(D)\text{ soluble}.                     \tag{2}
\]
In fact the last assertion follows there from isolation of \(v\) and the soluble centralizer of \(D\) in \(H_v\). At any noncenter \(j\), we shall use
\[
                              |H_j'|_p\le q.                       \tag{3}
\]
For clarity, \(X_j\) has the single normal component \(\Delta_j\cong{\rm PSL}_2(q)\) of 26, §1. Its centralizer in \(X_j\) is a 2-group by PairedTorus, and \(O_j\) has order dividing \(d=(q-\epsilon)_{2'}\) by 26, §6. The image of \(H_j'\) on that component is inner by the abelian outer group. This proves (3) even when \(p\) divides \(f\).

## 2. The weight on the third coordinate

By (2), \(Q=O_p(C_G(P_z))\) is normalized by both diagonal groups \(h_i(F^\times)\). Its \(z\)-inverted part is exactly \(W\), since \(z\) interchanges the two primed groups and fixes \(P_z\) pointwise. The products \(h_1(t)h_2(t)\) act by multiplication by \(t^2\) on each additive coordinate, using (1) on \(W\). The two separate actions on \(W\) commute with all these squares. Every element of \(F\) is a sum of two squares, by intersecting the two sets of size \((q+1)/2\). Additivity therefore makes the actions \(F\)-linear. They are equal since \(x\) interchanges the diagonals and fixes \(W\). Their common multiplier \(\lambda(t)\) satisfies
\[
             \lambda(t)^2=t^2,\qquad \lambda(-1)=-1 .
\]
By cyclicity it is \(t\) or \(t^{(q+1)/2}\), and only \(t\) is possible for \(q\equiv3\bmod4\). We will determine the multiplier in the other case at the same time as the module structure.

## 3. The span in a long-root centralizer

Put \(C=C_G(U)\) and \(O=O_{2'}(C)\). Denote the second full factor at \(z\) by \(L\cong{\rm SL}_2(q)\). Then
\[
                         C\cap H_z=U L.
\]
Indeed a member centralizing \(U\) cannot interchange the factors, and its projective action on the first factor centralizes all translations. The affine semilinear formula gives trivial field part and a translation. By (26), matching field labels and inner actions after removing this translation leave just the second factor, including the central sign. Thus the displayed group has unique involution \(z\). Its Sylow two-subgroup is Sylow in \(C\) by normalizer growth using its unique involution. By Part III, r01:isolated,
\[
          C=O L,\qquad C_O(z)=U,\qquad U\le Z(C).
\]
The fixed-group equality follows from the absence of a nontrivial normal odd subgroup of \(L\), and centrality of \(U\). On \(O/U\) the action of \(z\) is fixed-point-free by odd lifting, hence is inversion and the quotient is abelian. The group \(W\) is contained in \(O\), since it is centralized by \(U\), inverted by \(z\) and has odd order.

In this abelian quotient
\[
                             C_{O/U}(V)=UW/U .                     \tag{4}
\]
Indeed suppose \(r\in O\) is fixed modulo \(U\) by \(V\). All its commutators with \(V\) are central in \(C\). Conjugation by \(z\) fixes each commutator, yet inverts it, since \(z\) fixes \(V\) and inverts \(r\) modulo \(U\). Thus \(r\in C_G(P_z)\), hence \(r\in Q\) by odd order. Inside \(Q\) the elements of \(O\) are exactly \(U W\), since \(V\le L\) and \(L\cap O=1\). This proves (4).

Take the subgroup \(M\) of \(O/U\) generated by the \(L\)-translates of \(W U/U\). It is elementary abelian, and is a simple \(\mathbb F_p L\)-module. In fact every nonzero submodule has a nonzero fixed vector for \(V\), by the fixed-vector lemma for a \(p\)-group in characteristic \(p\). The line of fixed parameters in (4) is irreducible over \(\mathbb F_p\) for \(h_2(F^\times)\), since its scalar action contains all squares by \(\lambda(t)^2=t^2\). Thus such a submodule contains all of \(W U/U\), and hence all of \(M\).

We recall exactly the module input from [08-parameters, §4](08-parameters.md). Over \(F\) the simple modules are indexed by \(0\le j\le q-1\), with the weight on the fixed line of the upper translation group equal to \(t^j\). Each is the tensor product of the digit symmetric powers of the Frobenius-twisted natural modules. Extension of a simple prime-field module to \(F\) has constituents in one Frobenius orbit. With central action \(-1\), formula (5) there shows dimension at least \(2f\). Equality requires the orbit of the natural module with multiplicity one.

For \(q\equiv3\bmod4\), the multiplier \(\lambda(t)=t\) already gives only the natural orbit. Indeed the fixed space in (4) after extension has the \(f\) distinct characters \(t^{p^i}\), \(0\le i<f\), each once. This is the scalar action on \(F\) over its prime field, diagonalized by the \(f\) embeddings. Fixed spaces commute with scalar extension by linear equations, so the fixed-line description proves the assertion and the absence of repetitions.

For \(q\equiv1\bmod4\), choose \(\iota^2=-1\) in \(F\) and \(j=h_1(\iota)h_2(\iota)\). Both \(j,zj\) are noncentral involutions of the product at \(z\), thus noncenters. They normalize \(O,U,M\), invert \(U\) and commute with \(z\). For either one, say \(j\), we have
\[
                          |C_M(j)|\le q .
\]
To see this, every fixed vector lifts into the fixed subgroup of the preimage of \(M\) in \(O\), by odd fibers. The kernel on this fixed subgroup is trivial since \(j\) inverts \(U\). The subgroup is inverted by \(z\), since the same holds on \(M\) and \(z\) normalizes the subgroup. Hence it belongs to \(H_j'\) by oddness, proving the bound by (3). On \(M\) the two involutions \(j,zj\) act as negatives of one another, so their fixed dimensions add to the full dimension. We obtain \(|M|\le q^2\). The dimension bound of 08-parameters therefore gives equality and the natural orbit. Its fixed weights \(t^{p^i}\) do not include \(t^{(q+1)/2}\), since \(p^{f-1}\le q/3\). Thus also here \(\lambda(t)=t\).

We may use actual natural coordinates on \(M\) with
\[
                    W(c)U\longleftrightarrow(c,0)^{\mathsf T}.    \tag{5}
\]
For justification, the natural two-dimensional module over \(F\), restricted to \(\mathbb F_p\), is simple by the same upper fixed-line argument. There is a nonzero map from it to \(M\) over \(F\) after extending both prime-field modules, since they have the same constituent orbit. The linear equations for such maps descend to a nonzero prime-field map, hence an isomorphism. Its fixed-line map commutes with all scalars \(t\), so we can scale the isomorphism to obtain (5). In the whole module \(h_1(t)\) acts by the scalar \(t\), since it centralizes \(L\) and does so on the generating fixed line.

## 4. The shear coefficient

Define \(S(s)=J_2\cdot W(s)\). Thus \(S(s)U\) has vector \((0,-s)^{\mathsf T}\). The inverse image of \(M\) in \(O\) has commutators in the central subgroup \(U\). Write
\[
                    S(s)\cdot W(c)=U(B(s,c))W(c)
\]
for the resulting biadditive commutator. By \(h_2(t)\) it is invariant under \((s,c)\mapsto(t^{-1}s,tc)\). By \(h_1(t)\) we have \(B(ts,tc)=t^2 B(s,c)\). The first identity gives \(B(s,c)=B(1,sc)\) for \(s\ne0\), also true at zero. The second gives \(B(1,t^2 b)=t^2 B(1,b)\). Since squares span the field additively, this proves
\[
                               B(s,c)=2\kappa sc
\]
for some \(\kappa\in F\), at this stage possibly zero.

The natural action of \(V(b)\) sends \((0,-s)\) to \((-bs,-s)\). In the group this gives
\[
                S(s)\cdot V(b)=U(F_0(s,b))\,V(b)\,W(sb)
\]
for some \(F_0(s,b)\). Indeed the correction modulo \(U\) is the difference \((0,-s)-(-bs,-s)=(bs,0)\). Conjugation by \(z\) gives \(F_0(-s,b)=F_0(s,b)\) since \(z\) fixes \(U,V\) and inverts \(W,S\). Composing the two conjugations with parameters \(s,-s\) then gives \(2F_0(s,b)=2\kappa s^2 b\). We have obtained
\[
          S(s)\cdot (a,b,c)
              =\bigl(a+\kappa(2sc+s^2b),\, b,\, c+sb\bigr)        \tag{6}
\]
in the coordinates \(U(a)V(b)W(c)\) on \(Q\).

For nonzero \(a,b\in F\), the line
\[
                     \{U(r a)V(r b):r\in F\}                      \tag{7}
\]
has soluble centralizer. If \(a/b\) is square this is conjugate to \(D\) under a coordinate torus, so use (2). Otherwise an element of \(H_z\) centralizing (7) cannot swap the factors. In the identification by \(x\) such a swap would have to send translations in one coordinate to those in the other by the scalar \(b/a\) with the prescribed parameters. This forces trivial field part and that scalar would be a square by its inner action, impossible. A preserving element centralizing (7) acts by translations on both coordinates, so the centralizer inside \(H_z\) is \(P_z\langle z\rangle\), of two-part two. Its central involution generates a Sylow subgroup of the full line centralizer by normalizer growth. The normal odd complement theorem and Part I prove solubility.

But the line \(\{(r,r,r):r\in F\}\) is \(U'\), by \(D(r)W(r)=U'(2r)\). Its centralizer contains the opposite primed special linear factor. Conjugating this line by \(S(-1)\) gives \(\{((1-\kappa)r,r,0):r\in F\}\) by (6). By (7) this forces
\[
                                      \kappa=1 .                   \tag{8}
\]
The argument handles \(q=5\) as well as larger fields. It needs neither an extension of the torus weights by a sign choice nor an assumption on the size of an ambient Sylow \(p\)-subgroup.

This calculation used only the indicated submodule of \(O/U\). It is unnecessary to bound other possible sections of that abelian group. All uses of representations here are in finite characteristic with the explicit finite extension and dimension bounds of 08-parameters.
