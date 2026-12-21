# One direction before aligning a basis

The argument (`orbit.pdf`) started from the two moving searches in GP §6 (`estimates.pdf#page=20`). With r points in hand and first success a > r, it suffices to supply one more point. [XIV 201.6–201.8](../../../releases/bsd-rank-v1.0.0/vol14.pdf#page=98) already give a way to do that using a choice among a previously aligned family. [AX 4.2](../../../releases/bsd-rank-v1.0.0/axes.pdf) makes that selection numerical in the height census. The new change is at the start of the alignment.

## Four scalar components

Initially I kept the right average of XI 144.1. The projection formula there works in a free space before taking the quotient. Write the four coordinates of one mark as the linear map X. For any basis unit t take the map
\[
 Y_t(s)=\tfrac14\sum_q q\bar e_t X(\bar q s).
\]
It commutes with left multiplication, simply by permuting four terms, so it has the form sY_t(1). Summation against e_t reconstructs X. This argument works for an arbitrary map of real vector spaces and requires no right isometry. Losing orthogonality between the four summands costs a factor of four in the distance estimate. The lower bound on the original first coordinates pays for that loss.

The fastest calculation is to kill 4r mixed rows on 4a variables and use the largest of the four components. That construction can use 16a entries per row. The maximal determinant calculation needs only r+1 component labels, so at most 4a entries, within the earlier support bound. It makes one choice from the rational table. No unbounded optimization over histories enters this part of the proof.

## Why change the basis twice

Saturation in [CE 3.1](../../../releases/bsd-rank-v1.0.0/census.pdf#page=13) lets the ordinary comparison at a dependent point use integral coordinates and a single torsion exponent. Changing the height matrix numerically is a different operation. It keeps the tolerance on the normalized scores independent of an arbitrarily ill-conditioned tuple. This second basis change plays no part in the geometry of the marker.

## Separate upper estimates

The negative end of the pencil is paid on a small portion of the total rank. The positive end must detect the actual mixed square. For equal marker widths the two coefficients 7/8 and 21/4 follow by spending one eighth of the diagonal in advance. They allow an upper bound by four times the sum of the two diagonal scores on the negative end. The lower comparison at the positive end still has to retain the one relevant mixed test. The degree filtration must agree through the two measurements.

The remaining problem is to obtain these tests in the original construction at the same ordinary measurements. Sparsity of the chosen row does not prove that property.
