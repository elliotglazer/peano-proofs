# Six fixed invariants and two plane theta series

## What is left by the residual argument

The quadratic restriction in **b02m:either** supplies an absolute irreducibility alternative except at eight listed invariants. The five-adic cyclotomic restriction does not enlarge this list. A line for the determinant-one image is either unique, one of two, or one of every line. A unique line is invariant under the full image. A pair has its permutation action through the determinant, so the square-determinant subgroup fixes both. A scalar restriction makes the whole image cyclic modulo scalars. This gives exactly the image input for **b02m:auxiliary** in the complementary case.

For the fixed invariants, the ordinary assertion that each modularity test has a successful closed calculation would already suffice to reduce to a finite problem. I wanted to exhibit the calculations themselves. The two invariants $0,1728$ have the separate direct CM argument. For the other six, choosing a small representative and understanding how many local twists must be checked turned out to be critical.

For a candidate $j$, reduce $j/(1728-j)=u/v$ and take $(3uv^3,2uv^5)$. Remove simultaneous powers $(h^2,h^3)$ as far as possible. Here are the resulting short equations, with the additional signed twist giving a minimal general model at two and three.

| $j$ | $A$ | $B$ | twist |
|---|---:|---:|---:|
| $-25/2$ | $-75$ | $-2950$ | $3$ |
| $-121945/32$ | $-435$ | $-4210$ | $-3$ |
| $46969655/32768$ | $3165$ | $31070$ | $-3$ |
| $-349938025/8$ | $-18075$ | $-935350$ | $3$ |
| $(11/2)^3$ | $429$ | $10478$ | $-3$ |
| $-(1189/32)^3$ | $-46371$ | $-3907618$ | $-3$ |

I found the general models by undoing the scale-six formula for $c_4,c_6$, trying $a_1=1$, $a_3=0,1$ and $a_2=-1,0,1$.
 Only the primes $2,p$ remained in the discriminants, with $p=5$ for the first four and $13$ for the last two. Trial point counts suggested two levels $2p^2$, with a twist by five in the middle pair at level $50$. In particular applying that twist put the first four on the same coefficient series. The table in **b15r:rows** already includes this change in the short coefficients.

## Finding the forms

The multiplicative place at two suggested a four-dimensional theta series from the even coordinate-sum lattice $D_4$. Choose a plane $U$ modulo $p$ and require a lattice vector to be in $U$ on reduction. The index is $p^2$ and the quadratic form is half the ordinary norm square. At the full Fricke operator the dual lattice changes $U$ to its orthogonal plane and applies the block matrix $T$ of the text. At $W_2$ only the block matrix remains. At $W_{p^2}$ only the orthogonal plane remains. The signs of the first two transforms are negative. For $W_2$ the convenient factorization is the determinant-one matrix with first column $(1,p^2)$ and second column $(1,p^2+1)$, followed by $\operatorname{diag}(2,1)$. The lower left entry is divisible by $p^2$ and odd, so the nontrivial part of the finite transform at two is already present in the level-two calculation.

For the search I enumerated the planes by reduced row-echelon basis. Signed permutations and the half-Hadamard matrix preserve $D_4$ and the norm. Their action grouped the $806$ planes at five into $11$ orbits, and the $31,110$ planes at thirteen into $101$ orbits. At a given vector residue the four-coordinate sum factors as four unary series. A product depends only on the sorted list of the four residues modulo sign. This left $15$ and $210$ possible products. The only part of this search entering the proof is the evaluation of the chosen planes by **b15r:column**.

At the first 300 coefficients the rows of these theta series had ranks $5$ and $19$ modulo $1,000,003$. The first independent planes gave the two short lists in the article. Solving for the point-count series and its quadratic twist, and reconstructing rational coefficients, gave denominators $10$ and $208$. All identities are subsequently checked integrally by clearing the denominators.

Cusp checks initially looked more troublesome at the intermediate cusps, since the level is not squarefree. For a prime congruent to one modulo the level, every cusp constant is multiplied by $l+1$ by the Hecke operator. It suffices that the eigenvalue differ at one such prime. The first convenient primes were $101$ and $677$ with eigenvalues $-18$ and $18$. This relies on proving the higher Hecke identities before using cusp vanishing. The leading constant at infinity is zero, so the ordinary low-index Hecke check still suffices.

## Recovering the two quotients

For a short equation and a proposed abscissa scale $c$, write
\[
 F=f/q,\qquad X=c^{-2}q^{-2}U,\qquad Y=c^{-3}q^{-3}V,
 \qquad U_0=1,\quad V_0=-1 .
\]
The equations of the invariant differential become
\[
 (q\,d/dq-2)U=2FV,\qquad
 (q\,d/dq-3)V=F(3U^2+A c^4 q^4).
\]
At degree $n$ the determinant of the linear equations for $U_n,V_n$ is $(n-6)(n+1)$. At six use the cubic $V^2=U^3+A c^4 q^4 U+B c^6 q^6$ in place of the second equation. These recurrences are a way to search over small primes with $c=1/6$. The final check needs neither a conjectural value of the scale nor division at the exceptional index.

Seeking the abscissa as a ratio of two weight-two forms in the theta span failed already in the short expansions. In weight four the product spaces had observed ranks $14$ and $124$. With the proposed series the two linear systems for a pair of forms had kernel dimensions $4$ and $74$ in those spaces.
 At thirteen there was considerable redundancy. I projected the weight-two plane series into simultaneous eigenspaces of the two commuting permutations of planes, then multiplied opposite types. For product signs $(+1,-1)$ the first $28$ independent products had a $16$-dimensional solution space of pairs.

There was a further practical issue. Solving on a fixed choice of pivots produced large rational coefficients with inconvenient denominator primes. I searched for small integral representatives in the congruence kernel for $12$ times the normalized abscissa, using ordinary lattice basis reduction on lifts of the row-reduced basis and the prime times the missing coordinate vectors. Exact checking discarded any dependence on reconstruction or search. The two denominator series had leading terms $20q^4$ and $-64q^3$. Consequently the resulting short abscissa $3\mathcal U/\mathcal V$ has leading coefficient $36$ and requires no extra primes beyond $6p$.

Recovering the ordinate by differentiation removed the need to search for a third weight-four form. The trade-off is the degree-twenty identity **b15r:diff**, which has cutoff $150$ or $910$. The leading ordinate is $-216q^{-3}$ and the group parameter starts with $q/6$. The signed coefficients in the table therefore give exactly the hypotheses on the formal series in the proof of **b05:formal**.

## Maps to the remaining rows

The line polynomial $h$ gives the abscissas of representatives of the nonzero kernel modulo sign. A convenient way to generate the four rational functions is
\[
 R(X)=X+\sum_{h(r)=0}
       \left(\frac{2F'(r)}{X-r}+\frac{4F(r)}{(X-r)^2}\right),
       \qquad F(X)=X^3+AX+B.
\]
For $h=X^2-TX+Z$ take traces of powers by $s_0=2,s_1=T,s_{n+2}=Ts_{n+1}-Zs_n$. The common numerator of $R$ over $h^2$ is integral. For a linear $h$ use the single root. The proof verifies each numerator directly by the polynomial equation **b15r:maptest**. This preserves the differential and the formal expansion through composition, so the group homomorphism property of these fractions is unnecessary.

## The twist at two

The prime $p$ is easy to include in a second seed since the level is already divisible by $p^2$. The coefficient twist by $(\cdot/p)$ leaves that level invariant, and the additive factor remains one even after twisting. At two, simply multiplying $2p^2$ by the square of the conductor of a ramified character would give the wrong inversion. The corrected level for even $M$ is $p^2M^2$.

The matrix explaining the adjustment is
\[
 R_xW_{CM^2}=M
 \begin{pmatrix}xC&-(1+xCy)/M\\MC&-Cy\end{pmatrix}R_y,
 \qquad y=-(xC)^{-1}\bmod M.
\]
For $M$ odd one uses $C=2p^2$ and the ordinary full Fricke action. For $M$ even the lower left entry is already divisible by $2p^2$ when $C=p^2$. The determinant-$p^2$ matrix is then in the $W_{p^2}$ coset. Both seed forms have a computed sign at this operator.

For the local check, a nodal integral model at two must have $c_4$ odd and $c_6\equiv-1\bmod4$. An odd ramified twist would give $c_6\equiv1\bmod4$ with $c_4$ odd, a contradiction independent of the chosen scale. An even twist changes the order of $c_4$ by two modulo four. The negative order of $j$ still rules out good reduction. Thus both ramified cases are additive, which is exactly the zero coefficient rule for the twisted series.

## Which invariants actually fail

The six non-CM rows have the displayed witnesses in **b15r:exact**. Inverting the doubling argument at five requires a small check. If the two roots of $X^2-TX+Z$ are exchanged by duplication, the order of a point above one root divides either three or five. The first case would give the same abscissa after duplication, contradicting the two different roots. The stable pair therefore gives a five-line.

When $j=1728$ the quartic for three has no rational root or quadratic divisor. The latter would give either two equal constants of product $-A^2/3$ or a rational root of the quadratic in $X^2$.

When $j=0$ the line at zero already gives failure at three. The two possible five-line parameters are $h=3\pm\sqrt5$ over the real quadratic field. The cubic for their abscissa sum simplifies to
\[
            T^3=(-s((1+s)/2)^2)^3(4B/5),\qquad s^2=5 .
\]
The real embeddings show that a rational cube value from this field is already a rational cube. Integrality then gives exactly $B=10k^3$. This leaves a single family of quadratic twists at the exceptional CM invariant.

