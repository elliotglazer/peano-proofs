# MS93. The finite-distance endpoint and its exact scope

## Result

For every [PUHyp triple](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Quasithin/MS93/SkHyp.lean#L50-L68), there is $S\le T$ such that $(LS,S,L)$ satisfies PUHyp and PUMin and
$$
         [O_2(LS),L]=[O_2(M),L].
$$
At this triple either the critical distance is two or **both** natural implications hold. Indeed the implications hold at every triple satisfying PUHyp and PUMin of distance greater than two. This gives the paper proof of [EndConcl and S34DEnd](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Quasithin/MS93/S34DAsm.lean) in $I\Sigma_1$, including the remaining exclusions singled out in [v2 §26](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/releases/cfsg-v2.0.0/cfsg.tex). The proof uses [Theorem L](MS-linear.md) and [Theorem S](MS-symplectic.md). It does not require the classification of the possible modules as a prior step.

## 1. Least subgroup and distance

The following checks the reduction of [the earlier induction note](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-isigma1/local/induction/README.md) (blob 7c3d3c77bd4e530da4c4ad71f55c95a5dde3dbf3). For $R\le T$ take $P(R)$ to consist of

* $R\ne1$, $O_2(LR)\le R$ and $C_{LR}(O_2(LR))\le O_2(LR)$,
* no nonidentity characteristic subgroup of $R$ normal in $LR$.

The fixed hypotheses on $L$ persist. The SQTK condition on $LR$ follows from its inclusion in $M$ since elementary abelian subgroups and simple sections of $LR$ are such subgroups and sections of $M$. Thus these extra predicates need never be tested in the minimum search. Choose $S$ of least order with $P(S)$, possible by the given $T$. This uses only subgroup masks inside $M$, and for $S$ the at most $|S|!$ automorphism tables.

Write $N=LS$ and $Q=O_2(N)$. If $S_1$ is characteristic in $S$ with $LS_1\cap Q\le S_1$, it is nontrivial. Otherwise $[L,Q]\le L\cap Q=1$ forces $L\le Q$, impossible. Now $N_1=LS_1$ is normal in $N$, since normalized by $S$ and containing $L$. Hence $O_2(N_1)=N_1\cap Q\le S_1$. A characteristic subgroup of $S_1$ normal in $N_1$ is characteristic in $S$ and normalized by $L$, hence normal in $N$. For an odd-order $x\in C_{N_1}(Q\cap N_1)$ and $u\in Q$, write $xux^{-1}=zu$ with $z\in Q\cap N_1$. Iterating gives $z^{|x|}=1$ since $x$ fixes $z$, so $z=1$. Thus $x\in C_N(Q)\le Q$ and $x=1$. The centralizer is normal in $N_1$ and a 2-group by Cauchy, proving $P(S_1)$. Minimality gives $S_1=S$, as required by PUMin.

For every such $N$ put $K=O_2(L)=Q\cap L$. Then $[Q,L]\le K$. Modulo $[K,L]$, commutation with each $q\in Q$ gives a homomorphism from $L$ into the central subgroup $K/[K,L]$ of $L/[K,L]$. Perfection therefore yields $[Q,L]=[K,L]$, independent of the choice of $S$. This also proves the preservation part of [PUReduce](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Quasithin/MS93/SkItems.lean#L228-L231).

At $(N,S,L)$ use the finite path interpretation of v2 §26 with vertex groups $A=N$ and $B=S\rtimes{\rm Aut}(S)$, edge group $S$. The pointwise stabilizers of the base balls satisfy
$$
 A_0=A,\quad B_0=B,\qquad
 A_{j+1}={\rm core}_A(S\cap B_j),\qquad B_{j+1}={\rm core}_B(S\cap A_j).
$$
Here the neighbors of a vertex are parametrized by the cosets of the edge group in that vertex group. Every path of a specified bounded length uses only these finite lists. Alternating normal forms, obtained by keeping a final edge element after the alternating least nontrivial coset representatives, verify that the factors intersect precisely in the edge group and that nonbacktracking paths are geodesics. Then $B_1=S$, $A_1=Q$ and
$$
 A_{2i-1}=A_{2i}=D_i,\qquad D_1=Q,\qquad
 D_{i+1}={\rm core}_N\left(\bigcap_{\theta\in{\rm Aut}(S)}\theta(D_i)\right).
$$
An equality $D_i=D_{i+1}\ne1$ contradicts $P(S)$. The normal closure $Z_0$ in $N$ of the involutions and identity in $Z(S)$ is nonidentity by the orbit count, and lies in $X=\Omega_1 Z(Q)$ by characteristic two. The first failure of $Z_0$ to fix all unit balls with centers of distance at most $j$ is its first failure to lie in $A_{j+1}$. Thus the critical distance is even in $[2,2\log_2|Q|]$, and all conjugate copies of $Z_0$ fix the ball of that radius at their own vertex. There is no global vertex enumeration.

If this distance is two we are done. If it is greater, apply Theorems L and S separately whenever their respective antecedents hold. This supplies the required second alternative immediately. In particular the failed-implication hypothesis in [S34RDesc](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Quasithin/MS93/S34RAsm.lean) is impossible at the selected triple. No second least-subgroup reduction is needed.

## 2. Checks of inputs and formal targets

All Axiom comparisons below are at [a41915e0ff87cecea74bdae2913db9b498a39c90](https://github.com/AxiomMath/CFSG/tree/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG). The statements are used to specify the target, not as unproved arithmetic lemmas. The main source hashes are in Theorems L and S.

| Additional file below CFSG | Git blob | Check |
| --- | --- | --- |
| Quasithin/Background/C4Defs.lean | f0638df669bf476eee97592751afcebb4c523485 | IsSumOfNaturalModulesVia with dual false and one copy requires a surjection of $U$ onto the column space, the exact kernel and the usual left action. |
| Open/StatedDefs.lean | 4578db4df12ab8fdbf383695aff7544deb45c4ce | StatedSL is generated by all determinant-one matrices. StatedSp uses the split alternating block matrix. |
| Open/MatrixModelCore.lean | edfdcbcc38f701d296d31ed3f88d0f16b60fc609 | gramCore is generated by all $A$ with $A^t J A=J$. This set is already a group. |
| Quasithin/Background/C2Defs.lean | 4219e1a159b83d9681a36b20c76d87f3d360a564 | IsSQTKIn refers to the tested subgroup. |
| Quasithin/Background/A3StructureDefs.lean | fb11196ac36bf01d3ab9db22743b9adb5448cf55 | SQTKGroup has odd-rank and catalogue clauses. |
| Quasithin/Background/B4Models.lean | 0df97c7a3a51f23ccb983fb85822de5247720bc7 | The subgroup inheritance used above is the statement at lines 537–542. |
| Quasithin/MS93/SkAssembly.lean | ff457e78fd3d813a031c5d62119b1e0ee76fe2db | The first descent preserves $[Q,L]$ and fixes $L$. |
| Quasithin/MS93/S4L5Stmt.lean | 097881e2da3d823d161b066213d57efa5930bc37 | NoNonlinSp, NoNonlinSp4, NoNonlinSpGt4 assume PUMin. |
| Quasithin/MS93/S4XKey.lean | 313f0d7ef3f537619e2ff0c1dc066b118bb11c86 | NoNonlinSLGt4 assumes PUMin and distance greater than four. |
| Quasithin/MS93/Burnside/C134BigProof.lean | 60ee54708dfa0b41dee0dc33769ae9118788b206 | The assembly applies the two tests at the smaller triple, and also needs additional theorem inputs. |

The output uses the original natural action on $U$ or $U/C_U(L)$ as appropriate. Its coordinate map is exactly the surjection supplied in the hypothesis, so its kernel, cardinality and choice of left action are preserved. $M$ normalizes $U$ because $Z_0,L$ are normal, and normalizes $C_U(L)$ as well. Existence of maps in the hypotheses can be tested by field and map tables since $q^3\le|U|$ or $q^4\le|U|$ in those tests. No bound on the cardinality of an abstract completion was used.

## 3. Adversarial recheck by the author

The files rechecked have SHA-256

* MS-linear.md — 797A1C2EA102A46871EDCA4442623E1BA059E87E535D5338CB43E4BEBAA82A6A
* MS-symplectic.md — 0F3021B869EBC642BCFF1D1BA511E5A10B6EB6B75BFA5922F85D19B88190C3C0

I checked the following potential misuses against the actual hypotheses.

* $T$ need not be Sylow. The action kernel in $T$ is proved in Modules §1, using the absence of a normal 2-subgroup modulo $Q$. That argument also gives linear subgroup $LQ$. Characteristic two alone would not identify the kernel of a natural quotient.
* An endpoint chosen after the two-subgroup generation argument may lie through a different initial edge. The fixed $T$ is needed only to put both proper normalizers over the same subgroup. The penultimate vertex is used by the bound $\operatorname{dist}(\delta,\nu)\le d$, regardless of first edge.
* The tensor proof uses two binary dimensions when $q=4$, enough to compare the first factors via the sum of the two basis vectors. Neither $f(W)$ nor a cocycle is assumed $F$-linear. In particular the passage from one generator to a subgroup of rank-one maps is a substantive step.
* For the small linear degree bound, $O_2(L)$ acts trivially on each irreducible binary factor, even when the module $AX/X$ itself is not semisimple. The exceptional $q=4$ argument requires both elementary abelian groups in $\mathrm{PSL}_3(4)$. Their projective images retain order 16 and intersection four, since a scalar taking one upper unitriangular matrix to another is the identity.
* The symplectic proof uses the trace pairing over the binary field and comparison of orthogonal independent vectors via an auxiliary vector with distinct nonzero pairings. It allows nontrivial extension classes. The kernel $C$ inside the natural module can be nonzero. It is proved to lie in each critical commutator before the argument lifts an inclusion from the quotient.
* The generation step in the symplectic proof uses that $E$ centralizes $W/(W\cap U)$ at (4). Its normal closure does so since $W,U$ are normal. The subsequent cocycle of each chosen $w$ on $L$ is zero on $L\cap Q$ because the image of its rank-one commutator map on $Q$ lies in $C_X(L)$. A choice of lift of the critical image to $L$ is unnecessary.

## 4. Remaining boundary

The endpoint does **not** assert that an arbitrary PUHyp triple at distance greater than two satisfies one of the natural antecedents. That distinct assertion is S38. The source also uses S512 to exclude a full symplectic action, S46 and the larger-distance argument for full linear actions, the distance-two list, and transport back to the initial triple. These are separate from the two module implications and from the arithmetic of the finite distance. In particular the full corrected C.1.34 branch and the several-local recognition are not consequences of this note alone.
