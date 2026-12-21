# Research notes on the initial prices of U

## Target and sign convention

The target is the strike in the original coefficient estimate in strict-path-proof (`teams/16/strict-path-proof.tex`), lines 1152–1304. The actual source consists of two copies of both horizontal offsets and includes the whole vertical lower endpoint. At a prescribed coefficient stage the envelope has to be close before choosing the receiving mesh, since the error contains the strike times a rank discrepancy. The elementary price from the least rank unit deteriorates under refinement. In the notation of the proof (`teams/11/price-extraction-proof.tex`), the lower tail of a cut and positive tail of its quotient are tested at the same positive number. Height on a neutral dual is negative degree.

## False starts

I first tried to generate the primal kernel of the point jets directly. In the ordinary pole space, the vertical line at a nontorsion point and the tangent there have extra zeros at two distinct points. Suitable powers give two multiplication images whose sum is the desired kernel when the residual spans are positive. The finite price of XVI 233.9 controls their coefficients. A transfer of those two high-cost generators to the slot would also have to preserve the measured angular restriction. The neutral wall actions alone do not provide this. Moreover a generator estimate for an unrestricted kernel gives no corresponding tail estimate on an arbitrary subcut.

Another tempting step is to bound every slope by the total cost divided by the smallest possible rank. That term grows with the numerical presentation. Likewise taking very small rank error in the lift of a signed graph does not bound the degree of the resulting kernel. An exceptional line can have vanishing normalized rank and a fixed positive price.

## Contact as a bound on the whole lower endpoint

Use the same rational point packet as in the calibrated slope estimate and its comparison at the origin. Write Y for the point, F for the origin and P for the preceding dual prefix. Generic rank gives (Y+P)∩F=P∩F. At the specified denominator places Y is inside F locally. For any rival Z enlarge to Z+P. Intersect the point with this enlargement. Its rank falls short by at most the distance from Y+P to Z. The local intersection of the enlargement with F contains both the part of this point surviving the contact and the reduction of P∩F.

The overlap between these two terms is bounded by the measured overlap of Y and P. The determinant loss on Y,P appears with the sign that cancels the submodular difference in the price of Y+P. A second use of the origin contact, on Y∩P, restores the missing prefix mass. This is the proof at **b11px:contact**. It is valid even when specialization greatly enlarges the intersection of the point and the prefix. The clean measured error is the point upper price less total duration times point rank, twice the two ancillary prices, the directed contact failure and the duration times the generic transverse error.

An initially valid but weaker calculation spent the contact failure twice. The improvement is to remove from the overlap bound the part of the reduction of Y∩P outside F. This part cannot lie in the overlap. It pays exactly for the second use. With coefficient one the contact loss caused by passing from raw rows to saturated rows is now covered by the same determinant bound as the height. The argument applies both to an actual integral projection and to the raw integer stack of mixedprice-flags (`teams/29/mixedprice-flags.tex`).

## Choice of the negative factor

A first alternative for the auxiliary shift used a long scalar tape and the elementary slope range of one radix. It still called for the bound on its initial kernel and the positive tail of a nearly invisible quotient. Instead take the annihilator of a full point preimage, with no cap. It has negative sign, and the previous calculation simultaneously controls the dual quotient. Dual matching only needs the pairing of the old neutral ambient, exact on each truncated interval. The full packet can be chosen from the first rational row and an enlarged positive span. Its ambient rank is the ratio of this span numerator to its own depth numerator. It is crucial that the primary tolerances can be made smaller after that ratio is fixed. The auxiliary error itself does not acquire that multiplier.

The new cost of the whole signed comparison is at most (192ρ+64)e+112e*, where ρ is this ambient rank, e is the worst normalized primary error and e* the full auxiliary error. The constants include both copies at both horizontal offsets. In particular the 64 copies of the positive boundary include the quotient of the auxiliary ambient by the auxiliary cut. Dropping that quotient because its effect on normalized rank looks small would leave the price calculation unjustified.

## Numerical image versus numerical kernel

An effective repair is possible when the incoming image I and the outgoing kernel K at a finite stage are close but unequal. Maximize degree up to explicit slack on [I,I+K]. For any competitor Z, intersection with K and then addition of I lands in this same interval. The put on I bounds the part removed, and the call on the quotient by K bounds the projected part. The error of the price at K uses only the directed discrepancy from I to K. The resulting representative A can have strictly better degree than either original cut. Its distance from K is controlled, so computations on bins can use A with the stated rank charge. There is no claim that the literal prelimit K had close degree.

The enumeration of A is bounded using the exterior height of the known I, in ordinary unscaled coordinates. This bound controls the size of the search. It does not enter the price multiplying the mesh error.

## Real point rows

The ordinary calculation (`teams/11/price-extraction-ordinary.tex`) uses rational Taylor rows after writing x=p/r² and y=s/r³. The coordinate t=r²x−p makes the coefficient of every pole monomial of weight w divisible by r to at least the power N−w after clearing a row factor. Thus the high pole coordinates witnessing contact at the origin are explicit at every denominator prime. At the top consecutive weights, after stripping these column factors, the Taylor minor is a unit. The Vandermonde factors cancel the factorials before reduction, which matters when a Taylor index is at least the residue characteristic.

Bare section heights use the full archimedean coefficient estimate. The extra cost of the derivative rows in this basis is at most a constant times δH. It can be paid by shrinking the depth numerator before choosing the multiple. No special small-vector basis is needed for this one comparison.

For the divided pencil choose a common square denominator. The duplication coordinates have weights one, two and three times the square of the multiplier. Their coefficient growth is exponential only in that square, so after division by the log scale the cost is small with the earlier contact multiple. In changed coordinates the graph is best represented by a stack of equations. A column-by-column adjugate bound would pay the target dimension again in every generator.

## Boundary of the construction

A polynomial presentation can give maximal ranks for a finite menu of short observations. If a full-width pencil component is monic, preserving its action exactly at shorter width generally conflicts with maximality on the quotient by its full image. The gap in **b11px:overlap** is positive at every strictly shorter positive width. Separate scalar Vandermonde evaluations preserve all pure pencil identities and have the exact point and mask rank formulas in **b11px:stream**. Near the final width the mixed construction also has an explicit price for restricting its graph as a relation.

All these tests concern the common original coefficient side. A prescribed mask on scalar positions does not supply a measured angular action with the true mixed signed degree. The single-column computation has no implication that arbitrary raw polynomial observations already have that structure. This is the remaining distinction between the direct finite realization and the application of the price bound on the PA system.
