# Objections and changes in the integrated proof

[Scope](PROJECT.md) · [Evidence by version](../../../verification/r43/original-drafts.tsv) · [Public copies](../../../verification/r43/drafts.tsv) · [Application record](../../../verification/density.md) · [Earlier findings](../FINDINGS.md) · [Binary supplement](../finite-uniform/FINDINGS.md)

The identifiers below refer to the eight working versions in the evidence table and the last source. The [three reports](RESEARCH.md#mathematical-reports) are internal model reviews. Each covers particular arguments. Earlier assessments remain at their earlier texts. The release decisions below are the integrating author's.

## D43-F1. A reference to a special case at the same height

The earlier polynomial proof referred to the string, covariance, and counting arguments in other papers. Using a conclusion for four binary fillings to infer the required assertion for a chart of arbitrary finite height would be circular or too weak. The [comparison](notes/joins.md) and [review](reviews/joins.md) distinguish these uses. The response in §§4–13 is a bundle including all the older words. The proof uses restrictions to proper lists, equality of proper marginals and the compact family construction, before the increase in height. In §§32–35 the Gaussian calculation uses the arbitrary-height covariance assertion of §17 and the count calculation keeps the joint incidence law. Appendix C now identifies the binary surjection as an example. Lemma 42.1 is proved at its first use. Version 07 includes the schedule for the competitors after Lemma 4.3. The reviewer checked the changes at 08.

## D43-F2. Counting with two exterior conventions

The law in §84.4 weights each size list by the number of placements times the number of possible exteriors at the initial dimension. A bound for this experiment need not hold when size lists are induced by a uniform choice of the blocks alone. The calculation following Corollary 85.1 instead bounds the number of tuples of blocks and uses a lower bound on the mass of one exterior. Agreement includes every tuple meeting the complement, including mixed tuples. The [application review](reviews/applications.md) checks the estimates separately. The diagnostics deliberately include families that would pass with different exteriors for the two fillings. We retain both bounds with their respective conventions.

## D43-F3. Uniformity and possible coincidences

A count of unordered pairs with a diagonal gives $h(h+1)/2$ in place of $h^2$. The proof in §85.2 uses all ordered tuples. The dimension precedes the group, its rank and its coefficients. It cannot in general bound the *side* of the integer box independently of the displacements. In the moment example at modulus two a family consisting of one point need not admit three distinct points. The final statement allows coincident values and gives the distinct form for $q>H$, $d\ge1$. For the lower mean one needs a density gap between the threshold for the average and the threshold for each value. The [calculation](notes/recurrence.md) gives an example where the same threshold fails. The revised §85 uses $3\delta/4$ and $\delta/2$, and a line at $\delta/4$.

## D43-F4. The two-jump assertion is independent

The original finite recurrence proof contained an additional result about names for projections. Its removal would lose a theorem even though §85 implies the finite recurrence conclusions. Version 02 added Appendix I. An intersection of factors cannot be computed by formally multiplying the projections. Proposition I.4 proves commutation by testing the residual against the intrinsic dual. The estimate of the relative-square invariant kernel in I.13 requires $K(A,D,V)$, with the list and its constants fixed before the approximation error is sent to zero. I.14 concerns the cost for a supplied law. These limits on the scope are explicit in the [application review](reviews/applications.md). The earlier note on conditional expectation and its other consumers remains in the [precision record](../../../verification/precision.md).

## D43-F5. The proof measured by the bound

The 26-page argument measures a particular proof of the symmetric assertion. The faster deduction of existence from the qualitative theorem gives no control on that proof. Versions 03–05 added the ordered-square argument, suppressed its common elementary part in favor of the identical text in Appendix A, and corrected the references in the finite interpretation. The invocation with the range (T1) to (T6) in the input would have included nonexistent labels and omitted (T7). The new text cites the hypotheses and (T2), (T3), (T5), (T6), (T7). Two further references in H.11 still read (J) in version 06. They now point to the matrix in H.9. The [concordance](../../../verification/r43/crosswalk.tsv) gives all 33 proof locations used in the quantitative argument. Appendix H retains the older binary methods independently of the higher-degree conclusion.

## D43-F6. A false unrestricted rank principle

The [binary review](reviews/binary.md) gives an obstruction to a reading of version 06 in which the numerical test levels alone suffice. Let $R$ be the regressive number at the claimed parameters for the small initial input. The test that $z>1$ and that the same Ramsey property holds up to $z-1$ has a short bounded description. Its first witness is $R+1$. If a local rule were allowed to supply that large constant with no description cost, a bound on test levels would imply the existence of a smaller witness.

Version 07 restricts Lemma 88.1 to fixed descriptions of the indicated size and gives their encoding. Each prefix must agree with the specified fields and earlier operands in the one closed term. Execution requires the separate trace implications. The inventory after Proposition 89.1 bounds the number of sites and calls, including helpers, by sharing earlier routines and using loops for input data. Version 08 clarifies the distinction between fixed and input Boolean expressions. See [the size check](notes/cutoffs.md). The reviewer confirmed the repair for version 07 subject to precisely this reading. This remains an informal size argument for the displayed constructions. It does not certify an arbitrary program satisfying an oracle depth bound. The change does not increase the stated arity.

## D43-F7. Dimension of the sign quotient

At §33 the upper estimate on $\dim S_C$ in version 06 does not give a lower estimate on the dimension left after quotienting by $\Gamma_C$. For the zero quotient a positive-dimensional image would be impossible. The construction uses $l$ additional directions and can take several labels at one slot. It now specifies $\dim(S_C/\Gamma_C)=l$ before the support estimate. The probability of missing surjectivity is at most $q^{R-l}$ by taking the union over the nonzero dual tests. The [review of the change](reviews/joins.md) also checks the sign of the character multiplier and the parity conventions.

## D43-F8. Choice of a common physical setting

The argument in §90 must produce a single list and one exterior, with positive density on the logical words. It must also use the same mixed bits after a successful block when a second block is sought. The variance calculation is for each fixed word across disjoint lists. In the iteration, take the intersection of the two completion events before averaging the mixed bits. In the triple problem different words can give the same prescription. There is no division by their number of distinct images. A side of one would identify triples differing only in a pair coordinate. Corollary 90.2 uses a minimum side of two. See [the detailed check](notes/cutoffs.md) and [the review](reviews/applications.md).

## D43-F9. Last comparison and limits of the evidence

The last source adjusts the marker notation of Appendix I. The component has length $q_e=e+6$. Two consecutive ones identify a start, the next start at the specified distance identifies the component, and offset three reads the sign. The pairing is zero or $2^{-e-1}/q_e$. This matches the error budget for the fast name. The final comparison includes the references to H.9, the definition at $u=0$, the interpretation of the Boolean rules, the reserved lists and the conclusion of Theorem 86.1. No fresh adjudication of unrelated results is intended. The historical coverage exception HJ37-F13 persists. See [the research guide](RESEARCH.md) for its effect on reconstruction.
