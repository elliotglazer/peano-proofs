# TG-L19. A parity estimate and the coefficient two

This refinement uses the hypotheses and conventions of [the second article](../../../v2/goldbach-isigma1.tex), TeX SHA-256 `78f534bbadb3bb3aea710efd33730e977102c9d954cd3280e7d5e6fd2d5db25d`. It takes the improved singular sum from [TG-L08](four.md). Either the analytic input of Theorem 7.1 or its consequence from the [narrower bounded search](../local.tex), Corollary 4.1, suffices. We prove for every odd $N\ge 2^{38}$ under the stated hypothesis
\[
                              2R(N)l(N)^3>N^2 .
\]
As in the article, $R$ counts ordered prime triples and repetitions are allowed. The analytic argument takes place in $\mathsf{WKL}_0$. The conclusion under either numerical exclusion is first order, so the same conservation proof applies.

## A sharper average at large $X$

Use the notation of §7. In particular $T=N/2$, $L=\log T>25$, $r=|1-2\pi iT\beta|$, $u=1/2+.65r$, $X=qr$. Consider $2\sqrt T\le X\le2.7\sqrt T$. For $q\ge3$ exactly half the characters modulo $q$ have either parity, by orthogonality at $-1\ne1\bmod q$. The primitive character in a slot has that slot's parity since $-1$ is always a unit. Hence the mean gamma derivative term of (7.7), writing $\psi=\Gamma'/\Gamma$, is
\[
   \frac{\psi(u/2)+\psi((u+1)/2)}2=\psi(u)-\log2
               \le \log(u/2)-\frac1{2u}.
\]
Indeed the finite sums of reciprocals in §4.1 interlace after multiplying their denominators by two. The logarithm subtracted on comparing the cutoffs $m$ and $2m+1$ tends to $\log2$. For the last inequality the trapezoidal sum for the convex function $1/(u+x)$ dominates its integral from $0$ to $m$. The full sum through $m$ has the extra half of both endpoint terms. Take the same limit as in §4.1. Each trapezoid comparison follows by the upper chord for a function with nonnegative second derivative, with common rational meshes on the finite intervals.

Adding the conductor term, bounded by $\log(q/\pi)$, now gives
\[
 \log X+\log\frac{u}{2\pi r}-\frac1{2u}
 \le\log X+\log\frac{1.15}{2\pi}-\frac{10}{23}<\log X-2.12 .
\]
The derivative of $\log(u/r)-1/(2u)$ in $r$ is $-1/(4ru^2)$. The last comparison follows from $2.12-10/23<1.69$ and
\[
 e^{1.69}\le 2.71829^2/(1+.31+.31^2/2+.31^3/6)<2(3.14159)/1.15.
\]
For $q=1,2$ we have $r\ge\sqrt T>100$, so even the individual bound in the article suffices since $(u+1)/r\le .665$ and $.665e^{2.12}<2\pi$ by $e^{.12}\le1/.88$.

Retain the Euler sign and the exceptional pole term in (7.7). Thus in (7.6) we can replace $\log X-1$ by $\log X-2.12$ in this range. All error estimates in the proof of Lemma 7.2 still apply. The resulting normalized wave error at $t=T$ is bounded by
\[
 \left(.3202-\frac{.64\cdot1.12}{L}\right) P+.0016,
                    \qquad P=L^2\sqrt{X/T}.
\]
Indeed $\log X\le L/2+1$ and the coefficient in the proof of Lemma 7.3 before rounding up to $.321$ is bounded by $.32+3.5\cdot 2.7/350000+2.2\cdot .000076<.3202$. We do not change the energy estimate at the untwisted frequencies.

## The minor arcs

The normalized principal bound is $L/(\varphi(q)r)$. For $X\ge cL^2$ it is at most $2/(c^{3/4}\sqrt L)$, by (7.5). The following estimates apply to the rational samples of Lemma 7.6.

* For $X\le .08\sqrt T$, use the original principal bound $.4$ and $P^2\le.08(1.18)<.31^2$. Thus $.4+.321(.31)+.0016<.505$ bounds the normalized wave.
* For $.08\sqrt T\le X\le 2\sqrt T$, we have $X\ge42L^2$ by (7.8). The principal bound is below $.025$ by fourth powers. We have $P^2\le2(1.18)<1.54^2$, so $.025+.321(1.54)+.0016<.528$ suffices. When $L\ge26.5$ use $L^4/\sqrt T<.9$ since the function decreases there and
\[
                        26.5^4<.9\cdot 2.71828^{13}\cdot1.25 .
\]
This gives $P^2<1.8<1.35^2$ and $.025+.321(1.35)+.0016<.505$.
* For $2\sqrt T\le X\le 2.7\sqrt T$ we have $X\ge1000L^2$ and the principal bound is below $.0023$. When $L\le26.5$ use $P^2\le2.7(1.18)<1.785^2$. By the improved average,
\[
  (L/T)|S_T|\le .0023+(.3202-.64\cdot1.12/26.5)(1.785)+.0016<.528.
\]
When $L\ge26.5$, now $P^2\le2.7(.9)<1.56^2$. The original estimate gives $.0023+.321(1.56)+.0016<.505$.

Consequently the normalized minor bound $b$ can be taken as $.528$ for $L\le26.5$ and $.505$ for $L\ge26.5$. The proof first fixes one of the two assumptions on $L$, and each of the three sample cases yields a common closed bound depending only on that assumption. No simultaneous list of cases for real samples is used.

## Counts

There are at most $\sqrt N/3+4\le .34\sqrt N$ primes below or equal to $\sqrt N$, using the two units modulo 6, plus 2 and 3. Thus the normalized contribution from proper prime powers in the proof of Theorem 7.1 is below $.34(.0043)<.0015$. The major coefficient $4.5(.042)$ of Lemma 7.8 is below either $b$. Keep the disjoint accounting, the geometric tail and the enlarged finite denominator sum $>1.30$ of TG-L08. The normalized prime weight is then strictly greater than
\[
  \frac{2.60}{2.71829^2}-.0012-.507 b-2.5(.042)^3(4.2)-.0015
    \ >\
      \begin{cases}
        .0806 & (L\le26.5),\\
        .092  & (L\ge26.5).
      \end{cases}
\]

Each triple has weight at most $e^{-2}(\log(N/3))^3$. Indeed the arithmetic mean of three positive numbers dominates their geometric mean, by summing $\log x\le x-1$ after division by that arithmetic mean. Apply this to the three primes, then to their logarithms. If $L\le26.5$ we have $\log N<27.2$ and $\log3>1.09$ by $2.71829/.91<3$. Thus $\log(N/3)<.96\log N$. The comparisons
\[
   .0806\cdot 2.71828^2>2(.96\cdot.694)^3,\qquad
   .092\cdot 2.71828^2>2(.694)^3
\]
prove the claimed strict count in both ranges using $T=N/2$ and $\log N\le l(N)\log2$.

The original path to this refinement used only $\psi(x)\le\log x$ averaged over parities, giving an additive improvement from $-1$ to $-1.38$ at large $X$. This sufficed for a count with coefficient three. The interlacing argument, the trapezoidal correction, and the smaller per-triple weight are the material steps to coefficient two. The [rational reproduction](../checks/cutoff.py) also tests which direct weakenings of this calculation lose the conclusion.

