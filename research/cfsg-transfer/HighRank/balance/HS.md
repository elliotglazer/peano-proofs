# The full determinant case with inner Sylow subgroup of order eight

**Theorem H.** Assume [32, (1)](../projective/32-field.md). Thus \(G\) is a finite nonabelian simple group, \(H=C_G(t)\) for an involution \(t\), \(X=H/O_{2'}(H)\), and
\[
       L=\mathrm{PSL}_2(q)\triangleleft X,\qquad
       C_X(L)=\langle t O_{2'}(H)\rangle,\qquad q=p^f\ \text{odd}.
\]
Assume the field projection has even order, \((q-1)_2=8\), and the image in the outer group contains the full determinant and field two-part, as in the third case of [32, (3)](../projective/32-field.md). Then \(q=9,\ O_{2'}(H)=1,\ H=\langle t\rangle\times\mathrm{Aut}(A_6)\) and \(G\) is the literal index-nine group HS. This gives the marked isomorphism to the word group and hence the presentation witnesses. There is no maximal-component hypothesis or induction assumption on other simple sections.

Here is the dependence of the theorem, including the extension to all the indicated field sizes. Write \(r=\sqrt q\). The field condition makes \(f\) even. The valuation hypothesis gives \(r\equiv3,5\bmod8\), so \(f/2\) is odd and the order-two field element accounts for the whole field two-part. The subgroup \(D\) of 32 is dihedral of order eight, and \(S\in{\rm Syl}_2(H)\) has order 64. As in 32 the lift of the order-two field element can be chosen involutory. Apply [33](../projective/33-fours.md). Row II is excluded by determinant parity. The two remaining rows have exactly the same actions on the elementary sixteens as at nine, with the same upper bounds on their stabilizers. These are statements about the full normalizers, proved in 33 §2–3, and do not require the field image to be a two-group.

* In row I apply [H4](HSFour.md). Its field lift in §1 uses the action assertion of 33 and the linear argument of 34 §1. The generator of the inner dihedral rotation has order four. The proof from \(P_b\) to the transfer test is unchanged. In (3) any element normalizing \(J\) preserves the lifted \(D\), because the projection is injective on \(J\) and sends it to a subgroup intersecting \(L\) in precisely the image of \(D\). An odd-order part centralizing \(J\) has no effect on the calculation, as shown there. Thus H4 applies without any bound on \(r\).
* In row III use [HF §1](HSFours.md) to split according to translation order two or eight. In the latter case [HP](HSPure.md) applies. In the former case use HF through the fusion calculations and [HK §§1–2](HSKernel.md). We give the two necessary local clarifications below. In particular we retain the conclusion
\[
 |K/O(K)|=7680,\qquad K=C_G(z),\qquad
 (K/O(K))/Y\simeq S_5,\quad |Y|=64,                                  \tag{1}
\]
where \(z\) is the central involution of \(D\) and \(Y\) denotes the projected two-subgroup of HF §6. The direct product conclusion about \(X\) stated in HF is taken only at \(q=9\).

First, for the \(I_{tW}\) calculation of HF (4) and HP (2), no control over odd-order field automorphisms of \(L\) is necessary. Indeed \(S\) normalizes \(J\) so \(C_S(J)=A_0=Z(J)\) is Sylow in \(C_G(J)\). Here \(C_G(J)\le H\). It follows from the central Sylow criterion of I.2 that
\[
                 C_G(J)=A_0\times O(C_G(J)).
\]
This proves \(C_G(R)=W\times O_R\) in that calculation, since \(C_G(R)\) contains \(W\) and \(A_0\cap C_G(R)=W\). Having adjusted an element of \(I_{tW}\) by \(R\) to centralize \(t\), it normalizes \(J=C_R(t)\) and hence \(D\) by the preceding intersection argument. It cannot interchange \(E_0,E_1\), since it fixes \(v,vz\) which distinguish the two normalizer actions. More explicitly in row III the unique nonidentity vector of \(E_i\) fixed by the full induced group is \(v_i\), where \(v_0=v,\ v_1=vz\). This follows from the point stabilizer \(\mathrm{GL}(U_i)\) and the translations. Thus the action on \(D\) preserves the two reflection parities, so is induced by \(D\) itself. After this correction the element centralizes \(D\) and \(A_0\), hence \(J\). Its odd part normalizes \(R\), acts trivially on \(J\) and \(R/J\), and therefore centralizes \(R\). This gives the exact stabilizer used in both papers.

Second, in the contradiction to the smaller symplectic image of HK §1, \(C_H(v)\) maps onto \(C_X(vO(H))\) by coprime lifting. This contains \(\mathrm{PGL}_2(r)\) by 33 §2, since the commutator with \(v\) on \(L\) is determined by its action on \(L\). This subgroup is not odd-by-two: at three it is \(S_4\), and for \(r\ge5\) it contains the nontrivial perfect group \(\mathrm{PSL}_2(r)\). Indeed elementary upper and lower transvections generate by elimination and are commutators by conjugating with \(\operatorname{diag}(\lambda,\lambda^{-1})\) for \(\lambda^2\ne1\). This suffices even with the extra odd field image. All remaining steps to (1) are the table computations and the ordinary fusion, isolation and odd-core recovery argument of HK §2.

Now the element represented by 68 in the HF table is an involution of \(K\), and
\[
                    C_K(68)\simeq C_H(v)
\]
by the conjugation of the pair in HK §1. Its image in the \(S_5\) of (1) is a transposition, since it acts by inversion on \(Z(Y)\) and has order two. Hence the image of \(C_K(68)\) is contained in \(C_2\times S_3\), and the kernel is an extension of an odd group by a two-group. It follows by [I.11](../../OddOrder/11-conclusion.tex) that \(C_K(68)\) is solvable. For \(r\ge5\) this contradicts the preceding paragraph. Thus \(r=3,\ q=9\), so the outer image is the full outer group and there is no extra odd field part.

The remainder is [HK §§3–5](HSKernel.md) for both odd kernels and the order, [HM](HSMatch.md) for the common Sylow marking of \(K,N\), and [HSGlue](../transfer/HSGlue.md) for the order-four tests, the degree-22 representation and the literal presentation. At the order step the model is used to count mixed pairs in the already identified direct product \(H\). No order, class length or character of the arbitrary \(G\) is imported from the model. The fixed presentation upper bound is the independent calculation cited by HSGlue.

## Replays and arithmetic scope

Use the following commands from this directory, then the **hs_glue.py** command in [HSGlue §1](../transfer/HSGlue.md) from its own directory. The model's source and the word group use the separate checks in [HSInputs](HSInputs.md) and [Presentations §3](../transfer/Presentations.md).

~~~text
python -B -X utf8 hs_fusion.py
python -B -X utf8 hs_pure.py
python -B -X utf8 hs_four.py
python -B -X utf8 hs_image.py ../../B5/eights.json
python -B -X utf8 hs_twists.py
python -B -X utf8 hs_kernel.py
~~~

The new variable calculations above only use fixed coordinates from an eight-element inner Sylow group, field maps and odd kernels inside given finite tables. Fusion descent at HF §5 uses the input subgroup order, with conjugators from the ambient table, and the remaining enumeration sizes are absolute constants. The finite scripts use exact integers, fractions, masks and permutations. There is no interval test, character library, assumed small-group database or assumed general catalogue. The sources I–III cited in the constituent proofs are the arithmetic versions of the named results in this project.
