# Exclusion of the all-linear action

**Theorem.** In the setting of [Shears](Shears.md), there is a shared involution whose points span its whole difference space. In particular the linear row of [Shared](Shared.md) cannot be the only action of shared involutions.

Suppose otherwise. Use [Lift](Lift.md) and [Lagrangian](Lagrangian.md), and call \(x,\sigma\) a pair in this note when they are commuting nonincident class involutions and \(E=Q_x\cap Q_\sigma\) contains at least two distinct class members. Nonincidence means \(\sigma\notin Q_x\), equivalently \(x\notin Q_\sigma\). Pairs exist by Lift. We will use several different pairs. Write \(a=\dim E\) for the pair currently under consideration. Then \(a\ge2\) and \(2a\le w\) by Lagrangian. In \(V_x\) use
\[
 t=\pi_x(\sigma),\quad W=(t-1)V_x,\quad F=W^\perp,\quad
 P=\bar E=P^{\perp_\beta}\ \text{in }W,\qquad \dim W=2a .
\]
Use primes for the corresponding quantities in \(V_\sigma\), with \(t'=\pi_\sigma(x)\). A point of \(P\) has a unique lift in \(E\), since \(x\notin Q_\sigma\).

## 1. A parity and a dimension identity

For any two incident distinct class vectors \(v,u\) in a single module put \(S=X_v\cap X_u\). Then
\[
                 k=w-\dim S=\dim(D_v\cap D_u)
                       \ \text{is even}.                              \tag{1}
\]
The second equality is Lift (1). To prove the assertion, each of \(D_v,D_u\) preserves \(S\) since its additions on \(S\) have center in \(S\). These groups generate a group inducing the full linear group on \(\langle v,u\rangle\). Consequently the three spaces \(X_v,X_u,X_{v+u}\) have pairwise intersection \(S\). Modulo \(S\) in \(S^\perp/S\) the images are three pairwise complementary maximal singular spaces. The third is a graph from the first to the second, which the polar pairing identifies with the dual of the first. The corresponding bilinear form is alternating by singularity and nonsingular by complementarity. Hence \(k\) is even. This parity argument allows \(k=0\).

For a pair \(x,\sigma\) take \(y,z\in E^\#\) distinct, with images \(v,u\) in \(P\) and \(v',u'\) in \(P'\). These points are incident in each module by Lagrangian (3). Let \(k,k'\) be the two codimensions in (1). Both are positive because \(t,t'\) belong to the corresponding intersections. We have
\[
                              k+k'=w+1-a .                               \tag{2}
\]
Indeed the elements of \(D_v\cap D_u\) fix \(P\) pointwise, since \(P\le X_v\cap X_u\) and the two addition centers differ. Thus this intersection equals \(K_v\cap K_u\) for the point kernels from Lagrangian (2). The lifts \(C_{Q_y\cap Q_\sigma}(x), C_{Q_z\cap Q_\sigma}(x)\) both contain the whole kernel \(E\) in \(C_{Q_\sigma}(x)\). Their intersection is \(Q_y\cap Q_z\cap Q_\sigma\), since commutation of its members with \(x\) holds up to both \(y\) and \(z\), hence exactly. This has dimension \(1+\dim(X'_{v'}\cap X'_{u'})=1+w-k'\) by the definition of the two spaces in \(V_\sigma\). Subtracting \(a\) proves (2).

## 2. If the product belongs to the class

For any pair \(x,\sigma\),
\[
                         x\sigma\in\mathcal X
                   \quad\Longrightarrow\quad a=3,\ w=6 .               \tag{3}
\]
Indeed let \(\rho=x\sigma\in\mathcal X\). These three involutions are pairwise nonincident. For every \(y\in E^\#\), \(x,\sigma\in Q_y\), hence \(\rho\in Q_y\) and \(y\in Q_\rho\). Therefore all three pairs meet the hypotheses. The three pairwise core intersections are equal to \(E\), by applying the same reasoning to every nonidentity member of each intersection, using the class assertion of Lagrangian.

In \(\Gamma_x\), the point kernels \(K_v,K_u\) of §1 commute elementwise. Indeed use a lift in \(Q_\sigma\) centralizing \(x\) for one element, and a lift in \(Q_\rho\) centralizing \(x\) for the other, possible by Lagrangian (2) since the projected planes \(P\) agree. Each lift centralizes all three involutions, so their commutator belongs to \(Q_\sigma\cap Q_\rho=E\le Q_x\). In particular, now taking both lifts in \(Q_\sigma\), the groups \(C_{Q_y\cap Q_\sigma}(x)\) and \(C_{Q_z\cap Q_\sigma}(x)\) commute. Their commutators are in \(\langle\sigma\rangle\) and vanish in the projection to \(\Gamma_x\).

Each group has rank \(w\) by Lagrangian (2) including its kernel \(E\). Their product is elementary abelian in \(Q_\sigma\), of rank at most \(w+1\) by the singular-space bound. Their intersection has rank \(1+w-k'\) as computed in §1, so \(2w-(1+w-k')\le w+1\), giving \(k'\le2\). Thus \(k'=2\), and by symmetry \(k=2\). Now (2) gives \(w=a+3\); since \(w\ge6\) and \(2a\le w\), this proves (3).

It follows for every pair that
\[
              C_{Q_x}(\sigma)\text{ is the whole preimage of }F
                       \text{ in }Q_x .                                 \tag{4}
\]
Otherwise some member of \(Q_x\) would conjugate \(\sigma\) to \(x\sigma\). By (3) this forces \(2a=w\), so \(F=W\). But all lifts of \(W\) commute with \(\sigma\), as shown in Lagrangian §3.

## 3. Two facts about alternating three-forms

Let \(D\) be a binary space with a radical-free alternating trilinear form \(\tau\). Suppose \(A\le D\) has codimension at most two, \(\dim A\ge4\), and each contraction \(i_a\tau\), \(a\in A^\#\), has rank two. Then \(\dim D\) is odd.

Indeed the injective image of \(A\) in the alternating two-forms is a space in which every nonzero element is decomposable, being of rank two. The two-dimensional supports in \(D^*\) of any two of these forms intersect, since a disjoint pair of supports would give rank four for the sum. Thus either they all contain a common line or they are all contained in one three-space. To see this take two distinct supports with intersection a line. Any third missing that line lies in their three-dimensional sum by its two intersections. Any plane containing the line and leaving the three-space would miss this third plane. The three-space case is impossible since its exterior square has dimension three. Hence there is a common factor \(\ell\ne0\).

For \(a\in A^\#\), \(i_a\tau=\ell\wedge m_a\) with independent factors, and \(a\) annihilates both by alternation. Hence \(A\le\ker\ell\). The restriction of \(\tau\) to \(\ker\ell\) vanishes, since it vanishes there on triples with one member in \(A\), and the quotient by \(A\) has dimension at most one. Thus \(\tau=\ell\wedge\omega\) where the restriction of \(\omega\) to \(\ker\ell\) is nonsingular by radical-freeness. This proves the assertion on dimension.

We also need that if \(\dim D=5\), the vectors with contraction of rank four are exactly the exterior of a hyperplane. Take a volume form on \(D\). Contraction into it identifies bivectors in \(\bigwedge^2 D\) with three-forms, by the complementary basis entries. The bivector for \(\tau\) has rank four as an alternating bilinear form on \(D^*\), since the zero bivector or a single decomposable term would give a radical for \(\tau\). Thus, in a suitable basis, it is \(e_1\wedge e_2+e_3\wedge e_4\). The corresponding three-form is \(e_5^*\wedge(e_1^*\wedge e_2^*+e_3^*\wedge e_4^*)\), proving the claim by contraction.

## 4. A two-dimensional intersection is impossible

Suppose \(a=2\). By (1)–(2), \(w\) is odd, hence at least seven. Take \(y,z\) as in §1 but work now in \(V_y\). Denote by \(p,q,r\) the vectors of \(x,\sigma,z\) respectively. Then \(p,q\) are perpendicular nonincident class points, both incident with \(r\). The three vectors are distinct and nonzero since \(E\) injects into \(V_x,V_\sigma\) and \(x,\sigma\) are nonincident.

Let \(A=(D_p)_q\) in this module. We have
\[
                              \dim A\ge w-3 .                            \tag{5}
\]
Indeed \(C_{Q_x}(\sigma)\) projects onto \(F\) at \(x\) by (4), and has order \(2^{2w-3}\) since \(\dim W=4\). It centralizes \(y\) since \(\bar y\in W\). Its image at \(y\) fixes \(q\) and lies in \(D_p\); the kernel \(C_{Q_x\cap Q_y}(\sigma)\) has order \(2^w\) by the reversed Lagrangian (2). This proves (5).

Put \(S_0=X_p\cap X_q\) in \(V_y\). Its members are fixed by \(A\), since the differences there belong to \(X_q\) and to \(\langle p\rangle\), which meet trivially. The fixed space of \(A\) on \(X_p\) has dimension at most three by (5) and the faithful addition action. It also contains \(p\notin S_0\), so \(\dim S_0\le2\).

In fact \(\dim S_0=1\). We recall the parity rule for maximal singular subspaces of a binary \(2w\)-space. The sum of the three pairwise intersection codimensions is even. For the proof, reduce by the intersection \(J\) of the first two spaces \(B,C\), replacing the third \(D\) by \(((D\cap J^\perp)+J)/J\) in \(J^\perp/J\). Its dimension there is \(w-\dim J\) by pairing on \(J\); its intersections with \(B/J,C/J\) have dimensions \(\dim(D\cap B)-\dim(D\cap J)\) and \(\dim(D\cap C)-\dim(D\cap J)\). Thus the parity assertion reduces to complementary first and second spaces. Identify them as dual spaces and project the third onto the first. Its intersection with the second is the annihilator of this projection, so the second coordinates give a bilinear form on the projection, alternating by singularity. Its radical is the intersection of the third space with the first. The even rank of this form gives the rule. Apply it to \(X_p,X_q,X_r\), using (1) on the two incident pairs. As \(w\) is odd, \(\dim S_0\) is odd, as claimed.

For each nonidentity \(g\in A\), its difference has rank one on \(X_p\), and has image in \(S_0\) on \(X_q\cap p^\perp\) by the point-group difference property. These two domains together span a space of codimension two in \(V_y\), since \(\dim(X_q\cap p^\perp)=w-1\) and their intersection is \(S_0\). Therefore the full difference rank is at most four. It is at least four by Shears and Tensor (3). Hence all nonzero contractions by \(A\) have rank two. By (5), \(A\) has dimension at least four and codimension at most two in \(D_p\). The first result of §3 gives \(\dim D_p\) odd. But \(\dim D_p=w-1\) is even, a contradiction.

## 5. A hyperplane in the intersection

Now \(a\ge3\). Take \(q\in Q_\sigma\) inducing a nonzero functional \(\lambda:E\to\mathbf F_2\) by conjugation, so \(e^q=e\sigma^{\lambda(e)}\). This is possible since \(E\) injects into \(V_\sigma\). Put \(H=\ker\lambda\), \(x_1=x^q\) and \(c=xx_1\in Q_\sigma\). Its vector in \(V_\sigma\) is \((t'-1)\bar q'\), where \(\bar q'\) denotes the vector of \(q\) there. This vector is in \(W'\), pairing with \(\bar e'\in P'\) under \(\beta'\) to give \(\lambda(e)\). Hence \(c\notin E\) by isotropy of \(P'\), and \(c\) is an involution since \(W'\) is totally singular. Consequently \(x_1\) commutes with \(x\), and \(x_1\notin Q_x\). We have
\[
                 E\cap Q_{x_1}=H,\qquad x,x_1\text{ form a pair}.
\]
Indeed conjugating back by \(q\) multiplies an element of \(E\) by at most \(\sigma\), which does not lie in \(Q_x\). The dimension of \(H\) is at least two.

In \(\Gamma_x\) put \(s=\pi_x(x_1)=\pi_x(c)\), and let \(P_s\) be the point span given by Lagrangian at the pair \(x,x_1\). Write \(b=\dim P_s\), so \(\operatorname{rank}(s-1)=2b\). We claim
\[
                              b=a,\qquad (s-1)P^\perp=P,                \tag{6}
\]
where \(P^\perp\) uses the original pairing of \(V_x\).

First \(s\) fixes \(P\) pointwise since \(c\) centralizes \(E\) inside \(Q_\sigma\), by the total singularity of \(W'\). It also centralizes every \(K_v\) from Lagrangian (2) at \(t\), since these lift to members of \(Q_\sigma\) with vectors in \(F'\), perpendicular to the vector of \(c\). Hence
\[
                             (s-1)X_v\le P\quad(v\in P^\#).
\]
Indeed \(s\) preserves \(X_v\) and fixes \(v\), and commutation with \(K_v\) says all the functionals annihilating \(P\) on \(X_v\) are unchanged. Also \((s-1)F\le P\), since lifts of \(F\) in \(Q_x\) centralize \(\sigma\) by (4) and their commutators with \(c\) lie in \(E\). We have
\[
                         P^\perp=F+\sum_{v\in P^\#}X_v .                 \tag{7}
\]
Indeed \(t-1\) has kernel \(F\) and maps \(P^\perp\) onto \(P^{\perp_\beta}=P\); each \(X_v\le P^\perp\) has image \(\langle v\rangle\). Thus \((s-1)P^\perp\le P\), which gives \(2b\le2a\).

If \(b<a\), then \(b=a-1\) and \(P_s=\bar H\), since \(H\le Q_x\cap Q_{x_1}\). For every \(v\in P_s^\#\), \(t\in D_v\) and fixes \(P_s\) pointwise. By Lagrangian (2) at the pair \(x,x_1\), \(t\) has a lift in \(C_{Q_{x_1}}(x)\). By (4) for that pair, this gives \((t-1)\ker(s-1)\le P_s\) by taking commutators. Also \((t-1)X_v\le P_s\) for each such \(v\). Using (7) for that pair gives \(2a\le2b\), impossible. Therefore \(a=b\). Equality in the rank estimate implies the image of \(P^\perp\) has dimension \(a\), proving (6).

## 6. A product and three full-rank elements

Choose \(p\in E-H\). By (6) some lift in \(Q_x\) conjugates \(x_1\) to \(x_1p_0\) for \(p_0=p\) or \(px\), since the vector of the commutator can be prescribed to be \(\bar p\). Both possible \(p_0\) are class members since \(p\in Q_x\) is noncentral. They commute with \(x_1\) since \(x,c\) centralize \(E\). Neither is in \(Q_{x_1}\). For \(p\) this was just proved. For \(px\) conjugation back by \(q\) gives \(p\sigma x_1=p\sigma xc\), which belongs to \(Q_x\) only if \(\sigma c\in E\). But \(\sigma c\) has the same vector as \(c\) in \(V_\sigma\), exterior to \(P'\).

All of \(H\) lies in \(Q_{p_0}\). For \(p_0=p\) this is Lagrangian (3); for \(px\), each \(h\in H^\#\) has \(x,p\in Q_h\), so mutuality gives \(h\in Q_{px}\). Thus \(p_0,x_1\) are a pair whose product belongs to the class. By (3), \(w=6\), and then \(3\le a\le w/2\) forces \(a=3\).

Finally there is \(q_0\in Q_\sigma\cap Q_p\) with \(x^{q_0}=xp\), since \(t'\) acts by a nontrivial addition on \(X'_{\bar p'}\) and the commutator inside \(Q_p\) belongs to \(\langle p\rangle\). This \(q_0\) centralizes \(E\le Q_\sigma\cap Q_p\), an elementary intersection. Hence replacing \(q\) by \(q_0 q\) preserves the nonzero functional \(\lambda\) and its kernel \(H\), while producing the conjugate
\[
                         x_2=(xp)^q=x_1p\sigma .
\]
Its image in \(\Gamma_x\) is \(st\), since \(p\in Q_x\). By (6) applied to both choices of \(q\), \(s\) and \(st\) each have difference rank \(2a=6\), as does \(t\). Take any \(h\in H^\#\). All three elements belong to the same \(D_{\bar h}\), since \(h\) lies in the cores of \(x,\sigma,x_1,x_2\) and membership is mutual. By Tensor (3), the three contractions therefore have rank four. But \(\dim D_{\bar h}=5\), and by §3 its rank-four contraction parameters are the exterior of one hyperplane. The sum of two such parameters cannot be a third. This contradiction proves the theorem.

## 7. Checks and scope

The rank identity (2) compares the two different modules and does not assume an element interchanging the pair. In (3) choosing lifts inside *different* cores is necessary before switching to both lifts in the same extraspecial group. In §4 the large point stabilizer estimate uses that no central bit remains on the fixed space in (4). The rank bound tests differences on the hyperplane \(X_q\cap p^\perp\), not on all of \(X_q\). In §5 the argument reversing (7) needs \(P_s\subseteq P\), proved there under the strict dimension inequality alone. In §6 the second conjugate comes from \(q_0 q\) and does not require any independent freedom to change the central bit of a fixed commutator.

The [pinned reduction of the all-linear case](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LargeExtraspecial/S14Five.lean#L45-L66) uses [the width-six product bound](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LargeExtraspecial/S11Six.lean), [the larger-intersection branch](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LargeExtraspecial/S11Eight.lean) and [a separate smaller-intersection hypothesis](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LargeExtraspecial/S11Nine.lean). The final contradiction here uses the invariant three-form from the actual two-core action. It does not require an identification of an abstract central extension of a linear group.

The inputs are [Lift](Lift.md), SHA-256 **834FE00E82209B792C4664D2EF86C51452CE163EAABFC1D57E8B6A602CCDB6B0**, [Lagrangian](Lagrangian.md), **CB3921C322698D85572DE7E28FF09D10DE1778F0B05939E8D670DCCD3C78312B**, and [Tensor](Tensor.md), **D1235ADEF861C13082F1A0695BF2B76F9968B3E88B56B2CBBA7EFE51DFDCD272**.
