# The two rank comparisons

The [paper](../../../releases/bsd-rank-v1.0.0/rank-comparison.pdf) gives sufficient conditions in Theorem 1.2. Here is how to check the numerical argument without reading all the supporting construction first. These notes apply to the first assembled version (`rank-comparison`, v1). The label table (`inventory/rank-comparison-locations.tsv`) gives the numbers and pages. The record of external references (`rank-comparison-links.tsv`) specifies the editions of each numbered source cited by its mathematical label.

## The leading witness

The bound at precision four produces a witness somewhere below $J$. The actual least index can change when the precision is increased. Use least number on the statement that a witness exists at the proposed index. The witness of this minimum furnishes the absolute lower bound for the first coefficient. The arguments seeking to avoid this use the more precise rule that a smaller successful index is selected only on a witnessed decrease. Keep the original independent tuple for this descent. In the matching problem success at an earlier index changes the dimension and the tuple being requested.

## From points to an analytic zero

The uniform assertion in the modularity paper gives a bound for the sum of absolute values times the powers of eight. A termwise bound at the same radius alone does not give that sum. Section 3 uses this distinction under translation and division by the first determined power of $z$. The sign of the logarithmic derivative comes from $-F'/F$ on the absolutely convergent half plane. Multiplication by the tent transform and then by $F$ avoids any assumption about intervening zeros. One maximizer on a finite mesh of lags gives a bound over the support. The choice of the exceptional primes must precede that support. The triangle inequality covers their deletion at the stated cost. Scalar and elliptic sums have different weights throughout.

Section 4 first chooses an ordinary interval layout which is sufficiently good in expectation on the signed test. It then chooses one of two neighboring ranges of the level parameter. This happens before looking at the mixed degree measurements. The Gram matrix from the point construction is close to the identity. It suffices that the second matrix have bounded entries and small trace on the very same choice. The proof of Proposition 5.1 charges the mixed, price and approximation errors to a single strict gap. No matrix completion across choices at different levels is used.

The application in PA still requires the estimates on the ordinary quotient and the mixed section for the same layout. In particular a new cut for each of the signs, with no common ordinary cost, would not justify the average. The direct construction proposes one rational width by adjoining an actual full box for the discrepancy in rank. The section determinant, point contact, transport to the final caps, slope tests and subtraction of the local losses must refer to this enlarged system. Subsequent variants changing the vertical coefficient have their own hypotheses.

## From a coefficient to points

A finite menu of rational candidates suffices. Once it is available, find the first rejected relation in each bad tuple. The search bound may vary with the tuple. Use the maximum before selecting return widths or increasing the precision of any test. Scaling by $k$ gives $9Y<\|kv\|^2\le16Y$ and does not depend on the widths chosen afterwards. The large positive form on these rows comes from squared signed displacements. It is unrelated to the almost orthogonal height coordinates in the preceding direction.

After numerical selection the lower bound for the product is strictly stronger than the desired bound by a factor greater than $(65/64)^a$. Even at $a=1$ this pays for $1/128$ on the measured objective and $1/256$ on the possible positive degree, in units of the product bound. The two exceptional pieces can absorb a total rank fraction of $1/40$. Charging all this loss to the more expensive piece leaves at least $1/8$ of the gain. A limit of $1/32$ would fail even to leave a positive coefficient. This calculation permits generic defects under the two maps, as long as their sum fits the stated allowance and the saturated degree inequalities themselves hold.

For the application one needs a common support, rationality after the second return and a product with the measured transforms. The numerical argument does not supply these facts. At zero the empty tuple suffices and no return argument should be inserted.

## Verification

The checks (`working/compare-check.py`) exercise the slack inequalities, relation scaling and the coefficient of the expensive piece using integer and rational calculations. See the recorded output (`rank-comparison-checks.txt`). They do not create geometric data. The final claim of the paper is an implication. The proposed construction of its hypotheses in the companion papers (`GENERAL.md`) must be verified separately.
