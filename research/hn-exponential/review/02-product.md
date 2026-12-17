# Review 2. Logarithmic quadrature and the prescribed Bessel roots

**Version 1, 17 December 2026.** The text reviewed is *Finite six-chromatic unit-distance graphs in the plane and exponential bounds in higher dimensions*, `double.tex`, SHA-256 `6a71921dbd605ea93b79f211c231714f20e6c1410329afccd03f13c21e895062`. The scope is §§10.1–10.6, with particular attention to Lemmas 22–24. The final section records an independent integer calculation from the coefficient table.

**Finding.** I find the argument for Corollary 18 and Theorem 25 sound, subject to the cited lattice theorem. The bound in Lemma 24 survives the endpoints of the mixture, the one-sided zero count, and coincident clipped roots. All twenty scalar inequalities pass an independent check. No change to the stated thresholds is necessary. Section 5 below gives a separate strengthening that would permit a fourfold increase in the uniform chromatic threshold. I have checked the application of the cited lattice theorem, taking the theorem itself as an input. This review does not certify §§1–9, §10.7, historical priority, or a formalization in a proof assistant.

## 1. From agreement to derivatives

Write $\rho=|E|$, $X=1_E$ and $g=X*\sigma_D$. The key point in Lemma 19 is the direction of the density test. On a line segment of length $r$ starting at $y$, a bad point $y+sv$ in $E$ has less than $\alpha r$ of occupied length left **on that segment**, since $[s,r]\subseteq [s,s+r]$. The occupied parameters with that property have measure at most $\alpha r$, even if the line winds around the torus. Integration over $y$ gives the claimed exceptional measure. On the complementary set Markov's inequality leaves at least $\alpha r/2$ of admissible length. When $A(x)=0$, the same conclusion follows from vanishing almost everywhere on the occupied part. After $\ell$ choices the excluded length is at most $2\ell\sigma<\alpha r/2$. The sum of inverse divided-difference denominators is at most $2^\ell/(\ell!\sigma^\ell)$. Interpolation, the fundamental theorem of calculus, and translation invariance give precisely the three terms in Lemma 19. This also works for $\ell=0$.

For Lemma 20 the moment formula gives
$$
\frac{c_{2j}}{c_j^2}
=\prod_{i=0}^{j-1}\frac{2j+2i+1}{2i+1}\frac{D+2i}{D+2j+2i}
\le \frac{\binom{4j}{2j}}{\binom{2j}{j}}\le 4^j .
$$
Indeed the numerator binomial is the sum of squares of row $2j$ of Pascal's triangle. The spherical series gives $\phi(s)=2^\nu\nu!s^{-\nu}J_\nu(s)$ with the continuous value $1$ at zero. For $s\ge\nu$ the unit-circle integral and $2^\nu\nu!\le\nu^\nu$ prove $s^a|\phi(s)|\le\nu^a$ for $0\le a\le\nu$. Below $\nu$ the average itself suffices. The last derivative needed has order $2m+1=\nu$.

In the first coefficient bound one may use $mD/\nu^2=1-\nu^{-2}$ and $c_j\ge D^{-j}$. In the second the factor $2^j$ from the moment ratio converts the binomial sum to $3^m$. Thus the cost in Lemma 20 is valid. The zero Fourier mode contributes $\rho^2$. Every other mode, including an omitted mode of multiplier zero, has multiplier at least $-15/(16k)$, so the pairing is at least $\rho^2/16$. This reasoning also avoids any implicit sign assumption on $B$. The projected averages converge in $L^2$, hence in $L^1(E)$, to $g\ge0$. If $\eta=\int_E g\le 2^{-6D^2}$, the two limiting costs are bounded by $2^{-D^2+6D+3}$ and $2^{1-5D/2}$, respectively. Each is strictly below $2^{-2D-5}$ for $D\ge16$.

## 2. Counting the zeros

For $a^2=\nu^2-1/4$ and $Y=\sqrt s\,J_\nu(s)$ the turning-point equation is $Y''+(1-a^2/s^2)Y=0$. The initial power series, followed by convexity, makes $Y,Y'$ positive through $a$. Integrating the tangent lower bound in the text gives
$$
Y'(a)\ge a^{-1/3}Y(a)-\tfrac23Y'(a).
$$
For $s_0^2=a^2+a^{4/3}$ and $p=\sqrt{1-a^2/s^2}$ we have $p_0(s_0-a)<1/2$ and $Y'(a)/(p_0Y(a))\ge3/5$. The comparison solution of constant frequency $p_0$ has positive derivative, since $\tan(1/2)\le4/7$. Until a first zero the correction has nonnegative derivative by the cosine kernel. This rules out a first zero through $s_0>\nu$.

I obtain, with $t=\sqrt{s^2-a^2}$, $dw=p\,ds$ and $V=\sqrt p\,Y$,
$$
b=\frac{p'}{2p^2}=\frac{a^2}{2t^3},\qquad
V_{ww}+(1-b_w-b^2)V=0,\qquad
-b_w-b^2=\frac{3a^2}{2t^4}+\frac{5a^4}{4t^6}.
$$
Consequently $q=-b_w-b^2$ is positive and $\int_{w_0}^w q\le b(w_0)=1/2$. Also $w_0\ge 1/(3+3a^{-2/3})>1/4$ already for $\nu=7$. With the continuous angle starting in the first quadrant, $\cot\theta_0>1/2$ gives $\theta_0<\pi/2-1/3$. The phase derivative $1+q\sin^2\theta$ yields $\theta<w+\pi/2-1/12$. Differentiating $I_a(s)=t-a\arccos(a/s)$ in $a$ gives $-\arccos(a/s)$, so replacing $a$ by $\nu$ costs at most $\pi/[8(\nu+a)]<1/12$. The increasing phase counts an endpoint zero by the floor function. The absence of zeros through $s_0$ handles the initial range. This proves the strict inequality of Lemma 21 with exactly the orientation needed below.

## 3. The logarithmic quadrature

### 3.1. Singular term

Rescale the midpoint error to cells of length one. The scale terms cancel. A tie for the nearest integer to $nz$ puts the singularity at a midpoint, when the desired product vanishes. Otherwise translate by that integer and reflect to place the singularity at $h\in[0,1/2)$. Extending by whole cells to $[-N,N]$ increases or preserves the error by concavity on every added cell. For $z=0,1$ an added cell can meet the singularity at its endpoint. The logarithm is integrable there and the same midpoint inequality follows by a limit.

Relative to $h=0$ the two central cells change the error by
$$
\ln(1-4h^2)-(1-h)\ln(1-h)-(1+h)\ln(1+h)\le -4h^2.
$$
In an outer pair the midpoint change is nonpositive and the integral change costs at most the integral of $-\ln(1-h^2/t^2)$. Over all such pairs this is at most $4h^2/3$, using $h^2/t^2\le1/4$. Thus $h=0$ dominates. There the central cost is $2(1-\ln 2)$ and the remaining pairs cost at most $\sum_{j\ge1}1/(12j^2)<1/6$. This verifies Lemma 22.

There is a sharp version with an equally short last step. Put $R_j=\ln(j!)-(j+1/2)\ln j+j$. The error on $[-N,N]$ at zero is
$$
2\ln\frac{(2N)!}{4^N N!}-2N\ln N+2N
=\ln 2+2(R_{2N}-R_N)<\ln 2 .
$$
Indeed $R_{j+1}-R_j=1-(j+1/2)\int_j^{j+1}dt/t<0$ by strict convexity of the reciprocal. The midpoint remainder gives $0<R_j-R_{j+1}\le (j+1/2)/(12j^3)$. Hence $R_N-R_{2N}\to0$, and $n=2N,z=1/2$ shows sharpness.

### 3.2. Distribution and potential

For the mixture at scale $u$, substitute $t=\cos\theta/u$ with uniform $\theta\in[0,\pi]$. Integrating the density in $u$ gives the displayed $w$. In the central region the rationalized form is
$$
w(t)=\frac{3}{\pi(\sqrt{1-t^2}+\sqrt{1-4t^2})}.
$$
It includes $w(0)=3/(2\pi)$ and joins continuously to the outer density $\sqrt{1-t^2}/(\pi t^2)$ at $|t|=1/2$. It is strictly positive in the open support. Thus the quantile map is continuous and strictly increasing even though $w(\pm1)=0$.

For $0\le x\le1/2$ write $ux=\cos\psi$. In the two logarithms from the difference of cosines, reflecting the variable in the term containing $\theta-\psi$ joins the two integration intervals into one of length $\pi$ for $\ln|\sin|$, with the Jacobian $2$. This gives $\ln(2/u)-2\ln2=-\ln(2u)$ and then $1-3\ln2$ after averaging in $u$. The sine singularities remain integrable at $\psi=0$, which occurs at $u=2,x=1/2$. For the mixture the cost of an inner truncation at distance $\delta$ is at most $2\|w\|_\infty\delta\le9\delta/4$. At a fixed scale the square-root singularities give a uniform $O(\sqrt\delta)$ estimate. These facts justify the exchanges of integrals including the endpoint.

### 3.3. Variation of the secant slope

Let $A(r)=F(r)-1/2$ for $0\le r\le1$ and $g(t)=(F(t)-F(x))/(t-x)$ with the removable value $w(x)$. Direct integration gives
$$
\int_{1/2}^1 w=\sqrt3/\pi-1/3>3/14,\qquad
A(1/2)<2/7 .
$$
A segment from $x$ contains a central piece and possibly one initial piece of an outer tail, measured from $|t|=1/2$. The tail is decreasing outwards, so the average over its initial piece is at least the average over the full tail. Thus $3/7\le g\le9/8$. For $r\le1/2$, $A(r)/r\le 2A(1/2)<4/7$ for $r>0$. For $1/2\le r\le2/3$ the upper bound $2/7+(r-1/2)9/8$ is at most $3r/4$ by checking the two ends. For larger $r$ use $A(r)\le1/2$. Consequently $g(t)\le3/4$ for $t\le0$ by splitting at zero. At $t=x=0$ the direct value has this bound as well.

To check the number of oscillations, set $H(t)=(t-x)w(t)-F(t)+F(x)$. Away from $x$, $g'$ has the sign of $H$. This continuous function has derivative $(t-x)w'(t)$ in each smooth open piece. The following signs rule out extra extrema at the joins.

* $H(-1)=F(x)>0$, and $H(-1/2)<0$ since there $w>3/4\ge g$. On that interval $H$ strictly decreases.
* On $[-1/2,0]$ it increases to $H(0)=A(x)-xw(0)\ge0$, with equality only for $x=0$. The minimum of $g$ between its peaks therefore occurs in $[-1/2,0]$, possibly at zero.
* On $[0,1/2]$ the secant slopes increase because $F$ is convex there. This includes passage through $x$ by continuity.
* $H(1/2)\ge0$ and $H(1)=F(x)-1<0$. On $(1/2,1)$ it decreases. If $x=1/2$ the second maximum is the join itself.

Neither differentiability of $w$ at the joins nor a nonzero derivative of $F$ at the support endpoints is needed. For the peak values $p_1,p_2$ and intervening minimum $b$, the variation thus satisfies
$$
\exp\!\left(\tfrac12\operatorname{Var}\ln g\right)
=\frac{p_1p_2}{b\sqrt{g(-1)g(1)}}\le\frac{147}{32}.
$$
The factor $1/2$ is important. For a function of bounded variation the integrated deviation from the midpoint on each half-cell is at most its length times the variation there. After multiplying by $n$ and summing, this costs half the total variation. Composition with the increasing quantile map preserves it. Decomposing $\ln|x-t|$ as $\ln|F(x)-F(t)|-\ln g(t)$ gives Lemma 23 by the potential and Lemma 22. If $x$ is a quantile node the product is already zero.

A sharper value follows from the same extrema count. The segment defining $b$ is central, so $b\ge3/(2\pi)$. Also
$$
g(-1)g(1)=\frac{1/4-A(x)^2}{1-x^2}
\ge\frac{1/4-16x^2/49}{1-x^2}\ge\frac{11}{49}.
$$
The last expression before the constant decreases with $x^2$. Keeping the original upper bounds on the peaks gives
$$
\exp\!\left(\tfrac12\operatorname{Var}\ln g\right)\le \frac{63\pi}{16\sqrt{11}} .
$$

## 4. Moving the roots and estimating the multiplier

On $[\nu,2\nu]$ the outer density gives
$$
\nu(1-F(\nu/s))=\frac1\pi\int_\nu^s\sqrt{1-\nu^2/v^2}\,dv.
$$
This includes $s=2\nu$ by continuity. For a zero $j_i$ in that range the right side exceeds $i-1/2$ by Lemma 21. The function $1-F$ is decreasing, so $\nu/j_i<r_i$. Moreover $\sqrt3/\pi-1/3<1/4$ gives $L<1/2+\nu/4<(\nu-1)/2$ for $\nu\ge7$. The strict inequalities put each prescribed reciprocal root between $1/2$ and its original quantile, including the possibility of equality with $1/2$.

Below $2\nu$ the only positive polynomial zeros are precisely the simple Bessel zeros there. Both factors start positive and change sign together. At $2\nu$ the polynomial may have several coincident zeros from clipping, with or without a Bessel zero. Continuity gives the required nonnegativity there. If $L=0$ the initial sign argument is unchanged. On the tail put $x=\nu/s\in(0,1/2]$. Whenever $b_i\ne r_i$ one has $x\le b_i\le r_i$, and hence $|x^2-b_i^2|\le|x^2-r_i^2|$. Factors with $r_i<1/2$ do not move. The unpaired central quantile contributes $x$ because $\nu-2m=1$. In particular the product inequality extends to $x=0$, and it remains true at any unchanged quantile.

The integer-order Bessel integral follows by symmetry from the unit-circle coefficient formula. At $s\ge2\nu$, $\tau=\arccos(\nu/s)$ belongs to $[\pi/3,\pi/2]$ and $h=\nu^{-1/2}<\pi/6$. Thus $\sin t\ge1/2$ throughout the removed interval. On either remaining piece the absolute derivative is at least $sh/2$. Its reciprocal is monotone, so the endpoint terms plus the variation in integration by parts cost at most twice the maximum absolute reciprocal, or $4/(sh)$. Hence $\pi|J_\nu(s)|\le2h+8/(sh)\le6/\sqrt\nu$, sufficient for the stated $2/\sqrt\nu$ bound.

Multiplication now gives
$$
\begin{aligned}
|P(s^2)\phi(s)|
&=\nu!(2/\nu)^\nu |J_\nu(s)|\,x\prod_{i=1}^m|x^2-b_i^2|\\
&\le 2\mathrm e^{11/6}\frac{147}{32}\,2^{-2\nu}
<60\cdot2^{-2\nu}.
\end{aligned}
$$
The last step follows already from $\mathrm e<11/4$ and $(11/4)^5<(7/3)^6$. The estimate $\nu!\le \mathrm e\sqrt\nu(\nu/\mathrm e)^\nu$ follows from the trapezoidal sum for the concave logarithm. This verifies the constant and the polynomial normalization of Lemma 24.

## 5. Optional strengthening of the uniform threshold

The following tail bound uses only the integer-order recurrences and avoids asymptotic expansions. For $n\ge0$ define
$$
Y_n(s)=\sqrt s\,J_n(s),\quad q_n=1-(n^2-1/4)/s^2,\quad
E_n=Y_n'^2+q_nY_n^2 .
$$
Then $E_n'=2(n^2-1/4)Y_n^2/s^3$. In particular $E_0$ decreases and is nonnegative. Alternation at $s=1$ gives $3/4\le J_0(1)\le49/64$ and $7/16\le J_1(1)\le1/2$. Since $J_0'=-J_1$,
$$
E_0(1)\le (1/8)^2+\tfrac54(49/64)^2
=12261/16384<3/4 .
$$
Both $Y_0$ and $Y_0'$ are bounded on $[1,\infty)$. The series gives the exact identities
$$
Y_{n+1}=-Y_n'+(n+1/2)Y_n/s,\qquad
Y_{n+1}'=Y_n-(n+1/2)Y_{n+1}/s .
$$
Inductively both entries remain bounded for each fixed $n$. Consecutive pairs differ from a quarter turn by $O_n(1/s)$, so $E_{n+1}-E_n\to0$. Every $E_n$ therefore has the same limit as $E_0$. For $n\ge1$ it increases to that limit. Since $q_\nu\ge3/4$ for $s\ge2\nu$, we obtain
$$
|J_\nu(s)|\le 1/\sqrt s\le 1/\sqrt{2\nu}.
$$
Only the common upper bound on the limiting energy is used. Equivalently one can compare $E_\nu(s)$ to $E_\nu(S)$ for arbitrarily large finite $S$ and bound $E_\nu(S)-E_0(S)$ by $O_\nu(1/S)$.

Combining this with the two sharper bounds in §3 yields
$$
|P(s^2)\phi(s)|\le
\sqrt2\,\mathrm e\,\frac{63\pi}{16\sqrt{11}}\,2^{-2\nu}
<15\cdot2^{-2\nu}\qquad(s\ge2\nu).
$$
The strict inequality follows from $\pi<22/7$, $\mathrm e<11/4$ by squaring. Thus Lemma 20 also works with $k=2^{2\nu-4}=2^{D-6}$, still at $kB=15/16$. With the same lattice construction this gives chromatic number exactly $2^{4\lfloor d/4\rfloor-6}+1$, and in particular greater than $2^{d-9}$, with the same order and coordinate bounds. This strengthening is separate from the claim of the reviewed version.

## 6. Passing to rational graphs

Theorem 1 of [*Finite rational distance graphs from averages over integer spheres*](https://github.com/elliotglazer/peano-proofs/blob/public-v1.39.0/releases/v1.17.0/lattice.tex) applies at one distance with $B=b=1$, dimension $D\ge5$, and any positive integer $u$. The periodic grid definition agrees after taking a common period. In particular the direction required is $\mu_k\le m_k+1/(32u)$. Pointwise agreement strictly above $1/u$ implies an infimum at least $1/u$, which is enough to force $m_k\ge31/(32u)$.

In the reviewed text $D=4\lfloor d/4\rfloor$, $k=2^{D-8}$, $kB=60/64$ for the multiplier bound, and $u=2^{6D^2}$. The lattice chain starts at $P_0^6$ and includes the factor at level $\ell$ for every positive multiple of $H_\ell$ below $M$. The number of these multiples is $\lfloor(M-1)/H_\ell\rfloor$, giving exactly the denominator $Q$ of §10.4. The half-width is $2^{67}D^2u^5 Q$ as stated. The bound $DL<D2^{27+6D^2}<2^{7d^2}$ follows from $27+\log_2 D<D^2$. Zero padding preserves all unit distances. A vertex-minimal induced non-$k$-colourable graph has chromatic number exactly $k+1$, since any single deletion admits $k$ colours.

For the uniformity discussion, only finite frequency projections are differentiated. The mean-square approximation of grid indicators follows by bounding coordinate boundary strips and then applying product Fejér means. On the bounded interval used for the zeros, the angle has positive speed bounded below by one in $w$, and the endpoint comparison and quantile comparisons are arithmetical for coded reals. The logarithmic singularities have the explicit truncation bounds of §3. These steps are compatible with the stated arithmetic interpretation. The graph and its finite colouring tests use integers alone.

## 7. Derivative certificates in individual dimensions

For a cut with integral labels $b_i$, the random variable $Z=\sum b_i X(x+Up_i)$ is integer-valued and $Z(Z-1)/2\ge0$. The expectation of the linear subtraction is $\rho\sum b_i/2$ because $X^2=X$. This verifies the constant subtraction in the spectral pairing, including the diagonal. The weight sign then gives $\langle X,LX\rangle\le B\rho$.

With $\beta=(d-1)/2\ge1$, the nonincreasing quantity $Y^2+Y'^2/Q$ in Proposition 26 has derivative $-Q'Y'^2/Q^2$ where $Q>0$. At $s=2\beta$ its value is at most $4(2\beta)^{2\beta}$, proving the claimed decay for both $\phi$ and $\phi'$. The odd multiplier has sign $-\mathrm i$ from differentiation of the positive exponential. Multiplying by $(\mathrm i v\cdot\xi)^j$ and averaging therefore gives $(-1)^{\lfloor j/2\rfloor}c_{\lceil j/2\rceil}s^j\phi'(s)$ for odd $j$. The coefficient normalization is correct. The cutoff leaves $L>0$ above it and the zero mode unchanged. This gives the lower bound $\rho(\rho-B)\ge\delta/k$.

In the first case every active $j$ is at most $\beta-1/2$, so $\beta-j/2\ge d/4$. In the second case one common band has mass at most $1/N$ by disjointness, including the half-open endpoint convention. Its discarded error uses $N^{-1/2}+C^{-m}\le2/C=1/(EA)$, since $m\ge1$. The two derivative norms contribute at most $2M/E$ after the line estimate and the agreement term at most $1/E$. Consequently the total cost is at most $4MU/E\le\delta/(2k)$, a contradiction in both cases.

For the listed dimensions one checks $9\cdot23^{23}<2^{108}$, $M\sum_q|l_q|(\Lambda\sqrt q)^{-\beta}\le2^{54+10-180}<2^{-30}$ and $8kMU/\delta\le2^{134}$. The estimate $\log_2(EA)\le403+409m$ uses $m\le11$. For even dimensions $225d\ge403+409m$, and for $d=7,11$ the analogous inequality holds with $256d$. These give $\log_2u\le9852$ and $\log_2u\le5008$ respectively. In the other cases $\log_2u\le4902+11(100+4903\cdot2^{9806})<2^{9822}$. Since $dL_0<2^{32}u$, both displayed strict tower bounds follow.

## 8. Independent exact computation

The accompanying `02-check.py`, version 1, has SHA-256 `ffa905601869d8da797a04ae267938c7e3efd83c201ac79adce5c4d97f23f33b`. It reads only `coefficients.json` with SHA-256 `33eb4c0be7459bb35afc9ca468e7a61f2a7fe88a11bec16fc198f0cf810c349c`. The run used CPython 3.12.14 and its standard library. With the data and script in the same directory, the invocation is

```text
python -B 02-check.py coefficients.json
```

The program treats the table as rational input and verifies all required inequalities. The cut data are ordered pairs with site coordinates given by integer numerators divided by the common divisor. Short coordinate vectors in dimensions 7 and 11 are extended by zeros. The two series recurrences in §10.6 are applied exactly. In the descending-dimension basis the step $\phi_a\mapsto\phi_a+s\phi_a'/(a-2)$ acts on a term of order $j$ by multiplying its coefficient at that order by
$$
1+\frac{j-(d-1)1_{\{j\text{ odd}\}}}{a-2}
$$
and adding $(-1)^j/(a-2)$ times the old coefficient at order $j+1$. This follows by eliminating $\phi_d''$. For the other basis the stated recurrence follows by multiplying the series coefficient of order $2i$ by $(-2/\lambda)^j i(i-1)\cdots(i-j+1)$ and using the consecutive coefficient ratio. The code checks the moment sum, gap, cut constraints and zero mode directly.

The compact calculation uses intervals of length **two**, degree 72 and units of $S^{-1}=2^{-256}$. Write $y(t)=\phi_d(2\sqrt q(c+t))$ for $0\le t\le1$. It satisfies
$$
(c+t)y''+(d-1)y'+4q(c+t)y=0.
$$
For a trial polynomial $p/S$ form the residual of $p$ in this equation. When $q=a/b$, the coefficient at $t^{k-2}$ of $b$ times the residual, $k\ge2$, is
$$
bc\,k(k-1)p_k + b(k-1)(k+d-3)p_{k-1}
       +4a(cp_{k-2}+p_{k-3}),
$$
with missing subscripts set to zero. For $c>0$ division with remainder gives the integer $p_k$ and the absolute residual coefficient. For $c=0$ the index $k-1$ instead gives $bk(k+d-2)p_k+4ap_{k-2}$. The remaining coefficients are included explicitly.

For the error $e=Sy-p$ the energy norm $(e^2+e'^2/(4q))^{1/2}$ increases by at most $512$ times the sum of absolute residual coefficients. Indeed the damping is nonnegative, $1/(2\sqrt q)\le512$ and the divisor $c+t$ is at least one for $c\ge1$. At $c=0$ the residual has zero constant term, cancelling the divisor. The new bound is rounded upwards. At $q=1$ conversion back to $s$ divides the derivative error by two, so the same bound covers both $\phi$ and $\phi'$ in scaled units.

After clearing all rational denominators and subtracting the full error cost, positivity is proved by the constant coefficient plus the sum of all negative nonconstant coefficients. This is a lower bound on $[0,1]$. If necessary, the polynomial is split into $2^nP(t/2)$ and $2^nP((1+t)/2)$ in degree $n$, by shifts and repeated additions. The preliminary degree-36 truncation charges all omitted coefficients in absolute value. A failed preliminary test returns to the full polynomial. The proof uses ordinary powers throughout.

For $s\ge T$ the code bounds the norm of $s^\beta f_q$ and its derivative at $T$ using the positive energy coefficient $\lambda_q(T)$. The scaled derivative error in $s$ is at most twice the value allowance since $q\le4$. The square root is enclosed by the integer square root of the floor plus one. With $Z>0$ the same power-basis test proves positivity of
$$
Z^2-U_1^2 x^{d-1-2m}
 \left(A(x)^2+\left[1-\frac{(d-1)(d-3)}{4T^2}x^2\right]D(x)^2\right),
\qquad x=T/s,
$$
including $x=0,1$, with $A,D$ as in §10.6. The program clears an additional factor of two in $A,D$ and the divisor $(2T)^2$ in the squared inequality. The exponent is either zero or one. The resulting maximum subdivision depths are specific to this calculation.

```text
d K T compact_depth tail_depth
5 24 32 4 0
6 54 64 5 0
7 110 304 6 0
8 180 32 6 0
9 357 56 6 2
10 756 432 6 0
11 1501 928 6 0
12 2819 512 6 0
13 5616 472 10 2
14 13123 968 7 0
15 24547 704 7 0
16 44827 672 6 0
17 86558 1120 11 3
18 180289 424 8 2
19 340061 96 12 4
20 696407 248 8 0
21 1485502 1416 12 3
22 3042087 624 9 2
23 5790982 392 9 2
24 10515016 112 13 4
Passed 20 profiles and tails and 4804 two-unit intervals
```

This verifies the continuum inequalities directly from the supplied coefficients. The calculation makes no assumption about the method by which those coefficients were selected.
