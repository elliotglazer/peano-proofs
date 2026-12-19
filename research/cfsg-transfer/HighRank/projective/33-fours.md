# The involution labels in a local elementary group of order sixteen

## 1. Setup and conclusion

Retain [32 §§1–2](32-field.md), including (1) there. In particular \(S\) is Sylow at two in \(H=C_G(t)\), the projection is through an odd kernel, \(L={\rm PSL}_2(q)\) in the quotient, \(q=r^2\) odd, \(2m=(q-1)_2\), \(m\ge4\), and the two-part \(d\) of the field image is at least two. Use the coordinates and right conjugations of 32. By its theorem the lift of \(h=\phi^{d/2}\) has order two. Use the same letter for a choice of lift to \(S\). Put
\[
      D=\langle a,s\rangle,\qquad
      J=D\times\langle t,h\rangle,\qquad A=Z(J)=\langle z,t,h\rangle,
      \qquad\mathcal T=t^G .
\]
For a choice of reflection \(s_0\) in \(D\) specified in §2 put \(s_1=a s_0\), and set
\[
        h_0=h,\quad h_1=hz,\quad
        U_i=\langle z,s_i\rangle,\quad B_i=\langle t,h_i\rangle,
          \qquad E_i=A\langle s_i\rangle=U_i\times B_i .             \tag{1}
\]
The following list is necessary. Label a row by the elements of \(\mathcal T\) in \(A\).

| Row | \(\mathcal T\cap A\) | \(\mathcal T\cap E_i\) |
|---|---|---|
| I | \(\{t,tz\}\) | \(tU_i\) |
| II | \(\{t,v\}\), \(v=h\) or \(th\) | \(\{t,v\}\) in \(E_0\), and \(\{t\}\cup vz U_1^\#\) in \(E_1\) |
| III | \(\{t,tz,v,vz\}\), \(v=h\) or \(th\) | \(tU_i\cup vU_i\) |

In II one may have to exchange the two indices, using \(hz\) as \(h\) after the exchange. Row II requires the pure field image on the two-part. Row III requires all lifts of outer elements to commute with the lift of the field involution **modulo \(L\)** in \(X=H/O\). In every row \(S\) is strictly smaller than a Sylow subgroup of \(G\).

## 2. Elementary groups and their point stabilizers

All rank-four elementary subgroups of \(S\) lie in \(J\). Indeed by 32 the only involutions outside \(J\) could be diagonal involutions of the split determinant subgroup. An elementary subgroup containing one of these cannot include a field involution, since their product would have the forbidden mixed label. The group on the diagonal side lies in a product of \(\langle t\rangle\) and a dihedral group and has rank at most three. Within \(J\) every rank-four elementary subgroup contains \(A\) and projects onto a four in \(D\). Such fours consist of the half-turn and two opposite reflections with the identity. Up to \(D\)-conjugacy they have two possibilities, distinguished by reflection parity. Together the elementary subgroups generate \(J\), which is therefore characteristic in \(S\).

We justify the choice of \(s_0\). In \(L\), the centralizer of the action of \(h\) is \({\rm PGL}_2(r)\) in suitable coordinates. In fact \(h\) is a semilinear involution for the extension of degree two, represented by the coordinate field map or its product with the coordinate interchange. Both have a basis of fixed vectors. For the latter take \((1,1)\) and \((u,u^r)\), \(u\notin\mathbb F_r\). A projectivity commuting with the field map in a fixed basis has its matrix over the fixed field up to scalar, by dividing by a nonzero entry. All determinants over that field are squares over the large one. This gives the asserted centralizer.

The group \(D\) is Sylow in this centralizer since it is Sylow in \(L\). Its intersection with the inner \({\rm PSL}_2(r)\) of this centralizer has index two. The rotation \(a\) lies outside that inner group. Indeed the two possible projective torus orders there are \((r-1)/2,(r+1)/2\) with two-parts at most \(m/2\), whereas \(a\) has order \(m\). Thus choose a reflection \(s_0\) lying inside the inner group, and \(z\) also belongs to it. The normalizer of \(U_0\) in \(L\) acts as the full symmetric group on \(U_0^\#\), already by elements centralizing \(h\). The three-cycle is obtained inside \({\rm PSL}_2(r)\) by the determinant-one quaternion calculation of [22 §1](22-dihedral.md), which also works at \(r=3\). An order-four root \(a^{m/4}\) of \(z\) induces a transposition. The projectivity \(b\) of 32 interchanges the two reflection parities and takes \(h\) to \(hz\) in its action on \(L\). This proves the corresponding assertion on \(U_1\), since two reflections in one parity are conjugate by a power of \(a\) centralizing \(h,hz\). These actions lift to \(H\) normalizing the respective \(E_i\), by correcting lifts through \(O\) by Sylow conjugacy on the inverse image of \(E_i\). They centralize \(B_i\) pointwise. To verify centralization in \(X\) itself, a commutator of a member of \(L\) with \(h_i\) lies in \(L\) and if trivial on \(L\) is therefore trivial.

In fact
\[
                {\rm Aut}_{H}(E_i)= {\rm GL}(U_i)
                     \quad\text{fixing }B_i\text{ pointwise}.       \tag{2}
\]
The subgroup induced by \(H\) must preserve \(U_i\), by intersection of the projected \(E_i\) with \(L\). The kernel on \(U_i\) fixes \(t\) as well and can only shift \(h_i\) by a member of \(U_i\langle t\rangle\), because its induced action on \(E_i/U_i\) fixes \(t\). Thus this kernel is a two-group. No nontrivial shift occurs. To see it on any Sylow two-subgroup of \(N_H(E_i)\), put that subgroup and \(E_i\) into \(S\) by conjugation in \(H\), bringing the elementary group to one of the groups (1). An element of \(S\) preserving this group has even determinant parity. An odd parity would interchange the two parities of the reflection in the projected inner four, by the explicit rotation, reflection and field actions. The even parity subgroup of \(S\) centralizes \(h,z\). Indeed it acts by \(D\) and powers of \(\phi\) downstairs, and modulo \(L\) lies over the cyclic pure field subgroup in a central extension, hence an abelian group. These two checks give commutation in \(X\) by 32 §2. The kernel on the inner four is therefore trivial on the whole elementary group, proving (2).

There are at most two \(H\)-classes of rank-four elementary subgroups, with representatives (1). A determinant change in \(S\) exchanges the two classes under \(D\). In its absence the classes are distinct also in \(H\). Indeed the centralizer of the projective four in \({\rm PGL}_2(q)\) is the four itself, by the two eigenlines and an interchange as in 22 §1. Its whole automizer is already obtained inside \(L\). Thus its projective normalizer has trivial determinant class. Field changes alone preserve the parity classes.

## 3. Counting the labels

Fix \(E=E_i\) and for this section use additive notation in \(E\). Write \(U=U_i,\ B=B_i,\ M={\rm Aut}_G(E),\ \mathcal D=E\cap\mathcal T\). For every \(x\in\mathcal D\), the stabilizer \(M_x\) has order six by (2) transported from \(t\), and acts on a decomposition \(E=U_x\oplus B_x\) by the full linear group of \(U_x\) fixing \(B_x\) pointwise, where \(x\in B_x\). Its fixed plane and moving plane are intrinsic. The number of orbits of \(M\) on \(\mathcal D\) is at most two. Indeed for each \(x\) use a conjugacy taking \(x\) to \(t\) and record the \(H\)-class of the transported \(E\). Two records coincide exactly when \(x\)'s are \(M\)-conjugate. The orbits have equal length by the common stabilizer order.

We have \(U^\#\cap\mathcal D=\varnothing\). Otherwise a transvection in \(M_t\) whose change has image \(\langle u\rangle\) for \(u\in U^\#\cap\mathcal D\) would fix \(u\), hence belong to \(M_u\). Its change would have image in \(U_u\), disjoint from \(\langle u\rangle\le B_u\). The same exclusion works at every \(x\in\mathcal D\).

Write \(\ell=|\mathcal D\cap B|\). The remaining labels are triples
\[
                   b+U^\#,\qquad b\in B^\#,
\]
since these are precisely the nonfixed orbits under \(M_t\) outside \(U\). Write \(j\) for their number. Then
\[
           |\mathcal D|=\ell+3j,\qquad |A\cap\mathcal T|=\ell+j.    \tag{3}
\]
For any \(x\in\mathcal D\) the number \(|B_x\cap\mathcal D|\) equals \(\ell\), since it is between one and three and is determined modulo three by \(|\mathcal D|\).

Suppose \(x=b+u\) is in such a triple. The transvection centered at \(u\) in \(M_t\) fixes \(x\), hence fixes the plane \(B_x\). Its fixed hyperplane \(B+\langle u\rangle\) contains the distinct planes \(B,B_x\). Their intersection is a line whose nonzero vector is not in \(\mathcal D\), for a common label would have stabilizer of order six containing both stabilizers, making the planes equal.

* If \(\ell=3\), this forbids every triple.
* If \(\ell=2\), let \(c\) be the unique nonlabel in \(B^\#\). The intersection just found is \(\langle c\rangle\). Thus \(x+c\) is the second label of \(B_x\), so \(b\ne c\) by exclusion on \(U\), and the whole triple \(b+c+U^\#\) occurs. Consequently \(j=0\) or \(j=2\). In the second case the triple representatives are the two labels of \(B\).
* If \(\ell=1\), only \(j=0,1\) are possible. For \(j=2\) the seven labels would give a single orbit and \(|M|=42\). The Sylow seven would be normal by its Sylow count, but its normalizer in \({\rm GL}_4(2)\) has order 21. Indeed an order-seven operator has an irreducible three-space and a fixed line, and on the former its normalizer acts by scalars and field changes of the field of eight elements. For \(j=3\) the ten labels would give \(5\mid |M|\). But in that case \(U\) is the unique plane entirely avoiding the labels. The only nonlabels outside \(U\) are the other two nonzero vectors of \(B\), their sum is \(t\), and adding either to a nonzero member of \(U\) gives a label. The plane stabilizer has order \(2^4\cdot6^2\), impossible.

In particular for four labels the action is transitive. Two orbits of length two would force a second label fixed by \(M_t\), contrary to \(\ell=1\). The image then acts as the full symmetric group on the four labels, since the stabilizer acts faithfully on the other three. For eight labels the two possible orbit sizes are eight or four.

Restore multiplicative notation. The size of \(\mathcal T\cap A\) could be three only for \(\ell=3,j=0\). In the other group \(E_{1-i}\), the two field labels would then be outside the new fixed plane, giving \(\ell=1,j=2\), excluded. Size four gives row III. Size two gives row I if \(tz\) is present, and row II otherwise. In row II the two elementary groups have different label counts and so cannot be interchanged in \(H\), proving the assertion on the determinant. In III a determinant change acts on \(A\) by fixing \(t,z\) and sending \(h\) to \(hz\) times the commutator with \(h\) modulo \(L\), an element of \(\langle t\rangle\). Row III permits only the trivial commutator. The odd parts cannot contribute a commutator since \(X/L\) is abelian modulo its central subgroup of order two. This proves the assertion on the lifts.

## 4. The singleton and the Sylow order

We first check that \(N_G(A)\) controls fusion within \(A\) of the members of \(\mathcal T\) there. Indeed \(C_S(A)\) is Sylow in \(C_G(A)\), since \(C_G(A)\le H\), \(S\) normalizes \(A\), and the centralizer is normal in the normalizer. Also \(C_S(A)\) contains \(J\), which is generated by its elementary groups of rank four and contains every such group in \(C_S(A)\). If \(x\in A\cap\mathcal T\), take a conjugator sending \(x\) to \(t\). It sends \(J\) into \(H\). Conjugate further by \(H\) to put this image into \(S\). It must be \(J\) by its generators and order. The composite normalizes \(A\). Likewise any element of \(N_G(A)\) can be adjusted by \(C_G(A)\) to normalize \(C_S(A)\), hence \(J\), so the induced action fixes \(z\), which is the unique involution of \(J'\).

Suppose \(\mathcal T\cap A=\{t\}\). Then \(S\) is Sylow in \(G\), since its normalizer preserves \(J,A\) and fixes \(t\). No other involution in \(J\) belongs to \(\mathcal T\) by (3). By isolation in III.1 there must be a diagonal involution in \(S\) conjugate to \(t\), so the determinant extension splits. In particular the full group in (3) of 32 occurs. Use a lifted rotation \(b\) and a lift \(F\) of \(\phi\) as in 32, now with \(F^d=1\). The only commutation ambiguity modulo \(L\) is
\[
                           b^F=b^c t^\omega .
\]
If \(\omega=0\), then \(t\notin S'\) since \(S/D\) is abelian and \(t\notin D\). But \(t\) is the only central involution in its class in \(S\). Indeed central members of \(S\) centralize \(D\), hence among involutions lie in \(A\) by the calculation of 32 §3. Transfer to \(S/S'\) at \(t\) therefore gives the nontrivial image of \(t\), a contradiction. Here the count of [31 §1](31-transfer.md) works verbatim in the abelianization since the individual summands have order at most two.

If \(\omega=1\), take the diagonal reflection \(y=bs\). Its conjugate by \(F\) is \(b^c s t\), conjugate by a rotation to \(yt\) since \(c\) is odd. All diagonal involutions in \(S\) are thus \(H\)-conjugate. In \(E_*=\langle t,z,y\rangle\) exactly five involutions are in \(\mathcal T\), the four diagonal involutions and \(t\). This eight is maximal elementary in \(G\): any elementary overgroup lies in \(H\) and, after moving into \(S\), still contains a diagonal involution, excluding rank four. All maximal elementary eights through \(t\) are \(H\)-conjugate. In \(J\) every eight through \(t\) extends to rank four by the elementary subgroups of the dihedral group. Outside \(J\) all such eights are generated by \(t,z\) and a diagonal reflection up to the \(t\) factor, and the rotations act transitively on the odd reflection parity. Thus the orbit argument of §3 at \(E_*\) makes its normalizer transitive on the five labels. This contradicts \(5\nmid|{\rm GL}_3(2)|\).

Finally, if \(S\) were Sylow in \(G\), the group \(N_G(J)\) would have Sylow subgroup \(S\), which normalizes \(J\) and fixes \(t\). Its orbit on \(t\) would have odd size. By the first paragraph this orbit is exactly \(\mathcal T\cap A\), of size two or four. Hence \(S\) is not Sylow in \(G\).

All the actions here are induced on subgroups of the given table. The only linear groups newly used for the label counts have binary dimensions two, three and four. The argument uses finite subgroup tests, Sylow matching and the power computations in 32.
