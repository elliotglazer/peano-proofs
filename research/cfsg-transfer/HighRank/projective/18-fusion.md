# Fusion of field elements and intersections at three

Use [16](16-fixed.md) and [17 (1)](17-normalizer.md). Thus \(\Gamma\) is a field group of order \(g>1\), and
\[
 \begin{split}
   N&=N_G(U)=N_G(M)=N_G(Z)=U\rtimes(T\rtimes\Gamma),\\
   &M=\Omega_1(U)=X\times Z,\quad |X|=|Z|=q,\quad
     Z=Z(U),\quad |U|=q^3,\quad S=U\rtimes\Gamma_3\in{\rm Syl}_3(G).
 \end{split}                                                     \tag{1}
\]
In particular
\[
                   C_G(M)=M,\qquad C_G(X)=M\rtimes\langle t\rangle .
                                                                    \tag{2}
\]
Indeed \(t\) inverts \(Z\).

## 1. The field group has order prime to three

Assume \(3\mid g\). Use \(B\le\Gamma_3\) of order three in 16. If \(f\) is composite, 16 (2) gives
\[
                   |C_G(B)|_3=g_3 q < q^2 .
\]
For \(f=3\) the same formula follows from 16 (3). No conjugate of \(B\) can lie in \(U\), since it would be in \(M\) and centralize that elementary abelian group of order \(q^2\).

Let \(\sigma\) generate \(\Gamma_3\). Every conjugate in \(S\) of a power \(\sigma^i\) has projection to \(\Gamma_3\) equal to that same power. For a nonidentity power and a conjugate \(y\in S\), the projection has the full order of \(\sigma^i\) because the order-three subgroup of \(\langle y\rangle\) cannot lie in \(U\). Write the projection as \(\tau\). By the conjugacy assertion of 16 §4 applied to \(U\), \(y\) is \(U\)-conjugate to \(\tau\). The two elements \(\tau,\sigma^i\) generate the same subgroup \(B_1\le\Gamma\), and \(N_G(B_1)=C_G(B_1)\). For this last equality, as in 06 §1, the centralizer contains the Sylow two-subgroup \(P\). Adjust any normalizer element by this centralizer to preserve \(P\), and use \(\Gamma\le Z(N_G(P))\) from 01 §4. Thus \(\tau=\sigma^i\).

Transfer of \(S\to\Gamma_3\) to \(G\), evaluated on \(\sigma\), now has value \(\sigma^{[G:S]}\). Indeed each cycle of length \(i\) on the cosets contributes precisely \(\sigma^i\). The value is nontrivial since \(S\) is Sylow, contradicting perfectness. We have proved
\[
                               3\nmid g .                         \tag{3}
\]

## 2. Centralizers of elements of order three

By (3), \(U\) is Sylow in \(G\) and is the normal Sylow three-subgroup of \(N\). Every element of order three in \(G\) belongs to a conjugate of \(M\). We claim
\[
                       C_G(a)\le N\qquad(1\ne a\in M).            \tag{4}
\]

Set \(C=C_G(a)\), so \(M\le C\). The group \(P_a=C_U(a)\) contains \(M\) and is Sylow at three in \(N_C(M)\). Since \(\Omega_1(P_a)=M\), any element of \(C\) normalizing \(P_a\) normalizes \(M\). The normalizer condition therefore gives \(P_a\in{\rm Syl}_3(C)\).

If \(C\) has even order, \(a\) is conjugate to a nonidentity translation. In fact a commuting involution may be transported to \(t\), and all elements of order three of \(H\) are then in \(L_t\) by (3). They are conjugate in \(L_t\) into \(X\). At \(x\in X^\#\),
\[
                      C_H(x)=\langle t\rangle\times(X\rtimes\Gamma_x)
\]
where \(\Gamma_x\) denotes a lift of the subgroup of the affine semilinear group stabilizing the nonzero translation parameter, modulo \(X\). Concretely the stabilizer among \(V\rtimes\Gamma\) has trivial intersection with \(V\) and projects to \(\Gamma\), since the ratio of the parameter and any field translate is a square. It acts faithfully on \(X\). Thus \(t\) generates a Sylow two-subgroup of \(C_G(x)\), since all ambient Sylow two-subgroups are abelian.

Consequently in every case \(C\) has a characteristic odd subgroup \(J=O_{2'}(C)\) of index one or two, using the normal complement theorem in the even case. It contains \(P_a\) and is solvable by Part I. We will prove
\[
                             O_{3'}(J)=1 .                        \tag{5}
\]
First observe why this suffices. The Fitting group of \(J\) is then \(Q=O_3(J)\) and \(C_J(Q)\le Q\). We have \(Q\le P_a\), so \(Q\) normalizes the abelian \(M\). Apply [Part I, c04:quadratic](../../OddOrder/04-uniqueness.tex) to the odd group \(J\) with normal three-subgroup \(Q\). It places \(M\) in the preimage of \(O_3(J/C_J(Q))\), which is \(Q\) because \(C_J(Q)\) is a three-group. Hence \(\Omega_1(Q)=M\) by \(Q\le P_a\le U\). This makes \(M\) characteristic in \(C\), giving (4).

For (5) in the even case it suffices by conjugacy to take \(a=x\in X^\#\). Write \(R_*=O_{3'}(J)\), which is normal in \(C\). Then \(C_{R_*}(t)\) is normal in \(C_J(t)=X\rtimes\Gamma_x\) and centralizes \(X\) by the trivial intersection with this normal three-subgroup. Faithfulness on \(X\) implies \(C_{R_*}(t)=1\). Thus \(t\) inverts \(R_*\), which is abelian. Since \(t\) also inverts \(Z\), it follows that \(Z\) centralizes \(R_*\): the inversion automorphism commutes with every automorphism of the abelian group \(R_*\), so the actions of \(z\) and \(z^{-1}\) agree there. As \(Z\) has odd order the action is trivial. Now \(R_*\le N_G(Z)=N\), and \(M\le J\) normalizes \(R_*\) while \(R_*\) normalizes \(M\). The intersection is trivial, so (2) gives \(R_*=1\). This proves both (5) and (4) in the even case.

Finally let \(C\) be odd and write \(R_*=O_{3'}(C)\). For \(x\in X^\#\), the subgroup \(C_{R_*}(x)\) is contained in \(C_G(x)\le N\) by the even case. It is normalized by \(M\) since \(M\) is abelian, contains \(X\), and lies in \(C\). Again the two groups normalize each other and meet trivially, so \(C_{R_*}(x)\le C_G(M)=M\) and is trivial. The coprime action of any elementary abelian subgroup of order nine in \(X\) now gives \(R_*=1\) by generation by its line centralizers, [Part I, c02:hyperplanes](../../OddOrder/02-solvable.tex). This proves (5) and (4).

## 3. The permutation action

If \(U\cap U^h\ne1\), take \(a\) of order three in the intersection. It belongs to both \(M\) and \(M^h\), so \(M^h\le C_G(a)\le N\). Thus \(M^h\le U\) by (3) and hence \(M^h=M\) by \(\Omega_1(U)=M\). This gives \(h\in N\). It follows that \(U\) is free on the other points of the action on \(G/N\): a stabilizing element would lie in the normal Sylow three-subgroup of another point stabilizer.

Write \(D_*=[G:N]\). From (1) and \(|H|=gq(q^2-1)\) we get
\[
                 D_*=\frac{r(q+1)}{q^2}=1+jq^3,\qquad j\ge1 .   \tag{6}
\]
Here \(j>0\) since \(U\) is a nontrivial proper subgroup of the simple group. In particular \(q+1\) divides \(D_*\) and \(j\equiv1\bmod(q+1)\). The exception in 09 (4) has disappeared by (3). By 05 §3 and §5 there are four distinct irreducibles of degree \(gr(q-1)/q^2\). Their squared degrees sum to less than \(|G|\), whence
\[
    4 g r(q-1)<q^5(q+1),\qquad
             j<\frac{(q+1)^2}{4 g(q-1)}<q .
\]
The last inequality holds for \(q\ge27\). Thus \(j=1\), so
\[
        [G:N]=q^3+1,\qquad r=q^2(q^2-q+1).                      \tag{7}
\]
The action is doubly transitive and \(U\) is regular on the other points. The groups \(N,N^s\) are distinct since their intersections with \(H\) stabilize two different projective points. The two-point stabilizer equals \(T\rtimes\Gamma\) by containment and its order, since \(s\) inverts \(V\), commutes with \(t\) and centralizes \(\Gamma\).

All transfer cycles, primary subgroups, characteristic subgroups and normalizer tests in this argument use the original table. The proof at (5) first establishes the even-centralizer assertion independently and uses only that assertion for the final odd case. In particular no induction on centralizers of elements of order three or recognition theorem for a doubly transitive group has been used.

