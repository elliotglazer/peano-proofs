# Overlap of labels in the standard subgroup argument

The line test in `Yardstones/M0362f3a873a3/Definitions` 28–30 permits **any** characteristic. Its negation is needed in `LocalAnalysis/OddStandard/HigherRank/Leaves` 27–43, whereas the line conclusion of [the Harris proposition](../T14/section.tex) requires odd characteristic. Splitting on the characteristic of just the original witness would not justify this step. Here is a direct comparison for [the centralizer split](section.tex), [the line argument §5.1](../T14.md) and [the even comparisons §7](../T15.md). It also distinguishes the equal orders at degree eight.

Use AxiomMath/CFSG `a41915e0ff87cecea74bdae2913db9b498a39c90`. Write $N$ for the order of the simple quotient and $b=N_2$ for its two-part. Use the [order formulas](ModelInputs.md) of `LocalAnalysis/ComponentClassification/CatLeafInputs` 26–87. A line means $\mathrm{PSL}_2$. For Lie labels require the admissibility in `Blueprint/Catalog` 137–151.

## An order separation

**Odd field.** Apart from lines, $\mathrm{PSU}_3(3)$ and $\mathrm{PSp}_4(3)$, we have $b^3\le N$. The following estimates give a short alternative to `LocalAnalysis/SeitzReduction/CrossCharOdd` 443–549. Put $q=p^f$ odd. The product of the negative corrections $1-q^{-i}$ at distinct degrees $i\ge2$ is at least $5/6$, by bounding the sum of the losses by $1/(q(q-1))$. For $D_n^\pm$ including the extra factor, the loss is at most $1/(q^2-1)+q^{-n}<1/6$.

For linear and unitary degree $n\ge3$, put $\epsilon=1,-1$ respectively, $A=(q-\epsilon)_2$, $B=(q+\epsilon)_2$, $k=\lfloor n/2\rfloor$. Then
$$
 b=\frac{A^{n-1} B^k (k!)_2}{(n,A)},\qquad
 N\ge \frac{5q^{n^2-1}}{6(n,q-\epsilon)} .
$$
Indeed at degree $2j$ the two-part is $ABj_2$, by successive squaring since $q^2\equiv1\bmod8$. Odd powers preserve $A$. Here $(x,y)$ denotes gcd. Since $AB\le2(q+1)$ and $(k!)_2\le 2^{k-1}$,
$b\le(2(q+1))^{n-1}\le q^{2(n-1)}$. For $n\ge6$ use $6(n-1)\le n^2-3$.

At $n=5$ use $b\le8(q+1)^4$, $N\ge q^{24}/6$. At $n=4$ use $b\le 2(q+1)^3$, since $b=2(AB)^2 A/(4,A)$ and $A/(4,A)\le(q+1)/4$ whether $A=2$ or $4\mid A$. Here $N\ge 5q^{15}/24$. Both comparisons follow at $q=3$ and persist as $1+1/q$ decreases. At $n=3$, $b\le2(q+1)^2$, $N\ge5q^8/18$ suffice from $q=9$. At $q=3,5,7$ the pairs $(N,b)$ are respectively
$$
\begin{array}{c|rrr}
 &3&5&7\\ \hline
 \mathrm{PSL}_3&(5616,16)&(372000,32)&(1876896,32)\\
 \mathrm{PSU}_3&(6048,32)&(126000,16)&(5663616,128).
\end{array}
$$

For $B_n,C_n$ put $W=4(q+1)$. The even-degree product gives
$b=((q^2-1)_2)^n(n!)_2/2\le W^n/4$ and $N\ge5q^{2n^2+n}/12$.
For $D_n^\pm$, $b\le W^n/8$, since passage from $q^{2n}-1$ to $q^n\mp1$ loses a factor two and the divisor is at least two. Here $N\ge5q^{2n^2-n}/24$. Now $W^3<2q^7$ and $W^3<q^9$. The former suffices at ranks three for $B,C$ and four for $D$, the latter at all larger ranks. For $C_2$ use $b\le4(q+1)^2$, sufficient from five. At three $(N,b)=(25920,64)$.

For $G_2$ and triality, $b=((q^2-1)_2)^2$ and $N\ge5q^{14}/6$. In the small Ree family $b=(q^2-1)_2$ and $N>q^6$. In $F_4,E_6,{}^2E_6,E_7,E_8$ each displayed degree $i$ has $i_2\le8$, so each factor contributes at most $16(q+1)\le q^4$ to $b$. The numbers of factors are $4,6,6,7,8$ and the total degrees $52,78,78,133,248$. Thus the lower bound $5/18$ times the corresponding power of $q$ suffices.

**Even field.** We have $N<b^3$. Indeed the line order is $b(b^2-1)$. Outside the lines and Tits, $b=q^e$ and the sum of the remaining degrees is at most $5e/3$. In degrees $n$ of linear and unitary type this is $e+n-1\le5e/3$ for $n\ge3$. In symplectic and even orthogonal type it is $e+n$, within the bound at ranks two and four respectively and above. The exceptional products satisfy the inequality directly, counting the triality trinomial as degree eight. The product of positive corrections is less than two, since $\sum q^{-i}<1/2$ on finite lists of distinct degrees $i\ge2$ and $\prod(1+x_i)\le1/(1-\sum x_i)$ for nonnegative $x_i$ with sum below one. Triality has only $1+q^{-4}+q^{-8}$ as a positive correction. Consequently $N^3<8b^8$, also directly true for Tits, and $b\ge8$ off lines.

For $ef\le7$ outside the lines, only linear and unitary degree three ($e=3$) or four ($e=6$), and Suzuki ($e=2$, odd $f\ge3$) remain. Symplectic rank two and $G_2$ both require $f\ge2$. This gives the following list, including the exponent checks of `LocalAnalysis/SeitzReduction/CrossCharEven` 392–507.

| $b$ | Models in order | $N$ in order |
|---|---|---|
| $8$ | $L_3(2)$ | $168$ |
| $64$ | $L_3(4),L_4(2),U_3(4),U_4(2),{}^2B_2(8)$ | $20160,20160,62400,25920,29120$ |

## Consequences for the branches

An odd line over $r$ has $N=r(r^2-1)/2$, $b\le r+1$. Thus $2N\ge b(b-1)(b-2)$, incompatible with $N^3<8b^8$ for $b\ge128$ by cubing. For even fields outside the lines the small list leaves only $L_3(2)$ opposite $L_2(7)$. For an even line, $r>b$ and $r$ divides one of $b-1,b+1$, since they are coprime and $r$ is an odd prime power dividing $N$. Hence $r=b+1$, forcing $b=4$. The two exceptional orders in odd characteristic $6048,25920$ have two-parts $32,64$. Checking the list and the two line orders leaves only $U_4(2)$ opposite $\mathrm{PSp}_4(3)$. This proves the necessary alternatives of `LocalAnalysis/SeitzReduction/CrossChar` 154–214, including the line comparison of `LocalAnalysis/OddStandard/L2Ree/Mult` 16–26. In particular exclusion of $A_5$ suffices to make **any** line label on an odd Lie quotient odd.

For an alternating model $A_m$ and an even Lie model the inequality $m!/2<b^3$ fails from fifteen by $b\le2^{m-2}$ and the initial factorial comparison. Below fifteen the surviving $(m,b)$ are $(5,4),(6,8),(8,64),(9,64),(10,128)$. Comparing the list and line orders leaves $L_2(4)$ at five and two equal orders at eight. A permutation of cycle lengths five and three lies in $A_8$. In $L_3(4)$ a lift of an element of order fifteen to $\mathrm{SL}_3(4)$ would have odd order and hence be semisimple. Divisibility of its order by five requires an eigenvalue $\lambda$ of field degree two since the multiplicative groups of sizes $3,63$ miss five. Its eigenvalues are $\lambda,\lambda^4,\lambda^{-5}$ by determinant one. Their fifth powers coincide since $\lambda^{15}=1$. This excludes order fifteen projectively, leaving $L_4(2)$.

In the opposite direction, the [odd model comparison §3.2](ModelInputs.md) excludes alternating degrees at least seven. At five and six the odd prime powers in $m!/2$ force $e=1$, leaving precisely $L_2(5)$ and $L_2(9)$ by order. Equal orders within odd characteristic, such as those in $B_n,C_n$, require no choice of a preferred type. Retain each supplied label with its isomorphism.

The actual isomorphisms are in [the eight tests §2](../T08.md). The derived groups $\mathrm{Sp}_4(2)'$ and $G_2(2)'$ have separate tests in `Blueprint/EvenStandardExact` 16–19 and go to $A_6,U_3(3)$ respectively. These comparisons never change the embedded standard subgroup or its Sylow marking. Every inequality uses only bounded products of integers after clearing denominators. The factorial valuation bound follows by repeatedly halving the argument, and the geometric bounds are finite geometric sums.
