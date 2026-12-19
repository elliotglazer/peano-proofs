# A single outer support with a large dihedral fixed group

**Proposition OS.** Let \(J\) be a finite nonabelian simple group, \(M\) an overgroup in which \(J\triangleleft M\) has index at most two, and \(x\) an involutory automorphism of \(M\) preserving \(J\) and inducing an outer involution on it. Write \(F=C_M(x)\), \(O=O_{2'}(F)\). Suppose
\[
 {\rm PGL}_2(r)\le F/O\le {\rm P\Gamma L}_2(r),\qquad
 [F/O:{\rm PGL}_2(r)]\text{ odd},\qquad
 m=(r-\eta)_2\ge16                                      \tag{1}
\]
where \(r\) is an odd prime power and \(\eta=\pm1\). Let \(U\) be a four in \(F\cap J\) projecting into \(\Delta={\rm PSL}_2(r)\). Assume
\[
 \forall u\in U^\#\quad x^g=xu\text{ for some }g\in C_J(U).
                                                               \tag{2}
\]
Here and throughout we may work in \(M^+=M\rtimes\langle x\rangle\). If the relations were originally given in \({\rm Aut}(J)\) with \(M\le{\rm Aut}(J)\), take \(x\notin M\), as in the applications in §5.

Then one of the following holds.

1. \(|J|>r^2(r^4-1)/2\).
2. \(M=J\), and a Sylow two-subgroup of \(J\) is the wreath product of a dihedral group of order \(m\) by the transposition on two positions. Its order is \(2m^2\), and its elementary rank is four. The element \(x\) can be taken to preserve this Sylow subgroup. It exchanges the half turns \(v_1,v_2\) of the two coordinates and sends the two reflection parities in one coordinate to opposite parities in the other under the wreath identification. The exterior involutions of this Sylow subgroup are conjugate in \(J\) to \(v_1\), not to \(v_1v_2\).

The second alternative is a restriction, not an assertion of existence. In particular (1)–(2) together with the order comparison exclude the case where the determinant has to be supplied from outside \(J\). The proof does not use the catalogue status of \(J\). It uses the proved identification in Part IV at rank two, then a fixed-group calculation for its matrix answer.

## 1. At the inner four

Write \(N=N_{M^+}(U)\), and \(N_0\) for the subgroup acting evenly on the three nonidentity members of \(U\). In \(C_{M^+}(x)=F\times\langle x\rangle\) the simultaneous centralizer of \(U\) has Sylow group \(E=U\langle x\rangle\), and its normalizer there induces \(S_3\) on \(U\). That is, the normalizer of \(U\) in \(C_{M^+}(x)\) has two-part sixteen. These statements follow by the projective quaternion calculation of [22 §1](../projective/22-dihedral.md) and the inner-reflection calculation of [30 §1](../projective/30-four.md). The odd kernel does not change them. Take the full normalizer over the quotient four and correct by that kernel to preserve \(U\). A Sylow two-group of the normalizer over \(E\) has an involution \(d\in J\cap F\) inducing a transposition, since at \(m\ge16\) the reflection performing it can be chosen in \(\Delta\). The preimage of \(\Delta\) intersects \(J\) in odd index there, as \(M/J\) has order at most two, \(O\le J\) and \(\Delta\) is perfect.

Choose \(A\) Sylow at two in \(N_0\) by normalizer ascent from \(E\). This ascent is strict initially by (2): the subgroup of \(C_J(U)\) normalizing \(E\) induces all four translations on \(xU\), so its Sylow image does also. Every two-group of \(N_0\) centralizes \(U\). The part of [01 §1](../projective/01-eight.md) **before transfer**, applied in \(N_0\), gives
\[
  \Phi=\Phi(A),\qquad A/\Phi\simeq C_2^3,\qquad x^A=x\Phi,
  \qquad U\le\Phi .
\]
The hypotheses are the Sylow assertion at \(x\) in \(N_0\), the order-three action on \(E\) and absence of square roots of \(x\), immediate here from the quotient by \(M\). The inclusion of \(U\) follows at the first strict ascent because it is the invariant complementary plane in \(E\). The group \(\Phi\) is abelian inverted by \(x\), since all of \(x\Phi\) consists of involutions. Also \(\Phi[2]=U\) since \(C_A(x)=E\). Put \(B=A\cap M\). Its image in \(A/\Phi\) is the invariant plane of the order-three action supplied by the ascent, as \(M\) is normal and \(x\notin M\).

Here are the normalizer details, in the notation of [22 §§3–4](../projective/22-dihedral.md). The odd image of \(N_{N_0}(A)\) on \(A/\Phi\) preserves this plane and contains the three-cycle, so has order three. It identifies with the action on \(U\) by the Frattini kernel lemma and Sylow adjustment from \(C_{M^+}(U)\). In particular the two cyclic factors of \(\Phi\) have equal order \(n\ge2\), since otherwise their highest nonzero power would be an invariant line. Lift the transposition on \(U\) into \(N_N(A)\) by the same adjustment. It preserves the unique nonzero fixed point \(x\Phi\), so adjust by \(A\) to fix \(x\) itself. The resulting normalizer at \(x\) has two-part sixteen. Sylow conjugacy there permits the choice of \(d\) above with \(d\) normalizing \(A\). Thus
\[
    T_0=B\rtimes\langle x,d\rangle\in{\rm Syl}_2(N),\qquad
    \langle x,d\rangle\simeq C_2^2,\qquad
        d\text{ acts by a transposition on }U,\ B/\Phi .        \tag{3}
\]
The action of the three-cycle on \(B/\Phi\) has no fixed line, so \(B\le J\) by the quotient \(M/J\), using also \(\Phi\le J\) by squares and commutators in the abelian quotient \(M^+/J\). Write \(T\in{\rm Syl}_2(M^+)\) through \(T_0\) and \(S=T\cap M\).

## 2. When the normalizer contains a full Sylow subgroup

Suppose \(T=T_0\). Then \(S=B\langle d\rangle\le J\), so \(M=J\). Its exponent is at least \(m\) by (1), while it is at most \(4n\), by its two successive elementary quotients over \(\Phi\). Hence \(n\ge4\).

We verify that \(B\) is abelian of type \(C_{2n}^2\). Use additive notation on \(\Phi\) and let \(\rho_b\) be the action by conjugation of \(b\in B\). These operators are involutory or the identity. Their reductions modulo two are trivial, since the image is a two-group normalized by the three-cycle. The map
\[
    B/\Phi\longrightarrow\Phi/2\Phi,\qquad b\Phi\longmapsto [b,x]\bmod 2\Phi
\]
is a linear isomorphism, because \(x\) inverts \(\Phi\), acts trivially on \(A/\Phi\), and the commutators cover \(\Phi\), by \(x^A=x\Phi\). Also \(b\mapsto b^2\bmod2\Phi\) induces a linear map on these same planes. Indeed \(B/2\Phi\) is abelian, as its commutator pairing on the first plane is alternating into the second and an order-three invariant such pairing is zero.

This square map is an isomorphism. For \(n=4\) a zero map would give exponent at most four in \(B\), impossible at \(m\ge16\). For \(n\ge8\), first \(\rho_b=1\bmod4\). In fact \(\det\rho_b=1\) since the determinant character of \(B/\Phi\) is invariant under the three-cycle. Write \(\rho_b=I+2D\). Squaring modulo eight gives \(D^2=D\bmod2\), while the determinant gives trace zero modulo two. Thus \(D\bmod2\) is zero or the identity. The resulting map \(b\Phi\mapsto D\bmod2\) is additive and invariant under the three-cycle, so zero. Now put \(w=[b,x]\). Expanding \((b w)^2=(b^2)^x\) gives
\[
                        2 b^2=-(1+\rho_b)w
\]
on \(\Phi\). Thus \(b^2\) and \(w\) agree modulo \(2\Phi\). This proves the square assertion in both cases, by equivariance and irreducibility when \(n=4\).

If any action on \(\Phi\) were nontrivial, take the largest \(j\) such that all \(\rho_b\equiv I\bmod 2^j\). The nonzero map
\[
       b\Phi\longmapsto(\rho_b-I)/2^j\bmod2
\]
is additive and equivariant. Evaluating the resulting matrix on \(a^2\bmod2\Phi\) gives a bilinear map on \(B/\Phi\), alternating because \(b\) fixes \(b^2\). As before it vanishes by the order-three action, contrary to the square isomorphism. Hence \(B\) centralizes \(\Phi\), and the alternating commutator on \(B/\Phi\) now has values in \(\Phi[2]\), so again vanishes. The basis of squares gives the claimed abelian structure. Choose \(b\) so \(b,b^d\) are independent modulo \(\Phi\). Then \(S\) is wreathed with cyclic factors of order \(2n\).

By [Part IV, Chapter 22](../../FinalRank/22-catalogue.tex), \(J\) in this case has an index of type \(A_2\) or \({}^2A_2\). If \(|J|\le r^2(r^4-1)/2\), apply [LineCentralizers §1](../outer/LineCentralizers.md) to \(C_J(x)\), using (1) and (2). Both remaining parameters there are \(r\le7\), whereas \(m\ge16\). This proves the first alternative.

## 3. Sixteens

Suppose \(T>T_0\). By [24 §2, (7)](../projective/24-sylow.md), if \(n>2\) then \(U=Z_2(T_0)[2]\) is characteristic in \(T_0\), impossible by normalizer growth. The cited calculation uses (3), the inversion action, and the commutator isomorphism of §2, valid also here. Thus \(n=2,\ \Phi=U\). By the alternating pairing argument \(B\) is abelian. If \(B=C_4^2\), the isomorphisms by squaring and by commutation with \(x\) agree, since both respect the full symmetric action. Then \(x\) inverts \(B\) and \(d\) interchanges a basis. The abelian group \(B\) is characteristic in \(T_0\) as the unique abelian subgroup of order sixteen: each nonidentity member of the acting four fixes exactly four elements of \(B\), and the common fixed group has order two. This makes \(U\) characteristic, again impossible. Thus \(B\) is elementary of order sixteen.

Write the binary coordinates of \(B\) as \(z,s,v,w\), in that order, with \(U=\langle z,s\rangle\). Choose them to give the following images of basis vectors, numbering vectors by \(1,2,4,8\) and their sums, and denoting actions on the right:
\[
   x=[1,2,5,10],\qquad d=[1,3,4,12],\qquad h=[2,3,8,12].
                                                               \tag{4}
\]
Here \(h\) is the action of a three-cycle at \(x\), normalizing \(A\) and \(B\). To justify the choice, restrict the normalizer of \(A\) inside \(N\cap C_{M^+}(x)\) to \(B\). Its kernel on \(U\) in this image consists of shears to \(U\), since commutation with \(x\) identifies \(B/U\) with \(U\). This kernel has order at most two since the simultaneous centralizer of \(U,x\) has two-part eight and already contains \(U\) in the kernel on \(B\). Thus the image is generated by its central \(x\), the transposition \(d\) and an element of order three \(h\) inverted by \(d\). The \(d\)-module \(U\) has an invariant complement: choose a lift of a moving vector of \(B/U\) and its \(d\)-translate. Average that section over \(h\), retaining \(d\)-equivariance. Now choose \(s\) moved by \(d\), \(z=s+s^d\), and use the inverse on this complement of the isomorphism \(x-1\) to choose \(v,w\). Replacing \(h\) by its inverse if needed gives (4). Its order-three action can be lifted in \(J\) by taking the odd part, since \([M^+:J]\) is a power of two.

Since \(T_0\cap M=B\langle d\rangle\) has a unique elementary sixteen, \(B\) is characteristic in \(T_0\). Thus \(N_T(B)>T_0\). Also \(C_{M^+}(B)\) lies in \(N\) and has Sylow subgroup \(B\). Indeed it lies in \(C_{M^+}(U)\), where \(A\) is Sylow. Any enlargement of \(B\) in a two-subgroup centralizing \(B\) would therefore have order 32 with \(B\) central, hence would be abelian. But \(A=B\langle x\rangle\) is nonabelian. In particular \(C_{M^+}(B)\le M\), since the quotient by \(M\) has order two.

Set \(Q=N_T(B)/B\), now faithfully acting on the binary space. Its stabilizer of \(U\) is precisely \(\langle x,d\rangle\) in action notation. The first strict normalizer of this four in \(Q\) must fix \(d\) and interchange \(x,xd\), since the subgroup from \(M\) is normal of index two and fixing \(x\) would preserve \(C_B(x)=U\). After multiplying by \(x,d\), the new operator can be taken as
\[
                      g=[1,6,4,12+\epsilon],\quad\epsilon=0,1.
\]
Indeed it fixes the common central vector \(z\), sends \(v\) to \(v\) up to \(z\), and sends \(s\) to \(s+v\) up to \(z\). The two adjustments remove these \(z\) terms. The relations with \(d\) and \(x\) then prescribe the last column up to \(z\).

This gives all of \(Q\). In fact \(Q_0=\langle g,x,d\rangle\) is dihedral of order eight, with center \(\langle d\rangle\). Its normalizer preserves \(V=C_B(d)=\langle z,v\rangle\), the line of \(z\) and the unique fixed line \(sV\) on \(B/V\). Thus the normalizer takes \(U\) to \(U\) or \(U^g\). Inside \(Q\) the stabilizer of \(U\) already has order four, so normalizer growth gives \(Q=Q_0\).

The image of \(N_S(B)\) is \(\langle d,g\rangle\) or the cyclic group generated by \(a=gx\). In the cyclic case \(\epsilon=1\) is impossible: multiplication of the four binary columns gives
\[
                        h h a h a h d a h a h a=x .
\]
This writes the action of \(x\) as that of an element of \(M\), contrary to \(C_{M^+}(B)\le M\). For \(\epsilon=0\) in the cyclic case, \(B\) is the unique elementary sixteen of \(N_S(B)\), since any other one would have to meet \(B\) in at least an eight fixed by \(d\). Hence \(S=N_S(B)\) and \(T=N_T(B)\). Move a Sylow subgroup of \(C_M(x)\) with \(x\) into \(T\), writing \(x'\in xS\) for the image of \(x\). If the action of \(x'\) is \(x\) or \(xd\), then its fixed group in \(S\) has order at most eight, since it fixes four elements of \(B\) and centralizes just two elements in the cyclic quotient. If the action is \(g\) or \(gd\), it fixes an elementary eight in \(B\). Neither is possible in view of the full dihedral fixed group of order \(2m\).

## 4. The two shears

We therefore have \(W=N_S(B)\) with \(W/B=\langle d,g\rangle\). In particular \(|W|=64\). We have \(S>W\). Otherwise the same transport of \(x'\) can have only actions \(x,xd\), since \(xg,xdg\) have order four. Each centralizes at most eight elements of \(W\). The operators of \(W/B\) are shears from \(B/V\) to \(V\). Their lifts centralize \(V\). For a lift \(y\) of \(g\) the displacement of \(d\) belongs to \(V\): the element \(d^y\) belongs to \(dB\) and is involutory. Consequently \(y^2\in V\) since it commutes with \(d\). Thus the squares and commutators in \(W\) lie in \(V\).

There must be another elementary sixteen \(B'\) in \(W\), since otherwise \(B\) is characteristic there. For \(\epsilon=1\), all three nonidentity shears are invertible as maps \(B/V\to V\). Thus \(B'\) meets \(B\) exactly in \(V\) and maps onto \(W/B\). Every involution in \(W\) belongs to \(B\) or \(B'\), since a product of elements from the two sets outside the intersection has nontrivial square, given by the shear. These are the only two sixteens. The normalizer of \(W\) in \(S\) must interchange them and has order 128, since the stabilizer of \(B\) is \(W\). Any involution in this normalizer outside \(W\) fixes no involution in \(W\) outside \(V\), so there is no new elementary sixteen. By generation \(W\) is characteristic in this normalizer, and \(S=N_S(W)\) by growth. But the exponent of \(S\) is then at most eight, contrary to (1).

Thus \(\epsilon=0\). Set
\[
            v_1=v,\qquad v_2=v+z,\qquad s_1=w,\qquad s_2=w+s .
\]
The two operators \(g,gd\) add \(v_i\) to \(s_i\) on the respective planes and fix the other basis vectors. They are interchanged by \(x\). The image of \(B'\) in \(W/B\) contains one of these operators since the third one is an invertible shear. Hence take involution lifts \(y_1,y_2=y_1^x\) of the two operators. Their commutator is fixed by \(x\) since it is central of exponent at most two in \(W\). Thus it is \(1\) or \(z\). In the latter case replace them by \(y_1 s_2,y_2 s_1\); this changes the commutator by \(v_1 v_2=z\). Now \(W\) is the product of the two matched dihedral eights generated respectively by \(s_i,y_i\), with central involutions \(v_i\). The actions of \(h\) and \(h^g\) generate independent three-cycles on the two punctured planes. Indeed \(h\) cycles each plane and \(g\) inverts one cycle while fixing the other. Both \(h,h^g\) are realized in \(J\), so all six single-coordinate colors and all nine two-coordinate colors satisfy exactly the required conjugacies of [TD (1)](TerminalDihedrals.md). In particular \(s=s_1s_2,\ z=v_1v_2\) and \(U=\langle z,s\rangle\).

Apply [DihedralAscent](DihedralAscent.md). In its first alternative apply [SwappedDihedrals](SwappedDihedrals.md) to the preimage of \(\Delta\) in \(F\), which lies in \(J\), contains \(U\) and has odd kernel over \(\Delta\). This gives the strict order inequality. Its second alternative is precisely the remaining case of OS, including the parity statement since the transposing involution in the wreath coordinates sends the original reflection to the opposite parity, whereas \(x\) preserves the original parities.

## 5. Scope of the reduction

In [34 §§2–4](../projective/34-descent.md) take the single support with outer \(x\), with odd field projection **in** \(C_J(x)/O_{2'}(C_J(x))\), and \(m\ge16\). In [39 §§1–3](../projective/39-support.md) take the same conditions and assume also that the centralizer of \(\Delta\) in that quotient is trivial. In both cases the shifts are (2) by [InnerShifts](InnerShifts.md). Here \(\Delta\) is the smaller projective group of parameter \(r\).

If the fixed quotient in \(J\) already contains \({\rm PGL}_2(r)\), put \(M=J\). Otherwise take a determinant involution \(\sigma\) on the smaller projective group in the preimage of the split \({\rm PGL}_2(r)\) of 34 (2) or 39 (1). It has an involutory lift by the odd kernel. Its action on \(J\) preserves the fixed group and induces the prescribed action on its terminal simple quotient, by the coordinate identification in those papers. In particular \(\sigma\) commutes with \(x\) in \({\rm Aut}(J)\). Use these two automorphisms and take \(M=J\langle\sigma\rangle\). Then \(\sigma\notin J\) and \(x\notin M\), since either forbidden equality would supply the determinant already in \(C_J(x)\). We have \(C_M(x)=C_J(x)\langle\sigma\rangle\). Its odd core is the original one by index two. No additional centralizer of \(\Delta\) appears, since the original image meets the determinant subgroup trivially modulo \(\Delta\) when the field projection is odd and \({\rm PGL}_2(r)\) is absent. This proves (1), including the upper embedding by the ordinary automorphism action on \(\Delta\).

With the order bound \(|J|\le|{\rm PSL}_2(r^2)|\) this gives the following short remaining list **for this route**.

* In the range just stated only the transposing wreath product in OS can survive, and only when the determinant is already internal. Separate presentation or application-specific information on \(J\) may exclude that shape. The rank test requires an elementary group of rank at least five in \(J\) itself.
* This argument does not address \(m=8\), even field projection on the smaller group, the extra centralizing involution allowed in 39 (4), or inner \(x\). These restrictions concern this local proof only; consult the separate [projective reduction](../projective/README.md) for the coverage of other arguments. In particular the test \(m\ge16\) here refers to \((r-\eta)_2\), not the order of the Sylow subgroup on the original parameter \(q=r^2\).

All inductions in this argument increase a subgroup in a fixed table or run along the square layers of a finite abelian group. The actions in §3 are on sixteen bit-vectors; the one displayed word can be checked on four basis vectors. The only induction beyond these operations is the already established low-rank identification called in §2.
