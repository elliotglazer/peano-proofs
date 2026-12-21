# Research on a common two-column Gaussian frame

The rank argument needs one pair of sample columns for both blocks. A sample-dependent choice of an optimizer would erase the distinction between summand slopes and the new grades. That distinction contributes the positive mixed moment. In the source the point at which it enters the rank calculation is R 51618–51660. The companion uses the full family of frame lengths. Two columns suffice here because one column computes both scalar coefficients and an independent second column detects whether they are random.

## Recovering a degree matrix without a compact family of flags

I tried starting directly from near-maximizers of the scalar objective at a singular direction. The value at another direction can escape downward on such sequences. The directional derivative of the energy is a better quantity. It gives an upper bound on all asymptotically maximizing sequences, and testing nearly at the perturbed maximum recovers the bound for a prescribed entry.

The obstruction is additivity. One can have different maximizers of a support function with different directional derivatives. The squared flag norm makes near-maximizers close, but the other degree need not be continuous in the rank norm. To combine witnesses \(F,H\) for entries \(A,B\), require their original objective gaps at most \(\gamma^3\). Maximize
\[
 \gamma d_B(J)-\tfrac12\rho(J,F)^2.
\]
The competitor \(H\) recovers \(B\) to \(O(\gamma)\). The secant estimate for the single further test \(A+\gamma^{-1/4}X\) protects \(A\) and the original objective simultaneously. The \(X\)-entry can grow by at most \(O(\sqrt\gamma)\) because the other terms of the objective are continuous and \(J\) moves by \(O(\sqrt\gamma)\). In the opposite direction its decrease is bounded by \(O(\gamma^{1/4})\), using growth for \(A\). Thus a single competitor asymptotically recovers both derivatives. Positive homogeneity and pairwise additivity now suffice even for a spanning list whose length is in the arithmetic model.

At a charged maximizer the same reasoning uses a dummy coordinate for the scalar charges. A separate pair of copies for the two tests permits a central correction in just the off-diagonal rectangle. The diagonal tests stay unchanged. The Euler correction per pair is \(2\kappa\|g_{xy}\|^2-\kappa\|g_{xy}\|^2\). In particular the means in this term are the uncharged degrees per unit mass on the factors.

## Keeping the arithmetic depth bounded

There are two different recursion problems.

* A simultaneous refinement can have a variable number of steps, all on the same small-slope functional \(D\). Repeatedly approximating the optimum by a fine mesh can introduce a new tail cutoff at each step. I used one positive definite perturbation \(D_*\) of one finite approximation to \(D\). The contact estimate bounds the loss on removing the perturbation on every future grading. When \(F_i\) is almost supported, \(F_i\) itself has small gap for \(D_*+F_i\cdot(-)\). Use the actual finite score list of \(F_i\) and calls in narrow bands around its adjacent midpoints. The resulting chain does at least as well up to the chosen error. This supplies all strike bands before any refinement, even when the later ratios of the masses are unknown. The old flags only need rank intersections with cuts on the current interval.
* The minimizing argument ranges over refinements and later appends still more. A jointly named selection for an entire list could change the beginning when the list is extended. Then the computed distance to the old center could also change. I used the diameter certificates of b12:refinements to define a choice for a node and a precision that depends only on the prefix ending at that node. A finite trace records all earlier requests and the entire search, including the unsuccessful comparisons. The comparison of an earlier degree in a new probe direction uses the fixed spanning measurements \(e_i^2,(e_i+e_j)^2\). At an old node they may be assigned arbitrarily small positive coefficients before decomposing the residual positive definite matrix. This avoids choosing the old coefficients with knowledge of all future probes. The proof of termination uses arithmetic induction on a node with a second induction on the current precision. All validation tests use the fixed formulas of the original stage tables. No validation program evaluates a truth predicate for variable formulas.

The extra perturbation witnesses can also be positive definite grids. For a pure covariance \(A\), choose a grid with gap \(\nu^2\) at \(A+\nu K\), approximating that possibly singular objective first. Its \(K\) reading is at least \(b(A,K)-\nu\) by the secant inequality. A grid merely close in metric at \(A\) need not meet this bound.

## Gaussian arguments with arithmetic names

Instead of a separate selection of Borel degree functions I integrate a decreasing sequence of continuous secants as the infimum of their integrals. To justify order between such integrals, bound the first decreasing sequence against a single member of the other. If the pointwise inequality fails to become uniform to tolerance on a box, bisect that box preserving arbitrarily late strict witnesses. The resulting arithmetic point violates an inequality for the limit. Explicit Gaussian tails handle the complementary boxes.

The perturbed probes \(x\pm h y\) are the first axes of orthogonal rotations after normalization. Replacing the second probe by the inverse rotation and averaging the two signs gives exactly
\[
 {\mathbb E}[d_y(G_{x\pm hy})]
    ={\mathbb E}d_T(G_x)+h^2{\mathbb E}\|G_x\|^2.
\]
On the charged side use a fixed secant step \(t\) while taking \(h\) to zero. Young's inequality at fraction \(A/(1+A)\) of the squared norm is exact at \(t=0\), with \(A=1/(2\kappa)\). The upper estimate therefore passes to the decreasing integrals after that limit. This order avoids a uniform continuity assumption for degree at singular probes.

In changing the two input spaces by \(X/\sqrt m,Y/\sqrt m\), the only second-moment concentration needed is for the pairing averages. The fourth moment of the norm of each bilinear entry is at most \(9S^2\) by conditioning twice. For the squared polynomial errors, nonnegativity permits only a first-moment estimate, using the two-column grid conditionally on the new argument vectors. The Gram matrices of the independent argument columns have size at most four, regardless of the dimensions of the original samples.

I used \(s_0=m^{-5/8}\), \(\lambda=m^{1/8}\) and truncation \(m^{1/16}\) in the Gaussian perturbation. A cube mesh of cost \((20m)^m\) is then harmless against \(\exp(-c m^{5/4})\). The finite quotient of translated densities costs \(O(m^{-3/16})\) on the truncated interval. This is uniform for every \(0<t<s_0/(2m^{1/16})\), allowing \(t\) to be chosen extremely small after the number of refinement steps is known.

## A finite null test for deterministic readings

For the random biquadratic discrepancy \(D(s,t)\), sign and zero-mean estimates imply \(D(s,t)=o_{L^1}(1)\) whenever \(s\) is null and \(t\) is orthogonal to \(s\) for \(J\). Testing \(t\pm h w\) forces the cross coefficient to be small as well. Take the error limits at fixed \(h\), then let \(h\) decrease. This gives \(D(s,t)=u_s J(s,t)^2+o_{L^1}(1)\) for fixed null \(s\).

I used the twelve vectors \((e_i,\pm e_j)\), \((a,\pm e_1)\), \((e_1,\pm a)\) with \(a=(3,4)/5\). Their quadratic evaluation matrix has rank nine. The vector \(t_*=(e_1,(5,12)/13)\) is null and pairs nontrivially with each, the smallest absolute pairing being \(2/65\). The reversed one-variable formula puts all \(u_s\) within small \(L^1\) distance of one random coefficient. Applying the same nine-rank computation to each variable of the remainder leaves only \(v_0J(s,s)J(t,t)\). Each column alone reads \(4u\) by the sign pair and \(-v_0\) by the two pure coordinates. The independent column reads the same coefficients up to small errors. Jensen's inequality bounds their distance to their means by the distance between independent readings. This removes the use of a joint weak limit of random polynomial laws.

## The two filtrations and the rounding probabilities

The summand grading and the final grading need not refine one another. Additivity of the degrees on the whole summands forces equality on the interval identified with a single summand, by supermodularity twice. Products of flags on this grading lift by thresholdwise joins. The comparison of uncentered energies in b22:frame follows by comparison through the common original system.

The column split in b21:cal is exact over arithmetic real masses if an independent column selects in advance a complete policy specifying the ideal dyadic rounding at every positive-probability history. Weight each policy by the product of its conditional probabilities. Keep it hidden while the actual first steps are taken. The resulting conditional law is exactly the requested one at each history. The use of a neutral direct sum over formal grading indices provides this split for operations diagonal in the column index. Arrows changing that index require separate justification in a subsequent system.
