# The central involutions required at index 14

Let \(D\) be nonabelian simple and supplied with an accepting v2 certificate at index 14. Let \(S\in\operatorname{Syl}_2(D)\). Then
\[
    1\ne T=\Omega_1 Z(S)\cap\gamma_3(S),
       \qquad C_D(t)\ \text{is nonsolvable for every }t\in T^\# .
\]
Here \(\gamma_3(S)=[[S,S],S]\). This suffices in the setting of [SporadicActors §1](SporadicActors.md). Any 2-group acting on \(D\) and preserving \(S\) fixes at least one member of \(T^\#\). Its centralizer is a proper invariant subgroup over \(S\), contrary to the required solvability.

We use a direct upper bound on the 2-part and a direct lower bound on a particular 2-subgroup. We allow a factor of four between them. This avoids proving an exact order or determining the general centralizer structure of the presentation.

## 1. A pair stabilizer in a ternary action

Use the seven matrices \(a,b,c,d,e,f,g\) of the ONan tuple in [B6](../../B6/rank-data.json) on columns of height 154 over \(\mathbf F_3\). The file, source credit, literal relators and row-major unpacking are specified in [SporadicLifts §2](SporadicLifts.md). The checks are in [actor-data.mjs](actor-data.mjs) and [onan.mjs](onan.mjs). Verify all inverse products, nonidentity of the assignment and all 29 relators. By [F2](../transfer/Fixed.md), \(D\) is isomorphic to the generated matrix group. In particular no nonidentity scalar belongs to it.

The following orbit and refinement tests describe the entire upper-bound computation. They use projective lines numbered from zero. A vector representing a line is normalized with first nonzero coordinate one. Find the common fixed space of
\[
                              ab,bc,cd,de,ef .
\]
It has dimension one. Start with its line, and append new lines by processing listed lines in discovery order and applying the seven matrices on the left in alphabetic order. Compare normalized vectors in full. The list closes at 122760 lines. Denote it by \(\Omega\) and the representative of line \(i\) by \(v_i\).

For clarity we give the procedure finding the invariant form used for the next count. Find the one-dimensional simultaneous fixed space for the transposes of the same five products. Take a nonzero vector \(u\) in it and a nonzero initial vector \(v\) from the preceding fixed space. The replay starts the fixed-space eliminations with the standard basis in order and deletes the first vector on which each successive equation is nonzero after clearing the equation on the other basis members. Use corresponding columns \(v,u\). Extend this list by processing independent column pairs \(x,y\) in discovery order and forming \(hx,h^{-\mathrm T}y\) for each generator \(h\). Eliminate the new first column on the previous pivots in coordinate order, using the same operations on the second. Retain the pair only for a new pivot, normalizing the pivot to one. Back substitution at rank 154 gives \(F\) carrying the first columns to the second. Verify explicitly
\[
 F=F^{\mathrm T},\qquad F\text{ invertible},\qquad
 h^{\mathrm T}Fh=F,\qquad v_0^{\mathrm T}Fv_0=2 .
\]
The sign of \(u\) can be chosen for this normalization. It follows that all \(v_i\) have norm two. Use perpendicularity for this form.

The first six letters fix line 0. Enumerate their orbits by appending images under these six generators to each new orbit until closed. For the first member \(i\) of each orbit, take the number of lines in \(\Omega\) perpendicular to both 0 and \(i\), by testing the two dot products against \(Fv_0,Fv_i\). The count is constant on that orbit.

| \(i\) | Orbit size | \(i\perp 0\) | Common count | Color |
|---:|---:|:---:|---:|---:|
| 0 | 1 | no | 70623 | 0 |
| 1 | 58653 | yes | 40662 | 1 |
| 10 | 52136 | no | 40545 | 2 |
| 14 | 5586 | yes | 40830 | 3 |
| 30 | 6384 | yes | 40830 | 3 |

For any two lines use as color the entry determined by their common count. This is a \(D\)-invariant symmetric function \(\chi\). For efficient evaluation of \(\chi(i,j)\), take a word sending 0 to \(i\) from the orbit tree and read the table color of the image of \(j\) under its inverse. In particular **the full stabilizer \(D_0\)** has orbit of size 58653 on 1. It contains the six-letter subgroup and only the second orbit has color 1. No distinction between the last two orbits is needed.

## 2. The order bound

Let
\[
        U=\{i\in\Omega:\chi(0,i)=\chi(1,i)=3\}.
\]
This set has size 1170. It is invariant under the ordered-pair stabilizer \(D_{0,1}\). Use the following three partitions of \(U\).

1. For \(i\in U\), count the four colors on the pairs \(i,j\) for \(j\in U\), in order \(0,1,2,3\). There are 21 distinct lists. Line 686 has list \((1,549,512,108)\), shared by 128 lines including itself.
2. Refine this partition by \(\chi(686,i)\). There are 62 cells.
3. For each \(i\in U\), count the four colors of its pairs into each of the 62 cells separately. The resulting 1170 lists are all distinct.

The first partition is invariant cell by cell under \(D_{0,1}\). The second and third are invariant cell by cell under \(D_{0,1,686}\). Thus this triple stabilizer fixes every line of \(U\).

It remains to check that these projective fixed points force identity. The lines in \(U\) span a space of dimension 152 by ordinary row reduction. They are all perpendicular to 0 and 1, which are perpendicular to each other and nonsingular. Thus the span is exactly \(\langle v_0,v_1\rangle^\perp\). On \(U\) the graph of color 2 is connected, checked by adjoining all neighbors repeatedly from the first line. Its edges are pairs with nonzero inner product. A form-preserving transformation fixing the lines acts by equal signs on the endpoints of such an edge, hence by one scalar on their span over all \(U\).

After a possible overall change of sign there are only three nonidentity candidates, obtained by reversing the signs on a nonempty subset of \(v_0,v_1\) and fixing the orthogonal complement pointwise. Test them on \(v_{206}\). For each indicated \(j=0,1\) the sign change sends \(x\) to
\[
               x+ (v_j^{\mathrm T}Fx)(v_j^{\mathrm T}Fv_j)^{-1}v_j
\]
since \(-2=1\) here. None of the three normalized results is on the orbit list. Thus the stabilizer consists of scalars and is trivial. We obtain
\[
          |D_{0,1}|\le128,\qquad
          |D|_2=122760_2\cdot58653_2\cdot |D_{0,1}|_2\le1024 ,
\]
where the first two 2-parts are eight and one. Only the inequality for the last factor is used. In particular there is no inference that an orbit length bounded by 128 must divide 128.

## 3. The subgroup and centralizers

Use \(H=\langle a,c,d,f,g\rangle\). Starting with identity, append distinct left products by these generators until the list closes. Compare full matrices and test commutation with the generators. This gives
\[
         |H|=256,\qquad Z(H)=\{1,a,f,af\},\qquad
                     [c,d,c]=(cd)^4=af\ne1 .
\]
The triple commutator uses \(c^2=d^2=1\). Choose \(S\) over \(H\). By §2, \([S:H]\le4\), so its coset action has image in a Sylow 2-subgroup of the symmetric group on four letters. That group has class two. Hence
\[
             1\ne\gamma_3(S)\le\operatorname{core}_S(H)\le H .
\]
The nontrivial normal subgroup \(\gamma_3(S)\) has nontrivial intersection with \(Z(S)\) by the orbit count. Thus \(T\ne1\) and \(T\le Z(H)\).

To test all three possibilities put \(r=(edcbafbcdeaf)^7\). Multiply the following matrices, checking that both entries centralize the first column and have the exact orders indicated.

| Centralized | \(X\) | \(Y\) | \((\lvert X\rvert,\lvert Y\rvert,\lvert XY\rvert)\) |
|---|---|---|---|
| \(a\) | \(cdca\) | \(dede\) | \(2,3,7\) |
| \(f\) | \(gcgf\) | \(abab\) | \(2,3,5\) |
| \(af\) | \(dgcdc\) | \((acr)^2\) | \(2,3,5\) |

In an abelian quotient of \(\langle X,Y\rangle\) the product has order dividing six and also five or seven, hence is one. Then both generators have trivial image. Each pair therefore generates a nontrivial perfect subgroup. This proves the required nonsolvability and the claim for every Sylow subgroup by conjugacy.

## 4. Replay scope

Run **node outputs/HighRank/large/onan.mjs** from the workspace root. The replay packs the 154 ternary entries into 26 successive blocks of at most six. For each generator it tabulates the contribution to each output coordinate of each block value, by subtracting one nonzero ternary digit unit and using the shorter value. The contributions are reduced modulo three before summation. Four sums fit independently in the four bytes of a 32-bit word, since each is at most 52. The little-endian layout is tested. This is an acceleration of ordinary matrix multiplication. The stored projective representatives are compared by their full byte strings. The closure tests have explicit bounds of 122760 and 256 entries. All subsequent graph, table and row operations run over these fixed sets. The 62-cell test uses counts into labeled cells, without a graph isomorphism solver.

The only use of the presentation certificate is transport to a nontrivial matrix assignment. This argument supplies no upper bound on the order of the abstract presentation before that transport and needs no identification with a named group supplied by an external classification.
