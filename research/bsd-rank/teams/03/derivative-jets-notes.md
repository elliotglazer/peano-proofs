# Finite patterns of least successful precisions

## From the leading coefficient to an arbitrary list

A rational rescaling adds an Euler polynomial for every newly omitted good prime. At the true leading order the multiplier is the product of their constant terms. At later orders the multiplier is triangular convolution, so a leading-order argument by itself controls little.

In the truncated ring modulo \(z^m\), divide the desired polynomial \(R\) by the original Taylor list \(B\) beginning at the first nonzero index. The sign of \(R(0)\) must agree with that of \(B(0)\), and then \(\log(R/B)\) is defined. We need additive approximation to an arbitrary vector of \(m\) real numbers by sums of logs of selected Euler polynomials. The availability of both signs of trace matters. The one-sign argument in the first-index estimate cannot supply arbitrary logarithmic derivatives.

At a large good prime write \(\sigma=-\operatorname{sgn}A_p\), \(w=|A_p|/p\). The main term is
\[
          \sigma w\,\exp(-z\log p).
\]
For \(|A_p|\ge\sqrt p/128\) the error in the normalized coefficient list is bounded by \(O_m(w/\sqrt p)\). Removing the smaller traces still leaves both signs with large total weight, by the first and second moment estimates of `derivative-price.tex`. In particular the coefficient of \(p^{-1-2z}\) can be charged to the weight of the same prime. Bounding the errors by the sum of reciprocals of every prime in the search range would be much less effective.

## Two approximations with different roles

Use intervals \((2^{iL},T2^{iL}]\) for \(1\le i\le m\) and scale degree \(r\) by \(r!/(L\log2)^r\). A unit-weight column now looks like \(v(x)=(1,-x,x^2,\ldots)\) at \(x=\log p/(L\log2)\). The interval width after scaling is only \(O(\log T/L)\).

An initial approach replaced every column in interval \(i\) by \(v(i)\) and solved the resulting interpolation problem. This loses accuracy. After undoing the scaling at degree \(r\), the aggregate displacement can be of order \(L^{r-1}\). Instead use proximity to \(v(i)\) solely to control the inverse of a matrix of mean columns. The actual rational columns use the finer grid \(2^{-L}\), small enough to undo every power of \(L\).

For each sign and interval take a prefix whose total weight first crosses \(W\), and call the two positive-weight means of the unsigned columns \(v_i^+,v_i^-\). A positive contribution of weight \((W+x_i)/2\) and negative contribution of weight \((W-x_i)/2\) produce the column average times \(x_i\) plus a known offset. The offset is small on the scale \(W\) after applying the inverse Vandermonde matrix. Thus the solution satisfies \(|x_i|<W\), which ensures each underlying prime can receive an admissible fraction in \([0,1]\).

One cannot round each prime fraction separately and sum the absolute errors. Instead take a rational dependence among any \(m+1\) columns still having fractional coefficients. Move along the dependence up to the first endpoint. The sum is unchanged, with at least one variable fixed at zero or one. After at most the number of primes many steps only \(m\) fractional coefficients remain. Dropping those costs exponentially little in \(L\). This step uses only rational rank computations and comparisons.

## Test margins

For prescribed least precisions \(e_j\), target coefficients \(\epsilon_j(11/8)2^{-e_j}\). An absolute error below \(2^{-6-\max e_j}\) makes the scaled true coefficient lie strictly between \(87/64\) and \(89/64\) in magnitude. At precision \(e_j\) and above this exceeds the test threshold by more than the uniform error. At all lower precisions the scaled magnitude is below \(89/128\). This proves the exact pattern without a monotonicity assumption on the original rational truncations.
