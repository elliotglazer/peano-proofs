# Separating the two prime-power sums in the rank calculation

[One list](../../../releases/bsd-rank-v1.0.0/signed.pdf) · [Pairs of intervals](../../../releases/bsd-rank-v1.0.0/rectangles.pdf) · Verification (`working/signed-review.md`)

## Why a signed function

For the upper rank inequality we need a test of mass close to one, with the elliptic prime-power sum close to minus half the central order. The original proof obtained this by controlling short translates and then testing a long positive average. The question was whether one can prescribe just one list, possibly depending on the nonzero coefficient, before placing the measured intervals.

Take a Gaussian times the given $L$-function and integrate on a vertical line. The Euler product on the line three units to the right of the center makes convolution with the elliptic prime powers correspond to replacing the series by its negative derivative. All identities are used after multiplication by the series. A division by it on the critical line would make the argument depend on the very zeros it is supposed to test.

If the first m coefficients vanish, integrating m times from the left produces a signed function p of mass one. Applying the same operations to the negative derivative gives a step of height −m, with an exponentially small error on each side. Averaging the two functions over a box of length T gives a box and a ramp. Their integral pairing is −m/2 up to an error tending to zero. When the earlier coefficients are only small, subtract their actual polynomial before carrying out the integrations. At the line of absolute convergence the change in the Euler identity is explicitly bounded. A decreasing search on the index arranges that the small coefficients absorb the required length T, even when T grows rapidly as the current lower bound decreases.

## The scalar majorant

The price and the scalar prime-power sum use the unsigned function. One cannot infer that its prime-power sum is small because the signed sum is controlled. The positive density k in SG §3 was chosen by asking for the von Mangoldt convolution of the density to group into a sum with coefficients log n. The atom at one of the ordinary geometric series is important for this identity. Two differentiations supply a function of integral zero and logarithmic moment one on the multiplicative variable before summation. The resulting geometric sum is positive. The main Riemann sum term cancels the growing exponential with exactly the right coefficient.

After normalization both p and k have unit mass. Their long averages can differ appreciably only near the two ends. Convolve k with a two-sided exponential and place a small multiple near each end to dominate the discrepancy. This keeps the integral of the positive function close to one. It also preserves the estimate on its scalar sum. Truncation has to be made after bounding the separate exponentially weighted tails of the quadratic forms.

## From continuous functions to a single list

On each small cell, expose the two nonnegative means corresponding to the two signs. Each bar diagram is a nonnegative combination of interval indicators whose total coefficient is the value at the first cell plus the sum of upward jumps. Choose one of these intervals with its sign. These probabilities give independent cells, and every prime-power displacement is longer than a cell. The discrete terms therefore have exactly the desired means. The only covariance error comes from the continuous scalar kernel on the squares of individual cells. Total variation keeps the cost bounded uniformly as the resolution is refined. A small bias toward the positive sign permits a strict rational decision even when the selected integral is near zero.

## Rectangles in the lower comparison

The same functions give a different reduction for the lower rank inequality. Two opposite signs on a pair of short intervals eliminate the angular term, giving a lower bound for the **directed scalar** comparison. An upper bound follows by averaging an interval of length 24 against k. On a definite portion of the translates leave the designated short interval as a complete summand and partition the rest into lengths between 1 and 9/8. The lower bounds on all remaining summands permit subtraction. This is the point at which positivity of k is used. Now each angular term separately has a two-sided bound.

Convolving one of two arbitrary intervals with a function of mass one changes it only by an average of two endpoint intervals whose lengths are controlled by the displacement. Move the longer of the two intervals. The loss is bounded by a constant times one plus the shorter length. For the scalar term use k, for the elliptic term use p and add the one-sided integral of the central order before smoothing. On adding the two orientations, the corresponding areas sum to the product of the lengths. This explains the coefficient of the principal term in SR §5.

The resulting bound with small earlier coefficients is useful only for a preassigned finite range of lengths. A search that enlarges the range in response to an unforeseen geometric demand requires a separate argument. The geometric sources of the profiles, increments and measured forms remain distinct obligations. The original normalizations and pair comparisons are in the numbered papers (`GENERAL.md`), in particular the analytic section of I. See the original source record (`SOURCES.md`) for the rank manuscript and the two auxiliary papers.
