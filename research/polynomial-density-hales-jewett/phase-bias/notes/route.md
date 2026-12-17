# Finite phase averages · working proof notes

Edited account of the development and discarded estimates, 17 December 2026. The exact article arguments are in [the phase proof](../bias.tex) and [the kernel proof](../stability.tex).

## PB-N1 · A cube variance estimate

Suppose $f(0)=1$ and use the lift $f(x)=-\exp(\pi i\theta(x))$ with $|\theta|\le1$ and $\theta(0)=1$. An alternating sum of $\theta$ over the nonempty subset sums of $d+1$ increments must be an odd integer. With independent uniform increments the inputs at any two distinct nonempty subsets are independent uniform. Indeed their two binary coefficient rows have a minor of determinant $\pm1$, valid on any abelian group. There are $N=2^{d+1}-1$ nonempty subsets and their coefficients sum to $\pm1$. Consequently
\[
       1\le N\operatorname{Var}\theta+(\mathbb E\theta)^2
           \le N\mathbb E\theta^2 .
\]
Using $1-\cos(\pi\theta)\ge 2\theta^2$ gives a lower bound $2/N$ on $1+\Re\mathbb E f$. The cosine estimate follows from the chord bound on sine on $[0,\pi/2]$. This calculation leaves almost a factor of two. It is a diagnostic for why estimating an entire alternating cube in one operation is inefficient. No trigonometric inequality from this approach enters the proof.

## PB-N2 · Keep the phase at the basepoint

The inequality suggested by the target after multiplying by a common phase is
\[
     1-\Re\mathbb E f\ge 2^{-d}(1-\Re f(0)).
\]
Testing this on all constant multiples is a disk test. Write $z=f(0)$, $Z=\mathbb E f$, $t=2^{-d}$. For $g_h(x)=f(x+h)\overline{f(x)}$, the inequality at degree $d-1$ already gives
\[
          1-|Z|^2\ge 2t(1-\Re(Z\bar z)).
\]
Completing the square recovers the disk at degree $d$. The extra information from the full disk at each increment is
\[
   \big||Z|^2-2tZ\bar z\big|\le1-2t.
\]
It controls the imaginary direction as well as exposing a nonnegative error at each increment. There is no need to decompose the group by primes. In particular a polynomial on a cyclic group need not be an ordinary polynomial with coefficients in that group. The proof uses differences alone.

## PB-N3 · A first threshold, and why squares matter

In the [first proof](../drafts/01-bias.tex), with $D=(1-t)^2-|Z-tz|^2$, the derivative error and its imaginary part give
$\mathbb E|f^2-z^2|^2\le6t^{-2}D$. A nonconstant phase $u$ of degree at most $k$ satisfies $1-|\mathbb E u|\ge4^{1-k}$ by selecting one nonconstant derivative and paying a factor four in the squared triangle estimate. At $D\le t^4$ these estimates are inconsistent for nonconstant $f^2$. The remaining sign argument recovers the period subgroup.

A single exceptional increment is unnecessary. The set $B$ where the squared derivative is constant is a subgroup. If proper, a complement of density at least one half witnesses nonconstant squared derivatives, and the gap estimate one degree lower can be applied to all of them. This costs a factor at most four in the squared-radius deficit, while the next square threshold grows by four. The strictness comes from $1-2t<1$ and from the previous implication including equality. If $B$ is full, $f^2/z^2$ is a character, so the mean square of the imaginary part of $f/z$ is zero or one half. The positive case would force a deficit at least $(1-2t)/4$. Thus the threshold $t^2$ propagates from degree two without needing an estimate on a high-order character by itself.

The degree-two base requires keeping the small groups. At order four the cyclic refinement with value $3/8$ on a generator has a smaller radial deficit than the order-five example that gives the smallest real part among residual means. Discarding cyclic order four when maximizing the radius would give a false sharp constant. The [tables](../checks/disk.txt) include both orders.

## PB-N4 · A pair test and an invariant component

For a product mixture of spanning labels the constant-word entry at size two determines exactly the mean squared Euclidean deviation of the conditional label probability vector from uniform, multiplied by two. It does not force the mean discrepancy of the mass at zero to be of the same order. Moving the zero mass by $h$ and distributing $-h$ equally among the nonzero labels gives a one-site deviation $2h$ and a two-site excess $2h^2(1+1/(2^d-1))$. This costs a square root. With a separate one-site test the first variation can be removed by averaging over the general linear group and telescoping the remaining perturbation twice. The verification of that refinement is PB-09 of [the ledger](../RECORD.md).

It is also important that sharpness of an exceptional-mass coefficient be independent of how a positive matrix family happens to have been decomposed. A direct average of real entries alone cannot show that. The squared distance of the average of many disjoint switched Gram vectors from a fixed multiple of the unit vector for the zero word is linear in the kernel. The residual product law forces this distance to vanish in its own component. Any competing endpoint component has a lower bound from its inner product with the unit vector for the zero word. This proves minimality of the exhibited exceptional mass without a uniqueness assumption for the whole decomposition.

