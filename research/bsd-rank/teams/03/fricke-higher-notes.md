# Reflection and precision zero

With the signed Fricke identity, write the incomplete product at one as \(B(z)\), its completion as \(H(z)\), and the deleted Euler polynomials as \(Q(z)\). Then \(G(z)B(z)=Q(z)H(z)\) with \(G(z)=u^{-z}\Gamma(1+z)\) and \(u=2\pi/\sqrt N\). On the right of absolute convergence at \(1+z\), reflection gives
\[
 |B(-z)|=(N/(2\pi)^2)^{\Re z}
  |\Gamma(1+z)/\Gamma(1-z)|\,|Q(-z)L(1+z)|.
\]
The size of this expression drives the precision bound. A positive real argument close to \(1/2\) is good for the asymptotic index but gives weak concrete thresholds. A second issue with that choice is the possible concentration of small deleted factors. Near \(z=1/2\), the local value at \(-z\) can come arbitrarily close to zero at the upper Hasse edge.

## Concrete comparison

At \(z=3/4+i/2\), the angle \((\log p)/2\) prevents all small-prime factors from nearly attaining their real lower bounds. Use a single minimum at each prime over the cases of retention, deletion and triviality. In the deletion case the relevant quantity is a quotient with the **same trace** at \(z,-z\). Minimizing numerator and maximizing denominator separately throws away information. Comparing to the simple reference product \(\prod_{p\ge5}(1+p^{-5/4})^{-2}\) allows a finite calculation ending at 509. The larger primes cost nothing beyond this reference, a gain of \(p^{1/3}\) at each deleted good factor, and a possible loss of \(p^{-1/20}\) at each multiplicative factor. The loss uses the hypothesis \(S\mid N\).

The elementary coefficient bound \(\sum |z|^j\) is wasteful here. The unknown coefficients are real. Projection on the direction of their sum, then Cauchy–Schwarz with weights \(\sigma^j=|z|^j\), gives a strict upper bound \(38/5\) on the contribution of a list bounded by one. At most \(2^{-16}\) extra per term through index 40 and \(1/4\) thereafter preserve the comparison against \(31/4\). The reciprocal gamma product at radius two supplies an absolute tail below \(2^{-10}\) once the index reaches \(4\operatorname{len}(NR^4)+32\).

## Asymptotic comparison

Use the product \(F=GB\) on positive and negative real arguments, avoiding division by gamma in the tail estimate. At \(q=1/2+1/m\) and \(r=1/2+2/m\) the product of the archimedean and good-deletion norm ratios is bounded, up to elementary small-prime losses, by
\[
 N^{(r-q)/2}R^{2(r-q)}=(NR^4)^{1/(2m)}.
\]
The exponent four in \(X=NR^4\) is forced by this comparison. It is not an exponent of a claimed minimal arithmetic conductor. The losses for all primes below \((8m)^m\) fit one primitive recursive constant. Above that limit the local logarithm costs at most \((\log p)/m^2\). Multiplying by \((q/r)^K\) gives a contradiction for \(K\) bounded by \(\lceil(1/4+2/m)\log X\rceil\) once \(X\) exceeds the explicit threshold.

## Boundary of the argument

Large reflected values can be built out of several high-order coefficients while the leading coefficient is tiny or zero. This leaves the matching with independent points untouched. Neither the signed Fricke identity nor the support condition on \(S\) follows here from the incomplete coefficient inequalities alone.
