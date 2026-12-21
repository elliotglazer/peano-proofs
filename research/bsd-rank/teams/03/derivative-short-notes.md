# Length of a simultaneous derivative and higher-index prescription

## Avoiding the large interpolation constant

The original construction in `derivative-jets.tex` perturbs a Vandermonde matrix centered at integer nodes \(1,\ldots,m\). It requires interval widths smaller than the reciprocal square of a crude inverse estimate. After exponentiating the logarithmic coordinates this gives a very large product bound.

Rescale the intervals into \([1,3]\), with a gap \(1/m\) between consecutive closed intervals. For one node per interval the \(i\)th Lagrange denominator has lower bound \((i-1)!(m-i)!/m^{m-1}\). The factorials remove the extra factor of \(\log m\) in the exponential bound for the inverse. Signs of the determinants agree for all these ordered tuples. Consequently the inverse of an averaged matrix is a convex average of the inverses with weights proportional to the absolute determinants. Averaging the inverses with the original probabilities would generally fail.

## Resolving the two sign distributions

The positive and negative trace distributions within an interval can have different mean columns. Their difference times the mass can swamp the desired target, so subtracting a fixed half of each is unreliable here. Instead test any row of absolute sum one against both signed mean columns in every interval. If all the signed pairings were small from above, one could interpolate separately inside each interval to make all unsigned pairings small in absolute value. That contradicts the inverse estimate just proved.

Thus the convex hull of the signed list columns covers the required target box. Projection onto every rational affinely independent sublist gives a finite separation argument. An exterior projection forces a descent to a face. If the nearest feasible point were different from the target, the separating row just obtained would produce a strictly better feasible point. This proves coverage and supplies rational coefficients by a bounded calculation.

## Preserving the mass and scaling the coefficients

The fractional support is rounded after appending one extra row recording unsigned mass. With only the signed moment rows, the total unsigned weight could increase under an elimination step. The additional row keeps it at most \(W+1\), and dropping the final fractional terms can only decrease it. Evaluate each logarithm in norm at \(m/H\) for \(H=L\log2\). This radius bounds every scaled coefficient because \(r!\le m^r\) for \(r<m\). The conversion back to unscaled entries costs at most \(16^m\exp(H/16)\) by retaining one term of an exponential series.

For \(t<8q\), demanding just one high coefficient in the logarithm is economical. The term \(2^t z^q\) squares to zero in the truncated ring. For \(t\ge8q\), this target would cost a term of order \(t\) in the binary exponent. The linear target \(a_0z\) produces exactly \(2^{t+1}\) at degree \(q\) of the exponential while requiring only order \(t/q+\log q\) bits for \(a_0\). All earlier exponential coefficients are smaller by at least the factor \(3/256\) in the sense that the ratio of each to its successor is bounded by that number. Together these choices give a bound with exponent linear in \(q+t/q\) for the fixed base curve.
