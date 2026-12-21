# From the interval comparison to the signed pole test

## Which arithmetic assertion to use

The full-image lift has an index-six numerator and an index-four denominator. The auxiliary twists in the bounded converse have their own cutoff \(Y=X(P,PD)\). Matching this cutoff to a differently sized disk test creates an unnecessary implication between two lists of twists. Instead I use the normal field in a single accepted ArtinBad record. The sign proof and rational winding check in 07/artin.tex already give, for any requested positive integer cost, a strict failed box on this field if the record succeeds. The double coset test, ramified coefficients, degree and sign of the record are unchanged. No conductor-level comparison is necessary here.

For the original list use \(M=K\) or \(K(\zeta_q)\). The two relevant fixed fields are still \(K^T,K^B\). Multiplying an induced character by a scalar twist multiplies every fixed-coset term by the same scalar. Thus the order of the signed pair is tested by the mean-zero sign calculation for the actual twisted two-dimensional representation. A true pole would give a common disk with \(k_T<k_B\). The opposite implication needs only the order sign at the finitely many common zeros on that disk. Joint listing may be done in the analytic theory. The conclusion used by the transfer is the one-number exclusion of records.

## One matrix at a prescribed precision

The interval comparison with real heights uses several limits in the original PA proof. Retaining that order without further checks would involve a variable sequence of existence assertions. Fixed rational boxes with integer heights suffice for the failure implication. This gives an elementary way to remove every limit at this step.

For a box certificate, let \(a>0\) be half the certified gap. Choose a single exponent \(r\) so that
\[
 2^r a>5+(2U^3+1+C_M)H^2.
\]
Here \(U\) is the outer support bound and \(H\) the sum of heights, computed on the box before any field extension. This is the only choice of accuracy. The lower polynomial \(P_{r+4L}(t)\) from the exponential series has tail at most \(2^{-r}\) on \(0\le t\le L\) since summing the tail with the argument doubled gives a geometric gain. Evaluating the same polynomial at both endpoints of every interval preserves ties. Rounding each endpoint independently could change disjointness. More importantly,
\[
 P_m(t+\beta)\le e^\beta P_m(t)
\]
by expansion in \(t\). Consequently there are no prime-power self contacts on a single piece, including the pieces at upper labels. Its equal-frequency interaction is also zero because a nonidentity element does not fix a label under left translation. Its energy can be bounded using only the size of the upper discriminant and the lower bound one on the frequency. This supplies \(J\) without an auxiliary precision search.

The coefficient \(C_M=8+\operatorname{bits}(|\operatorname{disc}M|)\) is fixed before inspecting the certificate. It covers the single-label archimedean piece and the downstairs normalized discriminant. Using the upper discriminant in this coefficient would invalidate the analytic sign argument because the extension depends on the box. The entire difference between upper and lower discriminant costs is paid by the terms at equal shifts whose inertia element restricts to the identity downstairs. At unequal shifts the sign of the Frobenius power can be read off directly. Equal components have the same residue embedding after inverse Frobenius to the shift power. Increasing a shift by \(j\) thus multiplies the label on the left by a member of the arithmetic Frobenius coset of power \(j\). The denominator is the size of inertia, even at the cyclotomic auxiliary prime.

The five contributions of size at most \(2^{-r}\), in units of \(sN^2\), are the separated archimedean interaction, the sum of discarded squares, the truncation of carries, the coordinate norm losses, and the discrepancy in the single graph inequality. Choose \(\ell,J,X,N\) in that order. Once the field has been chosen all graph sizes may depend on that field. In particular no bound on its discriminant or its degree independent of the certificate is required. Since \(w_i=Nn_i\), division by \(N^2\) makes the remaining quadratic form exact. No replacement of the polynomial coefficients under an upper-field limit is needed. The final reciprocal overlap uses positive parts of minima minus maxima. Its two endpoints change by at most \(2^{-r}\) each even at a prime-power equality.

## Arithmetic and alternatives

The dependence on \(r\) is in the *input* to the prescribed matrix. The check of its answer uses one rational enclosure at \(r+2\). The test \(\Xi-\Omega\le0\) from the scalar theorem is stronger than needed. A rational certificate for the individual rows of b24:ucheck also suffices, with the total weighted errors including final enclosure errors at most \(sN^2 2^{-r}/4\). This is useful if intermediate costs are supplied as rational approximations. The errors of separate rows must be added with their actual multiplicities.

A strict failed numerical test has primitive recursive verification. This observation by itself would say nothing about its provability. The construction and correctness of the explicit reduction are proved in the analytic theory first. A single first-order \(\Pi^0_2\) implication then transfers a failed box to a failed numerical graph. The inputs to the packet theorem are a separate use of the analytic theory. There one can conserve just the first-order universal comparison on certified graph inputs. The composition in arithmetic uses b07:h-general and these two first-order statements. The proof never needs a first-order definition of the simultaneous price table.

The deficit test of 07/bands.tex provides a further arithmetic consequence on this exact list. Its square correction vanishes, since the average of \(\operatorname{tr}V(g^2)\) on the original group is zero and the nontrivial twist field is a direct product. One can also check this by the nonexistence of an invariant bilinear form. Only the forward implication to certificates on a finite frequency grid is needed. The main argument avoids any conservation step for the reverse implication. The same numerical reduction works for a general finite normal field by adjoining \(i\) first, so the terminal argument also yields the full AH number sentence using the graph theorem for all those fields.
