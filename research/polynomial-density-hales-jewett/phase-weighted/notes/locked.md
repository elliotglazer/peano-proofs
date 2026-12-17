# PT-N2 · Invariants and short exact lists

17 December 2026 UTC. Here are the mechanisms behind the strengthened endpoint in [weighted.tex](../weighted.tex).

## A source of invariant information

There is no nonconstant invariant on the fully symmetric square graph. Loops can be switched one at a time. After setting two loops to the common value of the pair bit, a two-site move switches that bit, and the loops can then be restored. Repeating gives a path between arbitrary assignments. This is the exceptional case in [the component calculation](../../phase-ordered/ordered.tex).

For every $d\ge3$, even with all permutations identified, a fixed pair of sites carries bits corresponding to the different positive multiplicity patterns of sum $d$. Their differences modulo two survive every move. Once two such bits differ, no move can touch an entire larger support containing this pair. The bits at every such larger support become invariant too. On three sites in the symmetric cubic case, the top bit is locked on $7/8$ of all words. The adjacent unlocked words at the top differ in a single bit, so taking all of those bits as independent seeds everywhere would fail. PT-C3 checks this example.

Let $c_j$ be the number of independent orbit bits on a single support of size $j$. Order these bits, first recording all differences from the first. For each $d$-set record the first bit as well whenever some difference on this set or any subset is nonzero. A $d$-set has no recorded difference on any subset of size $\le i$ with probability
\[
 \theta_i=2^{-\sum_{j=2}^i\binom dj(c_j-1)}.
\]
The associated indicators have covariance zero whenever supports intersect in at most one site. Thus their total count divided by $\binom nd$ converges to $\theta_i$ in mean square, by the explicit pair count in the paper.

One can realize an exactly uniform seed on the nonexceptional region by completing the record to a fixed length with first bits. [Draft 1](../drafts/01-weighted.tex) uses this. It is simpler to keep the whole record and ignore the small region only within the phase test, as in [draft 4](../drafts/04-weighted.tex). The negative binary logarithm of a record's mass is asymptotic in mean square, after dividing by $a$, to $\tau_d=1-\theta_d/c_d$. The full-cube concentration argument therefore works at degree $\gamma a$ for $H_2(\gamma)<\tau_d$, using the binary entropy function.

## Real degree and subcubes

An XOR change of coordinates may raise the real multilinear degree. For instance the second bit of a pair, in terms of its first bit and their binary difference, is $x+t-2xt$. In a phase with nonintegral arbitrary coefficients, the last term cannot simply be removed. The second test therefore freezes actual positions. First fix all lower-support bits. On each $d$-set having no mixed proper subset fix the first bit as well. For the other sets the word is already locked on that support. Then the map from each remaining subcube to the seed records is injective, since each top bit is either recorded up to the fixed first bit or known in full. The relative dimension of the subcube tends in mean square to $\tau_{d-1}$. The whole threshold range $2\gamma<\tau_{d-1}$ follows by the entropy bound on the free variables alone. Tiny subcubes are discarded within the test. No omitted set gets changed in the actual law.

For the ordered square the second condition gives $\gamma<1/4$. For the symmetric cubic case it gives $\gamma<7/16$. For any sign on the full cube, degree greater than $(1/2+\nu)a$ recovers correlation tending to one by interpolation on the lower half plus the indicated margin. These bounds leave open the sharp constant in general.

## Why the number of shifts is optimal

At first all ordered independent lists of $d$ linear forms were used as labels. Success simultaneously over cyclic shifts of their enumeration gives exactly the right one-label marginal. The extreme number of shifts is still harmless to the net. A much shorter enumeration is possible. Let $g=\gcd(n,d)$ and take inside the field of size $2^n$ a subspace of dimension $(n-d)/g$ over the subfield of size $2^g$. Its scalar translates by one representative per multiplicative coset give exactly $D_0=(2^n-1)/(2^g-1)$ entries. Every vector other than zero has the same membership probability, hence probability $\alpha_{n,d}$. This is the reduced denominator of $\alpha_{n,d}$, so every equiprobable law with exact edge agreement has length divisible by $D_0$. A sign-symmetric equiprobable list has even length. Enumerating the masks followed by their negatives attains $2D_0$, and a half-period shifts every output to its negative. In [draft 3](../drafts/03-weighted.tex) the common shift also replaces the exceptional-region index. In the final construction that exceptional region already has legitimate labels.

A finite field may be built by the splitting procedure in the companion proof of Proposition pw:economy. A separate primitive-element theorem is unnecessary. The cyclic ordering here is just a numbering of labels. It does not assert that the multiplicative cosets are cyclically ordered by a chosen field element. The lower bound concerns the list length with equal weights. The argument alone does not minimize the number of distinct support points under arbitrary real weights.

The final [simultaneous corollary](../weighted.tex) refines the labels to the connected components of the legal graph. The companion concentration budget pays for every additional test and its shifts. Joint laws for several specified component labels would generally change under this short list, so they are excluded from the assertion. The version forcing opposite signs at the two constant words also has a changed agreement probability and is excluded.
