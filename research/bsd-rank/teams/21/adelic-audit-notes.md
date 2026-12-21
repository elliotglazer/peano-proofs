# Research notes on ordinary adelic prices and the local errors

## Required strength

For one fixed weighted ordinary comparison the price at a place has to cover all *local* continuations of that comparison. Several uses of the sign inequality may have different positive witnesses. They share the geometric table. The useful quantifier order is

\[
 \exists H\quad\forall \text{finite demands}\quad
 \exists (w,P_w)_w\quad
  \text{one weighted loss comparison and all local laws}.
\]

Here \(w\) runs over the selected extensions of the original places. A product of the demands is evaluated at the same positions rescaled separately to charge one. If one rounds the original weights and then forgets the factors \(\lambda_i\), the resulting sum has coefficients \(c_i/\lambda_i\). The quantities to round are \(c_i\lambda_i\). The scalar issue survives even if all the arrays happen to be integral. All factors outside a request's support have nonnegative loss at those omitted places. Retaining a lift maximizing the whole product preserves the inequality when restricting from the common compositum. Maximizing each factor separately would generally give inconsistent local prices.

The unbounded lengths in the ordinary argument occur in three different ways. Enclosures of price cuts use a bounded list of enumerable questions. Existence of a joint solution of closed diagrams is a universal numerical test relative to the fixed tables. Algebraic powers, menus and witness decompositions use ordinary successful computation traces. In particular a finite product of closed support diagrams is formed *after* the cut levels have been chosen. Induction on a succession of alternating arbitrary real prices and requested margins would give no such argument.

## A planar proof of the binary saving

The height obstruction initially gives zero on the right of the global cut comparison. The binary label defect can only be forced simultaneously at finite places if the infinite contribution of all the extra labels is recovered. A binary diagonal costs \((\log 2)/2\) in the logarithm of its Frobenius norm. Sending its bit to every end of a local parity check is attractive because averaging signs kills off-diagonal matrix entries and random flips make the dependence on the input uniform. The remaining problem is preservation of the geometric price.

The proof needs a lower bound on one family of binary code indicators. A code of size \(2^d\) with a possibly different set of determining coordinates on each chamber of the circle works. Duplicate the whole word at large translates of a symmetric zonotope. Its geometric cost is at most the original price plus the price of the shared word on the zonotope. At the next radial expansion send just the determining coordinates associated with each vertex. Trimming the strips of angular width controlled by \(\rho\) costs at most \(4s\rho |V|dL\) in binary units. Outside the strips a wrong vertex loses at least \(2t\rho b\). Choosing the strip tolerance first and the translation factor second yields the integral lower bound by subtraction. The proof uses the finite mixed-bit calculation with two duplicate positions near the target, so a price plateau at the two translated endpoints suffices. There is no need to integrate prices of a family of unknown codes.

I first considered a free lattice with one coordinate for each site. With rational positions the checks may be indexed directly in the physical plane. Clear coordinates by \(q\) and translate by every point of the square \(\{1,\ldots,R\}^2/q\). For a label \(I\), decreasing the projected height solves one internal bit at its unique highest check. All other internal bits at that check have already been fixed. A tie of different checks at the same projected height is harmless. Ties between kinds are walls of the partition. The opposite sweep interchanges the highest and lowest kinds. The difference of free coordinate counts is just the difference of two square translates. This gives the full directional width, so the code lower bound is sharp by the local restriction upper bound. The construction uses \(R^2\) copies in every case.

Checks can coincide across independent labels or with spectator coordinates. Group their local maps but distinguish their tensor factors. Within a label a repeated site should first be replaced by a single bit leg. A projection from duplicate ports need not preserve the norm of an arbitrary input. The norm identity is stated for the merged input space. The label of size one has no external bits, the deterministic output is the scalar one, and the averaged squared norm has factor \(2^{-R^2}\). These are useful boundary tests.

## Supporting prices without an archimedean subgradient

The archimedean part uses only the original cuts, the Frobenius norm and the finite mean square calculation. For a decomposition of \(V^n\) into \(\ell\) terms it suffices that one map has sum of the \(\ell\) relative squared norms at most \(\ell 2^{n\Gamma}\). This pays an extra half of the log term count per summand, which disappears by choosing the decomposition rate *after* the physical square and support have been fixed.

At a finite place the vectorized sum of all permutation matrices of a given type has maximum entry norm at most one. Even identical summands count with multiplicity. The geometric part of this map costs only the width of the sites being permuted. Spectator dimensions may be arbitrarily large. Including them in this width would give the wrong direct sum law. The spectator sites enter the final fold over the polynomially many types, whose normalized cost has a numerical modulus. A rational mesh of proportions, prepared once per finite test, avoids a search for the largest price cut over a continuum. After changing the nearest word by entry projections and insertions, the ordinary binomial theorem bounds each type by the required soft maximum. This also works at width zero by taking the maximum.

Motion for many variables requires a different induction. Freeze the local table and include arbitrary spectators in the universal midpoint assertion. For each fixed number of moving legs the comparison with error \(2^{-a-2}\Gamma\) is universal over array codes. The exterior arrays improve the two opposite corners. In each array one improved corner suffices because its coefficient is \(2^{-a-2}\). Induct on the improvement index with the price fixed and then on the number of moving legs. The powers and exterior dimensions can vary freely. The adjacent binomial ratio estimate includes the two extremes of the permissible slope.

## Quantitative reconstruction from angular data

A uniqueness theorem on unspecified limits would leave a uniformity question. I looked for an inversion using a finite number of angular modes and radial samples. The Mellin moments with orders \(l+3/2\) give kernels \((\cos t)_+^{l+3/2}\). Their Fourier coefficients obey a recurrence of step two. An integral order exactly cancels one numerator when the frequency reaches the order. The half-integer shift gives an explicit lower bound at every requested mode.

At a cell of width \(\beta\) the projection ratio differs from its central value by at most \(\beta\). This gives an angular error proportional to the mass of that cell. An absolute error of order \(\beta\) per cell would have a sum of order one. First bound the total mass using just the constant mode. Then choose the cutoff for the Fejer polynomials of ramps at the endpoints and finally make the angular mesh small relative to the least retained Fourier coefficient. A separate, freely adjustable radial quadrature error is divided by the actual number of cells. The omitted ends in radius are bounded by the total \(E(2r)\). No test is made on a price function between sample directions.

Inverting the radial moments at a requested positive point initially looked harder. A polynomial in \(y=1/r\) can be small on the target interval and huge on the tail. Instead use a tent in \(e^{-sy/4}\) and approximate it by a Bernstein polynomial. The polynomial has total coefficient modulus at most \(3^N\). Its first \(N\) integer powers can be controlled by propagating bounds on
\(\int y^l e^{-jsy/4}g(y)\,dy\) one step in \(j\) at a time. The Taylor error at a step has the integrable majorant \(2^{-m}e^{sy/2}|g(y)|y^l\). Choose the requested moment orders backwards. The factorial bound depends on the largest power currently needed and is available before raising that order for the preceding step. A direct expansion of \(e^{-Nsy/4}\) against the original moments would lose that exponential control.

The circle proof can add a thin angular remainder after knowing the ring size. The allowance has to be divided by \(1+D\log |R|\). These last arcs use the exact tap and subdivision comparisons already present at that ring. Asking for the full angular theorem recursively on these arcs would create a dependence that the argument does not require.

## Three distinct interpolation operations

* The Gauss price uses a grid of distinct residues strictly larger than the sum of the tested degrees. Its field may grow, using a prolonged place. A bad set is marked on this finite grid. Computing a kernel for the rows of an unbounded set of bad evaluations would have a different logical status.
* A matrix unit in an \(n\)-copy power block uses the overlaps of two consecutive partitions. At most \(2n\) cells contribute digits. Bounding the sum of digit counts, instead of charging \(n^2\) cells, gives \(C_p=4\) for every prime. The nodes are in the fixed field of the \(b\)-th root of \(p\). Every difference has valuation fixed by the first differing digit.
* For the penalty the evaluation at zero of an \(n(b^2-1)\)-degree polynomial uses units in the field of the \(b^3\)-th root. All these nodes may induce the same permutation on the finite labels. Their scalar interpolating coefficients still use field differences. This is why a fresh field or larger residue precision after selecting \(n\) is unnecessary.

A possible false shortcut in polynomial domination is to treat nonnegative Gauss valuation as coefficientwise integrality. At \(t=\lambda\log p\), the scalar \(p^{-1}X\) has positive-place price zero and geometric price \(-t\). The correct general bound has an additive \(\lambda\log M\), where \(M\) is the largest coefficient modulus. The unshifted sensors use integral \(c,cx\), and all noise products are algebraic units. Local rational changes of variables are justified as local maps. Their separate valuations never authorize deleting the coefficient fee in a new geometric comparison.

## Relative size of the remaining errors

The ordinary block bound uses the exact finite secant or the price difference of the two fresh queries. Only after the block index has been removed and the continuous inequality passed to the cone may this argument be replaced by a bound \(H_*\) independent of \(b\). This yields the per-input charge
\(4\kappa_*\log(p)(1+\sqrt{1+H_*}+H_*)/\sqrt b\).
For the penalty the exponential integral has Lipschitz constant \(C_0+B\) on \([0,B]\) by the first two moments, including the clipped branch. Thus the smoothing parameter can be chosen before the two-score difference and the scale. For the fresh alphabet the three small-scale comparisons have absolute errors proportional to the middle scale. The entropy and exponential tails are uniform in the charge. Making them small does not require a lower bound for the small simulation charge selected later.

The final numerical outputs are finite approximation traces or an exclusion of a violating trace. The distinction is essential since a set coding a price table remains a second-order witness even when a particular test on it is finite.
