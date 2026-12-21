# Research notes on residual poles and the first ordinary vector

## What has to be detected

For the full three-image lift on the selected equation the relevant analytic object is a quotient of two specific linear ray functions. A denominator zero on the critical line carries no information by itself. One must charge its order minus the numerator order at that point. An integral count over a disk can hide a local deficit behind a surplus elsewhere. An individual residue can also be too small to yield a useful bound on the Mellin inversion error. These two facts led to two separate arguments here.

One argument starts with the strict polynomial record already supplied. It gives a resolution depending on the actual two margins, with no minimum spacing inside the disk. The second starts with failed values on the positive imaginary axis. In this case the analytic failure itself bounds how closely two lists could be paired. This gives a direct estimate for the graph resolution bypassing the polynomial record. For compatibility with the original MI predicate I also worked out the much less economical conversion back through the original record with its seven auxiliary parameters.

## Field and local arithmetic

Use \(z=(1,-1;1,1)\) on the plane over three and \(w+w^3=\eta=\sqrt{-2}\) with \(\eta\) reducing to one. There are two cubing orbits of odd torus weights. The trace of \(z\) reduces to two. The orbit \(5,7\) is forced. All three dimension and double-coset tests survive the incorrect choice \(1,3\). The diagnostic checks the signed value using the trace and determinant of each original matrix, independently of the coset construction.

The top field for a prime twist can be reduced twice. Quotienting the cyclotomic coordinate by the character kernel gives degree \(48h\), where \(h\) is the character order. For even \(h\) there is still a central element acting trivially, namely \((-I,-1)\). It acts trivially on both inducing characters individually. Quotienting again gives degree \(24h\) and preserves the full local cycle lists. Quotienting by a scalar subgroup without this matching of the two factors would give a wrong list. In particular the first component no longer defines a projection onto the full three-image group after the second quotient. The correlations descend by dividing the old group sums by the fiber cardinality.

The parity at infinity is separate. The character at a quadratic twist modulo five is even, the one modulo seven is odd, and both scalar images have order two. On the split involution the line signs cancel while the nonsplit coset action has no fixed point. Thus the signed trace remains zero, including for odd twists. This controls the real exponent in the Gauss multiplier formula. There is no extra Gauss sign from the term of degree four. Its permutation sign belongs to the determinant already.

On one decomposition orbit of cosets let \(l\) be the number of inertia orbits. The invariant coordinate on each exists if the stabilizer acts trivially and is then unique up to a scalar. On return after \(l\) powers of arithmetic Frobenius insert a compensating inertia element. A different choice changes the value by the trivial stabilizer scalar. Repeated entries correspond to different coordinates and must stay repeated. At a ramified twist taking the character value zero on nonunits fails in general when a primitive factor is restored. The invariant space of the product action determines that factor.

For example if the original inertia on a two-dimensional space is a nontrivial quadratic scalar, twisting by that same local character changes dimension zero to two. The finite translates of the original series still remove every index divisible by the prime. The two-dimensional determinant must be divided away only where it is a unit. On \(\Re s\ge a>0\) its modulus is at least \((1-p^{-a})^2\). The dual equation is used on the remaining half-plane. Multiplying the determinant back as though it were the missing Euler factor would reverse this correction.

## Contour matching replaces a lower bound for a single residue

For the conductor square root \(Y\), let \(f(t)\) have coefficients \(a_n\) and weights \(e^{-2\pi nt/Y}\) and \(g(t)\) the conjugate coefficients with the same weights. Taking the cross difference
\[
 t f(t) g(1/t_*)-t_* f(t_*)g(1/t),\qquad t_*=(2Y^2)^{-1}
\]
eliminates the unknown unit scalar of the Fricke equation. The leading exponential controls \(g(1/t_*)\) from below. The factor can be tiny, so I kept this lower bound only where a division actually occurs. The direction from failed tests to graph violations multiplies by this factor and needs no inverse.

For failure tolerance \(\epsilon\), take the large integer \(R\) of b21ra:contourdata. Two tests at \(t\) and \(t_*\) are sufficient. List both sets of critical zeros through \(R^8+2\), obtaining a count at most \(U=R^{16}\). Use the same list for both horizontal boundaries. An ordinate blocks at most one choice of their absolute height on the specified grid. At the selected height each factor has log modulus of size \(O(R^2\log R)\) by factoring in a disk about \(2+iv\), whereas gamma contributes \(-R^8\). At the two vertical boundaries the Euler expansion and the reflected line separately give integrable majorants.

If every denominator occurrence \(b\) can be assigned a different numerator occurrence \(a(b)\) within \(w=R^{-64}\), the rational multiplier
\[
                         \prod_b (s-b)/(s-a(b))
\]
cancels all poles in the rectangle. The multiplier is within \(2R^{-28}\) of one on the boundary. It need not be close anywhere inside. Each numerator zero assigned to a nearby but unequal denominator has one occurrence consumed in this argument. At a coincident pair the product is interpreted after cancellation. Using a nearest numerator independently for each denominator would fail. For example two denominator copies at zero and one numerator copy at zero leave a simple pole. Injectivity is indispensable.

The modified contour yields the original imaginary-axis law to precision sufficient to contradict the cross difference. This step never evaluates the quotient inside a pole cluster. It uses the primitive meromorphic equation before signed holomorphy. A vertical gamma estimate follows by moving the logarithmic integration line by one imaginary unit. The reflected line takes care of the gamma poles at nonpositive integers.

## A direct Poisson estimate from failure of matching

A failed matching gives a subset \(X\) of the denominator occurrences with fewer than \(|X|\) neighbors \(Y\) at distance at most \(w\). This follows from the marked vertices for a largest matching. For bounded arithmetic the largest matching can be found by search on the finite incidence table once the comparisons of distances have been made in the analytic system.

Take \(h\ll w\), \(x=h/(8U)\). Integrate the real part of the logarithmic derivative difference against the positive normalization of the kernel over the union of the intervals of radius \(h\) at \(X\). Each positive occurrence gets its entire own interval irrespective of overlaps. Every negative occurrence in \(Y\) costs at most \(\pi\). The other negatives are separated from the union by at least \(w/2\). The two sums of Poisson kernels on this union thus have integral at least
\[
                \pi(|X|-|Y|)-2|X|x/h\ \ge\ \pi-1/4 .
\]
The union has length at most \(2Uh\). Regular parts and terms outside the local lists cost at most \(16W/(w\kappa)\) pointwise. Thus for the \(h\) chosen in b21ra:uniform some height has real part above \(64W\). The lists may have equal total counts, or the numerator list may be longer. The calculation only uses the deficit of this subset.

This gives a polynomial resolution \(m\le R^{138}\). In particular one avoids taking a circle about a single zero with radius smaller than every gap. Starting instead with a genuine passing disk one can use the original boundary margins to isolate both lists on that disk from the remaining zeros, and then take all its denominator occurrences for \(X\). There is no need for a matching search in that direction.

## Finite moments and the choice of the grid

The raw transform is valid only for real part greater than \(1/2\). At small \(x>0\) it is its continuation which is large. The pointwise upper bound at \(x\) cannot be inserted back into the original integral there. I instead expanded the difference \(dW(z^{-1}+z^{-2})-\mathcal L_t(z)/z^2\) at one. Coefficients can be computed on radius \(1/4\), where absolute convergence holds. If no violation occurs through \(H_2\), the first \(N\) coefficients are nonnegative up to their very small tails beyond \(H_2\). On radius \(1-x/2\) the truncated remainder at \(x\) is controlled by a logarithmic derivative bound on the displaced half-plane. The two losses are at most \(2d\) in total. This is incompatible with the strict peak after the \(d/16\) oscillating coefficient is applied. The argument does not interchange an infinite prime sum with an integral on its critical boundary.

The numerical restriction to \(M_0\) of order \(m^2\) starts per cell uses a second cancellation. A direct uniform estimate of the prime sum under small changes of a profile costs \(e^{m/2}\). The constant term has the same problem. The class transform before shifting contains a pole of residue \(1/d\). Shifting the correlation integral to \(\Re z=1/m\) subtracts exactly that constant term. On the displaced line the profile transforms have bounded square integrals, with cost \(\epsilon^2\) for a difference. Beyond height \(m^6\) each transform costs \(O(m/|y|)\) by variation. This gives
\[
  2^{24}d^2 Wm\log(m)\bigl(\epsilon(1+T)+m^{-4}\bigr).
\]
The special use of cyclic class transforms here requires the Dedekind exclusion for those fields too. The alternative weak off-line argument of GT 14.11 has a different hypothesis profile. I do not claim the polynomial bound under its weaker analytic input.

Keep the original fine grid as part of the common graph matrix, even when choosing only \(M_0\) of its positions per cell. Every cutoff from zero through \(mM_0\) has to be available, since a short length can give the violation at a much larger preassigned resolution. The field of binary bits supplies independence up to four coordinates. Two distinct affine evaluations supply independent locations and thresholds. Shifts by prime powers exceed \(3\beta\), so the prime sum sees independent choices. The main product is charged only on the diagonal band of width \(3\beta\) on each side. Costs of the selected pieces are bounded using \(8T+1\), without charging empty cells through \(m\).

The mask rule maximizes rational approximations to the ordinary prime excess. This gives one mask to be subjected to the much more expensive graph comparison. No implication from a sum of successful graph evaluations to success of an individual evaluation is needed. The single-matrix version can inflate to a joint field first, or the calculation can select an individual field along with the mask. The larger field changes the deletion set and the discriminant allowance, so both must be recomputed. There is no polynomial running-time claim. The powers of two, graph sizes, and auxiliary field constructions can be very large.

## Working back to the original signed record

An alternative to the matching estimate is to find a numerical disk certificate. Separate the graph's critical ordinates at the finite disjoint scales \((\tau_j,Q\tau_j]\) with \(Q=R^{80}\). At an unused scale, distance at most \(\tau_j\) is an equivalence relation. If every class were individually balanced one could match inside those classes. The deficient class is put inside a disk of radius \(\sqrt Q\,\tau_j\) with rational center rounded to the \(\tau_j\) grid. A distant denominator zero contributes to the logarithmic derivative of the remaining analytic unit, whose total variation on twice the disk is small. The coefficient norm on the actual disk is therefore dominated by a single monomial with the order of the entire cluster. Using the maximum of real and imaginary parts at the leading degree and their sum elsewhere costs the factors \(1/\sqrt2\) and \(\sqrt2\). The unused scale guarantees enough slack even for repeated zeros.

The explicit calculation of b21ra:search uses the large disk bound \(B\) in the AH record, including the discriminant itself in its exponent. Using the logarithm of the discriminant here would understate the allowance of this particular verifier. For the graph calculation the sharper MI disk estimate does use its logarithm. The difference matters.

For the reverse conversion approximate the quotient by the entire Mellin integral supplied by a putative cross identity on \(0<t\le1\), with scalar evaluated at \(t_*\). One must multiply by \(F_4\) before applying Cauchy to the resulting error. Boundedness on the outer disk and very small error near \(2+iT_0\) give small error on the original circle by splitting the Taylor series. The winding of the approximation times \(F_4\) cannot be less than the winding of \(F_4\). An explicit mesh in \(t\) and the geometric tail turn this contradiction into a certified failed test. The reciprocal gamma factor is bounded directly by the initial product and logarithmic tail of DZ1.

## Quantifiers at the exit

For one selected equation a common list of primes from GT 12.2 can be chosen before any disk. At a chosen prime one needs every nonprincipal character as well as the untwisted relation. The missing principal Fourier sum comes from the undeleted local recurrence. The single extra prime used for cuspidality need never enter the signed list. In the full-image case a commutator of two lifts gives a class above \(-I\) fixing \(\mu_{3C}\), so its good trace is exactly \(-2\). The horizontal-mean calculation at every cusp then has a factor \(-4\).

The implication to the ordinary matrix test uses the normalized twists and residual lowering at the actual models. At \(81\) the case \((0,-1,0)\) starts at one, the case \((1,0,4)\) at three, both with the modular correction included. The ordinary projected level is prior to every marked replacement. A nonzero simultaneous kernel gives an integral primary image in characteristic zero by the unit resultants. It does not choose a lift of the given residual eigenvector. The later pure selections, local comparisons and common marked objects are the separate inputs at the start of GD.

If the ordinary test fails, the implication from absence of all dyadic failures closes as a number assertion with one existential dyadic index. This gives a terminating search for one comparison to exclude, even without assuming the upper graph inequality. A primitive recursive bound follows externally by the same conservation and term argument as MI 46.8, conditional on the uniform proofs leading to the ordinary test. The polynomial bound on the resolution at a given dyadic index is explicit. I found no direct numerical bound on the first necessary dyadic index independent of those proofs.

## Removing the dyadic argument grid

The graph construction works for a prescribed twist. To avoid evaluating all characters in the same comparison, fix a cyclic order of the \(s\) listed characters and use only the character at \(j\bmod s\) at precision \(2^{-j}\). There is also no need to run all dyadic arguments. I first considered \(3/4+2^{-j}\). A nonzero function with a multiple zero at \(3/4\) can be below every one of those tolerances, so an accumulation point alone gives no quantitative implication. Use \(3/4+1/j\) instead. This approaches \(3/4\) slowly enough for interpolation.

Given a failure at \(u\in[a,1]\) of margin \(\gamma\), take the \(n\) nodes for that character in the fixed block starting at \(J=(n+s+16)^4\). Their distances from \(3/4\) are at most \(a/8\). Their mutual spacings are at least \(1/(4J^2)\). On the circle about \(3/4\) of radius \(3/4-a/2\), each factor in the Cauchy error ratio is at most \(1-a/4\). With \(n\) chosen using the logarithm of the elementary upper bound divided by \(\gamma a\), the remainder is below \(\gamma/8\). If all scheduled tests had failed, the interpolant would have size at most \(3n(4J^2)^{n-1}2^{-J}<\gamma/4\). The two bounds contradict the original failure.

Thus one rational argument, one character and one chosen mask per index suffice. For a supplied record on the original list the index bound uses the point and margin of the reverse conversion. At an omitted prime for the reduced list one still needs the transformation and cusp argument to move to a listed twist. I have no claim that the original numerical margins persist in that change.
