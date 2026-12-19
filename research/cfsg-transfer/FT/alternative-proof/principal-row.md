# The principal row, the order of the factors and the cyclic complement

Continue under the hypotheses of [the derived-core argument](derived-core.md) for type III or IV. Here \(e=|A|\) is prime, since a type III or IV witness has prime index \(|M:M'|\), and \(p=|B|\) is a different odd prime. We prove
\[
 \operatorname{proj}_{\eta}\tau(\rho-\zeta_l)=R_0,\qquad
 R_0=\sum_j\eta_{0j},\qquad p<e,\qquad U\text{ cyclic}.            \tag{1}
\]
These are the principal-row projection and the group structure in [MathComp PF11, (11.9)](https://github.com/math-comp/odd-order/blob/8237e74c6f22ecde1f6b0f07350d0d30d0e03169/theories/PFsection11.v#L1002-L1005). The proof uses neither a general theorem on coherence of the second layer nor an assumed isometry on its union with the first.

Recall \(K=P\rtimes U=M'\), \(P\) elementary abelian of order \(p^e\), \(F=P\times C=K'\), \(C=C_U(P)=U'\), \(u=|U:C|\), \(m=(u-1)/e\). The faithful action of \(U/C\) on \(P\) has \(e\) distinct nontrivial weight lines over a splitting field, permuted transitively by \(A\). The character \(\psi\) of \(M\) in [§2 there](derived-core.md) has degree \(u=1+em\), where \(m\ge2\) is even, and \(\psi(ba)=b_j(b)\) on \(BA^\#\), with \(j\ne0\). Use the same notation
\[
 \rho=\operatorname{Ind}_K^M1,\qquad
 \mu=\operatorname{Ind}_K^M(\psi|_K),\qquad
 H_l=\tau(\zeta_l-\rho),\qquad Y=\tau(\mu-u\rho),
\]
where \(\zeta_l\) runs through the inductions of nonprincipal linear characters of \(K\), one per \(A\)-orbit. These are precisely the inductions from nonprincipal irreducibles of \(K\) killing \(F\) because \(K/F\) is abelian.

## 1. Two possible projections

Each \(H_l\) is orthogonal to all mixed rectangles, has principal coefficient \(-1\) and squared norm \(e+1\). Its projection to the signed array has squared norm at most \(e\), since \(H_l-\bar H_l\) has squared norm two and its two units lie outside the array. Also \(H_l-H_b\) has squared norm two for any distinct indices, so all \(H_l\) have the same projection by [the rectangle calculation, §3](three-characters.md).

Write \(h_{ij}=[H_l,\eta_{ij}]\). Then
\[
       h_{00}=-1,\qquad h_{ij}=h_{i0}+h_{0j}+1 .
\]
If any \(h_{0j}\ne-1\), every row costs at least one and hence exactly one in squared norm. This forces the projection to be \(-C_0=-\sum_i\eta_{i0}\), as in [the three-character proof](three-characters.md). Otherwise each row is constant, the first with all entries \(-1\). The other rows agree by power changes acting transitively on nonprincipal characters of \(A\) while fixing the \(u\)-th roots, possible since \((e,u)=1\). These fix \(\zeta_l\), induced from a linear character of \(K/F\) of order dividing \(u\), and commute with packet extension. Thus a nonzero entry in any other row would cost a total of at least \(ep\), impossible. The projection in this case is \(-R_0\), so \(p\le e\) and hence \(p<e\).

## 2. Excluding the column

Suppose the projection is \(-C_0\). The remaining unit in each \(H_l\) gives
\[
               H_l=\chi_l-C_0 .
\]
The \(\chi_l\) are signed irreducibles of \(G\) outside the array, mutually orthogonal by the Gram relations, and \(\chi_{l^*}=\bar\chi_l\).

By [the local congruence, §2](three-characters.md),
\[
                Z=(Y-C_j+C_0)/e
\]
is a real integral vector with \([Z,1]=-m\). Put \(x=[Y,\chi_l]\), independent of \(l\) since \([Y,H_l]=eu\). Then \(x/e=[Z,\chi_l]\) is an integer. In fact this integer is even. Indeed \([Z,H_l]=u-1\) and \([Z,C_0]\) is even by reality and the even principal coefficient of \(Z\). Projection of \(Y-uH_l\) onto the \(m\) units \(\chi_b\) now gives
\[
                m x^2-2u x\le e .
\]
Since \(u=1+em\), this leaves only \(x=0\) or \(x=2e\). The left side at \(4e\) equals \(8e(me-1)>e\), is increasing above that point, and already exceeds \(e\) at \(x=-2e\) and below.

Consider the mixed virtual character
\[
                  L=\tau(\psi-1-m\zeta_l)
                    =Z+\eta_{0j}-1-mH_l .                         \tag{2}
\]
The equality is the same integral calculation that gave \(Z\), replacing \(m\rho\) by \(m\zeta_l\). Its squared norm is \(2+m^2\) by the local irreducibles. The coefficients on \(\chi_b\) are \(x/e-m[l=b]\). They cost exactly \(m^2\) in either remaining case. Thus only two units remain, one the principal coefficient \(-1\). On subtracting \(\eta_{0j}-1\) the resulting vector vanishes on the mixed classes and has zero principal coefficient. Its array support has at most two entries, so by the rectangle identity it is empty. The other unit in \(L\) is therefore \(\eta_{0j}\). Substituting in (2) gives
\[
        Z=\frac{x}{e}\sum_b\chi_b-m C_0,\qquad
        Y=C_j-u C_0+x\sum_b\chi_b .                               \tag{3}
\]
Outside \(\Delta\) we have \(\chi_b=C_0\) and \(Y=0\). Thus there
\[
             C_j=D_* C_0,\qquad
             D_*=u-mx\in\{u,\,2-u\},\qquad |D_*|\ge2e-1 .
\]
This contradicts the same partner argument as before. For a free partner, [the norm calculation, §4](three-characters.md) uses only the displayed equality and the lower bound on \(|D_*|\). For a nonfree partner the vectors \(\chi_l-\bar\chi_l\) and \(C_j-D_*\chi_l\) are supported on \(\Delta\). The [opposite-side vector, Coherence §4](../coherence/README.md) has the form \(\pm R_i\) plus a signed unit outside the array. That unit lies on a different dual pair from \(\chi_l\), since its dual difference is supported disjointly from \(\Delta\). The inner product with \(C_j-D_*\chi_l\) is then \(\pm1\) despite the disjoint supports. This contradiction finishes the first two conclusions in (1).

## 3. A single split weight and all its extensions

It remains to show \(U\) is cyclic. The \(p\)-power field automorphism permutes the weights of \(U/C\) on \(P\) and commutes with the transitive action of \(A\). It therefore acts on the \(e\) weights by a power of an \(e\)-cycle. If nonidentity, it is transitive since \(e\) is prime. Every \(U\)-invariant subspace over \(\mathbb F_p\) splits after extension as a sum of weight lines stable under this field automorphism. Hence \(U\) itself acts irreducibly, precisely the [Galois case in PF9](https://github.com/math-comp/odd-order/blob/8237e74c6f22ecde1f6b0f07350d0d30d0e03169/theories/PFsection9.v#L324). The kernel of one weight then equals the kernel of every weight, thus is trivial by faithfulness. This embeds \(U/C\) in a finite field's multiplicative group, so \(U/C\) is cyclic. As \(C=U'\), a maximal-subgroup argument makes \(U\) cyclic. Indeed every maximal subgroup of a nilpotent group is normal of prime index and contains \(U'\), so a lift of a generator cannot be contained in one.

Suppose instead all weights are fixed by the field automorphism. Their values are in \(\mathbb F_p\), so the weight lines split already over this field by solving the defining equations there. We use the dual space, which gives \(e\) lines of linear characters of \(P\) with the same properties. Work in \(K/C=P\rtimes(U/C)\). Choose one of the lines and a nonzero functional \(\lambda\) on it, viewed as a linear character of \(P\). The image of \(U/C\) on the line has order \(a\mid p-1\), \(a>1\), and its kernel \(V\) has order \(v=u/a>1\), since \(u\ge 2e+1>p\).

There are \((p-1)/a\) orbits of \(U/C\) on the nonzero members of the chosen line. For each representative take all \(v\) extensions to \(P\rtimes V\) by arbitrary linear characters of \(V\), then induce to \(K/C\). These are distinct irreducibles of degree \(a\). Indeed their restrictions to \(P\rtimes V\), normal in \(K/C\), are the corresponding sums of distinct translates, with different sums disjoint by the orbit and the character of \(V\). Inflate to \(K\) and induce to \(M\). The resulting \(\xi_s\) are again distinct irreducibles, of degree \(ea\), since the translates under \(A\) move the line through all \(e\) positions. This list is closed under duality as negation preserves the chosen line. Its size is
\[
                         r=\frac{p-1}{a}v\ge2v ,
\]
since \(a\) is odd. Every \(\xi_s\) is orthogonal to \(\mu\) by restriction to \(K\), where the latter uses a character of degree \(u>a\). It is also orthogonal to every \(\zeta_l\) and to \(\rho\).

Set
\[
              T_s=\tau(\mu-v\xi_s).
\]
These degree-zero differences are supported locally on \(K^\#\). They have squared norm \(e+v^2\) and are orthogonal to every \(H_l\). Orient the differences
\[
                 \tau(\xi_s-\xi_t)=\varphi_s-\varphi_t
\]
by the same pair argument as in [the derived-core proof, §3](derived-core.md). It applies since \(r\ge2v\ge6\), the \(\xi_s\) are orthonormal of one degree, and their differences vanish at 1 and outside \(K\). Thus the \(\varphi_s\) are mutually orthogonal signed units of \(G\) outside the array and \(\varphi_{s^*}=\bar\varphi_s\). The vector \(J=T_s+v\varphi_s\) is independent of \(s\). Write \(t=[J,\varphi_s]\), independent of \(s\) by the norms of the \(T_s\). Then
\[
                    \|J\|^2=e+2vt,\qquad
                    J-\bar J=C_j-C_{-j}.                          \tag{4}
\]
The last equality follows because the dual differences for \(\xi_s\) cancel, leaving \(\tau(\mu-\bar\mu)=Y-\bar Y\), determined by the congruence for \(Y\).

In (4) the \(e\) pairs \((\eta_{ij},\eta_{-i,-j})\) have coefficients differing by 1, so the array costs at least \(e\). The separate units \(\varphi_s\) cost \(rt^2\). Thus
\[
                           rt^2\le2vt .
\]
Either \(t=0\), or \(t=1\) and \(r=2v\). In both cases equality holds throughout. The array part of \(J\) consequently uses one signed unit in each of the \(e\) pairs, and nothing else in the array. The rest of \(J\) is \(t\sum_s\varphi_s\).

Pair \(T_s=J-v\varphi_s\) with \(H_l\). Its array contribution is \(\pm1\) since \(H_l\) projects to \(-R_0\), and exactly one of the chosen units has first index zero. The values \([H_l,\varphi_s]\) are one common integer \(c\) by orthogonality to the differences of the \(T_s\). Hence
\[
                         0=\pm1+(rt-v)c .
\]
But \(rt-v=\pm v\) and \(v>1\), impossible. This proves cyclicity in (1), excludes type IV and leaves type III in this pair of cases.

## 4. Uses and finite reasoning

For the [source setup](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/FeitThompson/Statements/TypeIIIIVExclusionStatements.lean#L177-L198), the local isometry takes the principal character to 1 by the [normalization in its definition](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/FeitThompson/Representations/CyclicTIIsometryMixedSetValues.lean#L44-L54). Thus its principal sign is \(+1\) and the local \(\mu_{i0}\) are the inflations of the linear characters of \(A\), summing to \(\rho\). The ambient isometry preserves inner products and integrality, so its images of the product characters are signed orthonormal units. It preserves 1 and agrees with induction on the mixed rectangles. The array is therefore the one recovered uniquely by intersections in [Coherence, §2](../coherence/README.md), and has the power action used in §1. Consequently (1) gives the [source projection](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/FeitThompson/Statements/TypeIIIIVExclusionStatements.lean#L368-L381) for every allowed setup.

The case \(m=2\) needs no orientation choice in §2. The later equality case \(r=2v\) is retained explicitly in §3. The lists in that section are indexed by at most \(p-1\) field elements and \(v\) linear characters, bounded by the original group table. Each orbit, restriction, power action, inner product and sign test uses finite tables as in [the derived-core argument, §5](derived-core.md). The use of the finite-field automorphism can be verified by raising the weight entries to the \(p\)-th power in the one splitting field. Thus the additional induction needed here only collects bounded arrays with the traces of arithmetic operations on their entries. The output does not include a proof of the upstream hypotheses on local groups and packets or any general coherence theorem.
