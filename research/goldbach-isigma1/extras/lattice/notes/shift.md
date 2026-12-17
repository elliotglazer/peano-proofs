# TG-Y01. The half-period calculation

17 December 2026. Use the notation of [the energy argument](../../windows/windows.tex) and [the lower threshold](../../windows/threshold.tex). This is the working argument for [the frequency shift supplement](../lattice.tex).

## The missing parity class

The minor estimate has to be pointwise, but the approximating center can change. Every coefficient of the smoothed von Mangoldt series changes sign after a half-shift except for the powers of two. So one may choose between approximating $\alpha$ and $\alpha+1/2$ while losing only $2(L+1)$ in absolute value. One must not introduce a phase in the original Fourier integral. This step merely compares the original modulus to a second modulus at a sample.

For the earlier proof the determinant was about $2\pi T$. Consider instead the doubled frequency with determinant about $\pi T$. Write a candidate integer pair as $(k,a)$ and measure it by
\[
              k^2+(\pi T)^2(2k\alpha-a)^2 .
\]
When $a$ is even the ordinary approximation is available. When $a$ is odd and $k$ odd the shifted one is available. If $k$ is even and $a$ odd, reading off a fraction at denominator $k$ fails. Using twice the shortest vector in that case alone would give an upper constant near $4(2\pi/\sqrt3)$, much worse than the earlier estimate.

Instead take a companion of determinant one, rounded by the shortest vector. Its first coordinate has to be odd if the shortest pair has even first coordinate. With $s$ the squared length of the shortest vector and $B$ the determinant, the companion costs at most $B^2/s+s/4$. The transition from $4s$ to this bound occurs at $s=2B/\sqrt{15}$. For larger permissible $s$ the latter decreases, giving $8B/\sqrt{15}$ in all cases. Taking $B=3.142T$ and working entirely with squared lengths makes the actual selection rational. Doubling in the bad case preserves a reduced fraction at denominator $2k$ because its numerator is odd and coprime to $k$.

## What happens to the major boundary

The center for the shifted point may be major even though the original sample was minor. Therefore the estimate cannot be obtained by reapplying a minor-arc lemma to the new sample. When a shift is needed the denominator $q$ is odd. Undoing it gives denominator $q_0=2q$ and $\varphi(q_0)=\varphi(q)$. Test exclusion from the original major intervals at $q_0$. If $q_0>Q$, use the elementary bound $\varphi(q_0)\ge q_0^{.9}/3$. In either case the previous principal estimate survives, with no call to a primitive wave of conductor $q_0$. The actual center may also be any integer translate of its reduction, because the exponential series is periodic.

## Coupling to the bounded search

The new approximation range $X^2<6.5T$ gives $4(dr)^2<13N$ for every inducing conductor. The height factor $1.4\log t$ from [the bounded search argument](../../window-review/narrow.tex) can use $1.4(.6932)\sqrt{13/4}<1.7496$, enough for the $7/4$ search with a small rounding margin. Replacing $.6932$ by $.7$ would fail this particular comparison. The other two kinds of points, the major intervals and the squarefree-denominator windows, already have $X<2.5\sqrt T$ by the older proofs. There is no extra condition at the secondary scale, used only at modulus one and zero offset.

For the shorter range the smoothed wave has a normalized pole contribution bounded by $.0091X^{-1/4}$. Discarding $X^{-1/4}$ loses too much in the second row. Keep the factor when $X\ge.2\sqrt T$ and use $g=2.12$ throughout that range. The remaining bound as a function of $y=\sqrt{X/\sqrt T}$ has shape $a y^{-1.8}+b y+c$, so the endpoints suffice. The second-row upper value is below $.90953$, allowing $.91$ as the global cost. This leaves the last outer energy band at exactly zero saving in that row. In the final row the same band would be negative before taking the positive part, so the correction $.70(.91-D)$ is essential in the cumulative formula.

In the cost of proper powers the elementary binomial estimate on the prime product is more useful than a short sieve of the base primes. The induction at $2k+1$ needs both middle binomial coefficients in order to save a factor two. Prime squares then cost at most $(\log 4)\sqrt N$, and higher exponents together cost at most $N^{1/3}\log N$. The resulting coefficient in the weighted estimate is below $.002$. Combining this with the previous credits is sufficient for coefficient four throughout the shorter range. The unmodified longer-range proof still yields coefficient one.

