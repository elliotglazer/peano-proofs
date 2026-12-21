# Working notes on the ordinary sign comparison

## What I tried to falsify

The salient quantifiers in Er are a single geometric price, then one ordinary target, then some admissible local prices. The weighted sign needs repeated appearances of the same cost on many histories. An attempt to take an independent maximizing local price for each tensor makes the contracted and uncontracted arguments incomparable. Even two local solutions with violation vectors \((-1,1)\) and \((1,-1)\) can satisfy every nonnegative scalar test by choosing one of the two while neither meets both componentwise requirements.

The way out is to eliminate a tuple in a scalar inequality while the geometric table is fixed. For exponents \(r_i\) the product prices are \(H(B_i)/\lambda_i\) and \(P_{\lambda_i,w}(B_i)/\lambda_i\), so clearing \(a_i\) alone would introduce a spurious \(1/\lambda_i\). Use \(r_i/N\) approximating \(a_i\lambda_i\). At a place of the base field keep the lift maximizing the whole product. Different factors on that lift refer to the same arithmetic function. This is the use of the single-product result of the weighted audit.

## Fixed power with actual denominators

The apparent issue was the command to choose the coefficient extraction power sufficiently large in a calculation whose corrected tensor creates many new denominator places. Writing out the order resolves it. Fix a small removal gap \(\delta\), a bound for all single coefficient sums and a correction accuracy exponent \(R_c\). Let \(D_0\) force the finite places used in the calculation and take a prime list \(J\) disjoint from them with
\[
 |J|\delta/\lambda > R_c+\log D_0+1.
\]
For each \(p\in J\) put \(x_p=n\delta/(\lambda\log p)\). Take \(x_p-2\le k_p\le x_p\), \(k_p\) a nonnegative integer. Thus
\[
 \log M\ge n|J|\delta/\lambda-2\sum_{p\in J}\log p,
 \qquad M=\prod_{p\in J}p^{k_p}.
\]
The two-unit rounding surplus avoids testing whether a real number is integral. After this, the strictly positive margin needed for all archimedean rounding is a linear lower bound on \(n\). A single prime carrying the full denominator would usually defeat the \(\delta\) bound on the local scalar cost. This explains why taking the entire new denominator over one large prime is a poor shortcut.

A second subtlety is branch selection. An exact comparison of \(C_{vi}+w_{vi}\cdot(\alpha,\beta)/n-C\) against a moving threshold could ask for a table of order answers at each level of the proof. Mark a group at approximate value below \(-3\delta\) with accuracy \(\delta\). Then a marked sum has geometric gap at least \(2\delta\) before extraction errors. Every survivor loses at most \(4\delta\) times the state mass. Equal prefixes can be deduplicated. Distinct maximal prefixes form disjoint subtrees. The two folds in the reverse geometric comparison establish nonvanishing of the corrected tensor.

The total comparison error after dividing by \(n\) is bounded by
\[
 4\delta m_*+2\epsilon+5\epsilon(s_0+|J|).
\]
Choosing \(\epsilon\) before \(J\) would obscure this estimate. Both can be chosen before \(n\). With assignment projection first, the only residual coefficient is \(1/(n_0 n_1)\) and has the required positive sign. The undeformed comparison uses a direct nonzero coefficient, so its numerator can be cleared and simulated before the more involved archimedean use.

## Shared phases

I checked the averaging order on the two functions \(+\Re z\) and \(-\Re z\) on the unit circle. Their common mean has maximum zero. The mean of the two separate maxima is one. In the actual argument the rational correction \(\mathcal H\) averages at the shared phase before a uniform norm bound is taken. The real-linear inverse in the quadratic form has norm at most \(2/d\) once \(I-\Xi\Xi^*\ge dI\). The diagonal symbol rotations preserve this margin on the boundary, and the matrix transition decreases the certified lower bound by at most a factor \(4\|T^{-1}\|^2\). Hence an explicit bound for the coefficient sum of the entire noise quadratic can be prepared using only the original node list.

The actual alphabet is a product of lists with duplicate entries. Its first two positive and negative power moments are exactly \(1/\prod m_p\), a feature lost if one uses the set of distinct products. All nonconstant monomial moments in the quadratic either agree with the four-root model or differ by at most this amount. The uniform phase bound then passes through a single type projection. An extension of the embedding may permute the root tuples. The projected empirical law need not itself be permutation invariant, but its distance from the uniform law is unchanged by the permutation. The norm majorant in the type step needs the factor \(\lambda\) when transported to the price inequality.

## Parameters that can be postponed

- The auxiliary prime powers used to substitute an actual scalar for a temporary formal generator depend on the charge. They are local on both sides of the comparison. Requiring the new polynomial also to approximate its geometric price would feed its coefficient height back into the choice of that same charge.
- The noise calculation at positive charge has a very small auxiliary scale. At fixed \(b\), choose \(\tau\) below \(\lambda\log p/T\), then a further \(\sigma\) positive with \(\sigma/\tau\) small. The convexity bound loses at most \((1-\tau)\sigma U/(\tau-\sigma)\). Choose all precision errors small in units of \(\tau\). This replaces a putative limiting choice of a price at zero.
- In the gate secant calculation the displacement is of order at most \(b^{-2}\). Dividing an unspecified outer density error by that displacement could be invalid. The finite-density ordinate is used until after both secants have been evaluated. Only its quotient by \(b\) is compared to the limiting integral. All inner seed errors can be chosen at fixed \(b\).
- The factor \(b\) in the effect of a scalar on a top is easy to miss. The zeroth simulation controls \(\lambda_b\log|c|_v\) as an ordinary price, while the profile cost requires \(b\lambda_b|\log|c|_v|\) times the integrated weight. For fixed clearings the condition \(\lambda_b<b^{-2}\) eventually suffices. The additional finite inequality in b21si:order permits the actual full list to be used directly, with no implicit rate.
- Reporting uses the same place and price for each rescaled occurrence. The radius argument for geometric homogeneity needs only a finite common interval of small decrease. A fresh local price cannot be chosen at the far endpoint to justify an individual comparison at the near endpoint.

## Prices versus numerical traces

An initial approach was to treat the statement that a conditional bound holds for every admissible price as a closed scalar predicate. This would put an unjustified induction step into the arithmetic argument. Instead encode the ordinary price and its place choices by one closed diagram. On a fixed compact box the coefficient maximum of AH1 6.3 gives a finite modulus uniform in that price, including at ties. To verify a claim to a strictly positive slack, intersect the diagram with the closed violation at that slack. The proof that this diagram is empty gives an enumerable witness, a missing level of the compact tree. This is available for numerical induction on successful traces. A different option is to work with an arbitrary tuple and discard it after deriving a scalar inequality on the already fixed geometric table. No universal comparison on every possible price enters the final numerical predicate.

The split-prime argument has a separate phase calculation. The CRT multiplier error is bounded by \(P_0\exp(-z^3)\) where \(\log(P_0/\tau)\le A(1+z)^2\) at fixed discrete input. This is small even including the star circle and every prospective candidate. The prime estimate for these searches comes from Er's Dedekind zero exclusion, with no inference from the desired sign or elliptic growth. This is why the very large number of placements and repeated histories creates no analytic loop.
