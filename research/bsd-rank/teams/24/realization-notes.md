# Arithmetic recovery of the translated graph

This supplement records the reasoning behind the realization argument (`teams/24/realization.tex`). It is independent of [the earlier matching notes](notes.md). The setting is the finite rank and determinant model over rational lattices, with a restriction-of-scalars estimate for field coordinates.

## The first missing data

The arithmetic difficulty at R (11.23) occurs after the tensor word has been specified. In the neutral presentation it is a positive primitive expression. Horizontal graph cuts are fixed during translation, while vertical intervals and graph relations are translated. The kernel is pulled back above a lower endpoint before any degree comparison. In actual coordinates the calculation also requires that the specific rational relation used in the word recovers its kernel degree. An arbitrary generic kernel of the right dimension can have very negative degree.

I separated three jobs.

1. Carry the very same generic word through the two presentations. Errors in generic rank pass through its expression tree by contraction and the spectator factors. A finite list of rank-preserving translations is still needed here. The saturated preimage of a cut of an interval is computed by primitive inverse image. It agrees with a separate-factor product whenever the word is split across those factors.
2. Recover the degree of the kernel and its image using the arithmetic grid. The linear instructions in b24:helix never ask for an arithmetic value at a mixed width. They use the split matrices of the two opposite signs, a finite list of grid identities, and basic pencil lifts. This is the main new implication.
3. Bound the effect of slightly unequal translated ranks on (11.24). In b24:ordinary the fine mesh carries a weighted rank error. There is a second, separate term involving the size of the common shift. Small rank errors at a fixed shift do not justify dropping it on a moving family.

The hypotheses first left open are the supply of the actual split representatives at the demanded precision and the basic image intervals. On the induced vertical grid the latter are the additional intervals used in R 11.8. For the horizontal grid, the two-width data alone need an extension. One special construction in b24:two uses a regular pencil and computed second differences. The other relevant scalar, tensor and sample inputs are listed at the end.

## Why rank and the Euler degree are insufficient

Suppose, in unscaled degrees, that the first line of an exact generic sequence embeds in the first coordinate of a two-dimensional middle object and the second line is obtained by projection to the last coordinate. Both ends have unit length and the two middle lengths are \(2^{-m},2^m\). The Euler degree is zero, all finite primes have exact reduction and both maps have small forward costs. The inverse from the first image and the inverse to the quotient for the row each have cost at least \(m\log 2\). Merely requiring two inequalities on the forward graph degrees would lose the whole determinant.

There is a version in the actual two-step pattern of the formal matrix calculation. Use \(q=2^K\) to set the grid norm at width \((u,v)\) to \(q^{-u-v}\), but evaluate all scalar sections with value one and the corresponding negative signs. The rank-one line degrees have exactly their declared slopes. All projections split over the integers and all graph errors on each fixed list tend to zero in the neutral unit metric. Both mixed kernels nevertheless have primitive generator \((-1,1)\), hence total degree tending to zero where the sum must be \(-8\log2\). The width-two column already fails the image degree test. This is a counterexample to removing that test in the finite matrix model. It is not a counterexample to R.

## Replacing relations and splitting a flag

A first attempt chose arbitrary rational complements to the domain and vertical part of a relation. Those complements need not have any height bound. The repair is to control the determinant of one splitting of an entire flag. Choose grade bases with product of lengths within \((4n_i^2)^{n_i}\) of the covolume in grade \(i\). The shortest-independent-vector argument is finite. In a ball of radius \(T\), reduction of the adapted basis coordinates modulo decreasing powers of two exceeding \(2T/\lambda_i\) is injective. On the other side, triangular elimination allows at least \(T/\sqrt{nc_i}\) choices of the \(i\)-th integer coordinate. This proves the requisite product estimate without a lattice reduction oracle.

Lift the basis of each grade integrally and subtract earlier lifts from the latest earlier grade downwards. Each correction has coefficients bounded by \(1/2\). In the volume expansion of the graph, a nonvanishing term assigns each replaced basis vector to a distinct earlier target position. The error for a matched pair is bounded by the excess of the source upper slope over the target lower slope. This term vanishes for an ordered HN filtration. There is only one logarithmic loss \(8bn\log(2n)\) for the flag, with \(b\) the degree normalization. Charging it once per arbitrary prefix could overwhelm the estimate for a very fine flag.

For a relation the two flags are the domain in the source and the vertical part in the target. The new map uses the old quotient map on the domain and is zero on the chosen complement. Its graph distance is exactly the sum of the two rank defects. The two finite projection-index lists agree with those for the original relation after free summands are omitted. All actual kernel comparisons are made back on the original relation. The matrix serves to evaluate the symbolic words and does not change which geometric cut is being measured.

## The lifting argument

For a history \(S\) of all current variables, write \(J\) for the kernel of projection to the original input \(X_0\). Two quantities suffice,
\[
 A=d(X_0)-d(S)+d(J),\qquad B=l_H(J).
\]
The first measures the degree lost on lifting to a quotient by the free choices, while the second prevents that degree from increasing artificially on restriction of the free choices. If a new variable must lift a matrix value through a relation, first restrict to the domain. On both \(S\) and \(J\) this costs at most
\(c=p(B_0)+u_H(T/D)+Hh\), using \(B_0\) for the matrix into the input space \(T\) of the relation. Modulo the new vertical part the new space is a graph of cost at most \(\theta=p(B_0)+p^+(P)\). This gives the recurrences
\[
  B'\le B+7e,\qquad A'\le A+B+6e .
\]
A triangular sum gives \(7N^2e\). No degree hypothesis on every intermediate history is needed. A program starting on the entire unknown image can lose a small number of directions. Its output is unique modulo the actual kernel. The remaining loss of the graph on those directions is bounded by \(l_H(R)\), which was already bounded by the forward graph and ambient tail tests.

A one-sided program is insufficient for both slope tails. To control the kernel \(K\) compare it with the preceding image \(I\). Run the program expressing \(K\) by \(I\) on every subspace of \(K\), with exactly the same numerical bounds. For the opposite degree inequality run the transpose program on \(I^\perp\) with output in \(K^\perp\). The identity \(d(W^\perp)=d(W)-d(X)\) makes this the required reverse inequality. The common bounds then control all quotients of \(K\). Applying the construction on the other side of the adjoint relation gives the missing upper bound on the quotient by its image.

## Why the two-axis complex has only three recursive levels

Write \(D=M+M'\), \(P_s=[-sD]^2\), and \(L_s=[-sD+J_s]\), where \(J_s\) alternates between \(M\) and \(M'\). Then the incoming line for the row \(P_s\to L_s\) is exactly \(L_{s+1}\). This observation avoids resolving arbitrary positive bundles in the mixed calculation. One degree-zero cochain can require lifts in degrees one and two, and the next cochain is zero.

A mixed value has the presentation \(G_s=F(j_{s-1}b_s)\). On input \(z\) in its saturated image it would be circular to choose \(v\) with \(G_s v=z\) and start from the augmentation of \(v\). Instead the initial cochain uses the cleared matrix \(F(f_\alpha^{n_i}q_{\alpha,L_s}l_{s-1})\) on \(z\). Its residual equations can be tested by precomposing with \(G_s\). No witness for membership of \(z\) in that image is used to bound the degree.

The higher-degree cycle step first lifts through the local right inverse of the row. Its Čech difference lies in the local incoming line after two transitions. Two more transitions make the latter a cycle, and the recursive call fills it. The grid column costs two further transitions after correction. With stages counted in the same convention as the finite extension on lines, the result is \(w_2=4,w_1=12,w_0=20\). In the preceding-arrow calculation \(w=l_0\iota_0 z\) starts in stage one, its closed translate in stage three, and applying the final column uses stage 24. Thirty stages suffice. At each call the programme is finite before choosing an ambient lattice dimension.

## Two local tests

The global index bound is a sum over primes and applies at all depths. It does not give a good estimate at a particular small prime when the scaling weight is small. At a specified place one can run the same lifting instructions on specialized graphs. A pole of exponent one in a scalar map has defect one on the domain modulo \(p^m\), yet no everywhere-defined linear map need be close to it. For example the graph generated by \((p,1)\) meets the graph of every integral scalar map only at zero, since \(1-pc\) is a unit for every integral \(c\). The distance is \(2m\). This is why the local argument keeps relations.

For two maps an integral input-output pair for the composite fails to have an integral intermediate point only through the domain of the first map. Conversely extra reduced witnesses cost at most the missing domain of the second map. This bounds the discrepancy of the two graph constructions by the sum of the two clipped pole lengths. Applied to each matrix word, this is the charge used when an identity is invoked on a local history.

For a flag, elementary divisor losses at the successive grade projections multiply as indices. A particular interval consumes two disjoint parts of the index list, one beyond its upper endpoint for taking a preimage and one in the interval for taking the projection. Therefore a maximum over all intervals and depths is bounded by the same total. This avoids a factor depending on the number of chosen intervals.

## The regular-pencil limit of the construction

When one initial matrix \(S\) is an isomorphism, the abstract spaces at every width can be identified using \(S\). The generator \(T=S^{-1}T_0\) then yields the vertical column \((1,T)\) and horizontal row \((-T,1)\). Recursively use quotient structures above the initial pair and subspace structures below. All subsequent covolumes and their second differences can now be calculated solely from the initial pair, before a claimed law of degrees is used. If compared with independently specified later bundles, their actual metrics must still be recovered.

It is tempting to omit the second-difference tests once both maps on the initial pair have small inverse costs. In b24:later the two starting spaces even have constant slopes. With \(q=2^m\), the starting column and row have unit maximal minors in normalized real coordinates and primitive images at every prime. Modulo \(q\) both vectors \((e_1,0),(0,e_1)\) lie in the old column. In its quotient they vanish, forcing the next column to kill \(e_1\) locally. The excess inverse cost is at least \(\log 2\), including when the first two costs are arbitrarily small. The obstruction is already present in the one-axis recurrence before any mixed sections are requested.

## Remaining construction

For arithmetic use on a curve, the available tests must be obtained in a single order of choices. First determine the angular and width precision and the translations, then the two meshes and basic grids with their required domain, pencil and identification accuracies. The ranks of cylinders and the errors in close neutral presentations must survive every prescribed tensor product. The slot lower endpoint degrees and the common shifts have to be included in the prices of mesh and rank variation. Coded witnesses for those inputs, or a quantified response supplying them when the order of choices is more intricate, remain necessary. The finite recovery estimates do not establish that response.

