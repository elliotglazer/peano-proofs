# Uniqueness over a Sylow group forces four threes in a smaller escape

Use the conventions of [Theorem U](../quasithin/Unique.md). In particular characteristic two is imposed on **all** full normalizers of nonidentity 2-subgroups. Ranks are elementary abelian ranks.

**Theorem U3.** Suppose \(G\) is nonabelian simple of 2-rank at least three, has no strongly embedded subgroup at two, and every 2-local has characteristic two. Suppose all nonabelian simple sections of 2-locals have [v2 catalogue certificates](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/releases/cfsg-v2.0.0/cfsg.tex). Let \(T\) be a Sylow 2-subgroup with just one maximal 2-local \(M\) containing it. Then the smaller minimal escape \(J\) of [Unique §2](../quasithin/Unique.md) satisfies
\[
                              r_3(J)\ge4 .                        \tag{1}
\]
In particular if \(e_3(G)\le3\), there are at least two distinct maximal 2-locals over each Sylow 2-subgroup. There is no bound on ranks at other odd primes.

## 1. What is used from the escape construction

Unique §2, through (U2), uses no odd-rank condition. It gives a largest confining witness \(S<T\), a 2-local containing \(J\) with \(S\) Sylow in it, and \(J\) minimal over \(S\) escaping \(M\) inside that local. With
\[
  P=O_2(J),\quad M_0=M\cap J,\quad C=\operatorname{core}_J(M_0)
\]
we have \(C_J(P)\le P,\ 1<P<S,\ C\cap S=P,\ C/P\) odd, and \(M_0\) is the unique maximal proper overgroup of \(S\) in \(J\). For every \(1\ne A\triangleleft J,\ A\le S\),
\[
             N_T(A)=S,\qquad S\in\operatorname{Syl}_2(N_G(A)).
                                                               \tag{2}
\]
Thus no nonidentity characteristic subgroup of \(S\) is normal in \(J\). We also use
\[
                        |S|>\max_{g\notin M}|M\cap M^g|_2        \tag{3}
\]
from the initial strict extension of the maximizing intersection. These statements do not depend on the uniqueness of a maximal subgroup of \(G\) in the full subgroup lattice.

Suppose \(r_3(J)\le3\). Write
\[
     X=\Omega_1 Z(P),\quad W=S/P,\quad Y=J/P,\quad
     F=C/P,\quad Y_*=J/C .
\]
We use the arguments over the Sylow group from [StrongNormalizer](StrongNormalizer.md), with \(S,J,P,X\) here in place of \(T,X,R,V\) there. We specify exactly where the arguments are cut off. The high odd rank hypothesis of that theorem is unavailable on \(N_G(S)\). In [StrongSolvable §1](StrongSolvable.md) begin with \(S\) Sylow in \(J\), the characteristic-subgroup restriction in (2), and \(C_J(P)\le P\). These were all the consequences needed for the module inequality
\[
            |X:C_X(A)|\le |A:A\cap P|
\]
for every largest elementary subgroup \(A\) of \(S\), the existence of one outside \(P\), and the inclusion \(C_J(X)\le C\). These also follow from Unique §3 before its case split.

## 2. Solvable image

Suppose \(Y_*\) has a nontrivial abelian normal subgroup. [StrongSolvable §§1–4](StrongSolvable.md) yields the signed permutation action on \(m\) binary planes, \(m\) a power of two. Its \(K\) is a normal 3-group in \(Y\), with \(K/\Phi(K)\) the signed space over three, and \(W\) contains the \(m\) independent signs. Hence \(m\le r_3(K)\le3\) by [VisibleKernel §4](VisibleKernel.md) applied to the faithful sign action, lifting over \(P\) by a Sylow 3-subgroup. Thus \(m=1,2\).

In StrongSolvable §4 the only characteristic-subgroup restriction used is the one just supplied by (2). The first two paragraphs of its §5 yield a normal direct product \(L\cong A_4^m\) with \(J=LS\) and \(S\) transitive on the factors. Stop **before** testing its centralizer by an odd group in the Sylow normalizer. For \(m=1\) this is impossible by [B6 Unique §2](../../B6/Unique.md), using \(r_2(T)\ge3\), (2) and transfer in the simple group. For \(m=2\), \(W\) is the full signed permutation group of order eight and the product of the two normal fours is in \(X\). These are exactly the starting data after production in [B6 Double §1](../../B6/Double.md). Its §§1–3 use (2), (3), witness maximality and characteristic two in a smaller centralizer to give the contradiction, without any odd-rank condition.

## 3. All other primitive socles

Use [VisibleKernel](VisibleKernel.md) with the preceding module inequality and the exclusion of an abelian normal subgroup of \(Y_*\). Then \(N=\prod N_i\), the unique minimal normal subgroup, has nonabelian simple factors permuted transitively by \(W\), and \(Y_*=NW\). The actual module \(X\) carries the commuting perfect odd central lifts of VisibleKernel §3. Each \(N_i\) is a simple section of the containing 2-local. The table in [StrongNormalizer §1](StrongNormalizer.md) supplies the following reduction.

* The invariant overgroup tests require only the unique maximal over \(S\). The odd-lift tests in VisibleKernel §§4–6 require \(r_3(J)\le3\) where the prime three is tested. The displacement estimates and [StrongCosts](StrongCosts.md) require the module inequality, the prescribed simple section and the stated lifts. None of these tests uses a large subgroup of \(N_G(S)\).
* Use [StrongEven](StrongEven.md), [StrongOddLine](StrongOddLine.md), [StrongOddA](StrongOddA.md), [StrongOddForms](StrongOddForms.md), [StrongOddExceptional](StrongOddExceptional.md), and [StrongSporadic](StrongSporadic.md) with those data. Keep the even projective lines, including \(A_5\) and \(\mathrm{PSL}_2(5)\), whenever a small coincidence refers to StrongLine. In particular the order-168 overlap passes to the odd line test. Use [StrongAlternating](StrongAlternating.md) up to, but excluding, the invocation of OneTransport in §5.
* For the surviving even projective lines apply [StrongLine §§1–3](StrongLine.md) through the identification of all largest images, before its final invocation of OneTransport. The number of simple factors is at most two by VisibleKernel §4, since each line admits an inverted three. In the remaining alternating case we have a single \(A_9\) by StrongAlternating §1.

Thus we have exactly the action inputs of [HiddenProduction §1](HiddenProduction.md). In the line case the odd kernel \(F\) acts trivially on \(X\) by the cyclic odd Sylow test of VisibleKernel §3. In the nine-letter case it does so by the separate perfect-lift argument of StrongAlternating §2. The other hypotheses in HiddenProduction are supplied by §1 above. Consequently
\[
      F=1,\quad J=LS,\quad L=J^{(\infty)},\quad
      [P,L]\le U\le X,\quad C_S(U)=P,                            \tag{4}
\]
where \(U\) is the sum of the moving modules there. For the natural case the commutator inclusion is the first paragraph of HiddenProduction §6. Faithfulness on \(U\) follows from the faithful actions on the natural planes modulo the fixed subgroups or on the permutation summands themselves. The elimination of \(F\) in (4) involves [HiddenTranslate](HiddenTranslate.md) for the natural case. Triviality of its image on \(X\) alone would not prove (4).

## 4. Opposites and the individual coordinates

The remaining arguments can now be made without identifying a general system of blocks in \(J\). Choose \(x\in N_T(S)\setminus S,\ x^2\in S\), and set \(V=U^x,\ R=UV\). If \(V\) centralized \(U\), then \(V\le P\) and \(R\triangleleft J\) by (4). But \(x\) normalizes \(R\), contrary to (2). Therefore \(E=VP/P\) is nontrivial, elementary abelian, normal in \(W\), and quadratic on \(U\) since \([U,V]\le U\cap V\). We have
\[
                         |E|=|U:C_U(E)|
\]
since \(C_U(E)=U\cap P^x\) and \(x^2\in S\).

In the natural case take one coordinate per natural plane modulo \(Z_U\), and put \(b=q\). In the permutation cases take the first \(d-1\) letters in each summand as binary coordinates with the last given by parity. Make each of the disjoint pairs one plane and take \(b=2\). A pair flip is a shear in a suitable basis. Thus in all cases \(W\) has the transitive semilinear coordinates with independent shears of [OddOpposite §1](OddOpposite.md). Its proof of (1) there uses only this action, normality and quadraticity. By equality \(E\) consists of the full product of the shears. The fixed space on \(U\) is the full preimage of the sum of the fixed lines. In particular the hypotheses (17), (18) of [B6 Blocks](../../B6/Blocks.md) needed for the opposite comparison hold.

If there is just one natural plane, \(L/(L\cap P)=\mathrm{SL}_2(q)\) by \(F=1\), and \(Q_L=O_2(L)=L\cap P\). Since \([U,L]=U\), we have \(U\le Q_L\) and \(U=[Q_L,L]\) by (4). Also \(C_J(U/Z_U)=P\), since the action of \(J/P\) induces its faithful conjugation on \(N\) and \(N\) acts faithfully. These are the single natural inputs of [B6 Natural](../../B6/Natural.md). Its commutator and Sylow arguments followed by [B6 Fusion](../../B6/Fusion.md) give the contradiction. The cases of a nontrivial central fixed module and a field group of even order are both included there. The final transfer uses the perfection of \(G\), with no odd-rank restriction.

Otherwise there are two or four coordinates. We recall the mechanism of [B6 Blocks §3](../../B6/Blocks.md) to account also for the four coordinates of the single nine-letter module. On \(U\) mark the coordinates outside the fixed lines, and on \(V\) mark the nonzero shear parameters in \(E\). For an element \(y\) of either group,
\[
                    |[y,R]|=b^{\#\{\text{marked coordinates}\}}.  \tag{5}
\]
Indeed \([U,V]\le Z(R)\), and the projection modulo \(Z_U\) gives the independent \(b\) values on each marked coordinate. Each is also an upper bound, since the translations or the entries modulo the fixed line have just \(b\) values there and the fixed lines lift pointwise. For a coordinate \(a\) let \(U(a),V(a)\) be those elements with no mark except possibly at \(a\). These are exactly the maximal subgroups of \(U,V\) respectively all of whose elements have commutator image of size at most \(b\), since different single marks add to two marks. We have distinct groups
\[
                    B_a=[U(a),V]=[U,V(a)]
\]
by the independent actions and their projections to the fixed lines. In a permutation module \(B_a\) is the line of the pair sum. By (5), \(x\) permutes the labels in taking \(U(a)\) to \(V(a')\), and permutes the \(B_a\) in the same way.

The image of \(S\) on two labels is the full permutation group. On four labels it is dihedral of order eight preserving the partition into two halves. For two five-letter summands each has the pair interchange, and \(S\) interchanges the summands. For the nine-letter module a Sylow 2-subgroup of \(S_9\) acts on eight letters as a Sylow subgroup of \(S_8\), inducing the full Sylow action on four pairs. The dihedral image is self-normalizing in \(S_4\) by the three pair partitions. Thus, multiplying \(x\) on the right by a member of \(S\), assume \(x\) fixes every \(B_a\) and takes \(U(a)\) to \(V(a)\). We retain \(x^2\in S,\ U^x=V\).

## 5. A smaller normalizer, including the nine-letter case

Divide the coordinates into two equal halves. Use the two summands when available. For one permutation summand use the first half of the pairs and the second half, chosen according to the invariant partition just described when there are four pairs. Set
\[
        B_*=\prod_{a\text{ in the first half}} B_a,\qquad
        S_0=N_S(B_*),\quad S_1=S_0\langle x\rangle,\quad
        C_1=N_G(B_*).
\]
The projections of the \(B_a\) distinguish the halves, so \(S_0\) has index two in \(S\), contains \(R\) and \(P\), and \(S_1\) has order \(|S|\) since \(x^2\in S_0\).

We describe \(A_*\le J/P\) and \(U_*\le U\).

* With two summands take \(A_*=N_2\) and \(U_*=U_2\) on the second summand.
* With one permutation summand take the letters of the second half **and the last letter**. Use their alternating group for \(A_*\), and their even-weight space for \(U_*\). Thus the support has three letters when \(d=5\), and five letters when \(d=9\).

Let \(K\) be generated by all odd-order elements of the preimage of \(A_*\) in \(J\). It maps onto \(A_*\), since this group is perfect or cyclic of order three and its odd elements lift over the 2-kernel. It lies in \(L\), since \(J/L\) is a 2-group. It is normalized by \(S_0\) and centralizes \(B_*\) by the action on \(U\). Moreover \(K\nleq M\). In the paired case the conjugates by \(S\) give both simple factors in the quotient. In the single permutation case the chosen support contains a fixed pair and the last letter. A triple there and the pair transposition in \(W\) give a transposition involving the last letter. Transitivity on the first \(d-1\) letters gives all such transpositions, generating \(S_d\). In either case \(\langle S,K\rangle=J\).

We have \([P,K]\le U_*\). In fact \(K\) is trivial on \(U/U_*\) and (4) puts the displacements in \(U\), so modulo \(U_*\) each member of \(P\) gives a homomorphism from the odd-generated \(K\) into a 2-group. Also
\[
          [U_*,K]=U_*,\qquad U_*/C_{U_*}(K)\text{ irreducible}.
                                                               \tag{6}
\]
For natural summands these assertions hold by construction. The even-weight modules on three or five letters are irreducible because a nonzero word has unequal entries and a suitable triple yields a pair as a difference. Pairs are transitive and span. In particular \(U_*\le K\).

Since \(K\le C_1\), the 2-local \(C_1\) escapes \(M\). We have \(S_1\in\operatorname{Syl}_2(C_1)\). Indeed its confining normalizer condition follows from (3). Also \(C_T(S_1)\le N_T(U)=S\) since \(U\le S_1\) and \(U\triangleleft J\), and \(B_*\le S_1\) then gives \(C_T(S_1)\le S_0\). Thus \(S_1\) is confining for \(M\) since \(O_2(M)\le T\). Every 2-overgroup of \(S_1\) lies in \(M\) and stays confining, as in Unique §2. A Sylow overgroup in \(C_1\) is therefore a witness by characteristic two. Maximal witness order proves the assertion.

Put \(Q=O_2(C_1)\le S_1,\ A=Q\cap S_0,\ D_*=Q\cap K\). Then
\[
            [Q:A]\le2,\quad [A,K]\le D_*,\qquad D_*\le P
\]
since \(O_2(A_*)=1\). If \([D_*,K]\le C_{U_*}(K)\), the commutator homomorphism to that elementary group gives \([D_*,K]=1\) by odd generation. Likewise \([A,K]=1\). Every odd-order element of \(K\) then centralizes \(Q\), as it fixes \(A\) and \(Q/A\) and one can iterate the changes in \(A\). This violates \(C_{C_1}(Q)\le Q\).

Thus \([D_*,K]\le U_*\) has nontrivial image modulo \(C_{U_*}(K)\). By (6) it surjects there, and commuting once more with \(K\) gives \(U_*\le D_*\). Now
\[
                         U_*^x\le Q\cap V\le A .
\]
But \(A\) centralizes the image of \(K\) in \(J/P\). Take in \(U_*\) an element with just one mark in the second half. In the single permutation case the last letter adjusts parity. Its conjugate under \(x\) induces a nonzero shear on precisely this coordinate, by (5) and the choice of \(x\). This is a noncentral translation of the chosen simple factor in the natural case, and a pair transposition failing to commute with a triple of the chosen letters in the permutation cases. This contradicts centralization and proves (1).

## 6. Scope

This proof needs only the 3-rank bound on \(J\) for its contradiction. It uses the actual characteristic-two condition in the smaller normalizers as well as the Sylow normalizer. The larger odd ranks can affect \(F\), so erasing that kernel before HiddenProduction would leave a gap. The new case of a single \(A_9\) uses all nine letters in recognizing its moving module but only the alternating group on **five** of them in the escaping normalizer. The subgroup selections, copies and linear arguments are finite with the bounds of the linked proofs. No induction on recognition of unknown sections is used.

Combining U3 with [StrongNormalizer](StrongNormalizer.md), under the simple-group and local hypotheses here and \(e_3(G)\le3\), no maximal 2-local \(H\) can satisfy its (1). In particular, for the strongly \(p\)-embedded maximal 2-local of [ExceptionalClosure §3](ExceptionalClosure.md), if the rank of \(H\) at \(p\) is at least four then \(H/O_{p'}(H)\) must be even and \(r_p(N_H(T))\le3\) for \(T\in\operatorname{Syl}_2(H)\).
