# Ray arrays, nominal prices and physical occupancy

## Three separate questions

I used the same tape for all evaluations of a response and its subsequent tests. There are three distinct transfers.

* The first concern is how many different incidences can be read simultaneously from a ray on a given interval. The numerical input here is a family of two-flag tables. The output describes those incidences in the mean over packets.
* The second concern is the cost of the lifted levels. Occupying a cheap piece of an interval does not itself pay for height at High. Neither does a normalized leakage test through the earlier scale.
* The third concern is the cost of the interval in the critical slots. It is the price before division by the length that adds across sorting and products. I can control this for arbitrary noncommuting rows given one weighted response on a short chain at a time. For one interval I get either a cheap new bottom or one particular repeated cut on the base tape giving an obstruction.

The main proof fragments for those transfers are respectively rays-balance and rays-gaussian, rays-high, and rays-overflow and rays-diagonal. The other fragments give alternative precisions, intermediate proofs and limitations. All work here is conditional on having the required measurements. I have no derivation of an unrestricted eligible ray from initial scalar data in arithmetic.

## What controls the two-flag angle

For upper cuts A and A' of opposite readings at opposite thresholds, the overlap is controlled by the event X+X' positive in the pair law. The issue is the sign of

\[
 r(A\cap Z)+r(A'\cap Z)-r(Z).
\]

The upper bound is immediate. It has the wrong sign to show that Z splits. A plane with three distinct lines shows that the lower bound is the real issue. For Z a second ray level, the signed integral of this defect in both thresholds is determined by the two mixed moments and the means. Polarization makes it small. Since the integral of the positive part is at most the score width times the opposite-pair absolute discrepancy, the absolute integral is small too. Averaging on a small rectangle and moving back using the one-dimensional strip estimates proves both inequalities at once, even for atoms on threshold boundaries. This calculation never treats the three scores as having a joint law.

For a finite number of tests one can stop at that point. The defect with a fixed split, plus its overlap, is nonnegative and submodular. Applying it to successive meets bounds the rank lost when refining all the signs into cells. Joining the cells back up costs only the overlaps. I used that finite table first for a bounded triangular minor and then on samples. The sample argument matters because the balanced list needed to model a whole mixture might be prohibitively long. For a signed coefficient vector of absolute sum one, replacing it by the mean of k signed draws changes the mean quadratic form by at most 2/k. This is sufficient for the energy drop on a failed and a successful mixture. The tree of Section 5 of horizons then needs only positive evidence on actual histories. This application includes lower targets. For upper bounds a generated union of overweight cells suffices even against external columns, by projecting a new test along an order on the cells.

I also derived a common scalar table directly using the whole direction grid. Initially I tried to reconstruct all projections by taking a pointwise difference of flags. Only nonnegative sums have a lattice interpretation in a pair. For such sums, run a linear extension of the cell poset. The increment of a cell is independent of the order in which incomparable cells are inserted. Against a further cut, deleting earlier cells only increases the increment of the image modulo that cut. It therefore only decreases the intersection increment. This gives the required curvature comparison by layer sums, even on a modular lattice. The ray at a rounded convex combination is close to the resulting sum.

The mixed-sign problem is solved by reusing the integral estimate for the two opposite scores. Reflect one of the scalar pair tables. Its difference from the desired pair table on joint upper half-lines is exactly the preceding signed defect almost everywhere. The two-variable exponential test costs its mixed derivative times the absolute area plus a single marginal discrepancy. Smoothing the two half-lines by positive trigonometric polynomials then gives a uniform comparison with two projections of the same independent Gaussian vector. No inverse covariance or lower angle bound appears, even near parallel directions. The finite Gaussian array is a numerical array. Its cardinality is not a required number of physical repetitions.

## A small direction can contain a whole triangular pattern

The threshold result cannot hold on every literal grid level of an unmodified certificate. On any existing ray with room for copies one can use scores 0 and one mesh step on a small set of directions near the origin. The required errors are insensitive to this modification. Put the two signed-permutation graph families of Section 9 of horizons at these indices. Their incidences give the full triangle and the repeated generators preserve both graph families. The graph operation costs no new height beyond the copied endpoints.

The repair is a change of labels. At nonzero v of norm below one use the ray near v divided by its norm, multiply scores by that norm and round. Every new threshold is an old threshold at a resolved direction. A direct comparison to the old v-ray would have a square-root loss. Instead for multipliers a at most b between zero and one the squared distance is the linear combination

\[
 ab\,d^2-a(b-a)r^2+b(b-a)s^2.
\]

For unequal multipliers the direction with the smaller multiplier has been taken to the sphere. Thus the factor (b-a)s is bounded by the distance of the two target points. The potentially first-order error in that square now contains the target distance. Dividing by the sum of distances or using the small-distance case costs only a fixed multiple of the original tolerance. This preserves the sign tests exactly at every nonzero indicator. It requires slack. It gives no identification of an unrelated packet permutation with the original level.

## Occupancy by comparisons of physical cuts

The initial approach was to use a positive generic intersection bonus directly. The direction needed to pay for a head is an upper bound on its intersection with an expensive cut. The permitted score optimizer has the opposite sign. There are two ways out. A disjoint partner with large positive pairing pays for the upper bound. This actually needs a bound for overlap on the same representatives. Alternatively keep the head fixed and seek a *violation* on one repeated test. The objective for that test has a negative quotient penalty with the right sign.

At each insertion of B in a decreasing chain the rank increment is the difference between consecutive intersections with B. Geometric weights therefore telescope to one weighted pairing. This turns one scalar response per step into a bound on every later incidence and on all supermodular prices. If the whole chain is kept and the original intervals must be left unchanged, the rank tail must be small at the reciprocal slope scale. This needs a longer list than a ray perturbation alone suggests.

There are three ways to avoid paying the slope times a macroscopic error.

1. In the common-denominator method I looked for a dense cut that also costs a positive amount of critical price. Moving it into the denominator improves the common price. The danger was having to restart the local price calculation at every such move. Instead project every candidate to the new quotient. Its relative rank can only decrease, and its relative price decreases by at most the price increment of the denominator. The potential lost over all moves is bounded by the whole price once per input and strike. This gives logarithmic dependence on the slope. The conclusion bounds even the larger price of the projected heads above the common denominator.
2. For prices on the original heads the last local maximizer can simply be kept as the new bottom. Its price pays for the last strike. This stops the calculation at the resolution needed by the ray. Subtracting a small multiple of the High penalty in the local objective caps the selected costs uniformly, even on long searches with signed raw intermediate values. For this result the new bottoms can depend on the prescribed menu law.
3. In the chain case one can pay for the discarded terms at every insertion. At a fixed cutoff a uniform absolute response error is propagated by every remaining growth factor. The repair is to choose the cutoff at step t as the least exponent whose geometric weight exceeds a fixed large baseline times the product of the growth factors already used. Normalizing the potential by that product cancels the growth and gives the sum of the discarded ranks. Each discarded carry lies in the new head. Add it to that row's bottom. The price bound follows by subtracting the carry price from the comparison inequality, simultaneously for all stations. All intermediate penalties and the total cost of discarded carries are bounded by the sum of the input penalties. This is my preferred chain result. It avoids the subsequent price search entirely when those responses exist.

Each method retains a bound on the maximum rank removed in an individual interval. Saturating a quotient by rank z can inflate the intersection of two images, so I checked the signed correction using both single images and the image of their sum. It costs at most z before renormalization. Integration of the squared-distance formula costs only the square of the score diameter times z, independent of the number of levels.

## A single repeated cut for a genuinely mixed head

Another possible strategy was averaging a rank test under signed permutations of the external copies and then taking an invariant maximizer. That route risks an optimizer on an unbounded family. A direct projection comparison is stronger. For a trial subobject of a mixed source, insert its coordinate projections successively into one receiving cut. Shear by that projection and separate. The gain of receiving price minus strike times rank is bounded below by the difference between the source value and its value on the residual inverse image. Include these inverse images in the next local list. The improvement budget has a factor equal to the number of projections because one maximum pays for the largest improvement at that strike. No simultaneous splitting of the source subobject is required.

A nonnegative High penalty separates with the reverse inequality. This follows for leakage by projecting W+gW, since its kernel includes K+gK. The penalized price comparison consequently holds on every insertion. On a good round every prefix has penalized price at least minus the actual error budget spent on the round. Hence even a reported obstruction is inexpensive at High. The program needs only logarithmically many strikes at a given relative length. It works at lengths for which the chain program would require too many successive calls.

The example uses three skew maps with separately twisted entries. The three kernels are coordinate axes, and the three images lie in coordinate planes. Thus the sum of image ranks of an incoming cut is at least twice its rank. In a common target cut the corresponding upper bound is twice the target rank. This proves all the required diagonal inequalities on actual noncommuting diagrams. The twists can include a quotient by any old passing cut. On the last quotient every scalar combination is a skew three-by-three map and cannot be an injection to one copy. This does not preclude a multiple-occurrence argument.

## Scope of the High trial

A single exposed level can use the three sums at 0, c and 2c. Translate the requested score grid level to 2c with twice c no larger than one grid step. The second-difference strip is then empty. The pressure certificate still needs a comparison on the actual diagram, with the penalty and the generic pairing measured on the same candidate. For fixed labels I can sum these prices per packet, discard packets with upper records above the permitted cap, and sort each other list into a flag with no increase in the summed distances to the true ordered levels. The bound is on mean packet cost per direction and works simultaneously over all required permutations. No union bound over descriptions is involved. For different options per response, weighting the bad fractions gives a short product assertion only.

Neither the nominal High charge nor the full ray is produced just by interpreting a formal envelope at one scalar point. A program failure by absence of all successful records is not positive failure evidence. The legal shape of any noise used by a score optimizer must also be given. The witness concentrated on a single external copy shows why even a full array on one interval cannot by itself imply the required occupied fraction for an arbitrary specified family on a larger tape. I have no argument removing that remaining condition on the actual unrestricted source.
