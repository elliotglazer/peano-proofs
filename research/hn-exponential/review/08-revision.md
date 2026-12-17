# Addendum on the improved constant in D18.3

**Version and scope.** I compared the complete text of D18.3, SHA-256
`9557ef23b3fc7bc37b60a0481875fe29c58fc27fe847e11dca5993790bf9256c`,
with the version of SHA-256
`6a71921dbd605ea93b79f211c231714f20e6c1410329afccd03f13c21e895062`.
This addendum checks the revised claims in the abstract, introduction and §§10.1–10.7. The earlier review stands for the unchanged arguments.

**Verdict.** The fourfold increase in the excluded palette size is justified. With $D=4\lfloor d/4\rfloor$, D18.3 obtains an induced rational graph with

$$
\chi(G)=2^{D-6}+1>2^{d-9}\qquad(d\ge16)
$$

and retains the order and coordinate bound $2^{2^{7d^2}}$. I found no mathematical objection requiring a change. The following checks include an entirely finite way to close the new Bessel estimate.

## Uniform Bessel bound

For $Y_n(t)=\sqrt{t}\,J_n(t)$ the derivative of the proposed energy is indeed $2(n^2-1/4)Y_n^2/t^3$. The change of sign between orders zero and one is essential. For $t\ge1$, the ordinary squared norm at order zero is bounded above by $E_0(t)\le E_0(1)$. At positive order the ordinary squared norm bounds the energy from above. The alternating series give

$$
-\tfrac18\le Y'_0(1)=J_0(1)/2-J_1(1)\le-\tfrac7{128},
\qquad E_0(1)\le\frac{12261}{16384}<\frac34.
$$

At fixed $t$ the change of order is the matrix

$$
\begin{pmatrix}a&-1\\1-a^2&a\end{pmatrix}
=
\begin{pmatrix}1&0\\-a&1\end{pmatrix}
\begin{pmatrix}0&-1\\1&0\end{pmatrix}
\begin{pmatrix}1&0\\-a&1\end{pmatrix},
\qquad a=(n+1/2)/t.
$$

Both recurrences follow by differentiation of the series. Squaring the norm bound gives $(1+a)^4$ per step, hence a factor at most $\exp(2\nu^2/t)$ for all $\nu$ steps. The comparison for $t\ge s\ge2\nu$ uses monotonicity of $E_\nu$ only after fixing the order. It passes to the limit for each $\nu$ with no interchange of two limits.

In fact take $t=\max(s,1024\nu^2)$. Then $\exp(2\nu^2/t)\le512/511$ by comparison with the geometric series. Consequently

$$
E_\nu(s)\le \frac{12261}{32\cdot511}
          < \frac{12264}{32\cdot511}=\frac34 .
$$

The coefficient of $Y_\nu(s)^2$ is at least $3/4$ even at $s=2\nu$, so $|J_\nu(s)|\le s^{-1/2}$. This proof is uniform at $\nu=7$ and at arbitrarily large orders. It uses neither Bessel asymptotics nor the polynomial that will use this estimate.

## Logarithmic midpoint and variation bounds

After the nearest-integer translation, reflection and extension to whole symmetric cells, the off-center error is bounded by the centered one. The central pair contributes a change at most $-4h^2$ and the other cells at most $4h^2/3$. At a tie the singularity is a node and the product vanishes. Endpoints of added cells have integrable logarithms. For the centered interval $[-N,N]$ the error is

$$
2\left(\ln\frac{(2N)!}{4^N N!}-N\ln N+N\right)
=\ln 2+2(R_{2N}-R_N).
$$

Strict convexity of $1/x$ gives $(n+1/2)\ln(1+1/n)>1$, so $R_{2N}<R_N$ for every $N\ge1$. This yields the strict upper bound $\ln2$ even for the smallest symmetric extension.

For the transport under $F$, the numerator of $g'$ has signs $+,-,+,+,-$ in the weak sense at $-1,-1/2,0,1/2,1$. At $0$ this follows from $\int_0^x(w(t)-w(0))\,dt\ge0$, and at the two cusps from the maximal density there. Its derivative $(t-x)w'(t)$ controls the two outer peaks and the intervening minimum. Monotonicity on $[0,1/2]$ follows by taking averages of the increasing central density. This handles $x=0$ and $x=1/2$ even when a turning point lies at a breakpoint.

The minimum between the peaks averages only central densities, hence $b\ge3/(2\pi)$. The average from $-1$ to $x$ combines the mean $1/2$ on $[-1,0]$ with a central piece, so $g(-1)\ge3/(2\pi)$. With $g(1)\ge3/7$ this gives $g(-1)g(1)\ge1/5$. The peak bounds yield

$$
\frac{p_1p_2}{b\sqrt{g(-1)g(1)}}
\le \frac{(3/4)(2\sqrt3/\pi)\sqrt5}{3/(2\pi)}=\sqrt{15}.
$$

The error from the continuous part of the transformed logarithm costs half its variation, at most $\ln\sqrt{15}$. Combining with $\ln2$ gives precisely $2\sqrt{15}$ in the product. The unchanged one-sided Bessel count still moves the prescribed roots in the direction that decreases the product, including a possible zero at $2\nu$.

## New constant and the graph

The residual power of $\nu/s$ is one, since $2m=\nu-1$. It supplies the central quantile. On the tail the prefactors are now bounded by

$$
\mathrm e\sqrt{\nu/s}\,(2/\mathrm e)^\nu\,
2\sqrt{15}\,\exp(\nu(1-3\ln2))
\le\mathrm e\sqrt{30}\;2^{-2\nu}.
$$

The numerical margin is sufficient. The exponential series through order four and a geometric remainder give $\mathrm e\le65/24+1/100<49/18$, and $30\cdot49^2<225\cdot18^2$. Thus the multiplier bound uses $B=15\cdot2^{-2\nu}=60\cdot2^{-D}$. The new $k=2^{D-6}$ gives exactly $kB=15/16$. At the lowest dimension $D=16$ this is $k=1024$, and at $d=D+3$ the rounding uses all three remaining powers of two. Vertex minimality supplies the strict extra colour in every case. The lattice theorem accepts this palette with the same $u=2^{6D^2}$.

## Simplex formula, cutoff and arithmetic scope

Integrating the last simplex variable gives the two claimed faces with opposite signs and divisor $t_\ell-t_0$. The recurrence is valid for arbitrary distinct nodes, so the reordered upper-face tuple is legitimate. Sorting is needed only for the denominator estimate. Multiplication by $\ell!$ normalizes the integral and yields the factor $(2/\sigma)^\ell$. Every averaged argument lies in $[0,r]$, bounding the discrepancy from the derivative at zero by the integral of the next absolute derivative. The rule at order zero also agrees. For arithmetic induction one may fix the initial function and full node list, and prove the identity for each length and all ordered subtuples of that list. This uses only number indices and bounded integrals with the original data as parameters.

The cutoff $N=\nu\,2^{6D^2}$ gives $\|g-g_N\|_2\le(\nu/N)\|X\|_2$. This error is charged in the occupied-set norm of $g_N$. The lower bound for the differentiated pairing already allows all omitted nonzero multipliers to be zero, since $B\ge0$. No derivative loss is imposed on the cutoff error. The two upper bounds $2^{-D^2+6D+4}$ and $2^{1-5D/2}$ are each below $2^{-2D-5}$ for $D\ge16$.

The angle calculation has an explicit denominator bound. In its notation $Y'^2+p^2Y^2=p((V_w-bV)^2+V^2)\le(9/4)(V_w^2+V^2)$ for $x\ge x_0$, using $0\le b\le1/2$. The new lower bound $p_0^2Y(1)^2$ transfers to the angle vector with factor $4/9$. Also $1-|t|\ge\min(t-u,v-t)$ on $[u,v]\subseteq[-1,1]$, so the stated density lower bound gives the claimed inverse-quantile modulus. Both estimates support the uniform $\mathsf{ACA}_0$ argument. The graph search remains integer arithmetic.

The added zero-padding convention for cut sites matches the independent calculation in the original review. The table, scalar inequalities and smaller-graph thresholds are unchanged. This addendum is a mathematical comparison of the two texts. It does not independently authenticate the new supplement links or certify a formal derivation.
