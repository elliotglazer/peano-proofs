# 4. Selecting one prime when the format varies

20 December 2026 · Rational changes of coordinates and the price comparison

Use the notation of [§§6–9](../../../releases/abc-isigma1-v1.0.0/abc.tex) of the new paper. [The previous check](../../isigma-transfers/flt/Review/prices.md) computes constants at the single slot length 4096. In particular its estimates by fixed powers of two for $\lambda^{-1}$ and $\beta^{-1}$ cannot serve as bounds for variable $s$. The following estimates apply to every $s\ge256$.

## Channel sizes

The signed array uses $Q^2$ rows before repetition. We have $Q=k^2$ a power of two and $n/Q^2=k^{16}$. Nonzero multiplicities of odd parity among two or four column indices cancel by translation of the two field parameters. This includes repeated columns in the fourth moment after deleting even multiplicities. For $q'$ equal to any of $q,\lfloor b'/(2s)\rfloor,\lfloor q-b'/s\rfloor$ one has $q'\ge2$. The lower bound on the commutator is
$$
  (1-1/50)(q'-1)-2q'/50 - 0.9(q'-1)=(q'-2)/25\ge0.
$$
Each deletion and each ordinary degree therefore has the required rational bases. There are finitely many systems. Take the product of chosen nonzero minors and denominators **before** adjoining the Witt levels in characteristic $p$. In the filtration by large channel weight, a deleted additional channel costs $q'P$. Under the budget $|I_0^c|+D'/(q'P)\le10^{-4}n$ the original rational calculations cover every layer. The two deformations use polynomial identities over $\mathbb F_p(t)$, so there is no requirement to find an element of $\mathbb F_p$ avoiding a prime-dependent family of roots.

More explicitly $B_1=sP\lfloor b'/(2s)\rfloor\ge2b'P/5$ since $b'\ge10s$. In the first correction there are at most $4\cdot10^{-12}n/s^2$ missing channels and an additional degree cost at most $5\cdot10^{-12}n/s$. In the second correction $q_2\ge3q/4$ makes the degree cost at most $2\cdot10^{-4}n/3$. The two lifts and the invariant summand respect the individual cap since $2\lfloor b'/(2s)\rfloor+\lfloor q-b'/s\rfloor\le q$. Correct each exact monomial, breaking ties by the specified coefficient index. The only data needed for induction are the finite tables after the previous operation and the ordered indices already processed. These checks of the general budget are independent of the length of the correction list.

## Transport scales and ordering

Here $W_0=\binom{s+2}3\le s^3$, $\lambda^{-1}\le128s^4$, $\kappa=10^{17}s^2$ and $C_{\rm mask}\le4\cdot10^{17}\cdot128s^6<R=2^{80}s^6$. Also $c_0^{-1}=10^4/(\beta\lambda)\le128\cdot10^{17}s^6<R$. If $L=2^{s^2}$, then $4\beta^{-1}<L$, $\gamma^{-1}<L^{40}$, $a_1^{-1}\le L^{91}$. Thus $\log C_{\rm dim}\le110s^3\log L<R$. The length of the elementary word grows exponentially with $s$, yet $(2U_s)^s\le2^{2s^2}$, since $6s^3\le2^s$ from 256 onward. These are the estimates actually needed in [A §9](../../../releases/v1.28.0/abc4.tex#L2972-L3186).

At the smallest grid point $L_-\ge B/(2R)$, a term $\exp(-L'/(32s))$ decreases at each step by a ratio at most $\exp(-B/(512s^2R))<1/2$. For the subpath $L_{\rm sk}$ to $L_{\rm end}$ use the same $L_+$ as the starting scale of the second progression in the aperture. This matters for the height. Its exponential factor is $\exp(L_+/32)$, which is at most $\exp(RB/32)$. The middle term in the aperture controls the full sum of the interpolation heights even on a nonstandard path.

For a corrected layer the common sample order satisfies $\nu\ge q\exp(-X)/2$. Since $T\le2\gamma nq$, the extra rank cost is at most
$$
 C_{\rm dim} b_{\rm sim}/\nu\le 4\exp(R)n\exp(-9X)<\exp(-8X).
$$
Both endpoints use the same completed permutation and its inverse. Otherwise an unmatched pair could break the congruence. Heights use the maximum over labels at each place, with the common denominators of a layer. Summing the heights of the individual helpers instead could lose $\exp(999X)$. The same initial expansion gives a common input kernel for all labels.

## Local prices

For one nonzero rational tensor $Y$, charge $\theta>0$ and a finite set of primes containing its denominators, [E, Theorem 12.1](../../../releases/v1.28.0/erh-isigma1.tex#L8993-L9031) gives a lower comparison at $Y$ and an upper comparison on *every* nonzero rational array at the selected places. All local weights are one over $\mathbb Q$. Fix the geometric price first. The lower and upper bounds in the entropy calculation use the same one of these prices at each place. Rational charges can vary for a fixed scalar inequality with fixed geometric prices. The second calculation, using a place-dependent decomposition, needs just the bound on products at one choice of the local prices. The ordinary sum law used on these products has excess $w\log l$ for $l$ equal upper bounds. This uses semiperimeter $w$, after the binary diagonal correction in [E §12](../../../releases/v1.28.0/erh-isigma1.tex#L9548-L9681).

For the final comparison choose
$$
 \epsilon=\frac1{4m+4},\qquad W'=4R,\qquad
 D'=m(4n+3)+4+2nsW_0,\qquad \theta=W'D'+2.
$$
Here $m=\lceil\exp(100X)\rceil$ is the number of positions. The four fixed candidate factors are $U,W_*,X_m,X_{m-1}$. The product used at E's lower inequality can exceed the format bound. Only the output comparisons require a bound. The two new dimensions satisfy $b,d_V\le(1+L_0qP)^{W_0}\le p^{sW_0}$ once $p>1+L_0q$. All fixed formats also have an integer bound, the maximum of their dimensions. Set a threshold first, adding the selected minors, denominator exclusions and the threshold for producing the jets. A menu of length exceeding $\theta d_0 l\max|a_j|/\epsilon$ suffices for a product with $l$ entries $a_j/d_0$. This length and the bound $p>(W'/\epsilon)^{W'}$ are obtained by rational computations. Extend the prime list by prime divisors of successive factorials plus one.

The sum of the four nonnegative deficits is small at one member of that menu. For an array in the size bound, a difference between integral lifts of the same reduction has price at most $-2\log p$ by coordinate expansion. A unit entry in a nonzero reduction gives price at least zero for each lift. The ordinary sum estimate in both directions now bounds the price change by $\epsilon$. A bare upper comparison with a geometric price on the residue field would not bound the price of $W_*$ from below. This is why that weaker comparison does not suffice.

## Error at the chosen prime

Use the intersection of the input kernels when bounding the horizontal rank. For the vertical rank return to the same array **before** splitting the discrepancies. At fixed label its packet entries are in the span of just $m_-+m_+$ sections per channel. Both bounds apply to the canonical lift by convexity and separate factorizations at the two collapsed placements. Factorization is done in $\mathbb F_p$, with the maps subsequently lifted. The rank of the characteristic-zero representative need not be the same.

The lower comparison on copying a position costs $2m\epsilon$ on the factors and one more ambiguity on the whole direct sum. The upper comparison for the error costs $(2m+1)\epsilon$ after adding the lifted products. For the positions other than the tested one, deleting that position retains $X_{m-1}$ with each remaining tag exactly once. Thus the upper bound after the final subtraction costs $(2m+2)\epsilon$. The resulting total $(4m+3)\epsilon<1$ contradicts
$$
 \Gamma\ge(85\cdot2^{24-18}-16)nR^2=5424nR^2.
$$
This follows from $t^{-1}\le200R^2$, $e^{-1}\le6t^{-2}\le2^{18}R^4$, $L_c\le9R^2$, $s_A,w,|MT_0|\le4R$ and $\log C_{\rm dim}\le R$. In particular no prime-dependent remainder is multiplied by an uncontrolled dimension and sent to zero by an external limit.
