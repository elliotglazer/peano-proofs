# Working notes on ordinary angular and local measurements

Proof (`teams/11/weak-ordinary.tex`) · Author review (`teams/11/ordinary-review.md`) · Exact examples (`teams/11/ordinary-check.py`)

## What an ordinary return has to accomplish

In the previous construction (`teams/11/weak-costs.tex`) the return criterion **b11n:leaves** uses a common generic rank diagram. The physical comparison then requires a list of local modules on the same ordinary coordinates and a large total duration \(T\). The relevant small number is
\[
              (4M+2b+2\zeta)/T.
\]
Here \(M\) bounds negative distance pressures, \(b\) is the sum of the errors in local length and \(\zeta\) covers the ordinary optimization deficits. Increasing \(T\) before finding out that \(b\) is proportional to \(T\) would give no improvement. Also the comparison requires the old coordinate identifications on further tests. An unrelated subspace agreeing only in dimension is inadequate.

I separated three calculations.

* For the ordinary generators I wanted the local modules for every exponent with one uniform additive error. This is the two-axis calculation below.
* For the first angular measurements I wanted the law of the joint cells, the signed old cycle numbers and the charged restrictions at the same physical index. The law alone admits a simple finite realization. Keeping operator incidences is a stronger condition. I obtained a construction with the original operators for exact pair decompositions, and a second one using a quantitative coordinate repair.
* For the neutral coefficient system used to derive the cycle relations, I checked whether the original separating flag could also be a flag of ordinary vector spaces. The two gates already give an obstruction uniform in the dimension of a spectator.

## A cost for a mixed test

I first considered summing the excess at each test level independently. If \(X\) is the tested indicator and \(M_1<\cdots <M_a\) the testing flag, that estimate charges \(h(X)\) at each level. It is useless when the whole tensor has a prescribed price equal to the sum of the prices of its factors.

Use \(X_j=X\cap M_j\). The generic pairing is obtained by a full minor of the inclusion of \(X\) whose row counts on all prefixes are the minimum possible, namely \(\dim X_j\). In the local minimum of score plus order use this same pattern, minimizing orders separately on the diagonal blocks. The price of the block at \(j\) is a colength against \(M_{j-1}\), bounded in total units by
\[
 h(X_j)-h(X_{j-1})+h(M_{j-1})-h(X_j+M_{j-1}).
\]
The first difference telescopes. The last term has the favorable sign. This pays \(h(X)\) once. At infinity keep all minors with this pattern. The sum of their squared moduli is the product of squared projection volumes, exactly the losses at infinity of those same blocks. This avoids charging the infinite places a second time.

For general tested flags the indicator costs add with the positive score differences, defining \(c(Z)\). The determinant increments of a tensor flag are the height increments of the factors times the opposite grade ranks. After multiplication by the sum scores, the cross terms are zero because each whole coordinate space has height zero. Thus \(c\) is additive and all the remaining price is charged to the test, bounded by the oscillation of \(Z\) times the sum of the test prefix heights. The levels of a fixed ordinary test built by equations with entries of log size \(o(K)\) have just this small total height. Mixing any collection of positions in that matrix is harmless.

### Identifying the local metric quantity

The weighted-minor expression must agree with the metric comparison in the charge calculus (`teams/10/proof.tex`). For finite places the useful function is
\[
 F(t)=\frac1R\sum_i a_i(t)^2-\frac{t^2}R\sum_i x_i^2,
\]
where \(a_i(t)\) are successive differences of the largest weighted exterior minors. Weighted Gaussian pivoting shows their slopes are a permutation of \(x\) on each linear piece. At a break the slope jump of \(F\) is a sum of successive gaps of \(a\) times the slope jumps of convex maxima of affine functions. This proves convexity. On the last segment the constant terms of the strict prefix sums are the negatives of the desired local log enlargements. After adding \(2tJ\) the final slope is zero and the intercept is nonnegative. This gives the two bounds at every \(t\).

At infinity the same \(F\) is given by a trace of a squared matrix logarithm. Differentiating twice gives nonnegative coefficients
\[
 (\lambda_i+\lambda_j)(\log\lambda_i-\log\lambda_j)/
  (\lambda_i-\lambda_j)-2.
\]
The limit at equality is zero. Polynomial approximation on a positive spectral interval justifies the derivative at repeated eigenvalues. The last-interval argument is replaced by dominance of the unique largest prefix column of the exterior matrix at each strict drop. This also proves the squared metric inequality on arbitrary interpolation lines. To check contraction from the generic metric the operator on each exterior power is unitary before the two weight changes. The zero pattern of its entries gives a comparison of all threshold sums of squared coordinates. Summation with decreasing exponential weights gives the exact operator estimate. Estimating each entry separately would have introduced an unnecessary dimension error.

## Long-window equations

For an integral matrix \(P:A\oplus C\to B\), take its graph. First meet with the input axis, then project the resulting kernel to \(A\). The local projected kernel \(D_v\) may differ in both directions from the reduction of the generic projection \(X\). The first local operation spends at most \(h(\Gamma_P)-h(\ker P)\) and the second at most \(h(\ker P)-h(X)\) in total length over the disjoint places. Thus
\[
              h(X)+\sum_v \Delta_v(X[v],D_v)\le h(\Gamma_P).
\]
On a network retaining both outputs of a comparison the potential is twice the sum of heights plus the sum of errors. Both the meet and join suffer the excess, so a potential with coefficient one is justified only when one of the outputs is discarded. For arbitrary old \(Z\) with the pressure bound, the identity comparing rank and local distance pays a further twice the excess against \(X\). This proves the direct return estimate in **b11o:answer**. A high power of one prime suffices. Repeatedly counting the same layers would be wrong.

## The obstruction from the separating flag

The auxiliary flag in the separation argument (`teams/25/separation.tex`) is read by a valuation. I tested the stronger demand that one could compute its ranks by ordinary intersections. Put \(A=\mathbb R^D\), grant an arbitrary factor \(V\), and let \(X\subset A\otimes V\) have orthogonal projection \(P\). For each gate \(g\) on \(k\) copies, \(\ell_g\) is the rank lost modulo the original space, divided by \(k\). Put \(Q=D^{-1}\sum P_{ii}\). A diagonal gate \(B\) using pairwise distinct permutations of the bit positions detects the off-diagonal blocks in squared Frobenius norm. Indeed the relative permutation fixes at most half the bit strings. Diagonal blocks and Walsh-translated diagonal blocks are orthogonal after removal of \(1\otimes Q\). This gives
\[
     D\operatorname{tr}(Q-Q^2)\le4\ell_U+6\ell_B
\]
for the orthogonal Walsh matrix \(U\).

The tempting next step was to round \(Q\) spectrally and read the rank distance from the Frobenius error. This fails for arbitrarily small nonzero angles in high dimension. The repair uses that every invertible change of the metric on \(V\) preserves both rank losses. First handle the case when
\[
    2\dim(X\cap A\otimes W)\le D\dim W
\]
for every \(W\subseteq V\). For an orthonormal basis matrix \(C\) of \(X\) consider the ratio
\[
       \Phi(g)=\det(C^t(1\otimes g^t g)C)/|\det g|^D .
\]
On invertible contractions this is bounded below by a positive constant depending on \(X\). In a singular basis in increasing order, take rows in decreasing order until obtaining a basis. The number in each prefix is at most half its ambient dimension. Some minor obeying all these inequalities is uniformly bounded away from zero by compactness of the orthogonal group. A single term of Cauchy–Binet gives the desired lower bound.

If \(v^tQv>2/3\), contracting by \(1-vv^t/8\) decreases the ratio by a factor at most \((27/28)^D\). A finite net and slack give \(Q\le3/4\) eventually. Now the trace defect above controls a quarter of the entire rank. This proves the low-density case. In general choose \(W\) maximizing the excess of twice the intersection dimension over \(D\dim W\). Both the projection to the quotient and the orthogonal complement of the intersection on the high part satisfy the low-density condition. Their losses add to at most the old losses. This gives the bound on the rank distance to some \(A\otimes W\). The swap fixes the latter space. The shear has half the Walsh rank loss. After integration the final comparison is
\[
                  \rho_1(S)\le32\rho_1(J)+24\rho_1(B).
\]
For the two upper tests and bounded scores in **b25:sepgoal**, at \(n\ge2^{40}\) the right side is strictly below the lower bound \(1/4000\). This rules out a blanket ordinary return of the auxiliary separating flag, even with spectators. The proof does not assert an inequality on the abstract marked valuation.

## Taking an actual passive reference

For exact ordinary pair idempotents, the decisive observation is obtained by taking matrix entries on two different spectator positions in the overlapping triple identity. All coefficient matrices on the retained leg commute. Decompose that leg over a splitting field into joint generalized eigenspaces \(V_b\). The nilpotent parts cause no error. Restricting a pair idempotent to \(V_b\) gives a commuting idempotent differing from its value on the character by a nilpotent, hence equal to it. This yields all unary projections from one passive position.

The danger is the height of the choice of a character. An arbitrary eigenvector may have poor arithmetic height. Filter the passive factor by partial sums of the \(V_b\). For a pair cell \(C_\alpha\) the image of its next grade is \(B_b\otimes U_{b\alpha}\) for \(B_b=V_{\le b}/V_{<b}\). Passing to induced norms there is contractive. On summing the determinant estimates over \(\alpha\), the terms involving \(d(B_b)\) telescope to zero because the sum of the unary ranks is one for every \(b\). This proves
\[
       \sum_b r(V_b)\sum_\alpha h(U_{b\alpha})\le\sum_\alpha h(C_\alpha).
\]
Repeating the argument on a word including all the edges to the same passive position pays the full sum of cell heights once. Exceptional ranks and the defects of old generic predicates average with exact equality. The self-pair of the new letter is the identity, so it wins the finite angular score.

For an arbitrary residual predicate the problem is that the true induced grades of a reduced cell may have more intersection than the generic grades would predict. Take the image of the original reduced grade inside both the predicted and the actual grade. The sum of the cokernels on either side is bounded by the finite part of the same determinant estimate. A further loss in adding the unary intersections is paid from the remaining unary determinant deficits. This gives the single deficit in **b11o:localdef** with no factor of the duration. The old predicate need not be a reduction of any generic subspace.

## Two ways to keep the arithmetic scale

One issue with the preceding argument is that the auxiliary extension could have very large discriminant. In a finite exact relative labelling each row distinguishes all genuine character types. Equality in one row forces equality in every row by the triangle rule. Equality also holds in the columns by reversal, hence on the entire coefficient algebra. Consequently each nonempty unary projection is a single character space. An automorphism fixing one fixes all the others, so all fields of definition agree. In an orbit of dimension \(s\) over its field \(L\), the columns from the conjugates of a local integral basis contain \(s\) copies of the matrix of embeddings of a relative integral basis. Its determinant squared gives the relative discriminant. This proves the small field estimate in **b11o:smallfield**, independent of the choice of passive observer.

For rounded labels it is preferable to avoid this field argument. Tensor an arbitrary base objective defined over the enlarged field with the full old \(Q\). The upper convolution estimate only needs a line flag on \(Q\), available over the original field. On its pieces \(Q_b\) use lower convolution by the nested old optimizers. Their calls have sum at most the call on \(Q\). The gap between the full and the summed positive parts of the unmodified slope laws is at most the determinant deficit \(D\). The function \(M(s-y)\) has nonnegative slope increments of total at most \(R\), the weighted rank. Testing its positive-part expansion pays at most \(RD\) in total. This proves **b11o:inherit**, with zero line error on a standard coordinate ambient.

For imperfect pieces pay for the successive overlaps using positive tails of the old products. A direct use of the positive-part expansion down to arbitrarily negative strikes would charge the missing rank times an uncontrolled strike. Replace the function by \((M(s-y)-M(s+T))_+\). This costs at most \(r(Q)M(s+T)\) and leaves only strikes at least \(-T\). The terms remaining in **b11o:imperfectbound** are the old tails, the old line bound, the missing and overlapping ranks and the observed degree deficit. This applies on the induced images in a controlled interval whenever these tests have been made on its parent.

## Coordinate recovery and numerical sampling

The pivot estimate uses the number \(m\) of nonzero Plücker coordinates. The product formula applied to their geometric mean and the Euclidean norm bound give \(KRh(X)\ge \log(m)/2\). If the rank outside one pivot chart is \(b\), every subset of \(b\) independent columns gives a distinct nonzero minor. Hence \(m\ge2^b\). A Laplace expansion of a full determinant gives disjoint pivots on a direct decomposition. For imperfect lists one first removes the overlaps by coordinate equations and completes by missing coordinate directions. Rank disagreement of coordinate partitions is twice the probability of disagreement. This turns the old edge groupings into the union bound in **b11o:approxbound**, preserving old operator graphs at their actual locations. The factor \(K\) in the estimate matters. The diagonal and antidiagonal of \(n\) identical pairs have scaled heights tending to zero while staying far in rank from the ordinary coordinate spaces.

Without prescribed old matrices, empirical sampling gives a model of all the angular numbers. A function on a word of length \(q\) is averaged over ordered injections into one large word of length \(N\). The second moment is controlled because disjoint injections give the product law, and the probability of overlap is at most \(q^2/N\). One array works for the whole finite list. Passing from injections to independent basis indices costs at most another \(q^2/N\). The resulting spaces are rational coordinate spaces, with every reduction and every cell decomposition exact. The same argument works for any collection of additional Boolean predicates whose simultaneous law and product readings are included. Conditional means of cycles give integrals on the events to which those means refer.

The example in **b11o:separate** isolates the distinction. Give four coordinates the signs \(++--\) or \(+-+-\). Let \(X\) occupy the first two coordinates. All old edge laws and incidences involving just one placement of \(X\) agree. On \(X\otimes X\) the positive relative label has rank \(1/4\) or \(1/8\). At strike \(-t/2\) the local call differs by \(t/16\). Including the mixed Boolean event fixes this example. A general marked graph changing the tuple index cannot be coded as a coefficient equation on a single tuple without an additional argument.

## A correction for permutation operations

I considered splitting the tuple labels separately over orbits of the permutation group of the positions. That would require estimating stabilizers. It would also require making sure that independently chosen bases on one word and its tensor extensions give the same arrows. Instead use the direct sum of all character spaces \(V_b\) on one letter. Addition to the original letter and projection to pivot coordinates in separate blocks are integral generic isomorphisms with the very same determinant loss \(\sum_b h(V_b)\). Every word uses the tensor powers of these two maps. They commute with every position permutation. This step retains the actual labels without requiring the old spaces to be close in rank to the pivot spaces.

For an integral comparison \(T\) the full local index divides into the subspace index \(f\) and the quotient index \(g\). On a local target with image deficit \(z\), an intersection can gain at most \(g+z\) on moving into the original space. This follows by taking inverse images and then the quotient by the lifted competitor. In the other direction an intersection can lose at most \(f\), from the kernel of the map on that competitor. The weighted per-place budget pays these from the corresponding degree terms. A comparison through two maps therefore uses one full determinant loss and the larger of the two target errors.

For additional old arrows transport their graphs as generic subspaces. Saturated reductions then preserve the inclusion with deficit bounded by the graph ambient index. An original integral arrow may become a partially defined relation modulo a prime power. For instance take \(T(x,y)=(x+y,cy)\) and the swap \(P\). The conjugate \(T^{-1}PT\) sends \((x,y)\) to \((cy-(x+y)/c,(x+y)/c)\). Its saturated graph has parameters \((x,y)=(cw-v,v)\) and outputs \((cv-w,w)\). Modulo \(p^k\) the projected source has colength \(\min(k,\operatorname{ord}_p c)\). This is why the local expressions in **b11o:pp** use graph predicates. For an arbitrary original local target one can choose its inverse image in the common direct sum and the image of that in the new coordinates. A sequence of intersections, sums and projections incurs only the stated finite index occurrences. The diagnostic script checks this example and the local bounds over small prime powers.

### Rounded labels and old graphs

For rounded labels a single passive leg gives a lower-cost alternative to splitting all the character spaces. On a good triple the old edge differs from the product of the transposed first unary label with the second by at most \((d+1)u\) per entry. Away from faces by this distance the coarse box is determined. Use the two pivot maps on the unary cells of the chosen reference. The transported old edge projections and their predictions commute, so the rank distance is controlled by the joint probability of a bad triple or a strip hit. The generic and local graph estimates apply before and after this replacement, including on the same additional old operator graphs. This supplies the measured comparisons with rounded labels as long as the original pair projections commute exactly. Arbitrary previously specified coarse boundaries require their own strip estimates.

## Remaining implication

The finite ordinary metric and graph tests, the exact or quantitatively repaired angular trials, and the scalar measurable model give separate ways of supplying parts of the initial list. In the original application one still needs the joint incidences of the elliptic operator graphs and charged masks on the angular source. The surviving operator predicates must have their actual old readings on the same register before conditioning. The gate inequality rules out resolving this by taking every intermediate neutral separating cut to be an ordinary subspace. The problem to isolate is the smaller family remaining after the derivation of the cycle identities, with its joint rank and window observations.
