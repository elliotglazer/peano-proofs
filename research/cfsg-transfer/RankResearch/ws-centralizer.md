# The wreathed centralizer and its normalizers

## 1. Local theorem

Let \(G\) be a finite nonabelian simple group with Sylow subgroup \(S\) at two of the form
\[
 S=B\rtimes\langle t\rangle,\qquad B=C_m\times C_m,\qquad
 m=2^a\ge4 ,
\]
where \(t\) is an involution interchanging the factors. Let \(z\) be the involution in \(Z(S)\), \(H=C_G(z)\) and \(O=O_{2'}(H)\). Use the dihedral identification on simple sections of \(H\), including the four-group case, as specified in [the quotient argument](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B2/lowrank/centralizer.md). That input follows from [B3.17](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B3/DihedralRecognition.md) with the odd-order theorem. The isolated-involution result used in [fusion](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B2/lowrank/fusion.md) is [B3.4](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B3/ZStar.md).

**Theorem.** There are an odd prime power \(q\ge3\), a sign \(\delta\) with \(\delta q\equiv1\bmod4\), and an odd divisor \(d\) of \(k=(q-\delta)/m\), such that \(m=(q-\delta)_2\) and
\[
 \begin{split}
  J&=\begin{cases}{\rm GL}_2(q)&\delta=1,\\
                   {\rm GU}_2(q)&\delta=-1,\end{cases}
  \qquad H\simeq J/C_d,\qquad O=O_{2'}(Z(H))\simeq C_{k/d},\\
  [G:H]&=q^2(q^2+\delta q+1),\qquad
  |G|=q^3(q^2-1)(q^3-\delta)/d .                                \tag{1}
 \end{split}
\]
The unitary group is the full isometry group of the plane. The subgroup \(C_d\) is scalar. All involutions are conjugate. In particular the local theorem supplies the hypotheses of [the two recognition arguments](wr-recognition.md) with the exact index. The determination \(d=(3,q-\delta)\) is a conclusion of recognition and is not used below.

The proof also gives the centralizers of the Sylow subgroup and its base, both families of tori, and the local Sylow normalizers at the odd primes. We record these explicitly in §§3–4. The two auxiliary notes [on two layers](ws-cover.md) and [on centralizing lifts](ws-layer.md) concern a different route. Neither theorem from them is required here. The argument below uses no classification assumption on smaller simple semidihedral or wreathed sections.

## 2. Proof of the local theorem

The full action on the base and on \(\langle Z(S),a_1^{m/2},t\rangle/Z(S)\) in [fusion §§3–4](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B2/lowrank/fusion.md) gives the single involution class, the \(S_3\)-action on \(E^\#\) for \(E=\Omega_1(B)\), and the cyclic center of the local quotient of order \(m\). By [the determination of the extension](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B2/lowrank/centralizer.md), followed by [the plane comparison](w-local.md), this quotient has the form
\[
                 H/O=Y\rtimes\Gamma,\qquad Y=J/C_k ,
\]
with the parameter \(q\) above and \(\Gamma\) of odd order acting by field automorphisms modulo the scalar center. Here the only appeal to simple dihedral identification is on a section of \(H\), which is proper by simplicity. The case of a nontrivial normal 2-subgroup of the projective quotient gives \(q=3\) directly. This part fixes the sign, the field and the center before any information on the size of \(O\).

The [ordinary local calculation](w-local.md), [Fourier calculation](w-fourier.md), [integer Gram calculation](w-gram.md) and [degree comparison](wc-degrees.md) give, for \(y\in E^\#\setminus\{z\}\),
\[
 e=[O:C_O(y)],\qquad [G:H]=e^2q^2(q^2+\delta q+1),\qquad
 p(1)=q(q+\delta)
\]
for an ordinary irreducible \(p\). At this stage both \(e\) and \(|\Gamma|\) are unknown. The use of this particular row avoids the need to control the sign of an unknown degree.

For each \(i\in E^\#\) put \(H_i=C_G(i)\), \(O_i=O_{2'}(H_i)\), \(A_i=O_i\cap C_G(E)\). Let \(K=O_{2'}(C_G(E))\). The [even columns](wc-even.md) give \(p=A_0+B_0\) on the section with involution power \(i\) and image inside \(Y\), using the local table at \(i\). In particular \(p(ix)=1+\delta q\) for \(x\in O_i\). For \(u\in K\) with image in \(Y\) on this side, the image belongs to the odd diagonal torus. If nonidentity, the two local rows both take value one on it. Thus
\[
                     p(iu)=2+\delta m k [u\in A_i].
\]
This is precisely the needed instance of [the field-factor theorem](ws-field.md), since \(q(q+\delta)<2q^2\) and \(|1+\delta q|\ge q-1\). Its other character input is [the no-twist theorem](wc-twist.md). That theorem uses the earlier local and Gram calculations, before any assertion on \(\Gamma\). The field-factor theorem, including its [split point-stabilizer step](rep-field-borel.md), now gives \(\Gamma=1\). In particular this step requires neither a component in \(H\) nor a centralizing action on \(O\). When \(q\le9\), the field degree itself has no nontrivial odd divisor.

Apply [the fixed-space bound](wc-fixed.md) and [the inertia theorem](wc-inertia.md). To see the local input for the former directly, the map of \(C_G(E)\) to \(H_i/O_i\) has kernel \(A_i\) and image the diagonal torus of order \(m^2k\). Indeed a lift of a centralizer element can be adjusted at the second involution by Sylow conjugacy in its preimage over the odd kernel. The preimage of the odd part of this torus is \(K\), and \([K,B]\le\bigcap A_i\). Consequently the index \(a_0=[A_z:A_z\cap A_y]\) divides \(k\), exactly as needed there. The conclusions are
\[
                    O\le Z(H),\qquad O\simeq C_{a_0}.
\]
In particular \(e=1\), giving (1) for the index. For \(a_0=1\) this already gives \(H=Y\). Otherwise \(k>1\) and \(q>9\), so the odd central extension calculation of [the inertia theorem §3](wc-inertia.md) applies and gives \(H\simeq C_{a_0}\times Y\). In \(J\) the odd scalar group \(C_k\) is a direct factor, since the odd part of the determinant on these scalars is squaring, a bijection. The kernel of the odd part of the determinant is the other factor and identifies with \(Y\). We obtain \(H\simeq J/C_d\) with \(d=k/a_0\). Taking orders proves the remaining identity in (1). This argument includes \(q=3,5,7,9\) on the \(a_0=1\) branch and does not use the lifting assertion for a perfect layer there.

## 3. The two tori and centralizers of subgroups at two

Work in the model just obtained. Write \(F\) for \(\mathbf F_q^\times\) in the linear case and for the norm-one group of \(\mathbf F_{q^2}^\times\) in the unitary case. Thus \(F\) is cyclic of order \(n=q-\delta\). In orthonormal coordinates in the unitary case take
\[
 U=(F\times F)/\Delta C_d,\qquad
 V\simeq \mathbf F_{q^2}^{\times}/C_d,\qquad
 Z_0=\Delta F/\Delta C_d.
\]
The first group is diagonal. For the second group take multiplication on the quadratic extension in the linear case and \(\operatorname{diag}(s,s^{-q})\) in hyperbolic coordinates in the unitary case. The norm and the hyperbolic basis are the ones in [the plane calculation](w-local.md). Both tori contain the scalars \(Z_0\). Their orders are \(n^2/d,(q^2-1)/d\) respectively, and \(U\simeq C_n\times C_{n/d}\) by using the ratio of the coordinates and the second coordinate modulo \(C_d\).

For any nonscalar element of either torus the centralizer in \(H\) is exactly its torus. Indeed its two distinct eigenlines must be preserved as a pair, and a swap can centralize its image only if the original two eigenvalues are interchanged by a scalar in \(C_d\). Such a scalar would have square one, hence would be one. The pointwise stabilizer of the two lines is the indicated torus, by diagonalization. The swap on \(U\) interchanges the factors, and on \(V\) acts by exponent \(\delta q\), using field conjugation or the hyperbolic exchange. In each case an involutory swap exists and
\[
                   [N_H(U):U]=[N_H(V):V]=2 .
\]
For this normalizer claim choose a nonscalar member and use its eigenlines to see that the normalizer preserves the pair. The fixed group of either swap is precisely \(Z_0\), from the centralizer test just proved. In particular \(Z(H)=Z_0\). The cyclic torus \(V\) has a unique involution \(z\), so \(N_G(V)=N_H(V)\). More generally a nonscalar member of either torus with involution power \(z\) has the same centralizer in \(G\) as in \(H\).

The diagonal 2-group and a swap give a subgroup of order \(2m^2\), Sylow in \(H\) by \((q+\delta)_2=2\). After conjugacy in \(H\) we take it to be \(S\). The base is intrinsic. Every abelian subgroup of \(S\) not contained in the base has order at most \(2m\), by taking the centralizer in \(S\) of an element outside the base. Since \(m^2>2m\), the diagonal subgroup of order \(m^2\) is \(B\). We consequently have
\[
 \begin{gathered}
        C_G(E)=C_G(B)=U,\qquad N_G(E)=N_G(B)=N_G(U),\\
        N_G(E)/U\simeq S_3,\qquad
        C_G(S)=Z_0,\qquad N_G(S)=S Z_0=S\times O .
                                                               \tag{2}
 \end{gathered}
\]
Indeed \(C_G(E)\le H\) is the centralizer of the noncentral diagonal involution there. The relations \(E=\Omega_1(B)=\Omega_1(U)\), \(U=C_G(E)\) and \(B=U_2\) give the normalizer equalities, and fusion supplies the action. The unique involution of \(Z(S)\) places \(N_G(S)\) in \(H\), and the characteristic base puts it in \(N_H(U)\). For a diagonal element to normalize \(S\), its commutator with the swap must lie in \(B\). On the odd part this says exactly that the swap fixes it. The odd fixed subgroup is \(O\) and the full fixed group is \(Z_0\), proving (2). In particular \(N_G(U)\) here is larger than \(N_H(U)\).

## 4. Odd Sylow subgroups inside the centralizer

Let \(r\) be an odd prime dividing \(|H|\), and let \(P\) be Sylow at \(r\) in \(H\).

* If \(r\mid q-\delta\), take \(P=U_r\). Its order is \((q-\delta)_r^2/d_r\), where the subscript gives the prime part. It contains a nonscalar since projection to the eigenvalue ratio maps it onto \(F_r\). Hence \(C_H(P)=U\) and \(N_H(P)=N_H(U)\). The second assertion follows from the first and the characteristic Sylow subgroup of the abelian torus.
* If \(r\mid q+\delta\), take \(P=V_r\) of order \((q+\delta)_r\). This subgroup meets \(Z_0\) trivially, so \(C_H(P)=V\) and \(N_H(P)=N_H(V)\) for the same reason.
* If \(q\) is a power of \(r\), take the subgroup of translations of \({\rm SL}_2(q)\) of order \(q\) inside the plane group. It maps bijectively to the translations in the projective quotient \({\rm PGL}_2(q)\). Their centralizer there consists of the translations, since a commuting map preserves their unique common fixed point and an affine map commuting with all translations has slope one. Their normalizer there is the full point stabilizer. The inverse image of the translation group in \(H\) is \(P\times Z_0\) by the order and the determinant-one lift, with \(P\) its characteristic Sylow subgroup at \(r\). Therefore \(C_H(P)=P\times Z_0\) and \(N_H(P)\) is the full preimage of the point stabilizer. In particular the normalizer quotient by this centralizer is cyclic of order \(q-1\).

These last statements are local to \(H\). They claim no equality between an odd Sylow subgroup of \(H\) and one of \(G\). All order comparisons use (1) and ordinary finite fields of size at most \(q^2\). No construction of conjugating elements, centralizers or tori needs search beyond subgroups of the input or these plane groups. The arithmetic bounds for the character steps and the auxiliary extensions occur in their respective linked proofs.
