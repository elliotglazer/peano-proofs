# How much scale is required for a later successful coefficient?

At \(E_{6h^2}\) fix the first derivative precision \(t\) and the first success at precision zero \(q+1\). Put \(Z=2^{\lfloor t/q\rfloor}\) and \(n=\ell(h)\). The derivative coefficient forces \(\mu\) to have size \(2^{-t}\). The coefficient at degree \(q+1\) must therefore gain approximately \(2^t\) from multiplication by the normalized local series.

## The missing logarithm in the lower bound

The naive norm estimate bounds the first logarithmic derivative by \(O(\sqrt n)\). Applied to a radius of order \(1/Z\), that would give only \(n\gg q^2Z^2\). But the signs cannot be chosen independently of the already prescribed value of \(\mu\). With \(R_p=(A_p-2)/(p+1-A_p)\), the sum \(\sum R_p\) differs from \(-\log\mu\) by \(O(1+\log n)\). Split the slope as
\[
 (\log n)\sum R_p+\sum R_p\log(p/n).
\]
In the second sum primes near \(n\) have a bounded logarithmic factor. Smaller primes can be counted by partial summation and larger primes consume the available length. This gives the needed \(O(\sqrt n/\log n)\) after keeping the scalar cost separately. As \(\log n\) is comparable to \(t/q\) at the proposed threshold, the lower bound improves to \(t^2Z^2\).

A second possible failure is that a high logarithmic coefficient could supply the required amplification independently of the slope. Estimating the logarithm of each normalized factor after removing its linear term costs \(O(r^2 (\log p)^2p^{-1/2+2r})\). At \(r=128/Z\) the sum is below one throughout the stated range. The large radius relative to \(1/Z\) buys the factor \(128^{-q}\) needed for the contradiction.

## Matching the lower bound

Two separated prime intervals provide the scalar and the slope. Negative \(A_p\) are used at the lower logarithmic coordinate and positive \(A_p\) at the upper coordinate. Reversing the signs would produce the wrong slope for a nearly cancelling scalar sum. Each interval has signed weight greater than \(8qZ\) before stopping. Solving the two rational equations therefore gives positive fractions below one, and two-row elimination leaves at most two fractional primes. Dropping these primes produces a negligible perturbation.

The target slope \(a_0=(2q!2^t)^{1/q}\) is chosen for an exact reason. In \(\exp(a_0z)\) the last required coefficient is exactly \(2^{t+1}\), while the ratio of each previous coefficient to the next is at most \(3/Z\). Controlling the difference of logarithms at radius \(4/Z\) converts to a uniform relative error in all coefficients up to degree \(q\). The scalar choice \(\mu\approx(3/4)2^{-t}\) places the scaled derivative strictly between \(5/4\) and \(3/2\), giving precisely the requested first success.

Absolute bounds alone for the scalar and slope suffice only when \(Z\) dominates the polynomial error terms. The separate uniform construction in `derivative-short.tex` treats smaller ratios \(t/q\).
