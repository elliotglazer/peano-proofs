# Removing the exceptional line in the large-rank uniqueness argument

**Theorem.** Let \(G\) be nonabelian simple with \(C_H(O_2(H))\le O_2(H)\) for every normalizer \(H\) of a nonidentity 2-subgroup. Assume every nonabelian simple section of every proper 2-local has an accepting v2 catalogue certificate. Assume
\[
                  e_3(G)=\max_{H\text{ a 2-local}}r_3(H)\le3 .
\]
Then the hypotheses on \(p,M,P,P_0\) in [Exceptional §1](Exceptional.md) are inconsistent.

In this statement \(M\) is a solvable maximal 2-local, \(P\le M\) an abelian Sylow \(p\)-subgroup of \(G\) of rank at least four, \(p\ge5\). We need the rank-two normalizer and local-intersection conditions there and all the conditions on the weakly closed line, including the precise Frobenius hypothesis. The layer at the line is identified with the projective line group over a field of size \(p^n\), initially \(n\ge2\). These assumptions suffice without a global hypothesis on \(r_3(G)\).

## 1. Reduction to the last small actors

Use \(Q=O_2(M),\ A=\Omega_1 Z(Q),\ U=P\cap E(C_G(P_0))\). The calculation of [Exceptional §§1–2](Exceptional.md) gives \(n\ge3\), the action in its formula (1), and the elementary section rank bound (2). If \(U\) acts nontrivially on \(A\), [ActiveClosure](ActiveClosure.md) gives the contradiction, using [Actors](Actors.md), [EvenActors](EvenActors.md), [OddActors](OddActors.md) and the direct checks of [SporadicActors §§1–2](SporadicActors.md).

For the remaining case the steps are as follows.

1. [Inactive](Inactive.md) gives the elementary orbit, using strong embedding at two only to exclude the absence of any commuting pair. Its maximal intersection argument produces a crossing by a largest elementary subgroup or its formula (5). [InactiveSolvable](InactiveSolvable.md) excludes an abelian socle in the crossing.
2. [InactiveGap](InactiveGap.md) proves that one obtains alternative I or II. In alternative II the subgroup is selected again, over \(Q\). In both alternatives we have \(X\) contained in a proper 2-local and \(Y=X/R\) for \(R=O_2(X)\). Its primitive quotient \(Y_*=Y/D_0\) has the elementary subgroup \(J\) and the binary \(Y\)-module \(V\) of [InactiveLinear §1](InactiveLinear.md). In particular
\[
             3\le j=r_2(J),\qquad
             d_V(J)=\dim V-\dim C_V(J)<31j/30.
\]
The kernel of the action on \(V\) lies in \(D_0\), which has odd order. We identify \(J\) with the copy in a Sylow subgroup of \(Y\).
3. InactiveLinear §1 also excludes abelian socle in II. The remaining socle \(N=\prod_{i=1}^b N_i\) has isomorphic nonabelian simple factors. Each is a section of the containing proper 2-local, so we may apply its specific accepting certificate. InactiveLinear supplies the required mutually commuting perfect central preimages \(L_i\), the action by factor automorphisms and permutations, and the proper invariant overgroup test. In particular \(b\le2\) whenever \(3\mid |N_i|\). The argument takes \(r_3(X)\le3\) from the containing 2-local and tests the **lifts** in \(Y\). An elementary group in \(Y\) at three embeds back into \(X\) via a Sylow subgroup of its full preimage over \(R\).
4. [InactiveLinear §§2–4](InactiveLinear.md) excludes projective lines in even characteristic, using [InactiveNatural](InactiveNatural.md) for the final return from a natural action. [InactiveEven](InactiveEven.md) handles the other even-field rows with the order 168 coincidence assigned to the odd line. [InactiveOddLine](InactiveOddLine.md) treats odd projective lines and alternating groups. [InactiveOdd](InactiveOdd.md) excludes the remaining odd-field rows. The field-specific arguments refer to the actual catalogue parameters and earlier matrix arguments cited there.
5. For the sporadic rows use [SporadicActors §§1–2](SporadicActors.md). At indices \(19,20,24,25\) use [DiagramActors](DiagramActors.md). At \(13,15,16,17,18,21,23\) use [SporadicLifts](SporadicLifts.md). All eleven give elementary rank four at three in the central preimage. The tests at \(1,2,3,4,6,7,8,9,10,11,12,14,22\) use only the proper invariant overgroup test, including the [index 14 argument](ONan.md). They make no assumption of a lower bound on \(j\) or of a normal Sylow subgroup of the point stabilizer. This leaves \(0,5\), treated next.

## 2. The two displacement checks

For \(0,5\) use [SmallActors §2](../../B6/SmallActors.md). Both orders are divisible by three, hence \(b\le2\). The automorphism groups are inner, the involutions form a single class, and the respective elementary 2-rank bounds are two and three. In the first group some product of three involutions has order eleven, and in the second some product of two involutions has order nineteen. These are tests on the literal images.

Let \(J_0\) be the subgroup of \(J\) preserving both factors when \(b=2\), and \(J_0=J\) for \(b=1\). Thus \(J_0\le N\) and \([J:J_0]\le2\). In particular \(J_0\ne1\). If \(J\) contains an interchange, either projection of \(J_0\) is injective since \(J_0\) commutes with that interchange. Consequently \(j\le4\) for index 0 and \(j\le6\) for index 5, with the sharper bounds \(3,4\) respectively in the interchange case. Thus \(d_V(J)\le j\).

For any \(1\ne x\in J_0\) we may conjugate independently in a factor where it is nontrivial. A product of three or two conjugates, respectively, projects onto an element of order eleven or nineteen in that factor. The kernel on \(V\) lies in \(D_0\), so the product on \(V\) has order divisible by the indicated prime. A power has that prime order. Binary Frobenius orbits of nonidentity eigenvalues have sizes \(\operatorname{ord}_{11}(2)=10,\ \operatorname{ord}_{19}(2)=18\). The rank of displacement cannot increase on taking a power and is subadditive under multiplication. This gives \(d_V(x)\ge4,9\), respectively. Index 5 is impossible.

At index 0 we are left with \(j=4\), two factors and no interchange in \(J\). Both projections have rank two and \(J\) is their full direct product. Take nonidentity involutions \(x,y\) supported on the first and second coordinates, respectively. By the lift observation of InactiveLinear §1 their 2-power order lifts in \(Y\) belong to \(L_1,L_2\) respectively. In particular \(L_2\) acts on \(C_V(x)\). This action is nontrivial. Take an odd-order element \(u\in L_2\) with nonidentity image in the second factor. Then \([V,u]\ne0\) by the kernel bound. This subspace contains a nonzero fixed vector of \(x\), and \(u\) has no nonzero fixed vector on it by coprime action. The action kernel in \(L_2\) on \(C_V(x)\) is therefore proper and lies in its central kernel. Indeed a normal subgroup projecting nontrivially would project onto the simple factor, with abelian quotient in the perfect group \(L_2\). Thus \(y\) acts nontrivially on \(C_V(x)\), giving
\[
                          d_V(J)\ge d_V(x)+1\ge5.
\]
This is the last contradiction. In particular the displacement argument does not assume a split odd central extension at index 0.

## 3. Consequence at the source interface

Use the [pinned definitions of sigma, the two clauses and uniqueness](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Open/GLBDefs.lean#L53-L95). Write \(\beta_4\) for the odd primes \(p\) with \(e_p(G)\ge4\). Suppose \(G\) has the simplicity, local characteristic and proper-section conditions above, \(\beta_4\ne\varnothing\), and assume the source assertion **GLBUniqueFour**.

For \(p\in\beta_4\) take a 2-local attaining \(e_p\), an elementary subgroup there of that rank, and a maximal 2-local \(M\) above it. Then \(p\in\sigma(M)\). Conversely for every such pair \(M,p\), the uniqueness assertion supplies a Sylow \(P\le M\) and the full [generated core](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Open/GeneratedCore.lean#L9-L17) at rank two, the join of \(N_G(B)\) over all \(B\le P\) of rank at least two. It lies in \(M\). This is stronger than the weak core condition. The elementary subgroup witnessing \(p\in\sigma(M)\) lies in a Sylow subgroup of \(M\) conjugate to \(P\), so \(P\) has rank at least four. The other conjunct of uniqueness is exactly the local-intersection requirement of Exceptional §1.

If \(3\notin\beta_4\), we have \(e_3\le3\). The second clause of GLBAlmostStrong would now give all the hypotheses of the theorem, including the Frobenius condition with complement \(O_{p'}(C_G(P_0))P_0\). Thus **every** such \(M,p\) is strongly \(p\)-embedded. If \(3\in\beta_4\), take \(p=3\). The second clause requires \(p\ge5\), so every such \(M,3\) is strongly 3-embedded directly. These are precisely the cases relevant to the [prime priority in the source setup](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Yardstones/Mf4cdcdf2e013/Definitions.lean#L22-L36). No conclusion here excludes a second clause at a different prime when \(e_3\ge4\).

Thus under uniqueness one can always proceed to a strongly embedded odd prime, choosing 3 when available. The proof leaves two separate issues, obtaining uniqueness and excluding the strongly embedded case. Its use of the catalogue is confined to nonabelian simple sections of proper 2-locals. Selection of maximal intersections, module bounds, and the two new sporadic checks operate on the finite data identified in the component arguments. There is no search for acceptance witnesses on arbitrary groups.
