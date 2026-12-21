# Notes on the direct implication U

This is the mathematical working record for `direct-capstone.tex`.
The earlier `u-main.tex` kept a signed comparison open. Its
`b28:upersist` and station construction survive, while the comparison
below goes through the scaled point codes and ordinary prices.

## What can be chosen before the analytic parameters

* Fix the actual equation, independent tuple, least witnessed order m
  and one witness u at m. The witness at a higher order gives existence
  of such an m by PA least number. Its precision gives no useful
  bound on the precision needed at the first order. The radius-eight
  sum bounds all central tails at once. In particular a success at u
  has limiting modulus above 7·2^(-u-3), so λ = 2^(-u-1) is safe
  even when m = 0.
* There are two height conventions. The doubling norm degree of the
  rigidified fiber is half the limit of the logarithm of the x-pencil
  height divided by 4^n. The bounded difference is killed by division.
  The determinant lemma works before knowing that a given independent
  tuple generates a finite index subgroup. This is essential for U.
  If R is a rational approximation to an orthonormalizing matrix and
  d₀R is integral, use the actual points given by d₀R and scale the
  mixed amplitudes by d₀^(-2). The division tower gives the rational
  coordinates. The point packet uses actual multiples of these points.
* For G entrywise within e of I and any positive semidefinite V with
  this diagonal, the loss in the margin 2 tr G − tr(VG) from r is
  at most r e² + r(r−1)e(1+e). This follows from the 2×2 minors.
  Taking e = 1/(128(r+1)²) makes it less than 1/32. Unknown real
  off-diagonal tape entries may vary with the chosen width.
* The exceptional set S for the rational station comparisons must
  precede ρ and the whole support. The exclusions in matching a new
  coefficient code apply to the windows used to form it. They cannot
  be newly omitted from the measured rational prime sums. Use the
  initial marked family on the old system and keep its old local
  evaluations in every enlargement. The point and old placements
  share the initial external factors. The old blank-factor reference
  and the positive-order path product do not enter.

## The order of ordinary prices and point extensions

A possible circular construction first fixes the measured cap center,
then goes back to choose good regular profiles centered there. The
measurement needs a finite menu of those profiles. A second difficulty
is that a bound on the mean for each fixed direction does not imply
a bound when the direction is chosen after the layout. For example,
a fee equal to N only in position i of row i has uniform mean 1 down
each column and mean N under the rowwise maximizing choice.

Use the corrected-chart theorem `b06:ucorrect` instead. One level and
one finite menu per layout give an upper bound simultaneously for
every selection of one direction on each layout. The proof bounds
the unsubtracted prices of the pasted pieces at single-box mass
widths. They are nonnegative by projection of the neutral cover.
The bound from rounding a unit grid uses 5^4 possible preimages on
each invariant piece. Summing over the pieces before choosing a
direction removes their number from the estimate. The affinely
subtracted price can then be read at a common base of our choice.
Its sign need no longer be positive.

For a layout L let R_L be the largest mean residual over its menu.
The mean here is over the four directions s and two signs ε with
the same left parameter a. Taking eight independent maxima would
spend an unjustified budget. Simultaneous approximate maximization
gives the bound for the mean of R_L. Use the score in `b28:dcupper`
with this penalty. It is computed entirely on the original data,
has mean above 15/16, and is negative on empty layouts. A largest
approximation within 1/64 picks a nonempty layout above 7/8.
Only this layout requires a point extension. There is no averaging
over a family of different limiting point constructions.

At this layout pick a rational width w just above μ, with δ = w−μ.
Do not replace μ by w without changing the target. A surjective
evaluation with positive kernel would need a separate slope estimate
on that kernel. Add a disjoint full box of mass δ at positive x.
Its moment is at most δ and its averaged degree plus δν is at most
δ(μ+ν+1+Cℓ^(-1)log(2/ℓ)), with ℓ = 1/16 and δ < 1. This is made
less than ρ. The evaluation has rank exactly w by `b12:prank`.
Project the enlarged cokernel onto the original one for local costs.
No prime pairs to the added box are needed. Include reverse calls
at the displacement by **w**, in addition to all original calls.

## Raw coefficient and corrected receiving phase

A projection to one invariant piece of the old coefficient marker
across all spans is compatible with the old monomial action. Shrink
the piece and the terminal cap in the normalized chart, keeping a
positive lower fraction σ at this trial. In the raw labels the
translated cap tends to κg for a single unit κ on the whole list.
The piece projection is made only on the coefficient endpoints.
Projecting the receiving slots to the same piece would change the
costs and measures. Use the rank-continuity estimate in `b29v:raw`
on the unrotated coefficient family, and the corrected normalized
phase on the full receiving family.

A single scalar coordinate need not have conditional variance 1/4.
For h a prime-power multiplier, unit γ, and quaternion directions s,
the sums of products of the s-coordinates of (aγ,aγh) and (aγ,κγ)
are respectively Re h and Re(a conjugate(κ)). These are pointwise
identities. The common sign kills odd terms. With coefficient 4 this
leaves the factor 2b(p^j) in the prime sum, and the mixed drift
−2 tr G Re(a conjugate(κ)) times the integral of f. Choose |a−κ| ≤ β
after measuring κ. The loss is at most (r+1)β² times that integral.
This includes a circular phase law without any fresh assertion about
its covariance.

The four directions act differently on the section degree. The same
ordered probes have real vertical coefficient V_ij and three further
readings v_ij independent of s. The horizontal quaternion η_ij changes
to s η_ij conjugate(s), of real part G_ij. The sum over s of its
imaginary parts vanishes, so the averaged cost is tr(VG). Deducing
the same formula just from diagonal heights would leave alternating
minors free. The genuine six extra ordered pairs, separate from the
linking pairs, are important. The stronger inverse-matrix statement
`b16:sinverse` would use the full identified tape matrix and additional
phase assumptions. The diagonal argument avoids both.


## At the physical indices

At the first offset A₀ include each negative argument of the two signed
kernels before choosing A₀. All first spans A = A₀ + u_i must be
positive. On the chosen cap fix the compact band, inner mass bound,
torsion data and depth numerators δ₁, δ₂. Choose a common late
k = 2^j and use [k]Q, span A/k² and depths d = δ₁/k², d′ = δ₂/k².
The factor k²δ₁δ₂σ can be made large. Choose h₀ **after** k.
The price O(h₀²) divided by h₀ℓσdd′ then tends to zero. A claim
of uniform small normalized price with h₀ fixed before k would be
wrong. At a repeated bad contact use one containing sum and its
intersection per prime. The upper and lower presentation losses
are charged at their actual ranks.

For the interval pencil write q = −degree(top)/rank at the middle
position. Critical evaluation gives q = O(h₀/(ℓσd)) on the compact
band. The outgoing normalized loss is at most 2q. The incoming one
is at most 2q plus the three first absolute deviations from the affine
centers with weights 1,2,1. The estimates apply before inducing the
pencil. On induction the original losses are multiplied by the
frequency moment, and the specialization of the saturated intermediate
sequence is exact. Thus the sum of all middle local homology lengths
is controlled by the two outside defects, once per prime. Repeated
tests at the same prime use the actual finite multiplicities.

The second scalar adjustment requires tensoring the interval with J
and a neutral multiplier of rank 1/|J|. The bound |J| close to one
alone does not control M(1−|J|) for an unbounded correction M.
With the actual multiplier the error per rank is instead bounded by
the first absolute deviation on J about −M, times the frequency
divided by |J|. All arrows still use the same old neutral tapes.
At a fixed first shift kernel and image degree recovery together give
the two-sided test on every moving selector. The ordinary-convolution
version `b22ps:ordinary` then applies. On the receiving side the same
argument uses strictness of the limiting composite. The horizontal
products retain their actual degrees and graphs in both meshes.
Semistability of the old unlinked lines is used in building the link.
The mesh argument uses admissibility of the fixed linked factors,
their split pencils and their actual degree on the lower cylinder.

A separate issue is local simultaneous cost. Pair estimates alone
cannot be summed over repeated powers. Partition modulo log p and
use a common thick bar for an entire row. The loss lower bound in
`b18:iupowers` charges the smaller frequency on every pair, less
the one mesh error. The induced map must reach each endpoint bar
separately through the common bar, and the section image must factor
through its joint image. This is enough. No surjection onto the
product of all endpoints is asserted. For the transfer to a mixed
section, choose the pencil combinations after summing the prescribed
duration lengths. A fixed integer determinant between two combinations
is negligible at the inner normalized index even when divisible by p.

## A short analytic route

Set h = 1/16. Use a two-cell test with amplitudes 1 and age modifiers
exp((x−b_i)/2) so that f is exactly constant on each cell, with relative
sign ±1. There are no same-cell prime powers. The two signed tests
give a bound on the absolute value of the tent sum V_h at a single
lag. Select that lag by maximizing approximate absolute values over
a fine rational mesh on [2h,Z]. A Lipschitz bound by four times the
number of powers gives the same bound plus one everywhere on [0,Z].
In this step include every good power. The omission of a good prime
costs at most four since log p/(√p−1) ≤ 2.

It is unnecessary to divide by the Euler function throughout the
strip. With T_h the bilateral transform of the tent and F the deleted
function at 1+z, consider

    C_Z(z) = F(z) ∫₀^Z exp(−zx) V_h(x) dx + T_h(z) F′(z).

Use coefficient sums in 3−z. At radius 1 the infinite version vanishes
by the good Euler factor recurrence and the omitted tail costs at most
8M exp(−Z). At radius 3−ρ/2 the one-lag test bounds the whole sum by
M(2D₁/ρ+2). Split at degree n, chosen by the second bound, then take Z
large for the first n coefficients. This uses the bounded interval only.
Divide at the single positive argument ρ with |F(ρ)| ≥ λρ^m/2. There
is no quantitative assertion about the distance to any other zero.

For the actual test, smooth ρ exp(−ρx) truncated at T by convolution
with the single indicator [0,h], normalizing by √T_h(ρ). Its
autocorrelation is exactly the convolution of the tent with

    ρ (exp(−ρ|x|) − exp(ρ|x|−2ρT))₊ / (2 T_h(ρ)).

This removes any need for extra regularity of the elliptic prime
measure. Decrease the truncation error first, take n and Z as above,
and the resulting bound on 2T(J)+m costs only ρ(B+1+16|S|). The
scalar rectangle bound is used by positive layers, with total layer
mass ≤ρ and length-weighted mass ≤1.

The station step needs the actual simultaneous price for the ramp,
not a statement of weak convergence at each fixed prime. On cells
of length h with integer T each ratio J(x)exp((x−b_i)/2)/M_i is
monotone, increasing up to T and decreasing on the final cell.
One threshold selects at most one interval. Independent cell choices
give exact pair means at all prime lags. The same-cell error is only
in the smooth scalar double integral, bounded by 4 Σ M_i² ≤ 256ρ.
The uniform approximation is chosen **after** T, small enough even
for the exponential count of contributing powers. The level z must
be common before this average, since otherwise A² would vary with the
layout. In contrast the short test can choose a separate level for
each relative sign because it uses only the upper bound A² ≤ 81.

