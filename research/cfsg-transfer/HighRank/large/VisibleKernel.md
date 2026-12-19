# The odd kernel visible on the binary module

Use the notation of [StrongSolvable §1](StrongSolvable.md). Thus \(X\) is a minimal escape over \(T\), \(M=X\cap H\), \(R=O_2(X)<T\), \(C=\operatorname{core}_X(M)\), \(Y=X/R,\ W=T/R,\ F=C/R,\ Y_*=Y/F\). The group \(F\) is odd, and \(V=\Omega_1 Z(R)\) is a binary \(Y\)-module with action kernel contained in \(F\). There exists a nontrivial elementary \(E\le W\) satisfying
\[
                        d_V(E)\le r_2(E),                            \tag{1}
\]
where \(d_V\) is the fixed codimension. The solvable case has already been excluded.

**Proposition.** Write \(\widehat Y\) for the image on \(V\), \(\widehat F\) for the image of \(F\), and \(L=\widehat Y^{(\infty)}\) for the terminal derived subgroup. Then \(Y_*\) has a unique minimal normal subgroup \(N\), a direct product of isomorphic nonabelian simple factors. We have
\[
         Y_*=NW,\qquad \widehat Y=LW,\qquad
         L/Z(L)\cong N,\qquad Z(L)=\widehat F .                       \tag{2}
\]
Here \(W\) is identified with its images in both quotients. No bound on odd ranks is needed. There is no assertion that the original \(F\) is central in \(Y^{(\infty)}\).

## 1. The primitive group and its Frattini kernel

A minimal normal subgroup \(N\) of \(Y_*\) is nonabelian by StrongSolvable. It is a direct product of isomorphic simple factors by the argument of [B6 Socle §1](../../B6/Socle.md). Briefly, take the \(Y_*\)-conjugates of a minimal normal subgroup of \(N\). Distinct ones commute by trivial intersection, their product is \(N\), and their centres are trivial as the product is nonabelian and the factors conjugate. This makes the product direct and each factor simple. The group \(NW\) cannot be proper by the unique maximal over \(W\) and its trivial core. Thus \(W\) is transitive on the factors. If \(C_{Y_*}(N)\ne1\) it contains a different minimal normal subgroup \(N'\) and \(Y_*=N'W\) would act on \(N\) as a 2-group, impossible since the inner action is nontrivial perfect. This proves uniqueness and faithfulness.

We have \(F\le\Phi(Y)\). Indeed \(BF=Y\) implies that \(B\) contains a Sylow 2-subgroup since \(F\) is odd. Conjugate to put \(W\le B\). If \(B\) were proper, it would lie in \(M/R\), which also contains \(F\). Thus \(B=Y\). Sylow conjugacy in \(F\) now shows that each Sylow subgroup of \(F\) is normal in \(Y\), since its normalizer supplements \(F\). Hence \(F\) is a direct product of its Sylow subgroups, as is \(\widehat F\). The supplement test also gives \(\widehat F\le\Phi(\widehat Y)\).

## 2. The offender cannot be faithful on the odd kernel

Suppose \(C_E(\widehat F)=1\). On the Frattini quotients of the Sylow subgroups of \(\widehat F\), the joint sign action of \(E\) is faithful by the Frattini kernel test. Choose independent signs forming a basis of the dual of \(E\), allowing different odd primes among the choices. The argument of [StrongSolvable §2](StrongSolvable.md) applies without change to this list. For each dual generator \(b_i\) take a lift in the corresponding odd Sylow subgroup, fixed by the other generators by parity of the fibre, and take its difference under \(b_i\). The result \(x_i\) is inverted, nonidentity, and fixed by the other generators. Since \(\widehat Y\) acts faithfully on \(V\), the space \([V,x_i]\) is nonzero with no nonzero \(x_i\)-fixed vector. Taking fixed vectors of the other generators there gives a nonzero cost from \(b_i\) on their common fixed space. The independent costs exhaust (1), so each \(b_i\) is a transvection.

Fix such a \(b\). Its orbit under \(\widehat F\) has size three by the odd-orbit proof in StrongSolvable §2. In particular the products of orbit members generate \(D\le Z(\widehat F)\) of order three. Its moved plane \([V,D]\) is the two-shear plane of that proof, and \(b\) acts trivially on the complementary \(C_V(D)\).

Every \(\widehat Y\)-conjugate of \(D\) has the same properties with the transported transvection. Distinct such directions commute, act trivially on each other's moved planes, and those planes are independent, by the same rank-two argument as in StrongSolvable §2. Thus \(V\) is the direct sum of those planes and the common fixed space of the directions. For example, project successively along each plane by averaging its cyclic group of order three. Every \(\widehat Y\)-conjugate of \(b\) acts only on its own associated plane. The normal closure of \(b\) therefore embeds in a direct product of copies of \(\mathrm{GL}_2(2)\), and is solvable. Its image in \(Y_*\) is nontrivial since \(b\) is an involution and \(\widehat F\) odd. This contradicts the structure of §1, proving \(C_E(\widehat F)\ne1\).

## 3. Central lifts in the image

Take \(1\ne b\in C_E(\widehat F)\). The normal closure of \(b\) in \(\widehat Y\) centralizes \(\widehat F\) and maps onto a subgroup containing \(N\), by uniqueness in §1. Its product with \(W\) therefore supplements \(\widehat F\), and equals \(\widehat Y\) by the Frattini property. The quotient by the normal closure is a 2-group. Thus \(L\) centralizes \(\widehat F\). The image of \(L\) in \(Y_*\) equals \(N\), since \(N\) is perfect and \(Y_*/N\) a 2-group. Again \(LW=\widehat Y\), and \(\widehat F\le L\) by odd order. This gives (2), since \(N\) has trivial centre.

In particular **if every odd Sylow subgroup of each simple factor of \(N\) is cyclic, then \(F\) acts trivially on \(V\)**. For each factor take the terminal derived subgroup of its preimage in \(L\). These perfect central lifts commute, since their mutual commutators are central and each lifted group is perfect. They generate \(L\), since together they project onto \(N\) with central kernel in a perfect group. A central element of odd prime order in any lift would belong to an abelian Sylow subgroup there, by cyclicity of the projection. Transfer onto this Sylow sends the central element to its power by the index, nonidentity, impossible in a perfect group. Hence the lifts have trivial kernels and \(\widehat F=1\). This applies to \(\mathrm{SL}_2(2^f)\), \(f>1\), since its odd prime parts occur in its cyclic diagonal and norm-one tori of orders \(2^f-1\) and \(2^f+1\).

## 4. An elementary rank test for the original lifts

For later use let \(D\) be an elementary abelian 2-group acting faithfully on a finite group \(Q\) of odd prime-power order \(\ell^a\). Then
\[
                           r_2(D)\le r_\ell(Q).                     \tag{3}
\]
Take \(A\) maximal by inclusion among the \(D\)-invariant elementary abelian subgroups of \(Q\). Suppose \(1\ne s\in D\) centralizes \(A\). If it moves \(C_Q(A)\), choose a minimal \(D\)-invariant subgroup \(B\) there moved by \(s\). It centralizes \(\Phi(B)\), and on \(B/\Phi(B)\) has a nontrivial action by the Frattini kernel test. The preimage of a simultaneous sign line moved by \(s\) must be \(B\) by minimality. Thus \(B\) is cyclic, and has order \(\ell\) since \(s\) inverts it and fixes \(\Phi(B)\). But \(AB\) then contradicts the maximality of \(A\).

We have shown \(s\) centralizes \(C_Q(A)\). For \(B_0=C_Q(s)\), every \(t\in N_Q(B_0)\) has \([t,s]\in C_Q(B_0)\le C_Q(A)\le B_0\), since \(t\) and \(t^s\) induce the same conjugation on \(B_0\). The commutator is inverted by \(s\), so it is trivial by oddness. Thus \(B_0=Q\) by normalizer growth, impossible. Hence \(D\) acts faithfully on \(A\), and independent signs prove (3).

In the present situation suppose each factor of \(N\) has a subgroup of order \(\ell\) inverted by an involution. Then the number \(m\) of factors is at most \(r_\ell(X)\), even if the odd kernel \(F\) in the original group is noncentral. Take the independent inverters in the product, conjugating them simultaneously into \(W\), and denote their elementary span by \(D\). Lift \(D\) inside \(W\le Y\). The preimage in \(Y\) of the product of the cyclic groups of order \(\ell\) is odd, with a \(D\)-invariant Sylow \(\ell\)-subgroup \(Q\) by parity. It maps onto the cyclic product, so \(D\) acts faithfully on \(Q\). Apply (3) and then lift over the 2-group \(R\) by Sylow conjugacy. For \(\mathrm{SL}_2(2^f)\) take \(\ell=3\), using inversion on the diagonal or norm-one torus by the Weyl or field involution respectively. Thus if \(r_3(X)\le3\), then \(m\le2\), since transitivity of \(W\) makes \(m\) a power of two.

The test in §4 uses only a simultaneous sign basis over a prime field and normalizer growth. It controls an actual elementary rank in an odd prime-power group, without a general monotonicity assertion for elementary ranks under quotients.

## 5. Which original odd kernels centralize the perfect subgroup?

Let \(\ell\) be any odd prime. If \(r_\ell(X)< r_2(Y_*)\), then in the **original** group \(Y\) its terminal derived subgroup \(L_0=Y^{(\infty)}\) centralizes the Sylow \(\ell\)-subgroup \(Q\) of \(F\).

Indeed \(Q\triangleleft Y\) by §1 and the action on \(Q/\Phi(Q)\) factors through \(Y_*\) since \(F\) acts trivially there. A nontrivial action of \(L_0\) on \(Q\) would give a nontrivial action on this quotient by perfectness and the Frattini kernel test. In that case \(N\) would act nontrivially, so the action of \(Y_*\) would be faithful by the uniqueness of \(N\). A largest elementary 2-subgroup in \(Y_*\) lifts isomorphically over \(F\) using Sylow conjugacy. It then acts faithfully on \(Q\), contradicting (3), since \(r_\ell(Q)\le r_\ell(X)\) by lifting over \(R\).

Let \(F_{\ell'}\) be the product of the other Sylow subgroups of \(F\). We always have \(Y=L_0 W\) by the Frattini property, and \(F\le L_0\) since \(Y/L_0\) is a 2-group. Thus under the rank inequality \(L_0/F_{\ell'}\) is a perfect central extension of \(N\) by \(Q\). Its Sylow \(\ell\)-subgroups lift isomorphically into \(X\) by the two prime-to-\(\ell\) kernels \(F_{\ell'}\) and \(R\). Consequently tests producing large elementary \(\ell\)-groups in this central extension apply in the original group even when the kernel on the binary module hides all of \(Q\).

In particular if \(r_3(X)\le3\) this works at three whenever \(r_2(Y_*)\ge4\), including every case of at least two factors. Each nonabelian simple factor contains a four by [II, Chapter 1](../../Embedding/01-reduction.tex) and the odd-order theorem. There is no need to bound the ranks at other odd primes.

## 6. A prime-order test when the binary rank is unknown

Suppose \(Q\) is an \(\ell\)-group with \(\ell\) odd and \(r_\ell(Q)\le k\). If \(Q\) admits an automorphism \(s\) of prime order \(r\ne\ell\), then
\[
                      \operatorname{ord}_r(\ell)
                                \le\lfloor(k+1)^2/4\rfloor.          \tag{4}
\]
Choose an \(s\)-invariant subgroup \(B\) of least order on which \(s\) acts nontrivially. Thus \(s\) centralizes \(\Phi(B)\). The action on \(B/\Phi(B)\) is nontrivial by the Frattini kernel test and is irreducible, since otherwise the preimage of a nontrivial irreducible summand contradicts minimality. Write \(m\) for its dimension, so \(m=\operatorname{ord}_r(\ell)\) by the Frobenius orbit of a nonidentity eigenvalue. Moreover \([B,s]=B\) by surjectivity on this quotient.

For \(b\in B\), conjugation by \(b\) and \(b^s\) agree on \(\Phi(B)\), so \([B,s]\) centralizes it. Hence \(B\) has class at most two and \(B'\) has exponent dividing \(\ell\), since \(B^\ell\le\Phi(B)\). The power map \(x\mapsto x^\ell\) is then a homomorphism by oddness, with values fixed by \(s\). It vanishes on \([B,s]\), so \(B\) has exponent \(\ell\). In the abelian case \(m\le k\) suffices.

Otherwise \(Z(B)=\Phi(B)\) by irreducibility. Let \(c\) be its rank, and let \(a\) be the dimension of any maximal totally isotropic subspace of \(B/Z(B)\) for the commutator pairing with values in the \(c\)-space \(Z(B)\). It is its own perpendicular space by maximality, so \(m-a\le ac\) by the linear commutator equations. Its preimage is elementary of rank \(a+c\le k\). This gives
\[
                     m\le(k-c)(c+1)\le(k+1)^2/4,
\]
as claimed.

Consequently the central-extension conclusion of §5 holds also if \(r_\ell(X)\le k\) and \(|N|\) has a prime divisor \(r\ne\ell\) with \(\operatorname{ord}_r(\ell)>\lfloor(k+1)^2/4\rfloor\). Indeed the contrary action in §5 would be faithful on \(Y_*\) and induced on \(Q/\Phi(Q)\) by automorphisms of the original \(Q\). An element of order \(r\) in the image lifts to an automorphism of order \(r\) by the Frattini kernel test and Sylow theory, contradicting (4). At \(\ell=k=3\) either \(r=7\) or \(r=11\) suffices, since the orders are six and five.
