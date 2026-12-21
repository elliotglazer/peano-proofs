# Research notes on the finite Artin comparison

## The relevant obstruction

There are four different growing parameters even before the final analytic argument. At a chosen instance of the graph problem the packet scale G determines the digit counts and batch sizes. The positive price comparison has its own radial index b. At fixed b take the local precision N. After that comes the size of the rear square. Treating b as the packet batch size would lose the factor K((2K)^(2K)−1)/b when the field convolution length K itself grows with the packet. The number n of ordinary copies is a fifth variable. It has to absorb the width of the rear square.

The concern was whether the extraction of a favorable block of n copies asks for a new polynomial simulation, a large conditional event or a fresh price assignment after the common prices have been chosen. The following calculation removes that dependency.

## Eliminating a favorable projection

Take one truncation D with tail cost less than δ on the original array, using the explicit control of the input at the floor. At rear width W an integer n greater than both D+1 and (4W·2K(s+1)/δ)² suffices. Splitting into degree totals gives at most (nD+1)^(2K(s+1)) summands. The truncated block projects from the full block with the same totals, so some full block has loss at most 2δ per copy.

Fix the two perturbed scores on input i and selected line j before these choices. Write P for the original ordinary price and P⁺ᵢⱼ and P⁻ᵢⱼ for the changes at scores aⱼ ± tᵢⱼ. The block at the new score acquires exactly the scalar price ∓ tᵢⱼ dᵢⱼ. Thus the selected mean θᵢⱼ = dᵢⱼ/n is squeezed between

    lᵢⱼ = max(0,(P−P⁺ᵢⱼ−2δ)/tᵢⱼ)
    uᵢⱼ = max(0,(P⁻ᵢⱼ−P+2δ)/tᵢⱼ).

A determinant computation using a *truncated* composition space would be unsafe. For example, fixing total 2 in two copies and cutting each power at 1 keeps only (1,1). The shear replacing the first variable by the sum of the first and second sends this monomial to a polynomial involving (0,2). Restoring the full block is necessary before applying the isometry lemma.

In one copy write U,V for the sums of the uniform first parts over the two input sides. The determinant contribution per copy is the expectation of (min(U,V)−D_K)₊. The first parts are independent over inputs under the composition count, with variance θ(1+θ)(n−1)/(n+1). Therefore a valid lower bound uses the smaller of the two sums of lᵢⱼ, subtracts half the square root of the sum of uᵢⱼ(1+uᵢⱼ), subtracts D_K and clips at zero. All terms in the spanning cost are increasing in θ. Replacing them by uᵢⱼ goes in the correct direction.

This yields b15k:closed at the ordinary radius on bounded price differences alone. The unselected last line is included in the degree count and ensures an upper activity endpoint for the last selected line. It requires no derivative estimate. The new inequality passes directly to the cone diagram with the tail bounds. Consequently the fresh-input secant comparisons can be used on cone coordinates even without transporting them back to arbitrary ordinary radii. This gives an alternative to the last step following b13ht:joint. It uses the same ordinary hypothesis as b10:gatedet and b10:gatesym.

## Polynomial degree and conditioning

Each monomial extracted at one line has bidegree (u,v). Extracting d products leaves input powers of bidegree (u−d,v−d). Substituting the perturbed convolution through the output error variables uses degree at most two per output factor. The bound is u+v, including both sets of input variables, before projecting onto the target error indices. The bound on all target degrees together is 2K(s+1)nD. The maps at the floor are allowed to depend on the already exposed assignment, independently of upper powers. At the upper sites use the integral bihomogeneous identities. Applying a floor map depending on a later power choice would invalidate the argument.

A fixed geometric simulation concerns a different finite list of cleared polynomial arrays. The tower formula over w dividing v has weights n_w/n_v. If the separate loss above each lift is nonnegative, the mean over the lifts costs at most λM/n_v by the empty deformation. The number of lifts does not occur. This would be false after selecting an arbitrary rare lift. A toy example has loss 1 on one atom of mass 1/t and loss zero elsewhere. Its average is 1/t and the selected atom still costs 1. The valid selection uses the sum of nonnegative losses for the entire set of geometric requests. Positive lists instead discard the bad entries only on fixed tap demands. The error on a retained average is bounded using a uniform bound *after* subtraction. Raw powers and large noise alphabets cannot be treated as fixed tap demands.

The power-penalty proof also eliminates a favorable projection at ordinary radius. It uses a one-sided majorant in the difference of the fresh prices. Its interpolation degree is n(q−1) because the integral binomial transformation leaves the factor (rX+Z)^j with j<q. The degree of the unrelated fresh expansion in its own variable can be larger. This is why retaining a separate full coefficient array at the floor is useful in both calculations.

## Range estimates for primes

The arithmetic Frobenius convention matters in a nonabelian extension. To receive label σ from source g one needs φg=σ, hence the class of σg⁻¹. In S3 there are 18 of 36 ordered pairs for which g⁻¹σ differs as an element. Class counting alone misses this reversal, since the two products are conjugate. The local places used in the supply step must actually satisfy φg=σ.

The contour in bkd:primes gives dyadic error Kx^(−1/12). At log frequency u a log interval of width exp(−u/13) has room for M split primes provided exp(u/156)>2MeK, using the middle half with the endpoint allowance. The exponent 1/156 comes from 1/12−1/13. At unused filler periods u ≥ c(log G)^8 this permits error in placement exp(−(log G)^3), even after accounting for the CRT coefficients exp(O((log G)^2)). At the smaller CRT auxiliary prime sizes it suffices to allow a relative width 1/log G.

Summing the actual dyadic error as a geometric progression gives absolute error 64K A^(−1/12) for every interval from A through B. This avoids any dependence on the upper endpoint B for the reciprocal sum. For an old marker D′ and a current frequency u, use A = inf(D′)/u ≥ exp(G)/b₊. The old-marker class error over the O(G) types is exponentially small. The partial prior still uses the log lengths because it concerns the *size* of the reciprocal sum. Its error has prefactor G^(−190).

To count poles, retain the identity

    ∑ a(p) log p = A F(A,B) + ∫_A^B F(z,B) dz,

where F is the reciprocal weighted sum. The uniform bound now costs at most 64K B A^(−1/12). Applied to [ρs/r,s/l], the error divided by s is small uniformly for all s above one threshold, across the finite partition. Choose ρ near 1 before the split prime P, since ρ controls both the weighted pole loss and the negative height shift. Once G and all candidate ranges are fixed the same P suffices for every prefix and every candidate. No size relation between P and the eventual radial index b is needed beyond the later finite estimates.

One bad bound in the last removal would count every denominator place with weight one against a restoration loss of order 1/P. A range up to P³ makes that useless. Scaling every site, including the background, by z_p = m log(p)/(p u₋) supplies all the required pole windows at one place at once. The recession comparison leaves only z_p times the restoration loss. Summing over the whole denominator range costs O(1+log P), so the normalized error vanishes.

## Other checks in the calibration

* In the raw arrays retain a common low floor when varying digit sites. Leaving an original zero tap on top of a moving tap introduces the maximum of the two heights and destroys the affine subtraction used for convexity. The original b10:starraw explicitly replaces those taps. Its later composition paragraph must be read with this exception.
* In the short alphabet calculation eb is even because the field is totally imaginary. A separate rounding of b to an even integer is unnecessary. In the lattice collision bound the candidate difference has coordinate norm below p₀ at every split place, since e log(2R)/log p₀ tends to 1/(4m).
* In the row sweep the projection error is bounded by the variance under the full assignment law. Conditioning on an earlier row value could correlate the words. The upper price bound comes from the unconditional entropy of a function on the full assignment product in the presence of other readings, which preserves the stated variance estimate.
* A first-pivot basis of V can have different pivots from its last-pivot basis. The insertion weights in b10:starmatch remove precisely the coordinate rows with last index among the last pivots. The triangular sweep in reverse order instead needs the first indices. Both descriptions are required, including with tied increments. The tests cover every 4 by 4 binary and every 3 by 3 ternary matrix.
* The reserve really has residual width Wα−D₀. Its shift contributes −neD₀ to the reserve and total predicted slopes. Only the active X packets need Wα in the current-marker RMS estimate. For the mixed upper bound the reserve contributes exp(−2D₀)I to the squared scaling, so the perturbation of each log row distance is at most log(1+exp(−2D₀))/2.
* The active slot order at the leading adapted row is needed in full. An order-q pole requires q log p in energy at pI, and the input must reach order q before the first-order Frobenius rule. Replacing the adapted order by one throughout would lose that factor. The checked substitution retains it.

