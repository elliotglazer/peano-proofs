# Research notes on finite Frobenius motion

## What must be simultaneous

The rank manuscript chooses the angular packets once, uses them to build a common motion, then tests the latter at arbitrary fixed primes. A separate law for each single choice of clipping radius or layout would not suffice. For one finite comparison I use one list containing the union of the requested arcs, crease locations of the masks, primes, repeated axes, observation pairs and interpolants. Refine the radial arcs at all endpoints. On each elementary arc take one two-coordinate velocity table. Afterwards several runs can read different functions of the same atom. A countably additive kernel on a continuum of frequencies is unnecessary for these tests. Selecting a new table in response to each layout would lose exactly the simultaneity needed in the last average.

The basic scales enter at distinct stages. Sector and time discretization have to precede the tangent accuracy. Matched rectangles have potentially very small relative length, so the target accuracy of the observation flags depends on the outer grading too. For the local comparison I fix a finite set of outer dimensions and use their actual positive length ratios. The result makes no assertion that an arbitrarily fine matching chosen after an unknown companion flag will be harmless. That requires a separate uniform estimate as in the subsequent stability test. Clipping estimates can instead be requested on a uniform finite set of radii, extending to each compact interval by the Lipschitz bound for clipping.

## The angular window

The auxiliary four-shift relation is easier to solve in a quadratic algebra than at a complex angle. For positive trace with normalized cosine above \(1-1/(8J^2)\), put
\[
 u_0=0,\qquad u_1=1,\qquad u_{n+1}=a u_n-p u_{n-1}.
\]
Write \(k_0=pd\). The polynomial quotient by \(T^2-aT+p\) gives
\[
 k_J=\mathrm{nearest}(d/u_{J-1}),\quad
 k_2=d-k_J u_{J-1},\quad
 k_1=-ad+p k_J u_{J-2}.
\]
There is just one division to round, even when \(p\) and the required angular precision are both variables. The lower bound \(u_{J-1}\ge (J-1)p^{(J-2)/2}/2\) follows by replacing the normalized root by 1 termwise in the geometric sum. The test \(a>0\), \((32J^2)^2a^2>4p(32J^2-1)^2\) used in the angular-packet argument is stronger. Its rational mass \(1/(128(32J)^4)\) suffices. The power 32 is optional for this part.

Three terms fail by exact monic division. Even allowing many terms cannot rescue the triangle-inequality argument at an interior angle. Rotating by the inverse normalized root bounds \(|x_0\sin\theta|\) by the sum of the remaining normalized magnitudes. For the present comparison the negative endpoint works as well under simultaneous reflection, with alternating signs in the coefficients. No angle test is imposed at the fixed prime of a crossing. Taking an exponent \(j>1\) instead of the exponent one in the main transfer loses a factor \(p^{1-j}\) in the comparison of the bridge weight and \((\log p)/p\). The second exceptional-set argument is only claimed at exponent one.

I keep the two deletion costs separate. Discarding the \(K\) worst ranks uses a lower length bound but no equidistribution among the bad primes. A bound on weighted intersection loss instead costs its own mass divided by the allowed loss. This matters when the score list grows. At most \(q\) scores of magnitude \(A\) can amplify joint-tail errors by \(16A^2q^2\) for the second moment. A statement for each fixed cut with no simultaneous budget is insufficient.

## Finite metric geometry

A direct construction of joint atom masses from intersections of three binary flags is false. Take the three lines in the plane over the field with two elements. Each has probability \(1/2\) in normalized rank, and the three pairwise intersection probabilities vanish. A scalar sample space would have to place mass \(3/2\) in disjoint sets.

The extra information in the tangent argument is a large system of coordinate lines. I first tried to recover a quadratic polynomial in all the coordinates from the coordinate second differences and then bound the high-degree coefficients. This would require estimates on many extrapolated rays. A short rectangle identity does the job. Write the desired displacement as \(a+b\), with \(b\) axial. Take midpoints along the two \(a\) sides and then along \(b\). From the initial vertex the squared distance bound at the center is
\[
 \frac{q(a)+q(b)+q(a+b)}4-\frac{q(a)}4-\frac{q(b)}4 .
\]
The other endpoint gives the same bound. CAT(0) forces the center to agree with the diagonal midpoint. This induction uses the coordinate line comparisons on a larger finite box to obtain translation invariance first.

The main new step is positivity after adjoining formal absolute values. To adjoin \(|v|\) sort the two flags with parameters \(x\pm tv\). The resulting new lines are almost geodesic, by comparison with interpolants of far endpoints. Their separation for fixed starting points stays bounded at all tested heights by sorting contraction. This gives the old speeds again by taking an interpolation fraction \(1/R\). A new axis is allowed to have zero speed.

An initial mistake would be to use the sorted identity at the original center and then apply it at a center involving later axes without justification. Order alone gives just two inclusions. For the translated pair, compare the distance between the proposed upper and lower endpoints to the distance between the actual join and meet. They agree by translation invariance and the original pair grid. Nested intervals give a Pythagorean lower bound on squared distance, so the two extra pieces in the containing interval have small RMS. This repairs the loss without invoking a common apartment.

Now a positive formula \(f\) is inspected on all signed branches of the formal absolute values. The generators \(w_i^\pm=e'_i\mp v_i\) are positive on every branch. On one branch \(w_i^{\sigma_i}=0\). Linear elimination gives a nonnegative representation after adding a large multiple of \(\sum_i w_i^{\sigma_i}\), with a single multiplier for all branches. A zero value of the formal constant coordinate is handled by perturbing it positively and recomputing the absolute values. Taking the meet over the two choices of one sign removes the corresponding correction. This is why the translated meet identity is required. Repeating proves positivity for the finite list. No appeal to existence of a pure state of an infinite order-unit space enters.

I considered separating the finite vector of traces from the convex hull of all grid evaluation vectors. One then has to bound or eliminate the unknown separating functional. A more direct construction is the piecewise linear partition given by rounding all coordinates with one common threshold. Tensor products of independent one-variable hat functions would introduce products that are not piecewise linear. The shared threshold gives precisely the simplex weights
\[
 (1-\max(0,\max_i(y_i-n_i))-\max(0,\max_i(n_i-y_i)))_+.
\]
Their traces are approximately nonnegative, so a small correction gives one table. The common threshold is used only for this approximation. The resulting coordinate variables need not be independent.

## Low bands, returning powers and layers

An unbounded infimum over sequences of subbundle representatives hides both complexity and the reference radius. In the finite descent I take two explicit anchor competitors. At a large negative point \(-r^4\) the clipped transport with radius \(r^5\) and cost parameter \(r^2\) gives cost \(O_b(r^3)\). At a sufficiently positive point the cost is bounded independent of the penalty \(b\). Interpolation initializes the two desired competitors. A large height gap at their midpoint permits interpolation back to the desired parameters from that midpoint and the two far anchors. The cost spent by the two anchor weights is small. Each bad step therefore decreases a nonnegative objective by a prescribed amount. This needs only an explicitly bounded number of rounds.

At the fixed prime one can eliminate the extra coordinate without inverting a three-dimensional real matrix. The cancellation for \(T^j(T-1)Q(T)\) equates the costs of consecutive shifts of \(T^jQ(T)\). Send the latter to a fixed negative exponent where all three individual displacements are small. The number of steps is chosen before the cancellation tolerance. Laurent reduction then gives the uniform phase estimate even at trace zero. At that trace \(U_{j+2}=-U_j\) regardless of the possible dependence of consecutive variables.

Trying to compare the two small rectangles by projecting their intersections on a slice is unsafe. Projection onto the first coordinate of a plane sends the lines spanned by \((1,0)\) and \((1,1)\) to the same line, although their intersection is zero. The full suffix intersection is what controls the increment. In the comparison with a larger rectangle its missing part is exactly the vertical superadditivity defect on that suffix. On a decreasing list of widths the sum of these defects is bounded by a telescoping sum of the original hinges, plus explicit packing and phase errors. The lengths of the suffixes enter as weights. One return suffices on average for each chosen hinge. Its index need not work for all hinges because all the comparisons are with the same original statistic and the same finite family.

A second place where projection can fail is the compatibility of a suffix with a cut after lowering the other station exponent. The missing intersection has length equal to the deficit in the product-cut image inside the fiber product. An integrated error of this size at the base works for all the finitely requested opposite labels by midpoint concavity. With the two layer traces on prefixes this forces the product layer law. On matched rectangles the proof is different. The almost-full projection allows each positive step to be moved through at a cost proportional to its jump. The total variation of the linear staircase is independent of the number of horizontal bins. Their two centered products have mean \((1-m^{-2})/12\) for \(m\) equal common bins, in place of zero at an ordinary crossing.

## Working through a finite digit quotient

Division by \(p\) is not available on a ring killed by \(p^e\). Lagrange interpolation between consecutive lists is integral, but factoring the matrix through two shorter lists introduces inverses of short-list factorial quotients. Bound each valuation by \(u\) by counting carries, clear \(p^u\) on the rows and on the columns, and estimate the leakage of the original map by adding the length of the kernel of multiplication by \(p^{2u}\). On a free module that loses at most \(2u/e\) of the length. Multiplying by the square of the score amplitude is necessary here.

For sorted masks another triangular factorization is useful. Let \(W\) be the Newton matrix for the sorted blocks and \(V\) the original evaluation. A bound \(U\) on three matrix denominators permits the two integral maps \(p^{2U}W\) and \(p^UW^{-1}\). Their composites are \(p^{3U}\). Lower triangularity preserves the ordered position cuts and upper triangularity of the basis changes preserves the coefficient mask. This controls the loss by the torsion killed by \(p^{3U}\). Periodic matrices of residues have binomial degree below \(pe\) on the digit quotient, so multiplication shifts the mask by at most \(pe\) columns except for the last \(pe\) columns, which may simply be discarded. This argument needs no inverse for the reduced evaluation matrix.

The rank error from an arbitrary residue action need only multiply the relative RMS in the pairing calculation. Multiplying by the entire amplitude here would lose the available scale margin. For a coefficient matrix mixing many medium blocks, estimating each block separately also fails when the list is very long. The two fixed polynomial moduli express each whole variable-modulus matrix as five uses of common-modulus matrices. The two factors of interpolation and the two directions cost at most twenty such uses. Truncated leakage allows this calculation before taking a large cutoff.

## Sorting and error order

The common velocity line is sufficient for the probe pairing. Piecewise linear translations in one common velocity are sums of translates of absolute values. Supermodularity after sorting and concavity before sorting give approximate affinity on each common direction. Extending it to parallel lines uses a long finite segment. A velocity-bin exchange is then implemented by a common function with large opposite signs inside and outside the bin. To avoid treating a discontinuous indicator as an available vector, use narrow ramps. A trapezoid formed from four hinges controls the total transition mass by \(4Db+4\kappa/b\) per boundary, with density bound \(D\), shoulder width \(b\), and hinge error \(\kappa\).

In the probe update the mask selects only full sectors. At a fixed depth there is at most one partial sector, giving error \(a/\sqrt m\) in the two-register aggregate for duration \(a\). The expectation of the shift law in the clipping parameter can be replaced exactly on the quantized velocities by weighted midpoints. Opposite tie orders suffice because only the expected midpoint of an inactive sector is needed. The time mesh is chosen after removing short intervals around all activity changes. The lower separation then comes from finitely many positive affine endpoint gaps. Since actual updates contract, the separation is needed only on the prescribed comparison labels.

To pass a clipping estimate to a table no sixth moment of that table needs to be known. The squared overflow is the squared moment minus two integrals of hinges up to the clipping radius. This is stable at additive error \(\delta_2+4C\delta_1\). One can therefore use the sixth moment of the ideal normal reference and separately pay this additive error.

## Remaining geometric tasks

The geometric issues involve common construction of the returns, correct degrees for the graphs and actual subbundle probes, lifting of the crossing cuts, Frobenius and marker cancellation at mixed characteristics, and estimates on the specializations. Each estimate is required for an explicit enlarged list. Lateness or existence at the simultaneous accuracy does not follow from the finite proofs here. In particular a stopping criterion based on passing all tests should not be treated as a provably terminating search without an independent construction.

## Small calculation record

This self-contained JavaScript function returns the family counts and throws on a failed check. It uses integer arithmetic for the shifts, the Cauchy expansion and interpolation, the rounding weights and the finite field ranks. The last family checks finite differences of the clipping paths at separated parameters with floating-point tolerances.

*Editorial omission of the program in original lines 83–205.*
