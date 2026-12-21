# Finite arithmetic for the two rank comparisons

## Dependency order and the choice of the coefficient name

The point test and the first witnessed index are available before introducing any limiting coefficient. There are two finite facts that keep this order possible.

1. A bounded path with fixed signs detects every integral relation.
2. At precision four a linear combination of the coefficient tests has an Euler-product lower bound. The relevant growth estimate is an elementary polynomial inequality for truncated logarithms.

For the analytic meaning, begin separately with the partial absolute sums in ML Theorem 1.1. At any fixed radius keep the term of index \(k\). The same logarithm sum, cutoff and factorial occur in the two definitions. If the termwise inequality of RA failed by a positive rational margin \(\delta\), choose a later common precision on the finite prefix so that its total extra error is less than \(r^k\delta/2\). The contribution of the last term alone contradicts the partial sum bound. This uses ML before its corollary on nonvanishing. Conversely an upper bound on each term need not bound the sum at the same radius by the same constant. The abstract single-monomial perturbation in the point-rows paper illustrates the distinction.

The central translation uses the termwise bound at eight. With \(K=\ell+t+4\), the error from discarded terms is less than \(2^{-t-3}\), and the sum of the errors of retained terms is at most \(4^K2^{-b}\le 2^{-t-3}\). With arbitrary later finite cutoffs the same calculation supplies a Cauchy name at the center. The success condition \(|d_{j,t}|>2^{-t}\) leaves a strict positive margin. Failure at every \(t\) bounds the absolute value by \(2^{1-t}\) for every \(t\).

At any finite cutoff past \(U\), two tail arguments are useful. For rational calculations group terms by consecutive squares and bound \((2i+1)i^{-3}\le3i^{-2}\). This already suffices for the Cauchy modulus. A downstream substitution also uses the sharper \(2^{-b-2}\) bound for the discarded terms alone. It follows by telescoping \(2^k n^{-3/2}\) against \(2^{k+1}((n-1)^{-1/2}-n^{-1/2})\). Keeping this second bound avoids silently spending twice the allowance in a later comparison.

## Rational points and a degree calculation

The map from a point to its two-generator ideal modulo nonzero principal factors gives an elementary way to prove the chord rule over both needed fields. The vertical factor appears by multiplying opposite ideals. The inclusion of a three-point product in the line ideal is an equality after multiplying by the conjugate line and cancelling. The norm degrees of a nonconstant element are at least two. A generator of a finite point ideal would have to divide \(x-u\) with a scalar quotient, which contradicts the second generator. These finite arguments also handle a repeated intersection, a vertical tangent and the point at infinity.

There is a useful sign check for the Frobenius calculation. For \(\Pi-P\), the numerator of the squared slope is \(f(f^{(p-1)/2}+1)^2\). The plus sign gives poles at precisely the abscissas of rational affine points. Before the final subtraction the polynomial part begins with \(x^p+2x\), so one more pole is contributed by infinity. Rank-one recurrences in the two integer arguments of \([m]P-[n]\Pi\) now give the quadratic \(m^2-a_p mn+pn^2\). Evaluating at \((a_p,2)\) only uses a rectangle bounded by the elementary count \(|a_p|\le p\). The general theory of isogenies and existence of a prime of trace zero are unnecessary for this calculation.

The same symmetric polynomial on the two abscissas gives the height parallelogram over the rationals. Use the product of two primitive integral linear forms for the two output points. Its coefficients have no common prime divisor. The integer input triple is a multiple of this primitive triple, so an upper bound on the input triple suffices. Evaluating the upper bound again at the sum and difference, with the lower duplication bound, gives the reverse inequality up to a constant.

A possible shortcut for dependence would be to bound the search by an unspecified positive lower bound for the regulator. This would obscure primitive recursiveness. The shrinking argument works directly on a path. A state outside the height box has strictly larger height after the next base-four step and so cannot return. Sign choices are kept fixed and the state also records whether any digit has been nonzero. Deleting a loop therefore retains a genuine nonzero relation. The test for a prefix remains within the larger box because the additional digits can all be set to zero.

## The absolute threshold

The row at parameter \(m\) is the coefficient of \(X^m\) in
\[
 (1+X)^N f_4(4-3/(1+X)).
\]
Summing with binomial weights evaluates the polynomial at \(7/4\). The left row weights have signs, but the loss on discarding \(m>5N/16\) is at most \(1/800\) of each absolute weight. The bound on their full absolute sum is \(4\). The right row weights remain nonnegative and have sum less than \(4\). The strict margin needed is \(257/1000-4/800>1/4\).

For the Euler product it is essential to remove the square terms \(25\) and \(49\) in the majorant for the squarefree expansion. The generic majorant \(1.994\) suffices for absolute convergence. Its square alone gives a weaker reciprocal than needed for the displayed margin. Removing the two terms bounds that square by \(1.970^2\). A finite product with primes up to \(V=2^{256}\) cancels through \(V\) by the Euler recurrence. Bounding each absolute factor at exponent \(13/8\) gives \(81^2V^{-1/8}\) for the remaining contribution at \(7/4\). The coefficient comparison for the ninth power of \((1+X)/(1-X)\) controls the finite logarithm error. The finite root calculations allow zero divisors in a redundant pair presentation by factoring out the pairs annihilated by a positive multiplier. Assuming every presentation is already a field would fail, for example on adjoining a second copy of the same square root.

The first witnessed index may have a much larger witness precision than four. Searching only at four and then taking the least passing index there would give the wrong logical reduction. The correct least index uses existential witnesses of all precisions. An internal descending list proves leastness in the weak induction theory. Combining the universal exclusion with the existential matching assertion forces the successful pair to have this unique index.

## Bounds for the optional regulator implication

A rank bound from the exclusion and the finite coefficient test suffices to construct the ordinary Mordell–Weil lattice used here. Choose a maximal independent tuple. The quotient by torsion embeds in the rational coordinate space spanned by that tuple. The parallelogram identity and the height estimate imply finiteness in every bounded coordinate box, hence finitely many cosets modulo the integral coordinate lattice. Nonnegativity makes a putative real null vector orthogonal to everything. Rounding arbitrarily large multiples of that vector would give infinitely many lattice vectors of bounded height.

The converse from a regulator estimate uses the shortest-vector flag. An open box of side lengths \(\lambda_i/\sqrt r\) in adapted orthonormal coordinates has distinct images modulo the lattice. A nonzero difference with last coordinate \(j\) would violate the defining choice of \(\lambda_j\). Comparison of volumes gives the product inequality with factor \(r^r\). For rank zero the determinant is one and no box is needed. The hypothesis for the refined corollary includes the order, the specified normalization of the leading coefficient and finiteness of the Tate–Shafarevich group. A rank bound alone does not give those hypotheses.

The use of numerical witnessing is a transformation of a given finite proof. Induction in the sequent calculus has existential-block principal formulas. Above a cut with more general formula, propagate all marked copies together through contraction, and when both sides introduce a marked formula first remove marked side copies in the immediate premises. The cuts then introduced have smaller logical complexity. In a remaining induction inference one retains a successful side output if one appears, and otherwise feeds the new witness into the next step. This gives primitive recursion on the term value. It establishes a necessary consequence of a uniform proof in the weaker theory and supplies no such proof of matching.
