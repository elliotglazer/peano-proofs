# Testing changes to the two-layer packet

Working note, 17 December 2026 UTC. I use the comparison verified in [DG-02–04](direct-rank-two.md) and the notation of [WR-01](weighted-radical.md). This explains the choice of constants and some limits of the argument. It does not assert an obstruction to a different height method.

## OP-01. Varying the mark interval and the weights

Take a common interval $[1,T)$ with $1<T\le2$, still with two identical leaves and every label. Each prime orbit then uses at most one frequency. Write $R=1-1/T$. For a flag of log norm $S$, contact $c$ and lower bound $d$ for the second coefficient in DG-02, the gain divided by $2Rc$ at weight $r c$ is at least
\[
 g=\frac1{2R}\left(
 \int_1^T\min(ru,d/c,2-ru)\frac{du}{u^2}-rS\right).
\]
This normalization makes the coefficient of the log norm of the marked row one. Let $a=\min(1,d/c)$, $0<a\le1$. If $1\le a/r\le(2-a)/r\le T$, integration gives
\[
 g=\frac{2r-2/T+r\big(\log(a(2-a)/(Tr^2))-S\big)}{2R}.
\]
Its derivative in $r$ has the sign of the logarithmic difference. The stationary value is
\[
 g_{\max}(T)=\frac{\sqrt{DT}-1}{T-1},\qquad
             D=a(2-a)\exp(-S).
\]
Here $D$ is just a parameter in this calculation. The formula gives the actual maximum if the stationary $r$ satisfies the two interval conditions, by concavity of the minimum of affine functions. At a failed interval condition there is no automatic equality with this expression. If $0<D<1$ the stationary ratio in $T$ for this expression is
\[
 T_0=\frac{1+\sqrt{1-D}}{1-\sqrt{1-D}},\qquad
 g_{\max}(T_0)=\frac{1-\sqrt{1-D}}2 .
\]
Differentiate on $T>1$ or use $D=4T_0/(1+T_0)^2$. Where this ratio is outside the allowed range one must instead use boundary values. For $a=6/7$, $T=2$ the fourth-power comparison in DG-04 puts $27/40$ just below the stationary weight and gives a convenient rational certificate.

For $a=1$, no middle constraint, both changes of slope coincide. If $T<\exp S$, even the linear first branch costs more than its full integrated value, so the best weight is zero. Otherwise $r=\sqrt{\exp(-S)/T}$ lies in $[1/T,1]$ and the displayed maximum holds. In the triangular metric $S=\frac14\log(4/3)$. Although one can optimize the coefficient at $a=1$ by reducing $T$, this changes the archimedean remainder. At the two endpoints $1/T,1$ put $q=1/T$, so the conjugate interaction has magnitude $2\log2-2(1+q)\log(1+q)+2q\log(2q)$. With the same calculation as DG-03, direct simplification gives
\[
 K(T)=\frac{T+1}{T-1}\log\frac{T+1}{2}
            -\log(1-1/T)-\gamma-\log(2\pi).
\]
The terms come from the block contribution $\log T$ after normalization and the energy divided by $R$. At $T=2$ this returns $K$ of WR-02. Thus one should keep the change in constant when selecting the interval, even with the same two local layers.

## OP-02. Why the unrestricted exponent two does not follow from this estimate

The available leading term is $fW=f(3\log C+\log t)$ in WR-04. For balanced triples, the coefficient $f/(3f-1)$ of the logarithm of the product of primes of order one is greater than three, even before rounding the arithmetic powers. Indeed $f<3/8$ gives $f>3(3f-1)$. Missing the entire ideal gain at order one is exact for this packet at an optimized weight. At a prime of order one the actual middle entry in DG-02 is zero, so with $S>0$ the best gain is zero. Even replacing $f$ by its optimum on these common intervals would not reach $2/5$, the coefficient required by the inequality $f/(3f-1)\le2$. In fact $\exp(-S)=(3/4)^{1/4}<24/25$, as seen by fourth powers. Thus OP-01 bounds the optimized ideal gain by less than $(1-1/5)/2=2/5$. This only limits the particular argument which charges the loss against that ideal gain.

If one summand can be one, $W$ is only $2\log C+O(1)$ along those triples, again below what a coefficient less than $1/2$ can use directly. Merely varying the weight of an individual prime at a fixed triangular metric cannot remove this imbalance. The multiplicity refinements and the factor in WR-01 retain these two limitations explicitly.

## OP-03. Further possible changes

For a single-layer packet the leading expression replaces $S$ by $2S$ in OP-01 at $a=1$, since the scalar flag charge remains full and the marked mass is halved. Its best gain in this triangular metric is less than $1/3$, as $(3/4)^{1/2}<8/9$. Thus returning to one layer cannot exclude all the balanced near-power cases by a simple coefficient comparison.

Algebraic inverse images of the rational mark offer more flags. That approach requires more than the change-of-coefficients statement actually proved for identical rational rows in the companion text. An argument using varying conjugates must justify the transported coefficient in the first-order thickening and all the ramification contributions, as well as simultaneous stability. The two-layer calculation above assumes none of these extensions. A higher symmetric power would likewise require a substitute for the rank-two basis argument on high bands or a reduction to the available ranks. The unsuccessful parameter changes here therefore give no conclusion for those approaches.
