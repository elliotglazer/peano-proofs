# Why look at squared radius before real part?

This development note records the finite argument for [the gap](../gap.tex), including the parts that did not propagate the sharp constant. The disk in the earlier phase comparison has center $t=2^{-d}$ and radius $R=1-t$ at degree $d$. Normalize the initial value to one. Set
\[
 a=1-2t,\qquad D_d=R^2-|Z-t|^2,\qquad
 g_h(x)=f(x+h)\overline{f(x)},\quad z_h=f(h),\quad M_h=\mathbb E_xg_h(x).
\]
The derivative disk and its squared-radius identity read
\[
 \epsilon_h=a-\Re(M_h-2t z_h),\quad
 D_d=\mathbb E_h\epsilon_h,\quad
 2a\epsilon_h=D_{d-1}(g_h)+|M_h-2t z_h-a|^2 .
\]
The deficit on the right uses the mean divided by $z_h$.

## A candidate and two dangers

Take one binary character $\ell$ with the nearest allowed rotation $\gamma=e(t)$. The ratio across any coset switch is $\gamma$ or its inverse and the repeated difference on the character multiplies the integer exponent by $-2$. Thus $\gamma^\ell$ has exact degree $d$. Its mean $(1+\gamma)/2$ has squared-radius deficit
\[
            G_d=(1-2t)\sin^2(\pi t).
\]
We can multiply by the negative boundary sign on a binary quotient of rank $d$. Indeed for any normalized sign $s$ and $v=\mathbb E s(-1)^\ell$, the mean of $s\gamma^\ell$ is
\[
       \tfrac12(1+\gamma)\mathbb E s+\tfrac12(1-\gamma)v .
\]
The two complex directions are orthogonal over the reals. After subtracting $t$ the new squared deficit is a convex combination of those of the two real means. For a boundary sign the other mean is zero or $2t$, giving the same second deficit $G_d$. Both types of near-boundary examples therefore matter even though the pure two-point phase alone gives the sharp positive real loss.

A direct induction using the squared identity would give $D_d\ge G_{d-1}/(4a)$ whenever at least half of the derivatives are nonsign. The factor relative to $G_d$ is
\[
       \frac{1-4t}{(1-2t)^2}\cos^2(\pi t)<1.
\]
This misses a small amount for every $d$. The missing case is index two in the subgroup $B$ on which the squared derivatives are constant. The character $h\mapsto z_h^2$ on $B$ either gives a large imaginary contribution or is trivial. Triviality exactly puts us in the decomposition by one binary character. Here one cannot just treat $s$ as degree $d$. If $\gamma^{2^d}=-1$ then the two signs have the wrong top difference. Instead a progression of length $d+2$ must contain both values. This is enough to separate their real means. For index at least three the induction has the extra factor $4/3$, which pays for the two losses at $d\ge4$.

The other danger is the base at $d=3$. A derivative of cyclic order four can have $b_h=M_h\bar z_h=e(3/8)/2$, so the crude bound $3/4-|b_h-1/4|$ is about $.0505$, far below the cost required on three quarters of a two-group. But if $T(h,\cdot,\cdot)$ is the polar of this quadratic, the elements in the kernel of $h\mapsto T_h$ give either a large direct loss or actual periods. After passing to the quotient the order of $h$ is exactly the order of $T_h$. We can telescope four consecutive derivative values and get a constraint on $z_h^4$. That constraint separates the near-best cyclic contribution. At the threshold the only possible value is $z_h=-1$, which cannot occur on all of $H\setminus B$ unless $B=H$.

## Small prime slots

For an odd factor, estimating only by $|M_h|\le 1/\sqrt{m_h}$ loses at $m_h=3,5,7$. The exceptional ranks can be counted by lines. A nonzero row form of prime image order is a scalar multiple of $u\otimes u$ with an additive character $u$ of that prime order. Two such forms at independent characters have difference of rank two over the prime field. Outside any prime-image line $L$ there is thus at most one small-prime-image point per coset of $L$, even in an odd group of mixed exponent. The bound in the paper keeps the cheaper exceptional cost on each coset and the more expensive bound $1/6$ on its other points. This leaves three prime cyclic groups. At five, complete the translation to make the cubic odd. Its norm can exceed $.45$ only when all its values are in $\{0,1,-1\}$, so the normalizing factor has positive real part. At three, periodicity gives ninth instead of third roots. In exponent pairs the class $(1,5)$ really occurs. Its sum is bounded by $1+2\cos(4\pi/9)$ since the two nontrivial roots differ by four ninths of a turn.

## Real projection

For the [positive endpoint](../positive.tex), direction $h$ of prime order gives a sharper test. The derivative of the highest line degree $l$ has support density at least $2^{l-d}$. The loss on each active coset is at least $1-\cos(\pi 2^{-l})$. This gives the correct loss at $l=d-1$, including zero mean when $l=1$. For $l=d$ the odd-prime lines have better bounds by taking means of their derivatives. On a two-group an involution of lower degree exists except at order two. It is essential here to use the original polynomial. A symmetric multiadditive form need not have additive diagonal in composite degree. On exponent two, the repeated-difference identity gives the defect of the diagonal as $\Delta_h^d\Delta_k Q(0)$, which is zero. On an involution $h=2u$, multilinearity in the first two slots alone gives zero by moving the two to the other copy of $h$.

An equality phase has a sign of rotation on the active coset. Its derivatives inside the complement are normalized phases of degree at most $d-1$. Any actual change must occur on the entire active coset. This forces a sign character there. The only obstruction to extending it to the whole group would give the periodic integer progression $(0,1,0,-1)$ on a cyclic subgroup. Its $(d+1)$-fold difference has a value of magnitude $2^{\lfloor(d+1)/2\rfloor}$, too small to vanish modulo $2^d$. This obstruction is genuine for arbitrary choices of signs and is included as a diagnostic.

No exact second real value at the negative endpoint is asserted. The radius gives lower bound $R-\sqrt{R^2-G_d}$ on that loss and the independent binary rotation gives upper bound $G_d$ on its best possible lower bound. Both have order $4^{-d}$. A direct argument for that endpoint would have to distinguish a large negative mean from a nearby nonreal one.
