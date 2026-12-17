# PW-N6. From marginal imbalance to a common threshold

17 December 2026 UTC. Mathematical development record for the quadratic part. The preliminary .3319 calculation and the rejected loop prediction are edited accounts of the calculations leading to the [first partial section](../drafts/01-density-prefix.tex), followed by the [first complete proof](../drafts/02-density.tex) and [current article section](../density.tex). The alignment with the companion sign and cubic estimates is detailed in [the ledger](../LEDGER.md).

## N6a. The fallback estimate

Set a equal to 3319/10000, u=1−2a and v=4a(1−a). On a finite random sign table s of mean −u, let h=Ps be its full-rank Walsh projection and A=E h². Put B=v−A, r=B/v. On the set of positive signs the conditional second moment of h is at least its squared conditional first moment. Since E h³=0, this gives
\[
   \mathbb E h^2(s+u-h)\ \ge A(2u-(1+u)r).
\]
The conditional argument was suggested by the companion work on cubic moments. The initial fourth moment estimate 15A on signs was too weak for this choice of a. A refinement observes that on a common affine slice of frequencies, h_C is a modulation of a bounded sign average Y minus its mean c. Keeping the correction terms in the fourth-power expansion gives the exact identity in pw:fourth, hence \(E h^4\le6A+B\). The correction at c cannot simply be discarded. For Y taking 1 at seven of eight equally likely points and −1 at the remaining point, the cost of distinct pairs is 63/64 versus variance 7/16.

Without locating the Fourier support, Cauchy--Schwarz with the total residual gives
\[
     r\ \ge\frac{(1-r)[2u-(1+u)r]_+^2}
                    {6+r/(1-r)-v(1-r)}
\]
if A>0. A value \(r\le3/50\) is impossible, since the fraction is decreasing there and exceeds 63/1000 at 3/50 by rational substitution. The A=0 case gives r=1. After compression onto k independent long blocks, pg:blocks gives E h²/v≥p₋−o(1) as the scales and then k grow. Thus \(1-p_-\ge3/50\). Applying the centered sign inequality pw:cut gives gain at least 33/10000 over −1/2. The limiting count lower bound at the stated a is therefore
\[
 a^2+a(1-a)(-1/2+33/10000)=18164887/10^{12}>10^{-5}.
\]
The same common-law step as pw:threshold applies at that lower tolerance. This fallback is superseded by the location argument.

## N6b. Using the support of the second power

The useful observation is that h² lies entirely in the span of the sums of two full-rank masks, including the constant. These have positive subset signs of means 1, 1/2 or 1/4 on the finite vector space. It is important to keep the constant because E_x h² can vary between the tables. For example mix a constant sign and a negative full-rank character with equal chances. Then the centered residual is constant within each realization and the pairing with h² is −1/4. Discarding that term would change the answer.

Each nonzero component of the limiting covariance kernel yields, after independent long blocks, a normalized quadratic phase on independent uniform finite-group labels. Its Walsh spectral law has independent bits conditional on those labels. A nonreal polar gives a positive proportion of nondeterministic bits with probability tending to one. A real nonalternating polar gives many equal site labels whose pair coefficients must all be one within that class. Both are incompatible in the limit with masks described by four binary rows. The first uses the exponential count 16^k against a quadratic number of independent bits. The second uses two equal binary columns in any set of more than sixteen sites. If the polar is real and alternating, the group is elementary binary by nondegeneracy and the phase itself is real. Uniform labels span with high probability, giving the exact component mean on the compressed subset signs. This assigns the special sums only to parts of real mean at least 1/4, provisionally leaving the zero event untreated.

## N6c. The zero event and fixed marks

Under a change of an entire first loop block, the corresponding product of phase entries is multiplied by factors from its changed crossings to each of the fixed, later blocks. Each such factor amounts to a singleton phase change by a product of marked columns. These twists preserve the zero-mean event. To check this from the contrapositive, if the twisted array had a nonzero part with nondegenerate polar on the generated group H, each integer relation on the new labels forces a product of the corresponding original pair entries to be one on every unused unmarked position. It must then be one even on the fixed marks by exchangeability, applied simultaneously over the countable relation list. Thus each extra marked column is a character on H. Undoing the twist cannot destroy the nonzero mean. The zero test is paired only with fixed bounded data on the later sites. The crossing erasure from pw:cut is needed before the nonzero contributions are subtracted, exactly as in the two-site argument.

For scales taken in order from the first block onwards, the first loop Fourier bit becomes fair against every test of the remaining coefficients. After removing that site the exact tail law comes from consistency of the common-exterior kernel. This does not give simultaneous fairness of each loop given every other loop and all pairs. As a negative control, let the loops be independent fair and the pair (i,i+1) be the loop at i+1. At each suffix the first loop has the stated fairness, even though the preceding pair predicts each later loop perfectly.

## N6d. Rejected direct prediction and repair

The first idea was to predict loop i from later sites by finding a later representative of its polar row, taking the first solution y and predicting q(y). When the binary mask is a sum of two full-rank masks, it is a four-column quadratic and its radical is trivial in value. I initially expected at most four failures by counting span losses. This is false. Use columns e₃,e₄,e₂ followed by eight repetitions of e₁ in the four-dimensional binary space and use the sum of the two indicators that a two-coordinate part is nonzero. This is a sum of full-rank masks. On the final eight sites the polar is zero while every loop is one, so the prediction by the first solution zero fails eight times. The issue is that after a single drop of span the radical can acquire nonzero quadratic values on an arbitrarily long tail. See D4 in the [density tests](../checks/density.txt).

For each suffix keep just the first l predictions. They all work on the event of interest whenever deleting the first l sites preserves the polar rank of the current suffix. Then every row already has a later representative, and any choice differs from the correct one by a genuine radical vector of that suffix. For a common larger layout consider L such disjoint stretches, and use the expected polar rank capped at four on the remaining masks. Every loss relevant to a low-sum event costs at least one and the total available is at most four. The prefix predictions all succeed with probability tending to \(2^{-l}\) under the zero-mean law for each selected suffix. Thus its average low-sum mass is at most \(2^{-l}+4/L\) in the successive upper limit. All statements use that the Fourier coefficients restricted to a tail have the exact marginal from the shorter block test. Sizes can remain unrelated within this calculation.

## N6e. Binding to finite arrays

The mixtures over layouts need only give the two inequalities of pw:class. Taking a limit of the three numerical masses avoids any assertion that one coupling of all indicator tables exists. Common support weights then follow separately by compactness and a finite positive-part separation. The prescribed multiple M is built in by first pulling the entire kernel back along consecutive M-blocks. This preserves common marginal, consistency on arbitrary common exteriors and positive semidefiniteness. It need not preserve any particular probabilistic representation law, so its representation is obtained afresh.

The proof yields one rational law for all sufficiently large dimensions, both square models and all b≥81/250. Bernoulli thinning is at the level of actual words before sampling any chart. It scales the pair count by the square of the retained fraction and the density by the fraction. Using one shared Bernoulli variable for the entire family would give the wrong factor. All constants in the current count claim have strict slack, checked in D6. Unoptimized variants could weight the sums of sign means 1, 1/2, 1/4 separately rather than using 1/4 for all of them.
