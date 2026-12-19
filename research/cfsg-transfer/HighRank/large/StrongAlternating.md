# Alternating factors in an escape over the Sylow subgroup

Assume the hypotheses of [StrongSolvable §1](StrongSolvable.md), with the elementary group \(P\le N_H(T)\) of rank at least four and \(r_3(X)\le3\). Thus \(X\) is minimal escaping over \(T\) inside a 2-local. Use \(R=O_2(X)\), \(V=\Omega_1 Z(R)\), \(W=T/R\) and the primitive group \(Y_*\) of [VisibleKernel](VisibleKernel.md). Write \(N=\prod N_i\) for its socle and \(\widehat Y\) for the image of \(X\) on \(V\).

**Theorem.** The factors \(N_i\) cannot be alternating groups. The argument at degree nine uses only permutation geometry on at most nine letters and elementary binary linear algebra. In particular the module need not be irreducible.

## 1. The degrees

The isomorphisms \(A_5=\mathrm{SL}_2(4)\), \(A_6\cong\mathrm{PSL}_2(9)\) give the first two degrees by [StrongLine](StrongLine.md) and [StrongOddLine](StrongOddLine.md). For the six-letter identification see [B6 Classical §2](../../B6/Classical.md). For degrees seven and eight that same section gives two proper stable overgroups of the inner Sylow generating the simple factor. Apply [StrongEven §1](StrongEven.md). This test uses only the unique maximal over \(W\), without a solvability restriction on it.

If \(d\ge12\), choose four disjoint triples. For the elementary group \(3^4\) they generate, independent inversions on all four supports cannot simply be assumed in \(A_d\), since a single inversion is odd. Use [VisibleKernel §5](VisibleKernel.md). The binary rank of \(A_d\) is at least four by two independent regular fours on disjoint sets. Thus modulo the odd \(3'\)-part of the original kernel, the perfect lift of \(N\) is central over \(N\), and any elementary 3-group there lifts to \(X\). The preimage of the four cycles is abelian. Indeed each pair of generators has a central commutator of order dividing three, inverted by the even permutation reversing exactly the first cycle and a third cycle, hence trivial. An abelian 3-group mapping onto \(3^4\) has elementary rank at least four, by comparing kernel and cokernel of cubing. This contradicts \(r_3(X)\le3\).

In degrees \(9,10,11\) automorphisms are still permutations of letters. Indeed the centralizers of elements consisting of \(a=1,2,3\) disjoint triples have orders \(3^a a!(d-3a)!/2\), all distinct, since each symmetric centralizer has odd permutations. Recover the letters from the single triples by the clique argument of B6 Classical §2.

In degree eleven place the projected factor stabilizer in \(W\) inside a Sylow of \(S_{11}\) with orbits \(8,2,1\). The two set stabilizers in \(A_{11}\) of the last pair and last singleton generate \(A_{11}\), as in degree seven. In degree ten use the same Sylow without the singleton. It preserves the last pair and a partition into five pairs. The stabilizer of the last pair contains the alternating group on the first eight letters. The partition stabilizer contains a double transposition interchanging the last pair with another pair. Conjugating the first alternating group gives an alternating group on eight letters overlapping the original set in six letters. Together they give \(A_{10}\). Indeed a triple with one new letter and two old common letters, conjugated by the old alternating group, allows adjoining that letter, and this works for both new letters. Again StrongEven §1 excludes the two cases.

Each \(A_9\) factor admits an elementary four acting faithfully on a product of two disjoint triples, by reversing them separately with the same compensating transposition on two of the last three letters. Thus two factors are impossible by [VisibleKernel §4](VisibleKernel.md), applied to their simultaneous action. We are left with a single \(A_9\), and \(Y_*=A_9\) or \(S_9\).

## 2. The perfect lift on the binary module

By VisibleKernel §3 the last derived group \(L\) of \(\widehat Y\) is a perfect central lift of \(A_9\) with odd kernel \(Z\). For any odd prime \(\ell\), transfer to the abelianization of a Sylow \(\ell\)-group \(Q\) puts \(Z_\ell\) in \(Q'\), since the transfer of a central element is its power by the index. This disposes of all primes except three, as the corresponding Sylow groups downstairs are cyclic.

At three the Sylow downstairs consists of the three disjoint triples and a cyclic permutation of their blocks, by the 3-part of \(9!\). Inside \(Q\) the preimage \(A\) of the three independent cycles is abelian by the commutator argument of §1. Let \(y\) lift the block cycle and \(x\) lift one triple. Then
\[
       Q'=[A,y]=\{[a,y]:a\in A\}.
\]
If \([a,y]\in Z\), then \(a\) maps to a diagonal element downstairs. Thus \(a\) is a central multiple of a power of \(x x^y x^{y^2}\), which is fixed by \(y\) since \(y^3\) is central. The commutator vanishes and \(Z=1\). By VisibleKernel (2) this proves \(\widehat Y=Y_*\).

## 3. Small displacement forces rank two on a triple

For every largest elementary abelian \(B\le T\) with \(E=BR/R\ne1\), write \(j=r_2(E)>0\). By [StrongSolvable (3)](StrongSolvable.md),
\[
                  d_V(E)=\dim V-\dim C_V(E)\le j.                 \tag{1}
\]
At least one such \(B\) exists. On any nontrivial orbit of \(E\) the image is regular elementary of order \(2^a\), of rank \(a\le2^{a-1}\). Thus \(j\le4\). Equality requires one fixed point and independent full regular factors on disjoint sets of two or four letters.

For an involution with \(i\) transpositions write \(d_i\) for its displacement rank on \(V\). For \(i=2,4\) the symmetric classes stay single classes in \(A_9\) since a constituent transposition centralizes the element. The other two types occur only in \(S_9\).

First \(d_4\ge4\). On the affine plane of nine letters the translations form \(3^2\) normalized by \(\mathrm{SL}_2(3)\), all inside \(A_9\) since the translations and elementary linear generators have order three. The latter linear group is transitive on the eight nonzero translation weights over \(\mathbf F_4\), which therefore all occur by faithfulness. Its central inversion interchanges opposite weight spaces, costing at least four dimensions. This involution has four transpositions.

Now decompose over \(\mathbf F_4\) for the product of three disjoint triples. Each occurring nonzero weight forces all weights of the same support size, with the same multiplicity. Even sign changes and arbitrary block permutations with parity adjustment are available in \(A_9\), and simultaneous sign reversal comes from Frobenius. The respective orbit sizes for support one, two and three are \(6,12,8\). Let their multiplicities be \(a,b,c\). Inverting the first \(i\) coordinates by transpositions within the triples moves all weights meeting those coordinates. Each pair moved costs its multiplicity. Hence
\[
           d_1\ge a+4b+4c,\qquad
           d_2\ge 2a+6b+4c,\qquad
           d_3\ge 3a+6b+4c,                                    \tag{2}
\]
where the outer inequalities are used only in \(S_9\).

Suppose \((a,b,c)\ne(1,0,0)\). At least one multiplicity is positive, so every involution other than a single transposition costs at least four and even a single transposition costs at least two. Thus \(j=4\), since two distinct commuting transpositions have a double transposition as product. By the equality description after (1) there are disjoint double transpositions \(t,e\in E\). Both have fixed space \(C_V(E)\) of codimension four. Conjugate \(e\) by the alternating group on the five letters outside \(t\). Each such conjugate has this same fixed space because the group centralizes \(t\). All would commute, as an involution's displacement lies in its fixed space. But double transpositions on five letters with different fixed points cannot commute, since either would then preserve the other's unique fixed point on those letters. This is a contradiction.

Consequently \((a,b,c)=(1,0,0)\). In particular every single three-cycle \(x\) satisfies
\[
                            \dim[V,x]=2.                          \tag{3}
\]

## 4. Identifying the moving space without a module list

Take any five letters, write \(A\) for their alternating group and \(D=[V,A]\). Two triples meeting in one letter generate \(A\). For instance conjugating the second by the first gives all triples through the pair outside the first, which generate the alternating group by successive adjunction of one letter. By (3) we have \(\dim D\le4\), since the sum of displacements for generators contains all displacements. The action on \(D\) is nontrivial, as an element of order three acts without fixed points on its displacement. Hence it is faithful. Dimension below four is impossible since five does not divide \(|\mathrm{GL}_3(2)|\). Thus \(\dim D=4\) and it is simple, since on a proper nonzero subspace and quotient the action would be trivial, forcing 2-group image.

Some point stabilizer \(A_4\) fixes a nonzero vector in \(D\) or its dual. Indeed the regular normal four of the stabilizer has a nonzero proper fixed space \(D_0\) in \(D\). If the three-cycle of the stabilizer fixes no nonzero vector of \(D_0\), it spends all its rank two there and acts trivially on \(D/D_0\). The conjugates of this three-cycle generate \(A_4\), giving a nonzero fixed functional. In either case there is a surjection of the permutation module on five letters onto \(D\) or \(D^*\), killing the constant line. Hence \(D\) is the even-weight module on the five letters, as this summand is self-dual under the dot product.

For distinct \(i,j\) let \(u_{ij}\) be the unique nonzero vector of
\[
                 [V,(ijk)]\cap[V,(ijh)]
\]
for distinct additional letters \(k,h\). In a containing five-set the calculation is just the vector with ones at \(i,j\), since each three-cycle already spends its rank two on the deleted summand there. The definition is independent of \(k,h\), as one can change them one at a time within five letters. The vectors are permuted naturally by \(\widehat Y\) and satisfy \(u_{ij}+u_{jk}=u_{ik}\) for distinct letters. Thus the even-weight module on nine letters maps equivariantly onto their span \(U\le V\), by taking \(u_{i9}\) as images of the standard pair basis. This module is simple for \(A_9\). Any nonzero vector has unequal entries, so a difference under a suitable triple is a pair vector, whose translates span. Hence the map identifies \(U\) with that module.

## 5. Independent transpositions

On \(U\), an elementary \(E\le W\) has fixed codimension
\[
            9-\#\{\text{orbits of }E\}
               =\sum_{\text{nontrivial orbits}}(2^a-1)
               \ \ge\ \sum a\ \ge\ r_2(E).
\]
Here the constant summand splits off as nine is odd. Equality requires every nontrivial orbit to have size two and the transpositions on those orbits to be individually present. Consequently every largest \(B\) in (1) gives equality on \(U\) and \(V\), with its image a full product of independent transpositions. This holds also for trivial image. Some image is nontrivial, forcing \(\widehat Y=S_9\). Since \(V=U+C_V(E)\) by equality, every displacement under \(E\) on \(V\) is already a displacement on \(U\). No splitting assumption for \(V/U\) is needed.

Arrange the Sylow \(W\) on eight letters in four pairs and fix letter nine. Then \(U\) is the full permutation module on the first eight binary coordinates with the ninth set by parity. Only the four underlying pair flips are single transpositions in \(W\), and they are conjugate there. Hence the image of \(J(T)\) is precisely the full group of these flips. In each coordinate pair the flip acts as a binary shear with fixed line the pair vector. Their four fixed lines span a space disjoint from a conjugate, using the second matching
\[
                    (23),\ (45),\ (67),\ (89)
\]
against \((12),(34),(56),(78)\). Indeed a common vector is constant along the resulting path and zero at its endpoint.

Finally \(L_*=\langle J(T)^X\rangle\) maps onto \(S_9\) since it contains a transposition in the image. Thus \(X=L_*T\) by the unique maximal over \(T\), since that maximal contains the core and has proper image. All hypotheses of [OneTransport §1](OneTransport.md) hold with \(U_0=0\) and four binary planes. Its contradiction finishes the proof.

The argument uses the 3-rank bound in §1 on groups that lift to the original \(X\). The lift in §2 is instead in the action on \(V\). The two need not agree. The only extra rank-four normalizer assumption used after the initial escape reduction is in the final application of OneTransport.
