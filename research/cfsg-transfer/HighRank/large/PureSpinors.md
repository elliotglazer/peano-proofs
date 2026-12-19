# Conjugates inside the extraspecial kernel

Retain [Movement](Movement.md). Suppose
\[
                 \mathcal T\cap D_v\subset N_t
                                      \qquad(v\in I_t),                 \tag{1}
\]
where \(\mathcal T=t^\Gamma\) and subscripts specify the shared involution in the construction. The condition at one \(v\in I_t\) suffices by transitivity of \(R_t\). It then holds with every conjugate in place of \(t\). By Movement §§2–4 the sign is plus, \(m=2r\ge6\), and there is another conjugate in \(N_t\).

**Theorem.** Under (1) either \(m=6,\ k=4,\ w=10\), or \(m=8,\ k=4\) or \(8,\ w=12\) or \(16\) respectively. Thus the numerical table in Movement holds also here.

## 1. When two annihilators meet

Write \(W=W_t,\ Z=Z_t=N_t/\langle t\rangle,\ U=U_t=W^\perp/W\) and \(A_x\) for the operators of Clifford (7). Set
\[
                \Sigma_t=\{s\langle t\rangle:s\in\mathcal T\cap N_t,\ s\ne t\}
                             \ \subset Z^\# .
\]
Both lifts of each member are conjugate, since a noncentral member of the extraspecial \(N_t\) can be multiplied by \(t\) by conjugation. For \(z\in\Sigma_t\) the annihilator
\[
                     L_z=\{x\in W:A_x z=0\}
\]
is a maximal totally singular space of dimension \(r\) for the second form \(Q\), by Movement (2). This maximality is what is meant by a pure spinor here. For either lift \(s\),
\[
                   W_s\cap W_t=L_z,\qquad
                   (W_s+W_t)/W_t=\{A_x z:x\in W_t\}\le U .             \tag{2}
\]
Indeed \(s\in N_t\) fixes \(W_t\) pointwise and acts trivially on \(U\). The last equality is the definition of its displacement map \(E_s\) in Clifford §2. The image in \(W_t\) of its adjoint is \(L_z^{\perp_\beta}=L_z\), of dimension \(r\). Since the full rank is \(2r\), this is the entire intersection.

If \(z,z'\in\Sigma_t\) are distinct and \(L_z\cap L_{z'}\ne0\), then
\[
                                z+z'\in\Sigma_t .                       \tag{3}
\]
For a nonzero \(v\) in the intersection, both lifts \(s,s'\) belong to \(D_v\) by Movement (3). Applying (1) at \(s\) gives \(s'\in N_s\), which has center \(\langle s\rangle\). Thus \(ss'\) is conjugate to \(s'\). This product belongs to \(N_t\) and projects to \(z+z'\). The same reasoning at any \(v\in L_z^\#\) gives \(t\in N_s\). Notice that (3) used the actual common point. An arbitrary commuting pair in the ambient group has not been assumed to have its product in the class.

## 2. A concrete spinor calculation

For a hyperbolic basis \(e_i,f_i\) of \(W\), write \(p_i=A_{e_i}, q_i=A_{f_i}\). The relations are
\[
                 p_i^2=q_i^2=0,\quad p_i q_i+q_i p_i=1 ,
\]
with distinct pairs commuting. Let \(M=\bigcap_i\ker p_i\) on \(Z\oplus U\). For \(J\subseteq\{1,\ldots,r\}\) let \(q_J\) be the product of the \(q_i\) with \(i\in J\). Then
\[
                      Z\oplus U=\bigoplus_J q_J M .                     \tag{4}
\]
Indeed \(p_i q_i\) projects onto the summand with that coordinate absent and \(q_i p_i\) onto the one with it present. Taking the products of these commuting projections proves (4), since the products of the corresponding \(p_i\) invert the products of the \(q_i\) on their images. In these coordinates \(q_i\) adds a missing index and kills an already present one; \(p_i\) removes a present index and kills a missing one. The number of indices is the degree of that summand.

For two maximal singular spaces \(L,L'\) put \(d=r-\dim(L\cap L')\). There is a hyperbolic basis in which
\[
              L=\langle e_1,\ldots,e_r\rangle,\qquad
              L'=\langle f_1,\ldots,f_d,e_{d+1},\ldots,e_r\rangle .
\]
Choose dual bases modulo the intersection, since the induced pairing of the two quotients is nonsingular. Complete the common singular space in the perpendicular complement by a hyperbolic splitting. Interchanging the first \(d\) pairs realizes this change of maximal space with difference rank \(d\). In particular \(\Omega(W,Q)\) carries a given maximal space to any other at even \(d\). For an odd \(d\), one can carry the other to a prescribed space obtained from the original by one swap, by composing two odd isometries.

If \(L=L_z,\ L'=L_{z'}\) in this basis, then \(z\in M\) and \(z'=q_{\{1,\ldots,d\}}c\) for some \(0\ne c\in M\). If \(d=1\) or \(d\ge3\), the two terms \(A_x z,A_x z'\) can lie in the same degree only when zero. In fact \(A_x z\) has degree one and \(A_x z'\) has components of degrees \(d-1,d+1\). Thus \(L_{z+z'}=L\cap L'\). For \(d=2\) the same conclusion holds if \(z,c\) are independent in \(M\), by using their two independent coefficients in (4). In these cases \(z+z'\) cannot be pure.

By Clifford §§5–6, the action of \(R_t\) on \(Z\oplus U\) transports the operators by the full \(\Omega(W,Q)\) on \(W\), using even products and sums in the \(p_i,q_i\). In particular it preserves the span of the even-degree vectors \(q_J z\) for any chosen \(z\in M\cap Z\) and permutes \(\Sigma_t\) on \(Z\).

If \(r\ge5\), carry \(L_z\) to a space with \(d=4\). The two annihilators meet, so (3) contradicts the degree calculation. Therefore \(r=3\) or \(4\). Fix \(z\in\Sigma_t\) and choose the basis with \(L=L_z\). No element of \(\Sigma_t\) can have annihilator at odd \(d\) from \(L\), since we could move that annihilator to one with \(d=1\) and use (3). Nor can two distinct elements have the same annihilator. Otherwise choose the basis through their common annihilator, write their coefficients in \(M\) as \(z,z'\), and carry the second annihilator to the result of swapping the first two pairs. The new vector is \(q_1q_2 z'\), since the action preserves the coefficient line in (4) and that annihilator prescribes the support. The two original coefficients are independent over the binary field. The \(d=2\) calculation contradicts (3) again.

It follows that
\[
               L_t^*:=\langle\Sigma_t\rangle
                     =\langle q_J z:|J|\text{ even}\rangle,\qquad
                            \dim L_t^*=D=2^{r-1}.                       \tag{5}
\]
Here the superscript in \(L_t^*\) is a label for this span. Indeed each even swap gives the displayed monomial, and every possible annihilator in \(\Sigma_t\) is reached from \(L\) by an even isometry. The corresponding vector in the orbit of \(z\) is unique over that annihilator.

## 3. A common space in the original module

Put
\[
            B_t=\sum_{a\in\mathcal T\cap N_t} W_a
                \ \subset W_t^\perp,\qquad
            Y_t=B_t/W_t\le U_t .
\]
In view of (2), (4) and (5) we have
\[
                      Y_t=\langle q_J z:|J|\text{ odd}\rangle .         \tag{6}
\]
The right side is generated by applying individual \(A_x\) to the even monomials. In particular its dimension is \(D\). It is an irreducible module for the algebra of even Clifford products. The projections onto the individual indices in (4) are even products, and any two odd index sets are joined by adding and removing an even number of indices. These operations give all the matrix units on the displayed coefficient copy. Its commuting endomorphisms are scalars. More generally every nonzero subspace of \(U_t\) invariant under the even Clifford products has dimension at least \(D\), by projecting out a nonzero coefficient in (4) and moving it among all index sets of that parity.

Take \(s\in\mathcal T\cap N_t-\{t\}\) over the chosen \(z\). We claim
\[
                                  B_s=B_t .                              \tag{7}
\]
Use just the involutions \(a\) of \(\mathcal T\) with \(I_a\cap I_t\cap I_s\ne\varnothing\). Each belongs to both \(N_t,N_s\) by (1) at the common point, and the list includes \(t,s\). For each two-index set \(J\), the lift of \(q_J z\) occurs on this list since its annihilator meets \(L_z\) in dimension \(r-2\ge1\). Thus the sum of the \(W_a\) for this shorter list contains \(W_t\) and, modulo \(W_t\), every degree-one monomial by using \(s\), and every degree-three monomial by using those two-index sets in (2). Since \(r=3\) or \(4\), this gives all of \(Y_t\). The sum therefore equals \(B_t\), and lies in \(B_s\) of the same dimension by conjugacy. This proves (7).

## 4. Two centralizers inside the extraspecial groups

Define \(J_t\) to be the inverse image in \(N_t\) of the perpendicular of \(L_t^*\) for the commutator pairing of \(Z_t\). Thus
\[
                           |J_t|=2^{1+2k-D}.
\]
It centralizes \(\mathcal T\cap N_t\) and fixes \(B_t\) pointwise. For the latter assertion take \(b\in J_t\) over \(z_b\in Z_t\). It already fixes \(W_t\); on \(W_t^\perp\) its differences are \(E_b^*\) applied to the images in \(U_t\). For \(y=P_x c\in Y_t\) with \(c\in L_t^*\), and \(p\in W_t\), we have
\[
                  \beta(E_b^*y,p)
                      =(P_x c,P_p z_b)
                      =(A_p A_x c,z_b)_Z=0 ,
\]
because (5) is invariant under all even products. These \(y\) span \(Y_t\), proving the assertion.

By symmetry \(J_s\) centralizes \(t\in\mathcal T\cap N_s\), and fixes \(B_s=B_t\) pointwise. In particular it fixes \(W_t\). Thus by Clifford §6 every \(b\in J_s\) acts on \(U_t\) commuting with the algebra of all even Clifford products. On
\[
                     Y_t^\perp=B_t^\perp/W_t
\]
its differences land in \((W_s+W_t)/W_t\), since \(B_t^\perp\le W_s^\perp\) and \(b\in N_s\) acts trivially on \(W_s^\perp/W_s\). This target has dimension \(r\) by (2). The source \(Y_t^\perp\) is invariant under the even Clifford products because their adjoints are again in the same algebra and (6) is invariant. Thus the image of the difference on this source is an invariant subspace. Since \(r<D\), the dimension bound following (6) forces it to be zero.

Consequently the action of \(b-1\) on \(U_t\) is a module map
\[
                       U_t/Y_t^\perp\longrightarrow Y_t .
\]
The image containment follows by isometry from pointwise fixation of \(Y_t^\perp\). Both spaces have dimension \(D\). Any nonzero module map is onto by irreducibility of the target, hence an isomorphism. Two such maps would differ by an invertible commuting endomorphism of \(Y_t\), necessarily the identity. Thus there are at most two possible actions of \(b\) on \(U_t\). The kernel is \(J_s\cap N_t\) by Clifford (8), since \(J_s\) also fixes \(W_t\). We obtain
\[
                          |J_s\cap N_t|\ge 2^{2k-D}.                    \tag{8}
\]

Every element of \(N_s\cap N_t\) squares into both \(\langle s\rangle\) and \(\langle t\rangle\), so this intersection is elementary abelian. Such a subgroup in \(N_t\) has order at most \(2^{k+1}\), by its isotropic image in \(Z_t\). Therefore \(k\le D+1\). For \(r=3\) we have \(3\le k\le5\) and \(2\mid k\) by Clifford (1), giving \(k=4\). For \(r=4\) we have \(4\le k\le9\) and \(4\mid k\), giving \(k=4\) or \(8\). This proves the theorem.

## 5. Checks and scope

Equation (3) is restricted to intersecting annihilators. The largest even swap used to force the first bound is four, so it requires \(r\ge5\). In rank four the proof of (7) uses only degree zero and degree two on the even side; no closure under sums at disjoint annihilators is needed. The argument does not require the form on \(Y_t\) to be nondegenerate, nor a splitting of the extraspecial extension by its quotient. The symbol \(B_t^\perp/W_t\) is valid since \(B_t\subset W_t^\perp\) and \(W_t\le B_t\).

Together with [Movement](Movement.md), SHA-256 **4F44B5E8CA85D0508CE4B52EF98A51BE3AEA64B3188B2A48388674F28CFD5B91**, and [Clifford](Clifford.md), **DD554594AAECAC03798982A117AE5343AD077E5287055F8080BD1DB89CF17B8E**, this gives the [numerical configurations used after the pinned shared-action dispatch](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LargeExtraspecial/S14Five.lean#L92-L132). The proof addresses that numerical list and its extraspecial kernel. Further recognition from those data, the separate plus-four row, and the case of only linear shared actions remain distinct tasks.
