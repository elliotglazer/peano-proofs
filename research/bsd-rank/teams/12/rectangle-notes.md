# Research notes on the short-pair and finite polynomial arguments

20 December 2026. This is a derivation log for `rectangle-degree.tex` and `rectangle-audit.tex`. The accompanying independent source audit and exact test record are in `rectangle-review.md`.

## Which signs are actually needed

For $I$ on the left and $J$ on the right, $A_{IJ}(y)$ is the overlap after shifting $I$ to the right by $y$. The lower inequality furnished by two signs is on $D_0$ and its sign is crucial. After restoring the weights separately one gets
\[
 64D_0(I,J)\ge 2|T(I,J)|-512-N.
\]
There is no replacement of a scalar signed measure by a positive measure here. The positive object is the averaging density. Its mass on $[0,1]$ multiplies the **same** designated directed value in every translated large interval. A narrow spike at a single translate defeats a naive maximum bound from an integral.

For the elliptic step, writing $H(z)=A(z)$ on the right edge gives $-\partial_z A=\mathcal B A$. With $P$ the lower Taylor polynomial, the error in $\mathcal B(H-P)+(H-P)'$ is $-(\mathcal B P+P')$. When integrating the negative derivative, $J(z)=u_m z^m+\cdots$ contributes $-m$ at degree $m-1$ after normalization. Thus $T+mA$ is the small quantity. Applying the angular convention $K_E=-T-T^\top$ reverses this sign once more. Confusing the scalar factor $1/2$ with the angular normalization leads to a wrong coefficient in the wave term.

## A shorter right-edge argument

The repeated Taylor translation in the original finite test loses sixteen degrees per step. A first attempt at eliminating this loss was to use only the zero of high order at three. On the rectangle extending to $\Re z=5/2$, the factor $(z-3)^{N+1}$ alone costs the ratio of distances to the *near* boundary. This is useless at height comparable with the width. The ratio $(z-3)/(z-2)$ fixes the left side, where its modulus is exactly one. On the other three sides it is slightly smaller than one. Dividing out the zero now introduces an exponential loss from the boundary.

Translate by $5/2$, write $\zeta=x+it$ and use a rectangle $0\le x\le R,\ |t|\le R$. On the three distant sides the logarithmic loss is at most $x/(R-1/2)^2$. Inside at $|\zeta+1/2|\le3R/4$ the gain is at least $16x/(9R^2)$. A linear exponential tilt between the two coefficients, $5\zeta/(4R^2)$, repairs the boundary and preserves gain at least $1/(8R^2)$ at every point with $x\ge1/4$. This makes the desired number of Taylor coefficients proportional to $R^2$ times a binary logarithm of the maximum modulus.

To justify division by the zero, a rational coefficient approximation with small nonzero prefix error is insufficient. First cut the Dirichlet series at an explicitly prescribed integer $M$ and take its own exact Taylor truncation $T_N$. Compute $(T_N-A_M)/(z-3)^{N+1}$ from the tails of finitely many exponential series. Its constant term is known. The tilted expression extends through three and is a uniform limit of polynomials on the rectangle with primitive recursive tails. All four integrals can now be evaluated on the boundary. The rational coefficients are compared with $T_N$ only after cancelling the known power. This avoids division by a value known just to be small.

The shorter height $Y/2$ is important for retaining the original coefficient radii. The old proof has a horizontal cost bounded by $2^{-32Y^2}e^{7x}$ for $x\le49T$. With the shortened height the exponent reserve is at least $512T^\#-499T$. The elementary logarithm estimate $\log 2\ge2/3$ alone would give $514.5T$ in this calculation. The first two terms of the expansion at $1/3$ suffice. No enlargement of the right-edge coefficient box or precision to $N^2$ is needed.

## Why a left cutoff of logarithmic size is available

A signed convolution at arguments at most $d$ only uses $p(u)$ for $u\le d$. The identity behind the finite average is
\[
 R=\int_{-\infty}^{d} p(u)(R-R_u)\,du+
       \int_J((\nu*p)*1_I)(x)\,dx+(1-w(d))R.
\]
Here $R_u=R_\nu(I+u,J)$ and $w'=p$, $w(-\infty)=0$. Dropping the last term would require the exact unit mass unavailable from a finite line integral. In the small exact atomic test, 301 of 600 examples detected the missing term. It costs at most $O(B_0C_\nu L)$ because the endpoint residue gives $|1-w(d)|\le B_0 e^{-4d}$.

Moving the longer interval by $u$ increases the directed span only by $(-u)_+$. The entire positive tail beyond $d$ gives zero for $R_u$ itself. On the negative side $k(-v)$ has a double exponential bound already in the scalar construction with $y=e^v$. A Gaussian would give a negative cutoff of order $\sqrt d$ by shifting its contour to the right through a distance of that order. To attain a logarithmic cutoff in the elliptic calculation one needs slower right growth of the multiplier as the contour moves, together with sufficient vertical decay.

For the polynomial, a tangent disk achieves the required savings on vertical growth. At height $t$ center at $3+R+it$ with $R=32+\lceil |t|\rceil$. The radius $R$ disk lies on the controlled right side, so the Taylor coefficients on that radius cost at most four each by a finite roots-of-unity average. At radius $2R$ use the coefficientwise growth hypothesis. Only the intermediate radius $R+8$ is needed. Splitting at degree $72R^2+12R\operatorname{len}(D)$ leaves a logarithmic bound linear in $R$ and $\operatorname{len}(D)$. A single coarse growth estimate on the entire outer disk would instead cost a quadratic in $R$ and could not be absorbed.

Now take the 2048th power of the normalized integral of $\exp((8+z)v-e^v)$. The exponent 8 keeps both sides of the contour strictly in its convergence region. Translation by one imaginary unit gives vertical decay $\exp(-2048|t|)$ up to a bounded factor. On the right, the elementary factorial estimate costs $\exp(O(c\log(c+8)))$ on the line of real part $c$. Thus above a negative displacement of size $O(\log d)$, moving to $c=d+3$ leaves $\exp(-cv/2)$ uniformly. The horizontal terms at height $d+1$ have enough additional decay to absorb the crude displacement variation $e^{2d/3}$. This is the reason for using the finite primitive and a separate contour bound at negative arguments. A global integrable continuation of the finite kernel is unnecessary.

## Fewer pair hypotheses

A tempting approach was to express the convolution of unequal intervals as a positive sum of equal-length triangles. For intervals with lengths $1$ and $1+r$ with $0<r<1/8$, this fails if all allowed triangles have length parameter at least one. Their outer endpoints must match the two endpoints of the trapezoid, since the slopes cannot change over its sloping sides. All such matched triangles have the same midpoint and cannot produce the required nonzero flat part.

Instead take a second primitive of the signed measure. The equal-length form is precisely a centered second difference. Subtracting the chord of $P(t)+Bt^2$ makes a strict interior maximum impossible whenever there is an admissible step in each direction. For a grid of spacing $h$, a finite approximate maximum with precision $\min(\xi/4,B/16)$ suffices. A continuum maximum principle or an attained optimal cut is unnecessary. With total length at least 33, choose a summand of the distance to the nearer endpoint as the step. Distances to the farther endpoint after either step are at least $33/2-9/8>15$. All grid lengths from 15 upward can be represented as sums of the prescribed equal lengths.

The representation uses seven potential increments $1/8$ for the first three binary positions and eight further increments using disjoint blocks of digits. Each increment is added to its own unit term. Every such term is itself an admissible test length. The number of allowed lengths is at most $2+8\cdot 2^{\lceil(H-3)/8\rceil}$. This avoids enumerating a separate length for every point on the endpoint grid. The chord argument applies once to the large complementary intervals in the positive average and once to both signs after the equal-length values are bounded. For the latter use the exact difference of two intervals with lengths between 17 and 18. Their combined length is large enough for the chord argument and their directed span increases by at most 17.

A separate improvement in the query count comes from estimating the displacement mass on $[0,F]$ directly by $O((1+F)e^{F/2})$, using $\sum_{n\le e^F} n^{-1/2}\le2e^{F/2}$. The exponential moment with exponent $2/3$ is still convenient for tails. Rounding inside the initial translated pair fixes every later mesh location on the same grid. No prime position need be compared for exact equality with an endpoint. The number of pairs so obtained is at most $e^{9d/16}$ times a fixed polynomial in $d+1$. I have no optimality claim for the exponent or the large polynomial factor.

## Order of choices and what remains separate

The signed test can be conducted at $L+W$ to reserve enough margin for changes in the prime measures. The selected profile always has supremum at most $4B/T$ and total mass at most $3/2$. Cost changes in the two quadratic forms are at most $(24+486)BW/T$, even with a different allowed level on every occupied cell. This estimate is uniform over all such changes after the list is selected.

For the joint finite comparison compute each candidate diameter and accuracy before choosing its threshold for the next smaller index. Include the threshold $2^{-20T_i}$ for the signed window. Enlarge the coefficient rectangle once using the maximum radius and precision across all candidates. Test a single polynomial there. The first successful coefficient then has all required lower-coefficient margins for the two calculations. This is useful when the chosen diameter includes the auxiliary opposite interval needed for the energy comparison. There is no assertion that this index remains constant as a new target error goes to zero.

The analytical estimates presume the numerical coefficient inequalities and two signs of short-pair comparisons. In particular they do not produce a simultaneous geometric realization, the price approximation for that realization, a matched old energy or growth itself. For a real admissible width, prescribing an auxiliary interval by primitive recursion requires a supplied rational lower bound on the slack, or a separate witness of the strict inequality.
