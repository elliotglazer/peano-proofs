# Addendum on the fourfold gain in Corollary 18

**D18.3.** *Finite six-chromatic unit-distance graphs in the plane and exponential bounds in higher dimensions*, Sections 10.1–10.6. The revised source has SHA-256 `9557ef23b3fc7bc37b60a0481875fe29c58fc27fe847e11dca5993790bf9256c`. The comparison source has SHA-256 `6a71921dbd605ea93b79f211c231714f20e6c1410329afccd03f13c21e895062`.

**Verdict.** The revised argument proves $B=15\cdot2^{-2\nu}$ and supports $\chi(G)=2^{4\lfloor d/4\rfloor-6}+1>2^{d-9}$ for $d\ge16$. No blocking objection was found. An explicit finite choice in the energy argument below also removes the need to take a limit.

## Midpoints and variation

After scaling to unit cells, move the nearest integer to the origin and use symmetry to put the singularity at $0\le h<1/2$. A tie makes a node factor zero. Added cells for symmetrization have nonnegative midpoint error by concavity. The central pair changes the error by at most $-4h^2$ and all outer pairs together by at most $(4/3)h^2$, since $-\ln(1-h^2/t^2)\le4h^2/(3t^2)$ for $t\ge1$. Hence the worst case on the enlarged interval is $h=0$.

For $2N$ symmetric cells the error is
$$
 2\left(\ln\frac{(2N)!}{4^N N!}-N\ln N+N\right)
 =\ln2+2(R_{2N}-R_N),\qquad
 R_n=\ln(n!)-(n+1/2)\ln n+n .
$$
Strict convexity of $1/t$ gives $(n+1/2)\ln(1+1/n)>1$, so $R_{n+1}<R_n$. The new strict bound $\ln2$ holds even for an endpoint singularity.

For the mixture distribution $F$ with density $w$, let $g(t)=(F(t)-F(x))/(t-x)$ with $g(x)=w(x)$, $0\le x\le1/2$. The derivative numerator $(t-x)w(t)-F(t)+F(x)$ decreases on both outer tails and increases on $[-1/2,0]$. Its signs at $-1,-1/2,0,1/2,1$ are respectively $+,-,\ge0,\ge0,-$. On $[0,1/2]$ monotonicity follows directly from averaging an increasing density, also at $t=x$. The pattern thus allows a minimum at $0$ when $x=0$ and a maximum at $1/2$ when $x=1/2$.

The first peak $p_1$ is at most $3/4$ by splitting at zero, the second $p_2$ at most $2\sqrt3/\pi$. The intervening minimum $b$ averages only central density, so $b\ge3/(2\pi)$. The mean on $[-1,0]$ is $1/2$, hence $g(-1)\ge3/(2\pi)>7/15$. Also $g(1)\ge3/7$ by the half-unit tail mass. Tracking both endpoints gives
$$
 \exp\!\left(\tfrac12\operatorname{Var}(\ln g)\right)
 =\frac{p_1p_2}{b\sqrt{g(-1)g(1)}}
 \le\frac{(3/4)(2\sqrt3/\pi)}{(3/(2\pi))/\sqrt5}
 =\sqrt{15}.
$$
The midpoint error of a function of bounded variation is at most half its variation in the sum normalization. Combining this with the $\ln2$ estimate yields the claimed factor $2\sqrt{15}$.

## Bessel energy and the product

Lemma 21 and the root placement are unchanged. At the $i$th zero the inclusive count still implies $i-1/2<\nu(1-F(\nu/j_i))$ and thus $r_i>\nu/j_i$. Repeated clipped factors at $2\nu$ cause no sign change on the open interval.

For $Y_n=\sqrt t\,J_n(t)$ one has $E_n'=2(n^2-1/4)Y_n^2/t^3$. Thus $E_0$ decreases while $E_\nu$ increases. Alternation gives $3/4\le J_0(1)\le49/64$ and $7/16\le J_1(1)\le1/2$. Consequently $|Y_0'(1)|=|J_0(1)/2-J_1(1)|\le1/8$ and
$$
 E_0(1)\le1/64+\tfrac54(49/64)^2=12261/16384<3/4 .
$$
The ladder identities send $(y,z)=(Y_n,Y_n')$ to $(a_n y-z,y-a_n(a_n y-z))$ with $a_n=(n+1/2)/t$. Each of the two shears has Euclidean operator norm at most $1+a_n$, and the intervening quarter turn preserves the norm. Squaring the norm and multiplying over all orders costs at most $\exp(4\sum_{n<\nu} a_n)=\exp(2\nu^2/t)$. The squared norm at order zero is at most $E_0(t)$, while at order $\nu$ it bounds $E_\nu(t)$ from above.

For $s\ge2\nu$ take $t=\max(s,1024\nu^2)$. Using $e^u\le(1-u)^{-1}$ for $0\le u<1$ gives the entirely finite estimate
$$
 E_\nu(s)\le E_\nu(t)
 \le e^{2\nu^2/t}E_0(1)
 \le\frac{512}{511}\frac{12261}{16384}
 =\frac{12261}{16352}<\frac34 .
$$
The coefficient of $Y_\nu(s)^2$ is at least $3/4$. This proves $|J_\nu(s)|\le s^{-1/2}$ including $s=2\nu$.

The remaining coefficient is at most $2e\sqrt{15}\sqrt{\nu/s}\le e\sqrt{30}<15$. Indeed $e<5/2+(1/6)/(1-1/4)=49/18$ and $30\cdot49^2<225\cdot18^2$. With $D=2\nu+2=4\lfloor d/4\rfloor$ and $k=2^{D-6}$, $kB=15/16$. The smallest order $\nu=7$ is included, and $D\ge d-3$ proves the uniform threshold. The lattice parameters and size estimate remain unchanged.

## Interpolation and arithmetic

Integrating the simplex formula in its last variable gives the two opposite faces divided by $t_\ell-t_0$. Subtracting the two lower-order divided differences and dividing by $t_\ell-t_0$ gives the full sum term by term. The identity is symmetric in distinct nodes, so the reordered first face is harmless. The simplex volume $1/\ell!$ cancels the factorial in the mean, giving the unchanged interpolation factor even at order zero. The explicit hypothesis $B\ge0$ covers omitted modes. At $N=\nu\,2^{6D^2}$ their norm is at most $\nu/N$ by Parseval and $s|\phi(s)|\le\nu$. Doubling the old first error leaves $2^{-D^2+6D+4}<2^{-2D-5}$ for $D\ge16$.

The lower bound $Y(1)\ge2^{-\nu-1}/\nu!$ follows by alternation. Monotonicity through $x_0$ and the increasing energy beyond it justify the positive bound $p_0^2Y(1)^2$ throughout the angle calculation. The central and outer density formulas both give $w(t)\ge(1-|t|)/\pi$. On $[u,v]$ this dominates $\min(t-u,v-t)/\pi$, hence $F(v)-F(u)\ge(v-u)^2/(4\pi)$. These supply the stated effective bounds. Sections 10.5–10.6 change the zero padding convention and references to the data, leaving all scalar tests and parameters intact. Zero padding preserves every squared distance. This addendum reviews the mathematical changes. The independent scalar computation is recorded in the original review.
