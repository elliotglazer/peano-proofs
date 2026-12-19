# Equal fields of characteristic at least five

**Theorem.** In [07-tori](07-tori.md) suppose \(q=r=p^f\ge5\), \(p\ge5\). Then the ambient group is the native \(G_2(q)\) of [v2, lines 4199–4258](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/releases/cfsg-v2.0.0/cfsg.tex#L4199-L4258).

Write \(F=\mathbb F_q\). The split type of four-group has \(a=b=q-1\), the nonsplit type \(a=b=q+1\). The two families of components can be interchanged throughout. The first calculation below applies also when \(p=3,\ q\ge9\).

## 1. The centralizer of a root

Take a split \(E=\{1,i,j,k\}\) and either of the two translation groups \(U\) of \(K_i\) relative to \(V_i\). Each of the other letters \(j,k\) acts at \(K_i\) as the projective involution in the split torus, so inverts \(U\). Set \(C=C_G(U),\ O=O(C)\). The proof of [08-parameters, §1](08-parameters.md) up to the inclusions using its equation (2) works without a plane subgroup. We have
\[
 \begin{split}
    C&=O\cdot C_{H_i}(U),\qquad [i,C]\le O,\qquad C_O(i)=U\le Z(C),\\
    O/U&\cong B_j\times B_k,\qquad B_l=C_O(l)\quad(l=j,k).
 \end{split}                                                       \tag{1}
\]
The groups \(B_l\) are abelian of odd order and inverted by \(i\). An interchange in \(J_i\) switches them. In particular \(O'= [O,O]\le U\).

Each \(B_l\) lies in \(J_lK_l\), since inversion by \(i\) puts it in \(H_l'\). It lifts uniquely through the diagonal kernel of order two to an odd group in the direct product, as in 08-parameters. Its two projections are abelian, inverted by \(i\), and normalized by the full projective split torus on the respective factors. Indeed \(T\) normalizes \(U\) and centralizes \(E\).

Every nontrivial projection is a full translation group. To see this, a nontrivial semisimple element in a projection would give a pair of eigenlines for that abelian projection, preserved as a pair by the full projective torus. If \(q>5\), a squared generator of the torus has order greater than two. It fixes each line, so its generator also fixes each by eigenvalue ratio. If \(q=5\), the involution \(i\) acts as the square of the torus generator and therefore itself fixes each line. In both cases \(i\) centralizes the abelian projection, impossible. This leaves unipotents and a unique fixed line. The full torus makes the additive subgroup on this line a full root group. The lifted subgroup is the product of its two projections. Indeed \(R_l\) acts by all squares on its own translation group and trivially on the other. Since there is a nonidentity square in \(F^\times\), taking differences isolates every element of the first projection. The same holds for \(V_l\).

Consequently, for either family and either choice of \(U\), \(O/U\) has prime-field dimension \(0,2f\) or \(4f\). This follows also at \(p=3\). There is a useful symmetry for the two families. If the full \(J_j\)-projection occurs for \(U\le K_i\), some root of \(J_j\) commutes with \(U\). Transporting by the six permutations of \(E^\#\) and interchanging the two directions of a root by its own rank-one Weyl element shows that for any specified root of \(J_i\), at least one of the two roots in \(K_j\) centralizes it, and likewise at \(K_k\). All these conjugations preserve the aligned torus \(T\). For a fixed root and a fixed different label both choices in the opposite family cannot commute with that root. They would generate the full special linear factor, whose central involution inverts the specified root. The centralizing choice lies in the odd subgroup \(O\) for the specified root by the first line of (1) with the appropriate letters and family, since it is inverted by the corresponding central involution.

## 2. The order-three test

Assume now \(p\ge5\). Pick the type of four-group \(E_*\) for which \(3\mid a=b\). At this early step we allow either sign. Its torus \(T_*\) has a subgroup \(A\) of all elements killed by three, of order nine, by the direct product \(R_i\times V_k\) in 09-triality, §1. An interchange in \(J_i\) inverts \(R_i\) and fixes \(V_i\) pointwise. Its action on \(A\) has as its two eigenspaces the subgroups of order three in \(R_i,V_i\), since these meet trivially. Modulo the torus the three interchanges from the \(J\)-family generate the permutation group \(S_3\), by their conjugations as in [09-triality, §1](09-triality.md). The three-cycle thus acts on \(A\) with nonzero fixed space in characteristic three. This space is invariant under the interchange, which inverts the three-cycle in the permutation group. Hence it contains an eigenline of this interchange. Transport by the cycle puts the same subgroup of order three in all three tori of one family.

Name that family \(J\), so \(W=\bigcap R_l\ne1\). By 07-tori, Proposition 2, the group \(L=\langle K_l:l\in E_*^\#\rangle\) centralizes \(W\), with odd center and quotient
\[
                         L/Z(L)={\rm PSL}_3(q)
                           \quad\text{or}\quad {\rm PSU}_3(q)
\]
according to the chosen sign. Its image of \(K_i\) is the special linear group on the other two coordinates, in the unitary case realized in a hyperbolic basis. In either group there is a subgroup \(\bar P\) of order \(q^3\) with center and derived group the image of a root \(U\le K_i\), such that \(i\) inverts \(\bar P/\bar U\).

Here are explicit matrices. In the linear case put the coordinate of \(i\) in the middle and the other two first and last, so \(i\) acts by signs \(-,+,-\). Take the upper unitriangular group. In the unitary case choose an isotropic pair in the complementary plane with pairing one, and normalize the perpendicular line to length one. Such a pair is obtained by solving the norm equation with value \(-1\) in an orthogonal basis, choosing a dual vector and subtracting half its norm times the first. In that order with the perpendicular line in the middle the form has antidiagonal ones. Use
\[
 \begin{pmatrix}1&-\bar a&b\\0&1&a\\0&0&1\end{pmatrix},
 \qquad a,b\in\mathbb F_{q^2},\qquad b+\bar b=-a\bar a,
\]
where a bar on a field element means \(q\)-power. The commutator values in the top right are \(\bar c a-\bar a c\), filling the trace-zero line by taking \(a=1\). In each case the center is exactly the top-right subgroup and the order and inversion assertions follow by multiplication. The top-right subgroup in the unitary plane is a full Sylow \(p\)-subgroup of its \({\rm SL}_2(q)\) and hence a root subgroup by conjugacy there. All these matrices inject into their projective images by unitriangularity.

Take the preimage \(P_*\) of \(\bar P\) in \(L\). It centralizes \(U\). Indeed all commutators with \(U\) lie in the central kernel, so the commutator against each fixed \(u\in U\) is a homomorphism on \(P_*\), trivial on \(U Z(L)\). Conjugation by \(i\) fixes these values yet inverts the quotient. Oddness gives triviality. Choose the split \(E\) used in §1 so that the given \(U\) is a root relative to the split torus there. This is possible by taking any split \(E\) through \(i\) and conjugating in \(K_i\) by Sylow conjugacy.

It follows that
\[
              [P_*,i]\le O,\qquad [P_*,i]\le C_G(W).
\]
Its image covers \(\bar P/\bar U\), since inversion on that odd abelian group gives all squares. Its commutators therefore cover \(\bar U\), and \(O'\le U\) with \(U\) mapping injectively. Thus
\[
                     O'=U,\qquad C_{O/U}(W)\ne1 .                   \tag{2}
\]
The test works even when \(E_*\) is nonsplit. The two different choices of four-group are used only at the common letter \(i\).

## 3. The module and the choice of endpoints

The module \(O/U\) for \(J_i\) has central action minus one by (1). The proof of 08-parameters, §4 bounds every simple factor by the orbit calculation \(f D^c/c\) for \(c\) odd and \(D\) even. In dimensions at most \(4f\) its possibilities are the natural module with prime-field dimension \(2f\), the threefold tensor orbit with dimension \(8f/3\), and a single-digit \(3\) module of dimension \(4f\). To check the last possibility, a block of product four with odd digit sum has a single digit three, since two digits one have even sum. Multiplicity is counted in the orbit calculation, so two natural factors are also possible in dimension \(4f\). A threefold tensor orbit cannot reach either allowed dimension in §1, even with additional constituents, since the remaining dimension would be \(4f/3<2f\).

The natural module has no fixed point of an order-three subgroup of \(J_i\). Indeed an element of determinant one and order three with a fixed vector would be unipotent, impossible for \(p\ne3\). The same holds for a module with just natural factors by restriction along the composition series. This contradicts (2), using the order-three element of \(W\). Consequently \(O/U\) has dimension \(4f\) and is the prime-field module underlying
\[
                            \operatorname{Sym}^3 F^2.              \tag{3}
\]
This identification uses the scalar descent of 08-parameters, §4 or the intertwiner argument of 09-triality, §2. The radical \(O\) has class two and exponent \(p\), by the generating groups of §1 and the class-two formula. The alternating commutator on \(O/U\) has zero radical by irreducibility and (2).

In the split four-group we may now write
\[
     U_0=U,\quad B_j=X_j\times U_1,\quad B_k=X_k\times U_2,
       \qquad X_l\le J_l,\quad U_1\le K_j,\quad U_2\le K_k .
\]
Each factor is a full root group. We determine which of them gives an endpoint of (3) without distinguishing exponents that may coincide on a small torus.

The interchange in \(J_i\) takes \(U_1\) to \(U_2\) and \(X_j\) to \(X_k\). Both kinds of same-family commutators \([U_1,U_2]\) and \([X_j,X_k]\) will now be determined. First, cross commutation occurs for the two families at different labels by §1. Fix one of the two roots \(X_i\) at \(J_i\). Among the two root groups at \(K_j\), exactly one centralizes \(X_i\), and likewise at \(K_k\). If neither \(U_1\) nor \(U_2\) centralizes it, both their opposites do. The following argument establishes the needed nontriviality of \([U_1,U_2]\) before using that observation.

Choose coordinates with \(R_i\) diagonal, \(f_l=e_+^l e_-^{3-l}\) in (3). By the canonical additive construction in 09-triality, §2 the action on \(O\) is linear on (3), trivial on \(U_0\), with group law determined by its alternating commutator. This pairing can be taken to be
\[
             B(f_3,f_0)=1,\quad B(f_1,f_2)=1/3,                   \tag{4}
\]
extended \(F\)-bilinearly and alternatingly, all other pairs of distinct basis vectors giving zero apart from the reversed ones. Indeed this is the product determinant pairing of three natural factors on the subspace of symmetric tensors. Identify a monomial with the average of its different tensor positions, justified since \(p\ge5\). The equalities (4) follow by pairing complementary positions. The form is invariant and nondegenerate. As in 09-triality, §2, after extending scalars the \(f\) different absolute constituents are distinct and self-dual, giving exactly \(f\) independent prime-field-valued forms. Thus the actual commutator is (4) followed by a prime-field linear map \(F\to U_0\), onto by (2). Use the resulting isomorphism as coordinate.

Every member of \(T\) acts on (3) by a scalar times the symmetric cube of a diagonal matrix. It normalizes \(U_0\) and hence \(O\), fixes \(i\) and induces an inner or diagonal projective automorphism on \(J_i\) represented by a diagonal matrix by 07-tori. Removing the symmetric cube of that matrix leaves a member of the commutant. This commutant is exactly the scalars \(F\), since it contains them and has prime-field dimension \(f\) by the same absolute constituents. In particular \(j\) acts by the parity \((-1)^l\) or its negative on \(f_l\), since its projective action on \(J_i\) is represented by \({\rm diag}(-1,1)\). Thus \(B_j\) is one of the two parity spaces and \(B_k\) the other.

If \(q>5\), every nonzero \(R_i\)-invariant prime-field subspace of either parity space contains a pure coordinate vector. The two coordinates in a parity space have exponents \(3,-1\) or \(1,-3\) under \(R_i\). Their simple prime-field constituents are inequivalent, since \(3\not\equiv-p^a\bmod(q-1)\) for \(0\le a<f\). Indeed \(3+p^a<q-1\) in this range for \(q>5,\ p\ge5\). Each coordinate is simple since the subgroup of cubes has size at least \((q-1)/3>\sqrt q-1\) for these \(q\), or because there is no proper subfield in prime degree one. A subgroup of this order cannot be in a proper subfield, and its additive span is a subfield. These facts prove the assertion by the two inequivalent simple summands. Take such a vector in \(U_1\) and apply the interchange \(s\) from \(J_i\) to obtain the complementary coordinate in \(U_2\). By (4) they have nonzero commutator.

When \(q=5\), for a nonzero vector \(x=a f_3+b f_1\) the value \(B(x,sx)\) is \(-a^2-b^2/3\) with the rank-one interchange of 09-triality. On the other parity space the same formula holds with \(a,b\) on \(f_0,f_2\). This is never zero since \(-3\) is a nonsquare modulo five. This treats the collision of the torus exponents, and proves \([U_1,U_2]\ne1\) also at this boundary.

Return to \(X_i\) and the two opposed choices centralizing it. A simultaneous inversion of the torus at \(E\) is given by the product of the interchanges in \(J_i,K_i\), as in 09-triality, §1. It transports \(U_1,U_2,U_0\) to their respective opposites. Thus the two opposite groups to \(U_1,U_2\) have a nontrivial commutator inside the opposite of \(U_0\), since (1)–(2) put \([U_1,U_2]\) inside \(U_0\). If neither \(U_1\) nor \(U_2\) centralized \(X_i\), then their opposites would both lie in the odd group of (1) for \(X_i\) in place of \(U\). Its derived subgroup lies in \(X_i\), which meets \(K_i\) trivially at odd order. This is impossible.

One of \(U_1,U_2\) therefore centralizes \(X_i\). Interchange the labels \(j,k\) so it is \(U_1\), and use the upper translation \(X_i\) in the basis of (3). Its fixed vectors are exactly \(F f_3\) by 08-parameters, §4 or expansion in the upper parameter. Thus \(U_1=F f_3,\ U_2=F f_0\), the latter by \(s\). Consequently \(B_j\) is the odd parity space and \(B_k\) the even one. The group \(V_k\) acts diagonally, fixes \(X_k\) pointwise and acts on \(U_2\) by all squares, a nontrivial group. Hence \(X_k=F f_2\), and \(X_j=F f_1\) by \(s\). This last argument ensures the *actual* root positions and also applies when \(q=5\).

## 4. Fixing the remaining rank-one action

Denote the additive parameters on \(X_i,X_j,X_k,U_1,U_2,U_0\) by \(a,b,c,x,y,z\), using the coordinates just found. The identities replacing (5) of 09-triality are
\[
 \begin{split}
       x_i(a)x_k(c)x_i(a)^{-1}x_k(c)^{-1}&=u_1(ac),\\
       x_j(b)x_k(c)x_j(b)^{-1}x_k(c)^{-1}&=u_0(bc/3).              \tag{5}
 \end{split}
\]
Indeed the upper translation takes \(f_2\) to \(f_2+a f_3\), and (4) gives the second formula. We also have
\([u_1(x),u_2(y)]=u_0(xy)\).

The rank-one group \(K_k\) preserves \(U_0 U_1\). To see this, the torus \(V_k\) preserves both, and \(U_2\) preserves the product by the commutator just computed. An interchange \(d\in K_k\) sends \(U_0\) into one of the two root groups of \(K_j\). That image centralizes the opposite of \(U_2\), since \(U_0\) centralizes \(U_2\). The opposite of \(U_1\) has nontrivial commutator with the opposite of \(U_2\), by simultaneous inversion. Hence \(d\) sends \(U_0\) to \(U_1\) and conversely. These elements generate \(K_k\).

On this elementary abelian product \(k\) acts by minus one. Its dimension \(2f\) over the prime field gives the natural module of \(K_k\) by the dimension and descent calculation in 08-parameters, §4. Choose natural coordinates on the two groups so \(U_2\) is upper, with diagonal torus \(V_k\). The two coordinates of \(U_0,U_1\) are indeed the two natural axes. The first is fixed by \(U_2\), and the second is interchanged with it by \(d\). The commutator identity \([u_1(x),u_2(y)]=u_0(xy)\) now aligns the coordinates with \((-z,x)\), the positive parameter \(y\) of \(U_2\) being the ordinary upper entry. In detail the three additive bijections, using \(-z\) as first coordinate, satisfy the product identity of 09-triality, §3, and so permit adjustment by a common field substitution and two coordinate scalings. Take \(d\) to be the standard interchange in these coordinates and \(l(y)\) the standard diagonal in \(K_k\). Formula (6) of that note holds unchanged.

The same proof as in §4 there, using (5) here, gives
\[
  l(y)\cdot x_i(a)=x_i(y^{-1}a),\qquad
  l(y)\cdot x_j(b)=x_j(y b),\qquad d\cdot x_i(a)=x_j(-3a).
\]
Here \(d\) fixes \(X_k\) and sends \(X_i\) to \(X_j\), since \(X_i\) centralizes \(U_1\) and only one of the two root groups of \(J_j\) centralizes \(U_0\). All torus actions are those of 09-triality with \(N(t)=t^3\). Indeed \(h(t)={\rm diag}(t,t^{-1})\) on \(J_i\) multiplies \(X_k\) by \(t\), and its multiplier on \(U_1\) is \(t^3\). The same argument using these two groups proves the two equalities of (8) there. The two reflection permutations, their squares, and the sixth power relation follow as there. The positive group \(O\rtimes X_i\) and the two factorizations with a simple root first are given by the same proofs, retaining the current symmetric cube law. Finally 09-triality, §1 gives generation by \(J_i,K_k\) in this case as well.

## 5. Comparison with the prescribed fourteen-dimensional matrices

Use the same native inputs and their scope as in [10-identification, §1](10-identification.md), now for the untwisted row with short node \(A\) numbered zero, long node \(C\) numbered one. The Cartan entries are \(C_{01}=-1,\ C_{10}=-3\). Use the exact simple coordinates of the fourteen-dimensional adjoint table from v2. The positive roots are
\[
  A,\quad C,\quad A+C,\quad 2A+C,\quad 3A+C,\quad 3A+2C ,
\]
giving the six names of 09-triality, (1) in that order. The short and long rank-one groups are genuine copies of \({\rm SL}_2(q)\), since the central involutions act nontrivially on the other simple root and the rank-one identities hold on the actual letters. The torus parameters \(h(t),l(y)\) are independent and the two reflection permutations agree with §4. The torus weights on the two simple groups are \(t^2/y,\ y^2/t^3\), so a central element in the torus is trivial. As in 10-identification, §1 the native fixed group is generated by its two rank-one groups using the cells and the root permutations, is perfect and has trivial center. Here we again use only the computations of RootMatrices, IntegralSaturation and FixedCells before any assumption of target simplicity.

The last five positive groups form the subgroup \(O\) on roots with positive \(C\)-coefficient, normalized by the first rank-one group. Its commutators lie in \(U_0\), and \([U_1,U_2]=U_0\), since \(3A+C,C\) have a two-term string with unit bracket, as in 10-identification, §2. Its exponent is \(p\). On \(O/U_0\) the short rank-one action is exactly the symmetric cube. Here are details to distinguish this from a pair of natural factors even at \(q=5\). In the rational derivatives the four root spaces \(C+lA\), \(0\le l\le3\), have torus weights \(2l-3\). The raising and lowering arrows are the adjoint string arrows, with respective coefficients \(l+1\) upward and \(4-l\) downward where present. Indeed the simple derivative acts by these very coefficients on the four weight vectors of the given adjoint array. Equivalently on the derivative lines start at a primitive derivative \(v\) for \(C\) and use the divided raising brackets
\[
                    v_l=(\operatorname{ad}E_A)^l v/l!.
\]
The lowering bracket on \(v_l\) is \((4-l)v_{l-1}\), by the rank-one bracket and weights. The upper bracket is \((l+1)v_{l+1}\). The spaces form a string since there are no further roots on the ends. These derivatives give nonzero coordinate units after reduction at \(p\ge5\). In detail, the primitive derivatives from RootMatrices, §3 each generate their integral matrix line. The iterated brackets are integral, and division by \(l!\) is allowed after localization away from \(p\). Thus our \(v_l\) are multiples of the primitive derivatives with coefficients integral at \(p\). Applying the lowering bracket \(l\) times gives the product \(3\cdot2\cdots(4-l)\) times \(v\), a unit multiple at \(p\). Hence the coefficients are units.

Conjugation on the four additive coordinates in \(O/U_0\) is the corresponding exponential of the raising or lowering bracket. Indeed over the rationals conjugate the root exponential and keep the terms of \(C\)-coefficient one. Terms from multiplying two of these have \(C\)-coefficient at least two. The same identities hold after reduction by the integral comparison, with only the factorials up through three needed for the four coordinates. Comparing \(v_l\) with \(\binom3l f_l\) identifies this action with (3). The central involution acts by inversion on these four root groups and trivially on \(U_0\). Thus the actual canonical complement and the pairing normalization of §3 apply. The two pure endpoints and two mixed coordinates agree with the indicated root groups by the normalization at \(U_1\) and the torus action on the complementary pairs. More explicitly \(U_1\) is fixed by \(X_i\), \(U_2\) is its interchange, and \(X_k\) is fixed by \(V_k\) while \(U_2\) is moved by it, giving the same separation as in §3.

The long rank-one subgroup preserves \(U_0 U_1\) and commutes with \(X_k\) by the root list. Its interchange exchanges \(U_0,U_1\) and sends \(X_i\) to \(X_j\). The coordinate change by the natural two-dimensional module in §4 therefore applies on the native side too, giving the two trace-free product identities (5), the sign \(-3a\) and the same torus actions. In particular no choice of signs on the nonsimple primitive derivative lines is required.

We have identical copies of the positive subgroup with torus, the two simple rank-one laws and the two simple changes of coordinates outside their respective simple groups. Their torus squares are \(h(-1),l(-1)\), and their product to the sixth power is one by inversion of the torus by the half turn, exactly as for triality. The paired finite calculation of 10-identification, §4 now applies with these data. Its lists of positive roots and all permutations are precisely the two lists here. The sizes of the root groups do not occur in that calculation. Thus \(G\) is the prescribed group, row 10 of v2, rank coordinate zero, prime power \(q\). The paired closure bound is now \(|G|q^{196}\). This proves the theorem.

## 6. Range of the proof

The order-three test requires one of \(q-1,q+1\) to have a factor three. The normalization (4) and the denominator in (5) require \(p\ne3\). These are separate limitations. At \(q=5\) the order-three test uses the unitary subsystem on the nonsplit four-group, while the actual positive-root construction uses the split four-group. The two-torus collision in §3 is why the direct calculation there is necessary. Nothing in the proof assumes \(q>5\) after that calculation.
