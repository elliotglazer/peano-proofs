# The six-space and the exact local target at width sixteen

Use [Sixteen](Sixteen.md). In particular \(Q\) on \(W\) has plus type, the multiplicity space for the Clifford operators has dimension two with one parity on \(Z\), and the set
\[
                        \mathcal A=\mathcal T\cap D_v
\]
spans \(D_v\) and has 651 members. We use additive notation on this fifteen-dimensional elementary group. Let \(L\lhd\Gamma\) be the simple subgroup of [Socle](Socle.md).

**Theorem.** We have \(\Gamma=L\), and the exact centralizer data are
\[
    F^*(C_\Gamma(t))=N,\qquad |N|=2^{17},\qquad
            C_\Gamma(t)/N\simeq S_3\times\Omega^+_8(2).                \tag{1}
\]
Here \(N\) is extraspecial of plus type. The point stabilizer \(\Gamma_v\) acts on \(D_v\) through \(\mathrm{GL}_6(2)\) with kernel \(D_v\). In suitable binary coordinates \(D_v=\bigwedge^2 A\) for a six-space \(A\), with its natural action, and \(\mathcal A\) consists of all nonzero decomposable bivectors. The cubic \(f_v\) is the Pfaffian in these coordinates.

## 1. The local additive geometry

For the member \(t\in\mathcal A\) we know exactly which other members \(p\) have \(t+p\in\mathcal A\). These are the 90 members of \(\mathcal A\cap K_v-\{t\}\). Indeed both lifts occur at every contributing noncentral image inside \(K_v\). Outside \(K_v\), the two lifts cannot both occur by [Sixteen §1](Sixteen.md). The action of \(L_v\) on \(\mathcal A\) is transitive. Namely \(t^\Gamma=t^L\) by Socle, and the group \(R_s\) used to adjust a conjugator at \(s\) is contained in \(L\). Thus the same description applies at every member.

Modulo \(t\), the 45 images just described are the nonzero rank-one tensors of a four-space with a two-space. Here is the identification. The two vacuum coefficients in Sixteen have the same parity, and \(K_v/\langle t\rangle=\ker(A_v|_Z)\) consists of the four monomial positions of that parity missing the bit of \(v=e_4\), each with two coefficient coordinates. The even products used in \(R\) act identically on the two coefficient copies. In each fixed coefficient line all fifteen nonzero members have maximal singular annihilator. Indeed each of the fifteen maximal singular spaces of the correct family through \(v\) is reached from one by an even change of basis fixing \(v\). It gives one vector in each coefficient line, by the common-kernel computation in PureSpinors §2. The spaces are distinct and such a vector determines its annihilator. These 45 elements already exhaust the possible images.

Call a subspace marked if every nonzero vector in it belongs to \(\mathcal A\). A marked subspace through \(t\) lies in \(K_v\), and modulo \(t\) it is a subspace of rank-one tensors and zero. Any such subspace consists of tensors with one fixed factor. Indeed a pair having independent factors on both sides has rank-two sum. Once two distinct tensors share the first factor but have different second factors, every further one must share the same first factor. The analogous statement holds with the factors interchanged. Conversely every such subspace lifts in full to a marked subspace.

The maximal marked subspaces through \(t\) therefore consist of three of dimension five and fifteen of dimension three. Call the first ones stars and the second ones planes. Distinct stars through \(t\) have intersection precisely \(\langle t\rangle\), and each plane there meets every such star in dimension two. The assertions hold at every member of \(\mathcal A\) by transitivity.

## 2. Constructing the six-space

There are \(651\cdot3/31=63\) stars. Each \(p\in\mathcal A\) lies in a triple of stars. Any two distinct stars lie together in at most one triple by the intersection assertion. Since \(651\cdot3=\binom{63}{2}\), every pair is in exactly one. Regard the triples as lines on the stars.

A plane as defined in §1 has seven nonzero vectors. Any star containing one of them meets the plane in dimension two. Thus it contains three of those vectors, and there are \(7\cdot3/3=7\) stars meeting the plane nontrivially. The seven triples coming from the plane account for all \(\binom72\) pairs of these seven stars. They give the binary projective plane. For clarity its incidence structure is forced. Take three stars not on a line and label them by the three unit vectors of \(\mathbf F_2^3\). Label the third star on each pair by the sum. The last star must complete the pairs of a unit vector with the sum of the other two, since all their other possible partners have been used. The remaining triple consists of the three pair sums. Thus the sum labels are consistent.

Every triple of stars \(B_1,B_2,B_3\) not on a line belongs to such a plane. Let \(p,q,r\) be the nonzero intersection vectors at pairs \(12,13,23\), respectively. These are distinct and \(p+q,p+r,q+r\in\mathcal A\) by membership of each pair in a star. The vector \(r\) cannot lie in \(B_1\), since it belongs to \(B_2\) and differs from \(p\). In particular \(p,q,r\) are independent. In the tensor coordinates of §1 at \(p\), the images of \(q,r\) have different two-space factors, since \(B_1,B_2\) are different stars. They must have the same four-space factor. To see this, \(q+r\) belongs to \(K_v(p)\), the eight-dimensional tensor space with its central line restored at \(p\), and is marked. Every marked vector there outside \(\langle p\rangle\) has rank-one image by §1. It follows that \(p,q,r\) span precisely a plane.

Adjoin zero to the 63 stars. Add two distinct nonzero elements by taking the third member of their line, and give every element square zero under addition. Associativity holds for every triple by the plane description just proved, with repeated elements and a single line checked inside a binary two-space. Thus these are the elements of a six-dimensional binary vector space \(A\).

For distinct nonzero \(B_1,B_2\in A\) let \(b(B_1,B_2)\) be their nonzero intersection vector in \(D_v\), and use zero on dependent pairs. This function is alternating bilinear. For three independent stars \(B_1,B_2,B_3\) use the plane above. Its intersection with \(B_1\) has nonzero vectors \(p,q,p+q\). The first two correspond to the lines of \(B_1\) with \(B_2,B_3\). The third corresponds to its line with \(B_2+B_3\) by the binary plane labels. This gives additivity, and for dependent triples it follows from the definition on one line. Symmetry gives both arguments. Hence
\[
                      \bigwedge\nolimits^2 A\ \longrightarrow D_v,
                      \qquad u\wedge z\longmapsto b(u,z)
\]
is an isomorphism, since its image contains the spanning set \(\mathcal A\) and both dimensions are fifteen. The construction is equivariant under the full induced action of \(\Gamma_v\).

## 3. The stabilizer has no additional kernel

An element centralizing \(D_v\) centralizes \(t\) and fixes \(v\), the unique nonzero fixed vector of \(D_v\) on \(V\). Its action on \(W\) centralizes the group of all orthogonal additions at \(v\). The centralizer of that addition group in the point stabilizer of \(O(W,Q)\) is the addition group itself. Indeed conjugating the additions transports the parameter by the action on \(v^{\perp_\beta}/\langle v\rangle\), so the centralizer acts trivially there. Such an isometry is an addition as seen by writing its image on a singular dual and then using preservation of the pairings. We can therefore multiply by a member of \(D_v\) and assume that the element fixes \(W\) pointwise.

It now commutes with every Clifford operator on \(Z\oplus U\) and fixes \(K_v/\langle t\rangle\) pointwise. In the monomial basis the commuting maps act only on the two coefficient coordinates, with the same action in each position, by the Clifford matrix units. One monomial position in this kernel already has both coefficient directions, so the action is trivial. By Clifford (8) the element belongs to \(N\). There the centralizer of \(K_v\) is exactly \(K_v\) by maximal isotropy for the commutator form. This proves
\[
                             C_\Gamma(D_v)=D_v .                       \tag{2}
\]
By the star construction the kernel of \(\Gamma_v\) on \(A\) fixes every member of \(\mathcal A\), hence centralizes \(D_v\). Conversely \(D_v\) acts trivially on \(A\). In particular \(L_v/D_v\) embeds in \(\mathrm{GL}(A)\), since \(D_v\le R\le L\).

## 4. The index

Put \(h=[C_L(t):R]\), a divisor of six by SharedCentralizer and Socle. There are 135 points of \(I_t\), from the plus eight-space count \(15\cdot9\). The group \(R\) is transitive on them. Hence \(C_{L_v}(t)\) has order \(|N|\,|\Omega^+_8(2)|h/135\). The orbit of \(t\) in \(L_v\) has size 651 by §1. Therefore
\[
            |L_v/D_v|=\frac{651\cdot 2^{17}\cdot174182400\cdot h}
                                  {135\cdot 2^{15}}
                         =\frac{h}{6}\,|\mathrm{GL}_6(2)|.
\]
For the numbers, count hyperbolic bases as in [Six §4](Six.md) and divide by two for parity. Count ordered bases of a six-space by \(\prod_{j=0}^5(64-2^j)\).

There is no proper subgroup of index at most six in \(\mathrm{GL}_6(2)\). This group is simple by the same elementary primitivity argument as [Socle §1](Socle.md). It acts faithfully and doubly transitively on the nonzero vectors. The group of all additions at one vector is abelian and normal in its stabilizer, and the conjugates generate by row reduction. Every elementary addition is a commutator of two elementary additions using a third index, so the full group is perfect. A nontrivial normal subgroup would be transitive and leave abelian quotient, proving simplicity. An action on at most six cosets of a proper subgroup would now embed the group into \(S_6\), impossible by its order.

Thus \(h=6\), \(C_L(t)=C_\Gamma(t)\), and \(\Gamma=L\) by Socle. SharedCentralizer §3 gives \(C_\Gamma(t)/N=(K/N)\times(R/N)\) with \(K/N\) embedded in \(\mathrm{GL}_2(2)\), since both copies have the same parity. Its order is six and hence it is all of \(S_3\). The quotient has no normal 2-subgroup, so \(N=O_2(C_\Gamma(t))\), and its self-centralization gives \(F^*(C_\Gamma(t))=N\) by the characteristic-two criterion of v2. This proves (1).

## 5. The cubic

The group on \(D_v=\bigwedge^2 A\) is now the full induced linear group. Any nonzero alternating trilinear invariant there equals the coefficient of a chosen volume element in the exterior product of the three bivectors. Indeed take a basis of \(A\) and write its decomposable basis bivectors by their two indices. If a triple omits any index, choose an index occurring just once and replace its basis vector by its sum with a missing one. Invariance and trilinearity give zero on the modified triple with the index replaced by the missing one, so also on the original triple by permutation. If there is no index occurring once and the three pairs are distinct, they must be the three edges of a triangle. Take one edge and replace one endpoint of that edge alone by a fresh index to form a new triple. The fresh index occurs just once. Applying the linear shear adding the original endpoint to the fresh basis vector in the new triple shows that the triangle value is zero. Repeated pairs give zero by alternation. All triples covering the six indices are matchings, with one common value by permutation. By Shears the invariant \(\tau_v\) is nonzero, proving the assertion.

In coordinates \(a_{ij}\) of a bivector, its Pfaffian is the sum of \(\prod a_{ij}\) over the fifteen perfect matchings. It is invariant since its square is the alternating determinant and basis changes have determinant one. Its third polarization is precisely the volume pairing just described. The difference from \(f_v\) is consequently an invariant binary polynomial function of degree at most two, vanishing at zero. Its alternating polar form is zero. Indeed on two distinct basis pairs at least one index occurs once, so the missing-index argument above applies. Thus the difference is linear, and another application to one pair gives zero. This proves the cubic identification.

## 6. Checks and boundaries

The marked planes and stars are defined by addition inside the actual point subgroup. The count of 63 stars first gives a system of triples, whose associativity still requires the plane argument. The kernel calculation acts on both Clifford summands and does not assume that a point stabilizer of a permutation group has faithful local action. The index uses \(L_v\), not just \(\Gamma_v\), so the conclusion includes simplicity.

The inputs are [Sixteen](Sixteen.md), SHA-256 **9D3286450D13335CF527BEEA478F7F0FD4246852BD2939A3F5516B5454E69205**, [Socle](Socle.md), **B8ADD02F12C845A1A3C67353DB7ABFE19532AC3180656E17C133F76410CB43A3**, and [SharedCentralizer](SharedCentralizer.md), **A9AB43DCC31B88A4F5B0E0CCFBC5BC9C05B6625C1584D23B89FF4054DEF7BA0B**. This supplies the exact abstract local data at width sixteen in [the source conclusion](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Milestones/CL_LIT_Timmesfeld_1978_large_extraspecial.lean#L483-L493). The subsequent ambient \(E_7(2)\) identification and v2 table comparison are separate steps.
