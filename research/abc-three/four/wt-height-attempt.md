# Alternative spectral profiles for the radical problem

17 December 2026 UTC. Research calculations only. This note records a near miss for one possible shortcut to a smaller height bound. No assertion of the abc paper uses the calculations here.

## WT-H01. Two elementary obstructions

Consider an idealized test in which each of the three flags $0,1,\infty$ receives total contact $H$, with $H=\log c$, and the marked row has height $H+O(1)$. This models triples in which each entry carries nearly the full logarithmic height. Ignore errors of bounded size compared to $H$. Let both the local exponent $m$ and the prime satisfy $p\nmid m$. To model average exponent three in the most concentrated way, take $m=3$ for every contact. This need not come from an actual triple. It tests what the inequalities can prove *using these statistics alone*.

Use the first two pivots from the absolute spectral inequalities, with $x=u w$ and $d=c_v(1-1/m)$, where $c_v=m\log p$. For $w=c_v$ they give
\[
        I_1/c_v=\min(u/2,1-u/2),\qquad
        I_2/c_v=\min(u,2-u,2/3).
\]
The second order cannot strictly exceed its height budget $2/3$. The first order, even after optimizing the support of the interval, gains at most
\[
 \int_{2/3}^{4/3}\left(\min(u/2,1-u/2)-1/3\right)\frac{du}{u^2}
      =\tfrac12\log(9/8)
\]
per total contact. The equal flag masses cost $\tfrac14\log(4/3)$ per unit in the optimal determinant-one metric. The squared lengths of $(1,0),(0,1),(1,1)$ can be made equal to $2/\sqrt3$. The product is minimal there by Hadamard's inequality applied to the tight frame of these three normalized rows, or by the weighted metric identity in the source. The ratio $(9/8)^2/(4/3)=243/256$ shows strict failure. Common scaling of the weights scales the gain and charge alike. Even at the first order alone, using arbitrary prime-dependent weights, the upper bound just obtained holds in the symmetric metric for each prime separately after the change of variables $u\mapsto uw/c_v$. It does not rule out other metrics or other flags.

This is an isolated-slot comparison. In the actual application, the support $[2/3,4/3)$ has ratio two and admits no collision of two positive-measure frequencies under multiplication by primes. The omitted archimedean terms for these two orders on a fixed finite interval partition are $O(1)$. If a family of such tests varies with $H$ one would need a separate argument controlling interactions, degree and support. The equal-exponent profile does not claim that the second-order estimate is useless. For instance the numerical bottleneck disappears in the Fermat case $m\ge7$ by the calculation in DG-02–DG-07 of the comparison note.

## WT-H02. A more flexible relaxation

Use $n+1$ rows of a degree-$n$ binary representation, in the dual integral basis given by coefficients of divided Taylor evaluation. At each of the three targets prescribe descending weights $w_j\log p^m$ of sum zero, $0\le j\le n$. At the other point, order the osculating rows by derivative index $0,1,\ldots,n$. For a single initial segment of length $r$ at a given frequency, allow the formal first-layer local gain
\[
        \min_{|J|=r}\sum_{j\in J}(j+u w_j)-\binom r2
\]
per unit of contact. The expression is suggested by the triangular matrix $\binom ji t^{j-i}$, whose minor on rows $0\le i<r$ and any $r$ columns has degree $\sum_{j\in J}j-\binom r2$ in $t$. The scalar multiplier of the minor is a nonzero rational number because the polynomials $\binom xi$ form a basis for the polynomials of degree below $r$. At a fixed $n$ finitely many primes require a correction. For the height term the corresponding leading degree is $r(n+1-r)$, obtained by choosing the largest $r$ columns. The normalized advantage is therefore
\[
        P_r(u)=\min_{|J|=r}\sum_{j\in J}(j+u w_j)
                     -\binom r2-\frac{r(n+1-r)}3 .
\]

Formally add the positive parts over $r$ using $du/u^2$. If only a consecutive set of initial segments is used, its aggregate order at each row decreases in steps of size at most one. For general weights one must still prove the local multi-layer comparison when several segments overlap. The question tested here is whether even this favorable relaxation pays for the archimedean term. For a determinant-one row metric the latter is
\[
 \frac13\sum_{\alpha=0,1,\infty}\sum_{j=0}^n
 w_j\log\operatorname{GS}_{j}(F_\alpha).
\]
The matrices $F_\alpha$ are the three divided Taylor evaluation flags. With linear weights $w_j=n/2-j$ this charge is $J\,\tfrac14\log(4/3)$ where $J=n(n+1)(n+2)/6$. The positive-part integrals give precisely $J\,\tfrac12\log(9/8)$, reducing to WT-H01.

The small diagnostic in [osc3.cpp](osc3.cpp) tries simultaneous changes of the weights and the Gram metric in double precision. To integrate $P_r$ it sorts the line intersections, tracks the active sums, clips at zero, and uses the antiderivative $-A/u+B\log u$ on pieces $A+Bu$. It applies small common linear transformations to the normalized ordered bases and accumulates the logarithmic Gram lengths. At degree $40$ and $1300$ updates the signed difference divided by $J$ came to approximately $0.942347336-2\sqrt2/3$, still negative. No conclusion about optimality or a limit follows from this calculation. Also, the height manuscript at the time of testing allows scalar and rank-two blocks. Even a favorable numerical sign here would require a new admissibility argument for nonlinear weights, the full local calculation and a proof controlling the remaining terms.

## Inputs

The source on absolute spectral heights is OpenAI, *Absolute spectral height inequalities on the projective line*, 14 December 2026, lines 350–403, 671–860, 1270–1368, 12049–12124 and 13750–13799. These give the pivots, global charges, admissibility test and linear symmetric powers. The archimedean computation uses the normalized binomial factors in the dual of the displayed Gram formula at lines 14274–14296.

| Item | SHA-256 |
| --- | --- |
| Absolute spectral heights | `4d673ba425def965b955bb45a11b4313a7dc436b6a56e2169c65fb58eb5eb98e` |
| Height, energy | `17ee75c24cf7d2ae1601088dc4724165425f403e38393e120877ec63a56ee089` |
| Comparison, direct rank two | `c7d76212bc61c43ca4c91787eaba3b1a098eb15d596eb6c6d3a37e15a699173e` |
| Numerical diagnostic | `a271be8a335b3513f94289176e705893b4b8075c6caf77d1019f0d71fa496ebd` |

