# Research notes on a direct route from geometric prime tests

The target is a universal arithmetic inequality on the good
coefficients of a curve.  The main example is

\[
 R_2(n)=\sum_{m\le n}(n+1-m)a_m,\qquad
 |R_2(n)|^5\le 2^{50}D^{30}n^9 .
\]

The first argument (`teams/04/proof.tex`) proves that this suffices to
calibrate a longer rank witness.  The second argument (`teams/04/alternative.tex`)
examines whether the geometric short intervals of the rank proof
and its companions already force the necessary cancellation.
Here are the intermediate ideas, including approaches I discarded.

## Where an attempted deduction changes the coefficients

Put \(s=4+z\).  Twice summing by parts gives the exact expression

\[
 B(z)=\sum_n R_2(n)
 \big(n^{-s}-2(n+1)^{-s}+(n+2)^{-s}\big).
\]

The weighted coefficient norm of the difference at radius \(r\)
is at most \((4+r)(5+r)n^{-6+r}\).  Thus \(R_2=O(n^{9/5})\)
would give every \(r<16/5\).  More generally any saving over the
exponent two gives some radius greater than three.  On the other
side, the short interval sum in the elliptic RH companion is a
tent on the coefficients of \(-L'/L\).  The exponent from its
Laplace transform is exactly \(3\) about the starting point \(4\).
Its denominator \(S(y)=(2\sinh(hy/2)/y)^2\) is harmless on the
closed radius-three disk if \(h\) is small.  The numerator has
coefficients bounded by \(C3^{-k-1}\), leaving no extra radius.

The logarithmic derivative estimate itself can still be used
without knowing that a continuation exists.  The convolution
equation \(B'=B(B'/B)\) yields
\(k d_k\le M\sum_{i<k}d_i\) for \(d_i=3^i|b_i|\).
Thus a binomial majorant controls both \(B\) and its reciprocal.
There is also a finite version.  Through degree \(K\) the
integral tail beyond \(2K+2\) costs at most \(3^{-K-1}\),
using only a pointwise count of prime powers.  A sufficiently
fine dyadic grid handles the remaining interval.  This gives
useful uniform open-half-plane information in arithmetic.

## Why several easier counterexamples were insufficient

The example with \(a_p=0\) at every good prime has
\(B(s)=\zeta^D(4s-2)/\zeta^D(2s-1)\) in the original Euler region.
Its pole at \(3/4\) defeats a large disk.  A radius only slightly
larger than three about \(4\) need not see that pole.

A second idea was to use \(a_p=-1\) for primes \(1\bmod4\) and
zero otherwise.  The Euler logarithm near \(1+t\) has a
\(\tfrac32\log t\) term.  For the first powers use the splitting
indicator \((1+\chi_4(p))/2\) and the alternating series at
\(1+t\) for the Dirichlet beta function.  For the second powers
the main term is \(-\sum p^{-1-2t}\).  The other contributions
stay bounded.  This gives a simple obstruction to analytic
continuation from the first tent alone, but introduces a
fractional central exponent.  It also loses the angular distribution.
The conclusions needed to estimate the rank use an integer leading
coefficient and quantitative angular information.

The useful intermediate variant was a comparison of two Hasse
families whose traces differ by one at primes \(1\bmod4\).
One can choose the direction at the edge of the Hasse interval,
so the ratio formally gains a square root of the zeta singularity.
This preserves several angular estimates.  It still changes the
coefficient of the central pole.  For this reason I moved the
obstruction into the growth of the jets after the pole is removed.

## Sparse changes with no extra radius

Take blocks ending at \(X_n=2^{16n}\).  For \(n=l^2\), use
\(2^{8l^2-16l}\) primes with shifts \(q_n\) between \(2^{8n-18}\)
and \(2^{8n-16}\).  At a changed prime \(p\), the ratio
of two local Euler factors has the form

\[
  1+\frac{q_n p^{-s}}{1-a'_p p^{-s}+p^{1-2s}}
   =(1+q_n p^{-s})U_p(s).
\]

The local error \(U_p-1\) has norm \(O(p^{-3/4})\) at radius
\(25/8\).  Summing this over the selected primes costs a
geometric tail.  The product \(A_+=\prod(1+q_n p^{-s})\) is
the only source of trouble.  Its constant and every finite
logarithmic moment at one are absolutely convergent.  The
contribution of one square block to its shifted norm at
\(\delta>0\) is at least \(2^{16\delta l^2-16l-19}\) already
through degree \(32l^2+2\).  Alternating signs eliminate any
cancellation between different products.  This gives a direct
arithmetic failure of a positive radius.

I initially considered size-one changes on roughly \(X_n\)
primes times a subexponential loss.  Larger shifts permit almost
square-root precision in a pointwise congruence while keeping
the same weighted moments.  Restricting to interior traces
\(a_p^2\le 2p\) leaves a uniform Hasse margin in both directions.
The second symmetric-power tent guarantees enough such primes.
To see this, sum it at multiples of \(h=(\log2)/8\), with
weights \(e^{ih/2}/h\).  The first powers now have weights
comparable to \(\log p\).  Outside the interior their second
character \(a_p^2/p-1\) exceeds one.  Higher powers cost only
\(O(n\sqrt{X_n})\).  Elementary binomial bounds for the total
prime mass therefore supply a reservoir in every large block.

One further issue was the **linear** coefficient of the
weighted prime count.  A perturbation of finite total variation
preserves the quadratic coefficient, yet typically adds a
linear term.  The complete change from a positive shift is
exactly

\[
 \frac{q_n(p-1)\log p}
 {(p+1-a_p)(p+1-a_p-q_n)} .
\]

In each block a second list of \(2^{4n}\) primes offers
negative changes.  Their local ratios converge even on the
larger disk.  The whole next list has far more capacity than
the largest current item.  Choosing prefixes by approximate
comparisons successively reduces the remaining mass to zero.
This avoids comparison of equal named reals and preserves
both leading coefficients exactly.  A finite adjustment before
the procedure permits an arbitrary prescribed slope.

The congruences follow by taking \(q_n=d_n3^{r_n}\), with
\(d_n=\lfloor n^{1/4}\rfloor !\), or a fixed factorial if only
finitely many other moduli matter.  Any fixed modulus divides
the first choice eventually.  The pointwise matching power of
three is at least \(\sqrt p\,2^{-18-\sqrt n}\), and the second
choice gives a constant times \(\sqrt p\).  This leaves open
the simultaneous lifting of an entire prefix as the congruence
precision grows.  Such a lift contains information that is lost
when one retains only individual prime congruences.

## Getting a completely explicit family

The comparison above shows that two nearby systems cannot both
have the stronger radius.  For an explicit failing family one
also wants an initial system for which the other factor of the
ratio can be controlled.  I first tried paired traces of size
\(\sqrt p\) with alternating signs.  This stabilizes the first
two characters but misses higher ones.  The repair is to pair
consecutive primes \(p,q\) with traces \(a,-1-a\), choosing
the normalized magnitude of the first trace from successive
binary digit reversals passed through the positive half of the
Sato--Tate distribution.  Pairing makes
\(\sum_{p\le x}(a_p+1/2)=O(\sqrt x)\) immediate.  Summing
variation over aligned dyadic runs proves

\[
 \sum_{p\le x}(f(a_p/\sqrt p)-\mu(f))
      \ll (\|f\|_\infty+\operatorname{Lip}(f))
                \sqrt x/\log x.
\]

The logarithmic loss from consecutive primes of different sizes
is bounded by a telescoping sum of \(\log(q/p)\).  The rounding
cost is controlled by the elementary upper bound for the sum of
reciprocal square roots of primes.  Thus the full collection of
fixed symmetric-power tents has a bounded estimate.  After sparse
modification one still has a quantitative lower mass of small
angles in each dyadic interval.  An elementary lower estimate
for \(\vartheta(2m)-\vartheta(m)\) suffices here.  No asymptotic
prime number theorem enters the argument.

Squaring the initial Euler product is useful.  After adjoining
one copy each of \(\zeta^D(s)\) and \(\zeta^D(2s-1)\), the
two exceptional terms in the logarithm become
\(2(a_p+1/2)p^{-s}\) and \((a_p^2/p-1)p^{-(2s-1)}\).
Both have square-root partial sums.  All remaining terms are
absolutely summable in norm on radius \(25/8\).  Regularize
the two zeta factors by subtracting unit-cell integrals and
multiplying by their pole factors.  This constructs an identity

\[
 B_{a^*}^2 Z(s)Z(2s-1)U^{-2}e^{-G}=2(s-1)^2 A_+^2 .
\]

The left multiplier of \(B_{a^*}^2\) has a uniform norm bound.
The identity gives an explicit finite violation of the original
triangle test.  First choose a square block with a shifted
coefficient norm larger than the proposed bound.  Then truncate
the right side in the absolute translated norm through those
degrees.  The required truncation has a primitive recursive
modulus even though the whole translated series has radius
zero.  The initial finite-difference calculation converts the
resulting coefficient test back to an integer input.

## The central residue and the Gaussian mean survive

The elementary identities
\(\sum_{n\le Y}\Lambda(n)/n=\log Y+O(1)\) and
\[
 \sum_{n\le Y}\frac{\Lambda(n)}n\log(Y/n)
   =\frac12\log^2 Y-\gamma_{\rm Euler}\log Y+O(1)
\]
come respectively from the factorial and the harmonic convolution
of \(\Lambda\).  They identify the linear coefficient for the
paired data up to an absolutely or conditionally convergent
constant with a primitive recursive tail.  The exact adjustment
above prescribes \(\log(2\pi/\sqrt N)+\gamma_{\rm Euler}\) for
any \(N\).  One can incorporate finitely many additional bad
factors by changing the requested slope by their known total
mass, provided their normalized local traces are bounded.

For a Gaussian correlation one can work in two dimensions.
Condition on polar radius \(r\).  The circle average of the
clipped product minus the linear one vanishes for \(r\le R\).
The second differences are bounded by \(2r^2d^2\) at step \(d\)
by translating one factor.  Evenness at the two endpoints yields
a Lipschitz constant \(O(r^2)\) in \(2\cos t\), including near
the endpoints where a direct derivative in \(t\) is insufficient.
The function is odd in the trace.  The short estimate applies,
and integrating the radial tail costs \(O((1+R^2)e^{-R^2/4})\).
With the exact formula for positive lags this gives the same
Gaussian long-interval mean as in the rank computation, with
central multiplicity one.

Finally the right logarithmic derivative is
\(1/t+\log(2\pi/\sqrt N)+\gamma_{\rm Euler}+O(t)\) at \(1+t\).
It follows directly from the Laplace transform of the weighted
primitive.  All right derivatives exist and the zero is simple,
yet the Taylor series at one has radius zero.  A proof that uses
only the central residue, angular estimates, or convexity bounds
with quadratic errors stable under the above changes cannot get
the required continuation for the class of local data.  The
remaining question concerns the extra identities from a single
curve.  In particular this construction supplies no fake
restriction maps, point counts for a single rational model, or
simultaneous modular lifts.
