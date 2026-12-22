# Independent review of the 87-vertex lower bound

I checked the system in [SPEC.md](../../lower/eighty-six/five/after466/eightyseven/SPEC.md), [witness.txt](../../lower/eighty-six/five/after466/eightyseven/witness.txt), and the argument in [order87.tex](../../lower/eighty-six/five/after466/eightyseven/ready/order87.tex). The rational data prove that $n\le86$ distinct points in the plane determine at most $5n+37$ unit pairs. This gives at least 87 vertices for any plane unit-distance graph needing six or more colours, using the earlier theorem on five-colouring all point sets determining at most 467 unit pairs.

## Scope and provenance

[INPUTS.sha256](INPUTS.sha256) uses SHA-256 after conversion of CRLF to LF relative to the folder containing SPEC.md. [RELATED.sha256](RELATED.sha256) records raw digests relative to the parent of this review. [ARCHIVE.sha256](ARCHIVE.sha256) uses LF-normalized digests in the archived [v1.46.0 proof folder](https://github.com/elliotglazer/peano-proofs/tree/public-v1.46.0/research/hn-85/proof). [SHA256SUMS](SHA256SUMS) gives raw digests for every other file here.

I read the previous [review of the 468-pair theorem](../reviewcap86/REVIEW.md) and the [crossing review](../review469full/REVIEW.md), which I prepared separately. S01 of the archived inventory records the Büngener and Kaufmann conference inequality, Theorem 6(a), printed page 29:4. I rely on that source check. I did not consult the publisher independently. The journal inequality enters only the negative control at 467. The other historical references supply motivation. All numerical inputs in the new proof are given explicitly.

The [independent computation](check.js) verifies the rational data. The recorded [output](check.txt) was generated in memory and the saved source rechecked. With Node.js a reader may run `node check.js /path/to/witness.txt` in this folder. The wrapper checks the LF-normalized digest including the final line break. I reviewed the author's Python source, the table of results and the manuscript separately. I did not invoke the author's Python implementation. I checked balanced braces, environment nesting and the internal labels, without compiling TeX.

## The reduction to three-point inequalities

The arc construction uses the minimum degree to ensure each pair occurs at most once on any one circle. A pair of endpoints cannot occur on more than two circles. After resolving multiple intersections, a crossing between two arcs on the same support survives with probability zero, and one between different supports survives with probability $1/4$. The expected number of retained arcs is $m$. All $n$ vertices are kept and every sampled graph is simple, so the conference crossing inequality applies to each outcome. This yields exactly $U(n,m)=n(n-1)-2(73m-305(n-2))/9$.

The sum of squared norms is divided by two. It therefore counts each unordered pair once in $A$ and each of the three corners of an unordered triple once in $K$. A triple with precisely two unit sides contributes $1-h(r)$ to the upper estimate for $D$ at its unique opposite pair $r$. Three unit sides contribute $3(1-h(*))$. A pair of codegree two is exchanged with the pair of its two common neighbours by a fixed-point-free involution, because two distinct points have at most two common unit neighbours. The squared lengths of the paired diagonals sum to four. If one is a genuine unit pair, the other has length $\sqrt3$. This explains both exceptional tests and the coefficient two in the last ordinary test.

Every pair occurs in $n-2$ triples. Hence the inequality at order $n$ reads

$$
 S+2F\ \ge\ \beta\binom n2+\eta m+
 \sum_{\{x,y\}}\{q(r)+c_{xy}h(r)-(86-n)f(r)\}.
$$

The ordinary triple $(0,r,r)$ gives $2f(r)\le A(0)-f(0)$, since $K(0,r,r)=A(r)+2\langle W_0(0),W_0(r)\rangle\ge-A(0)$. The program checks the stronger displayed numerical bounds in the paper directly. In particular they cover ordinary $r=0,1,2$ with their specified conventions. Together with the special row they imply the stated $B(n,m)$.

An independent bound follows from the norm calculation below. Set $\lambda=(n-2)/84$ and $N=\binom n2$. Since $A+q<5$ and the grouped $q+ch$ terms are nonnegative,

$$
 S+2F\ \ge\ \lambda(\beta N+\eta m)-5(1-\lambda)N .
$$

Here the extra term $2(1-\lambda)F$ was dropped. This argument also gives a positive margin for each $79\le n\le86$ at $5n+38$ pairs. Both estimates are increasing in $m$ throughout this range and $U$ is decreasing.

Deleting a vertex of degree at most five preserves a violation of $m\le5n+37$. The minimum degree in a least counterexample is therefore six or more. The elementary estimate for $S$ follows from $(d-10)(d-11)\ge0$. For endpoints at distance greater than six, their closed neighbourhoods have sizes $a,b\ge7$. Every other point is farther than three from at least one endpoint. This forces $F\ge ab+\min(a,b)(n-a-b)\ge7(n-7)$. The exact arithmetic reproduces the two elementary minima $56$ and $974/3$ and all eight margins in the distance table. The smallest margin is $14137/15000$ at order 86. Replacing 468 by 467 there gives $-265432/5625$ even at the stronger journal crossing line. That comparison provides no further exclusion.

## Derivative checks and a correction

The initial draft with LF digest `ba6ce5043f1128c8b88e8a1545b9947b626b71453cfcf1892d6acd4c01388379` and Python source `a9d664cee4151a8147174d523f7e7041c1c52c12ea43b602da859381d678ca21` used $x a_r e_s + y e_r a_s$ for the part differentiating $(rs)^k$ once in $P_k$, $k\ge2$. That derivation interchanges the two radii. The corrected expression is $y a_r e_s+x e_r a_s$ since $\partial_r(rs)^k=k s(rs)^{k-1}$. For $k=1$ the direct computation differentiates $L$ instead, giving $\partial_r L=r$, so $P_1$ keeps $x a_r e_s+y e_r a_s$. I checked the corrected article in the ready folder and the single corresponding change in the verifier. I compared all seven subdivision rows, three derivative maxima, four pair bounds and eight exact order margins to the recorded Python output. No change to the rational witness was needed.

For the mixed second derivatives I checked $T'_k=kU_{k-1}$, $|U_j|\le j+1$, $|U'_j|\le j(j+1)(j+2)/3$ and $u U'_j-jU_j=U'_{j-1}$. The last identity follows by differentiation of the generating series. In particular the second $V$ derivative is $k(rs)^{k-4}U'_{k-3}(u)/4$ for $k\ge4$. The five majorants follow, with zero terms for the missing low indices. The first derivatives of $L,V$ are bounded entrywise in absolute value by $(x,y,x+y)$ and $(2xy^2,2x^2y,0)$. Their absolute second derivative sums are bounded by $3$ and $2(x^2+4xy+y^2)$ using both ordered mixed partials. Thus $H_k$ is the sum of fixed entrywise bounds as needed for the covariance estimate at clipped cells.

For the pure derivatives our code uses a sharper estimate. Set $p=rs$ locally, $u=L/p$ and put $u_r=\partial_r u$. Then $p u_r=r-su$, $p u_{rr}=1-2s u_r$, $p u_t=-t$. Differentiation gives

$$
 (C_k)_{rr}=k(k-1)s^2p^{k-2}T_k+
    \bigl(2(k-1)s p^{k-1}u_r+p^{k-1}\bigr)T'_k+
       p^k u_r^2 T''_k .
$$

Interchange $r,s$ for the other adjacent derivative. Also $(C_k)_{tt}=-p^{k-1}T'_k+t^2 p^{k-2}T''_k$. Since $|r-su|\le t$ by the cosine rule, the coefficient $2k+2$ in the $d_1 z(x+y)$ term may be reduced to $2(k-1)$. The paper uses the triangle inequality before cancellation. The other terms come from the product rule with the vector inner product. These bounds remain valid with a fixed unit argument, using its constant vector and keeping the corresponding positive estimates for the derivatives in the lengths.

Heron's product is $4V-4L^2$. Replacing each nonnegative factor by its lower bound and dividing by $4x^2y^2$ gives the lower bound on $1-u^2$. When it vanishes one uses the polynomial bounds. Otherwise $|T'_k|\le k/\sqrt{1-u^2}$ and $|T''_k|\le(k^2+|T'_k|)/(1-u^2)$. Both implementations test the first improved bound by squaring integers. Every remaining power of $rs$ has a nonnegative exponent for $k\ge2$. Polynomial continuity covers the boundary $rs=0$.

The Bernstein derivatives of orders one and two use factors $5$ and $20$ before conversion from intervals of length $1/16$. Squared norms and forward differences use integers. Since $C_k$ has degree $2k$ in the lengths, the full conversion for a second derivative is $256/(10^{34}16^{2k})$. This applies to $A$ as well, followed by the factor $1/84$ for $J$.

## Grid coverage and the production computation

A clipped cube has only feasible grid corners as vertices. One tight triangle condition together with two fixed coordinates determines an integral third coordinate in grid units. Two tight conditions force one coordinate to zero and equality of the other two. Either the resulting segment is cut at grid endpoints or the third equality gives the origin. The square with one fixed unit coordinate obeys the same argument. Choose a probability on the vertices with the target point as mean. Taylor's formula and Cauchy–Schwarz give error at most $\sum M_{ij}/(8D_0^2)$ from the coordinate variances. In a fully feasible cell, successive linear interpolation gives the analogous sum over the pure second derivatives only.

The right extension across two has a smaller value at the endpoint, so the larger $f(2)$ can be used in every corner test. The adjoining cells on the left cover the genuine endpoint. If several coordinates equal two, they can all use left intervals before ordering the coordinates. Our program descends recursively through boxes, discarding a box only for a violated necessary triangle inequality or by permuting the ordinary coordinates. A reversal among child indices can only happen within an equal block of parent indices. The exceptional side is held fixed. Both programs reach final denominators of 512 on ordinary triples and 1024 on triples with one exceptional side.

For the production code the scale is $Q=10^8$. At most 55 coordinates change by less than $1/Q$ each. With rounded squared norms at most five the sum of absolute errors in the vector dot products before their final rounding is bounded by $2\sqrt{275}/Q+55/Q^2<34/Q$. Each Chebyshev error is at most $145/Q$, because perturbing the cosine costs $k^2/Q$ and the recurrence errors propagate with coefficients bounded by $k-j+1$ for $2\le j\le k$. The dot products before rounding have sum of absolute values at most five per orientation. The stated allowance $3000/Q$ for $D$ covers the three angles, their final roundings and the three errors in $f$. The allowance also covers $q+h$. The allowance doubles for $q+2h$.

In the pair calculation the choice of $\lambda$ uses computed endpoints, so the two *computed* longer-side endpoints agree after subtracting $\lambda x^2$. The exact values are covered by the convex endpoint error allowances. The two additional quadratic interpolation errors total $|d|/(2(2j+1))$, or half that amount at $(*,\sqrt3)$. The integer square root endpoints and midpoint enumerate the whole longer-side range after the range-length check. The rightmost endpoint two can use the interval to its left.

The Python checks preceding the fixed-width arithmetic are sufficient. The largest permitted sum when testing the entry norms before bounding the total norm is $220Q^2<2^{62}$. The angular recurrence products have size at most $4Q^2$. The polynomial controls, except for the substitutions into the final four-term formula for $P_k$, are formed in arbitrary precision. The substitutions are nonnegative and bounded beforehand by the code. The sums and ceilings fit the indicated integer ranges. The extrapolated numerators formed in inactive branches of the piecewise interpolation for $q$ have size less than $2\cdot 6\cdot8192\cdot4\cdot10^9$, also safe.

## Independent integer replay

The scale in [check.js](check.js) is $B=2^{25}$. For each vector the maxima of the six lengths of the control vectors and of the corresponding lists of first and second differences are rounded upward before the derivative factors. Every term for $H$ and $J$ and every one of the four coefficients of the pure second derivative bound is rounded upward separately at scale $B$. The ordinary norm calculation similarly rounds up each $r^{2k}e_r^2$ at the upper endpoint, using the maximum control norm for $e_r$. It yields $A\le4985363/B<4/25$ on ordinary intervals and $A(*)\le131565218/B<4$. Adding the independently rounded maximum endpoint of $q$ gives $A+q\le141641106/B<5$ everywhere. The input checks include all 1045 internal joins and the nonnegativity of all 34 specified values of $q$.

For triangle vertices the program rounds the exact $f$ and the coordinates of $Y_k$ to the nearest multiples of $1/B$. There are 30 coordinates, so the vector error in the full direct sum is less than $3/B$. In one orientation, summing absolute errors over frequencies and including the 11 rounded dot products, the error is at most

$$
 \left(3(\|Y(r)\|+\|Y(s)\|)+9/B+11/2\right)/B.
$$

This is less than $8/B$ for two ordinary arguments and less than $13/B$ with one special argument. The cosine is rounded to nearest with an explicit integer residual check. Each step of the Chebyshev recurrence is also rounded to nearest, giving total error at most $145/(2B)$ as above. Thus the rounded polynomial value has absolute value at most $1+73/B$. The exact sum of absolute dot products in one orientation is at most $0.16$ or $0.8$ respectively. Including the final rounding, the angular errors in units of $1/B$ are at most

$$
 8(1+73/B)+0.16\cdot72.5+1/2<21,\qquad
 13(1+73/B)+0.8\cdot72.5+1/2<72.
$$

The total error for $D$ is therefore at most $(21+2\cdot72+3/2)/B<170/B$. The comparison in the program first adds the allowance $170/B$, then uses the exact bound on the interpolation error with denominator $8D_0^2 B$. The least remaining positive margins were $177600/2^{48}$ and $2047836/2^{48}$ for ordinary and one-special triples.

The only arithmetic with the JavaScript Number type on this part uses integers and dyadic scalings, apart from the division for the cosine and the ceiling in the upper bound on $|T''_k|$. Each of those two divisions is checked by integer multiplication. The cosine numerator is at most $2\cdot6144^2 B<2^{52}$. The denominator is at most $2\cdot6144^2$. The largest product in the Heron tests is bounded by $10^4(2\cdot96^2)^2<2^{42}$ after taking the minimum with the denominator.

At most one argument is special in a triangle vertex test. Thus sums of absolute products of rounded coordinates are below $B^2$ since $(0.4+3/B)(2+3/B)<1$. Multiplication in the angular recurrence is bounded by $2B(B+73)$. Each accumulation of the products of dot products with Chebyshev values has absolute size below $2B^2$. The derivative substitutions are nonnegative, with integer range checks on their totals and their scaled comparisons. The absolute size of the rounded corner value is less than $8B$, so multiplying by $8\cdot1024^2$ stays below $2^{53}$. The key for caching a corner is injective, using radices 6145 and 6146 and shifting the final index by one for the exceptional symbol.

### Exact checks of the diagonal pairs

For the pair tests, the scaled input rows and every quantity in the polynomial recurrence use arbitrary precision integers. Put $D_0=8192$, $U=10^{17}(D_0/16)^5$ and $Z=U D_0^{10}$. The row of vectors at a grid point has denominator $U$ and the row of $Y_k$ has denominator $Z$. Evaluating $2C_k$ on the integer side coordinates starts with $2,r^2+s^2-t^2$ and uses only integers. Multiplication by $D_0^{20-2k}$ puts an angular term at denominator $2Z^2$. Thus $84Z^2$ serves for every endpoint of $q+h$ and $q+2h$, with exact divisibility checked for the special triangle. The error for $h$ is bounded by the rounded-up Hessian estimate from the paper with the scale and derivative rounding described above.

Our last test uses a linear optimization in two variables. For a pair of side intervals put $D_0r=i+u$ and $D_0s=j+v$ with $0\le u,v\le1$. Let $c=4D_0^2-i^2-j^2$. The identity of the two squared lengths implies

$$
 c\le (2i+1)u+(2j+1)v
       = c+u(1-u)+v(1-v)\le c+1/2 .
$$

The program enumerates every interval pair whose closed rectangle meets the circle and has $i\le\sqrt2 D_0$. It minimizes the sum of the two linear interpolants over the displayed strip in the unit square. To see the exact rule, put $p=2(2i+1)$ and $q'=2(2j+1)$ and let $x,y$ denote the two endpoint increments. For given total $t=pu+q'v$ allocate first to the smaller of $x/p,y/q'$ until its capacity is reached. The resulting function of $t$ is convex and piecewise linear. An unconstrained minimum occurs at the total capacity of the negative slopes. Clipping this value to $[2c,2c+1]$ attains the constrained minimum. The program rounds the resulting value downward and deducts twice the sum of the two interpolation errors for $h$. At $(*,\sqrt3)$ the same calculation uses just one variable with a correction at most $1/4$ in the unscaled strip.

All 16385 interval pairs pass. Lower bounds in units of $10^{-9}$ are 132578 for $q+h$, 117686 for the special row, 695281 for the two-diagonal test and 486988 for the special two-diagonal test. This completes the independent check.
