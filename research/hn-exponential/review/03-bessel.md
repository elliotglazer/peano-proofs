# Review 3. Bessel zeros and the transfer to finite graphs

**Verdict.** Corollary 18 passes this review. The prescribed roots move in the required direction, the signs cancel through the last prescribed zero, and the constant in Lemma 24 fits the agreement argument. No correction to the stated corollary is needed. The independent estimates below also give a smaller constant, with a consequence recorded separately at the end.

**Version and scope.** The text reviewed is *Finite six-chromatic unit-distance graphs in the plane and exponential bounds in higher dimensions*, §10.1–§10.6, file `double.tex` with SHA-256
`6a71921dbd605ea93b79f211c231714f20e6c1410329afccd03f13c21e895062`.
The main audit covers Corollary 18 and Lemmas 19–24. The transfer was compared with Theorem 1 and §§3–5 of [IS], *Finite rational distance graphs from averages over integer spheres*, v1.17.0, file `lattice.tex` with SHA-256
`15f13aa1027b29a745d51022d373ad58db758611815ea25344d7d722e00bcbf7`.
The integer-sphere estimate in [IS] is taken as an input. The review of §§10.5–10.6 concerns the analytic argument for the separate Theorem 25. It does not certify the twenty sets of coefficients or reproduce the interval computation. All checks of Corollary 18 below are analytic.

## 1. Independent zero count in logarithmic radius

The direction of the comparison matters. Prescribing even one zero too far out in the reciprocal variable can increase the product on the tail. The count needed at a zero is strict and includes that zero.

Write $I_\nu(s)=\int_\nu^s\sqrt{1-\nu^2/v^2}\,dv$. For integer $\nu\ge7$ set
$$
y=\ln(s/\nu),\qquad U(y)=J_\nu(\nu e^y).
$$
The series in Lemma 20 gives $U''+\nu^2(e^{2y}-1)U=0$. Both $U,U'$ are positive for sufficiently negative $y$ and remain positive through $y=0$ by convexity. This puts the turning point exactly at $s=\nu$.

Let $p_*^3=4\nu^2/5$, so $p_*>3$. For $0\le h\le1/p_*$,
$$
U''(-h)\ge \tfrac32p_*^3 U(-h)
       \ge \tfrac32p_*^3\big(U(0)-hU'(0)\big).
$$
Indeed $1-e^{-2h}\ge2h/(1+2h)\ge6h/5$. Integration gives
$U'(0)\ge3p_*U(0)/4-U'(0)/2$, hence $U'(0)\ge p_*U(0)/2$.

For $y>0$ put $p=\nu\sqrt{e^{2y}-1}$, and let $p(y_*)=p_*$. Then
$$
p_*y_*=\tfrac12p_*\ln(1+p_*^2/\nu^2)<2/5.
$$
The solution of the constant-frequency equation at frequency $p_*$ with these initial data has positive derivative up to $y_*$, since $\tan(2/5)<1/2$. Until a first zero of $U$, the correction to that derivative is an integral of $(p_*^2-p^2)U$ against a nonnegative cosine kernel. A first zero is therefore impossible, and $U'(y_*)>0$.

Use $w=I_\nu(s)$, so $dw=p\,dy=p^2\,dp/(p^2+\nu^2)$. With $V=\sqrt p\,U$, direct differentiation gives
$$
 V_{ww}+(1+q)V=0,\qquad
 b=\frac{p_y}{2p^2}=\frac1{2p}+\frac{\nu^2}{2p^3},\qquad
 q=-b_w-b^2=\frac1{4p^2}+\frac{3\nu^2}{2p^4}+\frac{5\nu^4}{4p^6}>0.
$$
At $y_*$, $b_* =5/8+1/(2p_*)<4/5$ and
$$
w_*\ge\frac{p_*^3}{3(p_*^2+\nu^2)}=\frac1{6b_*}>\frac5{24}.
$$
Start the continuous angle $\theta=\arg(V_w+iV)$ in the first quadrant. Since $V_w/V=U'/(pU)+b$, one has $\theta_*<\pi/2-\arctan b_*$. Now
$\theta_w=1+q\sin^2\theta$ and $\int_{w_*}^w q\le b_*$. Consequently
$$
\theta(w)<w+\pi/2-w_*+b_*-\arctan b_*<w+\pi/2,
$$
where $b_*-\arctan b_*\le b_*^3/3<5/24$. Zeros are simple by uniqueness. Each crossing of a positive multiple of $\pi$ contributes one zero, including a crossing at the upper endpoint. Together with the initial interval this proves
$$
N(s)<\tfrac12+I_\nu(s)/\pi\qquad(s\ge\nu).
$$

This also checks the margin in the manuscript's different change of variables. With $a=\sqrt{\nu^2-1/4}$, the displayed $q$ there equals $-b_w-b^2$, the initial phase gain is at least $1/3+1/4-1/2=1/12$, and $\partial_a I_a(s)=-\arccos(a/s)$. Replacing $a$ by $\nu$ costs at most $\pi/[8(\nu+a)]<1/12$.

## 2. Displacement, signs and the central quantile

Take $\nu=2m+1$, $D=2\nu+2$, and let $F$ be the distribution obtained by mixing the arcsine laws on $[-1/u,1/u]$ for $1\le u\le2$ with measure $du$. Its density for $1/2\le t\le1$ is $\sqrt{1-t^2}/(\pi t^2)$. The substitution $t=\nu/v$ gives
$\nu(1-F(\nu/s))=I_\nu(s)/\pi$ for $\nu\le s\le2\nu$.
For the positive midpoint quantiles in descending order, $\nu(1-F(r_i))=i-1/2$. At the $i$-th positive Bessel zero $j_i\le2\nu$ the strict count yields
$$
\nu(1-F(\nu/j_i))>i-1/2,\qquad 1/2\le\nu/j_i<r_i.
$$
There are $L<1/2+\nu(\sqrt3/\pi-1/3)<m$ such zeros, also for $\nu=7$.

Set $b_i=\nu/j_i$ for $i\le L$ and $b_i=\min(r_i,1/2)$ otherwise. For $P(z)=\prod_i(1-b_i^2z/\nu^2)$, the only sign changes of $P(s^2)$ in $0<s<2\nu$ are the simple changes at the $j_i$. The spherical transform $\phi(s)=2^\nu\nu!s^{-\nu}J_\nu(s)$ starts at one and changes sign at precisely the same points there. Any extra roots at $2\nu$, including coincident ones, give zero at that endpoint. Thus $P(s^2)\phi(s)\ge0$ throughout $[0,2\nu]$.

For $x=\nu/s\in(0,1/2]$, every changed factor satisfies $x\le b_i\le r_i$, giving $|x^2-b_i^2|\le|x^2-r_i^2|$. There is no such monotonicity requirement for an unchanged factor below $x$. Exactly
$$
 |P(s^2)\phi(s)|
 =\nu!(2/\nu)^\nu |J_\nu(s)|\,x\prod_{i=1}^m|x^2-b_i^2|.
$$
The exponent of $x$ outside the product is $\nu-2m=1$. It supplies the central quantile, so the product being bounded has $\nu$ nodes. The spherical argument is angular frequency, with no additional $2\pi$ in this identity.

## 3. An independent bound for the quantile product

For $0\le x\le1/2$, each arcsine law has logarithmic potential $-\ln(2u)$. The two sine factors of $\cos\theta-\cos\psi$, with $\cos\psi=ux$, give one full period after reflection and change of variable. This remains valid at $ux=1$. Integration gives $1-3\ln2$ for the mixture.

The equally spaced logarithmic midpoint error of Lemma 22 is in fact less than $\ln2$. Scale to unit cells and extend symmetrically about the nearest integer to the singularity, translating that integer to zero. The added cells have nonnegative midpoint error by concavity. A singularity at a midpoint gives zero product, so its offset can be taken as $0\le h<1/2$ by reflection. On the central pair the change from $h=0$ is at most $\ln(1-4h^2)\le-4h^2$ by convexity of $t\ln t$. The other pairs together increase the error by at most
$\int_1^\infty-\ln(1-h^2/t^2)\,dt\le4h^2/3$.
For $n$ pairs the resulting error at zero is
$$
 2\left(\ln\frac{(2n)!}{4^n n!}-n\ln n+n\right)<\ln2.
$$
Indeed the trapezoidal sum of $\ln t$ on $[n,2n]$ is
$\ln((2n)!/n!)-\tfrac12\ln2$, strictly below its integral.

For the nonuniform quantiles put $g(t)=(F(t)-F(x))/(t-x)$, extended by $g(x)=F'(x)$, and $c=3/(2\pi)$. The even density $w=F'$ increases from $c$ to $2\sqrt3/\pi$ on $[0,1/2]$, then decreases to zero. Its right tail mass beyond $1/2$ is $\sqrt3/\pi-1/3>3/14$. The average on $[0,r]$ is at most $3/4$ for every $r$. Up to $1/2$ it is at most $4/7$ by monotonicity and the tail mass. Up to $2/3$ use $2/7+(r-1/2)9/8$ as the mass bound, and above $2/3$ use $1/2$. This proves $g(t)\le3/4$ for $t\le0$.

The two maxima of $g$ are separated by a minimum in $[-1/2,0]$, allowing extrema at endpoints. Indeed the numerator $(t-x)w(t)-F(t)+F(x)$ of $g'$ has derivative $(t-x)w'(t)$ off the breakpoints. It decreases on $[-1,-1/2]$, increases on $[-1/2,0]$, and decreases on $[1/2,1]$. Its signs at $-1,-1/2,0,1/2,1$ are respectively positive, nonpositive, nonnegative, nonnegative and negative. On $[0,1/2]$ the average $g$ increases by monotonicity of the density. In particular the intervening minimum is at least $c$. Also
$$
 g(-1)=\frac{F(x)}{1+x}\ge\frac{1/2+cx}{1+x}\ge c,\qquad
 g(1)\ge3/7.
$$
For the latter inequality, the segment up to $1/2$ has density at least $c$ and the remaining half-unit has average exceeding $3/7$. Keeping these endpoint values in the variation calculation gives
$$
 \exp\!\left(\tfrac12\operatorname{Var}(\ln g)\right)
 \le\frac{(3/4)(2\sqrt3/\pi)}{c\sqrt{c(3/7)}}
 =\frac{\sqrt{42\pi}}3 .
$$
Here the numerator bounds the product of the two peak values and the denominator bounds the intervening minimum times the geometric mean of the endpoint values. This argument covers $x=0,1/2$ by continuity or the same monotonicity intervals.

With $v=F(t)$, subtract $\ln g(F^{-1}(v))$ from $\ln|F(x)-v|$. Each half-cell contributes at most half its variation to the error of the sum against $\nu$ times the integral. The midpoint and variation estimates therefore yield
$$
 x\prod_{i=1}^m|x^2-r_i^2|
 \le \frac{2\sqrt{42\pi}}3\,\exp\!\big(\nu(1-3\ln2)\big).
$$

## 4. Independent high-frequency bound by comparison of orders

The manuscript's stationary-phase split is sufficient. For $s\ge2\nu$, the interval of radius $h=\nu^{-1/2}$ about $\arccos(\nu/s)$ stays where $\sin t\ge1/2$, even at $\nu=7$. On each complementary interval the sum of the endpoint and variation terms in integration by parts is at most twice the largest reciprocal phase derivative. Thus $\pi|J_\nu(s)|\le2h+8/(sh)\le6/\sqrt\nu$. The stated constant $2e^{11/6}(147/32)$ is less than 60.

A finite comparison gives the stronger $|J_\nu(s)|\le1/\sqrt{s}$ for $s\ge2\nu$. Write
$$
 Y_n(t)=\sqrt t\,J_n(t),\qquad
 E_n(t)=Y_n'(t)^2+\left(1-\frac{n^2-1/4}{t^2}\right)Y_n(t)^2 .
$$
By the differential equation $E_n'=2(n^2-1/4)Y_n^2/t^3$. Thus $E_0$ decreases and $E_n$ increases for $n\ge1$. The series at one gives
$$
 3/4<J_0(1)<49/64,\qquad 7/16<J_1(1)<1/2,
$$
so
$$
 E_0(1)=(J_0(1)/2-J_1(1))^2+\tfrac54 J_0(1)^2
 <\tfrac1{64}+\tfrac54(49/64)^2=\tfrac{12261}{16384}.
$$
Take $R=\max(s,4096\nu^2)$. At $R$, successive orders obey
$$
 Y_{n+1}=aY_n-Y_n',\qquad Y_{n+1}'=Y_n-aY_{n+1},
 \qquad a=(n+1/2)/R,
$$
by termwise differentiation of the two series. The matrix on $(Y_n,Y_n')$ is a quarter turn plus $aI$ and a single entry $-a^2$ in position $(2,1)$. Its Euclidean operator norm is at most $1+2\nu/R$ for $0\le n<\nu$. Consequently
$$
 E_\nu(s)\le E_\nu(R)
 \le (1+2\nu/R)^{2\nu}E_0(1)
 \le\frac{1024}{1023}\frac{12261}{16384}<\frac34 .
$$
Here $E_\nu(R)\le Y_\nu(R)^2+Y_\nu'(R)^2$ while $Y_0(R)^2+Y_0'(R)^2\le E_0(R)\le E_0(1)$. The binomial expansion is dominated by a geometric series of ratio $4\nu^2/R$. Since the coefficient of $Y_\nu(s)^2$ is at least $3/4$, the claimed tail bound follows.

Combining this with $\nu!\le e\sqrt\nu(\nu/e)^\nu$ and the quantile product gives
$$
 |P(s^2)\phi(s)|\le
 \frac{e\sqrt{84\pi}}{3}\,2^{-2\nu}<15\cdot2^{-2\nu}\qquad(s\ge2\nu).
$$
The last comparison uses $e<11/4$ and $\pi<22/7$. In particular the power of two comes from $2^\nu 2^{-3\nu}$. No power of $\nu$ is left over.

## 5. From agreement to the graph

The line argument in Lemma 19 allows fragmented colour classes and repeated passages around the torus. For a class $E$ and fixed direction $v$, call $x\in E$ bad if the next segment of length $r$ from $x$ in direction $v$ has less than $\alpha r$ of occupied length. In any segment of length $r$, bad starting parameters belong to its last $\alpha r$ of occupied length, even if occupancy continues after its endpoint. Averaging over starting points gives exceptional measure at most $\alpha$. Elsewhere, for a real trigonometric polynomial $h$, at least $\alpha r/2$ of the segment is occupied with $|h|$ at most $2/(\alpha r)$ times the integral of $1_E|h|$ along the segment. This admits $\ell+1$ parameters separated by $\alpha r/(4(\ell+1))$. In the divided difference the sum $\sum_{i=0}^{\ell}\ell!/(i!(\ell-i)!)=2^\ell$ supplies the stated factor. The derivative error is integrated along the segment. No differentiability of a colour indicator is used.

For Lemma 20 choose a largest class $E$, write $X=1_E$, and take $v$ uniform on the unit sphere. Let $g_N$ be the projection of $g(x)=\mathbb E_v X(x+v)$ onto angular frequencies of length at most $N$. The contribution of $E$ to agreement is $\eta=\int Xg$ in probability measure on the torus. The moments
$c_j=\mathbb E v_1^{2j}=\prod_{i=0}^{j-1}\frac{2i+1}{D+2i}$
give $c_j\ge D^{-j}$ and $c_{2j}/c_j^2\le4^j$ by the central binomial bound. The series and $|J_\nu|\le1$ give $s^a|\phi(s)|\le\nu^a$ through $a=\nu$, using $2^\nu\nu!\le\nu^\nu$ from $\nu=7$ onwards. Averaging the Fourier multipliers gives
$$
 (-\Delta)^j g_N=(-1)^j c_j^{-1}\mathbb E_v\partial_v^{2j}g_N,\qquad
 \mathbb E_v\|\partial_v^a g_N\|_2^2\le c_a\nu^{2a}.
$$
Thus the extra derivative at the largest index $2m+1=\nu$ is available. For the coefficients $p_j$ of $P$,
$$
 \sum |p_j|/c_j\le (1+D/\nu^2)^m<e,\qquad
 \sum |p_j|\nu^{2j}\sqrt{c_{2j}}/c_j\le3^m.
$$
In $\langle X,P(-\Delta)g_N\rangle$ the zero mode contributes $\rho^2$ for $\rho=|E|\ge1/k$. Omitting high modes replaces their multiplier by zero, so the lower bound is still
$\rho^2-B(\rho-\rho^2)\ge\rho^2/16\ge2^{-2D-4}$ when $kB\le15/16$ and $k\le2^D$.
With $\alpha=2^{-6D}$, $r=2^{-3D}/\nu$, the interpolation base $8(2j+1)/(\alpha r)$ is at most $2^{10D}$ since $8\nu^2\le2^D$. Apply the line estimate to the real trigonometric polynomial $g_N$, average over $v$, and use $2j\le D/2$. Under $\eta\le2^{-6D^2}$, the two terms in the resulting upper bound are bounded in the limit by
$$
 2^{-D^2+6D+3},\qquad 2^{1-3D}3^m\le2^{1-5D/2}.
$$
Both are less than $2^{-2D-5}$ already for $D=16$ and thereafter. Only $\|g_N\|_{1,E}$ needs to converge, which follows from mean-square convergence. Equality at the threshold is excluded for each table. The infimum consequently satisfies the weak inequality needed by [IS].

For $D=4\lfloor d/4\rfloor$, $k=2^{D-8}$, $u=2^{6D^2}$, the manuscript's $B=60\cdot2^{-2\nu}$ gives $kB=15/16$. In Theorem 1 of [IS] with the singleton distance set $\{1\}$, $\mu_k$ is exactly the infimum of periodic grid agreement at unit distance and $m_k$ is the least monochromatic edge weight among the $k$-labellings of the finite box. Its upper inequality $\mu_k\le m_k+1/(32u)$ implies $m_k\ge31/(32u)>0$. The conversion between angular and cyclic frequencies never changes that probability.

At unit distance the initial denominator in [IS] is $P_0^6$. Its updates have indices $1\le j<M$, giving exactly $\lfloor(M-1)/H_\ell\rfloor$ occurrences of each least common multiple, including zero when $H_\ell=M$. The final numerator radius is $2^{67}D^2u^5 Q$. The bound $L=2^{26}u+32\lceil\log_2 D\rceil$ therefore applies to the box as written. Since $27+\log_2 D<D^2$, $DL<2^{7d^2}$. Zero padding preserves induced adjacency, and vertex minimality above $k$ gives chromatic number exactly $k+1$. At $d\equiv3\bmod4$ the exponent $D-8$ equals $d-11$, so the final extra colour is needed for the strict inequality.

The arithmetic interpretation uses finite projections with a grid crossing modulus, truncation of logarithmic singularities with integrable bounds, and finitely many monotone angle crossings. Endpoint equality is allowed in the count. The roots do not occur in the integer graph decisions. The alternative order comparison above also has a finite choice of $R$. I see no additional limiting-colouring hypothesis in this application of [IS]. This is a mathematical review of the interpretation, without a formal derivation in a proof assistant.

## 6. Separate derivative certificates and conclusion

In §§10.5–10.6 the odd derivative multiplier has the required sign since $i^j(-i)=(-1)^{\lfloor j/2\rfloor}$ for odd $j$. Keeping $L$ above the cutoff is legitimate by its positive tail bound. In the first case of Proposition 26, $\beta-j/2\ge d/4$ for every used index. In the second, the small band controls all directions at once through the mass of $|\widehat X|^2$. Differentiating the squared error norm $e^2+e'^2/q$ cancels the undamped cross term, and at $c=0$ the residual has zero constant term. The tail square has the factor $x^{2\beta-2m}$, including exponent zero in odd dimensions. These checks support the analytic reduction. The numerical verifications of Theorem 25 are independent of Corollary 18.

**Additional consequence.** The bounds in this review permit $B=15\cdot2^{-2\nu}$ and $k=2^{2\nu-4}=2^{D-6}$ with $kB=15/16$. Every other estimate above remains valid, including the order and coordinate bounds. This yields an induced graph with chromatic number $2^{4\lfloor d/4\rfloor-6}+1>2^{d-9}$ for $d\ge16$. This strengthening is a consequence of the independent estimates in the review. The frozen manuscript states the weaker assertion, which passes using its own constants.
