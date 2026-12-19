# A second factor isomorphic to the soluble group \({\rm SL}_2(3)\)

**Theorem.** Assume the conclusions of [03-local](03-local.md) and [04-planes, §§1–2](04-planes.md) in the singleton case with \(O(H_i)=1,\ r=3\). Then
\[
                            q=27,\qquad G\cong{}^3D_4(3).
\]
Here the symbol on the right means exactly the catalogue entry of [10-identification](10-identification.md) with \(r=3\).

In detail, the hypotheses used are a nonabelian simple \(G\), one class of involutions, and at each involution \(i\) a normal central product
\[
           J_i K_i\lhd H_i=C_G(i),\qquad
           J_i\cong{\rm SL}_2(q),\qquad K_i\cong{\rm SL}_2(3),
                      \qquad J_i\cap K_i=\langle i\rangle ,
\]
with \(q\ge5\) odd and the two families respected by transport. The kernel on the two projective groups is \(\langle i\rangle\), and the outer actions are the simultaneous determinant signs, both realized, and odd field actions on the first factor. We have \(q\equiv\epsilon\bmod4\), \(\epsilon=\pm1,\ (q-\epsilon)_2=4\). We use the involution classes, exchanges, mixed elementary abelian eights and the connectivity argument from the indicated notes. The present theorem does not require a component lift of a soluble group. It requires that the odd core really has disappeared.

## 1. The torus at a diagonal four-group

Take a diagonal \(E=\{1,i,j,k\}\). On the \(K\)-side it is of split type, as \(-1\) is nonsquare at three. Put \(D=C_G(E)\) and
\[
         a=q+\epsilon,\qquad R_l=C_{J_l}(E),\qquad
         V_l=C_{K_l}(E)=\langle l\rangle\qquad(l=i,j,k).
\]
Here \(a_2=2,\ a\ge6\), and the \(R_l\) are cyclic of order \(a\). The last assertion about \(V_l\) uses the actual fixed matrices in \({\rm SL}_2(3)\) under conjugation by a trace-zero split representative, as in [01-crossings, §2](01-crossings.md). Such a representative also gives an interchange *in* \(K_l\), namely the determinant-one antidiagonal matrix of square \(-I\), sending the other letter to its product with \(l\).

The \(R_l\) commute. Indeed they are normal in \(D\), and the distinguished point of a mixed eight through \(E\) inverts all three by the first argument of [07-tori, §1](07-tori.md). The commutator between members of two distinct ones lies in the intersection, is central in their product, and has odd order. Hence the simultaneous inversion both fixes and inverts it. Thus \(T=\langle R_i,R_j,R_k\rangle\) is abelian and contains \(E\). Its action on \(J_i\) preserves the two eigenlines individually, with no field power, since it centralizes the full order-\(a\) torus in the special linear group. For a nontrivial field exponent the congruence \(p^s\equiv\pm1\bmod a\) is impossible by \(p^s+1<a\) for \(q=p^f,\ 0<s<f\).

The action of \(R_j\) on \(J_i\) is faithful. A member acting trivially is fixed by an interchange in \(J_i\), hence belongs to \(R_j\cap R_k\). An interchange in \(J_j\) normalizes the cyclic \(R_j\), preserving its subgroup \(R_j\cap R_k\), and takes \(R_k\) to \(R_i\). Thus the member belongs to \(R_i\) too and lies in \(\langle i\rangle\cap R_j=1\). This proves that \(T\) projects onto the full preserving projective torus at \(J_i\). Its kernel there is \(V_i=\langle i\rangle\), since \(C_{H_i}(J_i)=K_i\). We obtain
\[
       |T|=2a,\qquad
       T=R_i\times V_k,\qquad
       W=T_{\rm odd}=(R_l)_{\rm odd}\quad(l=i,j,k),\quad |W|=a/2>1 .
                                                                    \tag{1}
\]
At \(K_i\), the action of \(T\) is exactly the order-two preserving projective torus. Indeed \(R_i\) centralizes \(K_i\) and \(k\) induces the diagonal involution. This is a separate verification because the order-two \(V_i\) alone could not force preservation of the two eigenlines. Likewise \(C_G(T)=T\). An element centralizing \(T\) belongs to \(D\). On \(J_i\) it preserves the full torus pointwise, so we may remove its entire action by a member of \(T\). What remains lies in \(K_i\cap D=V_i\).

## 2. The section of the centralizer of \(W\)

Put \(M=C_G(W)\), \(L=\langle K_i,K_j,K_k\rangle\). Then \(L\le M\) by (1). We prove that \(L/O(L)\) is simple with a semidihedral Sylow group of order sixteen.

At \(i\), the action of \(M\cap H_i\) on \(J_i\) fixes a nonidentity element of \(W\). Its linear projective part lies in the cyclic preserving torus of order \(a\), and the field image has odd order. Its kernel is \(K_i\) of order \(24\). Thus \(M\cap H_i\) is soluble with two-part at most sixteen. It contains \(K_i\langle j\rangle\cong{\rm GL}_2(3)\). Indeed the action of \(j\) is that of a trace-zero projective matrix of nonsquare determinant, which we can take as \({\rm diag}(1,-1)\). The lift to the action on \({\rm SL}_2(3)\) is unique, since a homomorphism \({\rm SL}_2(3)\to C_2\) vanishes on all elementary matrices and hence on the group. This semidirect product is in \(L\) as well. A Sylow two-subgroup of it is semidihedral. In the linear space \(\mathbb F_9\) over \(\mathbb F_3\), take multiplication by a generator of \(\mathbb F_9^\times\) and the cubing automorphism. The first has order eight, and the second has order two and raises the first to its third power. Their group has unique central involution \(i\). Its normalizer in \(M\) fixes \(i\), so normalizer growth proves the Sylow assertion also in \(M\) and \(L\).

For \(O=O(L)\), \(C_O(i)\) centralizes \(K_i\). They are normal in \(C_L(i)\) with trivial intersection, because \({\rm SL}_2(3)\) has no nontrivial normal odd subgroup. The latter follows already from the four Sylow three-subgroups permuted in the action on four points. On \(J_i\) the subgroup \(C_O(i)\) fixes \(W\), so it normalizes the linear projective torus centralizing \(W\) and fixes its unique involution, the action of \(j\). On \(K_i\) it fixes the action of \(j\) as well. The kernel on the pair of projective groups is \(\langle i\rangle\), so the action on \(j\) can only interchange \(j,k\), impossible by odd order. Consequently \(C_O(i)\le C_O(E)\) and likewise for the other two letters. Coprime generation yields \(O=C_O(E)\), centralizing the generating groups. In particular \(O\le Z(L)\).

Let \(X=L/O\), retaining the letters on its embedded four-group and the images of the three \(K_l\). These groups inject since their odd cores are trivial. Any nontrivial normal subgroup of \(X\) has even order by triviality of the odd core. Its intersection with a Sylow two-subgroup is nontrivial normal there, hence contains the unique central involution \(i\) by the class equation. Interchanges in the three factors then put all of \(E\) in it. For each \(K_l\) take an involution of \(E\) other than \(l\). In split coordinates it acts as conjugation by \({\rm diag}(1,-1)\), inverting the two elementary root groups of order three. Commutators therefore put both groups in the normal subgroup. These generate \(K_l\) by row elimination. This proves simplicity and also noncommutativity of \(X\).

By [Part IV, f22:identify](../../FinalRank/22-catalogue.tex) and the soluble involution centralizer just proved, \(X\) is either \({\rm PSL}_3(3)\) or the exceptional group of order \(7920\). Indeed the centralizer in \(X\) is the image of \(C_L(i)\), since a conjugate of \(i\) in \(iO\) is \(i\) by central oddness. The larger-field plane alternatives have nonsoluble centralizers containing the determinant-one plane group. At three only the linear sign has the required semidihedral congruence. In either remaining case \(C_X(i)\cong{\rm GL}_2(3)\), hence equals the image of \(K_i\langle j\rangle\).

**Exclusion of the group of order \(7920\).** In this alternative every element of order three belongs to a unique Sylow three-subgroup, elementary abelian of order nine, as proved in [Part IV, Chapter 10, lines 226–241](../../FinalRank/10-three.tex). Choose \(u\) generating one of the two elementary root groups of \(K_i\) inverted by \(j\). Its unique plane \(P\) in \(X\) is normalized by \(E\), and
\[
                          C_P(i)=\langle u\rangle
\]
by the three-part of \(|C_X(i)|=48\). The other eigenspace of \(i\) on \(P\) is a line. Exactly one of \(j,k\) fixes it pointwise, because their product acts there by minus one. An interchange in \(J_i\) centralizes \(u\), preserves \(E\) and swaps \(j,k\). It normalizes \(L\) by transport of the three generating groups and therefore acts on \(X\). This automorphism preserves \(P\) and the indicated eigenspace, a contradiction.

We have proved \(X\cong{\rm PSL}_3(3)={\rm SL}_3(3)\). The three involutions of \(E\) are the three coordinate signs in a common eigenbasis. For each letter the image of \(K_l\) is the determinant-one group on the other two coordinates. Indeed it has index two in the centralizer \({\rm GL}_2(3)\), whose unique subgroup of that index is \({\rm SL}_2(3)\) since every elementary matrix has odd order. This identifies the axes without any perfection assumption on \(K_l\).

## 3. The first field is of order \(27\)

Use the coordinate positions \((j,k),(i,k),(j,i)\) in \(X\). Lift their elementary groups to \(U=U_0\le K_i,\ U_1\le K_j,\ U_2\le K_k\) respectively, via the isomorphisms on the factors. Each has order three, is fixed by its own letter and inverted by the other two since the corresponding \(K_l\) injects. The commutators of \(U\) with either other group lie in the odd center of \(L\). Conjugation by \(i\) fixes the central commutator but inverts just its second argument, forcing triviality. Thus (2) of [08-parameters](08-parameters.md) holds.

For clarity, the steps from §§1–2 there with \(r=3\) are as follows. Put \(C=C_G(U)\), \(O_*=O(C)\). In the \(K_i\)-action a projective permutation commuting with all translations is a translation, and there is no field factor on that side. Thus \(H_i\cap C\) contains \(J_i U\) with quotient an odd field group on \(J_i\). A Sylow two-subgroup in this centralizer is quaternion with unique involution \(i\). Normalizer growth makes it Sylow in \(C\) and r01:isolated gives
\[
                   C=O_* (H_i\cap C),\qquad C_{O_*}(i)=U.
\]
Indeed \(C_{O_*}(i)\) centralizes \(J_i\) by normality and trivial intersection. Inside \(K_i\) the centralizer of \(U\) is \(\langle i\rangle U\). Since \(U\le Z(C)\), \(i\) acts fixed-point-freely on \(O_*/U\), which is therefore abelian and inverted by \(i\). The two groups
\[
                  B_j=C_{O_*}(j),\qquad B_k=C_{O_*}(k)
\]
map injectively to its complementary eigenspaces under \(j\), by coprime lifting and the inversion of \(U\) by both \(j,k\). They are inverted by \(i\) and contain \(U_1,U_2\), respectively, since \(i\) inverts these groups and centralizes \(C/O_*\). Consequently \([U_1,U_2]\le U\). Their matrix images give \([U_1,U_2]=U\).

The inversion gives \(B_j\le H_j'\le J_jK_j\). Its abelian odd lift to \(J_j\times K_j\) centralizes \(U_1\), hence projects exactly onto \(U_1\) in \(K_j\). As in 08-parameters this gives \(B_j=X_j\times U_1\), where \(X_j\le J_j\) is abelian, inverted by \(i\) and normalized by \(R_i\). The latter projects onto the full projective torus of order \(a\). The argument using two eigenlines in §2 there requires only \(a/2>2\), which follows from \(a\ge6\). A semisimple element of \(X_j^\#\) would give a pair preserved by \(R_i\), with each line fixed by its squared generator and therefore by the whole cyclic group, contrary to inversion. Hence \(X_j\) is trivial or a full group of translations of order \(q\), the second case requiring \(a=q-1\). An interchange in \(J_i\) gives the same alternative at \(k\).

If the characteristic of \(q\) differs from three, the three-part of \(O_*/U\) has order nine and is elementary abelian. The action of \(J_i\) on it has central involution acting by minus one. It is faithful, since a proper normal subgroup of \({\rm SL}_2(q)\) lies in the center by simplicity of the projective quotient and perfectness, and the central involution is detected. This would embed \(J_i\) of order at least \(120\) in \({\rm GL}_2(3)\) of order \(48\). In particular this also handles \(q=5\).

Thus \(q=3^f\). The two-part condition forces \(f\) odd, so \(f\ge3\), \(a=q-1\). The nonzero \(\mathbb F_3 J_i\)-module \(O_*/U\) has dimension \(2\) or \(2f+2\). Apply the absolute module and prime-field dimension proof of [08-parameters, §4](08-parameters.md). Its hypotheses are only the indicated special linear group and the central involution acting by minus one. Minimum dimension \(2f\) excludes the first possibility. Since
\[
                         2f<2f+2\le 8f/3 ,
\]
(5) there forces equality on the right, \(f=3\), and the tensor \(W_0\otimes W_0^{(3)}\otimes W_0^{(9)}\) after scalar extension, with \(W_0\) the natural module. The module is irreducible over \(\mathbb F_3\). The commutator form into \(U\) is nonzero by \([U_1,U_2]=U\) and has invariant radical, so it is nondegenerate. The group \(O_*\) has exponent three since its four generating subgroups \(X_j,U_1,X_k,U_2\), together with \(U\), have exponent three and all commutators are central of exponent three.

## 4. The two sign positions

For \(q=27,\ r=3\) the two norm weights used in [09-triality, §3](09-triality.md) are equal. Here is a separate argument identifying the two positions. Take the fixed tensor model, the alternating form and the central coordinate of §2 there. This is legitimate by §3 above and the additive law for a group of class two and odd exponent. The six mixed positions each have \(R_i\)-weight of order \(26\), with exponents \(\pm5,\pm7,\pm11\). The other two positions have exponent \(13\) modulo \(26\). As \(W\) centralizes \(K_j,K_k\), the lines \(U_1,U_2\) lie in the span of the latter two positions.

In coordinates diagonalizing \(R_i\) the action of \(j\) on \(J_i\) is conjugation by \({\rm diag}(1,-1)\). This is the only projective involution in the preserving split torus. On the fixed tensor space the tensor of three copies of that diagonal matrix realizes the same conjugation. The operator of \(j\) differs from it by an invertible scalar in \(\mathbb F_3\), since the module remains irreducible after scalar extension to the absolutely simple tensor over \(\mathbb F_{27}\). Thus on the two pure positions \(j\) has opposite signs. The lines \(U_1,U_2\) are its positive and negative lines there. Interchanging the original two basis vectors if necessary, they are exactly \(e_{+++},e_{---}\) in that order. This also gives the prescribed signs on all six mixed positions.

In the native matrix group the same identification holds. The absolute roots \(b_I,b_\varnothing\) of [10-identification, §2](10-identification.md) have the two norm weights, and \(j=h(-1)l(-1)\) acts with signs \(+,-\) respectively. To see that \(b_I\) corresponds to \(e_{+++}\) in the *specified* upper-triangular orientation, the outer positive simple group centralizes \(b_I\) because no positive outer simple root can be added. Its fixed space on the tensor is the \(e_{+++}\) line by the polynomial-span argument in 08-parameters, §4. Now the other sign fixes the choice for \(b_\varnothing\).

## 5. Completion of the word comparison

We give the remaining uses of field size in [09-triality](09-triality.md) and [10-identification](10-identification.md) to make explicit why the same comparison applies.

* The six generating groups give \(G\) by 09-triality, §1. The argument uses the exchanges, the \(J_iK_i\)-orbit of the diagonal class, the mixed eight and the connected commuting graph. All of these still hold here. On the small side a split diagonal involution is a transposition in \({\rm PGL}_2(3)=S_4\), and \(A_4\) is transitive by conjugation on the six transpositions, so the assertion about its inner orbit holds. The eigenspaces of the order-two **projective** torus specify the two opposite roots in \(K_l\) even though its determinant-one torus is central. The two groups of order three fixed as groups by that projective involution are the translations based at its two fixed projective points. Interchanges in \(K_l\) exchanging the points are the antidiagonal matrices of determinant one in these coordinates, differing by \(V_l\). Thus all transport arguments about opposed roots use \(T\), whose projective images were proved in §1.
* The reflection coset argument of 09-triality, §1 uses that products of the two interchanges at a letter invert \(T\). Here they invert \(R_l\), fix \(E\) pointwise and hence invert \(T=R_l E\). Their cosets agree by \(C_G(T)=T\) proved in §1. The common coset is nonidentity by \(|R_l|=26\). This proves the dihedral quotient and \((sd)^6=1\) as in (2) of that note.
* The linear and commutator calculations of §§2–4 there use the separated pure lines just proved and the primitive mixed weights. The powers in the expansion have degree at most \(13<27\). The trace polynomial \(x+x^3+x^9\) is nonzero as a function on the field, giving the same nondegenerate product pairing. The coordinate alignment in the three plane positions follows from \(X={\rm SL}_3(3)\) in §2 and \([U_1,U_2]=U\). It only needs the product law of the field and diagonal rescaling. In (6) of 09-triality the torus \(l(y)\) has \(y=\pm1\), and its action on \(U_0\) is still faithful. Thus the actions in (5)–(8) and the two positive factorizations of §5 there hold without any further choice of coordinates.
* On the native side the two rank-one copies are faithful. In the central \({\rm SL}_2(3)\) a kernel avoids the central involution by independent torus parameters and so has odd order, since this is the unique involution. Its odd normal subgroup is trivial. For the derived group calculation of 10-identification, §1, the multiplier \(y^2/N(t)\) on the central translations is nontrivial for a nonsquare \(t\in\mathbb F_{27}^\times\) of norm \(-1\). Use that multiplier also on the opposite translations, with inverse exponent. The outer translations admit nontrivial square scaling as before. All nonsimple groups are conjugate to these, proving perfectness. The central torus test is unchanged. The integral root commutator calculations and rank-one sign check in §§2–3 there use unit structure constants and odd characteristic, and apply at three.
* In the paired word argument of 10-identification, §4, the simple-root groups have order \(27\) or \(3\) and the torus has order \(52\). The positive subgroup \(B\) has normal three-subgroup \(O_*X_i\) with this torus as quotient. If \(B\) contained the opposite of one of its positive groups, the two opposed groups would both lie in this normal three-subgroup. But they generate a rank-one group containing an involution by the two elementary matrix words, a contradiction even for the soluble group \({\rm SL}_2(3)\). This supplies the last injectivity step in (10) of that note. No assumption on simplicity of the native group is needed.

The paired projections therefore give the asserted isomorphism to the native entry. All new computations are in the indicated finite sections, a single projective four-point action, and the two fixed fields of sizes three and twenty-seven after the parameter calculation. The tensor dimension bound prior to fixing \(q\) is the uniform one in 08-parameters. The native input and arithmetic bounds of 10-identification are unchanged.
