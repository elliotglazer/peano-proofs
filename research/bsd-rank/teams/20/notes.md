# Finite variations and their parameter order

Throughout, \(r\) is the multiplicity in the section-volume formula. These are working notes on replacing the analytic choices of Chapter 9 by numerical implications. Notation for the successful constructions agrees with the article.

## Two prices for a rank derivative

The general forward inequality gives
\[
 d_s^x(V)\ \ge\ (\rho(V;u[x])-\rho(V;0))/u-\epsilon .
\]
Subtracting that inequality for two targets is invalid. The right side can be significantly below the first degree. On the matched interval the lower target is a permanent kernel, for which both inequalities hold. On a path the old target can be an arbitrary presented cut, requiring projected recovery.

In the small-step comparison take a pivot \(p=1-u^2\), residual \(u^2\), and \(\delta=up\). The change of the old covariance is exactly \(u B Y Y^*B^*\). The matrix left after omitting the old permanent indices has individual pivots at most \(1+\delta\max_i(T_0)_{ii}\). It suffices to set the excess length of each copy to \(u A/N\), with \(A\) bounding \(r(T_0)_{ii}\) and the low price. This gives a total amplifier bounded by \(1+2duA\).

There are really two prices. The upper price in the reverse bound must dominate \(N/\delta\). Its size becomes known only after the copies have been chosen. To estimate the multiplicative error divide by the amplifier before using the bound on the old rank quotient. Bounding the new high price directly leads to a circular small-step requirement. The installed rank divisor contains \((u^2)^{rd}\). A raw absolute error that looks negligible before this division can dominate the first variation.

For long exits the small amplifier shortcut fails. The pivot parameter travels up to \(M>2\). In the projection of the join, its kernel has rank exactly \(b_j\) more than the cylinder on the already detached kernel. The resulting lower loss estimate at a smaller price lets us subtract \((L_j-1)F_s\) from \(L_j F_S\). The large \(L\) remains only on the gap, so that one must make the gap small after fixing \(M\).

## Trace comparisons without an orthonormal subsequence

The identity
\[
 t=2/(1+|y|^2),\qquad [ty]+(I-t[y])^2=I
\]
is rational over the quaternions. One gets a finite list \(Y\) with \(YY^*=I\). On an enlarged probe space with coefficient \(BY\), the columns of \(Y^*\) and \(I-Y^*Y\) sum in squares to the enlarged identity. Their old links are the coordinate links and zeros. This gives the comparison of trace readings in the reverse direction.

For the permanent kernel apply a reverse comparison on the first list at a controlled step, then a forward comparison on the same list at any higher price with a correspondingly smaller step. Both rank secants refer to a diagonal translation. Smoothing the sample coordinates therefore compares them regardless of the directional regularity of the original data. Since each price increment is nonnegative, its individual size is bounded by the difference of the sums. This is the saturation argument. To compare with the one-column secant, its own high price may require another later forward step. The proof stops there.

For projected images I first considered selecting a maximizing segment node after smoothing the rank. Such a selection could depend on the shrinking density and spoil the order of quantifiers. Instead select a segment secant in advance. At its left node the upper bound on the kernel quotient gives a lower certificate \(p+e\sum F_{S'}\) for the image trace. Keeping this finite price fixed, move to a small support by continuity, then use a new forward step at the higher price. This transfers the lower certificate to every subsequently tested mesh. The same certificate is useful on actual representatives because the common unbounded shift cancels on exact ranks.

## Endpoint penalties and a common probability table

With \(w=t-g(x)\) the lower-cut price satisfies
\[
 -F_{R+w}(K)=\max_{Y\le K}\{h(Y)-(R+w)|K:Y|\}.
\]
One first intersects with \(T\), then uses the quotient slope bound to intersect with \(K\). The whole pressure gain is exactly \(wm+F_{R+w}(K)\). A useful extra comparison comes from joining an optimizer at \(R\) with the optimizing subcut of \(K\) at \(R'>R\). No target penalty changes. The objective loss is bounded by \(F_{R'+w}-F_{R+w}\). This controls every state using one coarse saturation price. The finer endpoint price can be chosen after the matrix support is fixed.

In the varying query, \(c=y^*(v+r^{-1}Gx)\) and the new link is \(x+uyc\). The uncentered width has exact change \(-ur|c|^2\). The change of centered width includes the quadratic remainder \(u^2g(y)|c|^2\). It cannot be discarded in the exact projection identity.

I considered smoothing every pressure before differentiating. At step \(u\), a uniform error divided by \(u\) requires a smoothing radius much smaller than \(u\), but controlling the Taylor remainder of the smoothed pressure asks for the opposite. The successful approach transports the density on successive coordinate lines. Each change is affine in its own variable. Intersections of half-open mesh cells give the change of sums with a Lipschitz cost. The full composition differs from the varying query only to second order. Then centered differences give a symmetric bilinear form by exact summation by parts.

It is essential to sum the common pressure increments on the entire path before invoking the endpoint approximation. Otherwise a coarse pressure error is multiplied by a derivative of a shrinking density, which costs an inverse power of the scale. The remaining step-specific field differentiates only the fixed probe density. The two terms involving \(t g(y)\) cancel. The residual \(r^{-1}|y^*Gx|^2\) is quaternionic even if the final space is a complex module.

## A failed simplification and the two-level repair

On five generators \(x_1,x_2,a,b_1,b_2\) use counting rank and the objective \(\phi=\#x-\#b\). One penalty of size four charges each selected \(x_i\) if \(a\) is absent. The other charges each omitted \(b_i\) if \(a\) is present. Both negative penalties are supermodular, vanish on the bottom and top, and preserve their separate optimum with \(\phi\) when regularized at distance price one. The joint raw maximum is zero. At the cut containing just \(x_1,x_2\), the first regularized penalty can add \(a\) at cost one, while the second remains zero. The regularized sum has maximum one. Thus preservation of the individual pressure does not give the tilted comparison.

The repair uses a weighted finite list at strictly positive weights and a common price. Reserve part of a positive definite tilt for the rational identity blocks used in the trace comparison. Every new complementary column belongs to an already listed block. In particular there is no infinite closure step. Recombination of the common query fields depends linearly on the test matrix.

My first price-selection attempt asked for pressure drop below a tolerance inversely proportional to the current price. A decreasing bounded sequence does not ensure this. For example \(s_i=4^i\) and drops \(2^{-i}\) are compatible with bounded total drop and fail any eventual \(s_i^{-1}\) requirement. Split the selection into an outer chain with an absolute tolerance and an inner block of finite length depending on its first price. Coarse-width pressure control over a whole outer block bounds each price gap at any finer optimizer. The inner selection is allowed to depend on the price and makes two optimizers close in rank, using a short width interval and the meet/join secant comparison. The longer exit calculation is performed on the fine optimizer, but the anchor for the distance comparison uses only the coarser optimizer. The amplification count must therefore be uniform over the fine target selected later. This last requirement concerns realization of the diagrams.

## Relative errors, sampling and twists

For a pair, eliminating the passive and active blocks leaves \((S+A_2^{-1})^{-1}\). Under \(2I\le S\le4I\) this is at least \(I/6\). The same lower bound holds for each last pivot on any retained subset. Hence \(1/8\) is a legal common shortened parameter. The scale of the rank is
\[
 \sigma(1/8)^{2r}(r!)^4(11/7)^r .
\]
The factor \(\sigma\) can itself depend on the background. It cancels in relative volume errors but remains in the transfer of an additive error in the derivative. The order I used is to choose the sample support, then a polynomial-difference step compatible with the density derivatives, next the relative volume accuracy and only after learning \(\sigma\) choose the small step for the kernel comparison. The diagonal translated-sample estimate bridges the two steps. Differentiating a uniform approximation twice without moving derivatives to the density would not justify this exchange.

For two orthogonal coordinate readings the determinant coefficient is \(r^2(13/55)^2-r(2/55)^2\). For a repeated coordinate it is \(r(r-1)(13/55)^2\), which vanishes at \(r=1\). The positive excess controls variance after subtracting the complementary columns from a trace lower bound. On a word the variance of a single summand is a sum over independent pairs. Mixing summands adds the variance of the means and must be kept separate.

For twists, division of the polynomials \((T^2-1)^2,(T^3-1)^2\) gives coefficients with absolute sum 16. The errors therefore accumulate like \(8\epsilon N(N+1)\) on a symmetric interval. To obtain independence of the degree increment from the other twist, choose the interval in that other variable first. Once the subobject bounds for its two extreme twists are known, choose the negative pencil lengths. For quantiles, one moves from \(0\) to \(3\) and back to \(1\), or through \(2\) for the negative twist. Unequal total rank requires comparing normalized tails. A small defect in rank alone does not control a very long tail, explaining the explicit first-moment errors in the estimate.

## What a finite realization still owes

The head and critical-exit comparisons require joint kernel and image data on a common list of equations. A small cokernel on the output alone does not bound the loss in the omitted-column square. Neither an entrywise convergence statement at ordinary fixed syntax nor a complete external rank lattice gives the finite thresholds used here. For actual representative degrees one must restrict every variable and equation by the same query before taking a kernel or projection. An uncontrolled rank discrepancy multiplied by the common shift can overwhelm any of the normalized bounds. These points remain genuine dependencies of an arithmetic implementation.

## The short fractional spread

The joint-volume spreading estimate can require a mesh finer than \(1/i\), while the developing fractional block has only \(i\) copies left. The troublesome regime \(i<J_*\) occurs near the end of every critical exit. Instead of applying the same spreading assertion to those copies, eliminate the other spread indices first. Their mesh is controlled separately. Then the untouched part of the test is within \(K\sqrt{i/N}\) in operator norm of \(i\) neutral rows and the test at parameter zero. Positive diagonal domination, an upper bound for the product of the neutral widths, and one-coordinate convexity control the entire short regime.

The threshold used for the other spread indices must be independent of the number of remaining fractional rows. Their excess total width is bounded, which is why a spreading estimate depending on a diagonal product bound rather than the raw ambient size is useful. A square grid in the fractional parameter controls the old repeated-pivot tests before the final copy count is fixed. Without that extra comparison one could inadvertently demand a background accuracy depending on a later choice of copy count.
