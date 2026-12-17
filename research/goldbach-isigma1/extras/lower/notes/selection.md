# Working calculations on active conductors and a near-tight example

17 December 2026. Earlier [odd-frequency method](../../odd/short.tex), [new argument](../lower.tex).

Start with the normalized squared length $s/T$ of the shortest vector in $(k,B(2k\alpha-a))$, $B=3.142T$. The reduced companion is $w$. The odd choice has a full character average and $X\le\sqrt{s}$, while the even choice can double the vector at half the number of characters. A large odd choice sets the main restriction. If $k$ is odd and the shortest vector is long enough, choose $w$ or adjust $w$ by one copy of the shortest vector, keeping the first coordinate even. Changing the vector by that multiple preserves the absolute determinant. If $w$ has odd first coordinate, it matters that the sign minimizes the absolute dot product with the shortest vector. That upper bound is then $s$.

Let $z$ be the cap in units of $\sqrt T$ for the odd branch. Squaring and resolving the companion into orthogonal components, a sufficient cap on the even branch is
\[
 2\sqrt{\max\{3.142^2/z^2+z^2,\ 7\cdot3.142\sqrt3/6\}}.
\]
Here the first term comes from the lower switching point and the second from the upper limit $2B/\sqrt3$. The sizes on the two branches become comparable after taking into account the slope loss and character count. Early values $z=1.65$ give an even cap just below $5.04$, but the odd estimate is then larger. At $z=1.62$ the displayed cap is below $5.06$.

The active mean has two savings besides its smaller list size.

* At $q=4$, $-1$ coincides with the order-two unit $1+q/2$. Only odd characters are active. For every other multiple of four the two parities occur equally often on the active list, since the complete sums at $-1$ and $-(1+q/2)$ vanish. This supplies the same $2.12$ digamma deduction as in the ordinary average, with the exceptional case covered by large $r$.
* For odd $p^a\Vert q$, a fraction $1/\varphi(p^a)$ of active characters descends to $q/p^a$. Their positive contribution to the upper bound on the Euler terms at powers of $p$ is at most $2\log p/(\varphi(p^a)(p^u-1))$. Because $p\ge3$ and $u>1$, this is at most $a\log p/\varphi(p^a)$. Even when a character descends at several primes, each such prime removes a different factor of its possible conductor. These credits therefore add. In a finite list one can equivalently verify that the product of all quotients $q/d$ is divisible by the product of $(p^a)^{n_p}$ for all odd $p^a\Vert q$, with $n_p$ the number of corresponding descents. The [examples](../checks/conductors.out) include strict divisibility and overlapping descents.

## An obstruction to the pair of caps 1.62 and 5.05

Take $N=2^{28}+1$, $T=N/2$, $k=18769$ and $\alpha=1/(2k)$. This is minor because $24/T<\alpha<1/430-24/T$, and any major center distinct from zero is at distance at least $1/430$ from zero.

At an arbitrary odd denominator $q$, shifted or not, the squared length is
\[
           X^2=q^2+(\pi T/k)^2(q-kj)^2,\qquad j\in\mathbb Z .
\]
If $q=kj$, then $q\ge k$. Otherwise the length is at least $\pi T/k$. Both exceed $1.62\sqrt T$. For $4\mid q$ and $b$ coprime to $q$ the length is
\[
           X^2=q^2+(\pi T/k)^2(q-2kb)^2 .
\]
Here $b$ is odd and any translation by $1/2$ would merely change it by an even integer. The last difference is 2 modulo 4. At absolute value 2 it requires $q\ge2k-2$. At absolute value at least 6 the lower bound is larger. Thus the least length in the even branch is attained by $b=1$, $q=2k-2$. It satisfies
\[
 5.053\sqrt T <2\sqrt{(k-1)^2+(\pi T/k)^2}<5.054\sqrt T.
\]
The advertised rational cap $5.06$ also covers the substitution $3.142$ for $\pi$. These comparisons use only the elementary bounds for $\pi$ in [O](../../odd/short.tex). This example concerns the pair of approximation inequalities for these two specified types of denominator. It gives no obstruction to a different analytic method or to reducing the conductor range by a different argument.

