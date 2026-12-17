# Review 3 addendum. Corollary 18 in D18.3

**Version and scope.** This addendum checks the revisions in §§10.1–10.4 of D18.3, `double.tex` with SHA-256
`9557ef23b3fc7bc37b60a0481875fe29c58fc27fe847e11dca5993790bf9256c`.
The lattice theorem [IS, Theorem 1] remains an input. The separate numerical certificates of Theorem 25 are outside this check.

**Verdict.** The strengthened Corollary 18 passes. I found no lost factor at the endpoints, in the change of Bessel order or in the transfer to the finite graph.

## Midpoints and the two endpoints

For the symmetric interval with $2N$ unit cells, the error at the origin is
$2\ln((2N)!/(4^N N!))-2N\ln N+2N$. This is $\ln2+2(R_{2N}-R_N)$ with the revised $R_n$. Strict convexity of $1/t$ gives $R_{n+1}<R_n$. Moving the singularity by $0\le h<1/2$ changes the error by at most $-4h^2+4h^2/3$. A midpoint singularity gives zero product.

For $g(t)=(F(t)-F(x))/(t-x)$ write $c=3/(2\pi)$. The intervening minimum $b$ is on $[-1/2,0]$, so the entire averaging interval there has density at least $c$. Also $g(-1)=F(x)/(1+x)\ge c$, while the right tail gives $g(1)\ge3/7$. Consequently $g(-1)g(1)\ge9/(14\pi)>1/5$. The two peaks satisfy $p_1p_2/b\le(3/4)(2\sqrt3/\pi)/c=\sqrt3$. Summing the four monotone changes of $\ln g$ now gives
$$
 \exp(\operatorname{Var}(\ln g))=\frac{(p_1p_2)^2}{b^2g(-1)g(1)}\le15.
$$
At $x=0$ or $1/2$ the continuous value $g(x)=w(x)$ permits a turning point at the breakpoint. There is no jump contribution. The half-cell estimate therefore gives exactly the required factor $2\sqrt{15}$ after including the equally spaced midpoint error.

## Bessel energy and a finite check of the limit

For $a=(n+1/2)/t$ the order recurrence has matrix
$$
 \begin{pmatrix}a&-1\\1-a^2&a\end{pmatrix}
 =
 \begin{pmatrix}1&0\\-a&1\end{pmatrix}
 \begin{pmatrix}0&-1\\1&0\end{pmatrix}
 \begin{pmatrix}1&0\\-a&1\end{pmatrix}.
$$
The squared norm thus costs at most $(1+a)^4$. Summation gives the exponent $2\nu^2/t$. The energy derivative has opposite signs for order zero and positive orders, as required. Taking $t=\max(s,2048\nu^2)$ suffices even without passing to a limit. The alternating bounds at one and $\exp(z)\le(1-z)^{-1}$ for $0\le z<1$ yield
$$
 E_\nu(s)\le e^{2\nu^2/t} E_0(1)
 \le\frac{1024}{1023}\frac{12261}{16384}
 =\frac{12261}{16368}<\frac34.
$$
For $s\ge2\nu$ this gives $|J_\nu(s)|\le1/\sqrt s$. The central quantile supplies $x^{\nu-2m}=x$, and the constant after normalization is at most $2e\sqrt{15}/\sqrt2=e\sqrt{30}<15$. Indeed $e\le65/24+1/100<49/18$ and $30\cdot49^2<225\cdot18^2$.

## Uniformity and transfer

On the phase interval $p\le1$ and $0\le b\le1/2$ in Lemma 21. Hence
$p_0^2Y(1)^2\le Y'^2+p^2Y^2=p((V_w-bV)^2+V^2)\le2(V_w^2+V^2)$.
This controls the denominator of the angle derivative. The quantile modulus follows by integrating $w(t)\ge\min(t-u,v-t)/\pi$ on $[u,v]$.

In Lemma 19 the simplex has volume $1/\ell!$, so normalization introduces exactly the factorial needed in the divided difference, including order zero. In Lemma 20 the cutoff $N=\nu\,2^{6D^2}$ gives $\|g_N\|_{1,E}\le\eta+\nu/N\le2\cdot2^{-6D^2}$ under the contradiction hypothesis. The resulting bounds $2^{-D^2+6D+4}$ and $2^{1-5D/2}$ are each below $2^{-2D-5}$ for $D\ge16$. With $D=4\lfloor d/4\rfloor$, $k=2^{D-6}$ gives $kB=15/16$. Thus $u=2^{6D^2}$ and the lattice box are unchanged. The positive monochromatic weight forces more than $k$ colours. Vertex minimality gives $k+1>2^{d-9}$, including the tight residue class $d\equiv3\bmod4$.
