# Transporting the crossing test without a normal four

Retain [VisibleSquare](VisibleSquare.md), including both ordinary and order-five cases, and faithful \(\Sigma\)-action on \(P\). In particular the elementary rank of \(C_P(A)\) is at least two. The projection \(T\to\Sigma\) extends to \(H\to\Sigma\) by the quotient by the normal odd complement in \(H/K\). Write \(Z=\Omega_1 Z(T)\) and take \(X\) minimal escaping over \(T\) as in [Primitive, §4](Primitive.md), with \(R=O_2(X)\), \(M=X\cap H\), and
\[
               E=\langle Z^X\rangle,\qquad W=T/R.
\]
Here \(N_G(Z)\le H\) since \(Z\le A\), so \(N_G(T)\le H\) as required for Primitive. Thus \(E\le\Omega_1 Z(R)\), the kernel on \(E\) lies in the core of \(M\), and \(R=C_T(E)\).

**Theorem.** We have \(E\le U\).

We use [CrossingAll](CrossingAll.md) with a modification. Its order-three element need only be a simultaneous sign vector for \(\Omega_1\Sigma\), so its commutator subgroup with \(U\) is no longer automatically normal in \(T\). The new issue is a nonnormal four-group at seven.

## 1. A first moved layer

Suppose \(e\in E\setminus U\), and denote its projection by \(v\in\Omega_1\Sigma\). If \(v\) moves the image \(\bar P\) on \(A\), choose \(a\in P\) inverted by \(v\), with nontrivial image, on which \(\Omega_1\Sigma\) acts by signs. Indeed on the top \(\bar P/\Phi(\bar P)\) the involution \(v\) still acts nontrivially by the Frattini test. Choose a simultaneous negative axis, fix the positive kernel when lifting by coprime action, and take a difference under \(v\). This is exactly the input to [CrossingAll, §1](CrossingAll.md). All members of \(E\) project into \(\Omega_1\Sigma\), so the positive kernel in \(E\) fixes the sum of the two opposite displacement spaces as there. The resulting offender has displacement one, giving \(X/R=S_3\) and \(|Z|=2\) by control of all nonzero vectors in \(Z\). The final contradiction there uses \(U'\ne1\), which holds here since the nontrivial \(C_P(A)\) acts faithfully on \(U\) by \(C_G(U)\le U\). If \(U\) were abelian this would be impossible by the odd automorphism test on the involutions of an abelian 2-group. Thus \(v\) centralizes \(\bar P\).

Choose the first term of the upper central series of \(P\) moved by \(v\) and denote its predecessor by \(P_*\). In the order-three layer of the abelian quotient of this term by \(P_*\) take a simultaneous \(\Omega_1\Sigma\)-axis negative at \(v\). As in [Abelian, §3](Abelian.md), taking differences under \(v\) yields a lift \(a\) of order three centralizing \(P_*\) and inverted by \(v\). For clarity the representative \(h\) in the upper central term satisfies \(h^3\in P_*\). Its difference \(h^{-1}h^v\) centralizes \(P_*\) since the two factors induce inverse automorphisms there. It is inverted by \(v\), so its cube in \(P_*\) is trivial. Such a lift over the specified vector is unique since a second one differs by a fixed member of \(P_*\) commuting with it. Hence \(a\) has simultaneous signs.

For every \(c\in T_1\) put \(b=a^c\). Then \(b\) has the same properties, since \(\Sigma\) is abelian. In particular
\[
                           [a,b]\in P_*,\qquad
                        [a,b,a]=[a,b,b]=1.                           \tag{1}
\]
This only needs the abelian quotient of the selected upper central term and the centralizing property.

## 2. Only a nonnormal four remains

Set
\[
       L=[U,a],\qquad D=L\cap E,\qquad B=LR/R .
\]
Here \(a\) centralizes \(A\) as it is inverted by \(v\) which fixes \(\bar P\). Hence it centralizes \(Z(U)\) by the odd automorphism test. Apply [CrossingAll, §§2–3](CrossingAll.md) up to its use of normality under \(T\). Specifically \(L\) is normal in \(U\) and in the preimage of \(\Omega_1\Sigma\) in \(T\). The proof that \(L=DD^a\) first takes coinvariants under \(U\), using that \(e\) normalizes \(L\), then uses only normality of \(D,D^a\) in \(U\). The calculation on \(L/Z(L)\) uses \(U=LC_U(a)\) and the signs on \(a\) for the members of \(E\), all available here. We obtain
\[
 \begin{gathered}
  1\ne Z(L)=L'\le R,\quad L/Z(L)\text{ elementary of dimension }2d,
       \quad C_{L/Z(L)}(a)=0,\\
        B\text{ elementary of rank }d,\quad
                     d_E(B)\le d+1,\qquad d\ge2 .
 \end{gathered}                                                       \tag{2}
\]
For the last bound on \(d\) the alternating form \([h,k^a]\) on the image of \(D\) spans \(Z(L)\) and that image has dimension \(d\). At \(d=2\) this also gives \(|Z(L)|=2\) and the inner action on the positive kernel gives \(d_E(u)\le2\) for each \(u\in B\).

We detail the primitive test without assuming \(B\triangleleft W\). If \(d\ge3\), use [Hyperplane, §§2–3](Hyperplane.md). Only the two even dimension-three rows there used normality of \(B\). The even unitary group is impossible by cyclic Sylow at three and the common torus of the opposite point stabilizers, as in [ExcessRows, §4](ExcessRows.md). The linear group there has parameter \(2^n\), \(n\ge3\) odd. An elementary group meeting the graph coset has rank at most \(n+1\) and costs at least \(3n\). In the inner Sylow, rank at most \(n\) costs at least \(2n\), and larger rank at most \(2n\) costs at least \(3n\) by the paired natural and dual calculation there. These contradict (2). Thus the even linear group in dimension two is the only remaining row of Hyperplane. But the restriction of \(H\to\Sigma\) to \(E\) has a nonzero binary linear coordinate on its elementary image. This coordinate is \(M\)-invariant by abelianness and vanishes on \(Z\), so cannot be \(X\)-invariant. This contradicts the hyperplane conclusion in §3 there.

At \(d=2\) apply [Crossing, §1](Crossing.md), which only needs normality for the final test at seven. Thus \(X/R=\mathrm{PGL}_2(7)\), and \(W\) is dihedral of order sixteen. Write \(D_0=UR/R\). This normal subgroup of \(W\) contains \(B\) and normalizes it since \(L\triangleleft U\). A four-group in a dihedral group of order sixteen is generated by a reflection and the central involution. Its normalizer, also its normal closure, is the dihedral subgroup of order eight generated by the reflection and the squares of the rotations. Hence \(D_0\) is exactly that subgroup, and \(B\) is noncentral in \(D_0\).

Choose \(c\in T_1\) taking \(B\) to the other four-group in \(D_0\), possible by \(T=UT_1\). Then \(L^c=[U,b]\), with \(b=a^c\) as in (1), and
\[
                     [L,L^c]\not\le R .                             \tag{3}
\]
Indeed the two distinct fours in a dihedral group of order eight do not commute.

## 3. The action on the four-space

Write \(F=L/Z(L)\), of dimension four. Its alternating commutator form has zero radical by definition of the center. Both \(a\) and \(U\) preserve the form, and the image \(U_F\) of \(U\) on \(F\) commutes with \(a\) by \(U=LC_U(a)\). By (3) and \(Z(L)\le R\) the image \(U_F\) is nontrivial.

We claim
\[
                        |U_F|=2,\qquad \dim[F,U]=2.                 \tag{4}
\]
Regard \(F\) as a plane over the field of four elements by the action of \(a\), using \(1+a+a^2=0\). The 2-group \(U_F\) is linear over this field, fixes a line \(D_1\) pointwise and is trivial on the quotient by it. Each nontrivial member has image of its difference equal to \(D_1\), hence \(D_1\) is totally isotropic over the binary field since that member preserves the form and fixes \(D_1\). Take \(h\notin D_1\). A member \(u\in U_F\) is determined by \(h^u=h+z\), \(z\in D_1\). Preservation of the pairing of \(h\) with \(h^a\) gives
\[
       0=(h,z^a)+(z,h^a)=(h,z^a+z^{a^2})=(h,z).
\]
Here \(D_1\) is its own perpendicular so \((h,-)\) is nontrivial on it. There are just two possibilities for \(z\), proving (4).

Now \(a\) moves at most two dimensions on \(U/\Phi(U)\). Indeed its displacement is the image of \(L\), and \(\Phi(U)\) contains both \(L'=Z(L)\) and \([L,U]\). The claim follows by (4). This action of \(P\) is faithful by \(C_G(U)\le U\) and the Frattini test.

If \([a,b]\ne1\), then by (1) this commutator has order three and is central in \(\langle a,b\rangle\). On the binary Frattini module extended to \(\mathbf F_4\), both of its nontrivial eigenspaces occur by faithfulness and squaring. Each is invariant under \(a,b\). Within each of them \(b\) cycles the three eigenvalues of \(a\), since \(a^b=a[a,b]\). Thus \(a\) moves at least two dimensions on each, a contradiction.

We therefore have \([a,b]=1\). But then \(b\) preserves \(L\), so acts on \(F\) and normalizes \(U_F\). It centralizes that image by (4). Hence \([U,b]=L^c\) acts trivially on \(F\), contrary to (3). This proves the theorem.

## 4. Checks

The four-group comparison does not require that the chosen order-three axis be invariant under any element of \(T_1\) projecting to a root of the square involution. Only simultaneous signs for its elementary subgroup were imposed. The argument also avoids lifting commuting elements from the elementary central layer by assuming they commute in \(P\). The order-three commutator alternative was tested on \(U/\Phi(U)\) before using an action of \(b\) on \(L\).
