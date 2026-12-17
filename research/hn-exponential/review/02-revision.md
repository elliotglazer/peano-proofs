# Review 2, addendum. The improved exponential threshold in D18.3

**Text reviewed.** D18.3, *Finite six-chromatic unit-distance graphs in the plane and exponential bounds in higher dimensions*, `double.tex`, SHA-256 `9557ef23b3fc7bc37b60a0481875fe29c58fc27fe847e11dca5993790bf9256c`. This addendum of 17 December 2026 examines the revised proof of Corollary 18 and its implications for the statement of the result. It is independent of the numerical certificate computation for individual dimensions.

**Conclusion.** The revised multiplier loss $15\cdot2^{-2\nu}$ is valid. For $D=4\lfloor d/4\rfloor$ the admissible palette has size $2^{D-6}$, four times the earlier $2^{D-8}$. The proof gives the asserted strict inequality $\chi(G)>2^{d-9}$ and the exact value $2^{D-6}+1$ after vertex deletion. The order and rational-coordinate bounds are unchanged. I found no counterexample or necessary correction. Below I check the revised constants and the cases where sharp inequalities or endpoints could affect that conclusion. The cited lattice theorem is taken as an input.

## 1. The singular midpoint bound

For $v_i=(i-1/2)/n$ consider the difference of $\sum_i\ln|z-v_i|$ and $n\int_0^1\ln|z-v|\,dv$. A node gives $-\infty$, settling all ties in the nearest-integer step. Otherwise rescaling to unit cells, translating by the closest integer to $nz$ and reflecting puts the singularity at $0\le h<1/2$. These operations preserve the difference. Extension to $[-N,N]$ by whole cells can only increase it, by concavity of the logarithm on every added cell. At $z=0$ or $1$ the logarithm on a new cell can be singular at the common endpoint. Its integral is finite and the same inequality holds by a one-sided limit.

On the two central cells the change from $h=0$ is
$$
\ln(1-4h^2)-(1-h)\ln(1-h)-(1+h)\ln(1+h)\le-4h^2.
$$
On opposite outer cells the midpoint change is nonpositive, and the aggregate change due to the integrals is at most
$$
\int_1^\infty-\ln(1-h^2/t^2)\,dt\le \frac43 h^2.
$$
This follows from $-\ln(1-y)\le y/(1-y)$ for $y\in[0,1/4]$. Thus the central singularity dominates, including $N=1$ when no outer cells remain.

At $h=0$ direct multiplication and integration give
$$
2\ln\frac{(2N)!}{4^N N!}-2N\ln N+2N
=\ln 2+2(R_{2N}-R_N),\qquad
R_j=\ln(j!)-(j+1/2)\ln j+j.
$$
The difference $R_{j+1}-R_j=1-(j+1/2)\int_j^{j+1}dt/t$ is strictly negative by strict convexity of the reciprocal. This gives a strict error bound $\ln 2$ for each finite $n$. There is no positive uniform margin to spare here. Indeed $0<R_j-R_{j+1}\le(j+1/2)/(12j^3)$ by the second derivative bound on the midpoint remainder, and the symmetric examples $n=2N,z=1/2$ approach $\ln 2$.

## 2. The variation bound with the revised endpoint estimates

Let $F$ be the equal mixture in $u\in[1,2]$ of the laws of $\cos\theta/u$ for $\theta$ uniform on $[0,\pi]$. Its even density is
$$
w(t)=
\begin{cases}
3/\bigl(\pi(\sqrt{1-t^2}+\sqrt{1-4t^2})\bigr),& |t|\le1/2,\\
\sqrt{1-t^2}/(\pi t^2),&1/2\le |t|\le1.
\end{cases}
$$
This follows by integrating $u/(\pi\sqrt{1-u^2t^2})$ up to $\min(2,1/|t|)$, with upper limit $2$ at zero. It is continuous at both joins, increases from $3/(2\pi)$ to $2\sqrt3/\pi$ on $[0,1/2]$, then decreases to zero. For $0\le x\le1/2$, the fixed-$u$ logarithmic potential is $-\ln(2u)$. To see this set $ux=\cos\psi$ and factor $\cos\theta-\cos\psi$ into twice a product of sines. After reflecting one integral, the two logarithmic sine terms combine to $2\pi^{-1}\int_0^\pi\ln\sin t\,dt=-2\ln 2$. This includes $u=2,x=1/2$ by integrability at zero. Integration over $u$ gives $1-3\ln2$.

Put $A(r)=F(r)-1/2$ for $r\ge0$ and $g(t)=(F(t)-F(x))/(t-x)$ with $g(x)=w(x)$. Since the tail mass is $\sqrt3/\pi-1/3>3/14$, its average exceeds $3/7$. Every outer part of a segment from $x$ is an initial stretch of one of the decreasing tails when measured outwards. Its average is at least the whole-tail average. The central part has minimum density $3/(2\pi)>3/7$. This proves $g\ge3/7$ everywhere, including either support endpoint.

For $0<r\le1/2$ monotonicity of $w$ gives $A(r)/r\le2A(1/2)<4/7$. For $1/2\le r\le2/3$ use $A(r)\le2/7+(r-1/2)9/8\le3r/4$, where the second inequality holds at both ends of this interval. For $2/3\le r\le1$ the bound $A(r)\le1/2$ suffices. Consequently $g(t)\le3/4$ for $t\le0$ by splitting the defining interval at zero. If $t=x=0$ use $w(0)$ directly.

For the extrema define $H(t)=(t-x)w(t)-F(t)+F(x)$. Then $g'=H/(t-x)^2$ off $x$, and $H'=(t-x)w'$ away from the joins. The endpoint signs can be checked explicitly.

| $t$ | Value or sign of $H(t)$ | Reason |
|---|---|---|
| $-1$ | Positive | $F(x)>0$ |
| $-1/2$ | Negative | $t-x<0$ and $w(t)>3/4\ge g(t)$ |
| $0$ | Nonnegative | $A(x)-xw(0)\ge0$, equality only at $x=0$ |
| $1/2$ | Nonnegative | $(1/2-x)(w(1/2)-g(1/2))\ge0$, equality only at $x=1/2$ |
| $1$ | Negative | $F(x)-1<0$ |

On the consecutive intervals $[-1,-1/2]$, $[-1/2,0]$, $[1/2,1]$, the function $H$ decreases, increases, decreases, respectively. On $[0,1/2]$ the secant slope $g$ increases by convexity of $F$, including its removable value at $x$. The intervening trough is at $0$ when $x=0$, and the second peak is at the join when $x=1/2$. Thus a cusp of $w$ or the zero of $H$ at $x$ cannot introduce an extra turn. Denote the peaks by $p_1,p_2$ and the intervening minimum by $b$.

The revised argument uses
$$
p_1\le 3/4,\qquad p_2\le 2\sqrt3/\pi,\qquad
b\ge 3/(2\pi),\qquad
g(-1)\ge3/(2\pi),\quad g(1)\ge3/7 .
$$
The trough involves a wholly central segment. For $g(-1)$ the part $[-1,0]$ has mean $1/2$ and the remaining central part has mean at least $3/(2\pi)$. Since $3/(2\pi)>7/15$, the endpoint product exceeds $1/5$. Adding variations along the four monotone pieces gives
$$
\exp\!\left(\tfrac12\operatorname{Var}_{[-1,1]}\ln g\right)
=\frac{p_1p_2}{b\sqrt{g(-1)g(1)}}
\le \frac{(3/4)(2\sqrt3/\pi)}{3/(2\pi)}\sqrt5=\sqrt{15}.
$$
For $v=F(t)$, $z=F(x)$, the singular logarithm becomes $\ln|z-v|-\ln g(F^{-1}(v))$. On each half-cell of length $1/(2n)$ the midpoint deviation of the second term is bounded by its variation on that half-cell. Integration and multiplication by $n$ therefore cost at most **half** the full variation. The increasing inverse preserves variation. Combining with §1 yields
$$
\prod_{i=1}^n |x-F^{-1}(v_i)|
 \le 2\sqrt{15}\,\exp(n(1-3\ln2)).
$$
If $x$ is itself a midpoint quantile the conclusion holds directly. These checks include $n=1$, where $x=0$ is exactly that node.

## 3. The Bessel estimate and a finite comparison point

Set $Y_n(t)=\sqrt t\,J_n(t)$, $q_n=1-(n^2-1/4)/t^2$ and $E_n=Y_n'^2+q_nY_n^2$. The Bessel equation gives $E_n'=2(n^2-1/4)Y_n^2/t^3$. The sign reverses between orders zero and one, as required. At $t=1$ the alternating series bounds are $3/4\le J_0(1)\le49/64$ and $7/16\le J_1(1)\le1/2$. In particular $-1/8\le Y_0'(1)=J_0(1)/2-J_1(1)<0$ and
$$
E_0(1)\le 1/64+\tfrac54(49/64)^2=12261/16384<3/4.
$$

For $a=(n+1/2)/t$ the series recurrences on $(Y_n,Y_n')$ are
$$
Y_{n+1}=aY_n-Y_n',\qquad Y_{n+1}'=Y_n-aY_{n+1}.
$$
Thus the map on column vectors is $S(a)R S(a)$, where $S(a)(u,v)=(u,v-au)$ and $R(u,v)=(-v,u)$. The shear norm is at most $1+a$ by the triangle inequality. The squared norm grows by at most $(1+a)^4$. The sum of $a$ for $0\le n<\nu$ is $\nu^2/(2t)$. Since $q_0\ge1$ and $q_\nu\le1$, for $t\ge s\ge2\nu$ one obtains
$$
E_\nu(s)\le E_\nu(t)\le
Y_\nu(t)^2+Y_\nu'(t)^2\le
\exp(2\nu^2/t)E_0(t)\le \exp(2\nu^2/t)E_0(1).
$$
Each inequality has the needed direction. The limit in the text is valid with an elementary modulus.

In fact a single finite choice suffices. Put $t=\max(s,1024\nu^2)$. Then $2\nu^2/t\le1/512$, so the geometric series majorant gives
$$
E_\nu(s)\le\frac{512}{511}\,\frac{12261}{16384}
 =\frac{12261}{16352}<\frac34.
$$
Since $q_\nu(s)\ge3/4$ even at $s=2\nu$, this proves $|Y_\nu(s)|\le1$ and $|J_\nu(s)|\le s^{-1/2}$ uniformly. No comparison of asymptotic expansions in variable order is involved.

## 4. Root placement and the final constant

For completeness, the sign in the zero count can be verified from the turning-point differential equation. With $a^2=\nu^2-1/4$, $Y=Y_\nu$, convexity before $a$ and integration of $Y''(a-h)\ge (2h/a)(Y(a)-hY'(a))$ for $0\le h\le a^{1/3}$ give $Y'(a)\ge(3/5)a^{-1/3}Y(a)$. Let $p=\sqrt{1-a^2/s^2}$ and $s_0^2=a^2+a^{4/3}$. The constant-frequency comparison at $p_0=p(s_0)$ has positive derivative up to $s_0$ because $p_0(s_0-a)<1/2$ and $Y'(a)/(p_0Y(a))\ge3/5>\tan(1/2)$. The correction to the derivative has nonnegative cosine kernel until any first zero. This proves positivity through $s_0>\nu$.

With $w=I_a(s)=\int_a^s p$, $V=\sqrt p\,Y$ and $b=p'/(2p^2)=a^2/(2(s^2-a^2)^{3/2})$, the phase $\theta=\arg(V_w+\mathrm iV)$ satisfies $\theta_w=1+q\sin^2\theta$ where $q=-b_w-b^2>0$. The initial angle is less than $\pi/2-1/3$, $w_0>1/4$ and $\int_{w_0}^w q\le b(w_0)=1/2$. These give $\theta<w+\pi/2-1/12$. Since $\partial_a I_a(s)=-\arccos(a/s)$, replacing $a$ by $\nu$ costs at most $\pi/[8(\nu+a)]<1/12$. The phase floor counts zeros including the right endpoint. Thus the count up to $s$ is strictly below $1/2+I_\nu(s)/\pi$ for $s\ge\nu$.

On $[\nu,2\nu]$ substitution in the outer density gives $\nu(1-F(\nu/s))=I_\nu(s)/\pi$. At the $i$th zero $j_i$ the left side therefore exceeds $i-1/2$. The original positive quantile $r_i$ defined by $\nu(1-F(r_i))=i-1/2$ satisfies $r_i>\nu/j_i$. The number $L$ of prescribed roots is strictly below $1/2+\nu/4<(\nu-1)/2=m$ for $\nu\ge7$. For $i\le L$ put $b_i=\nu/j_i$, and otherwise $b_i=\min(r_i,1/2)$. Then
$$
P(z)=\prod_{i=1}^m(1-b_i^2 z/\nu^2)
$$
has exactly the sign changes of $J_\nu$ in $(0,2\nu)$, since the positive Bessel zeros are simple. A zero at $2\nu$ or several coincident clipped roots leave the endpoint product nonnegative by continuity. Every changed $b_i$ lies between $1/2$ and $r_i$, so for $x\in[0,1/2]$ each changed factor satisfies $|x^2-b_i^2|\le|x^2-r_i^2|$. Unmoved nodes, including any at the endpoint, preserve equality. The odd number of quantiles gives the single central factor $x$.

For $s\ge2\nu$, set $x=\nu/s$. The angular spherical multiplier is $\phi(s)=2^\nu\nu!s^{-\nu}J_\nu(s)$ with continuous value $1$ at zero. Using the concave-log bound $\nu!\le\mathrm e\sqrt\nu(\nu/\mathrm e)^\nu$ and the preceding estimates gives
$$
\begin{aligned}
|P(s^2)\phi(s)|
&=\nu!(2/\nu)^\nu |J_\nu(s)|\,x\prod_i|x^2-b_i^2|\\
&\le 2\sqrt{15}\,\mathrm e\sqrt{\nu/s}\,2^{-2\nu}
\le \mathrm e\sqrt{30}\,2^{-2\nu}<15\cdot2^{-2\nu}.
\end{aligned}
$$
An exact numerical check is $\mathrm e\le65/24+1/100<49/18$ by summation through $1/4!$ and a geometric tail from $1/5!$. Then $30\cdot49^2=72030<72900=225\cdot18^2$. Consequently the non-strict bound $B=15\cdot 2^{-2\nu}$ is admissible.

## 5. Interpolation, cutoff, and arithmetic uniformity

In the revised Lemma 19 the divided-difference formula has the correct simplex normalization. Integrating the last variable replaces the initial node by the last node at its upper face and leaves the initial node at its lower face. The difference is divided by $t_\ell-t_0$. This equals the divided-difference recurrence, since the sum is symmetric in its nodes. The simplex volume $1/\ell!$ cancels the factorial in the sum of the inverse separation bounds. At order zero both sides are a single value. Returning from the simplex average to $f^{(\ell)}(0)$ costs at most the integral of $|f^{(\ell+1)}|$ on $[0,r]$.

The bad occupied parameters on any segment are contained in its last $\alpha r$ of occupied length. On a good segment, even after $\ell$ choices the remaining occupied length is at least $\alpha r-2\ell\sigma>\alpha r/2$ with $\sigma=\alpha r/(4(\ell+1))$. Its integral of $|h|$ is at most $rA(x)$. Hence a further admissible point exists. This formulation requires integration only over finite unions of intervals formed by grid cells and the excluded neighborhoods. If $A(x)=0$, continuity on occupied interiors suffices. The argument avoids any need to choose intermediate derivative points as functions of $x$.

For the largest colour class $X=1_E$ of mean $\rho$, let $g=X*\sigma_D$ and $\eta=\int_Eg$. The new angular frequency cutoff is $N=\nu 2^{6D^2}$. The bound $s|\phi(s)|\le\nu$ and Parseval give $\|g-g_N\|_2\le \nu\sqrt\rho/N$. Thus $\eta\le2^{-6D^2}$ would imply $\|g_N\|_{1,E}\le2^{1-6D^2}$. The moment estimates $c_j\ge D^{-j}$ and $c_{2j}/c_j^2\le4^j$ together with $2m+1=\nu$ give the two interpolation costs
$$
2^{5D^2+6D+3}\|g_N\|_{1,E}\le2^{-D^2+6D+4},
\qquad
2\cdot3^m 2^{-3D}\le2^{1-5D/2}.
$$
Both are strictly below $2^{-2D-5}$ at $D=16$ and thereafter. Omitted nonzero modes have multiplier zero and $B\ge0$. The pairing is therefore at least $\rho^2-B(\rho-\rho^2)\ge\rho^2/16\ge2^{-2D-4}$ when $k\le2^D$ and $kB\le15/16$. This contradiction gives agreement strictly above $2^{-6D^2}$.

Several details ensure uniformity of the real estimates in the dimension.

* The phase uses $Y'^2+p^2Y^2\ge p_0^2Y(1)^2$ on $[s_0,2\nu]$ by monotonicity, with $Y(1)\ge2^{-\nu-1}/\nu!$ by alternation. Since $Y'^2+p^2Y^2=p((V_w-bV)^2+V^2)$ and $b\le1/2$, also $V_w^2+V^2\ge4p_0^2Y(1)^2/9$. This supplies an explicit lower bound for the angle denominator. Crossings are ordered and the speed in $w$ is at least one.
* The density formula gives $w(t)\ge(1-|t|)/\pi$ on both pieces. On $[u,v]\subseteq[-1,1]$ this dominates $\min(t-u,v-t)/\pi$, hence $F(v)-F(u)\ge(v-u)^2/(4\pi)$. This controls inversion at the endpoints, where the density vanishes.
* Logarithm truncation below $\ln\delta$ costs at most $9\delta/4$ for the mixture by $w\le9/8$. For a fixed arcsine law the mass of an interval of length $2r$ is at most $8\sqrt r$, obtained by integrating the endpoint square-root bounds on both half-intervals. The corresponding truncation error is at most $16\sqrt\delta$. Both bounds tend to zero uniformly. The comparison point in §3 can be chosen by one finite maximum.

These are arithmetic bounds for the ingredients of the stated $\mathsf{ACA}_0$ argument. Endpoint equality of coded reals may be handled by arithmetical comprehension. Neither Bessel zeros nor quantiles enter the graph coordinates.

## 6. Consequence for the finite graph

Write $d=D+r$ with $D=4\lfloor d/4\rfloor$ and $0\le r\le3$. Then $\nu=D/2-1$ is odd, $\nu\ge7$, and
$$
k=2^{2\nu-4}=2^{D-6}\ge2^{d-9},\qquad
kB=15/16.
$$
Equality in the dimensional rounding occurs when $r=3$. The graph will have $k+1$ colours, preserving the strict inequality in that case. With $u=2^{6D^2}$, the infimum of periodic agreement is at least $1/u$. Theorem 1 of [*Finite rational distance graphs from averages over integer spheres*](https://github.com/elliotglazer/peano-proofs/blob/public-v1.39.0/releases/v1.17.0/lattice.tex) gives $\mu_k\le m_k+1/(32u)$, hence $m_k\ge31/(32u)>0$. Its bound $L=2^{26}u+32\lceil\log_2D\rceil$ is independent of the palette. Thus $DL<D2^{27+6D^2}<2^{7d^2}$, since $27+\log_2D<D^2$ for $D\ge16$. This bounds the graph order, absolute coordinate numerators and common denominator as claimed. Padding coordinates by zeros preserves unit distances. A vertex-minimal non-$k$-colourable induced subgraph has chromatic number exactly $k+1$ by restoring a deleted vertex with a fresh colour.

The same interpolation identity applies in Proposition 26 without changing its numerical constants. Explicit zero padding of low-dimensional cut sites preserves all pairwise distances. The revised uniform bound uses none of the individual-dimensional certificate data.
