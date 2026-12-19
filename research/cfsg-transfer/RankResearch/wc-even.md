# Wreathed Sylow subgroups. All even columns

Use [the degree theorem](wc-degrees.md) and its hypotheses. All labels follow [the Gram calculation](w-gram.md) in its first configuration, where \(a_0=\mathbf 1\). Write \(\rho^*\) for the signed local row on \(H\) obtained from a selected signed row \(\rho\) of \(Y\) by its unique selected extension to \(H/O\) followed by inflation. For \(P_{ii}\) use the sum \(A_i+B_i\), and likewise for the star. The theorem includes the odd field quotient and \(q=3\).

**Theorem.** The signed global rows in [the degree theorem](wc-degrees.md) are exactly the selected rows, with their indicated signs. On **every element with involution power \(z\)** their values are as follows.
\[
\begin{array}{c|l}
 \text{global row}&\text{value from } H\\\hline
 \mathbf 1&A_0^*\\
 b_0&B_0^*\\
 c_j\ (j\text{ odd})&C_j^*\\
 p&A_0^*+B_0^*\\
 a_i\ (i\ne0)&A_i^*+P_{i,-2i}^*\\
 b_i\ (i\ne0)&B_i^*+P_{i,-2i}^*\\
 r_{(i,j,l)}\ (i,j,l\text{ distinct})&
                      P_{ij}^*+P_{jl}^*+P_{li}^*
\end{array}
\tag{1}
\]
Here \(i+j+l=0\bmod m\) in the last row. For an arbitrary element of even order, conjugate its involution power to \(z\) before applying the table. This matters even within \(H\). In particular \(b_0(y)=h\) for a noncentral involution \(y\) of \(H\), although \(B_0(yO)=1\).

On **odd-order elements** of \(G\) the following pointwise relations hold.
\[
 c_j=b_0-1,\quad a_i=1+p,\quad b_i=b_0+p\quad(i\ne0),\qquad
                  r_o=1+b_0+2p.
\tag{2}
\]
In particular \(1-b_0+c_j\) vanishes on every odd-order element, and \(1+b_0-p\) vanishes on every even-order element. These two assertions use different supports.

## 1. The local columns inside \(Y\)

Write \({\cal C}(g)=(\rho(g))_\rho\) for the column on the signed selected list of \(Y\). For \(g\) of involution power \(z\) this vector belongs to the domain \(\mathcal L\) of the local isometry in row coordinates. Indeed the projection of the weighted class indicator at \(g^{-1}\) has these coefficients and is supported in the same allowed set by [the projection lemma](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B2/lowrank/sections.md). Conversely those columns span \(\mathcal L\). Any function in the domain is supported on that set, so its character expansion is the sum of its values times the columns of the inverses, with the class-size weights. In particular computing the isometry on these columns suffices.

Use the coordinates \((x,y)\) on the base \(B\), the generators \(a_1^{\rm ax},a_2^{\rm ax}\) of the two noncentral axes from [the local note, section 4](w-local.md#4-coordinates-for-the-fusion-at-b), and \(d=a_1^{\rm ax}+a_2^{\rm ax}\). We distinguish axis generators from the similarly named global rows. The group acting on \(B\) permutes \(d,-a_1^{\rm ax},-a_2^{\rm ax}\). Put \(\mu_{ij}(x,y)=\zeta^{ix+jy}\), with \(\zeta\) a primitive \(m\)-th root, and use \(R,L_s,W_s\) from [the Fourier note](w-fourier.md). Set
\[
             Q_r=\sum_{s\ne0}\zeta^{sr}W_s
                   =\sum_s\zeta^{sr}L_s\qquad(0\ne r\bmod m).
\]
In the last expression \(L_s\) is the sum of the \(B_i\) with \(2i=s\), the \(P_{ij}\) with \(i\ne j,\ i+j=s\) counted once, and \(C_s\) when \(s\) is odd.

The table of \(Y\) gives the following list, including cases in which the odd part of a regular element is nontrivial.

* If \(g\in U\setminus Z\) has 2-part \(b\in B\) with involution power \(z\), then \({\cal C}(g)=R(b)\), even when \(b\in Z\). Here the selected torus characters kill the odd part.
* At the central element \(d^r\) the column is \(R(d^r)+(h-1)Q_r\). At \(d^r u\) with \(u\) a nonidentity translation the column is \(R(d^r)-Q_r\). The differences at the \(B_i,P_{ij},C_j\) entries follow by comparing the central degrees and the translation values, and the \(A_i\) entries are unchanged.
* On \(V\setminus Z\) with 2-part \(v^l\ne1\), let \(\xi^2=\zeta\) for a primitive \(2m\)-th root \(\xi\), and \(\eta=-\zeta\), a primitive \(m\)-th root. Then
\[
 {\cal C}(g)=\sum_i\eta^{il}(A_i-B_i)
                  -(1+(-1)^l)\sum_{j\ {\rm odd}}\xi^{jl} C_j .
\tag{3}
\]
Indeed the determinant of \(v\) is \(-c\) where \(d=cI\), and the swap raises \(v\) to the \(h\)-th power, with \(h\equiv1+m\bmod 2m\). The sum of the coefficients of \(A_i-B_i\) in (3) equals the sum of the \(C_j\) coefficients. Both sums vanish unless \(l=m\bmod 2m\), when both equal \(m\). For the latter sum take \(l=2r\) and sum the progression \(\zeta^{jr}\) over odd \(j\). Consequently (3) is a combination of \(\Delta_{ij}=A_i-B_i+C_j\). One can first take the given coefficients of \(\Delta_{i j_0}\) for fixed odd \(j_0\) and correct the \(C_j\) by the differences \(\Delta_{0j}-\Delta_{0j_0}\).

Apply the unreflected Gram formulas. The image of \(R(b)\) at a nonzero \(b\) with involution power \(z\) is the vector
\[
 U_0+\sum_{o\ne0} U_o\!\!
             \sum_{(i,j,l)\in o}\mu_{ij}(b),\quad
 U_0=\mathbf 1+b_0+2p,\quad U_{o_i}=a_i+b_i,\quad U_o=r_o
                         \quad(o\text{ free}).
\tag{4}
\]
The image of \(Q_r\) is \(\sum_s\zeta^{sr}T_s\) for the template \(T_s\) of the Gram note. On the \(U\)-regular classes, the orbit sum at \(a_i,b_i\) is
\[
             \mu_{ii}+\mu_{i,-2i}+\mu_{-2i,i},
\]
exactly the value of \(A_i+P_{i,-2i}\) or \(B_i+P_{i,-2i}\). The free orbit gives six terms from its three unordered pairs. The central corrections use the \(B_i\) exponents \(2i\), \(P_{ij}\) exponents \(i+j\), and \(C_j\) exponents \(j\), which are exactly the occurrence indices in \(T_s\). This verifies (1) so far for \(U\)-regular, central and translation types.

There remains a labeling point for (3). In passing from the pairs of signed positions to their \(V_{o_i}\) labels, the Gram proof allows an interchange of \(i,i+M\), fixing \(0,M\). Thus in (3) one must provisionally allow the coefficient \(\eta^{\tau(i)l}\) instead of \(\eta^{il}\) at \(a_i-b_i\), where \(\tau\) preserves each pair \(\{i,i+M\}\). This discrepancy is invisible at the involution and at all even exponents \(l\).

## 2. Fixing the cyclic-torus signs

For pure 2-elements the computed columns are the actual global values by the local isometry and fusion. Take \(i\ne0,M\) and compare the global row \(a_i|_S\) with the local \((A_i+P_{i,-2i})|_S\) in the common Sylow subgroup. Their difference is integral as a virtual character. Ignore the possible discrepancy at odd \(l\) for a moment. Then its values are

* \(T-(h+2)=h^2-1\) at the identity,
* \((h-1)\zeta^{-ir}\) at \(-r a_1^{\rm ax},-r a_2^{\rm ax}\), \(r\ne0\bmod m\),
* \((h-1)(-1)^i\) at each of the \(m\) involutions outside \(B\),
* zero elsewhere.

For the axes this follows by moving the label to \(d^r\) and using (4) and the central correction. The outside involutions have global value \(1+(h+1)(-1)^i\) and local value \(1+2(-1)^i\). A remaining element outside \(B\) squares to a nonidentity power of \(d\), so its involution power is \(z\). A difference can arise there only for the odd powers of \(v\), exactly the elements of order \(2m\). In fact \(((x,y)t)^2=d^{x+y}\). Thus \(m^2/2\) outside elements have that order, and none in \(B\) does.

The listed values alone have integral pairing with \(A_i|_S\). The character \(A_i\) on the axes has value \(\zeta^{-ir}\) and on the outside involutions has value \((-1)^i\). The pairing is therefore
\[
 \frac{h^2-1+2(m-1)(h-1)+m(h-1)}{2m^2}
        =\frac{k^2+3\delta k}{2}\in\mathbb Z .
\]
If \(\tau(i)=i+M\), the discrepancy on each order-\(2m\) member is \(-2A_i\) since \(\eta^M=-1\). These terms contribute a further \(-1/2\) to the pairing, impossible. Hence every label is fixed. Equation (3) now gives (1) on \(V\)-regular classes too, since all the \(P\) values there are zero.

## 3. The extension to every even element

Let \(\mathcal A\) be the linear map on local row coordinates with one output coordinate per signed row of (1), obtained by summing the indicated input coordinates. For any other selected coordinate set its output to zero. By sections 1 and 2 the two maps \(I,\mathcal A\) agree on the columns of every element of \(Y\) with involution power \(z\). They therefore agree throughout \(\mathcal L\) by the spanning observation.

Let \(g\in H\) have involution power \(z\). The vector \((\rho^*(g))_\rho\) belongs to \(\mathcal L\). Indeed project the class indicator of \(g^{-1}\) in \(H\), multiplied by \(|C_H(g)|\), onto the selected rows. The coefficients are \(\rho^*(g)\) by orthogonality. This projection has support in the required section by [the projection lemma](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B2/lowrank/sections.md). It factors through \(O\), and restriction in the quotient to \(Y\) gives the corresponding row combination with these same coefficients. Any supporting element still has the required involution power, since the central involution of \(H\) maps to \(zO\) with a unique involution lift. This argument also works when the image of \(g\) lies outside \(Y\).

For any selected global \(\chi\), the value \(\chi(g)\) equals the value at \(g\) of the ordinary projection of \(\chi|_H\). Indeed its 2-part has centralizer in \(H\), so both projections are computed in the same centralizer. By reciprocity the resulting sum of signed multiplicities times \(\rho^*(g)\) is the \(\chi\)-coordinate of \(I\) on the vector just considered. This gives precisely (1) by \(\mathcal A\). An additional selected row would vanish on all even-order elements, by fusion of the involution powers. Such a nonprincipal row has total sum zero by orthogonality, so the sum over odd elements would be zero as well, contradicting selection. Conversely all the listed positions do occur in the induced differences and so are selected.

At odd-order elements the functions \(I\Delta_{ij}\) and \(V_o\) vanish since they were constructed on the allowed even support. The first gives \(c_j=b_0-1\) and \(b_i-a_i=b_0-1\). The second gives \(a_i+b_i=1+b_0+2p\) for \(i\ne0\), and \(r_o=1+b_0+2p\) for a free orbit. This proves (2).

## 4. Checks and uses

For \(m=4\) the only provisional interchange is \(1\leftrightarrow3\). There are eight order-eight elements of \(S\), whose correction would contribute \(-16/32\) to the pairing. At \(q=3\), \(\delta=-1\) the uncorrected pairing is \(-1\), and at \(q=5\), \(\delta=1\) it is \(2\). In both cases the integrality test excludes the interchange. Formula (3) when \(l=m\) is pertinent to elements with central 2-part and nontrivial odd part in \(V\). Excluding that value of \(l\) would omit an even class type.

In particular the rows needed in [the argument with two layers](ws-cover.md) match \(B_0,C_j\) exactly on the indicated preimage after conjugating the involution power, regardless of \(\Gamma\). The proof above uses no smaller wreathed recognition theorem. All column transformations are linear operations on the finite ordinary lists, and the integrality test is the signed character inner product over the \(2m^2\) members of \(S\).
