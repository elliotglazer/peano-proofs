# Comparison tensors and arithmetic sample laws

Companion to `teams/01/tensors.tex`. These notes record the arguments behind the reduction, including routes that were unnecessary or failed.

## What has to be coded

The first obstruction is the word quantifier. A singleton version of the unmarked comparison does not control the marked extension. For example, let two letters have defect zero separately and give a word the minimum of its two occurrence counts as defect. This is nonnegative, permutation invariant and superadditive. The singleton caps zero pass all pure words and fail the two-letter word. Likewise a common sequence index for all copies of a pattern misses requirements with two distinct indices. The relevant domain is all numerical words with repetitions and all indexed tests per occurrence. The common number domain is the PA model M. Even its nonstandard finite lists must be present.

For each extra type the equality tensor is chosen first. The wire has its ordinary identity column at score zero and all matrix units at the fixed negative score. This gives the one-sided zero-cost conversion and the reverse conversion at the absolute value of that score. The tags can implement all permutations of each type by permuting both ordinary sets of copies in reverse, since there is exactly one prescribed tensor per type. The ordinary comparisons on those tensors therefore give a single admissible collection of caps. The other end of the construction is a shared law on the fixed spaces. Choosing one equality tensor per sample, or prices for its ordinary legs independently in different places, does not give that shared law.

It is useful to separate three levels of syntax.

1. Matrices, layouts, tags, finite sums, powers, projected rows and row equations have numerical codes.
2. Prices, sample observations, comparison costs and scalar scores on those codes have joint real names. A second order table is coded by its columns on numbers. The table sort itself has no universal enumeration.
3. Completed points have Cauchy names in the dense terms. For a finite expression containing completed terms, select a tolerance at each leaf by propagating bounds backwards. The normalization of a raw expression to a single grade never asks for a truth predicate on already completed expressions.

Taking a quantitative bound in M is essential. A weight such as \(2^{-j-1}\) or a fraction such as \(1/r\) is positive at an arbitrary fixed index of M. A convergence rule restricted to ordinary standard tolerances could discard that weight.

## Two distinct minima

The price problem is an upward-closed family of word inequalities on excesses capped by given coordinates. A positive weighted linear objective suffices. A minimal assignment satisfies the supremum rule by grouping all occurrences of one label in a violating word. Additivity follows by repeating supports to a common exponent. The same proof handles an M-list of factors by choosing an accuracy divided by the length and using the product of the independently chosen exponents.

The auxiliary grading problem behaves differently. An auxiliary vector is coordinatewise above a weighted average of the two grade vectors. A linear objective could have two different minimizers on the same face, so merely minimizing that objective would lose the grade data. On coordinates affinely mapped into the unit interval the strictly increasing concave function \(2t-t^2/2\) gives a positive term for loss of the coordinate and a second term for separation of the two children. Thus both children retain the whole minimizing vector whenever the two fractions have positive limits. Weighting by \(2^{-j-1}\) makes the same proof work for the joint list of all projections in all layouts. There is a single cofinal sequence. A new layout in an auxiliary tensor cannot introduce new coordinates outside the chosen language.

The universal model for row comparisons uses the actual witness matrices modulo equation multiples. A rational array of size r in M need not be a sum of r one-row spaces in an external sense. A matrix test expressing a universal inclusion lets us perform induction on the block formulas themselves. This is also enough to prove that a signed invariant sum is a repetition. Taking duals is unnecessary for the reverse diagonal identity. In that direction the relevant subspace consists of pairs with first coordinate in the top and sum in the given subspace.

## Recovery before independence

A possible circularity was to use the final convolution in identifying the common metric and then use metric agreement to prove the needed independence. The average over cube diagonals eliminates the circularity.

Simultaneous interpolation for two factors follows from distributing over the midpoint joins. The product midpoint is below the midpoint of products and has the same value. The midpoint of a square of two movements is now common to the two diagonals. The midpoint comparison from this center to one side gives the reverse of the general squared quadrilateral bound. Thus equality holds. Induction over the square with one axis a face diagonal gives

\[
  2^{-k}\sum_\epsilon d(x_\epsilon,x_{1-\epsilon})^2
        = k d(x_0,x_1)^2.
\]

There is no centering restriction. Individual diagonals can have different lengths. This identity concerns their average and follows from the product metric rules before extremality.

For any other compatible valuation agreeing on the ungraded values, the universal inclusion \(x\vee y\le x*y\) bounds every one of its shifted gaps by the first valuation. This yields one direction of the cube comparison. In the other direction first choose a single auxiliary presentation producing the desired edge length to a given error. On its cube use the ordinary squared quadrilateral inequality for the first valuation. Replacing the auxiliary by an origin adds at most twice its fixed radius to the root mean square diagonal length. Divide by the square root of the dimension with that auxiliary fixed. Hence the cube formula recovers the edge distance. In any convex decomposition into valuations agreeing on generators, affinity of squared distances makes every constituent attain the same edge distances. A large scalar drop on a specified coordinate block determines the projected value from the linear term of its squared distance. This proves rigidity on every grade.

## Why the marked price at a fixed separation helps

Using the mark at the original distance a to bound the switch of \(x^{\otimes n}\) and an origin gives a tag cost proportional to a. Sending a to infinity at fixed n destroys that bound. Reversing the limits would also be unjustified for the price table. The shortening estimate repairs this. Choose the shorter distance J and the power n first. The switch is bounded below by its original limiting volume while the one-copy price at J costs at most \(C(x)/J\) above its limiting volume. The branch costs then add before the two tags are folded. Consequently the positive centered call of the power is at most

\[
                  J\log 2+n C(x)/J .
\]

Choose J to be the ceiling of the square root of n. The one-copy conversion constant enters here. Applying the conversion estimate directly to the powers would have incurred a quadratic cost in n. Every positive constituent has centered mean at most its inverse weight times this sublinear call divided by n. This forces the constituent means to agree on every generator. The preceding metric recovery then proves extremality. The reasoning is for the fixed comparisons whose bounded conversions and shorter prices are available.

## Recovering the convolution by calls

A second potential obstacle is the use of tangent filtrations to recover independence of threshold indicators. The call formulas determine it directly. On common axes with base C and ends A, B consider \(A_s=C\vee(A-s)\), \(B_t=C\vee(B-t)\). The displacement means of these two positive movements are exactly the marginal calls \(F(s),G(t)\). Their meet increment \(H(s,t)\) is continuous, and their join increment is \(F(s)+G(t)-H(s,t)\). For the reversed first and forward second axis the factored second moment gives

\[
 F(s)G(t)
      =\int_0^\infty[H(s+u,t)+H(s,t+u)]\,du .
\]

The two terms on the right are the two directed differences of truncated calls under the metric formula. Now integrate on \((s+c,t+c)\) for \(c\ge0\). The two triangular coordinates cover the full quadrant, giving the double integral of H with lower corner \((s,t)\). Rectangular differences of that expression recover H. For independent finite laws the meet increment is the expected minimum of the two positive parts. The elementary scalar area identity proves that this independent expression satisfies the same equation, so the functions agree. At sufficiently negative shifts, \(s-t=c\) recovers the call of the difference of two independent scores at strike c. Taking the second axis in the reverse direction gives the sum law.

This proof uses bounded Riemann sums and preserves arbitrary atoms of the laws. The only use of the tensor movements in the second moment identity is on the two axes truncated by ordinary joins and shifts. It can be reused with any model providing that identity. The proof of the identity on fixed comparisons uses the mixed term applied to many copies of one movement. The ordinary squared quadrilateral bound gives a uniform estimate on rectangular defects independent of this multiplicity. Division and arbitrary multiplicity make these defects zero. Grading contraction in the same comparison gives one grading inequality, and reversing the movement gives equality. Thus the two valuations splitting a scalar step really are in the arithmetic class covered by rigidity.

## Scales, fibers and means

At each fixed marking distance, minimize once on the constant contractions. A one-step extension with given preceding means has word caps precisely because the preceding assignment dominates every marked permutation sum after undoing the common identity subtractions. It can then be minimized on contractions, and finally extended and minimized on all arrays, without lowering any of the already minimal restrictions. This gives the closed consequences needed from a price. It is unsafe to require minimality itself to persist under passage to a limit of sample profiles.

For the law through all scales use cylinder masses on bounded binary profiles. At a given predecessor table, the admissible extended profiles project onto every ordinary profile. To lift a cylinder law, a finite list of marginal constraints requires only one joint extension for each positive cylinder at a fine enough depth. Compactness of the mass equations gives exact marginals. The violation of an inequality is open in both predecessor masses and a current path. On each rectangle of the violation set, require zero mass in the indicated cylinder whenever the predecessor lies in the open set. This is closed. Existence up to a horizon is therefore an arithmetic infinitude test on one binary tree. Induction on this test avoids recursion on progressively more complicated set definitions. The number of jumps needed by the closed-system choice is independent of the horizon.

For a prescribed cylinder law one can integrate bounded pointwise limits of continuous observables by the open sets where a tail is not Cauchy within tolerance. If all had mass at least δ, choosing clopen subsets with summable errors below δ would give a single arithmetic path on which convergence fails. Simultaneous finite quadrature uses the same open exceptions and chooses one representative per positive cylinder, on the good set whenever possible. Only the original Busemann limits need this pointwise argument. The subsequent grade and completion reductions are uniform approximations by finite combinations.

The two sample limits have different jobs. The first retains all normalized prices at fixed comparison parameters. Only after this limit are the Busemann comparisons taken by bounded convergence. In the final limit it suffices to approximate the first i rescaled Busemann means on finite atoms at each place to error \(2^{-i}\). This preserves the exact limiting means for all codes of M. The other named observations can be read on those same atoms without selecting a norm-one mean on every bounded function.

For the expected deficit, one must hold the argument \(u=\lambda_i t\) fixed along the entire tail beginning at i. The bound after division by \(\lambda_i\) is the tail mass divided by its first term, which tends to one. Choosing a different u for each term of the tail would lose monotonicity.

## Remaining dependency

The fixed space analysis does not turn an ordinary integer lattice into a model of the exceptional separating tests. The relevant subspaces are presentations with valuation lengths. Nor does it give the ordinary arithmetic profiles for the moving initial system. A simultaneous realization of the earlier list comparison, uniform over the auxiliary words and the independently chosen indices of each occurrence, is still needed. The moving alignment and ordinary price data must work on the actual arithmetic sections selected at the first limit. With those hypotheses the presentation normalization reduces the extra finite-time evaluation requirement to ungraded words, temporary sums and scalar axes. This last reduction alone cannot prove the input word prices exist.
