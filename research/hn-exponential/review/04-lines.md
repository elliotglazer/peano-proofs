# Independent review of the transfer from agreement to spatial derivatives

**Conclusion.** I find the transfer valid, including at the highest derivative in odd dimensions. Lemmas 19–24 imply the claimed quantitative agreement bound. The twenty individual bounds also pass an independent exact calculation. I found no mathematical defect requiring a change to the statements. Two optional changes below shorten the proof and make uniformity explicit.

**Scope.** I reviewed §§10.1–10.6 of *Finite six-chromatic unit-distance graphs in the plane and exponential bounds in higher dimensions*, with particular attention to Lemmas 19–20 and Proposition 26. I checked the interface with Theorem 1 of [IS] against the version in release v1.17.0. I take that theorem as an input. This review does not certify its internal proof, the earlier planar construction, or a formalization in arithmetic.

File | SHA-256
--- | ---
`double.tex` | `6a71921dbd605ea93b79f211c231714f20e6c1410329afccd03f13c21e895062`
`notes/coefficients.json` | `33eb4c0be7459bb35afc9ca468e7a61f2a7fe88a11bec16fc198f0cf810c349c`
`04-check.py` | `c07a2561ba2103eb09a59bddabfe906270298bcee6bd61c49bacfdc080ba6e88`

## Lemma 19, lines 946–961

The bad-set estimate counts time with multiplicity. If $y+sv$ belongs to the bad set, the occupied length in $[s,r]$ is less than $\alpha r$ since that interval lies in $[s,s+r]$. Such occupied parameters have total length at most $\alpha r$. Integrating in $y$ with probability Haar measure gives $|B|\le\alpha$. This works for a segment that wraps around the torus many times, lies on a cell face, or has irrational direction. No ergodic assertion or lower bound on the density of a connected piece of the class is used.

Here is a simpler proof that also handles the issue of testing the density cutoff in §10.4. For each $y$ put $f(s)=h(y+sv)$, $I=\{s\in[0,r]:y+sv\in E\}$ and $A=r^{-1}\int_I|f|$. If $|I|<\alpha r$, Cauchy–Schwarz bounds $r^{-1}\int_I|f^{(\ell)}|$ by $\sqrt{\alpha}(r^{-1}\int_0^r |f^{(\ell)}|^2)^{1/2}$. Otherwise, on at least $\alpha r/2$ of $I$ one has $|f|\le2A/\alpha$. This includes $A=0$ by vanishing almost everywhere on $I$. Choose $\ell+1$ such points separated by $\sigma=\alpha r/(4(\ell+1))$. At most $\ell$ previous choices exclude length at most $2\ell\sigma<\alpha r/2$.

At the point supplied by Rolle's theorem, the derivative is bounded by

$$
\frac{2A}{\alpha}\ell!\,\sigma^{-\ell}
\sum_{i=0}^{\ell}\frac{1}{i!(\ell-i)!}
=\frac{2A}{\alpha}(2/\sigma)^\ell .
$$

For $\ell=0$ use the chosen point. Adding $\int_0^r|f^{(\ell+1)}|$ bounds the derivative at **every** point of this segment. In both cases,

$$
\frac1r\int_I |f^{(\ell)}|
\le \frac{2A}{\alpha}(2/\sigma)^\ell
+\sqrt\alpha\left(\frac1r\int_0^r|f^{(\ell)}|^2\right)^{1/2}
+\int_0^r|f^{(\ell+1)}| .
$$

Integrate this common inequality in $y$ and use translation invariance and Cauchy–Schwarz. The result is exactly Lemma 19. The integrated expressions contain neither the interpolation points nor an indicator for the cutoff condition. This proof uses only finite segments and allows a disconnected class of arbitrarily fine mesh.

## Lemma 20, lines 963–1019

On periods $T_i$, write $\xi_i=2\pi n_i/T_i$. Thus the angular multiplier $\phi(s)$ equals $\Omega_D(s/(2\pi))$ in the earlier convention. The projection onto $|\xi|\le N$ is finite and symmetric, so $g_N$ is real. Only the unprojected $g$ is used for the identity $\|g\|_{1,E}=\eta$. In particular no positivity of the sharp Fourier projection is assumed.

With $s=|\xi|$, the $2j$th directional multiplier averages to $(-1)^jc_j s^{2j}$. This proves the full power of the Laplacian, including all mixed partials. For the norm estimate the relevant moment is $c_a$, since squaring the $a$th multiplier gives angular power $2a$. The unit-circle coefficient bound for $J_\nu$, together with $2^\nu\nu!\le\nu^\nu$, gives $|\phi(s)|\le\min(1,(\nu/s)^\nu)$ for $s>0$. Consequently

$$
\mathbb E_v\|\partial_v^a g_N\|_2^2
\le c_a\nu^{2a}\rho,\qquad 0\le a\le\nu .
$$

The last derivative needed is $2m+1=\nu$. No derivative of the indicator or pointwise derivative of its unprojected spherical average is needed. A further useful consequence is the uniform estimate

$$
\big|\|g_N\|_{1,E}-\eta\big|
\le \sqrt\rho\,\|g_N-g\|_2
\le \rho(\nu/N)^\nu .
$$

This gives an optional finite replacement for the limit at line 1018. For example $N=\nu\,2^{6D^2}$ makes this error at most $2^{-6D^2}$ independently of the cell size, periods and colouring. The number of modes can still depend on the periods.

I checked the loss from averaging directions. Cancelling factors in the moment products gives

$$
\frac{c_{2j}}{c_j^2}\le
\frac{\binom{4j}{2j}}{\binom{2j}j}\le 4^j .
$$

Thus $|p_j|\le\binom mj\nu^{-2j}$ gives the second sum in line 1008 at most $3^m$. For the first, $mD/\nu^2=1-\nu^{-2}<1$ gives an upper bound $e<4$. The base in Lemma 19 is at most $8\nu^2 2^{9D}\le2^{10D}$. The lower bound for the pairing follows from the retained zero mode and the bound $-B$ on every other multiplier, including zero for the omitted modes. Here $B\ge0$ follows even without adding a hypothesis, since $P(s^2)\phi(s)=O(1/s)$ at infinity. Also $B\le15/(16k)\le15\rho/16$.

If $\eta\le2^{-6D^2}$, the finite choice above makes the two terms in the cost estimate at most $2^{-D^2+6D+4}$ and $2^{1-5D/2}$. Each is strictly below $2^{-2D-5}$ already at $D=16$ and throughout the claimed range. Their sum contradicts the lower bound $2^{-2D-4}$. Total agreement dominates this one class's contribution.

## Root placement and the rational graph, lines 1021–1212

* In Lemma 21 the change $V=\sqrt p\,Y$ gives $V_w=Y'/\sqrt p+bV$ and $q=-b_w-b^2$. Hence $\int_{w_0}^w q\le b(w_0)=1/2$. The initial derivative comparison keeps both $Y$ and $Y'$ positive through $x_0$. The angle starts below $\pi/2-1/3$ at $w_0>1/4$, leaving $1/12$ to spare. Since $\partial_a I_a(s)=-\arccos(a/s)$, the change to $\nu$ costs less than this. Counting an endpoint zero by the floor is correct.
* In Lemma 22 the added cells have nonnegative midpoint error. The two innermost cells lose at least $4h^2$ and all outer pairs gain at most $4h^2/3$. A tie for nearest integer is the already excluded node case.
* In Lemma 23 the density formula gives half-tail mass $\sqrt3/\pi-1/3>3/14$. The sign of the derivative of $(t-x)w(t)-F(t)+F(x)$ yields the two possible peaks, including the endpoint cases $x=0,1/2$. Their bounds $3/4,9/8$ and the lower bound $3/7$ give the claimed variation. Exponentiating the sum of the midpoint error bound and half that variation gives the factor $(147/32)e^{5/6}$.
* At a Bessel zero $j_i\le2\nu$, the count yields $i-1/2<\nu(1-F(\nu/j_i))$, hence $r_i>\nu/j_i$. The motion of each changed root decreases its absolute paired factor on $[0,1/2]$. Extra capped roots can meet the endpoint $s=2\nu$ without changing the sign in the open interval. The central factor $x$ survives because $\nu-2m=1$. The oscillatory integral bound is $2h+8/(sh)\le6/\sqrt\nu$ before dividing by $\pi$. The resulting constant $2e^{11/6}(147/32)$ is below $60$.

Therefore $t_i=b_i^2$ lies in the required interval and $kB=15/16$ exactly. Strict agreement for each colouring gives the weak bound $\mu_k\ge1/u$ needed by [IS]. A common integer period is available by taking a common multiple. The denominator product counts the positive multiples of each $H_\ell$ below $M$, as in the lattice recurrence. The bound $m_k\ge31/(32u)>0$, padding by zeros, $27+\log_2 D+6D^2<7d^2$, and minimal vertex deletion give the stated graph conclusion.

## Proposition 26 and the critical order, lines 1247–1349

For $j=2h+1$, differentiating the plane wave gives the multiplier $-i(v\cdot\xi)\phi'(s)/s$ for $b_v$. Multiplication by $(i v\cdot\xi)^j$ and averaging over the **same** direction gives $(-1)^h c_{h+1}s^j\phi'(s)$. The zero mode vanishes. This checks the sign and the extra moment in the odd terms. Although $b_v$ is signed, $|b_v|\le g$ holds before projection and the discarded modes are charged separately.

The cut pairing uses $X^2=X$ and the integer inequality $Z(Z-1)\ge0$. Keeping $L$ at all frequencies preserves both its pairing bound $B\rho$ and positivity above $R$. Applying the integer inequality directly to a projected indicator would be unjustified. The energy estimate for $\phi,\phi'$ gives $M$ as stated because at $s=2\beta$ the energy is at most $4s^{2\beta}$.

In the first case every used $j$ satisfies $\beta-j/2\ge d/4$, which pays for the projected tail. At critical order, applying an undifferentiated tail bound alone would leave a constant after multiplication by $R^m$. The $N$ half-open bands are disjoint, and the mass used to choose one is that of $X$ itself. Therefore the choice works simultaneously for all $v$ and $j$, and $N^{-1/2}+C^{-m}\le2/C=1/(EA)$. The upper endpoint for the possible choices of $R$ is built into $u$. Neither branch assumes a rate of decay for the Fourier tail of a varying grid indicator. The estimate $4MU/E\le\delta/(2k)$ contradicts the required $\delta/k$.

The substitutions give $\log_2(EA)\le403+409m$, and the two choices of square cutoff satisfy the required inequality. The resulting logarithmic bounds $9852$, $5008$ and $2^{9822}$ in their respective cases allow the extra factor $dL_0/u<2^{32}$.

## Independent numerical certificate check

The accompanying `04-check.py` uses the rational data alone. It reads `bound` as the already normalized $B_0$, and the last entry of each cut as its weight in the displayed convention with factor $1/2$. It pads shorter coordinates with zeros. Stating these file conventions explicitly at line 1353 would remove a possible double normalization.

The checker constructs the basis using the Euler derivative $s\,d/ds$. For the $h$ basis it uses $h_{j+1}=(2j-s\,d/ds)h_j/\lambda$, which follows directly from the falling factorial coefficients. It checks the rational inequalities, including $F(0)$, the moment-weighted coefficient sum and the vanishing top coefficients. For continuum positivity it uses degree 88, nearest rounding in units $2^{-288}$ and a fresh residual bound on every interval. For $q=n/b$ it forms the integer coefficients of $b\,2^{288}\mathcal R$. Dividing their absolute sum by $\lfloor\sqrt{nb}\rfloor\max(1,c)$ and rounding upward gives a conservative error increment in these units. At $c=0$ the residual constant is checked to vanish.

For the tail, $\lambda_q(T)>0$ and $\lambda'_q\ge0$ imply the stated energy bound. The derivative error in the initial energy is bounded by $(2+\beta/T)E_q$ because $\sqrt q\le2$. On substituting $x=T/s$, the power $d-1-2m$ is either zero or one. The case of exponent zero requires the value at $x=0$ in the polynomial test. This endpoint is included.

For an independent positivity test, let $S_i$ be the prefix sums of the power coefficients. The polynomial equals $(1-t)\sum_{i<n} S_i t^i+S_n t^n$. Strictly positive prefix sums therefore suffice on $[0,1]$. The checker charges terms above degree 32 by their absolute sum on each finite interval and applies this test on dyadic subintervals. It applies the same test to the full tail polynomial from the energy inequality using rational upper bounds for square roots. The subdivision depths below belong to this alternative test. They do not measure the depth of the manuscript's Bernstein calculation.

CPython 3.14.7, standard library only. Run with the two indicated files at the following relative paths.

~~~text
python -I -B 04-check.py notes/coefficients.json
~~~

The run exited successfully and produced the following output.

~~~text
d  K  unit_intervals  max_depth  tail_depth
5 24 32 3 0
6 54 64 4 0
7 110 304 5 0
8 180 32 5 0
9 357 56 5 0
10 756 432 5 0
11 1501 928 5 0
12 2819 512 5 0
13 5616 472 9 0
14 13123 968 6 0
15 24547 704 6 0
16 44827 672 5 0
17 86558 1120 10 0
18 180289 424 7 2
19 340061 96 11 4
20 696407 248 7 0
21 1485502 1416 11 0
22 3042087 624 8 2
23 5790982 392 8 2
24 10515016 112 12 4
PASS 20 rows 9608 intervals and all tails
~~~
