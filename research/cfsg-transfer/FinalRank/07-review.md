# Chapter 7 application ledger

[07-w-twists.tex](07-w-twists.tex), SHA-256 `0B58884F548DDA3CAFFE8C95B5129359BD555FBAD28D2CF5EB4C40D8F77CFB85`.

The single-coordinate calculation replaces a full identification of all signed rows on the cyclic torus in [the longer even-column argument](../RankResearch/wc-even.md). The compatible character test uses [the twist argument](../RankResearch/wc-twist.md) with the simultaneous Gram calculation in F6.

## Inputs and consumers

* `f07:even` uses `f05:table` and `f05:selection` for the signed torus and translation values, `f05:isometry` for extension, projection and restriction, and `f06:gram` and `f06:degrees` for the unreflected \(p_W\) coordinates. `f02:section` applies in \(Y\) and in \(H\), with the prescribed involution power, including a nonidentity field coset in the latter. `f01:base` and `f01:klein` handle the conjugate axes and the torus images.
* F8 uses the positive degree \(p_W(1)=q(q+\delta)<2q^2\), \(p_W(ix)=h+1\) for \(x\in O_i\), and \(p_W(iu)=2+(h-1)[u\in A_i]\) for \(u\in K\) with \(\pi_i(u)\in Y_i\). The lower bound is \(|h+1|\ge q-1\) and the difference is \(\delta m k\). F8 also needs `f07:twist` for linear characters inflated from the field projection.
* F9 uses `f07:even` and `f07:axis` for the entire preimage of \(Y_i\), by then all of \(H_i\) because F8 has removed the field quotient. In particular a 2-part not on the relevant scalar axis receives no correction even when the odd factor belongs to \(A_i\).

## Checks

1. The projected characteristic function of the class of \(g^{-1}\), multiplied by \(|C_Y(g)|\), has coefficients \(\rho(g)\) on the signed orthonormal list. The inverse is necessary. These projected columns span \(\mathcal L\) by expanding any supported linear combination against the same list.
2. The coefficient at \(p_W\) of an allowed \(R(b)\) is two. The coefficient on \(I Q_r\) is one for \(r\ne0\), exactly the sum of the \(A_0,B_0\) coefficients. This gives \(h+1\) at the scalar \(d^r\), one at its product with a nonidentity translation, and two on a regular element of \(U\), including a central 2-part with nontrivial odd regular part.
3. A column of the allowed regular \(V\)-type consists entirely of \(A_i-B_i\) and \(C_j\) coefficients, of opposite common degrees \(1-h,h-1\). Zero degree puts the column in the span of the \(\Delta_{ij}\). This argument includes power \(v^m\) times a nontrivial odd regular element. It also proves that potential interchanges of \(i,i+M\) do not affect the desired conclusion. No table of the remaining global \(V\)-values is assumed.
4. Projection on \(H\) factors through \(O\) and restriction to \(Y\) preserves support because any involution power above \(zO\) is \(z\). Reciprocity then evaluates the \(p_W\) coordinate. The simplified two-value formula on \(iu\) requires the field projection of \(u\) to be trivial, which is explicitly required. The more general formula \(A_0^*+B_0^*\) does not need this condition.
5. The two equations of `f06:ratio` hold for every compatible twist, and the class-product scalar \(R\) is independent of the twist because each factor in a contributing ordered pair is an involution. Thus \(A=\Phi\) first, then \(C=h^3-1\). The remaining cleared polynomial is \((h-1)(d_0-1)(d_0+h\Phi)\), checked by expansion. Since \(h\equiv1\bmod4\), \(h\Phi+1=(h+1)(h^2+1)\) has exact 2-part four. The second root is impossible by \(d_0\equiv1\bmod m^2\), including at \(h=-3,5\), where both rejected roots are 5 modulo 16. The first root gives the principal position, excluded for a nontrivial twist by `f05:isometry`.
6. The conclusion about the cyclic quotient uses only a nontrivial character of a nontrivial finite cyclic quotient. It does not identify the odd kernel or lift a layer. All inputs precede F8, and the complete W index requires F9.

No comparison with the table of a smaller W simple group occurs in this chapter. The uncomputed cyclic-torus orientations of other rows are immaterial for the stated claims.
