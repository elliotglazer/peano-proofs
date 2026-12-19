# The four triangles at five

Assume the first fusion case of [20-tori](20-tori.md) after lifting, at \(q=5\). We prove
\[
                              G\cong{\rm PSL}_4(5).
\]
This gives a direct alternative to [the fixed-size proof](../transfer/Five.md). The odd torus selecting the triangles in [21](21-triangles.md) has disappeared. Instead the diagonal in two opposite translation groups will supply two additional dimensions in the centralizer of either translation group. We will see how this forces the orientation of the translations on the six labels.

## 1. Two kinds of four-group

Keep \(H_z=C_G(z)\), with \(D_z\) the central product of special linear groups at \(z\). All involutions are conjugate. By 20, (1), (4) and §4,
\[
        C_G(D_z)=\langle z\rangle,\quad [H_z:D_z]=4,\qquad
                           |H_z|=28800 .
\]
Indeed \(d=g=1\). The preserving subgroup of \(H_z\) on the two factors induces all projective linear pairs with matching determinant signs. The two inner groups and a simultaneous nonsquare are available, and the kernel is \(\langle z\rangle\). An involution \(x\) interchanging the two coordinates is also available.

The four \(E_0=\langle z,v\rangle=\{1,z,v,k\}\) of 20 is stable. Its pairs of factors will be
\[
    F_{12}, F_{34}\quad\text{at }z,\qquad
    F_{13}, F_{24}\quad\text{at }v,\qquad
    F_{14}, F_{23}\quad\text{at }k.
\]
We use [21, §1](21-triangles.md) here. Its proof of the labeling by exchanges uses only 20, (5) and the involution and permutation facts of 19–20, all valid at \(d=1\). The subgroup \(T\cong C_4^2\) acts on each factor by the full split projective torus of order four. On \(F_{12}\) the letter \(z\) acts trivially and the other two act by its unique projective torus involution, and similarly for the other factors.

We will also use the four \(E=\langle z,x\rangle\). Its three involutions **interchange** the two factors at one another. Indeed \(x,z\) do so by [17, §3](17-pair.md), and \(zx\) interchanges at both ends, hence both interchange at \(zx\) by reciprocity. The three simple diagonals coincide as an actual
\[
                   \Delta\cong {\rm PSL}_2(5)\le C_G(E).
\]
For example the diagonal at \(z\) fixed by \(x\) is the one fixed by \(zx\), since \(z\) is central there. The same observation at each of the other letters and reciprocity give the assertion. Equivalently one can use the common quotients of [CommonCentre, §2](../lifting/CommonCentre.md). The odd cores at the letters are trivial, and each common-centralizer diagonal is recovered as the last derived group in its preimage.

## 2. Centralizing a diagonal of order five

Choose a Sylow five-subgroup \(U\) of \(F_{12}\) normalized by \(T\), and put \(V=U^x\le F_{34}\). The group
\[
                       D=\{u u^x:u\in U\}
\]
has order five in \(\Delta\). For each \(i\in E^\#\) it is diagonal in the two factors at \(i\), by §1. Thus there is a product \(P_i\) of order 25 from its two projections, using the unique subgroups of order five over their projective images. In particular \(P_z=UV\). The central quotient by the common involution is injective on each such product.

Set \(C=C_G(D)\) and \(M=O_{2'}(C)\). We claim
\[
   C_C(i)=P_i\rtimes E,\qquad C_C(E)=D\times E,\qquad
                        E\in{\rm Syl}_2(C).                       \tag{1}
\]
In the preserving subgroup at \(i\), centralizing \(D\) forces the action in each projective coordinate to be a translation. Indeed a matrix fixing a nonidentity translation by conjugacy is projectively a translation in that coordinate, by its fixed line and the upper triangular formula. These actions are induced by \(P_i\). The kernel is \(\langle i\rangle\) and an interchange in \(E\) is already present. Its fixed part on \(P_i\) is the diagonal \(D\), proving the first two equalities. A Sylow two-subgroup of \(C\) through \(E\) has a central involution in \(E\) by the second equality. The first equality proves the third.

We first establish
\[
                          C_M(i)=P_i\quad(i\in E^\#).             \tag{2}
\]
Each of these subgroups contains \(D\) and lies in \(P_i\). The permutation group of \(N_C(E)\) on the three involutions has odd order, by (1). If trivial, the normal complement theorem of Part I gives \(C=M E\), proving (2). If transitive, all three choices agree in size. The only alternative to (2) would be that all are \(D\), whence \(M=D\) by coprime generation under \(E\).

Suppose this latter alternative holds and set \(Y=C/D\), writing \(E\) as well for its image. We have \(O_{2'}(Y)=1\) and
\[
                    |C_Y(i)|=20,\qquad C_Y(E)=E
\]
by odd lifting in (1). A normal nonidentity two-subgroup of \(Y\) lies in \(E\), so is all of \(E\) by transitivity. That would embed \(Y/E\) in the group of six permutations of the three points, contrary to the centralizer orders. Thus a minimal nonidentity normal subgroup \(L\) of \(Y\) is a direct product of nonabelian simple groups. Every such group contains a four by Parts I–II. Hence \(L\) is simple with Sylow group \(E\), and \(C_Y(L)=1\), since this centralizer has odd order by the exact two-part and is normal.

By [Part III, r08:recognition and r08:automorphisms](../../RankTwo/08-four-recognition.tex), \(L\cong{\rm PSL}_2(s)\), with \(s\ge5\) odd. Its involution centralizer has order \(s-\eta\), for \(\eta=\pm1\) with \(s\equiv\eta\bmod4\), by the torus normalizer. This order is divisible by four and divides 20. Thus \(s\in\{3,5,19,21\}\), where 3 is below range and 21 is not a prime power. In both, the outer group has order two, so \(Y=L\) by its two-part. The centralizer order 20 forces \(s=19\).

Now \(D\) is central in \(C\) and
\[
                  C=D\times L_0,\qquad L_0=C'\cong{\rm PSL}_2(19).
\]
Indeed \(C'\) surjects onto \(Y\). If \(C'=C\), transfer to an abelian Sylow five-subgroup of order 25 would be nontrivial on the central \(D\), since it takes the power given by the prime-to-five index. Hence \(C'\) meets \(D\) trivially, proving the decomposition.

The action of \(N_G(D)\) on \(D\) has order four. In the coordinates at \(z\) identified by \(x\), the same multiplier of order four on both translation groups is realized by a preserving pair of projective diagonal matrices of nonsquare determinant. These actions exist by §1, including their exact effect on the order-five lifts. On the other hand \(N_G(D)\) normalizes \(L_0\), on which its outer image has order at most two. Squaring the indicated element, then correcting its inner action by \(L_0\), gives an element centralizing \(L_0\) and inverting \(D\). Thus some involution of \(G\) centralizes \(L_0\). This is impossible since every involution centralizer has order 28800, prime to 19. This proves (2).

Finally
\[
                  M=\langle P_i:i\in E^\#\rangle
                      \cong C_5^4 .                             \tag{3}
\]
Generation follows from (2). In \(\Delta\) choose a normalizing involution of \(D\) inverting it, given by \(\operatorname{diag}(2,2^{-1})\) projectively. It centralizes \(E\) and inverts both coordinates of each \(P_i\), since its action preserves the factors at each letter and inverts the diagonal there. Its fixed subgroup in \(M\) is \(E\)-invariant with trivial fixed group at each \(i\), hence trivial. A fixed-point-free involution on an odd group inverts it, forcing commutativity. The generators have order five. The common fixed subspace of \(E\) is \(D\), of dimension one. Each \(i\) has a fixed plane \(P_i\), so each of the three nontrivial signs contributes exactly one more dimension. This proves (3).

## 3. Centralizing a single translation group

Write \(J=C_G(U)\) and \(N=O_{2'}(J)\). Then
\[
                J=N\rtimes F_{34},\qquad C_N(z)=U.               \tag{4}
\]
Indeed \(C_J(z)=U\times F_{34}\). A swap cannot centralize \(U\), and the preserving action centralizing it has a translation on \(F_{12}\). The matching determinant sign forces an inner action on the other factor. The only involution here is \(z\), so [Part III, r01:isolated](../../RankTwo/01-isolation.tex) applied to \(J\) gives \(J=N C_J(z)\). The normal odd group \(N\) contains the central \(U\), and \(N\cap F_{34}=1\) by quasisimplicity and the center of order two. This proves (4).

The group \(T\) normalizes \(N\). On \(N/U\), the involution \(z\) acts without nonidentity fixed points by (4) and odd lifting. Thus \(N/U\) is abelian and \(z\) inverts it. At \(h=v,k\), the involution \(h\) inverts \(U\), so \(C_N(h)\) maps isomorphically onto the fixed space in \(N/U\), by odd lifting again. These two subgroups of \(N/U\) are complementary, since the two actions differ by inversion and squaring is bijective.

Each \(C_N(h)\) lies in the product of the two factors at \(h\), since it has odd order and that product has index four in \(H_h\). Its projective images are odd subgroups of \({\rm PSL}_2(5)\) normalized by the full projective torus of order four. A nonidentity such image is cyclic of order five, fixing one of the two torus eigenlines. Here are the details. The possible nonidentity odd orders divide 15. A group of order 15 is cyclic by the two Sylow counts, whereas a translation of order five has centralizer of order five projectively. An element of order three is nonsplit and its cyclic subgroup has projective normalizer preserving its two eigenlines over the quadratic field. This normalizer has cyclic part of order six and the interchanging elements invert it and have order two, so admits no element of order four. The five-subgroups are the translations relative to their unique fixed point. The only points fixed by the split torus are its two eigenlines.

Consequently each \(C_N(h)\) lies in a product of two translation groups of order five, using the odd lifts of the two projections. It is a product of the individual groups that occur, since the torus of order four inside either factor inverts the corresponding translation and fixes the opposite group. Taking the commutator with this torus recovers that coordinate. In particular
\[
                      N/U\cong\mathbb F_5^b,\qquad b\le4.         \tag{5}
\]
The previous argument used a diagonal involving \(V=U^x\). The group \(V\) need not have been chosen relative to \(T\). By (3), \(M\le J\) and \(V\) centralizes \(M\). By (4) the image of \(M\) in \(J/N\) has order five, since it contains the image of \(V\) and \(|F_{34}|_5=5\). Thus \((M\cap N)/U\) is a plane fixed pointwise by \(V\).

The action of the perfect \(F_{34}\) on (5) has trivial determinant. Its central involution \(z\) acts as minus the identity, so \(b\) is even. If \(b=2\), the noncentral subgroup \(V\) acts trivially on the entire space, hence so does the quasisimple \(F_{34}\), impossible by the action of \(z\). We conclude \(b=4\). In particular \(N\) has class at most two and
\[
        N'\le U,\qquad C_N(v),\ C_N(k)
             \text{ each contain a translation group on each of their two labels.}
                                                                    \tag{6}
\]
Their four groups of order five have independent images modulo \(U\).

## 4. Which directions commute

On each \(F_{ij}\) there are two translation groups normalized by \(T\), distinguished by their fixed eigenlines. We now give them ordered labels \(U_{ij},U_{ji}\). Their subscript order will be determined up to simultaneous reversal.

The group generated by \(T\) and the exchanges acts on these subgroups through \(S_4\). To verify the kernel assertion, modulo \(T\) the adjacent exchanges square to one, neighboring pairs satisfy the braid relation by the three-label argument of 21, §1, and the two disjoint exchanges commute. Every exchange occurs in this generated group by conjugation and the single coset in a given factor. The adjacent relations bound the quotient order by 24 by the elementary right-coset calculation of [22, §4](22-gluing.md). Its order is at least 24 by the label action. Thus the kernel on labels is \(T\) and fixes the individual translation groups. The stabilizer of \(12\) on the unordered labels is generated by the exchange in \(F_{12}\), interchanging the two directions, and the opposite exchange, fixing both. This is exactly the action on the two ordered pairs over \(12\). Label either translation group \(U_{12}\) and transport. The distinct labels do give distinct groups. Opposite factors meet in order two and adjacent labels have different signs under \(E_0\), since the central involution on one inverts the translations on the other.

Apply (6) with \(U=U_{12}\). On each adjacent label exactly one direction commutes with \(U_{12}\), and that direction belongs to \(N\). There is at least one by (6). If both commuted they would generate the whole adjacent factor by elementary elimination, whereas its central involution inverts \(U_{12}\). Transport proves this assertion with any \(U_{ij}\) in place of \(U_{12}\). Write \(N_{ij}=O_{2'}(C_G(U_{ij}))\). In particular, whenever two directions on adjacent labels both commute with a third on a label adjacent to both, their commutators belong to that third group, by (6).

Suppose first that consecutive directions commute, say \(U_{12}\) with \(U_{23}\). Then by permutation of indices all consecutive directions commute. They fill the permitted choices at each adjacent label, so distinct directions with the same initial index or the same final index do not commute. Consider \(U_{23},U_{42}\). These two commute. We have
\[
       [U_{21},U_{23}]\le U_{42},\qquad
       [U_{12},U_{42}]\le U_{23}.
\]
Indeed for the first inclusion both groups on the left lie in \(N_{42}\) by consecutiveness, and for the second they lie in \(N_{23}\). Also \(U_{12}\) commutes with \(U_{23}\) and \(U_{21}\) with \(U_{42}\). Thus \(F_{12}=\langle U_{12},U_{21}\rangle\) normalizes \(U_{23}U_{42}\). Its exchange takes \(U_{23}\) to \(U_{13}\). But \(U_{23},U_{42},U_{13}\) all commute with \(U_{34}\) by consecutiveness, and have independent images modulo \(U_{34}\) in \(N_{34}\), by (6). This is a contradiction.

The remaining commuting pattern on adjacent labels is therefore exactly
\[
                \text{common initial index or common final index}.   \tag{7}
\]
In particular, for distinct \(i,j,l\),
\[
                           [U_{ij},U_{jl}]=U_{il}.                \tag{8}
\]
The left side is contained in the right by applying (6) at \(U_{il}\), and nontrivial by (7). Here and below commutation means elementwise commutation of the indicated subgroups.

## 5. A faithful three-dimensional action

Set
\[
    A=U_{12}U_{13}U_{14},\qquad A^-=U_{21}U_{31}U_{41},\qquad
                      L=\langle F_{23},F_{24},F_{34}\rangle .
\]
Both \(A,A^-\) are elementary abelian of order 125 by (6)–(7). The group \(L\) normalizes both of them. For example \(U_{23}\) fixes \(U_{13}\) and \(U_{14}\) pointwise by (7) and opposite commutation, and it takes a generator of \(U_{12}\) to that generator times an element of \(U_{13}\), by (8). On \(A^-\) it fixes \(U_{21},U_{41}\) and moves \(U_{31}\) by \(U_{21}\). Permuting the last three indices gives the other actions. By (8) each nontrivial shear realizes all five coefficients as the acting element varies. Thus the image of \(L\) on \(A\), in bases of the three indicated lines, is exactly \({\rm SL}_3(5)\) by elementary elimination. Each \(F_{ij}\) maps onto its coordinate \({\rm SL}_2(5)\).

We verify that the action has trivial kernel. First \(C_G(A)\le J\) in the notation of §3. On \(N_{12}/U_{12}\) the group \(N_{12}\) acts trivially. The complement \(F_{34}\) acts faithfully on the plane spanned by \(U_{13},U_{14}\) in this quotient. Indeed the two elementary shears just obtained generate a group of order 120 there. It follows from (4) that \(C_G(A)\le N_{12}\). By (6) its possible extra coordinates outside \(A\) lie on \(U_{32},U_{42}\). Commuting with \(U_{13}\) forces the \(U_{32}\)-coordinate to vanish by (8) and opposite commutation, and commuting with \(U_{14}\) likewise eliminates the \(U_{42}\)-coordinate. The calculation takes place with central commutators in \(U_{12}\). Thus \(C_G(A)=A\).

If \(L\cap A\) is nonidentity it is all of \(A\) by transitivity on nonzero vectors. Then \(U_{12}\) normalizes \(A^-\), hence normalizes \(A^-\cap F_{12}=U_{21}\). The equality follows since \(A^-\) is a five-group and \(|F_{12}|_5=5\). This normalization is impossible in the special linear plane. Hence
\[
                           L\cong{\rm SL}_3(5).
\]
The identified planes have their required diagonal tori as well. Each \(R_{ij}=C_{F_{ij}}(E_0)\) fixes the two directed subgroups setwise, hence fixes their two coordinate lines in the plane action. Its order four fills the determinant-one diagonal there. Permuting the labels gives these three-dimensional identifications on all four triangles.

## 6. The overlap at torus order four

For clarity, at \(q=5\) the projective image of a special linear torus has only order two. The extension assertion of [22, §1](22-gluing.md) still holds. An automorphism of \({\rm SL}_2(5)\) is conjugation by a projective linear matrix, by III, r08:automorphisms and perfectness. If it preserves the actual cyclic torus of order four, that matrix preserves the unordered pair of eigenlines of the generator \(\operatorname{diag}(2,3)\). It is diagonal up to a signed interchange. Conjugation by a diagonal matrix extends to the triangle, and the signed interchange on the plane acts there by inverse transpose, which extends too. If the automorphism fixes the torus pointwise the interchange is impossible, since it inverts a generator of order four. A diagonal correction while fixing an adjacent plane pointwise now uses just the new coordinate.

Thus the alignment of 22, §§1–2 applies, including the cancellations in the **actual** plane tori. The paired generation and triangular argument of §§3–4 needs only that alignment, opposite commutation and generation by the six factors, proved in 20, §2. It gives \(G\cong{\rm PSL}_4(5)\). [24-catalogue](24-catalogue.md) identifies the precise tag \(A_3(5)\).

This proof uses no classification at a fixed ambient order. The only classification of a new section in the proof is the Sylow four-group result of Part III. The primes 5 and 19 enter by the two possible centralizer orders in §2. All choices are subgroup, commutation and conjugacy tests in the given table, or in its quotients and the indicated finite matrices. The four-group counts, signs, and the three- and four-dimensional vector spaces are of fixed size. No enumeration of possible ambient groups is needed.
