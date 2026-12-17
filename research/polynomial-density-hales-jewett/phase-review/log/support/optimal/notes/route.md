# PC-D04 · The mixed-order degree improvement

This note documents the alternatives leading to [the article argument](../optimal.tex). It is a mathematical record of the approach, including limitations of the variants. All quantities used in the proof are defined again in the article.

## Why a single residue modulus is difficult

A Walsh character is a product of factors $1-2x_i$. Dividing its coefficients by a power of two $2^m$ and deleting terms of degree greater than $m$ changes its values by integers. A fixed prime-power root has an analogous divisibility in a cyclotomic ring. For order six the direct replacement fails. A primitive sixth root $\zeta$ satisfies $\zeta^2-\zeta+1=0$ and $1-\zeta$ is a unit. Even arbitrarily high powers of $1-X$ have norm one on this ring.

It is possible to bypass the issue by ordinary interpolation in one scalar sum $s=\sum e_i x_i$ with $0\le e_i<Q$. A dictionary of size $2^{O(k^{d-1})}$ on the $\binom{k}{d}$ coordinates has a simultaneous typical range of radius $O(k^{d-1/2})$ for these sums. Ordinary exact interpolation on that range suffices for the [initial physical theorem](../../../../../phase-weighted/log/support/physical.tex). The many-root refinement instead tests whether any small integral relation between powers of $s$ distinguishes $\zeta^s$ in the first place.

## Relations on the integer interval

Let $c=(c_s)_{s=0}^N$ be an integral relation on moments through order $b$. The coefficients of $V(X)=\sum c_sX^s$ at one are the moments in the basis $\binom{s}{j}$. Thus the entire problem is to force divisibility by $\Phi_Q$ given high multiplicity at one and a controlled coefficient sum.

Add one distinct prime with its full multiplicity at a time. In passing from $m$ to $mp^e$ the product of $\Phi_m$ over the primitive $mp^e$-th roots is nonzero and divisible by $p$. To repeat the step, force high multiplicity on the new ring too, by applying the determinant argument to all integral divided derivatives. A derivative of order $j$ costs at most $N^j$ in coefficient sum. The last step needs just value zero and costs a fixed multiple of the logarithm of the norm bound. Each earlier step costs an additional factor $O_Q(1+\log N)$. This is why the exponent in the final degree involves the number of **distinct** primes.

For $a=\lceil\log_2(N+1)\rceil$, target error $2^{-\nu}$ and $l=a+\nu$, an allowed relation has absolute sum at most $2^{9l}$. In the last step $j=0$ and $16Ql>9Ql$. Earlier, $t_i\ge16Ql$ and $j<t_i$, giving
$$
 t_{i-1}-j-Q(9l+ja)
 > (3Qa-1)t_i-9Ql>0.
$$
No power of $N$ from higher derivatives is needed in the last step. One can use the usual norm determinant because the roots are all conjugate. Using the whole irreducible orbit matters here. It ensures that every nonzero derivative value under consideration has no zero conjugate, so the determinant at that step is a nonzero integer.

## From relations to simultaneous approximation

The image of the degree-$b$ evaluation map into the torus of $N+1$ values can be sampled on a finite coefficient grid. In a product of translated cosine-power kernels, the bounded dual frequencies surviving the grid must be true moment relations. Each one evaluates to zero on $\Re(z\zeta^s)$ for any complex $z$. There is no rounding of $z$ before taking the norm and no cost depending on $|z|$. The zero frequency gives positive mass. Concentration of this kernel then supplies one sample approximating the whole target modulo one. In particular a term in a very large sum can be requested at much higher accuracy than the final phase error.

The finite grid is essential to the arithmetic implementation. Its denominator is larger than the largest absolute value of any tested moment. Merely testing congruence modulo a small integer can preserve spurious frequencies, as in [PC-X04](../checks/torsion.py) at modulus two. Conversely an overlarge kernel bandwidth without increasing the relation threshold can reveal genuine obstructing terms. At $b=3,N=4$ the vector $(1,-4,6,-4,1)$ annihilates every tested moment and has nonzero value at $\zeta_6$. Fourier bandwidth five excludes it. Bandwidth six lets it through. These are illustrations of the two different obstructions.

## Why the successful action is used before clipping

Let $A_*$ be the actual sum of the successful adaptive path effects. No frame inversion is needed. The probability inner product of the test function with $G=\Re(A_* f)$ equals the successful mass $p$ for real $f$. The quadratic bound $\mathbb{E} G^2\le p$ is enough for the ramp argument. This removes a difficulty with coefficients of projections onto the span of overlapping alternatives. At each lower assignment, $G$ has a direct expansion using one normalized wave per successful path. Even an ill-conditioned basis for a larger span is irrelevant.

Record each path by one dictionary word, the exceptional locations and the signs there. A correct location determines its sign from the prediction already determined by earlier signs. The number of paths is at most
$$
 P=2^{Ck^{d-1}}\sum_{j\le Hk^{d-1}}2^j\binom{\binom kd}j .
$$
Conjugation doubles the list before applying the real ramp polynomial. For a polynomial of degree $w$, all ordered products including constants need at most $T=(1+2P)^w$ waves. They still belong to the group of order $Q=\mathrm{lcm}(2,q)$, since odd palettes acquire a negative sign under the binary reading. We spend $2^{-\nu}\le\delta/(8T)$ per wave, then sum before exponentiating. The error is controlled deterministically at every word. The separate tests on different lower assignments are combined by disjoint indicators, which add only the number of lower bits to the degree.

## Limits of this approach

A multiaffine dual relation indexed by full bit strings has divided-derivative coefficient sums bounded by its original absolute sum. This would remove the powers of $\log N$ in the chain. But a kernel product over all $2^{\binom{k}{d}}$ inputs now allows a frequency vector whose absolute sum is exponentially large in $\binom{k}{d}$ even at small per-coordinate bandwidth. The required multiplicity bound would be comparable to the ambient bit count. Fitting such a dual argument to a smaller set of tests remains an open direction. Another possible improvement is avoiding the logarithm in the encoding of the error locations. Neither variant is assumed in the present result.
