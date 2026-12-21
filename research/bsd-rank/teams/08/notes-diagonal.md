# Arithmetic period comparisons for the two returns

These notes accompany diagonal.tex and record the mathematical choices, including unsuccessful reductions. The standing conventions and the earlier ordinary graph and congruence arguments are in restriction.tex. Here the coefficient scale is always the original period scale unless a distinct horizontal object has been introduced.

## Why a second comparison was needed

The counterexample b08:thickgap survives on a product with the identity graph. At the strike equal to the mean full cost, all constant coefficient cuts have nonpositive value. A half-band of lower frequency has positive value of order band mass times width times frequency variation. Making the inner coefficient index large with the band fixed does nothing to that term.

I considered replacing all active slots by slots of tiny thickness. This changes the scaling of the signed shifts in the first return and destroys the large comparison-prime overlap in the second if the primes are left unchanged. In particular the small parameter at the first prime of the comparison box is \(h_c\log p\), while the comparison at the later prime needs \((h_c/20000)\log q\ge 2\cdot 10^6 D_1 n\). The latter cannot be absorbed into a vanishing angular error.

There are three useful regimes. On numerical intervals retain the scalar pressure and bound its contribution. On the remote band the degree per rank itself tends to zero, and on the second-return comparison band the first-prime error has enough numerical room. For an auxiliary factor one can actually send the thickness to zero. A fourth approach emerged from the interval argument. On a fixed product the full horizontal call can be recovered from the scalar and product calls, even for a thick scalar law. It requires additional strikes.

## Projected columns with exponentially small norms

In a quotient \(S/T\), integral columns before projection have cost at least zero. After orthogonal projection the successive exponents can be negative. Mapping one copy from a negative shift by the original column is invalid when the lift itself has large norm.

Choose greedy vectors in the projected saturated lattice. Their log product is the difference of the two ordinary heights, and every subset minor has the required upper bound by taking all integral basis multiples of its columns. A nonzero defining row of T on a lift bounds the projected norm from below. With both endpoint presentations bounded by C all the exponents are in \([-C,C]\) up to a vanishing error.

Choose a fixed \(L=l\log q>2C+1\). Multiply a lift by \(Q=q^{ln}\) and round off its component in T using the small lattice vectors of T. This gives an integral column of rate at most \(L+\lambda_i\) and the same class as \(Qv_i\) modulo T. The matrix g now maps integrally to the target quotient shifted down by L. Its reduced image lies in the image of the scalar radix on that quotient, since the unscaled lifts are locally integral. This only uses local membership and does not require a global bounded shift for the unscaled matrix.

Simply dividing by Q would still lack an integral proof on every competitor. The scalar radix has full loss on a sufficiently long bar. The kernel sequence on a prefix and quotient and the opposite degree inequality then force equality on both pieces. In particular image restriction is exact. Hence the loss of g on any corresponding pair is at least the restricted scalar loss, and the same comparison on the quotient supplies the opposite bound through their total. The residual is at most the rounded width mesh times the relevant moment and rank. This proves b08:dcancel. No error proportional to L survives.

## Generic rewards and an auxiliary flag

A fresh prime for every small piece of every reward was unattractive because at fixed thickness even one very large prime can lose the scalar error allowance. I used an interpolation on the numerical lattice instead. For a competitor Y in the full slot put \(f(S)=r(Y\cap[S])\). With \(\alpha\) decreasing from one to zero, nearly maximize

\[
 f(S)-\alpha r(S)-\delta a(S).
\]

The objective is supermodular. The rank part has Lipschitz constant one. Thus dropping expensive rows of the annihilator, then expensive columns of the remaining space, never worsens the value if their cost rate exceeds \(2/\delta\). The second operation uses a basis with bounded dual rows. The result is the image of a bounded idempotent. Iterating over finite lists of tuples and watching the sum of the near maxima gives a transition on which each maximum changes little. Small failures of nesting can be repaired within the same arithmetic bounds by retaining a split part of the kernel of each new equation. This keeps the bound on the corrected presentations independent of the precision of the near maxima.

For two consecutive cuts T and S, all the initial sets of projected columns are used as tests. Near-optimality at T controls the prefix increments of f from above, and near-optimality at S controls the suffix increments from below. Integrating negative rates against the first bound and positive rates against the second gives the favorable quadratic term \(\delta\lambda_i^2\) in the lower bound for cost. In testing a reference F one adjoins \(F\cap S\) to T. Its height increment is at most \(a^{\rm o}(F\cap S)-a^{\rm o}(F\cap T)\). Use the actual ordinary intersections in every step. Their possibly large defects telescope, leaving just a recovering representative of F.

The final excess estimate is
\[
 \delta\sum c_i a(F_i)+r_0\sup_{\lambda}
             \{p(z+\lambda)-\delta\lambda^2\}.
\]
The scalar estimate bounds this by \(r_0 B(z)+\delta D+r_0\omega^2/(4\delta)\). The optimized dependence on heights is \(\omega\sqrt{r_0D}\). Terms with zero total reference price can use a limiting choice of \(\delta\).

## A flag of local modifications costs one error

Replacing each shift separately and summing its worst error would introduce an unwanted factor equal to the number of levels. Fix a long bar containing all the images. Sandwich the image of each p-power on its prefix between the shifted prefix at the two sharp short and long bounds. Both lists of shifts are monotone. Taking sums gives two bounding flags. The total loss of the upper or lower approximation is therefore a sum of the individual shift errors weighted by successive rank differences. Intersecting with any further competitor preserves the directed bounds. The result in moment units is at most \(r(\omega b_1+(\nu_+/\nu)h\log p)\).

The lattice between these flags gives one graph on which all the numerical modifications are exact. It is important to form the lattice by adding the shifted *saturated* prefix lattices and a full last power. The numerical graph of the residue stack has bounded archimedean norm up to the matrix dimension factor. Recovering endpoints of the interval still recover on the graph. The ordinary pressure therefore uses the interval law, and the tilted lower bound uses the numerical near-maximizer directly.

## Determinant defects and what fixed local observations see

The literal image of the matrix with columns \(e_i-2^n e_{i+1}\) has a determinant defect even for a perfectly recovering source. For any prescribed map on X, use K for its kernel and Z for its image. The two normalized isogeny losses differ by
\[
       L_a-L_{a^{\rm o}}=\tau(K)+\tau(Z)-\tau(X).
\]
The sign is not fixed for a general X. Treating every newly formed output by a fresh recovering name inside this identity would break its finite incidences.

Instead take the map of the saturated local source quotient to the saturated target lattice at the indices. A Smith entry of valuation rate \(\lambda\) contributes at most \(M\min(\lambda,b')\) per coordinate on any bar of duration at most \(\nu b'\). For small exponents this is the full long-bar calculation. For larger exponents the entire coordinate has that length bound. On a duration above \(\nu_+(b'+h\log p)\) the same capped number is a lower bound. Increasing the cap therefore computes the supremal local loss over finite bars. The ordinary determinant product formula and the relaxed slot loss both dominate it. Even if the entire normalized ordinary index is one, a single exponent \(n^2\) in rank scale n has capped contribution tending to zero at each fixed cap.

There is an exact graph giving this bounded part of the loss with the observed image positions preserved. Add \(Q_p\Lambda_v(Z)\) to the image and a complement to \(\Lambda_v(Z)\) inside the free target. Choose the rate of \(Q_p\) large enough that it vanishes on every specified bar. Use the residue lattice graph and restrict the first projection to Z. The image lattice is the sum of the original image and the added power. On the finite windows there is no change. Its total price is the capped sum, by the full degree calculation and restriction. This is useful even when the targets are subsequently intersected with new competitors. It does not give the original map on a different source.

For low incidences apply this argument to addition on \(A\oplus B\). The kernel has the price of \(A\cap B\) because the extra archimedean diagonal norm contributes only \(\log 2/(2n)\) per old rank. Disjoint reads can be charged jointly against a single full cokernel. In a sorting network each comparison costs twice its excess in symmetric distance, and later comparisons contract that distance. Therefore the capped bound can be paid either from the ordinary or the relaxed telescoping drops. This yields b08:droomu, which also allows a smaller payment than the universal count of incident lists times the largest activation.

For a neutral tree of operations, use the actual generic cost plus distance from the desired local target. At a meet or join subtract the cost of the other generic output, and at an image subtract the kernel cost. Thus the potentially positive determinant error of the operation is charged only once. The multiplier in the first W return is the existing source-to-target rank ratio \(m_0^2\). The component count of the direct splitting need not enter the price.


## Where the constants go

In the first reduction take the actual remote band of thickness \(h_*=T/\delta_*\). Its width coefficient is \(M=T\nu\le T/R_*\). The ordinary intersection tilts in physical units are multiplied by \(1/\nu\) after centering. The square-root term from the interpolation therefore costs only \(\omega T\sqrt{D_c/R_*}\). The charged comparison is stronger for the intended application. Each adaptive interval uses \(D_*=Mb_0\) and \(B_Z=Ma(Z)\). Keeping the signs in the upper and lower errors gives exactly the coefficient in b08:dstepprice. With the finite changes fixed, a single remote lower threshold pays less than \(1/128\) of the \(1/16\) budget for this part. We must still pay routing and resampling, and any discard when the activation comparison is weak. Nothing in the argument divides a signed excess into independent local marginals.

For the second W return, after dividing by \(Rj^2\) the three terms from the mass baseline, first-prime radix and frequency oscillation satisfy
\[
 \frac{2(m_j+C_0h_j\log(2/\ell))+5h_j\log p}{R}
                    +\frac{2\ell w}{R}+2\ell<10^{-132}.
\]
The tolerance for one actual call is greater than \(9\cdot10^{-127}\). There is room to use both a comparison and its reverse when the product test is preserved. The two later prime boxes retain different thicknesses and their original overlap. This estimate concerns optimized values and cannot by itself give a required local inclusion for a particular bracket.

At the first W return the analogue of the radix error is large. The smaller allowance belongs to the integrated price of the receiver tape. The flags defining that tape use the word readings, which have neutral levels. The additional separating cut X appears only in \(J=\Gamma(F+B_1X-B_1)\). On a fixed label the word value on a depth bin is monotone in each depth. Its level can be written as a sum of principal rectangles tensored with their assigned word subspaces. This avoids using the arbitrarily chosen complements of an actual packet grid as small-cost generators. Joins, omissions and the indicated register translations preserve the required structure. On the low auxiliary boxes the individual costs have the common factor v, the low frequency. Choose the receiving width and the finite grids first, then take v small enough for every level. Moving X into those levels would introduce a cost without this factor. The translated comparison uses X after the receiver, and its projection modulo X shifts the input score by the full \(B_1\).

## Removing the last tilted-convolution assumption in the product estimate

Initially I used ordinary interval convolution for the three ordinary values and tilted convolution to move the fourth value in both directions. The improvement is an abstract version of the interpolation. Fix a product competitor Y, let \(f(S)=|Y\cap(A\otimes S)|/|A|\), and maximize \(f-\alpha r+\delta d\) on horizontal intervals. Here d is the horizontal degree after any prescribed local modification. It is supermodular and can be very negative on a small subspace.

A first attempt with endpoint coefficients exactly one and zero failed because those endpoint errors of size \(O(\delta)\) are divided by \(\delta\) in the bound on the outer slopes. Instead use an evenly spaced grid from \(1+\delta L\) to \(-\delta L\). The endpoint errors are bounded by \(\delta\) times the two ordinary tails at \(L,-L\). The interior choices can be obtained by finite-list comparisons. In a tuple replace each member by its intersection with the suffix of the original tuple. At the chosen transition the loss of near-optimality at one index is bounded by the loss at the next index plus the increase of the finite maximum. This controls the corrected scores directly and is independent of the height modulus for a small rank change.

On each step use the ordinary horizontal maximizers on a second grid between \(1/\delta+L\) and its negative. Include the finitely many tests of these prefixes in the original comparison. At the top and bottom the bound on f by rank gives the cutoff comparison automatically. At each bin the available ordinary product inequality bounds the contribution of the graded Y by its rank times the upper knot plus the common scalar error times the ambient bin rank and the horizontal near-maximization error. Integrate prefix inequalities for positive knots, suffix inequalities for negative knots. The quadratic term now has negative sign, as required for an upper bound on degree. The surviving error beyond the scalar contribution is at most a constant times the ordinary tails when the grids and the inner tolerances have first been refined. This proves b08:doneaxis for any finite sum of horizontal intersection rewards. There is no assumption of a common splitting for the different horizontal references.

## Recovering a fixed horizontal call from an entire product profile

For an ordinary flag on A obtained from the slope knots, the scalar defect of each interval is bounded by its preceding knot error after centering at that knot. Use the new one-axis theorem there. Summing gives the upper bound by the mixture of shifted horizontal tilted calls. The reverse uses a decreasing chain \(Y_i\) of horizontal optimizers at the strikes shifted by successive knots and the sum \(\sum A_i\otimes Y_i\). The overlap on adding one rectangle is exactly \(A_{i-1}\otimes Y_i\). Its determinant contributes the telescope of the two cylinder prices and each packet intersection contains the analogous sum of rectangles. This gives the finite call convolution of b08:dconvolve.

A single centered value cannot cancel a scalar law. For a call h vanishing above C, however,
\[
 m_k=k^2\int_{-\infty}^C e^{k(t-C)}h(t)\,dt
\]
is the normalized moment on the transformed variable \(y=e^{\mu-C}\). These moments multiply on the products just proved. The full degree gives the explicit scalar lower bound \(e^{k(\bar d-C)}\). For a target strike t use the Bernstein polynomial of \((C+\log y-t)_+\) on the unit interval. Its approximation error is bounded by \(e^{C-t}/(2\sqrt N)\) and the sum of absolute coefficients by \((C-t)3^N\). Thus one obtains an explicit tolerance on a finite set of quadratures. All observations can be chosen after fixing the requested accuracy. The large precision requirement is worthwhile only when the exact modified interval and arbitrary finite calls of the product are retained. If two continuations see different scalar factors, the calls of the crossed products can be used instead with the product of the two lower bounds. This is an alternate hypothesis to identifying their original horizontal packets by bases.

## Remaining scope

The ordinary sector, scalar period, selected-coordinate and tensor hypotheses are separate. In particular these arguments do not construct the common geometric continuations. A rank perturbation of a computed coefficient output is harmless in a local test on any fixed duration when the same generic identities have already been proved, while its determinant may be wrong on the original sample. All reported prices retain that distinction. The diagonal theorem applies to independent auxiliary factors and numerical calls without reidentifying the active domains or replacing an arbitrary horizontal operator by a coefficient matrix at a different scale.

