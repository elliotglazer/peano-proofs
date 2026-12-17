# PW-N5. Integer tests in the homogeneous order-five component

17 December 2026 UTC. Research note on discarded filters, early detector calculations and the final sign test. The formulas for the discarded filters below are edited mathematical extracts from development, reconstructed from the design and the finite tests. The search script, outputs and partial TeX drafts are original files.

## N5a. Why the exceptional component matters

For a normalized finite quadratic on a finite abelian group with nondegenerate polar, squared mean modulus is the inverse group order. The real gap after the Walsh phase −1/2 permits the value −1/√5, for instance the phase of 2x²/5. A kernel may be positive semidefinite without being a covariance of signs. I sought a test seeing precisely this order-five component while charging little on the Walsh extremal part. On independent disjoint blocks of large independent random lengths, the two components give their respective uniform-label phase kernels. This was first a proposed test for the inverse problem with phase correlations. The inverse proof eventually used a different method. The inequality here became part of the proof at unequal densities.

## N5b. A Galois test

Write ζ=exp(2πi/5). On four sites, with one binary bit per singleton and unordered pair, consider the polynomial
\[
         P(X)=\prod_e(X_e-b_e)
\]
in the ten local phases. Use the bad tags −1 at singleton 0, 1 on its three incident pairs, ζ on the other singletons and ζ³ on the three remaining pairs. On the binary extremal labels it vanishes. In fact if label 0 is nonzero, its singleton phase is −1. Otherwise all its incident pair phases are 1. The same conclusion holds for the coefficientwise conjugate test under σζ=ζ².

The order-five true data are \(X_i=\zeta^{2v_i^2}, X_{ij}=\zeta^{4v_iv_j}\). On their σ-images, avoiding every bad tag requires no zero labels, by the incident pairs. The other three labels must each have square 1, since square 4 gives singleton ζ. Two of them must coincide, giving pair ζ³. Hence the conjugate test kills every original order-five label tuple by applying σ^{-1}. More explicitly, P evaluated on σ of the true data is zero, so σ^{-1}P evaluated on the true data is zero. But P on the true data at all ones has no zero factor, and every modulus except the first is ≥1 by fifth-root spacing. The first is \(|1+\zeta^2|=(\sqrt5-1)/2>1/2\). The finite test in [cut.py](../checks/cut.py) verifies the pattern by tenth-root exponents.

The coefficients of P are indexed by the 1024 words. Pair them with a real sign table s. The sum B is a cyclotomic integer. If nonzero it satisfies \(|B|^2|\sigma^{-1}B|^2\ge1\), since the product is its nonzero rational integer norm. This identity follows, for example, by multiplying the conjugates and reducing via \(1+\zeta+\zeta^2+\zeta^3+\zeta^4=0\), or by the integral matrix of multiplication on the four-dimensional integer power basis. The four roots are primitive and the polynomial is irreducible by the elementary prime-five test after shifting by 1. Both absolute values are ≤1024. Thus \(|B|^2\le1024^4|\sigma^{-1}B|^2\), including zero by conjugacy. In a sign Gram kernel the expectation of the squared modulus is the corresponding matrix test. In a rank-one phase mixture it is the expectation of |P(X)|² with the indicated phase convention. This forces the order-five mass to be at most \(4\cdot5^4\,1024^6\) times the mass outside Walsh and that order-five exception. This estimate was abandoned for weak constants.

A larger preliminary filter contemplated a six by six array of sites, with tags 1 on pairs in a common row, ζ² on pairs in a common column and ζ^{-2} on pairs with common sum modulo six. Distinct sites cannot share two of these relationships. By counting, one of the five label classes has at least eight sites, and every one of the three coincidences occurs among such a class. This rejects the conjugate assignment, independently of unspecified tags. It did not by itself establish the required Walsh rejection or an efficient lower comparison on true assignments. The four-site test replaces this partial design.

## N5c. Real integer tests

I then searched a much smaller list of two-site odd linear combinations with integer coefficients of absolute value at most two. The original [search](initial-search.py) and [output](initial-search.txt) are floating discovery tools. In the eight-bit-pattern order with singleton coordinates of weights one and two and crossing coordinate of weight four, a useful coefficient vector is
\[
     c=(-1,-1,-1,-1,0,1,1,1).
\]
On every sign realization \((c^\top s)^2\ge1\). Also \(\sum c_i=-1\), so subtracting a common mean contribution and normalizing by the marginal variance keeps the bound. This is why it can be used on the normalized covariance too. On the binary extremal component the expectation attains one. On the uniform order-five component it is \(27/5-2\sqrt5<1\). The [final proof](../cut.tex) uses the expected squared modulus of \((U-1)(1+X)(1+Y)-U\) on arbitrary nondegenerate quadratic data and separately treats the zero-mean event. Direct substitution handles all orders ≤6, and the remaining real means have modulus bound \(1/\sqrt7\). The exact test and the slope bound are identities or inequalities in the proof, independent of the search precision.

## N5d. Fixed crossing bits

A gap in the [first draft](../drafts/01-cut-prefix.tex) was that diagonal trace averaging over a whole block of crossing bits need not equal evaluation at one fixed common crossing bit if both adjacent blocks also change. The singleton restriction axiom then gives no erasure of those crossings. Moreover average-zero individual diagonal deviations alone are insufficient. Independent fair r_i give deviations r_i r_j of mean zero but a four-cycle product one. The necessary repair uses the entire normalized diagonal in the physical tensor formula. Its four-cycle test vanishes exactly, because traces average out all omitted factors. Applying Cauchy--Schwarz twice on disjoint fresh pools makes each unchanged pair deviation negligible against any product of other factors, since those factors never jointly use its two sites. This is first done before conditioning. Recovery of phases at every nonzero component supplies pointwise erasure there, so subtraction gives erasure on the complementary zero event. See [draft 02](../drafts/02-cut.tex) and [draft 03](../drafts/03-cut.tex) before the centered version. Independent block lengths are taken on successive scales for the zero part. The proof never squares a weak convergence assertion.

## N5e. Unequal-density marginal

For k independently chosen blocks, switch all 2^k choices of singleton values with crossings fixed to zero. Summing the signs gives an even integer S and \(S^2\ge2|S|\). The binary extremal component contributes exactly the probability that all block sums of labels are zero. This tends to \(2^{-dk}\). In the remaining components the normalized comparison cannot exceed one. Optimizing approximately over the dyadic number of signs gives the clean \(3u^2/7\) gain in non-extremal mass at d≥3, u the absolute sign mean. The same choice at d=2, u=1/8 fails this particular gain at 4 and 8 words. The cubic location theorem is a different argument.
