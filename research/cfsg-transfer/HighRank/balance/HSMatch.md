# Matching the two local groups

**Theorem HM.** Under [HF](HSFours.md) and [HK](HSKernel.md), the local groups
\[
             K=C_G(z),\qquad N=N_G(W),\qquad P=K\cap N
\]
satisfy the marked hypotheses of [HSGlue §1](../transfer/HSGlue.md). The comparison allows precisely the following *list of possibilities* before any further global tests:
\[
            \alpha^i\beta^j\quad(0\le i,j\le 1),\qquad
 \alpha:p\mapsto pz,\quad
 \beta:b\mapsto b u_0,\quad t\mapsto tz ,
\]
with unmentioned generators fixed, as dictionaries in [hs_twists.py](hs_twists.py). Not all these possibilities have to occur. In particular the identification at index nine follows on applying the degree-22 comparison of HSGlue.

Use the replay and conventions of HK. All local tests below occur in **matching** or **hmark** of [hs_kernel.py](hs_kernel.py). For clarity the local groups on the model side are denoted by a superscript \(*\). The model is the [100-point action in HSInputs](HSInputs.md).

## 1. Two extension calculations

We prove the precise restriction statements used below. In an extension of a finite group \(D\) by an abelian two-group \(A\), a splitting over a subgroup \(U\) of odd index implies a splitting over \(D\). To see this, take representatives \(r_i\) of the left cosets \(D/U\), lifts \(R_i\), and a section homomorphism \(s\) over \(U\). For each element \(x\) of the extension write
\[
          x R_i=a_i(x)R_j s(u),\qquad \bar x r_i=r_j u,
          \qquad a_i(x)\in A.
\]
In additive notation on \(A\), summing over \(i\) gives a crossed homomorphism \(a\), since the indices \(j\) are permuted:
\[
                       a(xy)=a(x)+\bar x a(y).
\]
Its restriction to \(A\) is multiplication by the odd index and hence bijective. Its zero subgroup projects isomorphically to \(D\), as asserted.

More generally, let two extensions by a group \(B\) have the same quotient \(D\) and the same action in \(\mathrm{Out}(B)\), with \(Z(B)\) a two-group. Assume that over \(U\) we have an isomorphism inducing the prescribed identifications on \(B,U\). Form the group of pairs over the same quotient element with identical conjugation on \(B\). It maps onto each extension by equality of outer actions. The diagonal copy of \(B\) is normal, and division by this diagonal gives an extension of \(D\) by \(Z(B)\), by comparing the two factors of a kernel pair. The graph of the given isomorphism supplies a splitting over \(U\). The preceding paragraph gives a global splitting. Its inverse image in the pair group projects isomorphically to each original extension: it contains the diagonal, maps onto \(D\), and has the right order. Thus we obtain an isomorphism inducing the prescribed identifications on \(B,D\).

The last isomorphism need not restrict to the original one over \(U\). Its discrepancy there is an automorphism identical on \(B\) and on the quotient \(U\). Applied to an element \(g\) it gives \(g a_g\) with \(a_g\in Z(B)\), since the two actions on \(B\) are equal. This element depends only on the image of \(g\) modulo \(B\). Thus we need only test displacements on quotient generators, subject to multiplication.

## 2. The marking and the comparison at \(K\)

The function **marks** of hs_twists chooses the nine model generators \((z,v,u_0,u_1,u_2,t,s,p,b)\). Its choice of \(s\) is in the derived group of the field centralizer, and its \(b\) has the properties of HF (1). The procedure returns a list when the tests in that file first succeed. **hmark** then tests distinctness of all 512 products, all products by the nine generators against the surviving table of HF, equality of the marked subsets \(Y,W,R,Q_1,S\) and agreement of involution labels. Thus the comparison uses an isomorphism of marked groups. The same routine verifies faithfulness of \(K^*/Y^*\) on \(Y^*/Z(Y^*)\) and membership of its image in HK's two-element list of subgroups of \(\mathrm{Sp}_4(2)\). These checks on \(K^*\) use only the conjugates of a basis of \(Y^*/Z(Y^*)\) by the known generators of \(K^*\).

The two admissible images on \(V=Y/Z(Y)\) can be exchanged by the following change of the marked table. The nine images in bit order are
\[
                 1,\ 2,\ 5,\ 8,\ 16,\ 32,\ 66,\ p u_0,\ b v .
\]
Here the first seven entries are integers in the table of HF, in particular 1 means \(z\). **matching** checks all multiplication entries, the labels, preservation of \(Y\) and the interchange of the two subgroups of permutations of the 16 vectors. This change preserves also \(R,A,W,Q_1,F=\langle u_0,u_1,p\rangle\), by inspection. Use it on the arbitrary side if needed. From this point the images in \(\mathrm{Sp}(V)\) coincide, with identical restriction on the marked Sylow subgroup. The actions on \(C=Z(Y)\) coincide as well since both give the sign of \(S_5\). This follows in the model from the order-120 test and the action in \(P\), since the odd-generated subgroup is \(A_5\). Hence the actions in \(\mathrm{Out}(Y)\) coincide by the kernel calculation of HK §1.

Apply §1 to \(B=Y,\ D=S_5,\ U=P/Y\) with the marked isomorphism over \(U\). The discrepancy of its global extension on \(P\) fixes \(Y\) pointwise and the quotient \(U\). Here \(U\) is dihedral of order eight with generators \(bY,sY\), both acting by inversion on \(C=\langle c\rangle\). Write the discrepancies on \(b,s\) as \(c^i,c^j\) on the right. Then \(i\equiv j\bmod2\) since \(bs\) centralizes \(C\) and \((bs)^2\in Y\). Equal displacements extend globally: multiply every element above an odd permutation on the right by the same power of \(c\), leaving the even subgroup unchanged. This is multiplicative by the sign action. We may therefore reduce to the identity or \(b\mapsto bz,\ s\mapsto s\). The latter is \(\alpha\) composed with conjugation by \(v\), as checked on \(Y,b,s\) in **matching**. Remove that inner automorphism in \(K^*\). We obtain
\[
                  K\simeq K^*,\quad\text{restriction on }P
                         \text{ equal to }1\text{ or }\alpha .       \tag{1}
\]
This preserves the two labels everywhere on \(K\), since the markings, the interchange and \(\alpha\) do so on \(P\), and every involution in \(K\) is conjugate into it.

## 3. The comparison at \(N\)

In \(P\) put
\[
 F=C_{Q_1}(A)=\langle u_0,u_1,p\rangle\simeq C_4^3,\quad
 V_0=F^2=\Omega_1(F)=\langle z,v,m\rangle,\quad m=p^2=u_0u_1u_2.
\]
The table verifies these assertions. The subgroup \(F\) is normal in \(N\), as \(Q_1=C_N(W)\), and \(A\) is characteristic in \(R\) by HF §2. The script also checks \(F^*\triangleleft N^*\). Both groups act on \(V_0\) preserving \(W\). In each the marked subgroup \(P/F\) acts faithfully with order eight. The full action has order divisible by three by transitivity on \(W^\#\), hence order 24, the order of the plane stabilizer. We thereby identify both quotients by \(F\) with the same group of order 24 and with the same maps on \(P\).

Consider the two actions on \(F\) lifting this action. Use left conjugation for the action matrices. Via squaring, \(F/2F\) identifies with \(V_0\). The kernel on \(V_0\) in \(\mathrm{Aut}(F)\) consists of \(1+2A\) for all binary matrices \(A\) of size three, with addition as the law in this kernel. The two actions agree over \(P/F\). They are conjugate by a member of this kernel centralizing \(P/F\), as can be seen without any presentation. The set of candidates \(\lambda\) in the kernel has an affine action of the full quotient by
\[
                  \lambda\longmapsto
                  \rho_*(g)\lambda\rho(g)^{-1},
\]
where \(\rho_*,\rho\) are the two lifts. Indeed the linear part on matrices is conjugation by the common binary action. The identity is fixed by \(P/F\). Summing its odd orbit in the matrix coordinates gives a fixed point, hence the conjugating map.

In **matching** the \(8^3\) endomorphisms of \(V_0\) are tested for commutation with \(b,s\). These generate \(P/F\). The four commuting matrices are \(0,1,T,1+T\), where \(T\) kills \(W\) and takes \(m\) to \(z\) in additive notation. Since \(1+2\cdot1\) is scalar it commutes with both lifts. Thus the conjugating map on \(F\) can be taken to be identity or the restriction of \(\alpha\), which sends \(p\) to \(pz\). Both extend to \(P\) without changing its image in \(N/F\). Choose this preliminary comparison of \(P\) with \(P^*\).

Now use §1 with \(B=F\) and odd index three. The resulting isomorphism \(N\to N^*\) differs on \(P\) from the preliminary one by an automorphism identical on \(F\) and \(P/F\). Write its generator images as \(B'=b a,\ S'=s d\), where \(a,d\in F\). They satisfy
\[
                    (B')^4=z,\qquad (S')^2=(B'S')^2=1.
\]
Among the \(64^2\) choices, 128 satisfy these equalities. Reduce each pair by conjugation by \(k\in F\), taking the least pair \((k^b a k^{-1}, k^s d k^{-1})\) of table indices. This leaves the four possibilities \((a,d)\) with \(a,d\in\{1,u_0\}\), here writing 1 for the group identity. Merely using necessary equations suffices.

If \(d=u_0\), the map takes \(s\) to \(s u_0\) and \(t=b^2u_0^{-1}\) to \(t\) or \(tz\). This is impossible: \(s,t\) are in different \(G\)-classes, while \(s u_0,t,tz\) are conjugate already in \(N^*\). To check the last point independently of the arbitrary-side isomorphism, one may take the orbit of \(t\) under the generators of \(N^*\). It contains the two indicated elements. Equivalently \(u_0s\) and \(t\) have the labelled type in \(R^*\), and its 24 labelled elements form one orbit by the marked action of \(P^*\) and an element permuting the three nonidentity classes of \(R^*/A^*\). The preliminary comparison \(1\) or \(\alpha\) fixes both \(s,t\). Thus after correction by an inner automorphism of \(N^*\), the only possible discrepancies are \(1,\beta\). This yields
\[
             N\simeq N^*,\qquad \text{restriction on }P
                         \text{ equal to }\alpha^i\beta^j .          \tag{2}
\]
The maps \(\alpha,\beta\) commute, as is immediate on the nine generators. Since \(\alpha^2=1\), the inclusion in the two model coordinate systems, by (1) and (2), has the form asserted in HM. In particular the interchange choice made in §2 creates no extra cases at \(N\).

The tests require at most the indicated order-512 tables, the permutations of the 16 masks, and the explicit local subgroups on 100 model letters. All lifts in §1 use coset representatives chosen from the respective tables and sums of their finite lists. The matrix comparison used only eight binary vectors, and no unrestricted isomorphism or extension classification is imported. With HK the assumptions of [HSGlue](../transfer/HSGlue.md) now hold.
