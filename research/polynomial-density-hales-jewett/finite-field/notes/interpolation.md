# Geometric moment tests and support failures

The count case of Chapter 34 has three separate requirements on the one-dimensional interpolation. Cases A–C below are documented to track the exponent at which each replacement is valid.

## A. Full nonnegative exponents

With $|c_j|\le Cq^{-j^2/2}$ and the first nonzero index $r$, interpolate the constant one at $q^r$ and zero at $q^{r+1},\ldots,q^N$. The product denominator in absolute value is
\[
 q^{[N(N+1)-r(r+1)]/2}g_{N-r}.
\]
At a later $q^j$ each numerator factor has modulus at most $q^j$. Thus the $j$th summand in absolute value has exponent at most
\[
 -\tfrac12(j-N)^2-\tfrac N2-rj+\tfrac{r(r+1)}2.
\]
The essential gain is $-N/2$, including at $r=0$. A coefficient bound with unspecified positive linear correction need not retain that gain. This proof is the direct finite interpolation suggested in the project. It avoids differentiating or dividing infinite series.

## B. Missing the constant moment

When testing only positive powers, multiply the polynomial above by $x/q^r$. The error exponent increases by $j-r$. A strict quadratic saving absorbs it. This is why in the rectangular replacement argument the exponents in Hölder are chosen to leave decay strictly faster than half the square. Bounded third moments of the testing product suffice.

The gap matters even with a zero level. Put
\[
        T_N(x)=\prod_{i=0}^{N-1}(1-q^{-i}x).
\]
Its coefficient at $x^j$ for $j\le N$ is
\[
 (-1)^j q^{-j(j-1)/2}
      \frac{\prod_{i=N-j+1}^N(1-q^{-i})}{g_j}.
\]
This follows by multiplying the next linear factor and substituting the product expressions, or by induction after clearing denominators. At each fixed nonnegative-power input $q^k$ the polynomial eventually vanishes. The coefficients are dominated, after multiplication by $q^{kj}$, by $4q^{-j(j-1)/2+kj}$, a summable series. Hence the coefficient limits $c_j=(-1)^j q^{-j(j-1)/2}/g_j$ also give zero at every $q^k$.

The coefficients $q^{-j}c_j$ give zero at every positive test exponent but have sum $g_\infty$ by evaluation at $1/q$. Put the signed coefficients on the levels $q^j$ and mass $-g_\infty$ at the additional level zero. The total mass and every positive-power moment vanish. Normalizing the positive and negative parts separately gives different probability laws with all moments identical and decay at positive levels of order $q^{-j(j+1)/2}$. The extra zero level is responsible for this failure. The manuscript invokes the stronger rectangular estimate when zero is allowed.

## C. Alternating type

At the largest membership degree $m$, linked alternating estimates give only $q^{-j(j-1)/2}$. Even if all test exponents are available, the $c_j$ above show nonuniqueness without parity. Alternatively, take $m=0$ in ff:linked. Along even and odd matrix sizes the limiting alternating kernel counts have disjoint supports. Formula ff:moment is independent of the size parity, so every moment agrees. This example also explains why an unconstrained correction to an alternating matrix cannot supply the parity of its nullity. One instead records the unperturbed incidence list with the true parity and takes corrected counts afterward.

On a known parity write $j=2l+b$. Relative to the base $q^2$ the absolute exponent from $q^{-j(j-1)/2}$ is $-l^2+(1/2-b)l$ because $b$ is zero or one. Case B now applies. A full-rank membership event fixes the Lagrangian, and a recorded sum on any one Lagrangian suffices for parity via the connected graph argument in ff:planes.
