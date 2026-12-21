# Weighted sign research notes

## How much simultaneity does the sign use?

I started from the two occurrences of an interior discrepancy in the sum over histories. Both are geometric. Different geometric assignments on the incoming and outgoing appearances would leave a new term at every level. Different positive assignments do not have that effect if the positive variables have already disappeared from each inequality. This suggested eliminating the positive variables earlier than in GP Section 2. The relevant distinction is between sharing prices for all comparisons in a manuscript and sharing them for one nonnegative linear combination of inequalities.

Er gives a single geometric price \(H_0\) and local witnesses for one tensor demand at a time. For example, two candidate violation vectors \((3,-4)\) and \((-9,2)\) each pass the test with normal \((1,1)\), yet neither makes both coordinates nonpositive. For the sign, a nonpositive weighted sum is enough once we identify the required combinations. The choice is quite sensitive to the sign of the coefficients. If a coefficient were negative, clearing it by a tensor power would fail. The four kinds of payment below have nonnegative coefficients.

| Comparison | Positive fee used against the ordinary product | What remains after the comparison |
| --- | --- | --- |
| Deleting an instruction | The old list only | The difference of geometric costs pays the added marker capacities |
| Raising a sweep | The final list only | The upper change of geometric cost |
| Reverse midpoint at a node and prefix | Mean over candidates of the raised \(X\) lists plus the fully raised common reserve | A bound on the sum of the two geometric endpoint increments |
| Substitution for one candidate and prefix | \(T^*\) together with the fully prefix-extended reserve | The candidate sign with signed geometric prediction errors |

In the third row the same local choice must handle all the candidates at that node. They share the reserve, including the previous priming matrix and the blank growth instructions. In the last row the local choice must handle all the terms of the two-factor calculation. Separate optimizations can give an invalid inequality. For a toy price space with loss pairs \((0,11)\) and \((9,0)\), both separate minima are zero while every combined loss is at least nine. The first and second rows can be divided into individual inequalities because their positive terms disappear immediately.

## Carrying the loss through the local calculations

For a fixed \(L\), let \(Z\) be the reserve base and \(Z'\) its extension by \(a_0\) prefix digits. The nominal capacity between them is \(K_L\). A local matching probe has length gain at least \(\Pi_v\), and its shortfall is at most the full shortfall \(K_L-W(Z')+W(Z)\). The probe is supplied by subtraction on the actual image in the common finite quotient. After decoupling,
\[
 W(Y)-W(T^0)-W(Z)\ \ge\ \Pi_v-K_L+W(Z')-W(Z).
\]
This proves a useful refinement of the cancellation in the raw notes. Set \(d(T)=C(T)-W(T)\), \(c_L=C(Y)-C(T^0)-C(Z)\). Then
\[
 d(T^0)+d(Z')\ge d(Y)+\Pi_v-c_L+C(Z')-C(Z)-K_L .
\]
I first tried using the product inequality on \(T^*\) alone and paying the reserve after this local calculation. That would require a lower bound on \(W(Z')\) at the very same prices. Keeping the extra loss on the left instead lets the independent product \(T^*\otimes Z'\) pay it directly. The whole point of the old reserve is that its markers are unshifted, integral and cheap at the candidate scale. There is no infinite change for that factor. Drop its other finite-place losses by integrality. The remaining net cost on the right, \(C(Z')-C(Z)-K_L\), telescopes using \(\delta_{L+a_0}-\delta_L\) with \(|\delta_L|\le n B_G\).

In the substituted factor the new pole places could overwhelm a small per-place loss. At one and the same local entry the recession comparison gives \(d(T^*)\ge-z_p\delta_P\). The coefficient of the substitution error is
\[
  1+\sum_{v\in\mathcal S}n_v+
    \sum_{v\in\mathcal S'}n_v z_p.
\]
The first term is the infinite comparison, the middle term compares \(T^*\) to \(T^0\) at the original places, and the last one is the contracted loss. The last sum is bounded by a constant times \((1+\log P)^2\) by summing over integers. This is small against \(K_G/P\) after fixing the packet.

## The ordinary comparison as a scalar inequality

Suppose an arbitrary tuple of prices has signed violation \(z\) on the corrected array in AH1 Section 6.4. The weighted sum of geometric minus local normalized prices on that array equals its archimedean term plus \(z/n_1\). The lower bounds from the target, deformation and auxiliary primes are all substituted into that same left side. Thus the extra term has positive sign. An empirical projection divides it by a further power \(n_0\). These powers have distinct purposes and can be chosen with just \(H_0\) fixed. Auxiliary degrees chosen from a price in the gate or penalty comparisons are eliminated by an individual inequality. Putting those degrees into a new ordinary demand after choosing a price would be circular.

For a block the ordinary coefficient for the comparison at grid point \(t\) is
\[
  \frac{\gamma_t t}{n_{0t} n_{1t}\sum_{|J|<n}b_J^{-1}},
  \qquad b_J=\prod_i s_i^{J_i}.
\]
The monomial copies for that comparison already occur in the single cascade. The factor \(t\) comes from reporting and the inverse sum of monomials from returning to one block. Perturb endpoints at the chosen finite level first. Use the actual shifted ratios in the coefficient until the very end. In particular the motion estimate compares shifted values of the same prices and does not need the product inequality to hold on individual shifted demands. The penalty term \((\sum_V n_v+1+\kappa/\epsilon)\ell_b\) is geometric. The scalar correction for a clearing element has opposite contributions from finite and infinite places after the right hand side is brought across, by the product formula. None of these adjustments reverses the ordinary residual.

For an original multiplier \(c_i\), the product exponents approximate \(N c_i\lambda_i\). The violation of the scaled factor is \(z_i/\lambda_i\). The denominator and the charge must both be accounted for. For example, take normalized violations \((-3,1)\), weights \((2,3)\) and charges \((1/101,13)\). Weighting the normalized pair alone gives \(-3\). Weighting the physical pair gives \(39-6/101>0\). The nearest nonnegative integer method works for real charges with a preassigned tolerance without any real equality decisions.

## Why prolongations enter twice

A price over a fixed number field does not by itself provide an interpolation grid of arbitrarily large distinct residues. At a residue field of size three, \(X^3-X\) has nonzero coefficients and vanishes at all three grid points. The polynomial argument at a fixed truncation needs a grid large enough for the sum of the degrees of the relevant bad sets. The remedy is to include the prolongation and its restricted prices as coordinates from the start. For a finite part, take the compositum and retain a lift maximizing the whole ordinary product at each original \(w\). Distinct factors cannot choose their own lifts. If their two possible lift-score pairs are \((10,0),(0,11)\), the largest achievable sum is eleven. Independent maximization would give twenty-one.

AH1 Section 6.3 invokes its own joint means to approximate \(H_0\) for the coefficient comparison. This would hide a reintroduction of the step under review. For each finite proposed comparison, clear all the ordinary coefficients together. Test their product at one small charge over one base place, taking all its prolongations. Their individual losses are nonnegative. An upper bound for the sum provides one good entry for every coefficient at once. This proves the Cauchy estimate for the geometric polynomial prices without relying on a preceding polynomial comparison. The later simulation of the polynomial contexts uses the same idea after applying the no-deformation cut estimate.

## Tree and arithmetic

The edge coefficient is \(2n\) because the selected-position sum is per remaining word. The small-place coefficient is \(\sigma\), the total weight of all places over the fixed small rational primes. In the lower estimate the third bracket is subtracted and equals \(T+E_Y-E_0\) in prefix mean. The predicted upper difference has residual \(E_--E_0\). Together these give \(E_-+\sigma E_Y-(1+\sigma)E_0\). The reverse midpoint replaces the negative term only after averaging over candidates. The resulting weights \(1,\sigma,1+\sigma\) sum to \(\Lambda=2(1+\sigma)\). Each interior geometric price cancels at precisely the same node. For an incoming integer numerator \(m_s\) at depth \(g\) against base \(L_0=\Lambda G^2\), the factor on a candidate sum at the common denominator \(L_0^G\) is \(m_s\Lambda L_0^{G-g-1}\).

The resulting inequalities on one table are closed. The proof for each index may invoke a single local tuple internally and immediately eliminate it. No sequence of those witnesses is needed to sum the inequalities. This observation also makes the final use of Er independent of any exact real comparison in trace validity. A rational \(F_s>2^{-s}\) certified within \(2^{-s}\) of \(\Xi-\Omega\) provides a positive gap. Fix that gap before choosing \(G\) and make each of the four final errors smaller than one eighth of the gap. The universal exclusion of this finite witness and the separate numerical evaluation totality are first-order statements covered by conservation.
