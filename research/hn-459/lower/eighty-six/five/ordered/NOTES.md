# Research record for the 468-pair estimate

## Where the saving comes from

The preceding [467-pair calculation](../singlehit/NOTES.md) used the event of exactly one active ray. There was substantial slack at high degrees in the use of an average over competing chains. For a fixed triangular base originating at a vertex, every competitor from another chain excludes an event at the same endpoint. The largest integral of a chain's exclusion is therefore available. A choice at one base cannot constrain the choice at another, since these are estimates on distinct terms of a sum of expectations.

At a vertex with many triangular rays, the largest loss admits a simple lower bound. Directions with unusually small loss must avoid both a short interval about zero and an interval near 160 degrees. Taking one rotated copy of these weak directions often gives a packing roughly twice as efficient as separation alone. It is necessary to avoid angles of 60, 120 and 180 degrees in the second exclusion because a competing ray must come from another chain. The implementation uses the entire run only when both run endpoints lie strictly between 120 and 180 degrees. The second program obtains its widths from spacings of consecutive unmarked intervals.

This argument helps with long chains and high degrees. The other recurring case involved several chains of length two at moderate degree. The earlier four-chain calculation allowed different subsets to optimize their relative rotations separately. Several apparent optimizers had repeated directions and large losses at only a few competitors. For a five-chain subset such a largest loss is much more useful than the mean. It was sufficient to compute a modest collection of new bounds, even though more types of five-chain subsets were explored.

## Subset coefficients

On a subset of $r$ chains we use the coefficient $(r-1)/(2(k-1))$ on the sum of maximum losses, where $k$ is the total number of chains at the vertex. Replacing $k$ by $r$ would overstate the subtraction. If the size changes from $r$ to $s$, the ratio of repetitions of a chain to repetitions of a pair is $(r-1)/(s-1)$. This proves compatibility of the estimates at all sizes. Within a five-subset the old quartet contribution is one third of the sum of the five quartet bounds.

Put $B_4$ for the sum over all quartets at the vertex, and $u_I$ for a separately available upper bound on a particular five-subset $I$. The numerator over denominator $\binom{k-2}2$ may be written

$$
 B_4+\frac1{k-4}\sum_I\min\!\left(0,3u_I-\sum_{J\subset I,\ |J|=4}q_J\right).
$$

Only the two special types appear in this correction. Here $q_J$ denotes the quartet bound. The first implementation uses a common integer factor to avoid divisibility assumptions. The check in [controls.py](controls.py) forms the individual five-subset bounds for all 252 possible types and weights them by their actual multiplicities. Both methods agree on every degree.

## Continuous angles and integer verification

A raw maximum over competitor losses is generally incompatible with equality of expectations under angular rounding. The old affine majorants are used for only the positive part of the directed score. For each candidate negative term both entire degrees adjacent to a knot are included in a minimum before taking the maximum over the competitors. This supplies a pointwise lower estimate for the unrounded loss at every possible rounded difference. The angular table explicitly permits repeated angles. A row with a negative upper bound is admissible, since the individual charge on a subset can be negative.

The mixed five-chain row uses the mean subtraction and its original continuous majorants, so it does not need the new lower estimates. The homogeneous five-chain row fixes an index of greatest incidence score after angular rounding. Tied values are ordered by angle. There is no need to reflect an ordered index list or to prove a minimal separation of chain directions.

Each charge profile has integer scale $10^8$. Majorant knots are bounded by $144\cdot10^8$ in absolute value and a single lower loss by $6\cdot10^8$. There are at most ten positive pair terms and thirty ray terms in a check. The largest multiplier of a positive sum is at most $5\cdot2\cdot28$ and every signed angular intermediate stays below $10^{15}$. Scaled interval products use the bounds from the [single-hit study](../singlehit/PROJECT.md) with the modified factor $1024\cdot32$. The total positive rectangle sum is at most $1024\cdot32\cdot14500000^2/35$. Path maxima are checked before reuse, and the reverse computation uses subpaths of the same nonnegative costs. The interpolation, normalization and multiplicity sums use arbitrary-precision integer or rational arithmetic. The degree recurrence has at most 186 rows and a price below 35000. Its sentinel of $-10^9$ cannot create a nonnegative value.

## Author review and limitations

The primary check used 68141740 final quartet pairs in addition to the six five-chain checks. The alternate sweep reproduced both one-hit path numerators, all 43200 directed minima at whole-degree knots, all 169 packing thresholds, the 41011 local degree patterns, all degree prices and the maximum of 228807 at order 87. The latter is an extremum over a relaxation of degree sequences and is not a lower bound of 87 vertices. The exact score margin is $500476483/2000000000000$.

The original one-hit mesh gave a bound just below $0.248$. The new mesh reduces it below $0.235$. A preliminary angular discretization of the preceding study used the wrong end of the preceding occupied bin. That issue was corrected before the earlier certificate was accepted. Both sweeps use the left edge of the predecessor bin and the right edge of the successor. A putative argument extrapolating these calculations to 468 or more pairs without a new estimate would fail the final mean comparison. No such extrapolation is used.

The exploratory calculations leading to the selected angular types used coordinate optimization and floating-point scores to prioritize cases. Every claimed bound is checked against all positions by the stated integer inequalities. No conclusion depends on those searches or on enumerating an example graph.
