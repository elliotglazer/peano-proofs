# The nonclosed extraspecial witness above width four

This note replaces the bounded obligation of [Bridge §2](Bridge.md) by direct proofs for every row and drops the additional lower bound on \(e_3\) there. The literature survey [Published](Published.md) is retained as the record of a different possible route. Its proposed recognition inputs are unnecessary for this proof.

## 1. Statement

Let \(G\) be a finite nonabelian simple group of characteristic two type, meaning \(C_H(O_2(H))\le O_2(H)\) for every normalizer \(H\) of a nontrivial 2-subgroup. Let \(e_p\) be the largest elementary \(p\)-rank of such a normalizer and suppose \(e(G)=\max_{p\ \mathrm{odd}}e_p\ge4\). Suppose \(x\) is an involution such that

* \(M=C_G(x)\) is maximal among 2-locals and has elementary 3-rank \(e_3\),
* \(Q=O_2(M)\) is extraspecial of order \(2^{1+2w}\), where \(w\ge5\),
* \(x^G\cap Q\ne\{x\}\).

**Theorem.** In the finite-table setting of \(I\Sigma_1\), \(w\) is even, \(w\ge6\), and the group admits a tag-two answer with one of the following [v2 indices](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/releases/cfsg-v2.0.0/cfsg.tex#L471-L495).

| Condition in the proof | Index |
|---|---|
| Orthogonal tensor, plus sign | \((4,(w+4)/2,2,1)\) |
| Orthogonal tensor, minus sign | \((5,(w+4)/2,2,1)\) |
| \(w=10\), determinant on binary matrices | \((6,0,2,1)\) |
| \(w=10\), determinant on Hermitian matrices | \((11,0,2,1)\) |
| \(w=16\), Pfaffian | \((7,0,2,1)\) |
| \(w=28\), cubic on 27 coordinates | \((8,0,2,1)\) |

The list describes implications. No assertion that every listed group satisfies the hypotheses is needed. The theorem uses neither the proper-section hypothesis \(K_C(G)\) nor any assumption on \(\Delta_0(3)\). It does use the maximum elementary 3-rank at \(M\), even if another prime gives the maximum \(e(G)\).

## 2. Proof and dependency order

Use [Bridge §1](Bridge.md) through the list of seven rows and its uniform orthogonal alternative. Its Sylow argument also supplies the Sylow containment used in each component proof. At the exceptional grid in width six use [GridRank](GridRank.md), which derives the required contradiction from \(e(G)\ge4\) alone in addition to the other hypotheses. Thus the seven rows suffice without any order bound on \(G\). The full-rank alternative already gives the first two entries by [OrthogonalClosure](OrthogonalClosure.md) and [SpinModels](SpinModels.md).

For the other rows use [Socle](Socle.md). The group \(\Gamma=M/Q\) has a unique simple normal subgroup \(L\) minimal among nonidentity normal subgroups, and \(\Gamma/L\) embeds in \(S_3\). At widths 12, 18 and 28 this quotient is trivial. The marked involution \(t\) in Bridge has a difference space \(W_t\) endowed with a second quadratic form. The sign below belongs to that form.

1. [Twelve](Twelve.md) eliminates \(w=18\) by parity of the two complementary half-spin pieces, and \(w=12\) by the annihilator and contraction tests. The multiplicity-one case \(w=28\) remains. [Sixteen](Sixteen.md) eliminates the minus row at \(w=16\). Thus the only remaining width and sign pairs are \(10^\pm,16^+,28^+\).
2. At width ten, [Ten](Ten.md) determines the action on the point group \(D_v\) and the determinant. [TenOrbit](TenOrbit.md) counts the class vectors and all the occupied perpendicular fibers. [TenLayer](TenLayer.md) gives the exterior-cube actions of \(\mathrm{PSL}_6(2)\) and \(\mathrm{PSU}_6(2)\), including the binary form in the latter case. [TenFusion](TenFusion.md) proves connectivity of the ambient root graph. [RootPairs](RootPairs.md) gives the actual order-three relation and the centralizer complement. [Transitions](Transitions.md) determines the central bits of the lifts and the mixed conjugations. [E6Matrices](E6Matrices.md) and [E6Closure](E6Closure.md) compare both parabolics with the dimension-27 and dimension-54 integral arrays, then pass through the paired triangular cells. This proves the two width-ten conclusions.
3. At width sixteen, [Sixteen](Sixteen.md) and [Grassmann](Grassmann.md) recover the 651 decomposable bivectors and the Pfaffian on the second exterior power of a six-space. [HalfSpin](HalfSpin.md) identifies the local action on the 32-space with a half-spin action of \(\Omega^+_{12}(2)\). [SpinFusion](SpinFusion.md) and [SpinPairs](SpinPairs.md) prove the corresponding connectivity and transport steps, using the two lift tests and a fixed-space calculation in a third centralizer. [E7Closure](E7Closure.md) gives the ambient comparison on the dimension-56 array.
4. At width twenty-eight, [Width28Point](Width28Point.md) gives exactly 139503 marked parameters. [Cayley](Cayley.md) derives the 27-dimensional action and its invariant cubic, then [CubicOrbit](CubicOrbit.md) proves all the class counts. [Freudenthal](Freudenthal.md) identifies the whole local action with the dimension-56 matrix group. [CubicFusion](CubicFusion.md) reduces involutions to Weyl representatives, uses the seven triples of weight supports to rule out distinct components and proves the needed connectivity. [CubicPairs](CubicPairs.md) and [E8Closure](E8Closure.md) give the lifts and the comparison with the full dimension-248 array, including the integral bracket coefficient at two.

For a numerical cross-check the nonorthogonal rows have the following values. The third column counts class vectors in \(V=Q/\langle x\rangle\), and the fourth those polar-dual to a fixed one. These numbers are obtained before identifying the corresponding ambient group.

| Row | \(|t^\Gamma\cap D_v|\) | \(|\mathcal O|\) | Opposites |
|---|---:|---:|---:|
| \(10^+\) | 49 | 1395 | 512 |
| \(10^-\) | 21 | 891 | 512 |
| \(16^+\) | 651 | 75735 | 32768 |
| \(28^+\) | 139503 | 277347807 | 134217728 |

Each matrix comparison is with the derived subgroup of the fixed matrix group divided by its center. The width-ten comparison allows a central kernel, and the last two are isomorphisms of the full fixed group with the given simple group. In particular every index gives the required isomorphism in both directions. The field parameters are \(p=2,e=1\), including the twisted index. For the varying ranks the size restriction of v2 holds already by \(|G|\ge|Q|=2^{1+2w}\). This completes the proof.

## 3. Meaning for the source problem

The [marked source setting](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Yardstones/M3aba7dc4b8a8/Definitions.lean#L18-L33) uses a generalized Fitting subgroup. Here \(F^*(M)=Q\) by characteristic two type, as proved explicitly in [E6Closure §6](E6Closure.md). Its argument centralizing each subnormal quasisimple subgroup by repeated commutators applies at every width. An odd normal subgroup centralizes \(Q\), hence is trivial. Thus under the stated width and nonclosure tests the source setting implies the assumptions above. The marked source witness for \(e_3\) gives the required maximum rank. No implication \(e(G)\ge4\Rightarrow e_3\ge4\) has been presumed.

This is a direct alternative to the list and residual dispatch of [the pinned assembly](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Yardstones/M3aba7dc4b8a8/Assembly.lean#L81-L187). In particular:

* The [model-valued local theorem](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Milestones/CL_LIT_Timmesfeld_1978_large_extraspecial.lean#L451-L496) need not be imported. The actual point group actions, not just abstract layer orders, are recovered.
* The [width-eleven and width-twelve sporadic conclusions](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Yardstones/M3aba7dc4b8a8/Definitions.lean#L117-L139) are unnecessary here. The parity and multiplicity-one arguments concern the rows actually produced by the reduction. They do not purport to prove the source's separate assertions with arbitrary prescribed local-quotient isomorphisms as initial data.
* The absent RankFilters.md named in [the earlier route](../../B8/SourceRoute.md) is not used. In particular the split width-ten implication is proved directly, so deciding whether it can also be eliminated by the rank condition is unnecessary.

The paper proof depends on the finite-table reasoning of Parts I and III as specified by Bridge, the integral-equation conventions of v2 and the matrix results [RootMatrices](../outer/RootMatrices.md), [IntegralSaturation](../outer/IntegralSaturation.md), [FixedCells](../outer/FixedCells.md) through the sections identified in E6Matrices. It does not rely on simplicity of a constructed universal presentation, on the recognition of an abstract group solely by its order, or on literal evaluation of all groups below a factorial bound. All exceptional weight systems, Euclidean pairings and integral letter identities involve fixed finite data. Finite subgroups, orbits, spaces, forms and kernels in varying input groups are obtained by table and vector-space operations as in Bridge. In the paired cell arguments one can close the finite generating sets directly and test the projections or use induction with the finite Weyl lengths. No signed-word derivations for a sporadic presentation are involved in this theorem.

## 4. Checks and clarifications

* In [RootPairs §4](RootPairs.md) the intended two linear groups are independent copies of \(\mathrm{GL}_2(2)\), of order six each. They are not groups of 2-power order. The use of [Lift §1 (1)](Lift.md) there is through the equality of annihilators, whose proof uses incidence before the all-linear case analysis.
* In CubicOrbit §2.1 the operation exchanging \(j,k\) reverses the two entries within their hyperbolic pair while reversing both entries of one further pair simultaneously. In §3 the rejected full-rank case uses \(2^{27}\equiv62\), \(2^{28}\equiv25\pmod{99}\), giving \(28+25d\equiv0\) and \(d\equiv86\), outside \(1\le d\le15\).
* The plus sign at width sixteen is forced on the **second** form. The tensor-case sign is instead the sign of the reconstructed natural orthogonal space. A width alone does not choose an index.
* [The lift review](review-lifts-by-b6.md), [the opposite-space review](review-opposites-by-b6.md) and [the width-ten review](review-e6-by-b6.md) give independent checks of the indicated parts. These are reviews of particular proofs, with the input boundaries stated in those notes.

This theorem does not handle a larger cyclic center, width four or the weakly closed case. Those require the separate arguments of [the B8 directory](../../B8/README.md). The universal weak-core exclusion, the reduction to binary and standard type, and the latter's recognition problem are separate tasks in [SourceRoute §§1,2,4](../../B8/SourceRoute.md).

## 5. Principal records

The table gives SHA-256 for the uniform input and the new terminal steps. Intermediate inputs are linked above and further digests are given in the terminal files.

| File | SHA-256 |
|---|---|
| Bridge.md | 6E3D3938235B8AB54F3F1F24244A77B18FDE3027A87DB55869E5CEA9F776802D |
| GridRank.md | D8AE2A0C6EFCF9E6FDAC6789B4B622493EAB5C6B9D80AA2C949DD535A3ACDB87 |
| Socle.md | B8ADD02F12C845A1A3C67353DB7ABFE19532AC3180656E17C133F76410CB43A3 |
| Twelve.md | 2F487CABCAF68AD69B9519544A938E3A277424239FADFBABE857D1019498F5EC |
| Sixteen.md | 9D3286450D13335CF527BEEA478F7F0FD4246852BD2939A3F5516B5454E69205 |
| E6Closure.md | 2239D124231ED084F245616EB1B06D185FA231F2CCBF5BD6B75E1494DE76AAC9 |
| E7Closure.md | F256DFAC89D405B4AC0445648EE0EE53A7384368ADE7D86622DF925C71E7F456 |
| E8Closure.md | 8C771A4FCA616754BF77B90DA5D13F79C7A0B74BD7AB47681252E5FBBB8AA62D |
