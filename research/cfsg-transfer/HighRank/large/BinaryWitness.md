# The binary witness and the prime three

This gives the full paper implication from the [marked binary setting](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Yardstones/M3aba7dc4b8a8/Definitions.lean#L18-L33) with simplicity. It brings together the reductions before [Residual](Residual.md), supplies two rank exclusions and proves failure of the weak-core condition at a prime in the required range. The rank calculations here replace the missing reference to RankFilters.md in [SourceRoute](../../B8/SourceRoute.md). They are derived from the actual actions and only concern the groups reached by this proof.

## 1. The implication

Let \(G\) be finite nonabelian simple. A 2-local is the normalizer of a nonidentity 2-subgroup. Assume \(C_H(O_2(H))\le O_2(H)\) for every 2-local \(H\). Write \(e_p\) for the maximum elementary \(p\)-rank of a 2-local, \(e(G)=\max_{p\text{ odd}} e_p\), and assume \(e(G)\ge4\). Suppose a maximal 2-local \(M\) satisfies

* every characteristic abelian subgroup of \(Q=O_2(M)\) is cyclic,
* \(M\) contains an elementary abelian group of order \(3^{e_3}\).

Let \(x\) be the unique involution of \(Z(Q)\). Then \(M=C_G(x)\), since \(x\) is fixed by \(M\) and its centralizer is itself a 2-local. Conversely if the witness is given as such a centralizer its marked involution is in \(Z(Q)\). Put \(Q_y=O_2(C_G(y))\) at any conjugate \(y\) of \(x\), and write \(\mathcal X=x^G\).

**Theorem.** The group \(Q\) is extraspecial of order \(2^{1+2w}\), \(w\ge4\). The following are the resulting [v2](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/releases/cfsg-v2.0.0/cfsg.tex#L471-L505) answers. In the last four rows \(w\) is even.

| Case | Group | Tag and index |
|---|---|---|
| \(w=4\) | \(\mathrm{Co}_1\) | 3, position 15 |
| \(w\ge5\), \(\mathcal X\cap Q=\{x\}\) | \(\mathrm{PSU}_{w+2}(2)\) | 2, \((1,w+1,2,1)\) |
| Tensor, \(w\ge6\), with plus sign requiring \(w\ge8\) | \(P\Omega^\pm_{w+4}(2)\) | 2, \((4,(w+4)/2,2,1)\) or \((5,(w+4)/2,2,1)\) |
| Hermitian determinant, \(w=10\) | \({}^2 E_6(2)\) | 2, \((11,0,2,1)\) |
| Pfaffian, \(w=16\) | \(E_7(2)\) | 2, \((7,0,2,1)\) |
| Cubic on a 27-space, \(w=28\) | \(E_8(2)\) | 2, \((8,0,2,1)\) |

Furthermore \(e_3\ge4\), and for every Sylow 3-subgroup \(P\) of \(G\) its weak core \(A(P)\) as defined in [B7 §1](../../B7/Graph.md) lies in no 2-local.

The table is a list of implications. In particular there is no converse assertion about which proper sections or all local ranks occur in a listed group. We do not assume \(e_3\ge4\), a balance condition at three or the catalogue hypothesis on proper sections. For the source comparison the generalized Fitting subgroup of \(M\) is \(Q\). A normal odd-order subgroup centralizes \(Q\), and the repeated commutator argument of [E6Closure §6](E6Closure.md) centralizes \(Q\) by every subnormal quasisimple subgroup. The latter argument only uses perfection and the subnormal chain. This proves the assertion by self-centralization.

## 2. Reduction to the three width cases

Use [Width §1](../../B8/Width.md) for Sylow containment and the generator bound \(e_p(H)\operatorname{ord}_p(2)\le d(O_2(H))\) for the elementary \(p\)-rank at a particular 2-local \(H\). For the isolated-involution input throughout the earlier papers use Part III, [Chapter 1, Theorem r01:isolated](../../RankTwo/01-isolation.tex#L795-L803). In a nonabelian simple group there are distinct commuting members of the class of any involution.

Apply [HigherCenter](../../B8/HigherCenter.md) and [CenterFour](../../B8/CenterFour.md). The characteristic subgroup \(D\) used there is maximal by order with \([D,Q]\le Y=Z(D)\) and \(D/Y\) elementary. In particular it need not initially be all of \(Q\). The pairs of kernels \(C_Q(D)=C_M(D)=Y\) and \(C_Q(Y)=D\) give the two faithful actions on \(D/Y\) and \(Y\) in HigherCenter (2). In the case \(|Y|\ge4\) each vector of \(D/Y\) admits a lift squaring to one, by the characteristic abelian subgroup obstruction applied to the square functional modulo \(Y^2\). This is required both for the commuting-product argument and for forcing a second conjugate into \(D\). Successive conclusions in the nonextraspecial case are \(|Y|=4\), \(Q=D\) and mutual membership of any two class points in each other's cores whenever either membership holds. The critical space has dimension at least eight there. The cyclic subgroups of order four in CenterFour are the transported centers, so their commuting and inversion alternatives apply. Its two contradictions exclude the nonextraspecial case.

Now [Width §§2–5](../../B8/Width.md) gives \(w\ge4\). Its equality argument matters. At \(w=4\) every subgroup of the Sylow 2-subgroup has generator number at most 12. If some prime other than three has local rank four then the prime is seven, the acting module has dimension 12 and its four independent Frobenius orbits each have length three. The first nonzero central commutator quotient has dimension at most four, hence exactly three by the exterior-square weights. In the large-order case a scalar commutator of rank eight must factor through it, whereas a surviving orbit involves at most two of the four indices and gives rank at most six. This proves \(e_3=w=4\) in that case. The Sylow conjugation here puts the normal 2-subgroup into \(M\) and transports its automorphisms. No simultaneous containment of the odd acting group in \(M\) is needed.

There are now three exhaustive cases.

1. For \(w\ge5\) and \(\mathcal X\cap Q\ne\{x\}\), use [Residual](Residual.md) as stated, including [GridRank](GridRank.md). Section 5 below deletes precisely two of its possible rows or subrows.
2. At \(w\ge5\) with \(\mathcal X\cap Q=\{x\}\) use §3 below.
3. At \(w=4\) use §4 below.

## 3. Weak closure above width four

Use [WeakUnitary](../../B8/WeakUnitary.md) in numerical section order. Its §6 was placed between the opening display delimiter and the weak-closure equation (1) in the older file. The opening hypothesis is exactly \(\mathcal X\cap Q=\{x\}\). Here is a shorter route through its overlap with [UnitRanks](../../B8/UnitRanks.md).

For any distinct commuting \(x,y\in\mathcal X\) with \(xy\notin\mathcal X\), let \(r,r'\) be the ranks of \(y-1,x-1\) on the respective binary spaces \(V_x=Q_x/\langle x\rangle,V_y=Q_y/\langle y\rangle\). Such a pair exists by the isolated-involution input and the three-point argument of [Fusion §4](../../B8/Fusion.md). The comparison of the two lifts of a moved vector in WeakUnitary §1 gives \(k=\log_2|Q_x\cap Q_y|\le2\). The same section gives either \(r=r'=w\) or \(r=r'=k=2\). Its §2 rules out the first possibility holding at all such pairs. The rank-two pair supplies the field and the transvection lines in §§3–4. The ordinary special unitary subgroup is obtained in §5, and §6 uses the two opposite totally singular planes and the binary radical to prove that all conjugate planes are field lines. Thus in its actual action on the binary space
\[
               SU_w(2)\le M/Q\le\Gamma U_w(2).
\]

For precision the generator argument for \(SU\) used in this passage is [UnitGraph §4](../../B8/UnitGraph.md), which is pure Hermitian linear algebra. It has no dependence on recognition later in UnitGraph. At the last three positions an auxiliary fourth coordinate is used. With \(\bar\omega=\omega^2\) the product in the indicated order of application sends the four coordinate vectors to
\[
 (1,1,1,0),\quad(1,\omega,\bar\omega,0),\quad
 (1,\bar\omega,\omega,0),\quad(0,0,0,1).
\]
This ensures that the previously aligned coordinate is restored.

Return to any pair with product outside the class. UnitRanks §3 excludes an involution with a nontrivial field part. Its centralizer would have normal 2-core of order at most two but would contain the normal image of \(C_{Q_y}(x)\) of order at least \(2^{w-1}\). In the remaining linear case one need only exclude \(r=r'=w=2s\), \(s\ge3\), because the rank dichotomy is already proved. The moved space over \(\mathbf F_4\) has dimension \(s\). Its centralizer action contains \(SU_s(2)\), binary irreducible by the distinct coordinate characters of its diagonal group up to inversion and permutation transitivity. Hence the image there of \(Q_x\cap Q_y\), of binary dimension at most two, is zero, giving \(k=0\). The centralizer maps onto its action on the moved space with kernel the additive Hermitian \(s\)-by-\(s\) matrices, as in UnitRanks §4 with \(l=0\). The image has trivial normal 2-core by irreducibility. Thus the normal image of \(C_{Q_y}(x)\) in that additive kernel is an invariant binary subspace of dimension \(2s+1\). UnitRanks §5 excludes exactly this dimension. The argument for \(s=3\) uses the Fourier matrix on the perpendicular two-space of matrices, avoiding a false distinct-weight assertion in dimension three.

We obtain \(r=r'=k=2\) for every pair with product outside the class. The five-point equality at the end of UnitRanks §5 and its §6 now apply. The latter excludes commuting pairs with product in the class by the quotient of the Hermitian shear group of a two-space. This gives the premises for [UnitGraph §§1–6](../../B8/UnitGraph.md), including one orbit of all transvection directions, the regular opposite orbit and the exact determinant subgroup on the original coordinates. Section 6 there uses the determinant and fixed conjugate-transpose equations for the integral array, followed by the perfect image and central kernel argument. Its conclusion is the second row of the theorem.

## 4. Width four

### 4.1. The coordinate list without a finite search

Here \(M/Q\) contains independent rotations on four perpendicular anisotropic planes by Width §6. The proof of [Saturated §§1–4](../../B8/Saturated.md) applies at this width. For clarity only its block argument is used. The lower bound \(w-3\ge2\) used in its §5 would be false here.

Indeed, among anisotropic planes whose single-plane rotations belong to the group, one with a projection of rank one yields the full even orthogonal group on a triple through that coordinate by the two differing support entries of Saturated §2. With all projections of rank zero or two the support is odd, hence is a singleton or a triple. The three phases can be chosen independently. A rotation at the diagonal line together with axis rotations gives the full unitary triple by Saturated §3, including transpositions. For example if \(R\) rotates the last coordinate by \(\omega\), \(S\) the diagonal line by \(\omega\), the transformation \(S R^2 S R^2\) sends \((a,b,c)\) to \((b,a,c)\) by \(1+\omega=\omega^2\). Choose coordinates along a tree of these transpositions. Inconsistent orientations then rotate the plane \((\bar a,\bar a,a)\) into one with a rank-one projection, using §4 there. Thus the possibilities on four coordinates are precisely bounded by the following rows.

* The monomial row permutes four planes.
* A single plane is preserved, with a unitary or even orthogonal triple on the remaining coordinates.
* The group contains \(U_4(2)\) and lies in \(\Gamma U_4(2)\), or contains \(\Omega^+_8(2)\) and lies in \(O^+_8(2)\).

The independent lower subgroups in these descriptions are those of Saturated §4. This replaces the search in [Tori §§2–3](../../B8/Tori.md). Its §4 on isometries, parity and basis counts is still used.

### 4.2. Weak closure is impossible

[WeakClosure](../../B8/WeakClosure.md) eliminates the common-plane and full orthogonal rows if \(\mathcal X\cap Q=\{x\}\). In the latter row the odd orbit count \(449+140m,\ 0\le m\le8\) fails the nine divisibility tests of §5 there. The product condition used to find a pair with zero sign in §1 needs only [Fusion §§1,4](../../B8/Fusion.md) and the elementary rank-one argument. If all commuting products are in the class, a nonzero singular vector in \((y-1)V_x\) makes \(y^{-1}y^a\) for a suitable \(a\in Q_x\) a second class involution in \(Q_x\). Excluding such vectors forces a line of norm one, since the norm is linear on that space. This gives the two transpositions in the three-point argument of Fusion. Its contradiction uses \(2w-2>w\). In particular no generated-core hypothesis is involved.

[Unitary §§1–5](../../B8/Unitary.md) eliminates the monomial row and reduces the remaining row to the case with 45 transvection directions at every point, four lifts of each, and the regular orbit of 512 noncommuting points, with product order three at every noncommuting pair. Each such pair has one common neighbor in every direction at either endpoint. The commuting graph is connected by §5 there.

One can now omit the loop argument of Unitary §§6–7. Use [UnitGraph §§2–4](../../B8/UnitGraph.md) directly, with \(w=4\). All required local data were just established. The only change in the spanning argument for a line perpendicular is that its nonsingular quotient has dimension two. The isotropic vectors \(e_1+e_2,e_1+\omega e_2\) already span this quotient over \(\mathbf F_4\). Thus the same binary linear correction to the central parameter, polar graph identification and transvection generation identify \(G\) with \(\mathrm{PSU}_6(2)\) in those coordinates. The block calculation in UnitGraph §5 gives \(\det B=\lambda^{-6}=1\) for the induced group on \(V_x\). This contradicts the independent coordinate rotations of order three in \(U_4(2)\). Hence weak closure at width four is impossible.

### 4.3. Local geometry and recognition

Use the papers below in the indicated order.

1. [Nonclosed](../../B8/Nonclosed.md) eliminates the other four rows and gives all 270 noncentral involutions in \(Q\) as conjugates of \(x\), with \(Q_x\cap Q_y=\langle x,y\rangle\) at these pairs. [Parity](../../B8/Parity.md) eliminates \(O^+_8(2)\) by the parity transfer, leaving \(\Omega^+_8(2)\). The two four-dimensional orthogonal group orders in Parity §2 follow without a search. A plus space has nine nonzero singular vectors, each with four singular duals and a complementary plane of isometry order two. The minus count is five, four and six respectively. These give 72 and 120.
2. [Geometry](../../B8/Geometry.md) uses edges \(y\in Q_x-\{1,x\}\) in the class, recovering the 12600 commuting and 34560 noncommuting second neighbors. The maximal singular four-spaces give centralizers of order \(2^{11}\) with square map zero or the nonzero Pfaffian. [FourSpace](../../B8/FourSpace.md) forces exactly one elementary orbit by using the order-five element acting on the 15 points and the two rotation types in the Frattini quotient. Thus the elementary frame \(J\) has \(C_G(J)=J\), and \(|N_G(J)/J|=244823040\), with 759 class points in \(J\). These counts use the three possible orbit sizes in Geometry §4 and exclude any additional class points there.
3. [Golay §§1–4](../../B8/Golay.md) through code uniqueness suffices. The 276 dual vectors identified by their character sums are all the pairs on 24 coordinates. Thus \(N_G(J)/J\) acts as the **entire** automorphism group of the recovered doubly even self-dual code, with \(J\) the code modulo its constant line. Its comparison with a specific pair of permutation generators of a native \(M_{24}\) is optional. Indeed application to the two groups here gives two equivalent codes. The equivalence already identifies their full automorphism groups, their modules and the orbit of octads. [Split](../../B8/Split.md) gives the split normalizers. [Frames §§1–2](../../B8/Frames.md) uses generation by \(M,N_G(J)\), and §§3–4 supply the flag actions inside a sextet needed for filling squares.
4. [Co1Model](../../B8/Co1Model.md) and [Recognition](../../B8/Recognition.md) give the comparison with the fixed model, using [Amalgam](../../B8/Amalgam.md). The model checks and scope are detailed in §7 below. The prescribed normalizer isomorphism agrees on the recovered \(Q\)'s by the unique invariant four-dimensional summand calculation. The coset sum at index 135 extends it to the point stabilizers. For incident squares use the order-three frame action at a sextet and the centralizer equality \(C_C(O_2(C))=V\) of Amalgam §3. These identify the local product \(CU\) in the two groups. In particular this does not assume an isomorphism of the completions of the local groups. It proves that each incidence square lifts closed.
5. The 44 short identities have the explicit fillings of Recognition §3. The subgroup of the product generated by the lifted letters projects onto both groups by §4 there. The bound \(2|S|\) with the last relator omitted makes the kernel on the model \(S\) central. Its image in \(G\) is trivial by the second surjection. The kernel is now trivial since both projections kill it. Thus \(S\) maps onto \(G\), isomorphically by simplicity of \(S\). [Certificate](../../B8/Certificate.md) supplies the reverse word reductions for the full 45 identities. This gives the stated tag-three conclusion.

## 5. The two rank exclusions

These arguments are after recognition. They do not replace any hypothesis on the input action in [Polar](Polar.md) or [TenLayer](TenLayer.md).

### 5.1. Plus tensor in width six

In this case \(M/Q\) embeds into \(\mathrm{GL}_2(2)\times O^+_6(2)\). The latter orthogonal factor has elementary 3-rank at most two. Indeed at equality in the six-dimensional weight bound for rank three there would be three independent anisotropic planes, giving minus sign. Thus \(e_3\le3\) by maximality of the rank on \(M\). But \(G\simeq\Omega^+_{10}(2)\). Counting ordered singular hyperbolic pairs in succession, the odd part of this group's order is
\[
      \prod_{j=1}^5(2^j-1)(2^{j-1}+1)_{\rm odd}
           =3\cdot15\cdot63\cdot255\cdot31.
\]
Here the nonzero singular choices in dimension \(2j\) number \((2^j-1)(2^{j-1}+1)\) by the dot-product model, the dual choices number \(2^{2j-2}\), and passage to the parity kernel divides by two. No odd prime besides three has fourth power dividing this order. This contradicts \(e(G)\ge4\).

### 5.2. Split determinant in width ten

By [E6Closure §5](E6Closure.md) the marked quotient here is the actual \(\mathrm{SL}_6(2)\), of elementary 3-rank at most three by its faithful binary six-space. Again \(e_3\le3\). We derive the required order test directly from [E6Matrices §§1–2](E6Matrices.md). The torus and the central kernel are trivial in the split table. In the disjoint triangular cells each index \(w\) of the Weyl group contributes \(2^{\ell(w)}\) cosets of the triangular subgroup, by one binary parameter per inversion. The centralizer \(M\) consists of the cells for the chain subgroup \(W_0\) fixing \(\theta\), by E6Closure §5.

For a right coset of \(W_0\), choose a representative of shortest length. It sends each simple chain root to a positive root since otherwise a right descent shortens it. Therefore it sends every positive chain root to a positive root. Multiplication on the right by any chain word then adds its chain length, by counting the chain inversions and observing that chain permutations permute the positive nonchain roots. Hence
\[
          [G:M]=\sum_{\rho} 2^{d(\theta,\rho)},
\]
where \(\rho\) ranges over the 72 roots and \(d\) denotes least word length in simple reflections taking \(\theta\) to \(\rho\). Indeed \(W_0\) is precisely the stabilizer, all roots occur by E6Matrices (2), and the sum over the chain subgroup cancels.

The highest root has height 11. For a positive root \(\alpha\) of height \(h\), the distances to \(\alpha,-\alpha\) are \(11-h,10+h\) respectively. A simple reflection changes a positive height by at most one except that a simple root goes to its negative, and likewise in reverse. Thus the assigned distances can change by at most one in a step. For the increasing path to \(\theta\) from any other positive root, a negative pairing with a simple root gives the required step. Such a pairing exists from the list (2). A positive chain root \(\epsilon_i-\epsilon_j\) can enlarge its interval until \(i=1,j=6\), when it pairs negatively with \(\delta\). A triple can replace an index by the preceding absent index until \(123\), when reflection at \(\delta\) gives \(\theta\). To get from a negative root back to a negative simple root, decrease the height of its positive opposite. A positive nonsimple root has positive pairing with some simple root by taking its scalar product with its expansion. This proves the two distance formulas.

The chain heights are \(j-i\), the triple heights are \(16-\sum_{i\in I}i\), and \(\theta=\delta+\beta_{123}^+\). The counts \(c_h\) in increasing positive height are therefore
\[
                  6,\ 5,\ 5,\ 5,\ 4,\ 3,\ 3,\ 2,\ 1,\ 1,\ 1.
\]
For example the twenty triple contributions in heights one through ten are \(1,1,2,3,3,3,3,2,1,1\). We get
\[
       [G:M]=\sum_{h=1}^{11} c_h(2^{11-h}+2^{10+h})
             =11047+1024\cdot4952
             =17\cdot73\cdot4095 .
\]
The odd part of \(|M|\) is \(3\cdot7\cdot15\cdot31\cdot63\), by the ordered-basis count in dimension six. Since \(4095=3^2\cdot5\cdot7\cdot13\), every odd prime other than three occurs to exponent at most three in \(|G|\). This is the same contradiction. The argument has used the equality \(e_3=r_3(M)\), which would not follow merely from the abstract isomorphism of \(G\) with a table group.

## 6. The weak core at three

Here is a useful test, valid independently of the coordinate calculations. Use the graph of elementary abelian triples at an odd prime \(p\), with edges given by sharing a plane. For any component \(\Delta\), its stabilizer \(H\) is a weak core by [B7 §§3–5](../../B7/Graph.md). If \(U=O_2(H)>1\), write \(Z=\Omega_1(Z(U))\). For each \(x\) with \(Q_x\le H\), the nonzero binary space \(Z\) has a nonzero \(Q_x\)-fixed vector. But
\[
                 C_G(Q_x)=\langle x\rangle,
\]
since any centralizer element centralizes \(x\), and \(Q_x\) is a self-centralizing extraspecial group in \(C_G(x)\). Thus \(x\in Z\).

**Two-point test.** Suppose \(x,y\) are noncommuting class elements, and there are triples \(E_x\le C_G(x)\), \(E_y\le C_G(y)\) in a common component. Then \(A(P)\) is contained in no 2-local, for any Sylow \(p\)-subgroup \(P\).

Indeed \(Q_x,Q_y\) are normalized by the respective triples. The plane-centralizer generation of B7 puts both in \(H\). Nontrivial \(U\) would force \(x,y\in Z\), contrary to noncommutation. If \(H\) were in a 2-local, the nonidentity 2-group normalized by it would also lie in \(H\) by the same generation, forcing \(U\ne1\). Finally the Sylow choices are conjugate. The argument needs only \(C_G(Q_x)=\langle x\rangle\) and its analogue at \(y\), in addition to normality in the corresponding centralizers. In particular the common component may be exhibited by two distinct triples sharing just a plane.

We apply the test at three and at the same time check \(3\in\beta_4\).

* In the unitary case use [UnitGraph (2) and §5](../../B8/UnitGraph.md). A noncommuting pair has a common centralizer with diagonal subgroup of rank at least \(w-1\ge4\).
* For the orthogonal tensor take the roots on a totally singular plane and a totally singular dual plane in [Polar §6](Polar.md), with [OrthogonalClosure](OrthogonalClosure.md) for connectivity. The corresponding shears have product of order three. In dual coordinates on the four-space their off-diagonal blocks are both the two-by-two swap matrix, so the product satisfies \(T^2+T+1=0\) on this four-space. Their common centralizer contains the linear group on the first plane acting contragrediently on the dual, and the even orthogonal subgroup on the \(w\)-dimensional perpendicular. The former preserves the alternating plane matrix by determinant one and lies in the even group by its doubled rank difference. The latter contains independent rotations on at least \(w/2-1\) anisotropic planes, by taking \(w/2\) such planes or \(w/2-1\) and one hyperbolic plane to arrange the sign. Thus the rank is at least four if \(w\ge8\). For \(w=6\) the minus sign gives all three anisotropic planes and the linear factor gives a fourth rotation.
* The remaining exceptional rows have a common centralizer on an opposite pair mapping onto the whole marked quotient, by [RootPairs](RootPairs.md), [SpinPairs](SpinPairs.md) and [CubicPairs](CubicPairs.md). In all three cases the pair has product order three. In \(\mathrm{PSU}_6(2)\) the determinant-one diagonal group on orthonormal coordinates has rank five before and four after dividing out scalars. In \(\Omega_{12}^+(2)\) there are six independent plane rotations. For the binary \(E_7\) quotient of [Freudenthal](Freudenthal.md), take the four roots
\[
          \theta,\quad\epsilon_1-\epsilon_2,\quad
          \epsilon_3-\epsilon_4,\quad\epsilon_5-\epsilon_6
\]
in its \(E_6\) subsystem. They are mutually perpendicular. The four pairs of opposite root letters generate commuting copies of \(\mathrm{SL}_2(2)\), by the disjoint two-entry strings for one root on the minuscule array and the commuting relation for perpendicular roots. Each pair acts nontrivially on at least one string by the weight list. The products of opposite letters therefore give independent rotations. In a proposed relation, commuting it with a first letter of any pair forces the exponent of that pair to vanish modulo three. This supplies rank four.
* At width four \(e_3=4\) is already known. Take \(t\in\mathcal X\) and choose two noncentral involutions \(x,y\in Q_t\) whose singular vectors in \(V_t\) form a hyperbolic pair. They belong to the class and \([x,y]=t\). The group \(C_G(t,x,y)\) maps onto the even isometry group of their plus six-dimensional perpendicular, with 2-group kernel. Indeed an isometry fixing the two vectors lifts in \(M_t\), and both signs can be corrected by a member of \(Q_t\) since the two vectors are independent. Two independent rotations occur in the six-space by taking two anisotropic planes and a hyperbolic plane. Thus a plane \(D\) at three occurs in \(C_G(t,x,y)\), lifting by a Sylow subgroup of its preimage.

  Every 3-plane in \(M_x\) extends to a triple there. A Sylow 3-subgroup maps isomorphically to a Sylow subgroup of \(\Omega_8^+(2)\) under the projection with 2-group kernel. In the latter take the four coordinate rotations and a cyclic permutation of three coordinates. This has order \(3^5\), the full 3-part by the hyperbolic-basis count. If the plane lies in the four-space of rotations it extends there. Otherwise a member of the plane outside the rotations centralizes the two-space of rotations constant on its three permuted coordinates. Together these generate a triple containing the plane, since the intersection of the plane with the rotations is central in the plane. Applying this at both \(x\) and \(y\) supplies triples through \(D\). These give a common component by a single edge or equality.

This proves the asserted failure at three on every row. The proof at width four uses only the local conclusions through Parity. It is independent of the large fixed Conway calculations.

## 7. Arithmetic and fixed data

For the varying tables use [Residual §3](Residual.md), the induction bounds in [Width §7](../../B8/Width.md) and the finite graphs and sums specified in the cited arguments. All new distance and cell counts in §5 concern the fixed 72-root list. The two-point test requires only elementary triples, centralizers and products in the input table. No recognition classification of groups at smaller orders has been used.

The Conway step is a computer-assisted fixed finite proof as recorded in the earlier B8 material. The actual 45 relations are those of the [pinned eight-generator presentation](https://github.com/TauCetiProject/TauCeti/blob/8da081f38942c3b2b4930ac863f772106d6ef9d8/TauCeti/GroupTheory/SpecificGroups/CFSG/Sporadic/Conway/One.lean). For the paper implication the fixed matrix input can be taken directly from [co1.json](../../B8/co1.json), with the operations specified in [Co1Model §1](../../B8/Co1Model.md). Its provenance in a native group file is unnecessary to the isomorphism with the presentation, which follows from the two order bounds and the checked relations. The required calculations, in addition to the elementary arithmetic printed in those notes, are as follows.

| Calculation | Needed conclusion |
|---|---|
| Co1Model §§1–2 | The 45 identities and recovery of the seeds. The five orbit lower bounds multiply to \(4157776806543360000\). The auxiliary closed paths, subgroup blocks and five coset bounds multiply in the order chain to the same number. |
| Co1Model §§3–4 | Primitivity, the normal 512-group and its quotient action, and the fixed-space count bounding the entire involution centralizer at \(89181388800\). |
| Recognition §1 | The 8292375 frame labels, 135 flags at a point, 759 points at a frame, rank and centralizer counts identifying the elementary frame and its local data. |
| Recognition §§3–4 | Explicit incidences for all short fillings and generation of the graph of the full point stabilizer via the lower bound \(34560\cdot15360\cdot168=89181388800\). |
| Recognition §5 | With the last identity omitted, 196560 surviving labels at the final level, giving the bound \(2|S|\) on the paired group. |

The previous finite calculations are preserved with the data in [co1_checks.mjs](../../B8/co1_checks.mjs) and [frame_checks.mjs](../../B8/frame_checks.mjs). This consolidation checks the uses and the proof invariants and does not report a fresh execution of those enumerations. The full signed paths are proved to exist by the context and merge induction of Certificate §§1–4. In particular the order bound with 44 identities suffices only for the projection argument. The paths use the 45-identity calculation and the smaller order bound. No list of \(16|S|\) signed transitions or numerical tag-three record for a numbered input table is claimed here.

Principal SHA-256 records are listed below.

| Input | SHA-256 |
|---|---|
| Residual.md | 5DA53485ABF82FCA168E6FBE76D243450FD539AAA14046228DC22C0531B2B6FF |
| B8/HigherCenter.md | 6958ADF704BEE9EB202126B91F2C5BFBDF700806BFF83931BAEFB25FFA60A25D |
| B8/CenterFour.md | B3E8AF014B607B6EC856868CC56FAE433A3B1D07B60C99BE1E0289524944C451 |
| B8/Width.md | 46D9F793113B899E4C72869A5F1097610DE848936B49D8706E80FBA810ED419A |
| B8/WeakUnitary.md | BB0ADC69DF66566BE5D5BE3E22867B6387A04427E2CD1F4396BAC91C5737ED08 |
| B8/UnitGraph.md | BF6A4F478499811F79BE2A1ACED7DEDE10E8FE06C46DBEB77F298CF4C8EC9FDE |
| B8/Saturated.md | A25593E3FA6DF1C200EEB318D2736ABE0B6A4337191895A1F2EAE79475FFAE76 |
| B8/Co1Model.md | CD9324A224DCAC9D5359E9EF6FD42828665724B4C2C5EDA1D147A24DEF315BB9 |
| B8/Recognition.md | DC63706303430E0BF1444C537A96EF97F55D932F4ADC787C443213B18A1C713D |
| B8/Certificate.md | 93E528460CC7402AF412D6CE4AD17C6A8A9B1C86C4DB0DBA3D849F99E054894F |
| B8/co1.json | 8D9C58EF36AA89A20AFC96951C50D2ABD04D7BD7B8BF053323CAE021FCB0C88C |
| B8/co1_checks.mjs | 30170EFF123B813B3C5183F0983E5ACA53E8E3F03E06373F73726A24438ED692 |
| B8/frame_checks.mjs | 78EF3D878A926A4FC3787ADA11587E5D53756C5D6B39FE4A0C2D47BEBDC007C8 |
| B7/Graph.md | B5767A99366C3191D512503B5D630A7FAEE0F38B4BC323D760AF1A9E7E80E76B |

This completes the binary-witness implication. The existence of such a witness in a specified case is a separate problem. In particular the proof does not imply failure of \(W(p)\) at some \(p\in\beta_4\) in the absence of a binary witness, or that a group without one has the required standard-type configuration.

