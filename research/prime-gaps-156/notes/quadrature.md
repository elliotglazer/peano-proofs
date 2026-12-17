# Calculations for the unmarked and deletion terms

These are mathematical working notes from 17 December 2026 for [Appendices G–H](../prime-gaps-156-pa.tex). They give the intermediate arguments behind the choice of checks. The two calculation files are [nodes156.py](../../../scripts/prime-gaps-156/nodes156.py) and [masks156.py](../../../scripts/prime-gaps-156/masks156.py). The original witness, including the five matrices used here, is Liu's.

## Interval and weight

A sign test on each ball is insufficient unless the balls are disjoint. The comparison at line 82 of `edge/cert34/ball34.cpp` uses $x_i$ on the original interval while the previous $x_j$ have already been mapped to $(x_j+1)/2$. A duplicate at any root other than $1$ could pass this comparison. Fortunately the generated list of raw balls is available directly. We can work in that list with common scale and rational endpoints.

Here is the independent weight formula. Write $p=\sum c_jx^j=2^nP_n$ and take a root $\alpha$. Then

$$
\frac{p(x)}{x-\alpha}
=\sum_{b=0}^{n-1}\alpha^b\sum_{j>b}c_jx^{j-1-b}.
$$

Integration gives the Horner coefficients of a polynomial in the *one variable* $\alpha$. Divide by $p'(\alpha)$. There are no products of node differences or input from a second root. Refining the sign bracket by 96 bisections separates the rounding error of this rational calculation from the original weight radius. Of the nine rules, $(144,18)$ is the one where a numerical lower bound on an individual weight matters to the four unmarked integrals. The first component here is the precision. Its smallest normalized weight exceeds $10808006763/10^{12}$. Moving the first node to $[0,1]$ or halving the first weight without changing the formula fails.

## Integrating a residual

If $h$ is only bounded, its integral cannot be estimated by the analytic error of a product $Ah$ even for polynomial $A$. Try a residual zero at every node and equal to its allowed maximum elsewhere. Instead use the Lagrange projection on the smooth factor. With probability normalization on the panel the coefficients of the resulting discrete residual are

$$
h_j=\frac{\langle h\lambda_j\rangle}{w_j},
\qquad |h_j|\le \|h\|_\infty/\sqrt{w_j}.
$$

The factor costs less than 9.63 here. The interpolation error is controlled by subtracting 18 Taylor terms of $A$ before applying this identity. The two errors act on different factors. For the remaining analytic product the ordinary degree 35 rule applies. This explains why a $10^{-20}$ increment at the nodes and a separate $10^{-15}$ times panel length suffice. The nodal values need not equal the actual pointwise discrepancy.

## A failed chord estimate

Let $d=.00025$, $v=bd$ and consider the shifted average $W(z)=d^{-1}\int_z^{z+d}D_v(t)\,dt$. On $(v-d,v)$ we have $D_v(z)=1$ and $D_v(z+d)=1-\log((z+d)/v)$. Hence

$$
W'(z)=-\frac1d\log\frac{z+d}{v},\qquad
W''(z)=-\frac1{d(z+d)}<0 .
$$

Interpolating the two true endpoint averages here would underestimate the function. In the actual integer calculation $A_b=1$, so the chord used on this entire cell is constant at one. Only from $z=v$ onwards do we use convexity of both endpoints under translation. This off-by-one convention accounts for a feature of `prepare.py` that initially looks wasteful.

The density at a positive marked mass needs a different recurrence. On a mesh cell the endpoints of the translated integration interval both move at unit speed. After bounding the density by its earlier cell maxima, the numerator is affine there. Its quotient by the mass is monotone or constant. This gives two one-sided endpoint tests even at $\rho$, where the unit atom in the numerator disappears. The integer checker uses prefix sums to compute the two tests. For a cell with index $j$ the tested denominator is $i=j-1,j$ and the mass sum is over $i-592,\ldots,i-b$. The constant term is present for $j\le593$ in both tests.

## Why the upper bound survives aliasing

Expanding $\big(\sum B_a\prod L_a\big)^2$ too early obscures the sign. Keep the bin pattern and the shift of the total fixed before summing over $a,b$. The radial $B_a$ are evaluated at the original total and the $L_a$ at the shifted arguments of the convolution. The sum is still a square. Thus aliasing can only increase the contribution even though some of the products of two profiles are negative. The separate cap used to price a truncation is $13\sum_a\int e^{18s}B_a^2$ by Cauchy. Using the zero-frequency sum of the *signed* products here can introduce cancellations and fails even for two opposite constants.

The starting segment for the 481 intermediate frequencies is especially useful. Through .007 every label is zero, and its density is one independently of the cut. Thus there are only ten complex inputs per frequency before contraction with the 91 shape pairs. Write each input as $(a+ib)/2^{104}$ and clear $10^{30}$ in the shape products. For an integer maximum $M$ of the squared dot products, the stored bound is

$$
\frac{1+\lfloor\sqrt{10^{48}M}/(2^{104}10^{30})\rfloor}{10^{24}}.
$$

The strict increment covers exact square cases. After adding the starting-segment error and variation, the two upper integers at $10^{-22}$ are 16731966 and 5451838. This computation also works directly on [the 481 maxima](../data/masks.json).

## Two ways of paying for an omission

For the large cuts one must retain the omitted bin in the residue interval. If its left mass is $x$, the admissible omitted total begins at $\max(x,a-s)$ and ends at $T_0-s$. The reciprocal denominator gives the logarithm in H.3. On the left of $s=a-x$ its exponential ratio is $(L+33T_0-34s)/(L+33a-34s)$, which increases. On the right its denominator is $L+33x-s$ and the derivative has the sign of $33(T_0-L)-1122x\le0$. Clamp the breakpoint to the current block. All 279975 positive logarithm bounds are certified by integer *lower* estimates for the exponential. The other 537675 entries are checked for empty support.

For a small cut the test is on the sum of small fragments *away* from a distinguished site $k$. There are two cases. When the omitted site $i$ differs from $k$, remove its nonnegative term and retain $k$ without a penalty. When $i=k$, discard the term at the first surviving site. Both yield 32 penalized coordinates and one free coordinate. The omitted integral is at most $(\log34)/33$ and the union and omission sums each cost 34. The exponential tilt in the direct calculation uses the lower bound on $t-y_k$. It is deliberately zero here.

## Error allocation in the two transforms

For an unnormalized forward transform use the sum of the input errors. The two subtrees in the last butterfly divide that sum. For an inverse with a factor of one half at each butterfly use the maximum error. The number of charged root multiplications in the two bounds is $n-1$ and $\log_2 n$, respectively. Interchanging these bounds loses the estimate.

The inverse of an interval of residues costs less than 9 in the sum norm. Apply this to the error of the *powers*. The subsequent rounding of the normalized inverse, or of the transformed interval itself, is paid separately at each of the 1024 entries. There is no cancellation assumption for those roundings. The jump data for the erased terms are charged separately at $2^{-104}$ before passing to the three precisions 68, 53 and 64 used in the final integer sums. The large file has $220\cdot2\cdot91\cdot575=23023000$ complex entries. Bounding a row by two matters before the block weights, while the bound of 600 over the whole range matters when the sum of errors in the radial integrals is used.

These calculations justify N1 and N2 together with the original finite evaluations and the proofs in the article. The remaining signed sum has different kernels and distinct rounding paths.
