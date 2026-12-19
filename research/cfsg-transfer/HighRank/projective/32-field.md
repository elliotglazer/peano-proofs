# An involutory field change is necessary

## 1. The local setting

Let \(G\) be finite nonabelian simple, \(t\) an involution, \(H=C_G(t)\), \(O=O_{2'}(H)\), \(X=H/O\). Assume
\[
 L\triangleleft X,\qquad L\simeq {\rm PSL}_2(q),\quad q=p^f\text{ odd},\quad
 C_X(L)=\langle\bar t\rangle,\qquad
 \text{the field projection of } X \text{ has even order}.            \tag{1}
\]
Here \(q\ge5\). The projection is the one in \({\rm Out}(L)=C_2\times C_f\) given by the determinant class and the field change, as in [III.8](../../RankTwo/08-four-recognition.tex). As in 22, (1) follows also in the case of an actual normal \(L\) in \(H\) with \(|C_H(L)|_2=2\) and the specified field projection. Indeed the odd complement in \(C_H(L)\) is \(O\) and the action kernel after quotienting by \(O\) is \(\langle\bar t\rangle\).

**Theorem.** Under (1), some involution of \(H\) acts on \(L\) by the pure order-two field automorphism. In particular the order-two subgroup of the field image occurs without the determinant twist, and its extension by \(\langle\bar t\rangle\) splits. This assertion concerns the field involution itself. It does not assert splitting over the full outer image.

For comparison the field involution occurs in the noncyclic case in [Harris, *Finite groups having an involution centralizer with a 2-component of dihedral type, II*, Theorem 1(v), pp. 621–622](https://projecteuclid.org/journals/illinois-journal-of-mathematics/volume-21/issue-3/Finite-groups-having-an-involution-centralizer-with-a-2-component/10.1215/ijm/1256049015.pdf#page=2), under a sectional rank restriction. See also [Lynd, §2 and Theorem A](https://arxiv.org/abs/1303.5998) for the field and determinant actions and a further condition on the Sylow subgroup. We use neither a sectional rank bound nor an assumption about the Thompson subgroup of a global Sylow group.

## 2. Coordinates and the lifts

Write \(d\ge2\) for the two-part of the order of the field image, \(r=\sqrt q\), \(2m=(q-1)_2\). Then \(m\ge4\). In \({\rm PGL}_2(q)\) use the transformations
\[
             b:x\mapsto\lambda x,\qquad s:x\mapsto1/x,
       \qquad a=b^2,\qquad z=b^m ,
\]
where \(\lambda\) has order \(2m\). On the Sylow group of the projective line, \(s\) inverts \(b\), \(s\in L\) since \(-1\) is a square, and \(b\) has nonsquare determinant. Thus \(D=\langle a,s\rangle\) of order \(2m\) is Sylow in \(L\). Choose \(\phi\) in the projective semilinear group given by the field map of exponent \(p^{f/d}\), multiplied by \(s\) if needed so that
\[
               b^\phi=b^c,\qquad c\equiv1\bmod4 .
\]
For right conjugation the power may be the inverse field exponent. This choice makes no difference to the following facts. We have \(\phi^d=1\), \([\phi,s]=1\), \(c\) of order \(d\) modulo \(2m\) and
\[
              c^{d/2}=1+m\bmod 2m,\quad
              h=\phi^{d/2},\quad [D,h]=1,\quad b^h=bz .            \tag{2}
\]
Indeed for the signed exponent \(c_0\equiv1\bmod4\) before possible inversion, \(c_0^d=q\), and each squaring adds exactly one to the valuation of \(c_0-1\). Hence \(v_2(c_0^{d/2}-1)=v_2(m)\), proving all power assertions. In particular \(h\) is the pure involutory field map or its product with the commuting involution \(s\in L\).

The image \(\widehat S\) of a Sylow two-subgroup of \(X\) modulo \(\langle\bar t\rangle\) can be taken to be any of the following, according to the two-primary outer image.
\[
\begin{array}{ll}
  \langle D,\phi\rangle & \text{pure field},\\
  \langle D,b\phi\rangle & \text{cyclic with determinant twist},\\
  \langle D,b,\phi\rangle & \text{full determinant and field}.
\end{array}                                                       \tag{3}
\]
The subgroup of \(C_2\times C_d\) projecting onto \(C_d\) is either a graph or the whole group. In each case the displayed elements belong to the image of \(X\) since it contains the inner group, and the orders give the Sylow assertion. Take the whole preimage in \(X\) and identify it with a Sylow subgroup \(S\) of \(H\) by projection through the odd kernel. We write \(t\) for the central kernel of \(S\to\widehat S\) and continue to use \(D,a,s,z\) for the copy inside \(L\) pulled back to \(S\). In all conjugations on \(D\) with result in \(D\) the lifts are exact because \(L\) is normal and disjoint from \(\langle\bar t\rangle\).

For later use, a two-element of \(X\) is determined by its automorphism of \(L\) and its coset of \(L\). Indeed the kernels intersect trivially. In fact the image of \(X\) in this product consists of all pairs with common outer label, by multiplication by \(L\). In \(X/L\) each fiber of an outer label has size two, with the central involution interchanging the members. In particular, two involutions downstairs with the same outer label have lifts with the same square in \(X\).

No involution has the mixed order-two label, meaning nontrivial determinant together with the field change of order two. To see this directly in the Sylow coordinates, only the coset \(bD h\) need be considered. For \(j\) odd we have \((b^j h)^2=b^{2j}z\ne1\) since \(m\) is divisible by four, and \((b^j s h)^2=z\). In the case of the twisted graph with \(d=2\), this exhausts the outer possibilities. Otherwise the pure field involution occurs downstairs. Lifting \(h\) in \(S\) gives a square in \(\{1,t\}\). If the square is one we have the theorem, since multiplication by the commuting \(s\) when appropriate gives the pure field involution. The lift to \(H\) is through a Sylow subgroup. If the square is \(t\) all lifts of the pure involutory field label have order four by the product description.

Suppose from now on that the theorem fails. Put \(R=\Omega_1(S)\), the subgroup generated by involutions. The possibilities are
\[
 \begin{array}{ll}
 R=\langle t\rangle\times D,&\\
 R=\langle t\rangle\times P,\quad P=\langle b,s\rangle
                    \text{ dihedral of order }4m
       &\text{in the full case with split determinant}. 
 \end{array}                                                       \tag{4}
\]
In the second line \(b\) now denotes a lift for which \(b^2=a\), \(b^s=b^{-1}\). Indeed if a diagonal involution lifts then its outer label in \(X/L\) has a lift of order two. The preimage over that label and the identity is the direct product of \(\langle\bar t\rangle\) with the full projective linear group, by the same product description. If diagonal involutions do not lift then the second line cannot occur. The conclusions (4) now follow since the dihedral groups are generated by involutions.

## 3. The first line of (4)

Let \(T\) be Sylow at two in \(G\) through \(S\). Every element of \(N_G(S)\) fixes \(z\), since \(z\) is the unique involution in \(R'\), and preserves \(Z(R)=\langle t,z\rangle\). In the first line of (4) each involution of \(S\) is \(H\)-conjugate to \(t,z\) or \(tz\). Indeed the involutions of \(L\) are conjugate and the conjugacy lifts through the odd kernel by Sylow conjugacy over a cyclic group of order two.

If \(S=T\), then \(N_G(S)\) induces odd order on \(Z(R)\) since \(S\) fixes \(t,z\). Thus it fixes \(t\). Fusion of central elements in a Sylow group is controlled by its normalizer, by matching the Sylows in the target centralizer. This leaves \(t\) isolated, contrary to [III.1](../../RankTwo/01-isolation.tex). Hence \(S<T\), and each \(g\in N_T(S)-S\) sends \(t\) to \(tz\), since \(S=C_T(t)\). It follows that \(t\sim_G tz\), while \(z\) is not conjugate to either, since \(C_T(z)\) contains \(N_T(S)>S\). Now \(N_T(S)\) preserves \(D\), generated by the involutions in \(S\) conjugate to \(z\).

If \(h\) occurs downstairs, then
\[
                          C_S(D)=\langle z,\widetilde h\rangle,
              \qquad \widetilde h^2=t                            \tag{5}
\]
for a lift \(\widetilde h\). In fact to commute with \(a\) in the full group of (3), the field power must act as \(1\) or \(-1\) modulo \(m\). The exponent is \(1\bmod4\) in our coordinates and the only powers acting as one modulo \(m\) are \(1,h\), by (2). No factor \(s\) is possible. To commute with \(s\) the remaining rotation must have square one. This proves (5), and the subgroup of squares of (5) fixes \(t\) under \(N_T(S)\), a contradiction.

## 4. The twisted graph of order two

Here \(d=2\), \(\widehat S=\langle D,bh\rangle\). The rotation \(x=bh\) has order \(2m\), with \(x^2=az,\ x^m=z,\ x^s=x^{m-1}\). In particular \(x\) interchanges the two parity classes of the reflections of \(D\). Every four in \(D\) is generated by \(z\) and a reflection. The fours are all conjugate under \(S\), because \(x\) interchanges their two \(D\)-orbits. More explicitly \(s^x\) differs from \(s\) by \(a\) to an odd power, by (2). There are \(m/2\) such fours and
\[
                     |N_S(U)|=16\qquad(U\le D,\ |U|=4
                                  \text{ elementary}).             \tag{6}
\]
These observations use no choice of square for the lift of \(x\).

The only normal elementary four of \(S\) is \(\langle t,z\rangle\). Indeed its image in \(\widehat S\) cannot contain a reflection, since all \(m\) reflections are conjugate there and \(m\ge4\). All involutions downstairs lie in \(D\), so the only possible nontrivial image is \(\langle z\rangle\). By [31 §1](31-transfer.md), a normal four of a Sylow group of \(G\) can be made normal in a full Sylow centralizer of a conjugate of \(t\), by choosing that conjugate. Applying this description in that centralizer shows that the four contains the chosen conjugate, so its centralizer in the Sylow group has index at most two. Consequently \([T:S]=2\) since \(S<T\).

Take \(E=\langle t\rangle U\) for a four as in (6). Exactly the four members of \(tU\) are conjugate to \(t\). The normalizer of \(E\) in \(H\) induces the full symmetric group on \(U^\#\), fixing \(t\). This follows from the quaternion matrix calculation in [22 §1](22-dihedral.md), correcting the lifts by conjugacy of Sylow subgroups over \(E\). Also some element of \(N_G(E)\) sends \(t\) to \(tz\). Indeed an element of \(T-S\) does so and preserves \(D\), and we can bring the resulting four back by \(S\) using (6). Thus \(N_G(E)\) is transitive on \(tU\).

Take \(E_1\) conjugate to \(E\) such that \(B=N_T(E_1)\) is Sylow in \(N_G(E_1)\), by first embedding a Sylow subgroup of the latter normalizer in a Sylow subgroup of \(G\). We have
\[
                    |B|\ge 4\cdot 16=64
\]
by transitivity and (6), since the point stabilizer at \(t\) in \(N_G(E)\) contains \(N_S(U)\). Moreover \(B\) itself is transitive on the four conjugates of \(t\) in \(E_1\), since a Sylow subgroup at two is transitive in a transitive action of degree a power of two. This follows by comparing two-parts with a point stabilizer.

The intersection \(E_1\cap S\) is \(B\)-invariant since \(S\) has index two in \(T\), and has order at least four. It therefore contains either all four conjugates of \(t\), which generate \(E_1\), or none. In either event the four \(U_1\) consisting of the identity and the other three involutions lies in \(S\), hence in \(D\) by §3. Now \(B\cap S\le N_S(U_1)\), of order 16 by (6). This contradicts \(|B|\ge64\). This proof includes \(m=4\).

## 5. Split determinant and nonsplit field

It remains to treat the second line of (4). As before choose \(T\ge S\) Sylow in \(G\). Any normal elementary four of \(S\) is \(\langle t,z\rangle\), by projection to \(P\), in which a reflection has \(m\ge4\) conjugates. Here we use that the four is contained in \(R\). Thus the transfer argument of §4 gives \([T:S]\le2\). We have
\[
                      z\not\sim_G t,\qquad z\not\sim_G tz.          \tag{7}
\]
If \(T=S\), this follows by fusion of central elements and the characteristic description of \(z\) in §3. If \(T>S\), it follows by the centralizer sizes as in §3.

Let \(F\in S\) lift \(\phi\). We have
\[
             F^d=t,\qquad s^F=s,\qquad b^F=b^c t^\omega ,
                         \qquad\omega\in\{0,1\}.                   \tag{8}
\]
Indeed \(F^{d/2}\) lifts \(h\), and the formula for \(s\) uses \(s\in D\). On \(R/\langle t\rangle\) the rotations are characteristic. Thus the action of \(S\) on these rotations gives a homomorphism
\[
             \mu:S\longrightarrow
                 B=(\mathbb Z/(2m))^\times/\{1,-1\},\qquad
             \mu(F)=[c],\quad \mu(R)=1.                            \tag{9}
\]
We show that \(\mu\) extends to \(T\) so as to kill every involution in \(T\).

There is nothing further to show for this claim if \(S=T\). Otherwise take \(g\in T-S\). Its action on \(R\) fixes \(z\), sends \(t\) to \(tz\), and has the form
\[
                 b^g=b^j t^\beta,\qquad s^g=b^\ell s t^\alpha ,
                       \qquad j\text{ odd}.                        \tag{10}
\]
Indeed rotations times \(\langle t\rangle\) in \(R\) form the subgroup generated by elements of order greater than two, together with the center. We must have \(\ell\) odd. If it were even then \(C_S(D^g)=C_S(D)\) since \(a^g=a^j\) and \(s^g\in\langle a\rangle s\langle t\rangle\). But (5) still holds for \(C_S(D)\), and its squares would force \(t^g=t\).

Next \(s^g\) is fixed by \(F^g\), whose image generates \(S/R\), cyclic of order \(d\). Its expression in \(F,b,s,t\) has odd field exponent. Thus the exponent of \(t\) in the image of \(b^\ell s\) under \(F^g\) is \(\ell\omega\bmod2\), using (8) and the absence of a \(t\)-shift from conjugation by \(R\). Hence \(\omega=0\). Replace \(b\) by \(bt\) if necessary to make \(\alpha=0\) in (10), keeping \(b^2=a\), \(b^s=b^{-1}\) and (8) with \(\omega=0\). Since \(g^2\in S\), the image \(s^{g^2}\) has no \(t\)-shift. Calculating it by two applications of (10) now gives \(\ell\beta=0\bmod2\), hence \(\beta=0\). Thus \(\langle b\rangle\) and \(\langle b,s\rangle\) are both normal in \(T\).

Define the desired extension by the action on \(\langle b\rangle\) modulo inversion. Every involution \(w\in T-S\) sends \(b\) to \(b^J\) and \(s\) to \(b^L s\) with \(L\) odd, since \(S\) preserves reflection parity. Applying this twice gives \((J+1)L=0\bmod 2m\), hence \(J=-1\bmod 2m\). This proves the claim. Denote the extension again by \(\mu\).

## 6. Transfer of the field generator

Use transfer of \(\mu:T\to B\) to \(G\) at \(F\), an element of order \(2d\). For a coset cycle of length \(l\mid2d\), its contribution is \(\mu(w)\) for a conjugate \(w\in T\) of \(F^l\). Lengths \(d,2d\) contribute trivially by §5. Suppose \(l<d\). Then \(w^{d/l}\sim_G t\), with \(d/l\) even. Since \(T/S\) has order at most two this power belongs to \(S\). Being involutory it belongs to \(R\). If \(w\) is outside \(S\), the power also belongs to the rotations times \(\langle t\rangle\). Indeed in this case \(T/\langle b,t\rangle\) is generated by the images of \(s,F,g\), and the only possible obstruction to the assertion would be a reflection in the power. Such a reflection cannot commute with \(w\), because \(w\) interchanges reflection parity even modulo \(\langle t\rangle\). The only rotating involutions times \(\langle t\rangle\) conjugate to \(t\) could be \(t,tz\) by (7), and \(w\) interchanges these too. Thus \(w\in S\).

Inside \(S\), every even power has zero reflection coordinate, by (8). Hence
\[
             w^{d/l}\in\{t,tz\}.
\]
The quotient \(S/\langle a,b,s\rangle\) need not retain \(t\) when \(\omega=1\), so one must also check the central shift in computing powers. Write \(w=b^j s^e F^k\) with \(k\) taken modulo \(2d\). Since \(w^{d/l}\in R\), we have \(l\mid k\). In the power with \(d/l\) factors the contribution to the exponent of \(t\) from moving the rotations past field powers is
\[
                     \omega\,j k \binom{d/l}{2}\pmod2 .
\]
Indeed the multiplier on a rotation is odd, and inversion does not affect parity. If this term can be nonzero then \(k\) is odd and \(d/l=2\), forcing \(l=1,\ d=2\). In all other cases the exponent of \(t\) is \(k/l\bmod2\), which must be one. In the exceptional case even \(k\) is excluded by the same computation, so again \(k/l\) is odd.

We conclude that every fixed coset contributes an odd power of \([c]\), and every cycle of even length contributes an even power. There are an odd number of fixed cosets since \([G:T]\) is odd. By (2), \([c]\) has even order \(d\), as \(-1\) is not among its powers. The transfer cannot be trivial, contrary to perfectness. This proves the theorem.

The count uses a cyclic subgroup \(\langle[c]\rangle\) in the target of (9). Even if \(\mu(T)\) is larger, the individual cycle contributions have just been proved to lie in that cyclic subgroup. All actions, Sylow choices, field coordinates, transporter comparisons and coset cycles are finite calculations with the input table, the matrices from III.8 and integers bounded in terms of the table order, as in Parts I–III.
