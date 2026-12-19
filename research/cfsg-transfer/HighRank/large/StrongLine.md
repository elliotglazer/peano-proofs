# All products of projective lines in even characteristic

Use [StrongSolvable §1](StrongSolvable.md), with \(P\le N_H(T)\) of rank at least four at the odd prime \(p\) and the stated local intersection property. Let \(X\) be minimal escaping \(H\) over \(T\) inside a 2-local. Keep
\[
 R=O_2(X),\quad V=\Omega_1 Z(R),\quad W=T/R,\quad
 C=\operatorname{core}_X(X\cap H),\quad Y_*=X/C .
\]
By [VisibleKernel](VisibleKernel.md) the primitive group \(Y_*\) has a unique minimal normal subgroup \(N\), a direct product of isomorphic nonabelian simple groups, with \(Y_*=NW\le\operatorname{Aut}(N)\).

**Theorem.** We cannot have
\[
                 N=N_1\times\cdots\times N_m,\qquad
          N_i\cong\mathrm{SL}_2(q),\qquad q=2^f>2
\]
for any \(m\ge1\). No bound on \(r_3(X)\) or other odd ranks is needed.

Suppose otherwise. By VisibleKernel §3, the action of \(X\) on \(V\) has kernel exactly \(C\). In particular \(Y_*\) acts faithfully, and we can use \(N\) and \(W\) simultaneously in this linear group. We retain \(R\) in the original group, even if \(C/R\) is nontrivial. By conjugacy put the image of \(W\) in the usual Sylow subgroup of the automorphism group of \(N\), with translations and field automorphisms on each coordinate and a 2-group of permutations. Indeed an automorphism permutes the simple factors, the single-factor calculation is [B6 Socle §4](../../B6/Socle.md), and the order gives this Sylow subgroup. The inner part \(W\cap N\) consists of the full product of the translation groups \(W_i\).

The binary module argument below extends [B6 PairedProduction §§1–3](../../B6/PairedProduction.md) to arbitrarily many factors. For an elementary 2-group \(B\) of operators put \(d_V(B)=\dim V-\dim C_V(B)\). We also write \(d_V(b)\) for the displacement rank of one operator.

## 1. A lower bound allowing actions coupled across the factors

Let \(N\) act faithfully on a binary space \(V\), and let \(B\le\mathrm{GL}(V)\) be elementary abelian at two, normalizing \(N\), with the induced map \(B\to\operatorname{Aut}(N)\) injective. We first prove
\[
       d_V(B)\ge r_2(B),\qquad
       d_V(B)>r_2(B)\ \text{if }B\text{ moves a factor}.             \tag{1}
\]
No injectivity on the entire join \(\langle N,B\rangle\) is needed for (1). We can put the induced automorphisms inside a Sylow subgroup as above.

We use the following costs for an involution \(b\) preserving a specified factor. If it induces a nonidentity translation, it inverts a cyclic group of order \(2^f+1\) there. Indeed all nonidentity inner involutions are conjugate, and the quadratic field involution inverts the norm-one torus. If it has a nonidentity field part, it inverts a cyclic group of order \(2^{f/2}+1\). Its translation component can be removed by conjugating by a translation since the fixed field of the involution \(\tau\) is the image of \(1+\tau\). Use the subgroup of the diagonal torus of the indicated order.

Inverting \(h\) independent such cyclic groups of order \(2^n+1\) costs at least \(hn\) dimensions. Use the prime power \(r^a\mid 2^n+1\) with \(\operatorname{ord}_{r^a}(2)=2n\) proved by the finite divisor calculation of [PairedProduction §1](../../B6/PairedProduction.md), taking \(3\) at \(n=1\). On the subgroup of elements killed by \(r\) in the \(r\)-parts of order \(r^a\), faithfulness gives at least \(h\) independent weights over a splitting field. Each such weight comes from a character of exact order \(r^a\), of Frobenius orbit length \(2n\). The chosen independent restrictions occur in different orbits, since squaring multiplies the restrictions by two. Each orbit is invariant under inversion, with its spaces exchanged in pairs by \(b\). This proves the cost. It applies also to a pair of exchanged factors, since \(y^{-1}y^b\) for \(y\) generating the norm-one torus on the first has order \(2^f+1\) and is inverted by \(b\).

For a single factor, the rank of \(B\) is at most \(f\). In fact, with a nontrivial field projection it is at most \(1+f/2\), since the translations in \(B\) then belong to the fixed subfield. If \(B\) contains a nonidentity translation it costs at least \(f\). Otherwise it has order at most two and the cost is at least its rank by faithfulness.

Consider a transitive action on \(t=2^a\ge2\) factors. The permutation kernel embeds by restriction to one factor, since \(B\) is abelian and transitive, with permutation image of rank \(a\). If the kernel has an element inducing a nontrivial translation on one factor, it does so on every factor by conjugacy. The cost is at least \(tf>f+a\). Otherwise the kernel has rank at most one. An interchange element of \(B\) has \(t/2\) disjoint exchanged pairs by regularity of the permutation image, and costs at least \(tf/2\). This exceeds \(a+1\) except at \(t=2,\ f=2\).

In that exception only rank two and cost two require checking. Let \(s\) generate the permutation kernel, inducing field involutions on the two factors. Choose a nonidentity translation \(u\) on the first factor centralizing \(s\), by its fixed subfield. For an interchange \(e\in B\), both \(e\) and \(e^u\) have displacement rank two, and their fixed spaces lie in \(C_V(s)\) by the joint cost and \(s^u=s\). Yet \(ee^u\) is a pair of nonidentity translations, so its fixed codimension is at least four. The two codimension-two fixed spaces therefore sum to \(V\), impossible for \(s\ne1\).

Finally, in the intransitive case take one orbit of factors, with product \(N'\). Write \(B_0\) for the kernel of the induced action on \(N'\). The group \(N'\) acts faithfully on \(V'=C_V(B_0)\). Otherwise some simple factor in the kernel would act trivially on every layer of the filtration
\[
              V_0=0,\qquad V_{j+1}/V_j=C_{V/V_j}(B_0).
\]
Indeed displacement by generators of \(B_0\) embeds each layer after the first into a sum of copies of the preceding layer, equivariantly for \(N'\). The filtration exhausts \(V\) by 2-group fixed vectors. Triviality on its layers would put that factor in a binary unitriangular group. Thus \(B/B_0\) acts on \(V'\) with faithful induced action on \(N'\). Also \(B_0\) has faithful induced action on the remaining factors. Now
\[
                      d_V(B)=d_V(B_0)+d_{V'}(B/B_0)
\]
proves (1) by induction on the number of factors, with strict inequality if a nontrivial permutation occurs on either side.

## 2. Equality forces a direct product

Return to the faithful group \(Y_*\le\operatorname{Aut}(N)\) on \(V\). Suppose \(1\ne B\le W\) is elementary with \(d_V(B)\le r_2(B)\). By (1) equality holds and no factor is permuted by \(B\). We prove that \(B\) is a product of subgroups supported on single factors and each such nontrivial subgroup gives equality on \(V\).

For a nonidentity member of \(B\) take its support to be the factors where it induces a nonidentity automorphism. Choose a minimal nonempty support \(I\), and let \(B_I\) be the subgroup supported within \(I\). It embeds by projection to any one of these factors and has rank \(h\le f\). As in §1, \(C_V(B_I)\) affords a faithful action of the product of the remaining factors. The induced action there of \(B/B_I\) has faithful image in their automorphism group. If there are no remaining factors, this quotient is trivial. Consequently (1) and equality for \(B\) imply
\[
                             d_V(B_I)=h.                              \tag{2}
\]
If \(|I|\ge2\), compare two coordinates of \(I\).

* For \(h=1\), at least one translation costs \(f\ge2\), and two field involutions together cost \(f\ge2\).
* For \(h>1\), each projection contains a nonzero translation. If \(h<f\) this alone contradicts (2). If \(h=f>2\), field projections are impossible by \(1+f/2<f\), so two simultaneous translations cost \(2f\).
* For \(h=f=2\) take a member inducing a nonzero translation on the first coordinate. On the second it must give a field involution since two translations cost four. Thus it inverts a cyclic group of order \(5\cdot3\). On that group's moved space the involution has rank half the dimension by pairing inverse eigenvalues. Faithfulness requires dimension at least six over the binary field. Indeed order-fifteen eigenvalues have two distinct reciprocal Frobenius orbits of size four, and separate order-five and order-three eigenvalues require dimensions four and two. Again (2) fails.

Thus \(I=\{i\}\). The genuine single-factor action of \(\langle N_i,B_I\rangle\) can now be used, since \(B_I\) acts trivially on all the other factors and \(\langle N,B\rangle\) embeds in \(\operatorname{Aut}(N)\). By [B6 LinearProduction §§1–2](../../B6/LinearProduction.md), (2) gives either \(B_I=W_i\) or \(q=4\) with \(B_I\) a transposition or a four generated by two disjoint transpositions in \(S_5\). In the first case the action of \(N_i\) modulo its fixed vectors is natural. In the latter case the transpositions are transvections, and as an \(S_5\)-module
\[
                V=U_i\oplus C_V(S_5),\qquad
                 U_i=[V,N_i]\text{ the deleted module}.
\]
The regular four on the first four letters has fixed codimension three in that module, so the two alternatives cannot both hold at a given factor.

For \(B_I=W_i\), its centralizer in the coordinate Sylow automorphism group is \(W_i\). This is immediate from the field action on all translations. Thus \(B\) splits off \(B_I\), and the subgroup on the remaining factors has equality on \(V\) by applying (1) first to this subgroup and then to \(B_I\) on its fixed space.

In the other case a genuine \(S_5\) acting on that coordinate alone belongs to \(Y_*\), since it is generated by \(N_i\) and a transposition. Write \(B_i\) for the full projection of \(B\) to that \(S_5\) and \(B'\) for the projection to the other factors, realized in \(Y_*\) by cancelling each \(i\)-component. Then \(B_i\) is generated by one or two disjoint transpositions since it is elementary and contains a transposition. The group \(B'\) centralizes the \(S_5\), and hence acts trivially on \(U_i\). Indeed an endomorphism commuting with \(A_5\) on the deleted module extends by zero on the constant line to the permutation space. Its diagonal and off-diagonal entries are constant separately by double transitivity, so the endomorphism is scalar on the deleted space. The other \(N_j\) act trivially there for the same reason, and their product acts faithfully on \(C_V(S_5)\). Therefore
\[
       d_V(B)=d_{U_i}(B_i)+d_{C_V(S_5)}(B')
                    \ge r_2(B_i)+r_2(B')\ge r_2(B),
\]
where the first term counts independent transpositions and the second uses (1). Equality forces \(B\) to be the product \(B_i\times B'\), and \(B'\) again has equality on \(V\). Induction on the remaining factors proves the splitting assertion.

## 3. The actual module over the 2-core

For every largest elementary subgroup \(A\le T\), its image \(B=AR/R\) satisfies (1) with equality by [StrongSolvable (3)](StrongSolvable.md) and §1 above. At least one such image is nontrivial. By §2 every image splits into the indicated coordinate groups. Transitivity of \(W\) on the factors implies that every factor occurs in a nontrivial projection and all factors have the same module type. Write
\[
         U_i=[V,N_i],\qquad Z_i=C_{U_i}(N_i),\qquad
         U=\sum U_i,\qquad U_0=\sum Z_i .
\]
Both sums are \(X\)-invariant via \(Y_*\). We verify [OneTransport §1](OneTransport.md) on these subgroups.

In the natural case \(V/C_V(N_i)\) is natural and \(V=U_i+C_V(N_i)\) with \(U_i/Z_i\) natural and \([U_i,N_i]=U_i\), by the single-factor calculation. Every other \(N_j\) centralizes \(U_i\). On \(U_i/Z_i\) it acts by commuting invertible scalars and hence trivially by perfectness. The commuting ring is the field, since an operator commuting with both groups of shears preserves their fixed lines and agrees on both axes with multiplication by its value at one. The residual displacement of a member of \(N_j\) into \(Z_i\) is an \(N_i\)-map into a trivial module, hence zero since \([U_i,N_i]=U_i\). Thus \(U/U_0\) is the direct sum of the natural planes. Indeed any relation among the \(U_i\) modulo \(U_0\) has its \(i\)-term fixed by \(N_i\) for each \(i\). The \(W\)-action on these planes is semilinear since it permutes the commuting fields by conjugation and normalizes the set of factors. It is faithful because a kernel element acts trivially by conjugation on each faithfully represented \(N_i\) and \(C_{Y_*}(N)=1\).

The image of \(J(T)\) in \(W\) is the full product of the \(W_i\), by §2 and transitivity, and each largest image is a subproduct. Each nonzero translation has displacement rank exactly \(f\) on \(V\) by the single-factor equality. Its projection modulo \(C_V(N_i)\) already has rank \(f\), so the displacement in \(U_i\) misses \(Z_i\) and the full preimage of the fixed line is fixed. For any product of translations the displacements add in the respective \(U_i\), since each other factor fixes that summand. Thus the displacement in \(V\) lies in \(U\), projects into the sum of first lines, and misses \(U_0\). Each coordinate's displacement must vanish if its projection does, by the single-factor observation. A product of Weyl interchanges takes the sum of first lines to a disjoint subspace. This gives conditions 1–3 there.

In the deleted case the \(U_i\) are the independent deleted summands and \(Z_i=0\) by §2. Each corresponding \(S_5\) is present separately, acts trivially on the other summands, and fixes a complement to its own summand. Label the two disjoint transpositions on the first four letters of each \(S_5\) as \((1,2),(3,4)\). Each one that occurs alone in a largest image has its mate as a conjugate by a member of the regular four in that coordinate. Thus the image of \(J(T)\) contains all the indicated transpositions independently, and equals their product by §2. Within each \(U_i\) take the first four binary entries as coordinates, the fifth given by parity, and use **two** binary planes given by the disjoint pairs. Their interchanges are independent shears in suitable bases. The action of \(W\) permutes the \(2m\) planes transitively. In fact it transports the pair partitions, since it normalizes the image of \(J(T)\) and hence the independent transpositions, and the regular four interchanges the pairs within each factor. The linear identification in passing between factors is the one given by transport of the five letters, by the trivial invertible commuting group in §2 and \(\operatorname{Aut}(A_5)=S_5\). The latter follows from the faithful action on the five Sylow fours together with conjugation by \(S_5\). Faithfulness of \(W\) on the sum follows as in the natural case. All largest images are full subproducts on the \(2m\) coordinates, and displacements lie in the pair-sum lines. In each five-letter set the cycle \((1,2,3,4,5)\) takes the two pair sums to the sums for \((2,3),(4,5)\), spanning a disjoint plane as is seen from the four successive edges of the path. Its inverse gives the same disjointness. Thus conditions 1–3 hold also here.

Finally \(L=\langle J(T)^X\rangle\) has nontrivial image in \(Y_*\), hence contains \(N\) in its image and \(X=LT\) by the unique maximal over \(T\). This is the remaining input of OneTransport. That theorem gives a contradiction, proving the result.

### Checks

The proof uses the action quotient \(X/C\) only for the module and the orbit calculation. It never lifts a section identified with \(\mathrm{SL}_2(q)^m\) to a product of copies of \(\mathrm{SL}_2(q)\) inside \(X/R\). In §1 an element merely inducing an inner automorphism on one factor still inverts the indicated torus because it induces that conjugation. Applying the full single-factor classification in §2 requires genuine support on one factor, which is why the support calculation precedes it. All rank and orbit bounds are finite, the splitting fields for the inverse pairs have degree at most \(2f\), and the induction on the number of factors uses subproducts of the supplied group and fixed spaces of the given module.
