# Two reductions, 2026-12-17

## Which periods and which Galois action?

The motivic route to the zeta periods in the OpenAI paper has a difficult arithmetic dependency at the injectivity of higher Kummer classes. For just the odd single zeta values first consider the path from tangential 0 to $-1$, carrying the functions $\operatorname{Li}_n(-1)=-(1-2^{1-n})\zeta(n)$. Power covers $r^N=z$ see the points $1-\exp(\pi i(2j+1)/N)$ at its far end. One could also try a path with both ends ordinary using the multiplication formula for $\operatorname{Li}_n$ at $i,-i$. This requires matching lower-degree terms and more than one endpoint. The working choice is the meridian pair at the ordinary basepoint $-1$, retaining the part of the Lie algebra with at most one second letter.

Use $N$ a power of 2. Put $r_j=\exp(\pi i(2j+1)/N)$ and let $R_j$ be the principal $N$-th root of $1-r_j$. A positive 0-loop through the small disk sends $R_j$ to $R_{j+1}$. For the 1-loop approached through the upper half-plane, the lift from $r_0$ approaches 1. The other lifts approach the other roots. Thus the marked $R_j$'s see a unit positive twist at $j=0$. For a loop $\gamma$ of 0-winding $m$, denote the exponent of the extra twist from the $j$-th sheet by $B_\gamma(j)$. Encode it by the truncated exponential
$$
 b_\gamma(t)=\sum_j B_\gamma(j)e^{-(j+1/2)t}.
$$
For paths multiplied with the rightmost traversed first, $b_{\gamma\delta}=b_\delta+e^{m_\delta t}b_\gamma$, after allowing enough digits for denominators. The logarithm of the triangular matrix corrects the upper-degree terms by $mt/(e^{mt}-1)$. On a Galois substitution $\sigma R_j=\zeta_N^{c_\sigma(j')}R_{j'}$ with $2j'+1=u(2j+1)\bmod 2N$, the action on that logarithm is
$$
 (m,b(t))\longmapsto
 (um,\,u b(ut)+um t\sum_j c_\sigma(j)e^{-(j+1/2)t}).
$$
The companion proof must justify this computation on the finite arithmetic word quotients, including the digit allowance and the marking. The arithmetic part starts at this formula in the normalized $2^n n![t^n]$ coordinates.

## An elementary witness in every odd weight

For $\sigma$ fixing the cyclotomic field and moving the positive fourth root of 2, the Kummer exponents satisfy
$$
 \sum_j c_\sigma(j)=2\bmod 4.
$$
Indeed $\prod_j(1-r_j)=2$. The product of the $R_j$'s to the power $N/4$ is a fourth root of 2. The cyclotomic field contains $\sqrt 2$ but cannot contain $2^{1/4}$, since $\mathbf Q(2^{1/4})$ is real and nonnormal. Every odd power base $2j+1$ to an even exponent is 1 modulo 4. Hence each translation $v_n=2n\sum_j(-2j-1)^{n-1}c_\sigma(j)$ has valuation exactly 2 for odd $n$. This argument is over a *finite* cyclotomic field. A prescribed larger number field could contain $2^{1/4}$, so one must first obtain a translation lattice over $\mathbf Q$ and then use the index bound. Conjugation by the cyclotomic value 5 separates the characters $5^n$ by a Vandermonde determinant.

One must never charge the degree of the entire radical extension as a packet cost. The packet fixes the arithmetic action on the normalized coordinates only. Its index is at most $2^{w(k+1)}$ over the required coefficient field. This leaves the wide margins for the comparison estimates.

## Removing the induction on the number of periods

A first plan was to follow the dimension induction in the Peano Schanuel paper. A small polynomial value at $c=(\tau,(G_n))$ would require a nearby sheet, elimination estimates, good jets and a control of packets varying along that sheet. In the present problem there is no restriction on the growth of the primitive recursive bound other than primitive recursiveness. Let the scale depend on the entire coefficient list and degree, so that even the rational polynomial defining the line is available before all scale choices.

Use $(T,Z)(T',Z')=(TT', (Z_n+T^n Z'_n))$. In the space of polynomials of weighted degree at most $d$, write $(\rho(g)Q)(X)=Q(Xg)$ and let $e_*$ evaluate at the identity. Then
$$
 Q(T,Z)=T^d P(T^{-1},(-Z_n/T^n)_n),\qquad
 e_*\rho(c)^{-1}Q=\tau^{-d}P(c).
$$
One takes the de Rham line spanned by this single nonzero rational polynomial through all positive active steps up to $m$. A rational chart consisting of a point has no transversality constraint. The Peano generation proof applies to a rational lift of the line on an ambient sum of word tensors, before restriction and projection. The resulting height of the flag is $m$ and the rank is $q_*$. A high jump $m\gg d q_*/\lambda$ compensates for that rank. The assumed small value now permits a perturbation of the final line into $\ker e_*$ on the Betti space. This must be done after every central residue that could be affected by a rank change. Any common Tate twist applied to clear negative exponents cancels in the large-band estimate. The comparison should give a bound $m/q_*\ll d/\lambda$, a contradiction. The proof must verify that no remaining reference cost grows with $m$ and that the last stability estimate applies to the permitted perturbation.

The cost is a weaker numerical bound than one might aim at in fixed dimension. It dispenses with a near-variety argument altogether.

