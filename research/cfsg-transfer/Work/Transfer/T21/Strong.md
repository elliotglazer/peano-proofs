# The two uses of strong embedding at odd primes

Use $B^g=g^{-1}Bg$. Source paths are under CFSG at a41915e0ff87cecea74bdae2913db9b498a39c90.

## The witness at a preferred prime

In the [rank-three argument](section.tex), once (D1) holds, all admissible pairs $(P,M)$ at a given selected $p$ are conjugate. Indeed $P\le A(P)\le M$ and $r_p(P)=3$. If $P^g=P'$ for another pair $(P',M')$, then $M^g\cap M'$ contains $P'$. Apply (D1) at $(P',M')$ and maximality of $M^g$ to get $M^g=M'$. After the induction the same applies to **all** witnesses in LocalAnalysis/RankThreeUC/Basic 20–33 since $\Gamma_2(P)\le M$ implies $A(P)\le M$.

Consequently the preference in LocalAnalysis/RankThreeUC/Asc1930 73–92 may even be tested using one retained pair per prime. If any witness there has clause B, conjugation transports its distinguished line, the layer isomorphism, the Frobenius product and the remaining line tests to the retained pair (Open/RankThreeDefs 55–66). The choice of a pair in Yardstones/Me2c15c2c995a/Assembly 311–314 need impose no additional condition. The preceding induction still requires the assertions for all marks at every larger prime.

For $P\in{\rm Syl}_p(G)$ nontrivial with $P\le M<G$, $\Gamma_1(P)\le M$ is equivalent to strong $p$-embedding of $M$. In the forward direction all nontrivial $p$-subgroups of $M$ have their normalizers in $M$ by Sylow conjugacy. If $1\ne R\in{\rm Syl}_p(M\cap M^g)$, then $N_G(R)\le M\cap M^g$ by applying this also to $M^g$. Normalizer growth makes $R$ Sylow in $G$. Write $R=P^a=P^{bg}$ for $a,b\in M$. Then $bga^{-1}\in N_G(P)\le M$. The converse follows by testing the conjugate intersection on each nontrivial subgroup. Clause B excludes this containment since $E(C_G(P_0))\le N_G(P_0)$ escapes $M$. For $p>3$ this gives no replacement for the separate strong **three** test in Asc1930 43–65.

## Direct proof of 23.3 on the three fixed models

In [the second outcome](../T23/section.tex) the needed intersection test can be proved directly from the marked data. In RankThree/PartTwo/Sec21 take Item231 17–27, Item232 13–26 and the line-centralizer premise Item233 68–71. Write $I$ for the marked subgroup and $N=N_G(I)$. We have $A\le I$ elementary, $N_G(A)\le N$, $3\nmid[N:I]$ since $I$ contains a Sylow subgroup of $G$ at three, and $C_G(a)\le N$ for $1\ne a\in A$. The three rows for $(I,|A|)$ are
$$
 (\mathrm{PSU}_5(8),81),\quad
 (\mathrm{PSL}_4(4),27),\quad
 (\mathrm{PSp}_6(4),27).
$$
If $I=G$ their actual maps give the indices $(1,4,2,3),(0,3,2,2),(2,3,2,2)$ by [model comparison](../T24.md) on $G$. Otherwise $N<G$ by simplicity.

Every elementary abelian $3$-subgroup of $I$ is conjugate into $A$. To see this, in the three matrix models the scalar kernels are trivial, by $(5,9)=(4,3)=(2,3)=1$. The commuting matrices split simultaneously since $t^3-1$ has three distinct roots in each coefficient field. They can be conjugated into the diagonal subgroup of exponent three as follows.

* For the special unitary model the eigenvalues have norm one over $\mathbb F_8$. Distinct joint weight spaces are orthogonal, so each is nondegenerate. Choose an orthonormal basis on each, and rescale one basis vector by a norm-one scalar to make the conjugator special unitary.
* In the special linear model rescale one vector of a joint eigenbasis to correct its determinant.
* In the symplectic model nontrivial weight spaces pair perfectly with their inverse spaces. Use paired dual bases there and a symplectic basis on the fixed space.

The diagonal choices are respectively five cube roots with product one, four with product one, and three inverse pairs. Their orders are exactly $81,27,27$, so conjugating $A$ itself to a diagonal subgroup gives equality. All basis choices are finite matrix searches over fields of sizes $64,4,4$.

Suppose $x\in N\cap N^g$ has order three. Then $x\in I\cap I^g$ by the index condition, so $x\in A^i\cap A^{jg}$ for some $i,j\in I$. Now $A^{jg}\le C_G(x)\le N$ by the line condition conjugated by $i$. Once again the index gives $A^{jg}\le I$. By the same diagonal argument there is $k\in I$ with $A^{jgk}=A$. Thus $jgk\in N_G(A)\le N$ and $g\in N$. This proves strong $3$-embedding directly, including the order-$81$ case, without bounding the global elementary rank by the local one.
