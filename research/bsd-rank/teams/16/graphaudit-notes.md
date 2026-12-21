# One passing graph and the ordinary residue kernel

Research notes of 20 December 2026. The source and check records are in graphaudit-review.md.

## Correction of the earlier cubic toy

The dated replacement for the function formal_hit in cubic-checks.py is graphaudit-cubic-correction-2026-12-20.py. I preserved the original file to keep the earlier hashes verifiable. Its SHA-256 is checked in the replacement.

At a good prime \(t\) the untwisted local polynomial is \(1-b_t X+\kappa(t)X^2\). Substituting \(\xi(t)X\) makes the recurrence
\[
 a_n=\xi(t)b_ta_{n/t}-\kappa(t)\xi(t)^2 a_{n/t^2},\qquad t\mid n.
\]
The second factor of \(\xi(t)\) was missing in the original toy. With \(3\) as generator modulo seven, \(\xi(2)=\omega^2\), \(b_2=1\), \(\kappa(2)=-1\), the original result at four was \(-1\), and the correct value is \(2\omega\). Both reduce to two. The underlying congruence survived since every such twist reduces to one. In the replacement I also checked \(\xi(n)\) times the product of untwisted prime-power coefficients at every positive index through \(211\cdot 2^2\cdot11^2=102124\), assigning zero off the specified prime support. After the theta convolution, central difference and two quadratic selectors the corrected coefficient is \(-76672+7056\omega\), with residue two. Reversing the selectors returns the same coefficient. The previous exact arithmetic for this toy should be superseded. The displayed determinant in cubic-period.tex 302–304 already includes the square through \(\delta\).

## Which graph is allowed

The distinction is between a valid numerical evaluation and the separate statement that the graph being evaluated is the output of the prescribed construction. Suppose two abstract candidates have exact excesses \(-2,5\). A test giving a nonpositive bound on the first cannot eliminate the second. This is a counterexample to the proposed inference about arbitrary lists of real numbers. It is not an example of a number field violating the sign theorem.

For an actual selection the one maximizing rational score is computed before evaluating the expensive matrix. The score uses the prime sums and elementary endpoints at the field of that candidate. If a passing evaluation gives true excess at most zero, all scores are at most \(1/4\), so all true excesses are at most \(1/2\). With inequalities in this direction I can use expectations directly. I do not need a contrapositive search for signed disk data. The same rule works over different fields because the excesses have already been normalized separately. No comparison between matrices on those fields is required.

Recomputing a correct value on the selected mask with another valid rounding is harmless. Changing a tie is harmless if the mask still maximizes the verified answers in the table. Dropping a failed entry from the construction table invalidates the test. Existence and acceptance are separate statements. A universal implication on all valid evaluations gives no witness to the existence of one. GT 2.2 supplies evaluation totality, with the actual array changes of GT 3.1. GP 2.8 gives the upper bound for that array.

## A simpler, larger list of masks

I first tried using the continuous profile inequality of GT 2.4 directly. Its hypothesis quantifies over all resolutions. In this application the resolution was fixed before taking a putative pair of zeros. The same averaging calculation works at that resolution for every shorter integration length if the last incomplete cell is cut by the start test. Take all full-grid masks at that one resolution. Their count is at most \((1+2^{8m})^{dm}\), plus one common fallback. There is no polynomial bound in \(m\) here. The entry selected for evaluation still has the fixed GT 3.1 matrix size at its own field and resolution.

The six possibly cut subcells cost at most \(24\beta/2^{8m}\). The smooth portion costs at most \((m+4)(T+\beta)\beta/2^{8m}\) for \(|t|\le m\). The loss after multiplying out the prime term is at most \(144dm^4/2^{7m}\). The near-diagonal product term costs at most \(243d(T+\beta)\). For the piece fee count only \(\lceil 8T\rceil\) cells per label. This last count is important at very short times. Charging all \(m\) cells would introduce an unnecessary large multiple in the moment comparison. Independence is used across two disjoint pairs of bit indices, since the prime powers shift by more than \(3\beta\).

This avoids FR 4.1's family of analytic class series when passing from one graph to the compact bounds. The polynomial-sized mask family in FR works with those series. Neither proof removes the independent cyclic estimates used to produce primes in GD, the auxiliary split primes of GT, or the two linear equations for each signed pair. The larger version supplies an alternative if the class contour comparison is undesirable.

## Rounding the matching

Demanding a numerical sign for every difference of two real ordinates, especially with coincident zeros, was unnecessary. Use centers approximated to \(h/8\), join at \(3w/4\) and test a finite matching. A covering matching has true displacements smaller than \(w\). A deficient subset has a neighborhood whose complement stays at least \(w/2\) from the union of the chosen radius-\(h\) intervals. Each center keeps radius \(7h/8\) about its true ordinate. The Poisson kernel loses at most \(2Ux/(7h/8)=2/7\), leaving a strict peak. Equal ordinates are retained with multiplicities, and there is no need to extract the actual multiset of zeros into first-order arithmetic.

The compact implication only needs the analytic calculation at one specified row in a hypothetical violation, even for a list of nonstandard length. The finite profile calculation uses the individual logarithmic derivatives near a positive displacement. Correcting the meromorphic quotient by the matching product costs \(2R^{-28}/Z_*\) on the boundary. It gives the compact estimate for this height and tolerance alone. Letting \(Z_*\) change would generally change the graph.

## Preliminary selection in MR 12.1

The distinction between two maxima is important. The preliminary selection compares dimensionless squared moduli on rational grids. The later selection compares the excesses of masks. A single occurrence can be evaluated and tested only after its own conductor, sign, phase, word position, reflected arguments and tolerance are fixed. If the selected occurrence has true error below \(\delta_i/8\), the largest rational squared ratio is at most \(1/16\). Both the error of evaluation and the cost of interpolation at each other occurrence are at most \(\delta_j/8\). This works with different tolerances on repeated occurrences. Restoring the other occurrences precedes the orthogonality sum over all characters. I found no use of a root number computed by solving a purported modularity equation. The numerical calculation on ideal representatives in DZ1 and MI, followed by the primitive residue transform, computes it directly.

## Endpoint and quantifier order

The central prime and all correspondence matrices precede the integral candidate. It is essential to take that candidate before requesting any norm gap, because an observed coefficient can depend on the form. The candidate is a fixed linear image of the initial rows even on a failing input. Thus one can take all gaps and tail lengths, form the unique EC grid, add the local requests, and only then choose a scalar row or do the pooled selection. The projected first coefficients are forced by the algebraic gaps. MI 2.5 and the supplied finite Frobenius comparisons extend the exact residual coefficients to extra primes on the same vector. CP 1.1 alone, applied at one fixed precision, asserts no such extension.

In the full-image case the proof enters MI 32.9 after its appeal to MI 25.7, or the irreducible portion of MI 21.3 after the analogous appeal. The initial residual vector has already been obtained. For split three the exponent is one and the direct common-kernel argument in MR 9.1 uses the unramified line. This separation avoids adding the signed pole condition of MI 19.2 as a requirement at the endpoint. The five-switch and the exceptional equations belong to MI 42 and 45. The determinant of MI 1.1 is taken on the original equation. The argument proves no converse from that determinant to a pole assertion.

## End of MR §13

There are two useful paths after the output \(\mathcal R(E)\). For the determinant, take the exact word sum \(\sum_{p\in J_E}(T_p-a_p I)^2\) on the common rational cusp vector. The identity in MI 4.1 immediately squares its characteristic polynomial on parabolic periods. This implication has no need to analyze positivity in a chosen basis. For the coefficient and Taylor bounds one does need MI 24.6 or the corresponding restoration argument, since the determinant omits five even for good reduction there. The full deleted cusp expansion has an elementary divisor-sum bound by pairing the prime-power coefficients and an \(N\)-periodic translate under the inversion matrix. It is admissible for GT 6.1. GP 4.1 then uses the full agreement at the stated cutoff and the growth estimate at radius eight. The prefix and tail each lose less than \(2^{-16}\), so the strict margin \(2^{-14}\) leaves more than \(2^{-15}\). The index provided need not be the first nonvanishing one.
