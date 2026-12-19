# An order obstruction for two dihedral Sylow factors

We prove a direct exclusion for a possible supporting simple group in [34](../projective/34-descent.md) and [39](../projective/39-support.md). This result uses the order comparison at the selected component. It does not assume knowledge of the simple group list, any upper bound on its automorphism group, or a lift of the fixed simple section over its odd kernel.

**Theorem SD.** Let \(J\) be nonabelian simple. Suppose that its Sylow two-subgroup \(P\) is a direct product of two dihedral groups of the same order \(2n\ge8\), with respective central involutions \(v_1,v_2\). Let an automorphism \(x\) of order two preserve \(P\) and exchange \(v_1,v_2\). Write \(z=v_1v_2,\ F=C_J(x)\). Suppose that

1. a subgroup \(F_0\le F\) maps onto \(\Delta={\rm PSL}_2(r)\) with odd kernel, where \(r\) is an odd prime power congruent to \(\eta=\pm1\bmod 8\);
2. \(F_0\) contains a four \(\langle z,s\rangle\le P\).

Then
\[
                            |J|>r^2(r^4-1)/2.
\]
In particular no such \(J\) can occur with the order comparison in 34 §4 or 39 §3. The two dihedral factors here are factors of a **Sylow subgroup**. We make no direct product assumption on \(J\).

## 1. Involution fusion in a dihedral product

First forget \(x,F_0\). Put \(P=D_1\times D_2\), with \(D_i=\langle p_i,s_i\rangle\), \(p_i\) a rotation of order \(n\), \(s_i\) a reflection and \(v_i=p_i^{n/2}\). There are three distinct \(J\)-classes meeting \(Z(P)^\#\). Indeed any fusion there is realized by \(N_J(P)\), by Sylow adjustment in a centralizer. The unordered pair \(\{v_1,v_2\}\) is characteristic in \(P\). Among elements of order \(n\), the largest possible centralizer in \(P\) has order \(2n^2\), attained exactly when one projection is a generating rotation and the other is central. Their \(n/2\) powers give the pair. Thus the normalizer fixes all three points since \(P\) acts trivially there and has odd index.

**Every** involution is conjugate into this center. For a class in \(J\), a member in \(P\) with largest \(P\)-centralizer has a full Sylow centralizer, by moving a Sylow subgroup of the centralizer through that member into \(P\). The number of \(P\)-classes attaining this maximum is odd, and the sum of their images in any binary quotient of \(P\) is zero by [31 §1](../projective/31-transfer.md), using perfectness. If none is central, either all full members have a reflection in exactly one coordinate, or all have reflections in both, since the centralizer orders are \(8n\) and \(16\), respectively. In the first case the sum of the two reflection parities detects every full member. In the second case the first parity does. Both contradict transfer.

Denote the three classes by \(\mathcal A_i=v_i^J,\ \mathcal Z=z^J\). We can choose the direct factors, keeping the central elements, so that
\[
 \begin{array}{ll}
 \mathcal A_i\cap P&=\{\text{involutions in }D_i\},\\
 \mathcal Z\cap P&=\{ab:a\in\mathcal A_1\cap P,\ b\in\mathcal A_2\cap P\}.
 \end{array}                                                     \tag{1}
\]
Here and below an involution has order exactly two.

To see this, for a reflection \(a\in D_1\) take a transporter sending \(a\) to the center and \(C_P(a)\) into \(P\), again by Sylow adjustment. It sends \(v_2\) into the center since \(v_2\) is the \(n/2\) power of \(p_2\in C_P(a)\), and all elements of order \(n\) have central \(n/2\) power. Hence it fixes \(v_2\). Exactly one of \(a,av_2\) belongs to \(\mathcal A_1\), the other to \(\mathcal Z\). We can make the desired choice independently for the two reflection parities in \(D_1\), replacing \(s_1,p_1s_1\) by themselves times the required powers of \(v_2\). The same holds interchanging the two coordinates. These new generators give commuting dihedral groups with unchanged central involutions. They generate \(P\) since their powers and products recover the original generators, so still give a direct product.

It remains to color the product of two reflections. In the elementary sixteen
\[
                    B=\langle v_1,a_1\rangle\times\langle v_2,a_2\rangle
\]
for reflections \(a_i\), all four \(a_1a_2 v_1^i v_2^j\) are \(P\)-conjugate, by the quarter turns. Suppose their class were \(\mathcal A_1\). Then \(B\) has seven points of that class, the three points of the first plane and the four products. Among the lines with all three points of this color, precisely three go through \(v_1\) and just one through \(a_1a_2\). Indeed the products form a coset of \(\langle v_1,v_2\rangle\), whose only point of the color is \(v_1\). A transporter from \(a_1a_2\) to \(v_1\) can be adjusted to take \(B\) into \(P\). Every elementary sixteen in \(P\) is a product of two such planes, by the rank bound on each projection. Having seven points of color \(\mathcal A_1\), the target has exactly the same description. It is impossible to send a point on one monochromatic line to a point on three. Symmetry excludes \(\mathcal A_2\). This proves (1).

## 2. Counting products of two colors

Write \(M=C_J(z)\), \(O=O_{2'}(M)\). We first prove
\[
                                 M=OP.                           \tag{2}
\]
For a reflection \(a\in D_i\), every conjugate in \(M\) which belongs to \(P\) is a reflection of \(D_i\). By (1) only \(v_i\) could give an exception, and then \(az\) would be conjugate to the opposite pure color, whereas (1) puts \(az\) in \(\mathcal Z\). Transfer of each reflection parity from \(P\) to \(M\) therefore restricts to that parity on \(P\). Indeed evaluate at the generating reflections. The involution has an odd number of fixed cosets, all giving the same parity, and the two-cycles contribute zero. The simultaneous kernel \(M_0\) has index four, with Sylow subgroup \(A=\langle p_1,p_2\rangle\). The normalizer of \(A\) in \(M_0\) fixes \(A[2]=Z(P)\) pointwise by the distinct classes. The action on \(A\) is thus a two-group, by the equivariant identification \(A/2A\simeq A[2]\) and the Frattini kernel lemma. It is also odd, since \(A\) is abelian and Sylow. By the normal complement criterion in [I.2](../../OddOrder/02-solvable.tex), \(M_0\) has a characteristic normal odd complement. This gives (2).

For \(a\in\mathcal A_1,\ b\in\mathcal A_2\), the product \(ab\) has even order \(2e\), as otherwise \(a,b\) would be conjugate. Put \(u=(ab)^e\), commuting with both. If \(e\) is even, rotation in the dihedral group gives \(au\sim a\) and \(bu\sim b\). By (1) applied to the commuting pair \(a,au\) we would have \(u\in\mathcal A_1\), and likewise \(u\in\mathcal A_2\). Thus \(e\) is odd. We now have \(au\sim b,\ bu\sim a\), whence \(u\in\mathcal Z\) by (1).

All pairs yielding \(u=z\) form a Cartesian product. In fact \(a,b\in M\); conjugate \(a\) into \(P\) within \(M\). By (1) the only element of \(\mathcal A_1\cap P\) whose product with \(z\) belongs to \(\mathcal A_2\) is \(v_1\). Similarly for \(b\). Thus \(a\in v_1^M,\ b\in v_2^M\). Conversely by (2) their images modulo \(O\) are \(v_1O,v_2O\), so their product belongs to \(zO\) and has involution power \(z\), using centrality of \(z\) and oddness of \(O\). By conjugacy an analogous rectangle of pairs lies over each \(u\in\mathcal Z\).

Now reintroduce \(x\). Since it interchanges the two colors, it interchanges the chosen \(D_i\) by (1) and generation by involutions. Put \(h=|v_1^M|=|v_2^M|\). All rectangles have \(h^2\) points and
\[
       |\mathcal A_1|^2=h^2|\mathcal Z|,\qquad
       |\mathcal A_1|=h\,|\mathcal Z\cap F|.
\]
For the second identity count pairs \((a,a^x)\). Their product is inverted by \(x\), so the involution power is fixed by \(x\). At each fixed involution the two sides of its rectangle are interchanged by \(x\), giving exactly \(h\) pairs. Consequently
\[
                        |J|=|M|\,|\mathcal Z\cap F|^2 .            \tag{3}
\]
The count uses the central power and does not assert commutation of the two colors at this stage.

## 3. The odd torus

Write \(r-\eta=m k\), with \(m\) a two-power and \(k\) odd. In \(\Delta\) the centralizer of an involution has order \(r-\eta\), dihedral with cyclic rotations of order \((r-\eta)/2\). This follows from the two eigenlines and their normalizer, using the norm-one torus in the nonsplit case as in [22 §1](../projective/22-dihedral.md). The odd kernel in the map \(F_0\to\Delta\) permits Sylow adjustment over the subgroup generated by the image of \(z\), so \(C_{F_0}(z)\) surjects onto that dihedral group. Thus
\[
             |\mathcal Z\cap F|\ge |\Delta|/(r-\eta).
\]
Also \(s\) acts by inversion on the odd torus of order \(k\), since it projects to a second involution centralizing the image of \(z\). Write \(s=s_1s_2,\ s_2=s_1^x,\ s_i\in D_i\); both \(s_i\) are reflections by (1), since \(s\) is fixed, is an involution and differs from \(z\).

We claim \(k^2\mid |O|\). Let \(p\mid k\) be prime and \(b=k_p\) its full power in \(k\). Take a Sylow \(p\)-subgroup \(Y\) of \(O\) invariant under \(\langle s_1,s_2,x\rangle\), a two-group acting by automorphisms on the odd group \(O\). Then \(C_Y(x)\) is Sylow in \(C_O(x)\). Indeed extend a Sylow \(p\)-subgroup of \(C_O(x)\) to an invariant Sylow subgroup of \(O\) and use conjugacy by \(C_O(x)\) as in [I.2, invariant Sylow subgroups](../../OddOrder/02-solvable.tex).

Let \(H\) be the intersection of \(O\) with the preimage in \(C_{F_0}(z)\) of the odd torus. By (2) it still maps onto that torus, as the preimage modulo \(H\) is a two-group. Choose a Sylow \(p\)-subgroup of \(H\) invariant under \(s\), and extend it to an \(s\)-invariant Sylow subgroup of \(U=C_O(x)\). All \(s\)-invariant Sylow subgroups of \(U\) are conjugate by \(C_U(s)\). Thus \([C_Y(x):C_Y(x,s)]\ge b\), since \(C_Y(x)\) is \(s\)-invariant and \(s\) inverts the torus. Finally
\[
   C_Y(x)\cap C_Y(x)^{s_1}\ \le\ C_Y(x,s)
\]
because \(x^{s_1}=xs\). Taking the product of these two subgroups as sets gives \(|Y|\ge b^2\), proving the divisibility.

## 4. Equality is impossible

We have \(|P|\ge m^2\). Indeed \(C_P(x)\) is a diagonal copy of \(D_1\); if \(F_0\) has a full Sylow subgroup in \(C_P(x)\) this is immediate. In the general case the following proof avoids making that additional assumption. The two-part of \(C_{F_0}(z)\) is at least \(m\), so the same holds for \(C_M(x)\). By (2), \(C_M(x)\) maps to the fixed group of \(x\) on \(M/O=P O/O\) with odd kernel. That fixed group is the indicated diagonal, of order \(2n\). Hence \(2n\ge m\).

If \(|J|\le r^2(r^4-1)/2\), then (2), (3) give
\[
      1\le \frac{|O|}{k^2}
      \le \frac{|J|}{|\Delta|^2}
      \le 2\frac{r^2+1}{r^2-1}<3 .
\]
The first ratio is an odd integer. Thus \(|O|=k^2\). For each \(p\mid k\), the two subgroups \(C_Y(x)\) and \(C_Y(x)^{s_1}\) in §3 each have order exactly \(b\), generate \(Y\) and are cyclic. Indeed the first has an \(s\)-equivariant conjugate containing a subgroup mapping onto the cyclic torus of order \(b\). It follows that \(Y/\Phi(Y)\) has rank at most two.

For this final step take \(Y\) invariant under all of \(P\langle x\rangle\), allowed by the same coprime action argument. The actions of \(v_1,v_2\) on \(Y/\Phi(Y)\) coincide, since \(z\) centralizes \(O\). They are both trivial. Otherwise the first dihedral factor has noncommuting images, since \(v_1\) is in its derived group. In dimension at most two, two noncommuting involutions in odd characteristic have scalar common centralizer. Indeed a nonscalar involution has two distinct eigenlines, and an operator diagonal there with distinct entries could commute only with other diagonal operators. The second dihedral group would then act by scalars, killing \(v_2\), a contradiction. By the Frattini kernel lemma each \(v_i\) centralizes \(Y\). Taking one such subgroup for each prime proves that both centralize all of \(O\), by divisibility of the order of their common centralizer. The conclusion is immediate also for \(k=1\).

Now \(v_i\in Z(M)\) by (2), so \(h=1\). Every pair of opposite colors commutes by the rectangle description in §2. Their normal closures in \(J\) commute, impossible for two nontrivial normal subgroups of a nonabelian simple group. This proves the theorem.

The proof uses only Sylow operations, transfer on classes, finite dihedral group calculations and fixed subgroup lifting over odd kernels. The rectangle count is a count on pairs of elements, and the parity and prime power tests are bounded by the relevant table sizes. No information about class fusion outside the three colors is required.
