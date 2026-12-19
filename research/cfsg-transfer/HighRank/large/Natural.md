# The natural orthogonal action and the smallest core intersection

**Theorem.** Under the hypotheses of [Irreducible](Irreducible.md), \(D_v\) cannot arise from \(Q_x\cap Q_y=\langle x,y\rangle\). Equivalently \(d_v\ge1\) at every class vector. Moreover the image \(\Gamma\) cannot contain the natural \(\Omega(V)\) at any width \(w\ge5\), including plus type at width five.

The natural action here has dimension \(2w\). Smaller orthogonal groups on tensor factors require a different argument.

## 1. What a minimal intersection would give

Suppose \(d_v=0\). By [Tensor §§2–3](Tensor.md), \(D_v\) consists of all the shears \(s(v,a)\) for \(a\in v^\perp/\langle v\rangle\). Its orbit on any singular vector pairing to one with \(v\) is precisely the set of all such vectors. By irreducibility the orbit \(\mathcal O=\Gamma v\) contains one such vector, so contains all of them. If \(p\ne v\) is another nonzero singular vector perpendicular to \(v\), take a vector pairing to one with both, then add \(v\) if necessary to make it singular. The resulting \(e\) lies in \(\mathcal O\). Its full shear group \(D_e\) takes \(v\) to \(p\). Hence \(\mathcal O\) consists of all nonzero singular vectors.

For a norm-one vector \(a\), let \(\sigma_a\) denote the symmetry \(r\mapsto r+(r,a)a\). For two distinct perpendicular norm-one vectors \(a,b\),
\[
                       \sigma_a\sigma_b=s(a+b,a)\in\Gamma .
\]
For two with pairing one, insert the square of the symmetry at a norm-one vector perpendicular to both, available in the nonsingular complement. Thus \(\Omega(V)\le\Gamma\), with the definition and parity proof of [Tori §4](../../B8/Tori.md#L85-L89).

The theorem of [Orthogonal](../../B8/Orthogonal.md) excludes this unless \(w=5\) and \(V\) has plus type. We now supply that missing boundary. We assume \(\Omega(V)\le\Gamma\) directly.

## 2. The disjoint intersection test

Let \(w=5\), let \(V\) be of plus type, and suppose \(\Omega(V)\le\Gamma\). Assume there is a class member other than \(x\) in \(Q_x\). Thus all involutions of \(Q_x\) are in \(\mathcal X=x^G\), by transitivity on nonzero singular vectors and conjugacy of their two lifts. The argument of [Orthogonal §1](../../B8/Orthogonal.md) also gives the following facts for a distinct pair \(x,a\in\mathcal X\) with \(a\in Q_x\). These facts precede its use of the restriction on width and sign.

* The intersection \(Q_x\cap Q_a\) is \(\langle x,a\rangle\). The image of \(C_{Q_a}(x)\) at \(x\) is the full group of shears at \(a\langle x\rangle\).
* The parameter map from \(C_{Q_a}(x)/\langle x,a\rangle\) to the perpendicular of \(a\langle x\rangle\) modulo its line is an isometry, and the reversed map is its inverse. The two commutator coefficients in \(\langle x,a\rangle\) coincide, by (1) there.

Indeed these assertions use only irreducibility of the residual natural even orthogonal action, and that its commuting invertible maps are trivial. In dimension eight both follow from the full shear groups at every singular vector as in that proof. In particular, for a class involution \(y\) commuting with \(x\) outside \(Q_x\), a nontrivial intersection \(Q_x\cap Q_y\) forces rank two and **zero sign** at \(x\). For choose \(1\ne a\) in the intersection. Its square is in the two distinct centers, so \(a\) is an involution and belongs to the class. Then \(x,y\in Q_a\) by mutuality. The vector of \(y\) in the residual space at \(a\) is nonzero singular. Its image at \(x\) is a shear on a totally singular plane. Every lift in \(Q_x\) over the perpendicular of that plane has both commutator coefficients zero by the preceding formula. This is the zero sign in [Fusion §1](../../B8/Fusion.md).

We must show that
\[
        Q_x\cap Q_y=1,\quad y\in\mathcal X\cap C_G(x)
                  \quad\Longrightarrow\quad
                       \operatorname{rank}(\pi_x(y)-I)>4 .               \tag{1}
\]
Use the notation of [Mutual §3](../../B8/Mutual.md). Let
\[
 \tau=\pi_x(y),\quad W=(\tau-I)V,\quad r=\dim W,\quad F=W^\perp,\quad
 T=C_{Q_x}(y)/\langle x\rangle=\ker(\lambda:F\to\mathbf F_2).
\]
Use primes for the reversed data. Put \(A_x=C_{Q_x}(y)\), \(A_y=C_{Q_y}(x)\). Disjointness gives \([A_x,A_y]=1\), and both opposite projections are injective. The sign satisfies \(\lambda|_W=q|_W\). Assume \(r\le4\).

If \(\lambda=0\), \(T=F\) has positive polar rank \(2(5-r)\). Thus \(A_x\) is nonabelian with derived group \(\langle x\rangle\), whereas \(A_y\) is elementary by the first part of [Mutual §1](../../B8/Mutual.md), since \(W\le T\). Reversing, \(W'\not\le T'\) because \(A_x\) is nonabelian. Then \(T'\) maps onto \(F'/W'\). Its total singularity forces that nonsingular quotient to be zero, so \(r'=5\). But \(\pi_y(x)\) is a derived element of \(\pi_y(A_x)\), contradicting the rank parity homomorphism of Tori §4.

Suppose \(\lambda\ne0\) and \(T\) is not totally singular. Then \(A_x\) is not elementary, so \(W'\not\le T'\), in particular \(\lambda'\ne0\). The signs give the two transpositions on \(x,y,xy\), making all pairwise core intersections trivial and the two orders \(|A_x|,|A_y|\) equal. We also have \(W\not\le T\) by symmetry. Choose \(a\in Q_x\) over a vector in \(W\) of sign one. It centralizes \(A_x\) since \(T\le W^\perp\) and interchanges \(y,xy\). The map
\[
                        A_y\longrightarrow Z(A_x),\qquad b\mapsto b^{-1}b^a
\]
is well defined. Its values lie in \(Q_x\) by normality, centralize \(x,y\) since \(a\) normalizes their four-group, and centralize \(A_x\) by disjointness and the choice of \(a\). Equality of two values forces \(bc^{-1}=(bc^{-1})^a\in Q_y\cap Q_{xy}=1\). Thus \(A_x\) is abelian. This contradicts the positive polar rank of \(F/W\), onto which \(T\) maps as \(W\not\le T\).

Consequently in every putative exception \(T\) is totally singular, \(\lambda\ne0\), and
\[
                         r=4,\quad \dim T=5,\quad W\le T .               \tag{2}
\]
Indeed \(\dim T=9-r\le5\), and \(W=F^\perp\le T^\perp=T\). This already proves (1) for \(r\le3\). Combined with the first paragraph of this section it gives the zero-sign conclusion for every commuting class member of rank two, without any use of the following argument at rank four.

## 3. The rank-four exception

In (2), \(A_x\) is elementary of order \(2^6\), and \(A_y\) is elementary by Mutual §1. If \(\lambda'=0\), \(T'=F'\) is totally singular, hence \(r'=5\). Then \(W'=F'\) is totally singular. This is impossible in odd rank because
\[
           d'((\tau'-I)p,(\tau'-I)q)=((\tau'-I)p,q)
\]
is nonsingular and alternating on \(W'\). Indeed the kernel of \(\tau'-I\) is the perpendicular of its image, and \(((\tau'-I)p,p)=q_{V_y}((\tau'-I)p)\). Thus \(\lambda'\ne0\). The two transpositions now give \(|A_y|=|A_x|=2^6\).

Let \(C=C_G(x,y)\) and \(J=\pi_x(A_y)\). This is an elementary group of rank six, normalized by \(\pi_x(C)\). It fixes \(T\) pointwise. The pointwise stabilizer of a maximal singular five-space \(T=T^\perp\) acts by alternating maps \(V/T=T^*\to T\) added to the identity. In the decomposition into \(T\) and a dual singular space, preservation of the norm is exactly vanishing of the diagonal of the associated symmetric matrix. Identify this additive space with \(\Lambda^2T\), in which \(a\wedge b\) means the map \(p\mapsto(p,a)b+(p,b)a\). Thus \(J\) is a six-dimensional subspace of \(\Lambda^2T\), with the natural action of the stabilizer on \(T\).

Write \(T=W\oplus\langle z\rangle\) and take a dual singular space. On \(W\) use the nonsingular alternating form
\[
                  d((\tau-I)p,(\tau-I)q)=((\tau-I)p,q)
\]
as above, alternating since \(W\le T\). The subgroup \(\pi_x(C)\) contains the following actions on \(T\):

1. the full symplectic group of \((W,d)\), fixing \(z\),
2. all maps fixing \(W\) pointwise and replacing \(z\) by \(z+b\), \(b\in W\).

For the lifting assertion, extend each map contragrediently to the dual singular space. It has even difference rank, hence is in \(\Omega(V)\le\Gamma\). It centralizes \(\tau\), since \(\tau-I\) has image \(W\) and is characterized by \(d((\tau-I)p,w)=(p,w)\) for every \(w\in W\). It preserves the sign on \(F\) because it preserves \(T\), its kernel. Choose a lift \(m\in M_x\). Then \(y^m=y b_0\) with \(b_0\in Q_x\) whose vector is in \(F^\perp=W\) by the equality of signs. Conjugates \(y^a\) for \(a\in Q_x\) realize every such difference vector by definition of \(W\). They also realize both lifts for each vector because \(y\) and \(xy\) are conjugate by the nonzero sign. Thus \(m\) can be adjusted by \(Q_x\) to centralize \(y\), as required.

We claim \(J=\Lambda^2 W\). Otherwise there is an element \(z\wedge a+b_1\) of \(J\) with \(0\ne a\in W\), \(b_1\in\Lambda^2 W\). Applying the second family and subtracting shows \(b\wedge a\in J\) for all \(b\in W\). The first family is transitive on \(W^\#\) by completing symplectic pairs. Hence \(J\) contains all of \(\Lambda^2 W\) and an additional vector, contradicting its dimension six. This proves the claim.

Choose a basis of \(W\) and the six corresponding basic wedges. The six elements in \(A_y\) above these wedges generate \(A_y\) by injectivity. They are involutions in \(Q_y\), so belong to \(\mathcal X\). They have rank two at \(x\), hence have zero sign by §2. Each therefore centralizes the full inverse image in \(Q_x\) of \(F=W^\perp\), contained in the perpendicular of its difference plane. Their product subgroup does too. But \(y\in A_y\), contradicting \(\lambda\ne0\). This finishes the proof of (1).

## 4. Conclusion and checks

The only use of the width-five sign restriction in [Orthogonal §§2–4](../../B8/Orthogonal.md) was its appeal to the disjoint-intersection bound. With (1) proved here, that argument applies unchanged. Namely the subgroup \(J_x(W_4)\) built there over a totally singular four-space has order \(2^{11}\) and is elementary abelian, and its normalizer has an orbit of \(31+35\cdot8=311\) class members in it. The contradictory divisibility follows directly from the order of \(\mathrm{GL}_{11}(2)\). For instance 311 is prime by trial division through 17 and none of \(2^i-1\), \(1\le i\le11\), is divisible by 311. This excludes \(\Omega(V)\le\Gamma\) and finishes §1.

The exceptional rank-four case cannot be excluded merely by calling a five-space too large to be totally singular. The sign on \(F/W\) can indeed have a singular kernel line. The rank-two generators of the six-space \(J\) and the lifting argument for its symmetries are needed above. The use of the rank-two conclusion is acyclic since §2 proves it before §3. The group \(J\) in §3 is the image of \(A_y\), distinct from the group of order \(2^{11}\) in the final obstruction.

The proof inputs were [Orthogonal](../../B8/Orthogonal.md) at SHA-256 **AD959361D5F68F0F083C278296E6195FD87D2C1CFF2A8D3F6F76663CD25724E8**, [Tori](../../B8/Tori.md) at **3A04280EE95BA1AD1B01DC7BCC06374C5AE4F686173F938FC7EDAA261652083B**, [Fusion](../../B8/Fusion.md) at **BFC4282047A358685DD3BA743A2CBDE524FA9D8080FC7644B7EACE5E70460931**, and [Mutual](../../B8/Mutual.md) at **03DFBF59E4E2C004A06DEDCABDFE43F4D724EBFC7ACB5B812908F3B3BF39B385**. They use the generation, sign and intersection arguments there, independently of the auxiliary machine tests. The source [case split through width five](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LargeExtraspecial/S14Main.lean#L676-L696) handles the type \(A_2\) alternative separately. The present theorem excludes the natural action only.
