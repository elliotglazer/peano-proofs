# Working notes on prices, reused cells and the terminal polynomial

## Why the five comparisons are local

I first tried to make every intermediate image a named operand on the receiving history. This was too strong. Even a scalar change of a polynomial power can change the primitive input for the next divisibility request. The first useful observation was that in the graph \(G_s=\{(x,z):f_i x=\pi^s z\}\) projection to \(x\) is generically an isomorphism on every coefficient predicate. The local test uses the actual primitive graph at that depth. Its generic data can be inherited from \(B\), even as the depth changes. Four other comparisons involve the same two original testing rows \(T_n,T_{qn}\).

The edge-grid calculation has three costs that need to be kept distinct.

* The permutations and intersections are literal. Each new edge may meet every current cell. On \(l\) edges I paid \(20(l+n+1)^2g^l u\) in normalized rank. This is expensive but it multiplies the old splitting tolerance only. It never multiplies a preselected angular or polynomial error.
* At a prime the addition kernel on an unrestricted edge limits the one on all its saturated subcells. Its length divided by depth decreases with depth. Hence only the shortest requested positive depth at this prime is needed when making the edge measurements. The target uses a full marker space. The cross terms are tested generically.
* A self-pair law alone does not give the needed conditional variance. I used the centered product on two unrestricted copies against a third unrestricted copy. After that, the Gram estimate compares the empirical average on copies of a given spectator with that on the unrestricted copies. The anchor, which can be a graph or a product of two previously named cuts, needs only its cylinder splitting. Tiny anchors are discarded by the absolute bound before the numbers of copies and the high-accuracy grid requests are chosen.

The actual lower comparisons first adjoin \(T_n\), then \(T_{qn}\), to the short shifted image. The upper comparisons adjoin \(T_{qn}\) to the first incidence, \(T_n\) to the second incidence, and the shifted graph to the short bracket. These directions are the ones needed to cancel the two positive ranks. Only the spectator list \(B,T_n,T_{qn}\) and the terminal spectator below needs the original angular tests in the pure subspace case.

## A grading which can be used in a determinant

The naive idea was to restrict to the intersections \(Y_j=Y\cap D_j\) and use \(d(Y)\) to bound their total negative degree. This runs in the wrong direction when there are large indices. The other idea was to project to the grades, where quotient degree is controlled. This loses the local inclusion into the original edge. I kept the entire preimage of each graded term, including its overlap with earlier cells. In increasing order of weights it is

\[
 V_j=D_j\cap((Y\cap F_j)+F_{j-1}),\qquad F_j=D_1+\cdots+D_j .
\]

The excess over the actual intersections costs at most the original missing rank plus the excess of the list. Each suffix carries the lower bound on a quotient of \(Y\) through the same terminal \(Y\cap F_g\). The differences of consecutive weights are nonnegative. This lets the suffix inequalities pay that terminal defect once. The upper call on the missing quotient combines with the signed deficit of the list by cancellation of \(d(F_g)\).

For the terminal determinant take \(Y=B\otimes S\) on two independent coefficients, where \(S\) is a near winner on the old auxiliary factor at strike between \(1.20mM\) and \(1.25mM\). Its rank is at least \(1/32\) by testing the entire auxiliary. Its lower quotient estimate uses that same optimization. Optimizing the auxiliary serves only to keep a thick part with lower degree. There is no need to transfer its price across two registers. Move the graded pieces to the shared old ambient by clamping to \(P^2\cap S_0^2\), using the weighted distance of \(P\) and an upper tail on the old quotient. The new source still maps to the old tested endpoint. The index of its image is paid simultaneously over all primes, using the old two column tests on the kernel and saturated output.

For a quotient this became more delicate. Clamping to the upper term first and taking the quotient by its actual intersection with the new lower strip gives a source with quotient lattice. Saturating this source in the old quotient before testing local images could enlarge the images. I kept its original image lattice, and used the contraction to the saturated parent only in the degree inequalities. Intersections of two reduced strips need not equal the reductions of their intersections. The sum of such extra lengths over the cells is charged to the old addition kernel and the generic missing rank, even for two strips with a large index in their sum.

The upper tests on old parents are different. Repeat the fresh coefficient and use one grouping per placement of the old edge. After lifting an arbitrary competitor, grading, summing the signed corrections and averaging, the new weight is the empirical average of the old edge weight. The original unrestricted centered moment suffices here. To prevent a circular error order, the variance multiplies the lower cutoff \(Q\) in the call estimate. The much larger cutoff \(U\) can be chosen after counting all the cells.

## The first solution to the price problem

My initial calculation used
\[
 C(K,p)=\inf_V(-d(V)+p\Delta(V,K)),\qquad
 I(p)=\inf_V(-d(V)+p\Delta(V,K)+a j(V)).
\]
For a local image divided by depth, Lipschitz continuity costs one, including for a literal intermediate elementary order. Thus
\(C(K,p-a)+a j(K)\le I(p)\le C(K,p+a)+a j(K)\).
To get an upper bound on the first image, the required price signs are \(I_1-I_2\) and \(C_2^+-C_1^-\). Measuring only one of them would lose the reference price.

On the dual parent the positive generic flag is the join of the two old annihilators. The local reference is the actual image of the transposed matrix at the requested depth. A Smith basis gives an ordinary flag with those window lengths at that prime. The rational line of a generic nonzero transpose would instead be primitive and could give full length even when the actual matrix is divisible. This is why local image registration is a real condition. The direct sum at rational multiplicities \(k(q)/(t v_q)\) works because the simultaneous modified lattice splits by blocks. Using the total prime weights on each summand would overcharge the local test.

I obtained a two-sided formula for the uncharged price by two uses of the fresh comparison, with weights \(h\) and \(1-h\). For the separated model the reference is a lower set of independent product grades. The cell grades taken in any linear extension dominate the direct images at a given product grade. The total discrepancy is bounded by unsigned missing ranks of the old rectangles and the one grid excess. For the two tails, positivity then lets one sum in each coordinate separately. For the degree itself, summation by parts on plateaux of the right endpoints of a lower set requires only the old opposite boundary as spectator. I tried to use all the fine slope grades as simultaneous spectators. Their possible tiny ranks make this a poor order of choices. Truncating first and using the old late tails removes the dependence of the angular precision on the final size of the grid.

In two interval presentations the lower endpoints do not coincide. The raw price on a cell is computed on preimages between the two endpoints. Moving a preimage first by intersection with the other upper term, then by sum with the other lower one, is nonexpansive relative to the new reference. It costs the indicated two tails, rank errors and a change in the constant \(d(L_j)\). The actual quotient call is between this raw call and the raw call plus
\[
 d((P_j+L)/L)-d(P_j)+d(L_j).
\]
This is a positive metric and index correction, which the small examples detect.

## Shortening the transfer

There are three further simplifications.

1. The worst prime can be selected by a rational image computation on the already fixed first list. Extension to the second measurement is needed for that one query. This argument fails if the first list can be revised after the choice of prime. A direct sum gives the alternative when simultaneous tests are available.
2. The signed charged comparison can use two finite principal flags on a single register. First take near maximizers at a descending mesh of strikes for charge zero and full charge. For a charge reduction, require an additional strike separation at least the full charge. Replace each interior witness by the sum of all witnesses preceding it in this order. The accumulated deficit is bounded by their number times the initial deficit. There is no iterative loss from summing previously enlarged witnesses. The two resulting flags satisfy \(P_0\le P_a\le P_0+A+w\), where \(A\) is a rational upper enclosure of \(a\) to within the mesh \(w\). This avoids a comparison of a logarithm with a mesh endpoint. Subtract the negative traces at the same penalty. Both \(p|K|\) terms cancel. The positive observable \(T\) is a sum of actual rank increments divided by \(A+w\), bounded by the original rank. Its error from \(j(K)\) is at most \((C(K,p)-C(K,0))/(p-a)+(4e'+2wR)/a\). No equality of the two uncharged prices is needed.
3. Only an upper bound on \(C(K,p)\) remains. The product-degree calculation above can thus be shortened. Use the same grading as for the terminal determinant on the separated receiving product, clamp it to the old common upper term, and project. Saturation is allowed here since only a generic competitor and a lower degree are needed. This saves the degree comparisons on every boundary spectator. The uncharged price allowance is proportional to \(p\), so first choose \(p\) from the quotient bounds on the two actual cuts and only then specify the weighted swap accuracies.

The price witnesses entering this last step must have lower bounds on their quotients. A finite price alone on a given row does not guarantee that, because it can discard a tiny subspace of arbitrarily negative slope. When the common HC objective is minimized over actual ordinary cuts with price \(-d\), its generic exposing score gives the quotient inequality directly. A small additional strike, within the original common-objective slack, gives room for the secant comparison. A finite price in the individual comparisons works too if its penalty dominates the actual Lipschitz coefficient of that common objective. The conditions on the admitted records and that coefficient are necessary hypotheses of this route.

## The residual comparison

The comparison of the bounded sums concerns actual paired tests. Minimizing separately on two ordinary tables alone does not make those sums comparable. A transported physical flag need not be the second numerical principal flag. I kept both formulations. The HC one-position construction uses an upper comparison on the joined trace after a second, finer strip is chosen. Taking that strip smaller after bounding the dual scores avoids multiplying a coarse strip error by a diverging exposing coefficient. The bracket test can instead use a single upper measurement on \(R-T\) at the chosen prime. BG preserves such a test on an admitted linked history. It does not construct that admitting family.

A counterexample uses ordinary monomial bases, with first jets at \(2\), second jets at either \(2\) or \(-2\), and the transpose of multiplication by \((x-y^q)^r\). I first considered single evaluation lines, but they have vanishing normalized rank as the index grows. Taking thick jet intervals fixes this. In the matching system the factor belongs to \((q,z,h^q)\) in the jet coordinates, so the \(r\)-th power kills all the indicated short jets. For the opposite sign its constant coefficient is a unit. In both systems the rational rank is full. The sign change preserves the entire one-position price calculation and the generic and local data on both partial contractions with a whole factor. It also preserves all coordinate flags. This demonstrates why a comparison using the relative position of the two chosen rows at the prime survives the reductions. It leaves open whether the full arithmetic construction forces precisely that comparison.
