# A finite zero test for all number fields

Working derivation, 16 December 2026. This isolates the first-order conclusion from the analytic contradiction. The estimates required of the continuation are stated explicitly.

## The analytic input and a uniform disk

Present $K$ by a monic irreducible $f\in\mathbb Z[x]$ of degree $d>0$. Write $D$ for the absolute field discriminant and $a_n$ for the number of integral ideals of norm $n$. Put $H(s)=(s-1)\zeta_K(s)$. Use the following input.

1. $H$ is entire with $\log^+|H(s)|\le C_K(1+|s|)^2$.
2. On $\Re s=-1/2$ the functional equation gives $|\zeta_K(s)|\le D\,3^d |s+2|^d$. Indeed each real factor contributes $|s|/(2\pi)$ and each complex factor contributes $|s(s+1)|/(2\pi)^2$. The reflected series has modulus at most $\zeta(3/2)^d\le3^d$.

For rational $T$ take $c=2+iT$. Throughout $|s-c|\le9/4$ one has

$$ |H(s)|\le B=D\,3^d(7+|T|)^{d+1}. $$

On both edges of $-1/2\le\Re s\le3/2$ divide by $(s+2)^{d+1}$ and use $|s-1|\le|s+2|$. Apply maximum modulus after multiplication by $\exp(-\epsilon s^4)$ on tall rectangles. On the vertical edges $\Re(s^4)\ge-41$, and on the horizontal edges the negative quartic beats the quadratic growth. Let $\epsilon$ decrease to zero. To the right of this strip the series suffices directly. The disk lies in the union of these regions.

## The record

Besides the field choose rationals $T,a,r$ with $0<a<1$ and $0<r<\min(a,1-a,|a-1/2|)$. Put $y=a+iT$. Take integers $J\ge k\ge1$, $L,U,V\ge1$. For each $1\le n\le L^4$ put

$$ x=(n-1)/(n+1),\quad u=2\sum_{j=0}^{U-1}\frac{x^{2j+1}}{2j+1},\quad b=\frac{2x^{2U+1}}{(2U+1)(1-x^2)}, $$

$$ e=\sum_{j=0}^{V-1}\frac{(-iTu)^j}{j!},\qquad \eta=|T|b+(|T|u)^V/V!. $$

Then $0\le\log n-u\le b$ and $|n^{-iT}-e|\le\eta$ by the real parameter integral remainder for the unitary exponential. Use $0^0=1$. Set $w_{-1}=b_{-1}'=0$ and for $0\le j\le J$ form

$$ w_j=\sum_{n\le L^4}\frac{a_n}{n^2}\frac{(-u)^j e}{j!},\qquad
 b'_j=\frac{4^j3^d}{L}+\sum_{n\le L^4}\frac{a_n}{n^2}\frac{(u+b)^j-u^j+u^j\eta}{j!}. $$

Here $u,b,e,\eta$ in a summand are the values for that $n$. These are a center and error for the Taylor coefficient of $\zeta_K$ at $c$. For the omitted terms use $(\log n)^j/j!\le4^j n^{1/4}$ and $n^{-1/4}\le1/L$ in the tail of the $3/2$ series.

Re-expand the following polynomial at $y$ using the binomial theorem.

$$ P(s)=\sum_{j=0}^J ((c-1)w_j+w_{j-1})(s-c)^j=\sum_{j=0}^J p_j(s-y)^j. $$

On $|s-c|\le2$ the error is at most

$$ E=9B(8/9)^{J+1}+\sum_{j=0}^J2^j((1+|T|)b'_j+b'_{j-1}). $$

The first term bounds the tail of $H$ by Cauchy's estimate. For a complex rational $z$ let $|z|_\infty$ be the maximum of its two absolute coordinates and $|z|_1$ their sum. The test accepts precisely when

$$ |p_k|_\infty r^k>E+\sum_{j\ne k}|p_j|_1 r^j. $$

Checking irreducibility can use Gauss's lemma and the coefficient bound on monic factors from the root bound. The integral basis is found in the finite quotient of the trace dual by the power order. Enumerate subgroups of $\mathcal O_K/n\mathcal O_K$ of index $n$ invariant under multiplication by the integral basis to compute $a_n$. The test is primitive recursive, with no oracle for equality of real numbers.

## Why it is exact

On $|s-y|=r$ we have $|s-c|\le 2-a+r<2$. The strict inequality gives exactly $k$ zeros of $H$ inside by Rouché's theorem. Every point of the disk is in the open strip off the critical line.

Conversely let $\rho$ be such a zero of order $k$. Choose $r>0$ rational so small that the leading term of $H$ about $\rho$ dominates the sum of all other terms on this circle even in the indicated coordinate norms. This is possible because the tail is $O(r^{k+1})$. Require also that the doubled disk lie strictly inside the allowed half-strip. A sufficiently close rational complex center $y$ preserves strict dominance by continuity and a common Cauchy majorant. In particular $2r<a$. For this fixed $T$ and $y$ take $J$, then $L$, then $U,V$ large to make $E$ arbitrarily small. Since $|s-y|\le2r$ lies in $|s-c|\le2$, the sum of the coefficient errors in the $1$-norm weighted by $r^j$ is at most $2\sqrt2 E$. This includes all terms above degree $J$. Hence the strict test eventually succeeds. Multiple zeros need no splitting or simplicity assertion.

The desired PA theorem is the rejection of every record, including all degrees and all rational heights in one sentence. This equivalence alone does not prove rejection.
