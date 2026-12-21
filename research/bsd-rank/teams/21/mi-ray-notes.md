# Research notes on the full-image comparison

20 December 2026. These notes accompany mi-ray-exit.tex. The review and source pins are in mi-ray-audit.md. Numerical diagnostics are in mi-ray-checks.md.

## What changed the answer

In the earlier review of MI 14–22 I stopped at the implication from the absence of the negative-order record to the residual input. The critical-line theorem on its own leaves a real logical possibility. A denominator zero of order two and a numerator zero of order one would obey that location theorem perfectly. A count of distinct zeros would also miss this defect.

There are two separate uses of numerical analysis in the combined drafts. The rational disk test detects a negative signed sum of orders. The Frobenius interval inequality supplies positivity of an entirely different expression. The sign proof identifies that expression with a positive multiple of the signed order at a *single* height. That last input was absent from the scope of the previous review. The current AH1 contains it as well as the finite interval comparison from which it follows.

The quickest inference uses only the first numerical assertion of AH1 Theorem 1.1. The order test in MI includes every numerical test of AH §4 with two additional restrictions on the signed pair and the twist. Forget those restrictions. The exact same record is rejected by AH1. This is also the argument of the separate ray-completion lemma. No theorem about arbitrary analytic representations needs to be moved into first-order arithmetic here.

I looked for a narrower independent calculation because an apparent mismatch of twist lists or a change of Euler support could make such an implication false for slightly different record designs. The calculation below has two savings. It uses a single class function, and all nonzero integer heights in any given cell of the comparison are fixed in advance.

## The signed test and the character orbit

For a residual matrix let \(s\) mean the signed residue in \(0,1,-1\). The three possible answers for the degree-two trace are

\[
 2s(e)\quad(g=eI),\qquad s(\operatorname{tr}g)\quad
 (\det g=1,\ g\ \text{nonscalar}),\qquad
 \eta s(\operatorname{tr}g)\quad(\det g=-1),\qquad\eta^2=-2 .
\]

The second case is almost the familiar trace formula for all determinant-one elements. On the scalars the correction is \(3s(e)\), since \(s(2e)=-s(e)\). This is just the scalar-line indicator in MI's prime test. In the third case reduction sends \(\eta\) to one. The order-eight torus generator \(z\) has trace \(-1\) in the residue field and lift trace \(-\eta\). With \(w+w^3=\eta\), summing the two wrong odd powers \(w,w^3\) gives the opposite trace. The scalar and all determinant-one values agree. This explains why the numerical character tests cannot orient the lift. The extra identification in the MI failure predicate matters even though the stronger AH1 exclusion covers both orientations.

I first considered using a Hermitian average on the two-dimensional lift. AH1 already gives that proof. A direct way to check which sign and which normalization it uses is to compute the convolution of the signed trace itself. For the det \(+1\) half, the partial sum at the identity is \(2\cdot4+16=24\). For the det \(-1\) half it is \(12\cdot2=24\). At \(J\) both sums are \(-12\). At \(z\) both are \(-12\eta\). Two trace-zero classes vanish since they are conjugate to their negatives. The first-column loop in the TeX proves the table by fixed arithmetic. Thus each partial sum is twelve times the trace, and on both halves it is 24 times the trace. If the coefficient at the earlier point were used without conjugation, the test already fails at the identity because the signed squares add to zero. This is also why MI can remove prime squares without a pole at one.

Pulling back along a surjection contributes the fiber size to the convolution. The two twist values reduce to \(\omega(cg)\overline{\omega(g)}=\omega(c)\) even if the extension is not a product. The vanishing mean after a twist needs some argument. A commutator over \(-I\) acts by \(-1\) on the trace and by \(1\) on every scalar character of the whole group. Translation by that single element gives the mean zero identity. The direct product becomes relevant later when the sum of the squares is multiplied by the square of a separate character in the prime test.

## How to restrict the numerical comparisons

In the sign proof the continuous input for a phase has size at most four. A box starting at \(s\) needs expected effective height \(\beta e^{s/2}u_g(s)\) per uniform mesh point after accounting for the four bit patterns. The old proof obtained a real height and used homogeneity and a joint approximation to turn the inequality into one on integers. I wanted a binary choice with an arithmetic height and the same mean.

A tempting choice of height \(2^{\lceil s\rceil}\) grows too quickly. Its square times \(e^{-s}\) would give an exponentially growing error rather than the linear bound in the sign proof. The hyperbolic weight fixes the right scale. In cell \(j\) use \(H_j=3(1+\lceil\sum_{\nu=0}^j(j/16)^\nu/\nu!\rceil)\). The only approximate exponential here is a rational polynomial. The discarded terms are at most \(\sum_{\nu>j}(3/16)^\nu<1\). Thus \(3e^{j/16}\le H_j\le9e^{j/16}\). For the whole cell the maximum desired height \(2e^{s/2}\) is below \(H_j\), while \(H_j^2e^{-s}\le81\).

Give an allowed cell its fixed height with conditional weight \(4\beta e^{s/2}u_g(s)/H_j\). The additional randomness is just a finite product of two-point weights. It is safe to enumerate all choices including those of zero weight, because every assignment of heights entering the average obeys the box guard. No \(\Sigma^0_1\) decision of whether a real sampling weight vanishes is necessary. At a fixed label the bit pattern prevents neighboring cells being selected. This introduces a local covariance in the unrestricted product. Its area in the two real variables is at most \(6\beta(T+\beta)\). The prime term has no covariance because \(\log2>3\beta\), so the underlying bits and choices are disjoint. The error budget is

\[
 d\cdot 6\beta(T+\beta)\cdot2\cdot162+81 C d\,\lceil T/\beta\rceil
 \le 1024(1+C)d(1+T).
\]

The resulting bound is independent of the Lipschitz constant and hence of the height of the proposed zero. The sampling modulus at a given height may depend on that height.

I also checked if this restriction requires new analytic continuation. Only the estimate on \(V(T)\) has changed. The functions being transformed and the proof of the identity on \(\Re z>1/2\) are unchanged. The same continuation therefore works, with a modified linear majorant \(B(1+T)\). The transform near zero has residue \(\tfrac12 K(i\gamma)\Re\sum a(c)r_c\). Because \(U=B(1/z+1/z^2)-L_0/z^2\), the sign changes once at removal of \(z^3U\). Because \(D_\Phi\) is a negative logarithmic derivative the sign changes once more. Using \(a=d\Phi/2\) gives

\[
 (z^3U)(0)=\tfrac d4 K(i\gamma)(n_6-n_4).
\]

The factor of four includes both the real-part average and the dimension. For \(\gamma=0\) the kernel remains strictly positive and the constant contribution has no residue since the alternating series excludes a rational zeta zero at \(1/2\). No comparison of signs at opposite heights is required.

## A single source for the field and the input precision

The AH field may be supplied using any valid normal polynomial and ordered root list. Projecting the record keeps that list with the indicated multiplication by composition. Recomputing a different primitive element would introduce a needless burden to transport rational exponents, local first-prime choices and the entire enclosure. Likewise there is no reason for a signed test on a companion equation to be a test on the original equation. Apply the numerical theorem at the companion.

There are two distinct precisions after projection. The successful disk uses its own \(J,L,U,W,V\). The ensuing box separation, if any, can have an arbitrarily small margin. Forcing the interval comparison precision to equal a disk precision has no justification. Once a violating box is in hand, one can however use a single index for approximation of both the reciprocal endpoints and the final interval comparison.

The order problem for the reciprocal mesh looked at first like it needed a separation estimate depending on all start differences. Using truncated exponentials in the original coordinate removes that dependence completely. Each \(u_n(t)\) is strictly increasing on \([0,\infty)\) for \(n\ge1\), even when nearby endpoints are much closer than the absolute truncation error. For \(n\ge6(L+1)\) the reciprocal error is at most \(2^{-n}\). Shifted overlaps are positive parts of differences of extrema, and the self term has the given square-root modulus. With the multiplier \(A\) of b21ray:precision and gap \(p/q\), the single index in b21ray:digit makes the full perturbation and the terminal evaluation error each below \(1/(16q)\). A failed box would therefore yield a strictly failed rational comparison with its same labels, midpoint integers and predetermined heights. Internal evaluation precisions may be higher.

## What remains separate

The optional corollary b21ray:prime keeps the field belonging to the same prime-only violation. The contour argument used for the upper estimate in MI §20 needs absence of a pole for this one twist. The square-removal class sum needs disjointness at its prime, which follows from the prescribed good prime guard. With those inputs the stated bound is already uniform in the entire grid. This is separate from the implication to growth, which only needs the numerical exclusion at the selected equation and the conditional MI theorems.

This analysis concerns the exit from the interval comparison. Its direct numerical input is the restricted family \(Q\). For the current AH1 this is supplied by its numerical rational interval theorem. If the joint price and height comparison giving that theorem were removed, neither critical-line information nor the finite group calculations would replace it. No assertion about the point-rank implication or matched leading certificates follows from this exit alone.
