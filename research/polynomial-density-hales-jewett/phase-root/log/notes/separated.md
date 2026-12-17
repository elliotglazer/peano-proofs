# PRL-01 · Summable errors across geometric scales

17 December 2026 UTC. Original note. Start from the [separated intervals](../../../phase-audit/window.tex) analysis in the sharp-count article. Can one discard the very large scale separation and the power $3d+1$ on the number of sizes? I want a bound that improves with $n$, so controlling the number of intervals is important.

Consider an arbitrary phase $F$ on subsets through degree $d$ with empty value one. Put $t_{j+1}\ge4t_j$ and $n\ge4t_J$. Denote by $b_i$ the expectation on a uniform subset with size uniform in $[t_i,2t_i]$. Let $c=2^{-d}$. The existing sampling comparison for $i<j$ costs
\[
 \sqrt{2t_i/t_j}+4t_i/t_j.
\]
For **fixed** $j$ the sum over all earlier $i$ is less than four. Use this sum instead of attempting to make each estimate accurate to a desired error. The derivative for deleting $H$ of size in the $j$th interval has empty value $F(H)$. Its disk is centered at $2cF(H)$ with radius $1-2c$. Thus on any list of previous indices, the sum of
\[
      \Re(b_j\bar b_i)-2c\Re b_j-(1-2c)
\]
is bounded by four plus the uniform bound on the total positive disk error at degree $d-1$ for the list. Kinds of defect invisible pointwise may now be charged just once, at the last index of a suitable class.

In degree one use a direct total error of at most 16. With $m$ the average of the unit factors and $M_s$ the average product at size $s$, the difference between $M_{s+1}$ and $mM_s$ is at most
$\sqrt{s(1-|m|^2)/((n-s)(n-1))}$. Indeed the next factor mean conditioned on the previous sites has that deviation in mean square norm. For $s\le n/2$ the geometric sum with ratio $|m|$ gives $|M_s-m^s|\le4s/n$, by using the minimum of $s$ and $(1-|m|)^{-1}$. For the average powers on each interval use distance to 1 or to 0. The smaller error is bounded by $2\min(t_i|1-m|,(t_i|1-m|)^{-1})$. Both sides of the changeover have a geometric sum, even at the root of unity boundary. The case $m=1$ has zero error.

For degrees at least two consider only the violations
$e_i=|b_i-c|-(1-c)>0$. Partition the directions of $b_i-c$ into at most $4R$ classes of diameter $4/R$ on the unit circle. Partition each edge of the square for the sup norm into $R$ pieces before Euclidean normalization. For a pair in one class the previous real expression is at least $(1-2c)(e_i+e_j)-8/R$. Indeed put $b_i=c+(1-c+e_i)u_i$ with unit $u_i$, and similarly for $j$. The constant and radial terms give the claimed linear bound, and we can drop the product of the errors. The cost of the angle is at most $(1+c)^2(4/R)+c(1-c)(4/R)$. This avoids partitioning into an area mesh. Use just the last violating index of each class as $j$. The discarded final errors are at most one each, and the derivative can be estimated separately in each class.

My first bound was a recurrence on the number of violations at a fixed tolerance. That leads to auxiliary logarithms or fractional powers in the induction. Use instead a free integer parameter $R\ge2$ and prove the total error is at most $C_d(R^{d-1}+J/R)$. Then summing the derivative bound over the classes is immediate, with the sum of all their list lengths at most $J$. No real exponents are needed. The base uses $C_1=16$. A choice $C_d=16^{d}$ should suffice.

For the real lower bound, consider only negative deficits $e_i=2c-1-\Re b_i>0$. Split into just two classes according to the sign of the imaginary part. Then the previous real expression is at least $(1-2c)(e_i+e_j)$ exactly. This gives $C_d(R^{d-2}+J/R)$ for all $d\ge2$ and at degree two an absolute constant total error using the direct base bound. So the average loss is of order $1/J$ in degree two and $J^{-1/(d-1)}$ for the real part in higher degrees. A change from unit to disk factors is by independent chord mixtures as in the earlier argument, applied before the positive-part estimate. Size multiples again follow from grouping.

Use in the [larger sample comparison](../../../phase-review/log/measurement.tex). At fixed degree and minimum and divisibility requirements one can afford samples of size roughly a positive power of $\log n$. Taking $J$ of order $\log\log n$ gives real loss of order $(\log\log n)^{-1/(d-1)}$. The earlier [finite transfer](../../measure.tex) alone already gives the same order with a smaller leading constant in the size of the sample. The larger sample matters for the phase obstruction at logarithmic degree. A natural next question is whether the angle loss is necessary in the induction or whether degree two allows an absolutely summable disk error too.
