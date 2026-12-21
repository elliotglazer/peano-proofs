# Working notes on the mean comparison

## The quantity to separate

Take one accepted tuple of size \(j+1\) and one nonvanishing witness at index \(j\). Use \(r=j+1\) when the cost construction is for that tuple. A construction that first supplies a larger rank \(r\) works too. This distinction matters because the comparison in the source is stated with the full algebraic rank. The argument here never turns a tuple into an assertion that its span is the whole Mordell–Weil group.

Both columns and rows use the **same** \(W_i\). The upper bound summed with \(h_i=(i+2)/N\) carries the factor \(1+5/N\). The lower estimate is weakened by \(2r^2/\lambda\) on linearizing the exponential. Bounding \(A_\lambda\) geometrically adds \(4r/\lambda\). Thus \(\lambda=1024(r+1)^2\) gives a loss smaller than \(1/512\), apart from the terms involving the length and the numerical slack. In the rational version the lack of any a priori height bound for an individual gain disappears. The coordinatewise upper endpoints give the largest possible sum of the gains. This is the relevant elimination of existential rational variables, even when some gains are negative.

The analytic index \(m\) only needs to be at most \(j\). The counterexample supplies a witness at \(j\), so one can minimize a \(\Sigma_1\) formula to get \(m\). This does not produce the uniform upper bound on the linear prime kernel at that index. That is an analytic input.

## Making the parameters exact

My first choice \(L=M^{200}\) with \(M\) dyadic gave easy values of \(R\) and \(N\), but rounding \(e^{-M^{10}}\) down to a power of two has only a factor of two of latitude. An interval that straddles an exact binary breakpoint would require an extra separation argument. A direct accuracy claim on the exponential did not justify this choice.

The repair is to fix \(\eta=2^{-M^{10}}\) first. If \(R=Mq\) and \(q^{10}\) is slightly below \(\log 2\), then

\[
 \eta e^{R^{10}}=\exp[-M^{10}(\log2-q^{10})]\in[e^{-1/4},1].
\]

The choice \(q>0.9\) keeps \(N=M^3\) in the correct dyadic range. With \(L=R^{200}\), \(\delta=L/\lceil10L\rceil\) makes all elementary cell endpoints rational. The true displacement by \(-2\log P\) still occurs in the cost calculation.

I kept the scale \(H\) for the cuts and the error control separate from the number of rounds. Choosing a very fine list only **after** fixing \(P\) is essential. The sum of absolute weights can grow with \(P\) before the analytic cancellation. The bound on \(H\) is deliberately excessive and primitive recursive.

## Why elementary clipping errors fail

Multiplying a pointwise Gaussian tail by the sum of the absolute prime weights loses exponentially in the length. Even on the main interval the trivial Chebyshev estimate for that sum grows like \(e^{L/2}\). Across the two intervals the factor \(P^{-1}\) cancels the main \(P\), leaving the same problem. Here \(R^2=L^{1/100}\). The pointwise estimate would give a term growing like \(e^{L/2-L^{1/100}/8}\) up to powers of \(L\). I kept the two full clipped Gaussian mixtures in the analytic input. Taking \(\eta\) small does not justify dropping the second mixture before the global estimate.

A different situation occurs for a pair sharing a cut. Then \(p^k\) must lie between \(P^2/2\) and \(2P^2\), the weight sum is at most \(17P\) even after rounding, and the overlap has only one factor \(P^{-1}/L\). Thus the shared-cut terms can be bounded absolutely. The analogous bad region for the product of scalar integrals consists of four ordered cell rectangles for each cut, with total area \(4L\delta\). The elementary coefficient budget is

\[
 384\cdot17+128\cdot4\cdot4/10 < 2^{14}.
\]

## Odd products and a finite quadrature

At trace zero the two observations at distance one can be identical. For instance \(U_0=U_1\) normal, followed by \(-U_0,-U_1\), has the required marginals and recurrence. It gives expectation two at lag one before shifting the origin. The error persists even with perfect marginals.

Shifting the origin by one step sends the pair \((A,F)\) to \((F,-A)\). For different clipping functions the products need not cancel. With \(A=1,\ F=3\), first clip at one and second at two. The products add to \(2-1=1\). After the cut average the same function occurs twice, and the two odd products are exact negatives. The cut tables must use the same underlying observations before this averaging. Choosing independent observations separately after each assignment of cuts would invalidate it.

The cyclic grid of midpoint cuts has a useful exact property. For every position, including a cut endpoint with the half-open convention, the possible bin indices form a permutation. Normalizing by \(Q_0=\sum q_b\) makes the average multiplier of the angular vector exactly two. The weights of both probability mixtures are \(q_b/Q_0\), and the two lists of radii are \(Rr_b\) and \(Rr_b/\eta\). The second coordinate of the actual profile uses \([\eta v]_{Rr_b}\). This keeps it bounded uniformly in \(\eta\).

## Replacing density by a finite direction calculation

For \(a_p\ne0\) define \(z=(a_p+i\sqrt{4p-a_p^2})/(2\sqrt p)\) and \(t_h=2p^{h/2}\Re z^h\). The trace recurrence gives \(t_h\not\equiv0\bmod p\) because \(p\ge5\) and \(0<|a_p|<p\). It follows that

\[
 |\Im z^h|^2=\frac{4p^h-t_h^2}{4p^h}\ge\frac{1}{4p^h}.
\]

A short near-return by pigeonhole is therefore separated from zero by a primitive recursive quantity. Multiples of the return give a finite directional net. The projection test is on finitely many one-dimensional characteristic functions. It does not assume a two-dimensional Gaussian law.

I used the finite cyclic Fejér interpolant instead of a Fourier inversion theorem. With \(Y=H^8\), extend each bounded clip mixture to the \(4Y\)-period by a taper. A first moment bound \(H\) costs \(O(H^{-5})\) on the pair products. The interpolation grid of length \(H^{48}\) gives uniform error at most \(6H^{-8}\). There are fewer than \(4H^{96}\) frequency pairs, each with coefficient at most \(H^2\). This is why individual characteristic tolerances \(H^{-120}\) suffice. The same tolerance cannot be reused for the original hinge tests at every frequency without accounting for the interpolation coefficients.

For approximate observations I repaired the recurrence by defining \(F=(B_1-c_1B_0)/s_1\). Direct iteration with the triangle inequality could give exponential growth of rounding error. Instead the impulse response at distance \(h\) is \(s_h/s_1\), of modulus at most \(h\) by the geometric sum. Thus an \(L^1\) error of \(\xi\) per relation changes each coordinate by at most \(\nu^2\xi\) through \(\nu\). A polygonal interpolation of each characteristic function on the hinge mesh expresses it as a constant plus positive parts. The sum of the slope jumps in absolute value is at most \(24H^{448}\). These estimates explain the exponents in the first version of the observation test.

## Requiring fewer axes

The power count in the directional net is elementary but very large. I investigated moment interpolation using the first \(d+1\) powers, where \(d=2H^{300}\). The naive denominator estimate \(\prod_{h=1}^d(2p)^{-h}\) gives an exponent of order \(d^2\), which overwhelms the available Gaussian tail at \(T=H^{200}\). This failed attempt led to the sharper counting argument below.

Let \(b=2p\) and \(a_h\) be the least nonnegative integer such that \(|s_h|\ge b^{-a_h}\). Two indices with \(a_h>t\) must be separated by at least \(t\), since their difference has sine smaller than \(2b^{-t}\). The first such index exceeds \(t\). Hence

\[
 \sum_{h\le d}a_h\le d+\sum_{1\le t<d}d/t\le d(2+\lceil\log_2 d\rceil).
\]

This bounds the inverse product of the determinants in homogeneous interpolation by \(2^{H^{303}}\). Trim the table when \(|U_0|\) or \(|U_1|\) exceeds \(T\). Four hinge tests control the lost mass, including a possible very large negative outlier. Interpolation of normalized clipped monomials on the finer hinge mesh gives moment errors \(2^{-T^2/64}\). The loss in reconstructing arbitrary directions is now well below this budget. Taylor approximation of the characteristic function on the trimmed table and the Gaussian moment recurrence then suffice. The untrimmed table is restored for the angular product. The number of geometric powers is polynomial in \(H\), while the hinge mesh has exponentially many offsets. This option is attractive when uniform hinge inequalities are already proved.

## Rational origins and fewer assignments

Using the low bits of \(a+ib\bmod H\) fails for even differences of indices. For \(H=8\) the pair of cells \(0,2\) sees only 32 of 64 possible pairs of cuts. Taking the high digit of \(a+ib\bmod H^2\) fixes this because \(\gcd(i-i',H^2)\) divides \(H\) when \(H\) is a power of two and the cell count is below \(H\). The high digit of a uniform element of any such coset is uniform. Only pairwise independence is used.

Replacing the sum of all independent logarithm bits by rational origins requires care. A measurable velocity law can jump on every interval. There is no estimate of the form \(U(x+h)\approx U(x)\) for small \(h\). For \(t/H^3\) and \((t+q_p)/H^3\), change the second integration variable by \(\log p-q_p/H^3\). The velocities then coincide with the exact step-shifted law and only the profiles move. Each slot end contributes a strip of length at most \(H^{-3}\). In a list of \(H^4\) origins fewer than \(2q_p\) remain unmatched at the end for this prime. Their mass is at most \(2D/H\), small even after the absolute prime bound. No common pairing across different primes is needed.

## Slot clipping and the logical boundary

The second moment check is essential for the row error. A distribution obtained by moving probability \(\epsilon^3\) to \(\epsilon^{-2}\) can have vanishing first-moment discrepancy while gaining second moment of order \(\epsilon^{-1}\). Hinges alone do not bound a squared overflow. With \(\mathbb E Z^2\le2+R^{-4}\), comparison of the Huber function at \(a=3R/4\) bounds the unobserved overflow from above. The sign of the mean term is helpful. The hinge at \(-H^{200}\) gives the required upper bound on \(\mathbb E Z\), and the Gaussian sixth moment gives the reference tail. There is no need for a sixth moment of the observed table.

The numerical contradiction is valid for every finite parameter choice satisfying the displayed tests, with no standard-size restriction. The unresolved arrows are upstream. The cost proof must actually supply the observed tables at the requested precision with the same laws in the two comparisons, and the analytic proof must supply the uniform clipped and scalar estimates at the witnessed index. Existence of such data for every standard layout by a measure or an ultrafilter is insufficient to conclude the arithmetic statement.
