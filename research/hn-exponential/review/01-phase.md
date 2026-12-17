# Review of the Bessel zero count and its use in the dimension bounds

**Version reviewed.** *Finite six-chromatic unit-distance graphs in the plane and exponential bounds in higher dimensions*, `double.tex`, SHA-256
`6a71921dbd605ea93b79f211c231714f20e6c1410329afccd03f13c21e895062`.

**Scope and verdict.** Sections 10.1–10.6, with particular attention to Lemmas 21 and 24. The zero count, its direction at each prescribed root, and the constant $60$ in the product estimate are valid. The proof yields a little more than claimed. With positive zeros counted **through** $s$, for every integer $\nu\ge7$ and $s\ge\nu$ it gives
$$
 N(s)<\frac12-\frac1{24\pi}+\frac{I_\nu(s)}{\pi},
 \qquad I_c(s)=\int_c^s\sqrt{1-c^2/x^2}\,dx .
$$
The proof below is analytic and needs no numerical zero locations. A separate exact computation verifies the scalar inequalities for all twenty rows of Theorem 25. No correction affecting a conclusion was found.

## 1. Entry to the oscillatory region

Use $J_\nu(x)=\sum_{l\ge0}(-1)^l(x/2)^{\nu+2l}/(l!(\nu+l)!)$. Its coefficient ratio at consecutive powers differing by two is $-1/[4l(l+\nu)]$ at index $l\ge1$, which gives
$x^2J_\nu''+xJ_\nu'+(x^2-\nu^2)J_\nu=0$.
For $a=\sqrt{\nu^2-1/4}$ and $Y=\sqrt x\,J_\nu$, this becomes
$$
 Y''+(1-a^2/x^2)Y=0 .
$$
Initially $Y,Y'>0$. While $Y>0$ on $(0,a]$ it is convex, so a first failure of either positivity is impossible there. For $0\le h\le a^{1/3}<a$, use $(1-h/a)^{-2}\ge1+2h/a$ and the tangent at $a$. Integration yields
$$
 Y'(a)>Y'(a)-Y'(a-a^{1/3})
 \ge\int_0^{a^{1/3}}\frac{2h}{a}\big(Y(a)-hY'(a)\big)\,dh
 =a^{-1/3}Y(a)-\frac23Y'(a).
$$
The sign of the tangent is immaterial because the coefficient inequality is applied to the positive $Y(a-h)$ first.

Let $t=\sqrt{x^2-a^2}$, $p=t/x$, $x_0=\sqrt{a^2+a^{4/3}}$, and $p_0=p(x_0)$. Then $x_0>\nu$, $p_0\le a^{-1/3}$ and $p_0(x_0-a)=a^2/[x_0(x_0+a)]<1/2$. On $[a,x_0]$, the derivative for the comparison equation with constant coefficient $p_0^2$ is
$$
 Y'(a)\cos u-p_0Y(a)\sin u,\qquad u=p_0(x-a).
$$
This is positive since $Y'(a)/(p_0Y(a))>3/5$ and $\tan(1/2)\le4/7$. The actual derivative adds
$$
 \int_a^x \cos(p_0(x-v))\big(p_0^2-p(v)^2\big)Y(v)\,dv .
$$
Up to a hypothetical first zero of $Y$, this integral is nonnegative. Thus $Y$ is increasing up to such a zero, which is impossible. This proves positivity through $x_0$ and avoids a singular angle at $x=a$.

## 2. Angle, index and endpoint

Take $w=I_a(x)$ and $V=\sqrt p\,Y$ for $x\ge x_0$. Direct differentiation gives
$$
 \frac{dw}{dt}=\frac{t^2}{t^2+a^2},\qquad
 b=\frac{p'}{2p^2}=\frac{a^2}{2t^3},\qquad
 V_w=bV+p^{-1/2}Y'.
$$
A second derivative cancels the $Y'$ terms and gives
$$
 V_{ww}+(1+q)V=0,\qquad
 q=-b_w-b^2=\frac{3a^2}{2t^4}+\frac{5a^4}{4t^6}>0 .
$$
At $t_0=a^{2/3}$ we have $b(w_0)=1/2$ and
$$
 w_0=\int_0^{t_0}\frac{t^2}{t^2+a^2}\,dt
 \ge\frac{1}{3(1+a^{-2/3})}>\frac14,
$$
where $a^2\ge195/4>27$. Also $\int_{w_0}^w q=1/2-b(w)-\int_{w_0}^w b^2\le1/2$. In particular the estimate is uniform as $w$ grows.

The energy $Y'^2+p^2Y^2$ has derivative $2pp'Y^2\ge0$, so $(V_w,V)$ never vanishes. Lift the argument of $V_w+iV$ continuously, starting in the first quadrant at $w_0$. Since $\cot\theta_0=b(w_0)+Y'(x_0)/(p_0Y(x_0))>1/2$ and $\tan(1/3)\le6/17$, one has $\theta_0<\pi/2-1/3$. Both tangent bounds above follow from $\sin u\le u$ and $\cos u\ge1-u^2/2$. The oriented angular speed is
$$
 \theta_w=\frac{V_w^2-VV_{ww}}{V_w^2+V^2}=1+q\sin^2\theta\ge1.
$$
It follows that $\theta(w)<w+\pi/2-1/12$. No initial zero has been omitted. Every multiple of $\pi$ reached by the increasing angle contributes a simple zero, including a multiple at the right endpoint. Hence $N(s)=\lfloor\theta(I_a(s))/\pi\rfloor$ for $s\ge x_0$.

To replace $I_a$ by the smaller $I_\nu$, one must charge the difference against the available slack. Since $I_c(s)=\sqrt{s^2-c^2}-c\arccos(c/s)$, its derivative in $c$ is $-\arccos(c/s)$. Thus
$$
 0\le I_a(s)-I_\nu(s)\le\frac{\pi}{8(\nu+a)}<\frac1{26}<\frac1{24}.
$$
Here $\nu+a>13$ and $\pi<4$. This proves the stated stronger count for $s\ge x_0$. On $[\nu,x_0]$ the same inequality holds because the count is zero.

## 3. From the count to a polynomial

For odd $\nu$ put $D=2\nu+2$, $m=(\nu-1)/2$ and $\phi(s)=\mathbb E[e^{isU_1}]$ for $U$ uniform on the unit sphere in $\mathbb R^D$. Its moments $c_j=\mathbb E[U_1^{2j}]=\prod_{i=0}^{j-1}(2i+1)/(D+2i)$ follow by integration by parts against the density proportional to $(1-U_1^2)^{(D-3)/2}$. The series of $\phi$ then gives $\phi(s)=2^\nu\nu!s^{-\nu}J_\nu(s)$ for $s>0$ and $\phi(0)=1$.

Let $F$ be the distribution function of $\cos\theta/u$ for independent uniform $\theta\in[0,\pi]$ and $u\in[1,2]$. For this mixture of arcsine laws the density on $[1/2,1]$ is $\sqrt{1-t^2}/(\pi t^2)$. Substituting $t=\nu/v$ gives $\nu(1-F(\nu/s))=I_\nu(s)/\pi$ for $\nu\le s\le2\nu$. The number $L$ of positive zeros through $2\nu$ is less than
$$
 \frac12+\nu\left(\frac{\sqrt3}{\pi}-\frac13\right)
 <\frac12+\frac{\nu}{3}<m .
$$
At zero $j_i$ the inclusive count is $i$. The positive midpoint quantile $r_i$ with tail mass $(i-1/2)/\nu$ therefore satisfies
$$
 \nu(1-F(r_i))=i-1/2<\nu(1-F(\nu/j_i)).
$$
The tail is strictly decreasing, so $r_i>\nu/j_i\ge1/2$. This is the needed direction. Take $b_i=\nu/j_i$ for $i\le L$ and $b_i=\min(r_i,1/2)$ thereafter. Every changed value stays in $[1/2,r_i]$.

The polynomial $P(z)=\prod_{i=1}^m(1-b_i^2z/\nu^2)$ has all $b_i^2\in[0,1]$. On $(0,2\nu)$ its factors change sign exactly once at each simple zero of $J_\nu$, and nowhere else. Thus $P(s^2)\phi(s)\ge0$ through $2\nu$, using the value $1$ at zero and continuity at the other endpoint. Repeated roots from clipping, even in the event $j_L=2\nu$, occur only at the endpoint in this range. For $0\le x\le1/2$, each changed factor satisfies $|x^2-b_i^2|\le|x^2-r_i^2|$.

### The logarithmic estimate

For completeness, the midpoint estimate and the bounded variation correction can be checked as follows.

* After scaling the midpoint mesh to unit cells, put the nearest integer to the singularity at zero and reflect to obtain $0\le h<1/2$. A singularity exactly at a node makes the product zero. Extending to symmetric cells only increases the midpoint error by concavity on the added cells. On the central pair the change from $h=0$ is $\ln(1-4h^2)-(1-h)\ln(1-h)-(1+h)\ln(1+h)\le-4h^2$. On the other pairs the midpoint changes are nonpositive and the integral loss is at most $\int_1^\infty(4/3)h^2t^{-2}\,dt$. At $h=0$ the error is at most $2(1-\ln2)+\sum_{j\ge1}1/(12j^2)<5/6$, using $\ln2>2/3$ and $\sum j^{-2}<2$.
* The density $w$ is even. Integrating $u/(\pi\sqrt{1-u^2t^2})$ over the allowed $u$ gives the stated density. On $[0,1/2]$ it is $3/(\pi(\sqrt{1-t^2}+\sqrt{1-4t^2}))$, increasing from $3/(2\pi)$ to $2\sqrt3/\pi$. It decreases on $[1/2,1]$, with integral $\sqrt3/\pi-1/3>3/14$ there. The elementary bounds $31/10<\pi<22/7$ suffice here.
* For $0\le x\le1/2$, $g(t)=(F(t)-F(x))/(t-x)$ with $g(x)=w(x)$ lies in $[3/7,9/8]$. Any part of the averaging interval in a tail starts at its dense end. For $t\le0$, split the average at zero. On $[0,r]$ the average is at most $4/7$ for $r\le1/2$, by monotonicity and the tail integral. For $1/2\le r\le2/3$ use $2/7+(r-1/2)9/8\le3r/4$, and for $r\ge2/3$ use mass $1/2$. Thus $g(t)\le3/4$ on the negative side.
* The numerator of $g'$ is $(t-x)w(t)-F(t)+F(x)$ with derivative $(t-x)w'(t)$. On the two outer tails the numerator decreases, on $[-1/2,0]$ it increases, and on $[0,1/2]$ the secant average itself increases. This allows one maximum on each tail, including a peak at $1/2$ when $x=1/2$. Consequently $\operatorname{Var}(\ln g)\le2\ln((3/4)(9/8)/(3/7)^2)=2\ln(147/32)$. Each half-cell costs at most half its variation after normalization. The change of variable $v=F(t)$ therefore adds at most $\ln(147/32)$ to the midpoint error.
* The logarithmic potential of each arcsine law at $x$ equals $-\ln(2u)$ by factoring $\cos\theta-\cos\psi$ for $\cos\psi=ux$ and integrating the two log-sines. The identity $\int_0^\pi \ln\sin t\,dt=-\pi\ln 2$ follows by symmetry and doubling. This includes $ux=1$ by integrability. The average over $u$ is $1-3\ln 2$.

The $\nu$ midpoint quantiles consist of the central zero and the pairs $\pm r_i$. Exponentiating the estimates gives
$$
 x\prod_i|x^2-b_i^2|
 \le x\prod_i|x^2-r_i^2|
 \le \frac{147}{32}e^{5/6}\exp(\nu(1-3\ln2)).
$$

### The high frequency bound

The defining series is the coefficient of $z^\nu$ in $\exp((s/2)(z-z^{-1}))$. Extracting it on the unit circle and using symmetry gives $\pi J_\nu(s)=\int_0^\pi\cos(s\sin t-\nu t)\,dt$. For $s\ge2\nu$, delete the interval of radius $h=1/\sqrt\nu<\pi/6$ around $\arccos(\nu/s)\in[\pi/3,\pi/2]$. Its cost is at most $2h$. On each side the phase derivative is monotone, of fixed sign and of magnitude at least $sh/2$ because $\sin t\ge1/2$ throughout the deleted interval. The endpoint terms plus variation of its reciprocal cost at most twice its maximum absolute reciprocal, or $4/(sh)$ per side. Hence $\pi|J_\nu(s)|\le6/\sqrt\nu$.

Put $x=\nu/s$. Then $|P(s^2)\phi(s)|=\nu!(2/\nu)^\nu |J_\nu(s)|x^{\nu-2m}\prod_i |x^2-b_i^2|$. Since $\nu-2m=1$, the power of $x$ left outside the paired product is exactly the central factor. The trapezoid inequality for $\ln$ gives $\nu!\le e\sqrt\nu(\nu/e)^\nu$, whence
$$
 |P(s^2)\phi(s)|\le2e^{11/6}\frac{147}{32}2^{-2\nu}
 <60\cdot2^{-2\nu}.
$$
Indeed $e<11/4$ by the exponential series and $(11/4)^5<(7/3)^6$, so the constant is below $3773/64$. This proves Lemma 24.

## 4. Passage to the graph

On the torus, let $E$ be a colour class, $X=1_E$, $\rho=\int X$ under probability measure, and $g(y)=\mathbb E[X(y+U)]$. Its contribution to agreement is $\int Xg$. For Lemma 19 take a real trigonometric polynomial $h$, a unit vector $v$ and $A(y)=r^{-1}\int_0^r X(y+tv)|h(y+tv)|\,dt$. Call $y\in E$ exceptional when $\int_0^r X(y+tv)\,dt<\alpha r$. On every forward segment of length $r$, the points of the exceptional set can occupy only the last $\alpha r$ of occupied length. Averaging over the initial point gives exceptional measure at most $\alpha$. For a nonexceptional start in $E$ at least $\alpha r/2$ of the segment is occupied with $|h|\le2A/\alpha$. Each selected point rules out at most $2\sigma$ with $\sigma=\alpha r/(4(\ell+1))$. The $\ell+1$ points thus obtained have divided difference denominators at least $\sigma^\ell i!(\ell-i)!$. Multiplication by $\ell!$ and summation give $(2/\sigma)^\ell$, also valid at $\ell=0$. The integral of the next derivative along the segment and Cauchy–Schwarz on the exceptional set give precisely the remaining two terms.

For Lemma 20, put $D=2\nu+2$. The moment product gives $c_j\ge D^{-j}$ and $c_{2j}/c_j^2\le\binom{4j}{2j}/\binom{2j}{j}\le4^j$, by bounding one factor in each term of the sum of squared binomial coefficients. The coefficient integral gives $|J_\nu|\le1$. The inequality $2^\nu\nu!\le\nu^\nu$ holds at seven and propagates by $(1+1/\nu)^\nu\ge2$. Splitting at $s=\nu$ yields $s^a|\phi(s)|\le\nu^a$ for $0\le a\le\nu$. Writing $P(z)=\sum_j p_j z^j$, the bound $|p_j|\le\binom mj\nu^{-2j}$ gives $\sum |p_j|/c_j\le(1+D/\nu^2)^m\le e^{1-1/\nu^2}<4$ and $\sum|p_j|\nu^{2j}\sqrt{c_{2j}}/c_j\le(1+2)^m$. For the projection $g_N$ to angular frequencies of length at most $N$, spherical averaging of $\partial_v^{2j}$ gives $(-1)^jc_j(-\Delta)^j$. Parseval yields $\mathbb E_v\|\partial_v^a g_N\|_2^2\le c_a\nu^{2a}$, including $a=2m+1$. Thus the interpolation inequality controls the pairing of $X$ with $P(-\Delta)g_N$.

Take the largest class, so $\rho\ge1/k\ge2^{-D}$, and assume $P(s^2)\phi(s)\ge-B$ with $kB\le15/16$. With $\alpha=2^{-6D}$ and $r=2^{-3D}/\nu$, the largest interpolation base is bounded by $8\nu^2 2^{9D}\le2^{10D}$. At agreement at most $2^{-6D^2}$ the two error terms after taking the projection limit are at most $2^{-D^2+6D+3}$ and $2^{1-5D/2}$, both below $2^{-2D-5}$ at $D\ge16$. The zero mode and the lower bound on the other modes give at least $\rho^2-B(\rho-\rho^2)\ge\rho^2/16\ge2^{-2D-4}$, a contradiction.

**Optional clarification at the projection step.** The omitted modes have multiplier zero, so this comparison uses $B\ge0$. This follows already from $P(s^2)\phi(s)=O(s^{-1})$ as $s\to\infty$ by $2m=\nu-1$ and $|J_\nu|\le1$. Stating it makes the general lemma transparent.

For $d\ge16$, $D=4\lfloor d/4\rfloor$, $B=60\cdot2^{-2\nu}$ and $k=2^{D-8}$ give $kB=15/16$. Taking the infimum gives $\mu_k\ge1/u$ with $u=2^{6D^2}$. Here $\mu_k$ denotes the infimum of unit agreement over periodic grid colourings. Theorem 1 of *Finite rational distance graphs from averages over integer spheres* (version 1.17.0) at unit distance then gives $m_k\ge31/(32u)$. Here $m_k$ minimizes the total weight of monochromatic edges over $k$-labellings of the finite graph. Set $P_0=2^{160}D^5u^2$, $M=2^{20}u$, $H_\ell=2^{\lfloor5\ell/4\rfloor}$ and $L=2^{26}u+32\lceil\log_2 D\rceil$. The lattice chain $D_1=P_0^6$, $D_{j+1}/D_j=\prod_{H_\ell\mid j}\operatorname{lcm}(1,\ldots,2^\ell)$ produces the displayed $Q=D_M$ by counting $1\le j<M$. Its box radius is $2^{67}D^2u^5Q$. The size exponent satisfies $DL<D2^{27+6D^2}<2^{7d^2}$ since $27+\log_2 D<D^2$. Padding with zeros and minimal induced deletion yield exactly $k+1>2^{d-11}$ colours. This check uses the cited lattice theorem as an input.

For the uniform interpretation, the increasing angle has speed at least one in $w$ and the start has positive energy. On the bounded range all crossings are isolated, and arithmetic comprehension suffices to settle endpoint equality. The mass within distance $r$ of any singularity is bounded by $9r/4$ for the mixture and $8\sqrt r$ for each scaled arcsine law, by integrating the inverse square root at each endpoint. Integrating these bounds against $dr/r$ up to $\delta$ gives truncation errors $9\delta/4$ and $16\sqrt\delta$. The root placement therefore needs no exact algebraic representation of the zeros in the graph. The cited conservation theorem is taken as given.

## 5. Derivative certificates and the independent scalar check

In Sections 10.5–10.6, write $\beta=(d-1)/2$ and $m=\lfloor\beta\rfloor$. In this section $\phi$ is the spherical average in dimension $d$. Write the tested function as $F=L+P\phi+Q\phi'$, where $P,Q$ collect respectively the even and odd terms of $\sum_{j\le m} a_js^j$. The cut part is $L=B-\sum wC=z+\sum l_q\phi(\sqrt q\,s)$ for nonnegative weights $w$. For a cut with sites $p_i$ and integer coefficients $b_i$, put $Z=\sum b_i X(y+Op_i)$ with uniform translation $y$ and rotation $O$. Parseval gives $\sum_\xi|\widehat X(\xi)|^2 C(|\xi|)=\mathbb E[(Z^2-Z)/2]$, where $2C(s)=\sum_{i,j} b_i b_j\phi(|p_i-p_j|s)-\sum_i b_i$. The quantity $(Z^2-Z)/2\ge0$ for **every** integer $Z$, including negative ones. Averaging the ordered pairs therefore gives the required upper bound $B\rho$ on the pairing for $L$. The odd term uses $b_v(y)=\mathbb E[(v\cdot U)X(y+U)]$ with multiplier $-i(v\cdot\xi/s)\phi'(s)$, giving the stated sign $(-1)^{\lfloor j/2\rfloor}$ after differentiation. The angular moment is $c_{\lceil j/2\rceil}$ in both parities.

For $Y=s^\beta\phi$ and $\lambda_1=1-\beta(\beta-1)/s^2$, the energy $Y^2+Y'^2/\lambda_1$ has derivative $-\lambda_1'Y'^2/\lambda_1^2$ where $\lambda_1>0$. At $s=2\beta$ the energy is at most $4(2\beta)^{2\beta}$. Thus $M=3(d-1)^\beta$ suffices for the common decay bound on $\phi,\phi'$. For $s\ge\Lambda$ the condition $M\sum |l_q|(\Lambda\sqrt q)^{-\beta}<z$ ensures $L(s)>0$. Keeping $L$ alone above $R\ge\Lambda$ and using $F(0)\ge1$ and $F\ge0$ below $R$ leaves a lower bound $\rho^2-B\rho\ge\delta/k$ on the pairing of the retained unit terms. Let $\delta=1/k-B>0$, let $U$ now bound $\sum|a_j|/c_{\lceil j/2\rceil}$, and take $E\ge8kMU/\delta$, $A=2E^2(8(m+1)E^3)^m$. Interpolation with $\alpha=E^{-2}$ and $r=E^{-1}R^{-\gamma}$ at cutoff $R$ costs at most $AR^{\gamma j}$ on the agreement and discarded mass terms, plus $2M/E$ for the derivative errors. For $m<\beta$ or $a_m=0$, take $\gamma=1/2$ and $R^{d/4}\ge EA$. Every used $j$ satisfies $\beta-j/2\ge d/4$. The discarded term is at most $AMR^{-d/4}\le M/E$. In the other case take $\gamma=1$, $C=2EA$ and $N=C^2$. The $N$ disjoint bands $(R,CR]$, $R=\Lambda C^i$ for $0\le i<N$, give a common choice of $R$ with discarded factor at most $N^{-1/2}+C^{-m}\le2/C=1/(EA)$. In both cases $u$ is chosen at least $EA R^{\gamma m}$ for every candidate cutoff. Hence agreement at most $1/u$ forces the upper bound $4MU/E\le\delta/(2k)$ against the lower bound $\delta/k$.

The table parameters $M=2^{54}$, $U=2$, $\Lambda=2^{100}$ and $E=2^{134}$ satisfy $8kMU/\delta\le2^{134}$ and $M\sum |l_q|(\Lambda\sqrt q)^{-\beta}\le2^{-116}<z$. With $R=2^{900}$ in even dimensions and $R=2^{1024}$ for $d=7,11$, the exponent $\log_2(EA)\le403+409m$ yields $\log_2 u\le9852$ in even dimensions and $\le5008$ in dimensions seven and eleven. In the remaining cases $\log_2 u\le4902+11(100+4903\cdot2^{9806})<2^{9822}$. Together with $dL_0<2^{32}u$ for $L_0=2^{26}u+32\lceil\log_2 d\rceil$ these imply the displayed order bounds.

### Reproducibility

The companion `01-scalar.py` takes only the normalized rational data in `notes/coefficients.json`, SHA-256
`33eb4c0be7459bb35afc9ca468e7a61f2a7fe88a11bec16fc198f0cf810c349c`.
The following invocation assumes the checker and the data file are in the same directory. Python 3.12.14 with the standard library gave the output shown.

```text
python -I -B 01-scalar.py coefficients.json
20 rows, 9608 unit intervals, 20 tails certified. Maximum bisection depth 8.
```

The computation uses the following independent choices.

1. Set $\mathcal D=s\,d/ds$. Generate the successive $h$ functions from $h_0=\phi$ by $(2i-\mathcal D)/\lambda$ at index $i$ with $\lambda=d/2-1$, using the series coefficient rule. Generate the descending dimensions by $1+\mathcal D/(d-2i-2)$. On the alternating basis $s^j\phi$ for even $j$ and $s^j\phi'$ for odd $j$, $\mathcal D$ has diagonal $j-(d-1)(j\bmod2)$ and successor coefficient $(-1)^j$ by the sphere equation. Expand each ordered pair, collect equal squared distances, and check the rational bounds, including $F(0)\ge1$ and the vanishing top coefficients.
2. Use degree 88 and nearest rounding in units of $2^{-384}$. Apply the differential operator term by term to the rounded polynomial, including its two highest residual powers. For $q=n/b$ compute $\lceil1/\sqrt q\rceil=1+\lfloor\sqrt{\lfloor(b-1)/n\rfloor}\rfloor$. The norm $(e^2+e'^2/q)^{1/2}$ can grow by at most the integral of $|\mathcal R(t)|/(\sqrt q(c+t))$. The residual constant at $c=0$ vanishes, so the coefficient sum divided by $\max(1,c)$ bounds the integral before the factor $1/\sqrt q$. The propagated error is rounded upward. It bounds both value and derivative errors at $q=1$.
3. Subtract all response errors before the sign test. A polynomial $H(t)$ of degree at most $n$ is nonnegative on the closed unit interval if $(1+z)^n H(z/(1+z))$ has nonnegative coefficients. The endpoint $t=1$ follows by continuity. High powers may first be bounded below by the sum of their negative coefficients. Bisection, where needed, uses direct substitution of $t/2$ and $(1+t)/2$.
4. For the tail, apply the energy identity with $\lambda_q=q-\beta(\beta-1)/s^2>0$ from $T$ onward. Enclose the initial norm at $T$ by an upward integer square root in the same units, using $\sqrt q\le2$ for the derivative error. The remaining constant $Z$ is checked positive before squaring. With $x=T/s$, Cauchy–Schwarz on $W_1=s^\beta\phi$ and $W_1'/\sqrt{\lambda_1}$ gives the stated polynomial bound with power $x^{d-1-2m}$. The same coefficient test succeeds on $[0,1]$ for every tail.

The computational result concerns the supplied rational coefficients and their mathematical consequences. It does not certify the provenance of the input data or the internal execution of the manuscript's own programs. The different bisection depth is compatible with the different arithmetic and degree.
