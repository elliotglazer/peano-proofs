# How to shorten the coefficient search

Mathematical working notes for GT (`growth.pdf`), 20 December 2026.

## Two uses of finite agreement

The argument with a partial agreement of the normalized Hecke trace is useful because it says exactly what a fixed level and a finite prime list prove. For a precision $b$, §7 (`growth.pdf#page=25`) does not need a joint eigencharacter on the rest of the algebra. The normalized trace is linear. This suffices to get the prescribed Fourier coefficients and the bound by the divisor sum everywhere else. The prime five cannot be deleted indiscriminately. The determinant list in MI may omit a good five, so a fresh prime argument is needed before applying the agreement statement at arbitrary precision.

When the full form is already available there is extra information. The good Euler factors have roots of absolute value $\sqrt p$. At the second cusp this saves a factor of $\sqrt N$ up to logarithms. I wanted a bound for the **same** approximant at precision four because all subsequent alternatives are expressed in terms of its indices.

## Choosing the disk and the weight

§9 (`growth.pdf#page=31`) uses the disk with center four and radius four. A Möbius change of variable sends $s=1$ to zero and $7/4$ to $12/37$. A bound for the full disk costs a power of the level concentrated at the left end. Multiplication by $N^{\alpha(s-1)}$ would move this cost to the other end. At the level of the Mellin integral this changes $w^{-z}$ into $(N^\alpha/w)^z$. It also multiplies the certified positive value at $7/4$ by $N^{3\alpha/4}$. The latter gain has to be kept in any optimization. This tilt alone still pays a large price near $s=8$.

The change that helped was moving the right endpoint in to three. Put $S(y)=3(1+y)/(3-y)$. The reciprocal of the new sampling radius is $19/9$. This is smaller than $37/12$ but improves the balance between the two ends of the circle. On the circle $|s|^2=3\Re s$. For a rational weight $P(s)=b(s-1)/(1+\lambda(s-1))$ the real part becomes a linear fractional function of $\Re s$. The target is a small bound on

$$
\sup_{0\le\sigma\le3}\{\Re P(s)+(3/2-\sigma)_+\}-P(7/4).
$$

The Taylor coefficients of $P(S(y))$ must be nonnegative for a separate reason. We only have an upper bound on the first several $d_{j,4}$ in a proof by contradiction. An arbitrarily negative value cannot be multiplied by a negative weight. Taking $b=3/5$ and $\lambda=1/5$ gives $12y/(15-y)$, which has the desired signs. The upper bound $7/8$ reduces to one quadratic with discriminant $-591$. After normalization the exponent is $89/184$. This leaves $3/184$ to absorb the two logarithms in $L^2$. The remaining factor is at most $2^{59}\sqrt N$. The inequality $19^{13}>2^{14}9^{13}$ then gives the stated cutoff.

§10 (`growth.pdf#page=33`) works with the finite beta inverse on every radius including the point $s=0$. For each precision there is a specified approximation by a polynomial. At the outer radius eight the majorants of §6 control the omitted tail on the whole smaller disk, uniformly in the beta index. This avoids division by the gamma function at zero. The coefficient estimate after composing with $S$ follows by finite root averages and a majorant at radius two. No minimum modulus of the deleted series is required.

For a given input take the minimum of the computed threshold of §9, the new level threshold of §10 and the earlier cutoff in [RA §4](../../../releases/bsd-rank-v1.0.0/rank-arithmetic.pdf). The new asymptotic bound can be larger on small levels. Detecting a positive coefficient at some index still permits a smaller nonzero coefficient of undetermined sign and precision.

## From a failed determinant to one failed comparison

The [interval notes](../teams/21/interval-notes.md), [growth notes](../teams/21/growth-notes.md) and [direct disk notes](../teams/08/residual-notes.md) give independent details of the finite tests. A mask at resolution $m$ lives on a new field with its own matrix. A failure may call for a different resolution or character. One may first derive an implication producing some failed mask, before proving the sign. A wrong order of proof here would make a primitive recursive extraction vacuous. The price at a spliced tap is handled at the last comparison by keeping the integral body and the seed unchanged, as in §5 (`growth.pdf#page=17`). This removes reliance on a forward reference in the earlier ray paper (`ray.pdf`).
