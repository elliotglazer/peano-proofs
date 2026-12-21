# Working notes on the ordinary upper comparison

## What failed on the common coefficient space

The comparison in `teams/18/aggregate.tex` uses one chosen rational coefficient system for the masks, section lifts and all price tests. In the last-column example the charged common coefficient returns are broad enough to force cancellation of the would-be gain. The same problem recurs with mixed masks if one filters the lattices by common coefficient coordinates and pays all successive quotient indices. Changing the angular pairing alone cannot fix this.

There are two natural exits in the elliptic construction. At two critical widths a small section cut has an image at the upper width. The image changes by a scalar at the upper width with small normalized price. Its low representative need not admit the same scalar at small price. The other exit changes the bundle of sections itself by a mixed width. At the split points one has controlled external products. Between them the maps on a quotient of sections are induced by the pencils. The local inequalities need only one direction of comparison. The second exit gave the shorter proof.

`teams/18/intermediate.tex` records the first calculation because it isolates the extra freedom in choosing competitors. For a fixed threshold add a small positive multiple of squared rank to the score. If a translate has normalized leakage above \(\xi\), comparing meet and join with that translate adds at least \(2\kappa\xi^2\) to the total score before the grade and scalar costs. One radix grade improves. At termination there is a bound on the accumulated degree loss and on every challenged leakage. The single low specialization defect is charged to the degree of the joint image. Its degree cancels the term in the low incidence inequality with exactly the opposite sign. Charging one such loss per test gives a different bound.

The improved cuts need not be nested. Sort by join and meet on a common uniform subdivision. The directed scalar leakage is submodular since \(D\mapsto D\cap uD\) preserves meets and its value on a join contains the join of its values. Sorting preserves the integrated estimate for each scalar. A first attempt took the maximum over primes at each sorted threshold. This loses the number of primes. Keep the two signed losses per hit separately, integrate each in the threshold first and sum the durations. Also, unweighted sorting on a mesh of unequal lengths is insufficient. Equal length subintervals fix this.

## The high band

In `teams/18/twisted.tex` let \(w\) be the scalar width, \(T\) the high mass and \(R\) the lower endpoint of the high denominator band. The shifts \((L\lambda_i\pm t_i\mu_i/L)^2\) give split comparisons with vertical displacement \(u=L^2\sum h(\lambda_i)\) and horizontal displacement \(v=L^{-2}\sum t_i^2h(\mu_i)\). At \(w=T\), critical evaluation from a neutral tape gives nonnegative degree on every quotient. The upper call at zero is bounded by the whole split degree. Its extra price is at most \(Tu/R+Tv\). Increase \(L\) after fixing the mass, then increase \(R\). This resolves the upper support of the bare high term even for cuts selected after seeing the twist.

The hard part of the route through the varying high threshold was the projection of an arbitrary high cut to little phase pieces. Put \(C_j=A\cap V_j\) and \(S_j=C_j+V_{j-1}\) on a fixed chain. The loss on replacing the sum of reductions by the reduction of the sum is bounded by the specialization defect of
\(C_j/C_{j-1}\to S_j/V_{j-1}\).
This map is independent of the active offset and the chosen power. Summing its losses over primes and then over \(j\) leaves \(-d(A)\) once. That is the coefficient needed against the adverse cut in the objective. The estimate is `b18:twgrades`.

## A smaller section comparison

The useful observation from the critical-profile comparison in `teams/18/direct.tex` is the inequality
\[
 |\mathrm{coker}\,a'|\le|\mathrm{coker}\,a|+
              |\mathrm{coker}\,b|
        \qquad(a'f=ba).
\]
Here \(a,a'\) are the evaluations at consecutive positive pencil steps and \(b\) is the target step. The rank of \(f\) can change substantially. Its cokernel never enters. At the lower split use this in generic rank. At the upper split read the very same inequality backwards on local lengths. Both comparisons refer to the same mixed evaluation. This was the reason to use the imposed thickness in the kernel problem. The sum of the containing box masses could be much larger.

At the upper split one can initially assume a bound on all subdegrees. Only \(w-\mu\) multiplies the slope bound because the charged image is the mixed kernel. Later I used one fixed horizontal tail. Choose a large strike before selecting the width gap. The bound then splits into the strike times the width gap plus the call of the upper split. The degree polynomial at the whole object needs even less. The comparison at one positive diagonal controls the polynomial coefficient of a horizontal square on every line of mixed variables. Its upper bound and positivity force it to be constant. Apply square affinity again to identify the pure second derivatives in the mixed entries. After these diagonal quadratics are removed, a highest separately affine monomial of degree at least three has a positive sign on some ray, contradicting the quadratic upper bound. This proves the degree truncation without a recovery theorem for all subobjects.

## What has to survive the second restriction

A split pencil can be checked by ordinary integer operators. For a primitive pair \((a,b)\), solve for a power of a fixed small good prime as a combination of \(a^j b^{m-j}\) by the successive congruences in `b18:twbezout`. Its extra coefficient cost is at most one step. The cyclic equations on overlapping length-\(m\) lists force a hypothetical degree loss in the column to repeat \(m\) times. A single local unit coordinate and the price of the chosen radix rule out that loss. For the translated cone, an upper containing column gives the whole annihilator of the centered cut on dualizing. Checking just one translated rectangle would miss the rank statement that identifies the annihilator. The integer calculation takes place on the first carrier. No descent of an arbitrary moving matrix through a later selection follows from it.

`teams/18/packettapes.tex` instead uses only strict level comparisons between the two carriers. A polynomial \(f+Yg\) vanishing to order \(j\) at both signs of the point with \(x=p/q\) forces \((qX-p)^j\) into each coefficient polynomial. Divide at the end with larger leading coefficient, reversing the list if necessary. Counting both labels and projecting to one gives a rank deficit \(4d^2 k^2 H+Ca^2\). In a product one must multiply the error at the current factor by the ratios of the still unused ambient spans to their depths. Thus prescribing one common depth on all axes need not work. Take the last depth first and finish with the first, then choose the integer multiples large enough. The simplex projection has factor \(1/r!\). The proof obtains neutral quotients and convergence of pencil ranks. It does not determine the price of all thick profile restrictions.

## The induced coefficient intervals

The principal calculation in `teams/18/pointupper.tex` uses the matched interval construction of `teams/12/point-descent.tex`. The numerator and denominator of the coefficient interval can separately have very large rank. Applying the local mask error bound independently to the two ends would be useless after normalization.

At a fixed index evaluate into one thicker bar for the whole ordered list of a prime's powers. The old maps are epic on the two induced endpoints by `b23:induced`, so their maps on the interval are epic. The thick source maps simultaneously to all duration rectangles and the section image lies inside that common image. Dualizing gives the inclusions needed for the polygon of `b06:row`. This counts all the pairs without treating the three edges of a triangle as independent. Apply each step approximation on the interval itself. The cost of a discrepancy of generic rank \(e\) is at most \(D e|A/B|\). Only the final length test on the actual regular quotient passes to the limit. In particular no new choice of a local displacement on the mixed diagram is used.

For \(N\) imperfect pencil maps, the loss on a single kernel under the product of its predecessors is bounded by \((u-1)c+\binom{u-1}2d\), where \(c\) is a bound on a paired column defect and \(d\) bounds the rank of a commutation difference. Earlier kernels have images whose total length is at most the other \(\binom{u-1}2d\). Summing yields the polynomial tolerance in `b18:iufinite`. Fixed integer scalar losses can be retained separately. No assertion that there are \(N\) distinct residues in every tested residue field is needed.

## Choosing just one layout

A single threshold in the mesh-weighted price estimate gives the constant part \(A=8+z\) of the imposing profile. It has to be the same on all positions and layouts for the independent-cell argument. Different threshold choices would introduce extra jumps into the scalar estimate. Take the prices on each box at its mass width before subtracting the linear width term. All are nonnegative there. They dominate even a later menu selection. Their sum over a layout is an additive upper bound \(B_L\) on the actual unmarked residual.

At the numerical truncation the score
\[
 r-\tfrac18+2h(I_L-1)+2\mathcal T(g_L)-A^2K_0[g_L,g_L]
   - B_L-\rho-I_L/(1024(r+1))
\]
has mean at least \(5/8\) if the witnessed index is smaller than \(r\). Here \(h\) is the trace of the adjusted Gram matrix. This part uses the unmarked short test and the scalar estimates, before any point extension. A score above \(1/2\) can therefore be selected first. Each conditional mean can be calculated from one- and two-cell terms. Only this chosen layout needs the point comparison.

## Fixing the scalar width

The small full box in `b06:ufill` deals with a small gap above the target mass. To prescribe the scalar width in advance, first scale every thickness and the point displacement by a common rational \(c\). This scales the price allowance by \(c^2\) directly in the ordinary ramp proof. Take \(w=1\) and \(c\mu\le 1/2\). The extra full box can now have mass close to one. If we discard all its prime products, an unmatched term \((1-c\mu)c\nu\) remains. This is often much larger than \(c^2\).

Place the new full box to the right, at small frequency, on a log interval of length between \(1/32\) and \(1/16\). Its scalar weight \(q=16e^{-x/2}\) on that interval can be made arbitrarily small. The full continuous plus prime-power cross contribution is controlled by the scalar rectangle bound on \(K_0[cAg,q]\), uniformly in the separation. This recovers exactly the missing continuous term. The price error of the full box is quadratic in the maximum of \(q\). The extra powers of order at least two cost \(O(c\nu e^{-\Delta/4})\) by elementary summation, where \(\Delta\) is the minimum gap. Hence one can retain only first powers on the extra crossings. Those primes are larger than any prime meeting two old positions. The cost of this fixed width is an enlarged finite range of primes, all specified before the point extension. A mixed evaluation with the full new target is a generic isomorphism by `b12:prank`. Its determinant inequality leaves no small-kernel estimate.

## Unknown centers and the eight quotients

On a circle \(\operatorname{Re}(\gamma\bar j)^2\) can vanish identically. We therefore average all four coordinates before using a second moment. For a fixed angle and its right translate the sum of the coordinate products is \(\operatorname{Re}h\). For the horizontal determinant calculation the four conjugations \(s\eta\bar s\) average to the real part of \(\eta\). This cancels the unknown imaginary entries of the tape. It leaves \(V_{ij}G_{ij}\), with \(V\) known only to be positive semidefinite with the prescribed diagonal. Taking nearly orthogonal rational rows makes the off-diagonal contribution small.

My first treatment of an unknown fixed left multiplier used a finite net of old profiles and paid its cardinality in the mean bound. In the smaller variant the profiles stay fixed. Use \(J_{u s}\mu_i=\sum_e u_e J_{e s}\mu_i\) for rational unit \(u\). This is a rational linear combination of four existing horizontal coordinates, so its use requires them jointly. The full box cancels from the signed difference of the two target grades. The four signed differences in `b18:iureading` on the remaining pieces form the vector \(a_i=cG_{ii} I_L\kappa\). The absolute value of their sum, with a tolerance of \(c/32\), is all the aggregate test needs. A rational stereographic net can be fixed before the readings. There is no price factor for its size.

With different centers one can use different \(u_i\). The off-diagonal price then involves imaginary tape readings again. At the fixed scalar width a four-point difference on the neutral probes gives a uniform absolute bound for those entries before choosing the ordinary frame. The tighter tolerance \(1/(64r^2B_r)\) on the frame absorbs all of them. This variant assumes the simultaneous rank, degree and probe comparisons on the resulting rows. It does not construct an arbitrary family with different centers.

## A shorter way to keep width one

The far-box construction fixes both the scalar base and the zero vertical center. The second condition can be dropped in the point system. This gives a shorter choice, `b18:iuoriginal`. The ordinary masks stay at their original scale and the base width is one. Once the ordinary score selects a layout with mass \(\mu\), choose a rational \(t\) with \(v=1+t\,\operatorname{tr}G\) slightly above \(\mu\). The vertical diagonal \(tI\) has neutral section rank \(v\). At every regular quotient its price changes by exactly \((v-1)\nu\), so \(d_t-v\nu=d_0-\nu\). Its signed mixed derivative is unchanged by affinity. The remaining gap \(v-\mu\) can be absorbed by one small full box at the old price bound. Projection onto the old targets gives the entire requested local loss. The original prime list suffices.

For the ordered test, a vertical translation shifts only the tape block in the paired split products. Its real derivative is constant because the tape rank is affine. The imaginary entries can be recomputed at that split and cancel in the common-center average. Even for separate centers, taking probe steps comparable to \(\sqrt v/(8(r+2))\) gives an absolute bound on the contractions. Both numerator and denominator in the difference quotient scale by \(v\). This removes a possible circular choice of Gram tolerance. If the finitely many horizontal upper calls are controlled before \(t\) is chosen, the small box can be omitted by `b18:iunobox`.
