# Simultaneous line codes and short markers

## The two inputs I worked on

The deterministic comparison in the three-charge proof uses more than an estimate of the rank of one matrix. The lower bound comes from global sections, a family of line restrictions and all their crossing maps. The upper bound uses projections chosen after seeing those same lines. A good position for one part does not guarantee a good position for the other. I looked for a single literal calculation with all these ranks and projections in one space.

The marker problem has a related dependence. An independent choice of a good scalar curve for each direction will not compare a node, its seed and its transported images. The object to hold fixed is the ordered tree on the same signal and the same spectator. The short test only moves one compensated pair at a time. This fact substantially reduces the marker theorem needed.

## The line codes

### Height and loss from the actual through space

Let the carrier be an arbitrary finite dimensional vector space over the coefficient field. I first tried comparing the sampled constraint subspaces directly in coordinate bases. This would require a simultaneous basis for a family of three or more cuts. Three different lines in a plane already rule that out. Grading into a different basis at each intersection can improve each pair in isolation while destroying the crossing maps.

Instead take the span over the function field of the sections through the actual cuts. The generic rank is a and the height h is minus the sum of the minimum valuations of the maximal minors of any spanning basis. At each place divide by a minor of least valuation. The resulting pivot basis gives the saturated fiber, including where every original section vanishes. Using the unsaturated evaluation of a chosen section basis would lose rank exactly at the places where the count needs to record a defect.

There are two useful dimension calculations.

* From the graph of a generic plane, the cost of obtaining vector sections regular in the degree-k frame is bounded by the sum of its local pole multiplicities, exactly the Pluecker height. This gives at least ka-h sections.
* Use independent actual through sections as the generic basis. In a saturated local frame their determinant has order d. The possible coefficient principal parts have total dimension at most d minus the codimension of the imposed fiber condition. The remaining everywhere regular coefficients are constant. This gives the reverse inequality with additive a.

The additive a becomes at most one unit of 1/R per cut after normalization. Integrating produces the loss term m times the mean absolute score error on the core, in addition to the height. This term is what allows clipping the sampled projection and carrying its norm penalty back to the generic candidate.

A different calculation controls pairwise discrepancies even on a small set of new positions. Pair the decomposable exterior product of U with that of the annihilator of V after contraction to the generic rank of the pairing. A nonzero scalar contraction records every rank drop with multiplicity. Thus the sum of all drops costs only the two heights. This suffices for replacing positions at a fixed trial.

### Why height alone is too weak at the marked lines

For a probe of size comparable to the original block, multiplying the movement estimate by the size loses the entire available factor. I needed an estimate in terms of unused energy. I took the subspace generated in pole degree t, then performed the dual operation on the annihilator. These compressions preserve flag nesting. Each lost rank saves t units in height apart from a bounded endpoint error. Pairing the generators of one lower compression and the annihilator of another upper compression gives a minor of order j and degree 2tj. On b distinct positions one pays only the multiplicative factor b/(b-2t) on the discrepancy, plus the four compression losses.

For recovery on a random ordered pair P,Q replace Q by an independent Q' conditional on P. Both recovered planes are close to the prescribed cuts on P. The compression comparison propagates their proximity to the generic point and therefore to Q'. Translating the variable once at random makes the resulting trial estimate uniform in every possible new position. Applying the two downhill tests to the means of the compressed laws bounds the lost ranks by the unused energy. At t=b/4 the geometric constant for either movement estimate is 21.

This approach tolerates arbitrary linear cuts. Its assumptions at the original program are the energy and slope readings on the actual states. A comparison known only for a designated list of original rivals must include the two recovered and averaged rivals. I used grading in an extension-field basis to avoid asking for slope or objective tests on a new field.

### Incidence arrangement and shared samples

For a primitive line of direction (a,b) translated by (u,v), the external pole code restricts to a divisor of degree k(a²+b²) with point sum -k(au+bv). The degree does not identify this code with the ordinary pole code unless one knows the point sum. A common degree-two enlargement bounds the transfer error but complicates the exact line ranks. The repair is to choose intercepts in E[gcd(M,k)] with k=D²/2. This group still contains the complete D-block. Its quotient has side length min(M/D,D/2), enough for a union bound against triple concurrence. The point sum of the restricted divisor now vanishes identically, so one diagonal works for every scalar product basis element on every marked point of the line.

The two auxiliary charges initially posed a problem. They point along the two core directions. Rotating all slopes would use a continuity statement for the very energy matrix under study. Parallel lines can instead be handled by assigning disjoint intercept cosets after normalizing signs. Their determinant contribution is zero. A constant coordinate simply evaluates in its own frame, even if the constant is O. On the parallel row there is no modification at all, and the nonparallel column sees the full set prescribed by the nonzero coordinate. The first and second auxiliary charges thus work on the actual axes. One more parallel copy also accommodates a constant signed correction.

The main dependence issue for the upper comparison arises when optimizing after seeing the random thresholds. For each sample c I recover a function-field competitor U_c from the actual near projection. I bound the difference between its objective and that of the projection on both sides. Resampling only batch j now moves the projection by the square root of the reward that batch can carry. The rank-drop estimate controls its effect on the positions of the original batch, even for few marks. The replacement candidate has the original law and is independent of that batch. This permits averaging the reward against fresh positions without any union bound over the space of flags.

For the two projections I used the same sample c. Grading any column-split competitor along the rows preserves its column splitting while improving distance to the row code. This permits testing its projection against the column code and then the opposite projection. Errors enter through two marginal mean square bounds on the common probability space. No independence between these projections is asserted.

## Marker calculations

### What the random bits actually do

There are two different uses of extra bits. In grid refinement each new observation acquires a fresh independent representative. Its mean contribution should go to zero. In passing to a larger torus every observation of the same signal acquires the very same sheet index. Its translation survives the entire tree. Treating these two cases alike gives the wrong distance. The common shift has to cancel only when comparing two outputs.

I first wanted a common apartment for all new bits and every old sample ray. The replicated signed indicator certificate does not promise one. In an ordinary flag space a positive and negative indicator have a common pairwise basis. Replace the negative ray by the exact negative of the positive scores in this basis. The incurred error is the norm of their sum, controlled by the pair distance and the two norms. This works simultaneously against all old terms by the pairing Lipschitz estimate. To deal with the independent representatives I then tested the translated mean against the individual returning directions. Its pairing is bounded from below by the average of the corresponding input pairings. Only one diagonal term pays the full squared norm, producing the factor 1/N. For a common sheet the same calculation retains its full norm, and the variance inequalities show that the translated old mean is a good new mean.

For two conditionally independent sample realizations, a swap with a fresh observation moves only one summand. Its action on the mean is bounded by the sample diameter divided by N plus the mean tolerance. This controls the difference of the two variance objectives at both chosen means. For a Cartesian product of two samples the same argument moves a row and a column, at most 2/N. The power of N remains favorable even though a full set of N² fresh random blocks is unavailable.

A direct comparison of balanced output rays by a common partition also fails. The joint partition need not be balanced. For example, a fair bit a and a+bc modulo two have joint masses 3/8, 1/8, 1/8, 3/8. Repeat on r blocks and round joint counts down at a specified bit rate, then match both missing marginals. The lost strings can be recoded by moving only the second output. Bounding the exceptional fraction on the list of working packets requires multiplying by the list length. The exponential tail comes from multiplying r elementary moment estimates at argument theta/(2q²), with q bits per base packet. The size of the discarded set remains small after this multiplication. This produces the entropy comparison from the actual indicator tests.

### Discrete grid comparison

The law on integer lattice points can be compared by a bijection before reducing modulo the periods. An integral unimodular lift sends the lattice to itself. In frame f the two whitened radii of the same noise point are proportional to the lengths of fw and a^{-1}f'u w. The relative error is bounded by the frame defect times the norms of the two inverses. This removes the need for a differentiability or Gaussian integration theorem in a dimension that varies with the parameters.

For refinement use the bijection z+d-c, where c is the signal's fine representative and d is an independent output representative. The radius change is bounded by twice the cell radius. For a common covering torus keep the signal sheet index. The only mismatches occur on crossings of the unit-box faces. Even on a skew refined grid the original rectangular axis translations give a count on every orbit, independent of the new grid basis.

A first factorization of the change of coordinates gave polynomial bit bounds. That fact alone does not imply the requested m³ bits per ray. I factored the matrix by one reflection per column, a unitriangular part, and a diagonal. The reflection is a product of three shears and a sign with bounded coefficients. The inverse of a rounded unitriangular matrix uses only m times the input exponent by the nilpotent geometric expansion. For the diagonal take successive products, remove their dyadic exponents and leave residuals between one and two. Reciprocal scalings on adjacent pairs telescope. Odd and even pairs give two simultaneous layers. Both directions of the final map therefore have exponent at most (4m+6)j plus the explicit scalar terms. This passes the log index check on the common signal and keeps the normalization denominator small enough for the fresh-bit budget.

A small displacement under every row permutation could still be expensive if multiplied by a large coefficient in the row penalty. On each orbit of actual labels copy one original flag of minimal mean squared distance to the other members. The new marker is exactly invariant, and the mean error is bounded by the average displacement of the old marker under the group. All row word costs now vanish before the multipliers are applied. This step needs literal label permutations.

### Why the short pulse needs much less than full displacement

Write F for squared displacement in the canonical torus. A single-coordinate comparison controls the average of two diagonal squares, leaving a mixed term. The general argument in the source removes it by making many extra copies and estimating the growth per occupied coordinate. For the short pulse use v=(u,-u). Swapping its two coordinates negates v. Against disjoint previous pairs this identifies the two diagonals directly. The rectangle identity on the two singleton components shows the mixed average differs by at most seven times the original tolerance. The full repetition then costs only 7(k-1) times that tolerance.

At one pair let D(u)² be the square for opposite signs, Q(u) for both positive signs, and s(u) for a single coordinate. The rectangle controls D(u)²+Q(u) near 4s(u). Subtract the identity at u from four times that at u/2. The triangle inequality gives 4Q(u/2)-Q(u) nonnegative up to placement errors. Thus an upper bound on the scalar bisection deficit passes to the compensated pair, without any control of the sign of its mixed term. The chord proof needs just this one-sided bound. Determining the limiting speed is unnecessary for this part.

The corresponding scalar refinement can start from an entropy upper bound on one coordinate, of order W in distance. Dividing by 100W/r0 with r0 around W^.99985 makes the initial numerical slope bounded. There is enough room to undo this rescaling and retain the required curvature power W^-1.999. For the scalar movement modulus the truncation radius must be chosen at the one-dimensional scale. Using the large matrix cutoff there would multiply the very small mesh step by a polynomial in m, invalidating the modulus. The alternative truncation is priced by the finite shell comparison when moving to a cover.

## Remaining separation of hypotheses

The common field calculation supplies simultaneous evaluation, crossing and projection data on the literal model. The marker calculation reduces the short tests to a common finite signed-indicator certificate in that model. The two calculations can use the very same arrays and label permutations. An independently good rank assignment for each line or each partition does not deliver such arrays. No part of the argument proves that the physical register realizes those arrays with all the required rank comparisons. The covariance readings on the original program, the long joint row clocks, and the remaining initial leakage comparisons retain their own hypotheses.
