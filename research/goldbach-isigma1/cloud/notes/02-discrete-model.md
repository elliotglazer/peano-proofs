# Keep the geometric period at the actual target

Improvement on the buffer argument in [01-design.md](01-design.md).
The variable large period $m$ there can be replaced by $N$ itself.
On each major arc change the reference wave from $N/z$ to
$$G_N(\beta)=(1-\exp(-1/N)\mathrm e(\beta))^{-1}.$$
The exponential series remainder for $v=z/N$ has absolute value
$\le |v|^2$ when $|v|\le1$. Here $|v|\le6L^2/N\le1/2$,
so the change costs at most two, before a factor $|\mu|/\varphi\le1$.
There is sufficient room in the $.0031N/L$ bound since the scalar
comparison actually gives less than $.003091N/L$ for the unmodified
wave. In particular we need not change the other pointwise estimates.

The integral over the centered unit period of
$G_N(\beta)^3\mathrm e(-N\beta)$ is
$(N+1)(N+2)/(2\exp(1))$, by counting the weak compositions of $N$
into three parts. Truncate at any $h\ge N$ before cubing.
The geometric ratio and a uniform finite error suffice for the limit.

For $|\beta|\le1/2$ the denominator has modulus at least
$2\exp(-1/(2N))|\sin(\pi\beta)|$. Use
$\sin x\ge x-x^3/6$ on $[0,\pi/2]$. When $|\beta|\le1/10$ this
gives a denominator $\ge6|\beta|$, and on the rest of the period
it gives $>1/4$. The cost of discarding $|\beta|>\delta_q$ from
that period is at most
$$\frac{1}{216\delta_q^2}+64,\qquad
\delta_q=\frac{2K}{\varphi(q)N}.$$
After summing all centers with the cube of their principal weights
the cost is $\le QN^2/(864K^2)+64Q<.0012N^2$. This leaves the
major model above $.2305N^2$, since $.63/2.71829-.0012>.2305$.
The earlier design used a reciprocal tail at $.0011N^2$ and a buffer.
Retain its arithmetic and all the other budgets.

Finite comparisons for the sine follow by pairing each positive
term from $x^5/5!$ onwards with its next negative term. Every
truncation ending on a pair has residual after $x-x^3/6$ nonnegative.
The Cauchy modulus for sine suffices to pass that inequality. No
angular partition on irrational endpoints is used.
