# The two possible supports when field partners fuse

## 1. The fixed group and its support

Use the transitive alternative of [38 §1](38-eight-labels.md), with \(r\ge5\). In this paper write \(c=c_i,\ E=E_i,\ U=U_i\) for either index, put \(X=X_c\), and let \(A=C_X(t)\). A bar on a subgroup of \(A\) denotes reduction modulo \(O(A)=O_{2'}(A)\). We have
\[
  \bar A\ \cong\ C_{X_t}(c),\qquad
  \langle t,c\rangle\times{\rm PGL}_2(r)\le\bar A,\qquad
  \Delta={\rm PSL}_2(r)\triangleleft \bar A,\qquad
  C_{\bar A}(\Delta)=\langle t,c\rangle .                          \tag{1}
\]
Indeed the projections from \(H_t\cap H_c\) to the two fixed groups have odd kernels and are onto by Sylow matching over the opposite involution. Use the fixed basis and centralizer argument of 34 §2 **before** dividing by \(c\). In particular \(\bar A/\langle t,c\rangle\le{\rm Aut}(\Delta)\), \(\bar A/\Delta\) is soluble and \(\bar U\) lies in \(\Delta\). We identify the named involutions and the four with their projections, always injective on the two-groups in question.

Write \(D=A^{(\infty)}\) for the terminal derived subgroup. Then \(D/O(D)=\Delta\) and \(U\le D\), since \(D\) has odd index in the preimage of \(\Delta\). For each \(u\in U^\#\), 38 §1 gives an element of \(X\) acting on \(E\) by
\[
        t\longmapsto t u c^\epsilon,\qquad
        w\longmapsto w c^{\epsilon_w}\quad(w\in U).              \tag{2}
\]
Use a double transposition on the four label images modulo \(c\). Also \(t\) and \(tc\) are conjugate in \(X\).

Apply [LocalTransfer §§1–3](../outer/LocalTransfer.md) with the action of \(t\) on \(X\), whose odd core is trivial. The group \(D\) lies in the product on one \(t\)-orbit of components of \(X\). That orbit has one or two members. For a representative \(K\), write \(J=K/Z(K)\). The coordinate of \(D\) in \(J\) is a canonical lift of the unique component \(\Delta\) from the corresponding fixed group, with central two-kernel on \(D\to J\). This kernel is trivial since \(D/O(D)\) is simple centerless and \(O(D)\) is odd. All component centers in \(X\) are two-groups by subnormality. No other orbit has a component in its simple fixed group modulo odd core, by the bijection of LocalTransfer.

In particular each element of (2) preserves this orbit of components. Indeed the new operator \(t u c^\epsilon\) acts on all other components just as \(t\) does, with the same permutations, since \(u\) belongs to the supporting product. The new operator is conjugate to \(t\), so its unique support must be on the original orbit. This need not be assumed of the full group \(X\). The whole of \(A\) also preserves the orbit by uniqueness.

## 2. One supporting component

Suppose the orbit consists of \(K\) alone. Denote by \(x\) the automorphism induced by \(t\) on \(J\), which is nontrivial: otherwise (2) would conjugate the identity to a nonidentity automorphism of \(J\). Writing \(U\) also for the injective image on this coordinate, we have
\[
         \forall u\in U^\#\quad
              x^g=xu\quad\text{for some }g\in C_{{\rm Aut}(J)}(U).
                                                                    \tag{3}
\]
The shifts by \(c\) disappear because \(c\) is central in \(X\). Put \(Z=Z(K),\ F=C_J(x)\), and let \(F_1\) be the image of \(C_K(t)\) in \(J\). Then
\[
 \begin{gathered}
      F_1\triangleleft F,\qquad [F:F_1]\le2,\qquad
      O(F)=O(F_1),\\
      \Delta\triangleleft F/O(F),\qquad U\bmod O(F)\le\Delta,\\
      C_{F_1/O(F)}(\Delta)\le\langle x\rangle
        \text{ for inner }x,\qquad
      C_{F_1/O(F)}(\Delta)=1\text{ for outer }x.                   \tag{4}
 \end{gathered}
\]
In the inner case the first bound on the centralizer is an equality and \(\langle x\rangle\) denotes its image.

Here are details. The two-group \(C_Z(t)\) maps into \(\langle t,c\rangle\) by (1), since it centralizes \(D\). Every element in this inverse image of two-power order lies in \(\langle t,c\rangle\), which is central in \(A\). Only \(c\) can belong to \(Z\) since \(x\ne1\). For \(j\in F\) choose a lift \(k\in K\). The displacement \(k^{-1}k^t\in Z\) modulo \([Z,t]\) gives a homomorphism to \(Z/[Z,t]\) with kernel \(F_1\). This target has order \(|C_Z(t)|\le2\). This proves the index bound and gives equality of the odd cores. The group \(C_K(t)\) is normal in \(A\); modulo its odd core it embeds in \(\bar A\), with terminal derived subgroup \(\Delta\) as it contains \(D\). Its central kernel \(C_Z(t)\) on passing to \(F_1\) lies in \(\langle c\rangle\). Dividing by that subgroup creates no new odd normal subgroup after removing the old odd core, since the preimage would have a characteristic normal odd complement by central Sylow transfer. The action kernel on \(\Delta\) is therefore as in (4), by (1) and the trivial intersection of \(\Delta\) with \(\langle t,c\rangle\). More explicitly, a nontrivial surviving kernel element must come from \(t\) or \(tc\) in \(K\), and hence induces \(x\) on \(J\). Conversely if \(x\) is inner, a lift in \(K\) of the inducing element commutes with \(t\) since the two actions on \(K\) agree by perfectness. Its image \(x\) centralizes the whole fixed group in \(J\). The normality assertion follows by characteristicity of the terminal derived subgroup in \(F_1/O(F_1)\).

In particular
\[
                   |O_2(F)|\le4
       \quad\text{and}\quad |O_2(F)|\le2\text{ for outer }x.       \tag{5}
\]
Indeed its image centralizes \(\Delta\), and (4) accounts for all but at most an index two. We will also need the action of \(A\) on \(J\). Its image \(A_*\) belongs to \(C_{{\rm Aut}(J)}(x)\), contains \(x\), and acts on the quotient \(\Delta\) of the fixed canonical lift by a group containing \({\rm PGL}_2(r)\), by (1) and the coordinate identification of \(D\). Thus \(|A_*|\ge 2|{\rm PGL}_2(r)|\). For outer \(x\) and \(|{\rm Out}(J)|\le2\) this implies that \(F/O(F)\) induces at least \({\rm PGL}_2(r)\) on \(\Delta\): adjust each member of \(A_*\) by \(x\) into \(F\), which does not change that action.

## 3. Applying the bound on the supporting simple group

Here, and only for this catalogue reduction, assume the proper simple section hypothesis and maximality of \(|L|\) among the orders of simple component quotients in the \(X_a\). Thus \(J\) has a catalogue index and \(|J|\le r^2(r^4-1)/2\). No secondary maximization is used.

For \(J=A_n\) apply [35 §1](35-sections.md) at six. Otherwise \(x\) is a permutation with \(k\) transpositions. For \(k\ge4\) the normal even flips have order at least eight, contradicting (5); at \(k=3\) use the outer bound of two. At \(k=1,2\) the centralizer is soluble unless there are at least five spare letters. In the latter case its terminal derived group is the alternating group on the spare letters and the odd core is trivial: restriction to the moved letters has soluble image and the full alternating group on the others as kernel. A normal odd group centralizes that alternating group and hence is supported on the moved letters, where the available group is a two-group. Thus the elements of \(U\) act only on the spare letters, contradicting (3) by cycle structure.

For a sporadic index use exactly the data of [35 §2](35-sections.md) and in addition the divisibility by the recorded inner centralizer of order 2903040 at \({\rm Co}_3\). Write \(b=|F|,\ r=p^f\). When \(x\) is inner, \(F_1/O(F)\) contains the central \(x\) and \(\Delta\), and the rest of its order divides \(2f\) by (4). When \(x\) is outer, the image on \(\Delta\) contains \({\rm PGL}_2(r)\) by §2, and the action kernel has order at most two. In particular \(n=b/(r(r^2-1))\) is integral in both cases and
\[
            n_2\mid 4 f_2\ \ (\text{inner}),\qquad
            n_2\mid 2 f_2\ \ (\text{outer}).
\]
Repeat the exact divisions of 35 §2 without any exclusion by parity of \(f\), using these two new filters. The complete results, listing parameters \(r\) for each nonempty row, are

| Label | Type | \(b\) | \(r\) |
|---|---|---:|---|
| M12 | inner | 240 | 5 |
| M12 | outer | 120 | 5 |
| J1 | inner | 120 | 5 |
| J2 | inner | 240 | 5 |
| J2 | outer | 336 | 7 |
| HS | inner | 2880 | 9 |
| McL | inner | 40320 | 9 |
| McL | outer | 7920 | 5, 9, 11 |
| He | outer | 15120 | 5, 7, 9 |
| O'N | outer | 175560 | 5, 11 |
| Co3 | inner | 190080 | 9 |

All fail the same upper bounds as in 35, using also \(|J_1|=175560\) in [SmallImages](../balance/SmallImages.md) and the indicated other centralizer at \({\rm Co}_3\). This is conditional on the stated finite inputs for the relevant signed presentations.

For a native Lie index apply [LineBounds](../outer/LineBounds.md) and the version of [LineCentralizers](../outer/LineCentralizers.md) allowing (5). Their section, normality, order and four-group hypotheses are exactly (3)–(5) and the first paragraph of this section. Two possibilities remain, both with quadratic field action \(x\). At \(r=5,\ J={\rm PSL}_2(16)\), the order bound on \(A_*\) forces equality with the full automorphism centralizer of order 240 in [SevenLine §1](../outer/SevenLine.md). This group has trivial odd core and cyclic abelianization of order four. But now \(A_*\) must be an image of \(\bar A=C_2^2\times{\rm PGL}_2(5)\) whose abelianization has exponent two. The other residue \(r=7,\ J={\rm PSL}_3(4)\) is treated in [40](40-seven.md). The extra distinction there is that the supporting coordinate may have a nontrivial central cover as well as a nontrivial centralizer.

## 4. Two supporting components

Suppose \(K_1=K\), \(K_2=K^t\) are exchanged by \(t\). By LocalTransfer the perfect lift \(D\) maps onto each simple coordinate of the diagonal, so \(J=\Delta\), \(D\simeq\Delta\), and the map \(k\mapsto k k^t\) from \(K_1\) has this image. Its kernel is \(Z(K_1)\). Consequently each \(z_1\in Z(K_1)\) satisfies \(z_1^t=z_1^{-1}\) and lies in both component centers. The two centers agree and their involutions lie in \(\langle c\rangle\) by (1), since no member interchanges the coordinate groups.

We recall a useful bound on the center of any perfect central extension of \(\Delta\) by a two-group, which is necessarily abelian. Its center \(Z\) lies in the derived group of a Sylow two-subgroup by transfer into the Sylow abelianization, because each central element transfers to its odd-index power. Lift two generating reflections of the dihedral Sylow subgroup of \(\Delta\) to \(a,b\). Their squares are central, so both invert \([a,b]\), which generates the derived group of the extended Sylow subgroup: the other generators are central, and conjugation by \(a,b\) preserves the cyclic subgroup. Hence \(Z\) is cyclic and inverted pointwise by members which also centralize it. This gives \(|Z|\le2\). By [36 §1](36-pair.md) the two \(K_i\) are therefore either both simple, or both special linear with center \(\langle c\rangle\).

We isolate the remaining test for the latter possibility. In the group \(C_X(t)\) take the Sylow coordinates of the fixed linear group in (1). They include \(p,s,z=p^{m/2}\) of [37 §1](37-split-pair.md) with \(s\) inner and \(ps\) outer on the smaller line, \(m=(r-\eta)_2\). The diagonal \(D\) projects faithfully into \(\bar A\), so \(s,z\) lift inside \(D\). On passing to two-subgroups these coordinates are obtained by the two projections from \(H_t\cap H_c\). In particular the elementary group
\[
                E'=\langle t,c,z,ps\rangle
\]
uses the other reflection parity, with \(c'=cz\) its intrinsic nonlabel and \(U'=\langle z,ps\rangle\) its inner four at \(t\). We can take \(ps\) here to be the actual reflection in the other parity from 33, using Sylow subgroups containing the marked \(J\) of that note.

Choose \(b\in K_1\) projecting to the first coordinate of \(z=b b^t\), so \(b^2=c\). Consider first the case in which the outer reflection at the diagonal acts on both factors, preserving them individually. Here \(p\) and \(s\) have been chosen in the smaller fixed linear group; the action on the pair could a priori exchange the factors for an outer determinant. If \(ps\) preserves them, on each projective coordinate it is the torus-inverting reflection, so on the determinant-one lift of the torus it acts by inversion as well. This follows from the diagonal or norm-one eigenline pair by conjugating matrices. Then \(b\) sends \(t\) to \(tcz=tc'\), fixes \(c,z\), and sends \(ps\) to \(cps\). Compose with \(p^{m/4}\), which fixes \(t,c,z\) and sends \(ps\) to \(zps\). The composite acts trivially on \(E'/\langle c'\rangle\) and nontrivially on \(U'\), contrary to the kernel calculation in 38 §1. As usual these normalizer actions lift from \(X\) by Sylow conjugacy over the preimage of \(E'\).

Thus in the double-cover case \(ps\) has to interchange \(K_1,K_2\), so \(tps\) preserves each, acting on both through the outer determinant. This remaining case and the simple pair require separate arguments.

## 5. What the exchange forces on the opposite four-space

Continue under the double-cover assumption of §4. Put \(d=cz,\ s'=ps,\ y=ts'\), so \(y\) preserves \(K_1,K_2\) with outer linear actions. We claim that the translation in \(M'={\rm Aut}_G(E')\) sending \(t\) to \(y\) and acting trivially on \(U'\) modulo \(\langle d\rangle\) has to send
\[
                             z\longmapsto zd=c.                     \tag{6}
\]
The translation exists by 38 §1: choose the corresponding double transposition and correct by the kernel to have the specified value on \(t\).

Suppose it fixes \(z\). In the coordinates at \(y\) it follows that \(z\) lies in the inner four at \(y\), and \(d\) is still the intrinsic field nonlabel. Thus \(c=dz\) has field type at \(y\), with \(z\) in the simple subgroup of the fixed group \(C_{X_y}(c)\). For the last assertion one should check the parity after changing \(d\) to \(dz\). In the transported Sylow coordinates of 33, \(z\) can be taken as half-turn of the inner dihedral subgroup. That subgroup centralizes \(dz\), and the half-turn is an even power of a generating rotation. It therefore lies in the derived simple group of its fixed projective group. Equivalently, already in the original coordinates \(z\) is the half-turn and the selected translation fixes it.

On the other hand \(z\in C_{K_1K_2}(y)\), a soluble subnormal subgroup of \(C_X(y)\). Indeed the image on the two simple factors lies in the product of the two projective centralizers of outer linear involutions, each preserving a pair of eigenlines, and the kernel is central. The subgroup is subnormal by intersecting the subnormal chain for \(K_1K_2\) with \(C_X(y)\): the product of these two components is normal in the full layer. A soluble subnormal subgroup lies in the soluble radical, by taking the characteristic radical at each normal inclusion. Therefore \(z\) remains in the radical in \(C_X(y)/O(C_X(y))\). The marked comparison with \(C_{X_y}(c)\) through \(H_y\cap H_c\) contradicts the preceding paragraph. This proves (6).

In particular under the inputs of §3 and [40](40-seven.md), the support at \(d\) for \(t\) must also be a pair of special linear groups with common involution \(d\). A single support was excluded there, and for a simple pair at \(d\), an involution in the first factor projecting to the first component of the diagonal \(s'\) would take \(t\) to \(ts'\), centralizing \(U'\) and \(d\). This follows by the simple diagonal formula of §4, with the first projections of \(U'\) forming an abelian four. The resulting action lifts through the odd core and contradicts (6), since the translation with that specified value is unique by 38 §1.

The same argument applies with the two field nonlabels interchanged. Formula (6) also gives a conjugation interchanging \(c,z\) and fixing \(d\) in the elementary group \(E'\), since a shift by \(d\) interchanges these two vectors.



