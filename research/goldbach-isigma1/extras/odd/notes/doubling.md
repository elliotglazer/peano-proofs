# Doubling the frequency and keeping odd indices

Mathematical working note, 17 December 2026. The formulas below give the construction used in [the paper](../short.tex), including the failure of one tempting sign argument. They also indicate how to recompute the constants if the scale changes.

## An asymmetric pair of cost estimates

A shortest vector for $(q,2\pi T(q\alpha-a))$ gives $X=q|1-2\pi iT(\alpha-a/q)|$ up to roughly $2.7\sqrt T$. In the leading character term the normalized price is proportional to $\sqrt X\log X$. The [shift construction](../../lattice/lattice.tex) looks instead at the lattice $(k,\pi T(2k\alpha-a))$ and, when the shortest vector has even first coordinate, compares twice that vector to a companion of odd first coordinate. This gives a single upper bound $X^2<6.5T$. The cost of using the companion remains substantial near the transition.

For the new construction use the first short vector regardless of parity. The integer fraction in the question is $a/(2k)$. Removing the powers of two from the wave makes translation by $1/2$ an exact negation. The removed terms have total weight at most $L+1$ by partial summation. If $k$ is odd choose $\epsilon$ to make $a+\epsilon k$ even. The approximant to $\alpha+\epsilon/2$ now has denominator $k$, and $X<1.91\sqrt T$. If $k$ is even the reduced denominator $q=2k$ is a multiple of four, and $X<3.82\sqrt T$. The second case would be worse with an unrestricted estimate.

The saving is exact in the finite expansion. The order-two unit $h=1+q/2$ acts by minus one on the additive phase. Only multiplicative characters with $\psi(h)=-1$ can occur. The common absolute coefficient bound is $\sqrt q/\varphi(q)$, so the normalized character contribution is half the average of the corresponding primitive errors over that subset, times $\sqrt q$. Applying the paired estimate requires closure of that subset under conjugation, which holds. Its principal character is absent.

## Why the full Euler sign fails

Already for $q=4$ the remaining character is the nontrivial character and its value at 3 is $-1$. The corresponding Euler term of $L'/L$ is positive. With $q=12$, $p=3$, some characters descend to 4 and others have conductor divisible by 3. The selected mean is $-1/2$. Ignoring the conductor on the first type by declaring all these values zero would also be wrong. Both are [exact negative controls](../checks/slots.out).

For odd $p$ write $q=p^a m$ with $p\nmid m$, possibly $a=0$. After isolating the slots descending to $m$, average with weight $1-\psi(h)$ on the full list. The result at $n=p^j$ is
\[
 \frac{\varphi(m)}{\varphi(q)}
 \big( [n\equiv 1\bmod m]-[n\equiv 1+m/2\bmod m] \big).
\]
Indeed $m$ is a multiple of 4 and $p^a$ is odd. Thus $h$ reduces to $1+m/2$, which is its own inverse. Group all $p\nmid q$ together at $m=q$. For each odd prime dividing $q$, use just one other group. Powers of two never contribute because every remaining character has nontrivial 2-component.

Even the rough sum over the entire second progression suffices. Put $u=1/2+.65r$, $r\ge1$. Multiplying by $r$ and dropping the factor $rn^{-.65(r-1)}\le3$ gives an integral with exponent $1.15$. For $m=4$ the first term is 3. Monotonicity is needed from 3, and extending the integral to 2 is justified by positivity. The integral times $m$, after the spacing factor $1/m$, is at most
\[
  (m/2)^{-.15}\left(\log(m/2)/.15+1/.15^2\right)
  \le (20/3)\log m+400/9.
\]
Adding the first term gives $9\log m+45$. Accounting for the factor two in the real slope, the selected mean has Euler contribution at most $6(1+1.5\log X)(9\log X+45)/X$. At $X=20000$ this is below $.648$ using $\log X<10$, and it decreases thereafter. One can therefore use $\log X$ as an upper bound for the mean real slope. For the smaller values of $X$, the proof needs the ordinary full-list character inequality only.

## Two scales versus more scales

A tangent-line estimate for $\log(m/T)$ from two unweighted prime-power masses gives an energy coefficient near $.49$. At the proposed threshold it loses too much. For $v=m/T>0$ use
\[
 \log v=\log(1-e^{-v})+v/2-\log(2\sinh(v/2)/v).
\]
The last term is nonpositive. Bound $v/2$ by the affine function of $e^v$ tangent at $v=\log 2$. For the logarithm retain finitely many negative terms. Multiplying by $\Lambda(m)e^{-2v}$ gives masses at scales $T,T/2,T/3,\ldots,T/(b+2)$ for any chosen truncation $b$. In the main terms the correction to $L$ is at most
\[
       (\log2)/2-3/2+1/(b+1)+1/(b+2).
\]
For $b=64$ every scale exceeds four million, so the paired estimate at $d=r=1$ is enough without optimizing the zeta derivative. A lower bound on the auxiliary masses is essential. Replacing the full positive series by a partial sum before estimating the negative terms would not justify the same subtraction. The proof first passes to the full energy and then uses positivity for the bounds on partial sums.

