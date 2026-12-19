# A reduction to centralizers without characteristic \(p\)

Fix a 2-local \(M\), \(Q=O_2(M)\), and an elementary abelian group \(E\le M\) of order \(p^m\) at the maximum local rank \(m=e_p\ge4\). Here \(p\) is odd, and \(C_M(Q)\le Q\). An extension means a strictly larger elementary abelian \(p\)-subgroup of \(G\) **containing** \(E\). No conjugacy assumption on elementary groups of a given rank is needed.

For nontrivial \(B\le E\) put
\[
   X_B=C_G(B),\qquad K_B=O_{p'}(X_B),\qquad Y_B=X_B/K_B,
   \qquad P_B=O_p(Y_B).
\]
Call \(B\) constrained here if \(C_{Y_B}(P_B)\le P_B\). In particular \(B\) is constrained if \(Y_B\) is solvable. In that case, if \(C_{Y_B}(P_B)>Z(P_B)\), choose a minimal normal subgroup of \(Y_B/Z(P_B)\) inside \(C_{Y_B}(P_B)/Z(P_B)\). It is elementary abelian at some prime \(r\) by solvability and minimality. Its inverse image has central \(p\)-kernel \(Z(P_B)\). For \(r=p\) this contradicts the definition of \(P_B\). Otherwise the inverse image is the direct product of that central kernel with its Sylow \(r\)-subgroup, giving a nontrivial normal \(p'\)-subgroup of \(Y_B\), impossible.

We prove two alternatives.

* If \(E\) has no extension, every \(E\)-invariant \(p'\)-subgroup of \(X_B\) centralizes \(P_B\) in the quotient. Thus at constrained \(B\) it is contained in \(K_B\).
* If \(E\) has an extension, then either \(p=3\) and **every \(E\)-invariant abelian subgroup of \(Q\) is cyclic**, or there is some \(F\le E\) of rank \(m-2\) with **no** nontrivial constrained subgroup. For such \(F\) the group \(Y_F/\bar F\) has \(p\)-rank at least three. In each 2-local of this quotient, elementary \(p\)-subgroups with elementary full preimage in \(Y_F\) have rank at most two. Bars denote images in \(Y_F\).

In the second assertion choose \(M\) maximal among 2-locals through \(E\). Its first option supplies [T27](../T27/PROJECT.md) on exactly the measured prime, without requiring any balance assumption. The second option supplies a proper section in the [B8 setting](PROJECT.md). We do not assert characteristic two for that section.

## C1. Centralizers and balance

We record three elementary arguments.

**Commuting actions.** Let a \(p\)-group \(B\) and a commuting automorphism \(b\) of order prime to \(p\) act on a \(p\)-group \(P\). If \(b\) fixes \(C_P(B)\) pointwise it fixes \(P\). Otherwise \(D=C_P(b)<P\) is \(B\)-invariant. The number of \(B\)-fixed left cosets of \(D\) is divisible by \(p\) and one is \(D\). Take a fixed coset \(zD\ne D\). Since \(z^a=z d_a\) with \(d_a\in D\) for \(a\in B\), the element \(z^b z^{-1}\) is fixed by \(B\), hence by \(b\). Iteration to the order of \(b\) gives \(z^b=z\), a contradiction.

**Descent.** Let \(X\) be any finite group with \(K=O_{p'}(X)\) and \(Y=X/K\) satisfying \(C_Y(P)\le P=O_p(Y)\). For \(D\) a \(p\)-subgroup of \(X\), the projection \(C_X(D)\to C_Y(\bar D)\) is onto. Indeed every fixed coset has a fixed lift by the action on its \(|K|\) elements. A \(p'\)-element of \(C_Y(\bar D)\) centralizing \(C_P(\bar D)\) is trivial by the commuting actions argument. Thus the centralizer in \(C_Y(\bar D)\) of \(C_P(\bar D)\) is a normal \(p\)-group. In particular \(C_Y(\bar D)\) has characteristic \(p\), and every normal \(p'\)-subgroup is trivial since it commutes with \(C_P(\bar D)\). Therefore
\[
                O_{p'}(C_X(D))=C_K(D).
\]
Applying this to \(X_B\) and \(D\ge B\) proves that constrained subgroups pass up to overgroups inside \(E\), with \(K_D=C_{K_B}(D)\).

**Balance.** For lines \(L,J\) spanning a plane of \(E\), if \(J\) is constrained, then
\[
                       C_{K_L}(J)\le K_J.                             \tag{1}
\]
Indeed the left side is normal of order prime to \(p\) in \(C_G(LJ)\), and descent at \(J\) computes its \(p'\)-core. This works with any commuting lines in \(G\) satisfying the same one-sided assumption.

## C2. Lifting and the local rank

A projection with \(p'\)-kernel lifts an elementary \(p\)-group isomorphically, by taking a Sylow \(p\)-subgroup of its inverse image. If a given \(p\)-subgroup upstairs projects into that elementary group, take the Sylow containing it. We shall repeatedly use the following bound for \(Y=Y_B\).
\[
 \text{If }1\ne T\le Y\text{ is a 2-group, then }
                        r_p(N_Y(T))\le m.                             \tag{2}
\]
In fact the inverse image of \(T\) is normal in the inverse image of \(N_Y(T)\). For a Sylow 2-subgroup \(S\) of the former, its normalizer in the latter maps onto \(N_Y(T)/T\), by Sylow conjugacy, with \(p'\)-kernel. As \(S>1\), this proves (2).

If \(E\) has an extension, then **every** \(K_B\) has odd order. Otherwise the extension group in \(X_B\) stabilizes some nonidentity Sylow 2-subgroup of \(K_B\) by the orbit count on their set of size prime to \(p\). This contradicts the definition of \(m\). In particular any failure of either parity test in \(\Delta_0(p)\) on a plane of \(E\) makes \(E\) maximal by inclusion among elementary \(p\)-subgroups of \(G\). Indeed that failure implies even order of each \(K_L\) on the plane.

For extendable \(E\), \(\bar B\) is central elementary in \(Y_B\). The image of an extension in \(Y_B/\bar B\) has rank at least \(m+1-r_p(B)\). A nontrivial 2-group downstairs has inverse image the direct product of \(\bar B\) with a Sylow 2-subgroup \(T\), since \(\bar B\) is central. The inverse image of its normalizer is \(N_{Y_B}(T)\). For a general central elementary quotient one cannot subtract \(r_p(B)\) from the elementary rank bound in (2). Here we will use the subtraction only when the central extension on the chosen elementary group splits, as specified in C6 below.

## C3. Finding moving vectors

Let \(R\) be any \(E\)-invariant \(p'\)-subgroup of \(X_B\), and suppress the subscript \(B\). Suppose its image moves \(P\). Choose a nontrivial \(\bar E\bar R\)-invariant \(D\le P\) of least order moved by \(\bar R\). Then
\[
                D=[D,\bar R],\qquad \Phi=D^p[D,D]\le Z(D),
                \qquad [\Phi,\bar R]=1.                              \tag{3}
\]
Every proper invariant subgroup is fixed by \(\bar R\) by minimality. This applies to \(\Phi\), as it lies in each maximal subgroup of \(D\). If \([D,\bar R]<D\), each \(d^{-1}d^r\), \(r\in\bar R\), is fixed by \(r\). Iteration to the order of \(r\) contradicts nontrivial action. Since \(d,d^r\) induce identical conjugations on \(\Phi\), (3) follows.

Use additive coordinates on the set \(D\) by
\[
              x+y=xy[y,x]^{1/2},\qquad [y,x]=y^{-1}x^{-1}yx.
\]
The square root is unique in \(Z(D)\). Central biadditivity of commutators gives associativity, since both triple products have the central correction \(([y,x][z,x][z,y])^{1/2}\) to \(xyz\). The operation is commutative with the same inverses and powers as before, and respects all automorphisms. In the resulting abelian \(p\)-group take the additive span \(W'\) of the differences \(d^r-d\) with \(r\in\bar R\). It is nontrivial and \(\bar E\bar R\)-invariant. Summing the actions of all \(r\in\bar R\) annihilates \(W'\), while it multiplies each \(\bar R\)-fixed element by \(|\bar R|\). Thus
\[
   W=\{w\in W':pw=0\}\ne0,\qquad W\cap C_D(\bar R)=0.
\]
Here \(W\) is a vector space with a nonzero \(\bar E\)-fixed vector by the orbit count. **Every** nonzero vector of \(C_W(\bar E)\) is outside \(\bar E\), because \(\bar E\cap P\) centralizes \(\bar R\) by mutual normalization and coprime orders. It follows by lifting \(\bar E\) together with such a vector that \(E\) has an extension.

This proves the first assertion of the note. For the remaining argument assume \(E\) has an extension, \(B\) is constrained and \(R\) is a nonidentity 2-group. Then \(K\) is odd by C2, so \(\bar R\simeq R\) moves \(P\) by the constraint. The construction always applies and gives
\[
      C_{\bar R}(v)=1\qquad(0\ne v\in C_W(\bar E)).                    \tag{4}
\]
Indeed the centralizer on the left is an \(\bar E\)-invariant 2-group normalized by \(\langle\bar E,v\rangle\) of rank \(m+1\), contradicting (2) if it is nontrivial.

## C4. Counting commuting vectors

Temporarily suppose every codimension-two subgroup of \(E\) is constrained. Let \(U\le E\) have codimension \(j\le2\) and let \(1\ne R\le C_Q(U)\) be \(E\)-invariant. Use C3 with \(B=U\), constrained by descent. Then \(W_0=C_W(\bar U)\) is nonzero, invariant under \(\bar E\bar R\) and satisfies (4) on its \(\bar E\)-fixed vectors. Identify \(R\) with \(\bar R\).

For each elementary abelian 2-subgroup \(T\le R\), decompose \(W_0\) into simultaneous sign spaces under \(T\), by splitting successively into the two eigenspaces of each involution over \(\mathbf F_p\). For each \(1\ne t\in T\),
\[
       \#\{\text{distinct occurring characters trivial on }t\}\le j.   \tag{5}
\]
Take nonzero vectors for distinct such characters. Any two commute in \(D\). Indeed the commutator is fixed by \(R\) by (3), whereas an element of \(T\) distinguishing their signs inverts the commutator. These vectors and \(\bar U\) generate an elementary subgroup of \(C_Y(t)\) of rank \(m-j\) plus the number of vectors. The independence follows from the direct sum of sign spaces, agreement of addition with multiplication on commuting elements, and \(W\cap C_D(\bar R)=0\), since \(U\) centralizes \(R\). This proves (5) by (2).

In particular:

1. \(C_Q(E)\) contains no four. Apply (5) to such a four as \(R=T\) with \(j=0\). Every character of a four has a nontrivial kernel.
2. For \(j=1\) there is no \(E\)-invariant elementary \(R\) of rank at least three. Indeed every \(E\)-orbit of occurring characters of \(R\) spans its full dual. Otherwise the sum of the sign spaces on that orbit has a nonzero \(E\)-fixed vector, contradicting (4) at a common nonidentity kernel element. Two distinct characters now have a common nonidentity kernel element, contradicting (5).
3. For \(j=2\) the same argument excludes every \(E\)-invariant elementary \(R\) of rank at least four, using three distinct characters.

Consequently \(C_Q(E)\ne1\). Suppose otherwise. An irreducible \(E\)-submodule \(T_1\) of the involutions and identity of \(Z(Q)\) is nontrivial as a representation. Its kernel \(U_1\) is a hyperplane by coprime generation, as in [Radicals R2](Radicals.md). Its dimension is at least two and hence is two by item 2. Since \(E\) acts faithfully on \(Q\), coprime generation gives a different hyperplane \(U_2\) with \(C_Q(U_2)\ne1\). Take a nonzero irreducible \(E\)-submodule \(T_2\) in the involutions and identity of \(Z(C_Q(U_2))\). Again its kernel is \(U_2\) and its dimension is two. Then \(T_1T_2\) is elementary of rank four, since \(T_1\) is central and the kernels differ. It centralizes \(U_1\cap U_2\), contradicting item 3.

There is a central involution \(z\in Z(Q)\) fixed by \(E\). Otherwise take \(T_1,U_1\) as above. A fixed involution of \(C_Q(E)\) together with \(T_1\) contradicts item 2. Finally for any \(E\)-invariant abelian subgroup \(J\le Q\), its subgroup killed by two has no nontrivial irreducible \(E\)-summand. Such a summand has dimension at least two, is fixed by a hyperplane and together with \(z\) contradicts item 2. Averaging projections over \(E\) gives complete reducibility, so item 1 bounds the dimension by one. This proves that \(J\) is cyclic.

## C5. Forcing \(p=3\)

Use a characteristic \(D_2\le Q\) of greatest order with \([D_2,Q]\le Z(D_2)=Y_2\) and \(V=D_2/Y_2\) elementary, as in [HigherCenter §1](../../B8/HigherCenter.md). We recall the needed argument to avoid assuming any rank at three. The group \(Y_2\) is cyclic by C4. If \(C_Q(D_2)>Y_2\), take the preimage in \(C_Q(D_2)\) of the subgroup killed by two in \((C_Q(D_2)/Y_2)\cap Z(Q/Y_2)\), which is nontrivial by normality in a 2-group. Its product with \(D_2\) contradicts maximality, since it is characteristic, centralizes \(D_2\) modulo \(Y_2\), and has squares and commutators with \(Q\) in \(Y_2\) central in the product. Thus \(C_Q(D_2)=Y_2\). The commutator form on \(V\) is nonsingular alternating with values in \(\langle z\rangle\), since the squares are central. The group \(E\) fixes \(Y_2\) pointwise since the automorphisms of a cyclic 2-group have 2-power order. Any \(a\in E\) acting trivially on \(V\) fixes \(D_2\) pointwise by iteration on each coset of \(Y_2\). Thus for \(u\in Q\), \(u^{-1}u^a\) centralizes \(D_2\), so it too lies in \(Y_2\). Iteration and faithfulness on \(Q\) give \(a=1\).

Suppose \(p\ge5\). Decompose \(V\) into the fixed space and blocks \(V_i\) grouping nontrivial irreducible summands by their kernel hyperplane \(U_i\) of \(E\). Different blocks are orthogonal, because \(U_i\) acts trivially on \(V_i\) and averaging its action annihilates every other nontrivial block. The same argument using \(E\) separates the fixed space. Each block is therefore nonsingular and even-dimensional. Nontrivial irreducibles have dimension at least three since \(|\mathrm{GL}_2(2)|=6\), so each nontrivial block has dimension at least four. Faithfulness supplies two distinct blocks \(V_1,V_2\).

Put \(U=U_1\cap U_2\) and take \(R\le D_2\) the preimage of \(V_1\oplus V_2\). This \(E\)-invariant 2-group centralizes \(U\), by iteration on the cosets of \(Y_2\). It contains an elementary four-dimensional subgroup \(T\) containing \(z\), with image of dimension three modulo \(Y_2\). To see this, if \(|Y_2|\ge4\), the square functional \(R/Y_2\to Y_2/Y_2^2\) is linear as all commutators are in \(Y_2^2\). It vanishes since \(R/Y_2\) has no trivial summand. Choose three independent perpendicular vectors by a symplectic basis and adjust their lifts by central factors to square to one. If \(|Y_2|=2\), the squares give a quadratic form with the commutator as polar form. Restrict to a totally perpendicular four-space, available since the dimension is at least eight. The restriction is linear and has kernel of dimension at least three. Three independent kernel vectors again have commuting involution lifts. These lifts together with \(z\) give \(T\).

Apply C4 with this \(R,T,U\). The involution \(z\) acts as minus one on \(W_0\), since a nonzero fixed subspace would be \(E\)-invariant and have a nonzero \(E\)-fixed vector, violating (4). All eight characters of \(T\) nontrivial on \(z\) therefore occur. Indeed \(R\) normalizes \(T\), and nonsingularity on \(R/Y_2\) realizes by conjugation all independent flips of each of the three chosen lifts by \(z\). For a fixed one of the lifts, four of the occurring characters are trivial on it. This contradicts (5) with \(j=2\).

Thus \(p=3\). By C1, if the constrained hypothesis of C4 fails, a codimension-two subgroup witnessing its failure has no nontrivial constrained subgroup.

## C6. Exact rank retained and finite interpretation

At the residual \(F\) the precise unconditional bounds are
\[
 r_p(Y_F/\bar F)\ge3,\qquad
 r_p(N_{Y_F}(T))\le m\quad(1\ne T\le Y_F\text{ a 2-group}).
\]
In a 2-local of \(Y_F/\bar F\) the elementary subgroups with elementary full preimage in \(Y_F\) therefore have rank at most two. Without this lifting condition we only know the central extension bound. The quotient and each of its further sections are sections of the proper subgroup \(X_F\) when \(G\) is nonabelian simple, since \(F\ne1\).

All choices of normal subgroups and preimages are masks on tables of size at most \(n=|G|\). Subgroup tests take at most \(2^n\) candidates, subsequent quotients using least representatives at most \(n\) entries per element mask. The operation in C3 is tabulated on \(D\) by a search of at most \(n\) possibilities for a root. It takes at most \(n\) strict adjunctions to close the additive span, and all sign spaces can be found by enumerating functions on \(T\) into a two-element set. Orthogonal complements, lifts, and decompositions can likewise be found by bounded tests on vectors and at most \(n\)-tuples of elements. The arguments above use subgroup counting, induction on order, and row reduction on these finite data as in [Signals S5](Signals.md). They need neither a general signalizer theorem nor a classification of the simple sections.
