# A single set of estimates starting at $2^{28}$

TG-D07–09, 17 December 2026. This is an optional replacement for splitting the analytic proof at $2^{29}$ in [the extension](../lower.tex). It is a mathematical working note for integrating the proof with [O, the odd-frequency manuscript](../../odd/short.tex). In this note take **all** odd $N\ge2^{28}$. The conclusion and assumptions are the same as in the extension. In particular the exclusion is at $d^2\le13N$, unrestricted in the witness, and the desired count is $6R(N)l(N)^3>N^2$.

## TG-D07. One schedule

Use $L=\log T$, $T=N/2$ and the following table. A row applies from the previous upper endpoint through its own, with the first row starting at $T\ge2^{27}$. Either choice at a common endpoint gives the theorem.

| $U$ | $A_0$ | $D$ | $C$ | $G_1$ | $G_2$ | $J$ |
|---:|---:|---:|---:|---:|---:|---:|
|18.9|10.60|1.057|.472|7.91|6.51|.3576|
|19.41|10.05|1.032|.473|7.66|6.30|.3576|
|20.5|8.69|.970|.474|7.04|5.76|.357|
|24|6.25|.850|.478|5.84|4.73|.357|
|no upper endpoint|2.05|.60|.501|0|0|.350|

In every row use $1.62$ and $5.06$ in the lattice and the two conclusions of the extension's Lemma 1.2. The estimates for $L/\sqrt T,L^2/\sqrt T$ in the extension hold by monotonicity on this ray. For $L(L+1)/T$ use decreasing monotonicity and $T=2^{27}$ to keep the $.000004$ allowance. The bound $|S_t(0)-t|\le10\sqrt t$ on $t\ge T/66$ still holds since its least scale is unchanged. The $A$ column follows by monotonicity. For the third row use the lower bound 19.4 instead of 19.41.

For the first four rows take $Q=215$, $K=24$. All center disjointness, length estimates and the Pythagorean major cutoff $X\le400$ remain as in the extension. The exceptional $q=1$ case for $6.4<r<100$ still requires $g=1$. For the last row take $K\in[L,L+1/16]$, $Q=\lceil3K^2/8\rceil$ as in O, with $Q+1\le.381L^2$. Thus the major cutoff is below $3L^2<1.62\sqrt T$. The bound including the periodic replacement is at most
\[
 .3029\sqrt3\,L^3/\sqrt T+.0321<.08
\]
since $\log X-1\le L/2$ there and $L^3 e^{-L/2}$ decreases. The cubic residual $2.5(.08T/L)^3$ on the major arcs contributes below $.0021T^2$ in all ranges.

Use the extra intervals with $s=j\sqrt q\le76$ in the first four rows only. The constants $.316,.125$ for energies remain valid upon using
\[
       1-r\left(\frac{.019}{18.7}+\frac{5800\cdot25}{2^{27}}\right).
\]
The local charge is as in the extension. Set $m_1=2,m_2=1.6$ and $f$ as in its §3. The sharper observation $X\le m_j s^2$ costs nothing since $r\le2,6.4$ respectively. For $q\ge3$ the error is at most
\[
               \max\{.022,f(\sqrt{m_j}\,s)\}
\]
by convexity starting at $\sqrt3$. On a major part retain the cruder $X\le2s^2$ and the same proof as there. At a minor sample with $q\le215$ use principal bound $.16$ since $L\le K$, and $9.7<s<14.7j$. Through 14 use $.08+.16<d(9.7)$. From 14 to $14.7j$ the error plus $.16$ is below $.36$ by testing both endpoints for each $j$. For $q>215$ use the principal estimates $58/s^2,125/s^2$ from O. The upward bounds for the convex sums at $14.65j,34,76$ are respectively
\[
             (.355,.320,.778),\qquad(.336,.341,.688),
\]
below $d(s)$ at those endpoints. The first four values of $D$ exceed $d(76)$. Hence the improved partial summation from the extension with the additional mass 2 on $[j,2j]$ applies. This gives all the $G_j$ entries above. Use no extra intervals in the last row.

## TG-D08. Uniform upper estimates

The four minor endpoint comparisons of §2 of the extension apply directly to the first four rows, since the proof of O's principal estimates uses just $L\le24$ in the constant-$Q$ case. For the last row use $3L^2/8$ as a lower bound on $q>Q$. The principal cost is again at most $.29$ in the small-$X$ range. In the middle case replace the principal expression by $36/(160000y^2)^{.9}$ and set both subtractions in the two larger-$X$ coefficients to zero. This works by monotonicity of $Le^{-.45L}$ from 24 and $e^{12}>160000$. The upward comparisons in order are

| $U$ | small | $y^2=.2$ | $y^2=1.62$ | doubled |
|---:|---:|---:|---:|---:|
|18.9|.764|.398|1.052|1.056|
|19.41|.752|.391|1.030|1.030|
|20.5|.722|.371|.969|.960|
|24|.661|.332|.846|.820|
|no upper endpoint|.517|.202|.558|.489|

For energies the bound
\[
        \frac{1.0013(L+.347)-.992(1.469)}{2L}
\]
applies in every row. Use the increasing function evaluated at $U$ and the limiting upper bound $1.0013/2$ in the last row.

## TG-D09. Survival and count

For the first two rows $N\le2e^{19.41}\le 2(2.71829)^{19}/.59$ since $e^{.41}\le1/(1-.41)$. This is less than $11\cdot13\cdot17\cdot19\cdot23\cdot29\cdot31$. Thus at most six primes at least 11 divide $N$. The estimate with $.664$ in §3 of the extension works, giving $J=.3576$. The first two rows now extend a little above $2^{29}$, so one must use $l(N)\le30$ there, without assuming equality to 29. The next two rows satisfy $N\le2e^{24}$ and use O's eight-prime bound with $J=.357$. The last row uses the unrestricted $J=.350$. The major tails cost below $.0018$ throughout. All the displayed $J$ include this cost.

The proper power cost in units $T^2$ is bounded by $3C(1.8)\sqrt2\,L/\sqrt T$. In the first four rows this is below $.006$ using $C\le.478$. In the last row use $C=.501$ and $L/\sqrt T\le24 e^{-12}$, again giving less than $.006$. Therefore the weighted normalized scores are at least
\[
              J-.0021-DC-.006+\frac{.316G_1+.125G_2}{U},
\]
with the last summand omitted when there is no upper endpoint. The respective results are above $.0258,.0266,.0327,.0441,.0412$. Use $\log(N/3)<.657l(N)$ in the first two rows since $l(N)\le30$. In the others $\log(N/3)\le.6932l(N)$ suffices with common lower score $.031$. Indeed $6(2.71828)^2(.0258)>4(.657)^3$ and $6(2.71828)^2(.031)>4(.6932)^3$. Thus one can cover the entire range using just the five rows.

All integrations, truth-value cases, bounded lists and sign qualifications are unchanged from O and the extension. The [rational replay](../checks/lower.py) includes these estimates after the two-row calculation. Its [transcript](../checks/lower.out) uses zero in the upper-endpoint column for the unbounded last row.

