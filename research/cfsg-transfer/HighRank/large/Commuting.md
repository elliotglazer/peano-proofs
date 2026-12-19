# Class involutions in the extraspecial core cannot all commute

**Theorem.** Let \(G\) be a finite group, \(x\) an involution, \(M_x=C_G(x)\) maximal among normalizers of nontrivial 2-subgroups, and \(Q_x=O_2(M_x)\) extraspecial of order \(2^{1+2w}\), \(w\ge5\), with \(C_{M_x}(Q_x)\le Q_x\). Put \(\mathcal X=x^G\). If \(\mathcal X\cap Q_x\ne\{x\}\), then it contains two noncommuting members.

In the nonclosed case of B8 the hypotheses hold for the witnessing centralizer by [Width §1](../../B8/Width.md). It follows in particular that the class vectors cannot all be in a totally singular space, regardless of its dimension or invariance. No prime-rank bound, simplicity, or action of a known simple section is used in the theorem.

## 1. Intersections

Use the transported notation at every member of \(\mathcal X\). The central involution of \(Q_x\) is \(x\), since \(\langle x\rangle\) is normal in \(M_x\). The quotient \(V=Q_x/\langle x\rangle\) has norm given by squares and nonsingular polar form given by commutators. Write \(\Gamma=M_x/Q_x\), \(\pi:M_x\to\Gamma\). Then \(\Gamma\le O(V)\) faithfully by the inner-action argument of [Width §1](../../B8/Width.md), and \(O_2(\Gamma)=1\). We use \(a^g=g^{-1}ag\) and \([a,g]=a^{-1}a^g\). Matrix actions on vectors are written on the left, so an element \(g\) induces \(a\mapsto gag^{-1}\).

Take \(y\in Q_x\cap\mathcal X-\{x\}\), with image \(v\in V\). By [Mutual, §§1–2](../../B8/Mutual.md), \(x\in Q_y\). Write
\[
 \begin{gathered}
    L=\langle x,y\rangle,\qquad K=Q_x\cap Q_y,\qquad k=\log_2|K|,\qquad X=K/\langle x\rangle,\\
    A=C_{Q_x}(y),\qquad B=C_{Q_y}(x),\qquad D_v=\pi(B).
 \end{gathered}
\]
Both \(A\) and \(B\) are normal in \(C_G(x,y)\). Thus \([A,B]\le K\). Squares and commutators in \(K\) lie in both central involution groups, so \(K\) is elementary, \(X\) totally singular and \(k\le w+1\). We use the following precise facts.

* \(A/\langle x\rangle=v^\perp\) and \(Z(A)=L=Z(B)\).
* \(X,D_v\) are invariant under \(\Gamma_v\), with \(D_v\) an elementary group of rank \(2w-k\). Its action on \(X\) consists of all additions of multiples of \(v\) by functionals on \(X/\langle v\rangle\).
* The two lifts \(y,xy\) of \(v\) are interchanged by \(Q_x\). The definitions of \(X,D_v\) are independent of this choice.

Indeed \(Q_x\) normalizes \(K\), as \(K\) contains its center. Adjusting the lift of \(v\) by \(Q_x\) does not change \(\pi(B)\), and gives \(C_G(x,y)\) mapping onto \(\Gamma_v\). The order of \(B\) is \(2^{2w}\), its kernel in the projection is \(K\), and its commutators on \(K\) give every functional on \(K/L\) by nonsingularity modulo the radical of the perpendicular at \(y\). These facts also hold with \(x,y\) interchanged.

## 2. Assuming commutativity produces transvections

Suppose all members of \(\mathcal X\cap Q_x\) commute, and write
\[
        U_x=\langle\mathcal X\cap Q_x\rangle,\qquad
        T=U_x/\langle x\rangle,\qquad t=\dim T .
\]
Then \(U_x\) is elementary and normal in \(M_x\), and \(T\) is a nonzero \(\Gamma\)-invariant totally singular space, \(t\le w\). Likewise \(U_y\) is elementary. We have \(U_x\le A\) and \(U_y\le B\).

There is a common intersection
\[
                P=U_x\cap K=U_y\cap K=U_x\cap U_y .
\]
In fact \(Q_x\) and \(Q_y\) normalize \(K\) and \(L\) and centralize \(K/L\). They induce on \(L^\#\) the two transpositions fixing \(x\) and \(y\), respectively. A product interchanging \(x,y\) therefore takes \(U_x\cap K\) to \(U_y\cap K\) while fixing each subgroup between \(L\) and \(K\). Set \(P_v=P/\langle x\rangle=T\cap X\). It is proper in \(T\). Otherwise \(U_x=U_y\), and \(N_G(U_x)\) contains \(M_x\) and \(Q_y\). Maximality forces this normalizer to equal \(M_x\), whereas \(Q_y\) moves \(x\).

We claim
\[
                       [U_x,U_y]\le L.                                  \tag{1}
\]
For \(a\in U_x\), \(b\in U_y\), \(c\in B\) we have \([c,a],[b,a]\in U_x\cap K=P\) by normality of \(U_x\) in \(M_x\). Conjugation by \(a\) preserves \([b,c]\in\langle y\rangle\). Expanding \([b^a,c^a]=[b,c]\) in the class-two group \(B\) now gives \([[b,a],c]=1\), since \(b,[b,a],[c,a]\) belong to the abelian group \(U_y\). Therefore \([b,a]\in Z(B)=L\), proving (1).

Put \(R_v=\pi(U_y)\). This group acts trivially on \(T^\perp/T\). Indeed the inverse image of \(T^\perp\) lies in \(A\), and \([A,U_y]\le K\cap U_y=P\). The kernel in \(\Gamma\) of the simultaneous actions on \(T\) and \(T^\perp/T\) is trivial. It acts trivially on \(V/T^\perp\) as well by duality, hence is a normal 2-group by the flag, and \(O_2(\Gamma)=1\). Consequently \(R_v\) acts faithfully on \(T\). By (1) its elements act by adding multiples of \(v\), and they fix \(P_v\) pointwise. Since \(|U_y|=|U_x|\) and the kernel on passing to \(R_v\) is \(P\), the orders give
\[
                R_v|_T=\{I+v f:f\in T^*,\ f(P_v)=0\}.                   \tag{2}
\]
The subgroups and spaces attached to \(v\) are equivariant under \(\Gamma\), since a change from \(y\) to \(xy\) is effected inside \(Q_x\).

## 3. Every nonzero vector occurs, and the larger group acts faithfully

Call a nonzero vector of \(T\) a class vector if one of its lifts belongs to \(\mathcal X\), equivalently both do. For distinct class vectors \(u,v\), their sum is a class vector. If \(u\notin P_v\), apply (2) to \(u\). If \(u\in P_v\), a lift of \(u\) is a noncentral class involution in \(Q_y\). Its product with \(y\) is conjugate to it in \(Q_y\), proving the claim. Thus the class vectors together with zero are a subspace, necessarily \(T\).

We now have \(P_v\) for every \(v\ne0\), and
\[
              v\in P_v,\qquad u\in P_v\ \Longleftrightarrow\ v\in P_u
                                               \quad(u,v\ne0).            \tag{3}
\]
For distinct vectors the second assertion is mutual membership of the two chosen class lifts. If \(u\notin P_v\), the transvections in \(R_v\) and \(R_u\) take \(u\) first to \(u+v\) and then to \(v\). For any two vectors there is a vector outside the union of their two proper subspaces, since two proper subspaces cannot cover a vector space. Thus \(\Delta=\langle R_v:v\ne0\rangle\) is transitive on \(T^\#\).

The entire \(D_v\) acts faithfully on \(T\). To see this let \(C\) be the kernel in \(\Gamma\) on \(T\). By the flag argument of §2, \(\Delta\) centralizes \(C\), since their commutator acts trivially on both \(T\) and \(T^\perp/T\). Transitivity and equivariance give
\[
                         D_v\cap C=D_u\cap C\qquad(u,v\ne0).
\]
Their common subgroup is normal in \(\Gamma\) and a 2-group, so is trivial. This step does not assume \(T=T^\perp\).

## 4. Lines or hyperplanes

Let \(p\) be the common dimension of the \(P_v\). For \(u\notin P_v\), every functional \(f\) vanishing on \(P_v+\langle u\rangle\) gives a transvection or the identity in (2) fixing \(u\). Its action preserves \(P_u\) by equivariance. As \(v\notin P_u\), this requires \(f(P_u)=0\). Consequently
\[
                 P_u\le P_v+\langle u\rangle,\qquad
                 \dim(P_u\cap P_v)=p-1 .                                \tag{4}
\]
If \(p<t-1\), take any \(z\) outside \(P_u+P_v\). Applying (4) twice gives
\[
    P_z\le(P_u+\langle z\rangle)\cap(P_v+\langle z\rangle)
          =(P_u\cap P_v)+\langle z\rangle.
\]
Equality follows by dimension. If \(P_u\cap P_v\) contained a nonzero \(h\), every such \(z\) would lie in \(P_h\) by (3). The complement of a proper subspace spans \(T\), a contradiction. Thus \(p=1\) or \(p=t-1\).

For \(p=t-1\) let \(\beta(v,-)\) be the unique nonzero functional with kernel \(P_v\), and put \(\beta(0,-)=0\). Equation (3) gives symmetry, hence bilinearity. It also gives alternation, and the definition gives nonsingularity. Equivariance of the family implies that \(\Gamma\) preserves \(\beta\).

In either case \(|D_v|\le2^{t-1}\). For lines, \([U_x,B]\le P\) implies that the action of \(D_v\) on \(T\) is by additions of multiples of \(v\), which is sufficient by faithfulness. For hyperplanes, each \(g\in D_v\) fixes \(v\) and acts on \(P_v\) by \(a\mapsto a+f(a)v\), by the action on \(X\). Choose \(e\) with \(\beta(v,e)=1\) and write \(ge=e+h\), \(h\in P_v\). Preservation of \(\beta(e,a)\) for \(a\in P_v\) forces \(f(a)=\beta(h,a)\). Thus \(ge\) determines the whole transformation, giving the bound.

We obtain
\[
                     w-1\ \le\ 2w-k\ \le\ t-1\ \le\ w-1 .
\]
Hence \(t=w,\ k=w+1\), and both \(X\) and \(T\) are maximal totally singular spaces of dimension \(w\). The action of \(\Gamma\) on \(T\) is faithful by the flag argument, and the action of \(D_v\) on \(X\) is faithful by §1 since \(k-2=w-1\).

## 5. Excluding the two actions

**Lines.** When \(P_v=\langle v\rangle\), (2) contains every transvection of \(T\) centered at \(v\). Varying \(v\), these generate \(\mathrm{GL}(T)\) by row additions. For fixed \(v\), both induced actions of \(D_v\) on \(T\) and \(X\) consist of all transvections with center \(v\) and the identity. Thus the action on each space identifies \(D_v\), equivariantly under \(\Gamma_v\), with the dual of that space modulo \(\langle v\rangle\). More explicitly the two modules obtained are
\[
               (T/\langle v\rangle)^*,\qquad
               (X/\langle v\rangle)^*\simeq T/\langle v\rangle .
\]
The last isomorphism uses the pairing of \(T,X\) whose two radicals are their intersection \(\langle v\rangle\). Conjugation on a group of additions \(I+vf\) acts on the functional by the dual action since \(v\) is fixed. The group \(\Gamma_v\) induces the full linear group on \(T/\langle v\rangle\). In dimension \(w-1\ge4\) the dual cannot be isomorphic to the natural space. The stabilizer of a nonzero functional fixes no nonzero vector, as seen by using the full linear group on its kernel and all additions from the quotient into that kernel. This is a contradiction.

**Hyperplanes.** The space \(T\) is symplectic for \(\beta\). Its dimension \(w\) is even and at least six. By (2) it admits, from \(\Gamma\), every \(\beta\)-transvection \(T_v\). Apply [the seven-transvection lemma](Seven.md) to \(W=T,\ \Theta=\Gamma\). Take \(b\in U_y\) inducing \(T_v\), the nonidentity element of \(R_v\). It acts trivially on \(v^\perp/\langle v\rangle\) for the ambient quadratic space, hence
\[
                               [A,b]\le L .                              \tag{5}
\]
For \(a\in A,\ c\in B\) conjugate \([b,c]\) by \(a\), which centralizes \(y\). Now \([b,a]\in L=Z(B)\), and expansion in \(B\) gives \([b,[c,a]]=1\). It follows that
\[
                          [A,B]\le C_K(b)=P .
\]
Here \(P\le C_K(b)\) by abelianness of \(U_y\). The action on \(X\) of the nonidentity \(\pi(b)\in D_v\) is faithful and has a fixed hyperplane, which is \(P_v\). On \(K\) the commutator with \(b\) takes values in \(\langle y\rangle\), so fixing modulo \(\langle x\rangle\) is equivalent to centralizing. This gives the asserted equality.

In particular every \(g\in D_v\) acts trivially on the image of \(v^\perp\) in \(V/T\). Identifying the latter quotient with \(T^*\), this image is the annihilator of \(v\). Thus on \(T\) every such \(g\) has the form \(I+vf\). Preservation of \(\beta\) requires
\[
                 f(a)\beta(v,b')=f(b')\beta(v,a)\qquad(a,b'\in T),
\]
so at most two such transformations exist. This contradicts \(|D_v|=2^{w-1}\) and faithfulness. Both alternatives are excluded, proving the theorem.

## 6. Consequences and source comparison

The proof gives a pair of class vectors with nonzero polar pairing. It rules out any invariant totally singular \(w\)-space in the nonclosed case, using only the first two sections of [Linear](../../B8/Linear.md) for the possibility of a class vector outside that space. In fact for such an outside vector those sections construct an elementary subgroup \(A_0\) whose normalizer contains \(M_x\) and \(Q_a\) for each \(a\in A_0^\#\). For \(a\ne x\) in that family \(x\) is noncentral in \(Q_a\), so the normalizer strictly contains \(M_x\), contrary to maximality. The later linear recognition and 3-rank comparison there are unnecessary under the actual maximality hypothesis.

I checked the maximality condition in the pinned [local vocabulary, lines 20–24 and 32–34](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Open/LocalVocabulary.lean#L20-L34) and [witness definition](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Assembly/GL83LocalCore.lean#L48-L55). The 2-local used in §2 is exactly the normalizer of a nontrivial 2-group. The source [case II dichotomy](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LargeExtraspecial/DWCaseIIBMain.lean#L22-L53), [incidence calculation](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LargeExtraspecial/DWCaseIIBDich.lean#L48-L131) and [size comparison](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LargeExtraspecial/DWCaseIIBBound.lean#L58-L162) address the case of a given invariant maximal elementary subgroup. Sections 2–4 here instead start with the possibly smaller subgroup generated by all the class members, and give an independent proof of the incidence and size assertions in this setting. The new input in §5 is [Seven](Seven.md), which uses no prior splitting of the action. The pinned [overall step](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LargeExtraspecial/S14Main.lean#L676-L703) also requires elimination of other reducible possibilities and handles a separate case before its irreducible step. This theorem alone is not that classification.

The local proof inputs read were [Width](../../B8/Width.md) at SHA-256 **46D9F793113B899E4C72869A5F1097610DE848936B49D8706E80FBA810ED419A**, [Mutual](../../B8/Mutual.md) at **03DFBF59E4E2C004A06DEDCABDFE43F4D724EBFC7ACB5B812908F3B3BF39B385** and [Linear](../../B8/Linear.md) at **966A0AC7A47DD97EDC37335B9D8701E317F4CFD1497FAA86A8B11ADFE06CF56F**. All groups, vector spaces, functionals and flags in the new argument are subobjects or finite lists of the given group and its sections. The incidence argument at \(t=2\) permits both a line and a hyperplane, and the size bound rules out this overlap before §5. The symplectic test uses dimension six at its smallest. The line test would fail in natural dimension two, which cannot occur here.
