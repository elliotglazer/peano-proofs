# The two factors of a four-dimensional grid

Use [Clifford](Clifford.md) in the exceptional case left open there. Thus a shared involution \(t\) has
\[
         W=(t-1)V,\quad \dim W=4,\quad
         I=\{v:t\in D_v\},\quad \langle I\rangle=W .
\]
The second form \(Q\) on \(W\) has plus type. Write \(W=A\otimes C\), with \(A,C\) binary planes, \(Q\) the determinant and \(\beta=\epsilon_A\otimes\epsilon_C\) its polar form, where the two factors have their nonsingular alternating pairings. By [Shared §2](Shared.md), \(I\) consists of the nine nonzero decomposable tensors and the point groups generate both linear factors on \(W\). Call such a shared involution a grid. We keep
\[
     h=w-4,\qquad F=W^\perp,\qquad U=F/W,\qquad
     K_v= \ker(D_v\to\mathrm{GL}(W))\quad(v\in I).
\]
Here \(h\ge2\) by Shears and NoPlane. In subscripts involving several grids write \(K_v(t),W_t,I_t\).

**Theorem.** The width \(w\) is even. For each point \(v\in\mathcal O\) the zero element and the elements of difference rank four in \(D_v\) constitute a hyperplane \(B_v\). Every element exterior to \(B_v\) has difference rank \(w\). Write \(\ell\) for the functional with kernel \(B_v\). Then
\[
         \tau_v=\ell\wedge\omega,\qquad
         \omega|_{B_v}\text{ nonsingular alternating},\qquad
         f_v|_{B_v}=0 .                                               \tag{1}
\]
The restriction of \(\omega\) to \(B_v\) is canonical. There is a canonical plane \(L_v=\operatorname{Fix}_{X_v} B_v\). After labelling the two factors suitably, each \(v=a\otimes c\) in the grid has
\[
           L_v=A\otimes c,\qquad
           K_v(t)=\{b\in B_v:\omega(t,b)=0\}.                          \tag{2}
\]
All three points of a column have the same \(B_v\) and \(L_v\). The kernel of the point stabilizer \(\Gamma_v\) on \(B_v\) is exactly \(D_v\).

## 1. The two possible central additions

Write \(d=t-1\). Keep \(C_0\) and \(E_g:W\to U\) of Clifford §2. Thus \(C_0\) is the kernel on \(W,U\) in \(C_\Gamma(t)\). Put \(S=\ker(g\mapsto E_g)\). Members of \(S\) act by \(1+Md\) for a linear \(M:W\to W\) with \(\beta(Mx,x)=0\), by norm preservation. These additions centralize \(C_0\) since \(C_0\) fixes \(W\) and \(d g=d\) for \(g\in C_0\).

For \(v\in I\), \(Mv\in v^{\perp_\beta}\). The functional on the point image obtained by evaluating its parameters on \(Mv\) vanishes on the unique norm-one member of \(v^{\perp_\beta}/\langle v\rangle\), by the first paragraph of Clifford §5. In detail, conjugation by \(1+Md\) on \(D_v\) adds the corresponding multiple of \(t\), and at a norm-one parameter adding \(t\) changes \(f_v\) by Shared (2). Modulo \(v\), the two independent singular directions of this plane are the other points of the row and the column through \(v\). Their sum has norm one. Thus \(\beta(Mv,u)\) is the same for all other \(u\) in that row or column. This value is the same for the entire grid by symmetry and connectedness.

If it is zero, \(Mv\in\langle v\rangle\) for every point, so \(M\) is scalar by comparing sums in each row and column. If it is one, choose rotations \(r_A,r_C\) of order three on the two planes. Then
\[
                     M_0=r_A\otimes 1+1\otimes r_C
\]
has the required value one in each row and column. It is self-adjoint since \(r^*=r+1\) on either plane, and \(\beta(M_0v,v)=0\) on the spanning set of decomposable vectors, hence everywhere. Consequently \(M=M_0\) or \(M_0+1\). Conjugating by a transposition on just one factor adds the identity to either of these two choices, since it inverts that rotation. We have proved
\[
  |S|\le4,\qquad S\text{ elementary abelian},\qquad
  C_S(g)=\langle t\rangle                                               \tag{3}
\]
for any \(g\in C_\Gamma(t)\) inducing a transposition on one factor and the identity on the other.

## 2. All displacements are accounted for

Use a dual pair of points \(v,u\) for \(\beta\), and set \(B_0=K_vK_u\), \(Z=B_0/\langle t\rangle\). By Clifford §§1–4 the group \(B_0\) is extraspecial with center \(\langle t\rangle\) and we have maps \(P_x:Z\to U\), \(P_x z=E_z x\), for \(x\in W\). We claim
\[
                       C_0=B_0S,\qquad C_0/S=Z .                        \tag{4}
\]
For \(g\in C_0\), the quadratic function \(x\mapsto P_x^*E_g x\) vanishes at all singular \(x\) by Clifford (4) and \(\ker P_x^*=Y_x\) there for \(x\ne0\). Here \(Y_x=((X_x\cap F)+W)/W\). Any such function is \(Q(x)z\) for some \(z\in Z\). In a hyperbolic basis all linear coefficients vanish, and so do all mixed coefficients except those on the two hyperbolic pairs, by evaluating at pairwise sums of perpendicular basis vectors. Evaluating at the sum of all four basis members makes the two remaining coefficients equal.

For \(Q(x)=1\), the invertible \(P_x^*\) has inverse \(P_x\), so \(E_g x=P_x z\). The norm-one vectors span \(W\), for instance the identity and elementary additions give both off-diagonal matrix units by subtraction, and the matrix with rows \((1,1),(1,0)\) gives a diagonal unit after removing those. This proves the claim, since \(E_z=0\) implies \(z=0\) by Clifford §3. In particular \(S=Z(C_0)\). The square and commutator operations on \(C_0\) have values in \(\langle t\rangle\), furnishing precisely the forms on \(Z\). For every \(v\in I\), \(K_v/\langle t\rangle\) maps isomorphically to \(\ker P_v\) since the displacement at a dual point detects this quotient, by Clifford §2.

It follows that the proof of Clifford §6 now works with \(C_0/S\) in place of the quotient by \(\langle t\rangle\). In particular an element of \(D_v\) acting on \(W\) by the orthogonal addition with parameter \(b\in v^{\perp_\beta}\) acts on \(Z\oplus U\) by
\[
     1+A_vA_b,\qquad
     A_x=\begin{pmatrix}0&P_x^*\\ P_x&0\end{pmatrix}.
\]
Indeed conjugation transports all \(A_x\), and the proposed action and the actual one agree on \(\ker A_v\). This kernel and its image under \(A_u\) for a dual \(u\) span the space. The generated group on these two sections therefore factors through \(\mathrm{GL}(A)\times\mathrm{GL}(C)\), by the scalar-center argument of Clifford §6.

## 3. The two multiplicities

For some binary spaces \(H_1,H_2\), the actions just obtained have the form
\[
 \begin{aligned}
          U&=(A\otimes H_1)\oplus(C\otimes H_2),\\
          Z&=(C\otimes H_1)\oplus(A\otimes H_2),\\
  Y_{a\otimes c}&=(a\otimes H_1)\oplus(c\otimes H_2),\\
  \ker P_{a\otimes c}&=(c\otimes H_1)\oplus(a\otimes H_2).
 \end{aligned}                                                          \tag{5}
\]
For completeness, on \(A\oplus C\) the operator belonging to \(a\otimes c\) sends \((p,q)\) to \((\epsilon_C(c,q)a,\epsilon_A(a,p)c)\). These operators, extended linearly, satisfy the Clifford relations by substitution on tensor basis vectors. Their algebra is the full matrix algebra of size four by the matrix units of Clifford §4. The even products span the block diagonal algebra. Indeed products with first direction fixed and two distinct second directions give on \(A\) the rank-one maps \(p\mapsto\epsilon_A(a,p)a\), zero on \(C\), and conversely. Such maps and their products give all matrix units of the two blocks.

The same matrix units decompose \(Z\oplus U\) into copies of this module. Explicitly, take the multiplicity space of the first diagonal unit and transport by the other matrix units in its column. Even units preserve the summands \(Z,U\) and odd units interchange them, since the even and odd products in the four-dimensional model span respectively the diagonal and off-diagonal blocks. Splitting the first multiplicity space by \(Z,U\) gives the two choices in (5). This comparison uses the identical matrix-unit relations in both modules, hence introduces no assumption on irreducibility. The even operator \(1+A_v A_b\), for \(v=a\otimes c,\ b=a\otimes c'\) with \(c'\ne c\) nonzero, is the transposition fixing \(a\) on all \(A\) copies and the identity on the \(C\) copies. The second transposition comes from \(b=a'\otimes c\). This verifies the claimed group actions.

Put \(h_i=\dim H_i\), so \(h_1+h_2=h\). The summands of \(U\) are perpendicular since the first factor has no invariant functional on \(A\) and fixes \(C\). The polar pairing on \(A\otimes H_1\) is \(\epsilon_A\) times a nonsingular pairing on \(H_1\), since the only invariant bilinear forms on a binary natural plane are the multiples of its alternating form, by invariance under both elementary additions. The multiplicity pairing is alternating. Indeed \(a\otimes z,\ a'\otimes z,\ (a+a')\otimes z\) all have norm zero by (5) and the singularity of each \(Y_v\). The identical argument applies to \(H_2\). Thus each \(h_i\) is even.

## 4. A grid moves inside the point group

We need
\[
                 |t^\Gamma\cap D_v|\ge2\qquad (v\in I).                 \tag{6}
\]
Here are details of the application of [Movement](Movement.md) to this sign. Its §1 gives a distinct commuting conjugate of \(t\), since \(4<w\). Also \(W\cap\mathcal O=I\) by the argument for its (4), which did not require any information on the kernel of the action. If (6) fails at one point, it fails throughout the grid. The sets \(I_s\) for distinct conjugates \(s\) are then disjoint, and each point stabilizer centralizes its unique grid in this conjugacy class.

Suppose \(p\in \mathcal O\cap(F-W)\). As in Movement §3, \(J=W\cap X_p\) is coisotropic for \(\beta\), since \((t-1)X_p=J^{\perp_\beta}\) and \(t\) fixes \(p\). Its singular members cannot include a dual pair. Otherwise \(p+W\) would belong to two complementary \(Y\)-spaces by mutuality at both points, contradicting Clifford (2). Thus \(\dim J=2\). Indeed any hyperplane in a plus four-space contains a singular dual pair. For a singular pole split off a hyperbolic pair through it and use the remaining hyperbolic plane. For a norm-one pole correct representatives of a dual pair modulo the pole by that pole. But \((D_p)_v\) for a singular nonzero \(v\in J\) has index two and centralizes \(t\) by uniqueness. Such a \(v\) exists since a coisotropic two-space is totally isotropic for the polar form and \(Q\) is linear on it. The action of \(t\) on \(X_p/\langle p\rangle\) would have difference rank at most one by duality with \(D_p\), although \(J^{\perp_\beta}\) has dimension two and misses \(p\). This is impossible. Consequently the fixed class points of \(t\) would be exactly \(I\), and likewise for every conjugate. A distinct commuting conjugate acting on these nine points must fix one, contradicting disjointness. This proves (6).

## 5. Only one factor occurs on \(U\)

At \(v=a\otimes c\), let \(s_1,s_2\in D_v\) lift the individual transpositions fixing \(a,c\), respectively. The kernel \(K_v\) is the radical of \(\tau_v(t,-,-)\) by Shared §1, since the addition parameters determine the entire orthogonal point action. The form on \(D_v/K_v\) is nonsingular. Also \(K_v/\langle t\rangle=Y_v^*\) by Clifford §1. For \(s\in D_v\) and \(k,k'\in K_v\) one has
\[
                 \tau_v(s,k,k')=((s-1)\bar p,\bar p')
                    \qquad\text{in the pairing of }U ,                 \tag{7}
\]
where \(p,p'\in F\) represent \(k,k'\) by pairing on \(X_v/\langle v\rangle\) and bars denote images in \(U\). These representatives exist since the pairings from \(F\) fill the annihilator of \(X_v\cap W\), which is \(K_v\). The formula follows by pairing the difference at \(p\) with \(p'\) in Tensor §1. In particular triples in \(K_v\) give zero, and the restrictions at \(s_1,s_2\) are nonsingular alternating forms \(\omega_1,\omega_2\) on the respective summands \(H_1^*,H_2^*\) of \(Y_v^*\), zero elsewhere, by (5).

Choose lifts of these two summands to \(K_v\) so \(\tau_v(s_1,s_2,k)=0\) there, adjusting by \(t\). With stars denoting dual coordinate functionals we obtain
\[
        \tau_v=t^*\wedge s_1^*\wedge s_2^*
                         +s_1^*\wedge\omega_1+s_2^*\wedge\omega_2 .
\]
If both multiplicities are positive, the elements with contraction of rank two, together with zero, are exactly the union of the two spaces \(\langle t,H_i^*\rangle\) in these lifts. Indeed a nonzero coefficient on \(s_i\) gives rank at least \(2+h_i\), from the pair \(t,s_{3-i}\) and the restriction to \(H_i^*\). The cross terms with the second partner can be killed by adding multiples of \(t\) to that summand. In \(K_v\), nonzero components on both lifted spaces give rank four by their independent pairings with \(s_1,s_2\), while the remaining nonzero vectors have rank two. These two spaces are precisely the maximal subspaces of the union, since adding vectors exclusive to each leaves it. Thus their intersection \(\langle t\rangle\) is intrinsic.

This contradicts (6). In fact all conjugates of \(t\) in \(D_v\) are conjugate under \(\Gamma_v\). A transporting element takes \(v\) to a point of the new grid, and the group generated by that grid's point groups acts transitively on its points while centralizing its grid involution. Hence we may take \(h_2=0\), after interchanging factors. We obtain \(\ell=s_1^*\) and the nonsingular pairing \(t^*\wedge s_2^*+\omega_1\) on \(B_v=\ker\ell\). The contraction rank is two at any nonzero member of \(B_v\), and \(w-2\) outside, by restriction to \(B_v\) and alternation. Tensor (3) proves the asserted difference ranks. The restriction of the pairing is recovered by contracting with any exterior element. Equation (2) follows since the second transposition fixes the column pointwise and \(K_v\) fixes all of \(W\), while \(s_1\) interchanges the two other column points.

## 6. Equality down a column

Take two column points \(v=a\otimes c,\ p=a'\otimes c\). Then
\[
                   X_v\cap X_p=L_v=L_p=:L .
\]
Indeed the intersection lies in \(F\) as \(dX_v,dX_p\) are distinct lines. Its image in \(U\) lies in complementary summands \(a\otimes H_1,a'\otimes H_1\) by (5). In \(W\) the intersection is the common perpendicular for \(\beta\), precisely the column. Thus \(L^\perp=X_v+X_p\) for the original pairing. Each element of \(B_v\) acts trivially on \(L^\perp/L\), since it fixes \(p\) and its differences on \(X_p\) belong to \(X_p\cap X_v\). Likewise for \(B_p\).

The images of \(K_v,K_p\) in \(C_0/S\) are equal by (5). Elements with the same image differ by a member of \(S\) acting trivially on \(L^\perp/L\). Such a member belongs to \(\langle t\rangle\), since a member of \(S-\langle t\rangle\) has \(\beta(Mv,p)=1\) by §1, and any preimage of \(v\) under \(d\) lies in \(L^\perp\). Thus \(K_v(t)=K_p(t)\).

Use (6) to take a second grid \(t'\in D_v\). Its column at \(v\) is again the intrinsic \(L_v\), so \(K_v(t')=K_p(t')\). These two hyperplanes of \(B_v\) are distinct by (2), hence \(B_v=B_p\). In particular all elements of \(B_v\) are shared, proving \(f_v|_{B_v}=0\) by [Overlap (1)](Overlap.md).

## 7. The stabilizer kernel

For \(s\in D_v-B_v\) define on \(B_v\)
\[
                    Q_s(b)=f_v(s+b)+f_v(s).
\]
This has polar form \(\omega\) by Tensor (5) and (1), and \(Q_{s+b}=Q_s+\omega(b,-)\). Thus the exterior elements biject with the refinements of \(\omega\) equivariantly for \(\Gamma_v\). In particular a kernel element \(g\) on \(B_v\) centralizes \(D_v\) and acts trivially on \(X_v/\langle v\rangle\).

It centralizes \(t\), hence preserves the grid form on \(W\). Modulo \(v\) it fixes \(v^{\perp_\beta}\) there, so its action on \(W\) is an orthogonal point addition at \(v\) by Shared §1. After multiplication by a member of \(D_v\) it fixes \(W\) pointwise. It fixes \(Y_v\) pointwise by the action on \(X_v/\langle v\rangle\). The original action on \(Z\oplus U\) now commutes with every Clifford generator by transport. By (5) with \(H_2=0\), the matrix units applied to \(Y_v=a\otimes H_1\) span the module. Thus \(g\in C_0\). It centralizes \(K_v\), forcing its image in \(Z\) to lie in \(K_v/\langle t\rangle\) by the perfect commutator pairing of Clifford §3. After multiplication by a member of \(K_v\) it belongs to \(S\), so lies in \(\langle t\rangle\) by (3) and commutation with \(s_1\). This proves the kernel assertion.

## 8. Scope and checks

The two extra additions allowed by §1 cannot be dropped just because the other orthogonal cases have kernel of order two. Section 2 uses quadratic functions vanishing on the full grid to detect every displacement before computing the factor actions. The equality in §6 requires both the kernel information and two distinct moving grids. The proof uses no lower bound of four on the local 3-rank beyond the hypotheses inherited from Shears. The smaller-dimensional action still has to be analyzed, and the existence of an exterior element in \(D_v\) by itself does not give a shared involution of full rank.

The inputs are [Clifford](Clifford.md), SHA-256 **DD554594AAECAC03798982A117AE5343AD077E5287055F8080BD1DB89CF17B8E**, [Movement](Movement.md), **4F44B5E8CA85D0508CE4B52EF98A51BE3AEA64B3188B2A48388674F28CFD5B91**, [Shared](Shared.md), **CCC716C8B3C2BDEDD37A114A0BFF827866002E4D23887F385ACECE072417711E**, and [Tensor](Tensor.md), **D1235ADEF861C13082F1A0695BF2B76F9968B3E88B56B2CBBA7EFE51DFDCD272**. The question addressed here occurs separately from the larger orthogonal list in the [pinned dispatch](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LargeExtraspecial/S14Early.lean#L57-L143).
