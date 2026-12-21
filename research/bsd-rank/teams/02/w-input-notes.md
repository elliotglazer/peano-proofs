# Research notes on the arithmetic wave input

## Which output of modularity matters

The variable tested by G is the rational approximation to a Taylor coefficient at \(s=4\). Its radius-eight specialization is exactly the norm information for changing the center to \(s=1\). Applying G on much larger disks gives a quadratic bound for the logarithm of the maximum. If one feeds that estimate directly into a zero count and sums inverse squared radii, each dyadic annulus can cost a constant. This fails to supply the uniform bound on all finite zero lists needed for the one-sided wave calculation.

There is a second difficulty. To apply the Rankin argument one needs to move any sampled rational argument to a reduced chart, compare two lower rows modulo the level, and identify two sides of a period strip. A proof of a single parabolic transformation is useful at the cusp but does not by itself supply all those moves. The needed output is the determinant in AH1, Corollary 1.3. MI, Theorem 1.1, converts its vanishing to the cusp-space statement for the same deleted series. This works for every curve, including an exceptional invariant in MI. The transfer takes place after the auxiliary-curve comparison has been undone. In particular five, when good, must still contribute its point-count coefficient, since the analytic side deletes precisely \(D\).

For \(v\mid D\), the useful matrix computation at the deletion step is
\[
 \begin{pmatrix}1&j\\0&v\end{pmatrix}\gamma
 \begin{pmatrix}1&k\\0&v\end{pmatrix}^{-1}
 =\begin{pmatrix}a+jc&(b+jd-(a+jc)k)/v\\ vc&d-ck\end{pmatrix}.
\]
Since \(v^2\mid N\), \(N/v\mid c\) implies \(v\mid c\) and \(N\mid vc\). Choosing \(ak=b+jd\) modulo \(v\) permutes the residues. So \(U_v\) lowers to \(N/v\), \(V_v\) raises back, and \(1-V_vU_v\) kills exactly the multiples of \(v\). The rational eigenvector need only be normalized once. A proof using the prefix version also works by comparing each longer prefix with one determining prefix.

## Two estimates from the same Fourier coefficients

At the parabolic cusp, period \(N\) suffices even if the actual width is smaller. The period-\(N\) average at height \(N/(j+1)\) bounds the \(j\)th coefficient by a quadratic in \(j+1\). In particular there is no requirement to choose an algebraic phase for every cusp. For the inversion matrix the special height \(N\) gives \(1/18\) as supremum bound by summing \(n e^{-2\pi n y}\) before transformation. This saves all powers of the row size. Reserving one unit of period length gives the decay needed for the split Mellin integral. The Euler approximation to reciprocal gamma cancels its linear term after multiplication by \(e^{-s/j}\). For \(j>u=R+1\) this saves one power of \(j\), and the norm of the product costs just \(\exp(O(u\log u))\).

For a different use of the same coefficients, the dyadic mean-square estimate and positivity of the squarefree product give a small window with the precise \(17/16\) threshold. Taking \(k=16\) in b10:iwblock matches the earlier numerical window bound. The dyadic proof only uses a polynomial bound for the coefficients where it mentions the full product. Replacing the deleted prime-power coefficients by zero preserves this bound. Using the full product for the mean square and the deleted product for the squarefree test would require a separate comparison.

## Obtaining a uniform one-sided implication

The inverse sign in \(H\) matters. In particular \(H''\) is the negative sum of point masses on positive lags and its centered second difference is \(-V_h\). Where the logarithmic derivative has a convergent Dirichlet expansion one has
\[
 {\cal L}H(s)=\frac{\mathcal F'(s)}{s^2\mathcal F(s)},\qquad
 {\cal L}V_h(s)=-T_h(s)\frac{\mathcal F'(s)}{\mathcal F(s)} .
\]
The support of each shifted triangle is nonnegative since \(h<\log 5\). The entire function \(T_h\) is positive on the positive real axis and has no zero in the open right half-plane.

For a single inequality \(Ae^{\eta x}+V_h(x)\ge0\), take an integer \(a\) sufficiently large that a proposed zero to the right of \(\eta\) is closer to \(a\) than \(\eta\) is. The Taylor coefficients at \(a\), with the sign of the increment reversed, are all nonnegative. A nearest singularity has distance \(R\). A pole at \(a-R\) would have negative residue, contradictory from the right. In the regular case the absolute value of the function at every point inside radius \(R\) is bounded by its value at the matching real radius. Approaching a nearest pole on that ray is impossible too. This argument uses only one zero list and the circle Taylor estimate. It applies also at exponent zero, which is useful with fixed-width balanced waves.

## Why a restricted list of moments suffices

Put \(X=\mathcal F/(c_r z^r)\). The normalized logarithmic derivative at zero is \(c=c_{r+1}/c_r\). In a disk with no zero on its boundary, removing every interior zero with \((1-\bar\rho z/R^2)/(1-z/\rho)\) normalizes the remaining function to one at the origin. The modulus of a removed factor on the boundary is \(|\rho|/R\). This gives the zero count and afterwards an upper bound for the real part of the logarithm of the remaining unit. Its positive harmonic majorant is a constant minus that real part. Taking Fourier means bounds each Taylor coefficient of the logarithm. The same regularization thereby does two jobs with no lower estimate for a polynomial on the outer circle.

After subtraction at zero a zero contributes
\[
 \frac{1}{s\rho(s-\rho)}
   =\frac{1}{\rho^2}\left(\frac1{s-\rho}-\frac1s\right).
\]
The correction from its reflected factor is \(+\alpha^2/(s(1-\alpha s))\), \(\alpha=\bar\rho/R^2\). Both the correction and the derivative of the regular logarithm after subtraction cost \(O(A_*/\sqrt R)\) in total on any prescribed range \(4\le s\le J\) with \(R\ge2J\). At this point a new zero list for each individual \(s\) would lose the cancellation in a polynomial \(P(e^{-x})\). Use the same disk for all \(4+j\) through the degree of \(P\), sum the signed coefficients, and bound the common exponential sum against the nonnegative weight. The coefficient norm of \(P\) multiplies only the error, which is chosen arbitrarily small.

Substitution \(y=e^{-x}\) now gives nonpositive integrals against \(P\) for each of the two signed differences. The bounded continuous functions obtained at \(y=0\) permit a single explicit bump \(P(y)=(1-(y-v)^2)^n\) to detect any strict violation. No table of zero lists indexed by all radii, convergence of canonical products, or general Laplace inversion principle enters this step.

## Quantifiers and finite requests

A fixed tuple \((E,r,t,\eta,h,A)\) suffices throughout the analytic proof. A witness at \(r\) gives a positive rational denominator bound. Lower-index vanishing and the single-sign inequality are universal over rational tests. A bad challenge to the conclusion therefore forces a finite failure of the hypotheses. The first-order statement conserves as \(\forall\exists\), with computations in the existential block. Only afterwards choose \(\eta\) at a particular \(x\) and error and invoke the hypothesis giving one \(h,A\) for this exponent. There is no need to collect a family of witnesses to the original alternating premise. The bound \(B_*\) is independent of them.

With the minus sign at width one, two unit height profiles give \(+2V_1(x)\) after multiplying by the kernel signs. A single coarse scalar bound and the restoration estimate permit \(\eta=0\). Now compute all requested corner residuals at one trial before using geometry. If they fail, either some smaller index has a witness, or the universal bound \(V_1(x)\ge-A\) fails strictly at a rational position. Both alternatives are enumerable. On finding a smaller index restart with the new witness. This produces a decreasing finite trace. Thus for any given finite request one can specify either passing corner data or one balanced profile where the assumed upper and lower costs are contradictory, before any geometric response.

This approach to a finite request uses the full modularity theorem. The separate explicit finite-horizon method in b10:iwbalanced uses projected coefficient tests and both two-band and three-band balanced profiles. Its finite mesh remains useful when only the projected data are provided. In the present method a passing trial need not certify the exact multiplicity. For exact multiplicity begin at the least witnessed index, which exists by least number in IΣ₁.

## Two conversions for intermediate numerical tests

There is also an explicit disk estimate using the positivity calculation at a single predetermined integer center \(a\). Every zero at distance at most \(R=a-\sigma/4\) would have distance less than \(a-\eta\) for \(\eta\le\sigma/8\). Thus all the moments at that center suffice. Once the disk is zero free one can take the logarithm of \(\mathcal F(a+z)/\mathcal F(a)\) by integrating the logarithmic derivative. Its value at zero vanishes, and the circle upper bound is \(\log(2M')\) by the larger norm estimate. The Fourier argument for a real part bounded from above gives the logarithmic lower bound on the smaller circle. This avoids a separate lower estimate along the real interval.

To replace infinitely many moment tests by a finite request, test a finite grid for the slightly weaker disk bound. If a grid value fails, some normalized moment must be below the negative tolerance, since otherwise replacing \(A\) by \(A+1\) in the radial argument would prove the stronger bound. A search for the strict violation now terminates. The deterministic enclosure algorithm and the failing precision are part of the finite test. A coarse enclosure chosen after seeing the challenge would not be a valid substitute.

For the rational form of the zero sum, the initial inverse-square estimate has enough margin to double inverse radii. Approximate each entry on the common list only after its length \(k\) is known. With \(\operatorname{Re}z\le\sigma<1\), \(|z|\ge\tau/2\), the derivative of \(1/(sz(s-z))\) is bounded by \(\tau^{-2}\) for integers \(s\ge4\). Thus an additional precision proportional to \(1/(k+1)\) suffices at every moment simultaneously. The integral target is a logarithmic derivative at integers with \(\mathcal F(s)>1/2\), and its remaining denominator is the already witnessed \(c_r\). Existence of this rational witness list transfers by the fixed-witness argument. This does not amount to an arithmetic enumeration of complex zeros.

