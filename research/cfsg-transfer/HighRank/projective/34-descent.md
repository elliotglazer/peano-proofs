# A smaller involution centralizer in the first two rows

## 1. The two four-point actions

Use [32](32-field.md) and [33](33-fours.md), with \(q=r^2\), \(r\ge5\), and let \(H_i=C_G(i),\ O_i=O_{2'}(H_i),\ X_i=H_i/O_i\). Assume row I or II of the table in 33. Choose either \(E_i\) in I and \(E_1\) in II, writing \(E=E_i,\ U=U_i\). There is an involution
\[
              c\in\{h_i,th_i\},\qquad c,tc\notin\mathcal T
\]
fixed by \(M={\rm Aut}_G(E)\). For each \(u\in U^\#\) an element \(g_u\in N_G(E)\cap H_c\) acts as follows.
\[
\begin{array}{c|cc}
    &t^{g_u}& w^{g_u}\ (w\in U)\\ \hline
 {\rm I}&tu&w\\
 {\rm II}&tcu&w\,c^{[w\notin\langle u\rangle]}
\end{array}                                                     \tag{1}
\]

Indeed \(M\) acts as the full symmetric group of the four members of \(\mathcal T\cap E\) by 33 §3. In I these four are \(tU\). Its subgroup of double transpositions consists of the translations indexed by \(u\in U\), fixing \(U\) pointwise. The action on \(E/U\) fixes \(tU\), so restricts trivially to the translations since there is no nonzero invariant linear functional on \(U\) for \(M_t={\rm GL}(U)\). Thus the change in \(h_i\) under translation by \(u\) belongs to \(U\). It is a linear endomorphism of \(U\) commuting with \({\rm GL}(U)\), hence zero or identity. In these cases take \(c=h_i\) or \(th_i\) respectively, since \(M_t\) fixes \(h_i\). In II take \(c=tvz\), the product of the four labels. They are \(t\) and \(tcu\) for \(u\ne1\), and are a basis since their products in pairs generate \(U\langle c\rangle\). The double transposition pairing \(t\) with \(tcu\) gives (1).

## 2. The common quotient

Put
\[
          Y=X_c/\langle c\rangle,\qquad x=t\bmod O_c\langle c\rangle,
          \qquad C=C_Y(x),\qquad \Delta={\rm PSL}_2(r).
\]
We use the same letters for involutions and their images when the projection is injective on the group in question. Then \(O_{2'}(Y)=1\). Indeed the inverse image of an odd normal subgroup in \(X_c\) has central Sylow subgroup \(\langle c\rangle\) and a characteristic odd complement, necessarily trivial. The following assertions hold.
\[
\begin{split}
 &\langle x\rangle\times{\rm PGL}_2(r)
       \ \le\ C/O_{2'}(C),\\
 &\Delta\triangleleft C/O_{2'}(C),\qquad
       C_{C/O_{2'}(C)}(\Delta)=\langle x\rangle,\qquad
       \big(C/O_{2'}(C)\big)/\langle x\rangle\le {\rm P\Gamma L}_2(r).
                                                               \tag{2}
\end{split}
\]
Here the smaller projective linear group is the full group fixed in \(L\) by \(c\). The image of \(U\) lies in \(\Delta\), and in \(Y\)
\[
     \text{for every }u\in U^\#\text{ there exists }g\in C_Y(U)
                     \text{ with }x^g=xu.                         \tag{3}
\]
In particular \(x\) is not central in \(Y\).

To prove (2), the projection \(H_t\cap H_c\to C\) is onto. An element centralizing \(x\) sends \(t\) modulo \(O_c\) to \(t\) or \(tc\). The second possibility would give \(t\sim_G tc\) by Sylow conjugacy over an odd kernel. In the first case adjust by \(O_c\). Its kernel is \(\langle c\rangle C_{O_c}(t)\). Also \(H_t\cap H_c\) projects onto \(C_{X_t}(c)\) with kernel \(C_{O_t}(c)\), by the same odd-kernel adjustment. Thus after division by \(\langle c\rangle\) both maps have odd kernels.

In the projective coordinates at \(t\), the field involution induced by \(c\) is conjugate by a projectivity to the coordinate field change, by 33 §2. Its centralizer in the full semilinear group consists of the projectivities over the fixed field and all coordinate field changes in this basis. Indeed the coordinate field changes commute with the defining involution. After removing that factor compare the entries of the projective matrix up to scalar. The kernel there on \(\Delta\) consists exactly of the identity and this field involution. Indeed restriction on the smaller field gives the usual faithful semilinear action on \(\Delta\), as in [III.8](../../RankTwo/08-four-recognition.tex). The centralizer in \(L\) is precisely \({\rm PGL}_2(r)\), with \(U\le\Delta\) by the alignment in 33 §2. Since \(L\) is normal and disjoint from the action kernel \(\langle t\rangle\), its fixed group occurs unchanged upstairs in \(X_t\). The action kernel on \(\Delta\) in \(C_{X_t}(c)\) is \(\langle t,c\rangle\). Dividing by \(c\) therefore gives the assertions of (2), including the split preimage over the linear subgroup. In particular this quotient has no nonidentity odd normal subgroup, which would centralize \(\Delta\). The two maps with odd kernels now identify it with \(C/O_{2'}(C)\). Equation (3) follows directly from (1).

## 3. The socle

The following is a dichotomy in \(Y\).

* Its socle is simple \(J\) and \(J\le Y\le {\rm Aut}(J)\). The group \(C_J(x)/O_{2'}(C_J(x))\) contains \(\Delta\) normally. Its kernel on \(\Delta\) is \(\langle x\rangle\) if \(x\in J\) and trivial otherwise. The four of (3) belongs to \(C_J(x)\).
* Its socle is the direct product of two copies of \(\Delta\) interchanged by \(x\). The diagonal fixed subgroup contains \(U\).

For the proof, observe that every normal subgroup of \(C/O_{2'}(C)\) either contains \(\Delta\) or centralizes it, by taking the intersection with \(\Delta\). In particular a normal two-subgroup of \(C\) is contained in \(\langle x\rangle\): it maps into \(\langle x\rangle\), and in the inverse image \(\langle x\rangle O_{2'}(C)\) the sole involution is \(x\). If \(P=O_2(Y)\ne1\), then \(C_{Z(P)}(x)\ne1\) by parity. It is normal in \(C\), so \(x\in Z(P)\), giving \(P\le C\), hence \(P=\langle x\rangle\), contrary to (3). Thus \(Y\) has no nonidentity soluble normal subgroup.

Write \(R={\rm Soc}(Y)\), the product of its minimal normal subgroups. It is a nonempty direct product of nonabelian simple groups and \(C_Y(R)=1\), since any nonidentity normal subgroup in that centralizer would contain a minimal normal subgroup. The group \(C_R(x)\) is even by parity on \(R\) and normal in \(C\). Its image in (2) contains \(\Delta\). Otherwise the image lies in \(\langle x\rangle\), forcing \(x\in R\), hence \(xu\in R\) for \(u\in U^\#\) by (3), a contradiction.

Partition the factors of \(R\) into \(x\)-orbits with corresponding products \(R_j\). Each \(C_{R_j}(x)\) is even and normal in \(C_R(x)\), so its image again contains \(\Delta\) or lies in \(\langle x\rangle\). The latter would give \(x\in R_j\), so this is a single simple factor and its Sylow centralizer at \(x\) has order two. A Sylow two-subgroup properly containing \(\langle x\rangle\) would enlarge this centralizer by the normalizer condition, while a cyclic Sylow subgroup in a nonabelian simple group is impossible by transfer. Thus each image contains \(\Delta\). Two such images cannot commute, proving that there is only one orbit. The case of a swapped pair gives \(C_R(x)\) simple and isomorphic to either factor. Its image in (2) must be exactly \(\Delta\) and the kernel is trivial. In the single case \(O_{2'}(C_J(x))=C_J(x)\cap O_{2'}(C)\) by normality. The kernel on \(\Delta\) is as asserted, since an element of \(C_J(x)\) mapping to \(x\) has a power equal to \(x\). Finally the inverse image of \(\Delta\) in \(C\) has a normal subgroup of odd index obtained by intersection with \(C_R(x)\), hence contains \(U\) in that intersection. This proves both assertions.

## 4. The largest component quotient

Here is the additional condition used for bounding the simple case. Suppose the order of \(L\) is maximal among the simple component quotients in all \(X_a\) for \(a\) an involution of \(G\), as in [Selection](../lifting/Selection.md). In the first alternative of §3,
\[
                  |J|\le |L|=r^2(r^4-1)/2.                        \tag{4}
\]
Indeed the inverse image of \(J\) in \(X_c\) is a central extension by \(\langle c\rangle\). Its terminal derived subgroup is perfect and still covers \(J\), with central kernel. It is normal in \(X_c\), hence a component. The same construction gives a component over each factor in the second alternative using subnormality. No secondary maximization is necessary for (4). For a catalogue argument about \(J\) one needs the proper simple section hypothesis separately. Here \(H_c<G\) by simplicity, so \(J\) is a proper section.

For instance, (4) already excludes \(x\in J\) if the field projection on \(\Delta\) of \(C_J(x)/O_{2'}(C_J(x))\) is odd. For \(r\equiv\pm1\bmod8\) use [22](22-dihedral.md) or [29–30](29-diagonal.md) according to the determinant. For \(r\equiv3,5\bmod8\) an even determinant gives \(r=5,\ |J|=95040\) by [23–27](28-review.md), in contradiction with \(7800\) in (4). With odd determinant the quotient in question is \(\langle x\rangle\times(\Delta\rtimes\Gamma)\) for odd field group \(\Gamma\). Indeed the preimage over \(\Delta\) splits in (2), the field group is cyclic of odd order, and its generator can be lifted as an element of odd order over the coordinate field action. A Sylow subgroup in \(C_J(x)\) is an elementary eight with a normalizer inducing an element of order three by lifting the normalizer of the four through the odd kernel. It is Sylow in \(J\) by [01 §1](01-eight.md). Apply [EightBalance](../lifting/EightBalance.md) to lift \(\Delta\), then the [elementary-eight theorem](README.md). This gives order \(175560\) at five, or \(r^3(r-1)(r^3+1)\) at \(r=3^a\ge27\), both exceeding (4).

Thus, when using (4), the single-factor case needs only inner \(x\) with even field image at the smaller parameter, or outer \(x\) satisfying (2)–(3). This is not an induction assuming that selection is inherited by \(J\).


