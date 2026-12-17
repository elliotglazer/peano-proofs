# Review 05 — Bessel zeros, rational lattices and finite witnesses

**Verdict — pass.** The argument gives the asserted induced graphs, including the strict size bounds and the exact chromatic numbers after deletion. The weighted lattice comparison alone suffices for these applications. The additional bounded-degree conclusion of the lattice theorem also survives a separate check. The strongest numerical step in the uniform argument uses the full allowance $kB=15/16$. There is strict slack in the estimate producing $B$.

## Version and scope

The inputs are identified by their SHA-256 digests.

| Source | SHA-256 |
| --- | --- |
| `double.tex` §§10.1–10.6 | `6a71921dbd605ea93b79f211c231714f20e6c1410329afccd03f13c21e895062` |
| `releases/v1.17.0/lattice.tex` Theorem 1 and its proof | `3669efd8ed5338096f9aa46083c9d17577486adfc773034c848fd72df36540d7` |
| `notes/witness.py` | `3adb895dcb5845a12b2e7085c383baefafa708e1592d675afe3f5facaaffd0b8` |
| `notes/coefficients.json` | `33eb4c0be7459bb35afc9ca468e7a61f2a7fe88a11bec16fc198f0cf810c349c` |

The review covers the mathematical implication from periodic agreement to the finite box, both sources of that agreement in §§10.1–10.6, and the specification of the box and the induced subgraph. I checked the numerical data directly. Provenance of the coefficient lists, the planar construction and §10.7 are outside this review. The uniformity assessment concerns the proof as mathematics, without a machine formalization of the proof in arithmetic.

## 1. Which side of the quantile contains a Bessel zero?

Let $D=4\lfloor d/4\rfloor\ge16$, $\nu=D/2-1$ and $m=(\nu-1)/2$. The spherical characteristic function at angular frequency $s$ is

$$
\phi(s)=2^\nu\nu!\,s^{-\nu}J_\nu(s).
$$

This follows by matching the even moments with the series. In the notation of the lattice paper $\phi(s)=\Omega_D(s/(2\pi))$. The change of frequency units has no effect on agreement at a displacement of length one.

The dangerous reversal would be to put a reciprocal zero *above* its assigned positive quantile. The one-sided phase bound in §10.3 rules this out. Here are the details of my check.

* Write $a=\sqrt{\nu^2-1/4}$ and $Y=\sqrt{x}J_\nu(x)$. The series gives the positive initial signs of $Y,Y'$ and $Y''=(a^2/x^2-1)Y$. Convexity preserves both signs to $a$. For $0\le h\le a^{1/3}$ use $Y''(a-h)\ge(2h/a)Y(a-h)$ and the tangent at $a$. Integration gives $(5/3)Y'(a)\ge a^{-1/3}Y(a)$.
* Set $t=\sqrt{x^2-a^2}$, $p=t/x$ and start the phase at $t_0=a^{2/3}$, so $x_0>\nu$. The constant frequency $p_0=p(x_0)$ has $p_0(x_0-a)<1/2$ and $Y'(a)/(p_0Y(a))\ge3/5>\tan(1/2)$. Its homogeneous solution has positive derivative up to $x_0$. The forcing $(p_0^2-p^2)Y$ has nonnegative contribution to the derivative via the cosine kernel up to any first zero. This excludes that zero and gives $Y'(x_0)>0$.
* With $w=I_a(x)=\int_a^x p(v)\,dv$ and $V=\sqrt p\,Y$, the transformed equation is $V_{ww}+(1+q)V=0$. Direct differentiation gives $b=p'/(2p^2)=a^2/(2t^3)$ and $q=-b_w-b^2=3a^2/(2t^4)+5a^4/(4t^6)>0$. Thus $\int_{w_0}^w q\le b(w_0)=1/2$. Also $dw=t^2dt/(t^2+a^2)$ gives $w_0\ge1/[3(1+a^{-2/3})]>1/4$, already at $\nu=7$.
* For the continuous angle of $V_w+iV$, the initial cotangent exceeds $1/2$, hence $\theta_0<\pi/2-1/3$. Since $\theta_w=1+q\sin^2\theta$, this implies $\theta(w)<w+\pi/2-1/12$. Differentiating $I_a(s)$ with respect to $a$ gives $-\arccos(a/s)$. Replacing $a$ by $\nu$ therefore costs at most $\pi/[8(\nu+a)]<1/12$ for $s\ge x_0$.

Consequently the count **including** an endpoint zero satisfies $N(s)<1/2+I_\nu(s)/\pi$ for $s\ge\nu$. Before $x_0$ there are no zeros. From $x_0$ onwards the count is the floor of $\theta/\pi$, because the initial angle is in the first quadrant and is strictly increasing.

For the mixture distribution $F$ in §10.3, substituting $t=\nu/v$ in its upper tail gives $\nu(1-F(\nu/s))=I_\nu(s)/\pi$ on $[\nu,2\nu]$. At the $i$th zero $j_i$ this is strictly greater than $i-1/2$. Since $1-F$ decreases, the midpoint quantile satisfying $\nu(1-F(r_i))=i-1/2$ obeys

$$
r_i>\nu/j_i\ge1/2.
$$

There are fewer than $m$ such zeros, since $\sqrt3/\pi-1/3<1/4$ and $1/2+\nu/4<m$. Put $b_i=\nu/j_i$ for these zeros and $b_i=\min(r_i,1/2)$ for the remaining indices. Simple sign changes agree on $(0,2\nu)$ for $J_\nu$ and $P(s^2)=\prod_i(1-b_i^2s^2/\nu^2)$. Extra factors vanishing exactly at $2\nu$ cause no sign problem. Thus $P(s^2)\phi(s)\ge0$ on $[0,2\nu]$. For $0\le x\le1/2$, every changed factor satisfies $|x^2-b_i^2|\le|x^2-r_i^2|$.

### Controlling the product after moving the roots

I checked the midpoint and variation estimates because a factor depending on $\nu$ here would destroy the claimed constant loss.

1. Scale the equal cells to unit length. After reflection the singularity has offset $0\le h<1/2$ from the closest integer, with a midpoint singularity handled separately by a zero product. Extending to opposite pairs of cells can only increase midpoint error by concavity on the added cells. The two central cells lose at least $4h^2$ relative to offset zero. All remaining cells can gain at most $\int_1^\infty -\ln(1-h^2/t^2)\,dt\le4h^2/3$. The error at zero is at most $2(1-\ln 2)+\sum_{j\ge1}1/(12j^2)<5/6$.
2. For $g(t)=(F(t)-F(x))/(t-x)$, use the continuous value at $x$. The density has central minimum $3/(2\pi)$, peak $2\sqrt3/\pi<9/8$ and half-unit tail mass $\sqrt3/\pi-1/3>3/14$. Thus $g\ge3/7$ even on segments reaching a tail, by averaging its initial portion. For $t\le0$ one has $g\le3/4$ by bounding the mass on $[0,r]$ by $3r/4$. For $r\le1/2$ use the increasing density and the full central average, for $1/2\le r\le2/3$ use $2/7+(r-1/2)9/8$, and thereafter use $1/2$.
3. The numerator of $g'$ has derivative $(t-x)F''(t)$ between breakpoints. It decreases on the left tail, increases from $-1/2$ to $0$, and decreases on the right tail. On $[0,1/2]$ the secant slope increases. There are at most two peaks, of heights at most $3/4$ and $9/8$. This gives $\operatorname{Var}(\ln g)\le2\ln(147/32)$. The absolute midpoint error of the sum relative to $\nu$ times the integral is at most half the variation, by integrating over each half-cell.
4. Writing $v=F(t)$ separates the singular term $\ln|v-F(x)|$ from $-\ln g(t)$. The log potential at $x\in[0,1/2]$ is $\int_1^2-\ln(2u)\,du=1-3\ln2$. Indeed $t=\cos\theta/u$ reduces each arcsine integral to the logarithmic sine integral by factoring a difference of cosines. The integrable endpoint singularities include $x=1/2$. These four checks give the product bound $(147/32)e^{5/6}\exp(\nu(1-3\ln2))$.

The central quantile is zero. Precisely one factor $x=\nu/s$ remains when extracting the powers of $s$ from $P(s^2)\phi(s)$ because $\nu-2m=1$. Thus the bound applies to $x\prod_i |x^2-b_i^2|$. On $s\ge2\nu$ remove angular radius $h=\nu^{-1/2}$ about $\arccos(\nu/s)$ from the cosine integral for $\pi J_\nu(s)$. The sine exceeds $1/2$ across this removed arc even at $\nu=7$. The phase derivative is monotone with magnitude at least $sh/2$ on each remaining piece. Integration by parts bounds the total by $2h+8/(sh)\le6/\sqrt\nu$. Using $\nu!\le e\sqrt\nu(\nu/e)^\nu$ from the trapezoidal bound for $\ln x$ now gives

$$
|P(s^2)\phi(s)|\le 2 e^{11/6}(147/32)\,2^{-2\nu}
<60\,2^{-2\nu}.
$$

## 2. A positive agreement gap at one distance

For the largest class $X=1_E$ write $\rho=\int X$, $g=X*\sigma_D$ and $\eta=\int Xg$. The line estimate needs no vacant annulus around a unit sphere. In a length-$r$ parameter interval the occupied points whose forward occupancy over length $r$ is less than $\alpha r$ lie in the last $\alpha r$ of occupied length. Integrating over initial points bounds their torus mass by $\alpha$. At each other occupied point at least $\alpha r/2$ of the interval is occupied with function size at most $2A/\alpha$, where $A$ is the forward mean of the absolute function times $X$. One can greedily choose $\ell+1$ parameters separated by $\alpha r/[4(\ell+1)]$. The divided-difference denominators contain $i!(\ell-i)!$ as well as the separation power. The resulting derivative bound has the stated base $8(\ell+1)/(\alpha r)$. Integration of the next derivative returns the estimate to the initial point. This also works for repeated visits along a periodic line, as occupation counts parameter length.

The series or unit-circle coefficient identity gives $|J_\nu|\le1$. From $2^\nu\nu!\le\nu^\nu$ at seven and by induction, $s^a|\phi(s)|\le\nu^a$ for $0\le a\le\nu$. For the finite frequency projection $g_N$ one may therefore take all directional derivatives through $2m+1=\nu$. With $c_j$ the even moment of order $2j$, the averaged squared derivative norm of order $a$ is at most $c_a\nu^{2a}$. The moment products give $c_j\ge D^{-j}$ and $c_{2j}/c_j^2\le\binom{4j}{2j}/\binom{2j}{j}\le4^j$. Writing $p_j$ for the polynomial coefficients gives the two sums in §10.2 bounded by $(1+D/\nu^2)^m<4$ and $3^m$, respectively.

Take $k=2^{D-8}$ and $B=60\,2^{-2\nu}$. Then $kB=15/16$. The zero mode contributes $\rho^2$, omitted modes contribute zero and the other multipliers are at least $-B$. The pairing is at least $\rho^2-B(\rho-\rho^2)\ge2^{-2D-4}$. In the line bound take $\alpha=2^{-6D}$ and $r=2^{-3D}/\nu$. Since $8\nu^2\le2^D$, the base is at most $2^{10D}$. Mean-square convergence gives $\|g_N\|_{1,E}\to\eta$. If $\eta\le2^{-6D^2}$, the limiting upper bound is at most

$$
2^{-D^2+6D+3}+2^{1-5D/2}<2^{-2D-4}.
$$

Each summand is smaller than half the required lower bound already at $D=16$, and the margins increase. This contradiction gives agreement greater than $1/u$ on every periodic grid for $u=2^{6D^2}$. Taking the infimum only gives $\mu_k\ge1/u$, which suffices.

## 3. The lattice comparison in Theorem 1

Use $n\ge5$ for lattice dimension. Write each length $s=\sqrt{a_s}/b$ with $1\le b\le B_*$ and $1\le a_s\le B_*^2$. This $B_*$ is independent of the Bessel estimate. Put $P_0=2^{160}n^5u^2$. The issue is a uniform comparison for **all** frequencies, including exact rational resonances.

### Integer sphere multiplier

For $R^2$ integral and $R\ge P_0^6$, let $S_R(\alpha)$ be the exponential sum on the integer sphere of radius $R$, $N_R=S_R(0)$, and $H_R$ the characteristic function of $\lfloor RY+V\rfloor$ for independent uniform sphere point $Y$ and uniform $V\in[0,1)^n$. Here the exponentials use $2\pi i$. There is at most one rational vector $z$ of least common denominator $t\le P_0$ within $P_0^2/R$ in maximum norm, since the separation is at least $P_0^{-2}$.

I checked the isolation of this candidate as follows.

* Orthogonality with the Gaussian weight contributes $e^{-\pi}$ on the sphere. At a reduced fraction $a/q$ with offset $h/R^2$ the linear Fourier expansion has Gaussian factor $\exp(-\pi R^2|m/q-\alpha|^2/w)$ with $w=1-2ih$ and normalized quadratic sums in each coordinate. Differencing two residues leaves only $q\mid2h'$ for their difference $h'$. The normalized sums have magnitude at most $\sqrt{2/q}$, exactly $1/\sqrt q$ for odd $q$.
* For $U=\lfloor R\rfloor$ the inner radii $1/(2qU)$ are disjoint up to endpoints by rational spacing. The outer radii $1/(qU)$ cover by pigeonholing $0,\theta,\ldots,U\theta$ modulo one. On the assigned pieces $q|w|/R\le5$. Half the Gaussian exponent bounds the one-coordinate sum by $2+\sqrt2q|w|/R\le10$. After scaling by $R^{2-n}$ and changing variable to $h$ the resulting integrand is bounded by $16^n q^{-n/2}|w|^{-n/2}$, with the other half-exponent still available.
* The integral of $|w|^{-n/2}$ is at most four, its tail beyond $P_0$ at most $2P_0^{1-n/2}$. The sum of $q^{1-n/2}$ is at most three with tail at most $2P_0^{2-n/2}$. Truncating and later completing the central product each cost at most $14\cdot16^n P_0^{2-n/2}$. The rectangle $q,|h|\le P_0$ falls inside the assigned inner arcs. Each noncentral term there gains at least the suppression $\exp(-\pi P_0^2/18)\le P_0^{2-n/2}$ from the unused exponent. Its aggregate cost is at most $12\cdot16^n P_0^{2-n/2}$. The three bounds sum to at most $2^{10n}P_0^{2-n/2}$.
* In the completed integral insert $\exp(-\pi h^2/H^2)$, take the Euclidean Gaussian transform and integrate first in $h$. In $v=|x|^2$ the kernel becomes $H\exp(-\pi H^2(v-1)^2)$ of limiting mass one at $v=1$. Absolute convergence on the original side permits removal of the cutoff. The central product is $\mathfrak S_R(z)c_n\Omega_n(R|\alpha-z|)$, with $c_n=e^{-\pi}(n/2)\operatorname{vol}(B^n)\ge n^{-n/2}$ by an inscribed cube. It is zero by convention if no candidate exists.
* At zero the arithmetic sum factors over the odd and dyadic parts by the Chinese remainder theorem. Both factors are real by conjugation. The odd remainder is bounded by $\tfrac12\int_2^\infty t^{-3/2}dt=1/\sqrt2$ by convexity. The term at two vanishes and the dyadic remainder is at most $1/(2^{3/2}-1)$. The product of the two lower bounds exceeds $1/10$. For $t\ge2$ only $q=jt$ occur, giving absolute sum at most $2^{5/2}t^{-3/2}\sum_{j\ge1}j^{-3/2}<18t^{-3/2}$.

Dividing the absolute error by $c_n$ gives at most $2^{320-70n}n^{10-2n}u^{4-n}\le2^{-30}/u$. In particular $N_R\ge c_nR^{n-2}/16\ge2^{53}u^4$. In normalizing, multiply the proposed discrepancy by $\mathfrak S_R(0)$ and use $|S_R(\alpha)/N_R|\le1$ on the denominator error. This costs at most $20\cdot2^{-30}/u$, even if the crude bound on the central multiplier exceeds one.

For integral $z$ the arithmetic factor is unchanged from zero. Rounding costs at most $2\pi nP_0^2/R$ after subtracting $z$. Otherwise every integer $m$ satisfies $R|\alpha-m|>P_0^2$. Linear interpolation of the exponential gives weights $\prod_j\operatorname{sinc}^2(\pi(\alpha_j-m_j))$ on the spherical multipliers at these shifted frequencies, with $\operatorname{sinc}(y)=\sin(y)/y$. The weights are nonnegative and sum to one by evaluation at the origin. The coordinate density has maximum at most $n$ and variation at most $2n$, so integration by parts bounds $|H_R|\le2n/P_0^2$. The resulting error is at most $1/(1024u)$ plus $180t^{-3/2}$ only for a nonintegral candidate.

### Why repeated rational resonances do not accumulate

Set $M=2^{20}u$, $H_\ell=2^{\lfloor5\ell/4\rfloor}$ and $C_\ell=\operatorname{lcm}(1,\ldots,2^\ell)$. Begin at $D_1=bP_0^6$ and multiply $D_j$ by every $C_\ell$ with $H_\ell\mid j$ to obtain $D_{j+1}$. Choosing $j$ uniformly, the exact law $\pi_s$ uses $R=sD_j$ and the integer sphere divided by $D_j$. The rounded law $\rho_s$ uses the same scale. All lie in $D_M^{-1}\mathbb Z^n$, and $R^2$ is integral.

Each character is exponential with some real frequency $\xi$ by choosing arguments on a basis. A nonintegral candidate at index $j$ obeys $\|\xi-D_jz_j\|_\infty\le P_0^2/s$. More than $H_\ell$ such indices of denominator at most $2^\ell$ would give a pair $j<j'$ separated by at least $H_\ell$. A multiple in $[j,j')$ forces $D_{j'}z_{j'}\in D_j\mathbb Z^n$. Yet $D_jz_j$ has distance at least $D_j/P_0>2P_0^2/s$ from that lattice. The dyadic average error is therefore bounded by

$$
\frac1{1024u}+\frac{512}{M}\sum_{\ell\ge1}2^{-\ell/4}<\frac1{128u},
$$

since $180\cdot2^{3/2}<512$ and the series sums to less than six. This rules out a character chosen adversarially *after* the denominator chain is fixed.

### From characters to labels

Let $r=2^{52}u^4$, $\zeta=1/(256r)$, $T=128nuB_*$, $Q=D_M$ and $A=nTQ/\zeta$. Use the entire box $W=Q^{-1}\{-A,\ldots,A\}^n$. Under uniform translation in $W$ any required step loses mass at most $nTQ/(2A+1)\le\zeta$ by a union bound over coordinates. This applies both to exact displacements and to every table offset.

For a labelling let $K(w)$ count agreeing pairs $(x,x+w)$ in $W$ divided by $|W|$. Reducing lattice coordinates modulo an integer exceeding twice every test and difference coordinate in absolute value preserves the needed equalities. Fourier expansion on this finite torus expresses $K$ on all tests as a mixture of characters with nonnegative weights summing to one, the summed squared Fourier coefficients of the normalized label indicators. Thus the exact and rounded averages differ by less than $1/(128u)$ independently of the number of labels. For joint labels the corresponding outer products are positive semidefinite of total trace one, giving the same comparison in trace norm.

Pick the scale and a uniform base point in $W$. Give table index $I$ its translated label at offset $I/D_j$ if present and any label otherwise. The second index before period reduction is $I+\lfloor sD_jY+V\rfloor$. Wrapping costs at most $s\mathbb E\|Y\|_1/T\le1/(128u)$ since each rounded coordinate has fixed weak sign and the correct mean. On unwrapped pairs the probability either translated endpoint is absent is at most $2\zeta$. With both present, translation to the first endpoint is injective, so agreement is bounded by $K$ of the rounded step. Consequently the weighted infimum satisfies

$$
\mu_{k,\lambda}
\le \sum_s\lambda_s\mathbb E_{\pi_s}K+\frac2{128u}+2\zeta
\le m_k\Big(\sum_s\lambda_s w_s\Big)+\frac1{32u}
$$

in the second inequality for a minimizing labelling. Indeed the raw exact masses are $q_s\in[1-\zeta,1]$, so their normalization can only increase agreement. The same table distribution works for every $s$. For the full matrix version, missing mass costs $4\zeta$, wrapping costs twice its probability, and normalization costs at most $\zeta$. The total $3/(128u)+5\zeta$ is still below $1/(32u)$. Conversely a common random rotation and translation of $W$ in any periodic table gives the table expectation on every edge of the prescribed length. This proves the other inequality.

### The separate degree assertion

I checked the matching argument used in Theorem 1, including the partition-function estimate from §7.1 of *Labelled Fourier certificates and finite Euclidean obstructions* and the specialization in §8.1 of *Reflection parity and the size of finite unit-distance graphs*. Here is a derivation to isolate its hypotheses.

Take the unnormalized mixture matrix $A_{xy}=\sum_s\lambda_s\pi_s(y-x)$ of order $h$. It has row sums at most one, mean $q\ge1-\zeta$, entries at most $\eta_0=1/(2r)$ and zero diagonal. The direct comparison above gives raw agreement greater than $\alpha=123/(128u)$ when $\mu_{k,\lambda}\ge1/u$. Independent uniform labels on a sufficiently fine grid of period exceeding twice the largest length give $\mu_{k,\lambda}\le1/k$, hence $k\le u$.

For the sum $Z_A(z)$ of weights $\prod_{ij\in M}zA_{ij}$ over matchings, put $f(y)=-\ln p-(1-p)/2$ where $p+yp^2=1$ and $p>0$. Then

$$
q f(z)-z\eta_0/8\le h^{-1}\ln Z_A(z)\le f(zq)+z\eta_0/8.
$$

To verify this, two independent weighted matchings give uncovered indicators $X_i,X'_i$. Switching the alternating path at $i$ cancels the covariance contributions of endpoints on other paths. Only one opposite endpoint remains, giving $\sum_{j\ne i}|\operatorname{Cov}(X_i,X_j)|\le p_i(1-p_i)$ for $p_i=\mathbb E X_i$. Edge insertion gives $|p_i+zp_i\sum_j A_{ij}p_j-1|\le z\eta_0/4$. The exact equations for $b_i$ with zero residual are the stationary equations of

$$
\sum_i(e^{v_i}-1-v_i)+z\sum_{i<j}A_{ij}e^{v_i+v_j},\qquad v_i=\ln b_i.
$$

The log-coordinate iteration $v_i\gets-\ln(1+z\sum_jA_{ij}e^{v_j})$ contracts on $[-\ln(1+z),0]^h$ by at most $z/(1+z)$. Subtract the equations and sum with signs of $p_i-b_i$. Edge terms are nonnegative after pairing the two endpoints, giving $\sum|p_i-b_i|\le hz\eta_0/4$. Derivatives of the log partition function and the minimum differ by at most this last bound divided by $2z$. Integrate from zero. A constant vector bounds the minimum above by $hf(zq)$, while averaging the two endpoint potentials at their midpoint bounds it below by $hqf(z)$ using nonnegative row deficits.

Use $D_1'=2u\lceil\log_2\max(4,k)\rceil$ independent matchings, $\epsilon=1/(256u)$, $z=4096/\epsilon^3$, and $\beta_0=1/(16u)$. Discount previously undrawn agreeing edges by $e^{-3}$. The new mean row sum is at most $q_*=1-(1-e^{-3})\alpha+\epsilon/4$, since $D_1'/(2r)\le\epsilon/4$. For $Y$ newly drawn agreeing edges, the conditional expectation of $e^{-3Y}$ is the ratio of discounted and original partition functions. Using $0\le2f(y)\le y$ and $0\le2f(y)-\ln y+1\le3/\sqrt y$ for $y\ge4$ gives

$$
\frac2h\ln\mathbb E(e^{-3Y}\mid\text{past})
\le\ln q_*+\frac3{\sqrt{zq_*}}+\frac zr
<\ln(q_*+3\epsilon/4).
$$

Indeed $zq_*\ge1024/\epsilon^2$, $z/r=\epsilon/256$ and $q_*+3\epsilon/4<1$. The coefficient $(19/20)(123/128)-1/256-3/16$ exceeds $\ln2$. Iterating and applying Markov gives probability less than $k^{-h}$ of at most $\beta_0 h D_1'/2$ agreeing edges for a fixed labelling. Union bounding over all labellings works even with repeated draws, since only first occurrences were counted. The union has at most $hD_1'/2$ edges and the required degree. The induced-graph application below is independent of this argument.

## 4. Recovering the exact box and its bit bounds

There are $\lfloor(M-1)/H_\ell\rfloor$ positive multiples of $H_\ell$ below $M$. Therefore the final denominator and numerator radius are exactly

$$
Q=bP_0^6\prod_{H_\ell<M}C_\ell^{\lfloor(M-1)/H_\ell\rfloor},
\qquad A=2^{67}n^2u^5 B_* Q .
$$

Only $\ell\ge1$ occur, with $2^\ell\le H_\ell$. For $v=2^{\ell-1}$ one has $C_\ell\mid C_{\ell-1}\binom{2v}{v}$ by prime-power valuations, since any new highest power lies in $(v,2v]$. This gives $\log_2 C_\ell\le2\cdot2^\ell$. Even doubling this estimate, the increment in $\log_2 Q$ is at most $8M\sum_{\ell\ge1}2^{-\ell/4}<48M$. Hence

$$
\begin{aligned}
\log_2(2A+1)
&\le 1029+32\log_2 n+17\log_2 u+2\log_2 B_*+48\cdot 2^{20}u\\
&\le L=2^{26}u+32\lceil\log_2 n\rceil+2\lceil\log_2 B_*\rceil .
\end{aligned}
$$

The leftover coefficient of $u$ is $2^{24}$, sufficient even at $u=1$. The common coordinate denominator and absolute numerators are bounded by $2^L$, the order by $2^{nL}$. The common edge probability denominator also follows. Clear the raw entries using $M\prod_j N_{sD_j}$. The total cleared mass is at most $|W|M\prod_j N_{sD_j}\le2^{(M+2)nL}$ because each sphere has at most $(2B_*Q+1)^n\le2^{nL}$ points. The probability of an unordered pair has twice its cleared entry over that total.

In the uniform application $b=B_*=1$, $n=D$, $u=2^{6D^2}$. Then

$$
DL<D\,2^{27+6D^2}<2^{7d^2}
$$

because $27+\log_2 D<D^2$ for $D\ge16$. The weighted minimum is at least $31/(32u)>0$. The full induced graph consequently has chromatic number at least $k+1$. Include *every* pair of distinct integer vectors at squared distance $Q^2$, divide coordinates by $Q$ and append $d-D$ zeros. This exactly preserves adjacency. Delete the first vertex in lexicographic order whose removal still leaves no $k$-colouring, restarting after each deletion. Termination follows from decreasing order. At termination every one-vertex deletion is $k$-colourable, so restoring one vertex in a fresh colour proves equality $k+1$. In particular $k=2^{D-8}\ge2^{d-11}$ even when $d-D=3$.

The constant instructions in `witness.py` agree with this calculation. Only the lower bound is asserted for the full box. No coordinates depend on locating an actual Bessel zero. No numerical enumeration of the full graphs is needed for these claims.

## 5. The twenty individual thresholds

### Transfer

For a cut the paired response is the average of $Z(Z-1)/2$ with $Z$ integral. This includes diagonal terms and either sign of $Z$. Hence the pairing for $L$ is at most $B\rho$. At angular frequency $\xi$, $s=|\xi|>0$, the first moment $b_v$ has multiplier $-i(v\cdot\xi/s)\phi'(s)$. Differentiating in the centre and averaging $v$ gives precisely the signs and moments in §10.5 for both parities. At zero all positive derivative orders vanish.

For $\beta=(d-1)/2$ the transformed function $Y=s^\beta\phi$ has coefficient $Q=1-\beta(\beta-1)/s^2$. Differentiating $Y^2+Y'^2/Q$ gives $-Q'Y'^2/Q^2\le0$ where $Q>0$. At $2\beta$ the bounds $Q\ge3/4$, $|Y|\le(2\beta)^\beta$, $|Y'|\le(3/2)(2\beta)^\beta$ give the asserted joint decay with $M=3(d-1)^\beta$ or larger. Thus $L$ alone is positive above $\Lambda$, so dropping only the derivative terms there preserves the lower bound and yields the required $\delta/k$ on the pairing.

Put $m=\lfloor\beta\rfloor$. With the parameters of §10.5 the line bound has error $2M/E$ and main coefficient $A R^{\gamma j}$. In the first case $\gamma=1/2$ and each active $j\le\beta-1/2$ gives $\beta-j/2\ge d/4$. This bounds the discarded tail contribution by $M/E$. In the critical case $\gamma=1$, $\beta=m$. Some band $(R,CR]$ among the $C^2$ disjoint bands has spectral mass at most $C^{-2}$. The class spectrum is common to every direction. The norm after discarding that and higher bands is at most $MR^{-m}(C^{-1}+C^{-m})\le MR^{-m}/(EA)$. The discarded contribution is again at most $M/E$. If $\eta\le1/u$, the remaining main term is at most $1/E$. Summing gives $4MU/E\le\delta/(2k)$, contradicting the lower bound.

For the table the chosen $M=2^{54}, U=2,\Lambda=2^{100}, E=2^{134}$ suffice by the scalar bounds. The noncritical rows use square roots of $R$ equal to $2^{450}$ or $2^{512}$. They give $\log_2 u\le9852$. In the critical rows $C\le2^{4903}$ and $\log_2 u\le4902+11(100+4903\cdot2^{9806})<2^{9822}$. One can replace each $u$ by the corresponding larger integer printed in the recipe, since this weakens the agreement premise. The lattice theorem applies afresh at that integer without any nesting assumption between boxes. For $5\le d\le24$ the exponent $dL_0<2^{32}u$ gives the strict double and triple exponential bounds of §10.5.

### Independent calculation

The companion [checker](05-lattice.py) and [output](05-lattice.txt) reproduce the numerical conclusions using only standard Python. The output records the invocation, version, digests and results for each row. The checker reads the frozen rational data and compares the varying fields of the frozen witness formatter to its own expectations. It does not call any supplied inequality checker.

* For each table threshold $K$ it checks $(K-1)B_0<1\le K B_0$, so equality on the upper side is handled correctly. It constructs the ordered cuts including diagonals, verifies integer weights on sites and nonnegative rational cut weights, and clears all denominators. The Euler operator $\mathcal E=s\,d/ds$ gives $h_{r+1}=(2r-\mathcal E)h_r/\lambda$ from the falling-factorial series. It also gives $\phi_{a-2}=(1+\mathcal E/(a-2))\phi_a$. On $s^j\phi'$ the derivative identity gives $\mathcal E(s^j\phi')=(j-d+1)s^j\phi'-s^{j+1}\phi$. These formulas yield the coefficients and all rational tests directly.
* For $f_q=\phi(\sqrt q\,s)$ the calculation constructs degree-72 polynomials with nearest rounding on a $2^{-288}$ grid. It computes the full residual $(c+t)p''+(d-1)p'+q(c+t)p$. For $e=f_q-p$, the growth of $\sqrt{e^2+e'^2/q}$ is bounded by the integrated absolute residual divided by $(c+t)\sqrt q$ with the divisor inside the integral. The code bounds each residual monomial of degree $j$ separately using $1/[c(j+1)]$ at $c>0$ and $1/j$ at $c=0$, where the residual constant vanishes. All error ceilings round upwards.
* After subtracting the propagated errors, the checker tests polynomial positivity by transforming a dyadic interval to $[-1,1]$. An odd monomial costs at most the absolute coefficient, and an even one costs only its negative part. The change $x\mapsto(x\pm1)/2$ is cleared by a positive power of two at each split. Omitted higher powers on $[0,1]$ are paid for by summing their negative parts. Failure of this shortcut restores the full polynomial.
* On the infinite tail the energy with coefficient $q-\beta(\beta-1)/s^2$ is decreasing, and all those coefficients are positive at the cutoffs. The derivative error is at most $2E_q$ since $q\le4$. An integer square-root ceiling bounds the endpoint energy in the same fixed units. The checker verifies $Z>0$ before squaring, keeps the signed combination $P-\beta Q/s$, and checks the resulting polynomial over the entire $0\le T/s\le1$ by the same centered test.

All **9,608 bounded intervals and 20 tails passed**. The maximum subdivision depths were 10 and 9 respectively in this calculation. The rational and size tests passed for all twenty rows. Additional checks compare the denominator recurrence and compressed product for $1\le M\le2048$ and the varying uniform recipe fields for $16\le d\le1024$. The general identities follow from the proofs above.

## 6. Uniformity and remaining limits

The proof never needs a choice of a limiting colouring. Finite torus reduction suffices for the lattice comparison. Grid translation error is bounded by the sum of the coordinate boundary strips, which gives mean-square approximation by product Fejér means with a modulus for each finite grid. Sphere averaging contracts that error. The line occupancy argument can integrate in the line parameter first, with the occupied part a finite union of intervals. The Gaussian tails and rational arc estimates in Section 3 above are explicit for variable dimension. The Bessel series and its derivatives have geometric tail bounds on bounded intervals after a finite cutoff. The increasing phase has derivative at least one, and equality of a crossing with the right endpoint can be decided by arithmetical comprehension. In the log potential, truncation at distance $\delta$ costs at most $9\delta/4$ for the mixture by the density bound, and the individual arcsine masses on intervals of length $2r$ are uniformly $O(\sqrt r)$ by endpoint integration.

These estimates support the stated uniform interpretation in $\mathsf{ACA}_0$. In the graph assertion itself the dimension, bounds, product, adjacency, exhaustive labelling test and deletions can all be coded arithmetically. The descent to PA uses the stated arithmetical conservation theorem. The check here establishes a finite specification and mathematical proof. It does not claim practical enumeration or a formal proof object.
