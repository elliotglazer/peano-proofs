# How scaling changes leading precision

## Question and obstruction

For a family with a specified point of infinite order and known analytic rank one, the ordinary full derivative is invariant under rational scaling of the equation. The arithmetic predicate uses only the Euler coefficients away from \(6|\Delta|\). Introducing extra primes in the scaling changes its leading coefficient by the positive rational product
\[
 \mu(h)=\prod_{p\mid h,\ p\nmid D}\frac{p+1-A_p}{p}.
\]
A lower bound by \(1/h\) is far from optimal. The individual Hasse bounds and a count of the primes give a first improvement, but using only the count misses a logarithm. Splitting the primes at the binary length \(n\) of \(h\), and then at \(\sqrt n\), gives the upper bound \(O(\sqrt n/\log n)\) on the absolute logarithm of the product. The matching lower bound needs many traces of each sign.

## Getting both signs without a prime number theorem

Write the CM trace as the sum of two normalized principal-ideal values at a split prime. I use the character powers \(0,1,2,4\), always removing the primes of \(D\). For positive exponents the unitary coefficients have partial sums \(O_E(\sqrt x)\). Partition the lattice by a period of the finite character, tile each residue class by basis cells, then compare \((z/|z|)^k\) with its integral on a disk. Only the annular boundary error and an integral of \(1/|z|\) remain. The integral of the angular part vanishes by an algebraic rotation. For the zeroth power the same cells give a positive main term of order \(x\).

The prime moment identity is useful only after proving a nonzero value of the corresponding series at one. Absolute convergence at a slightly larger argument allows the elementary identity
\[
 3+4\cos\theta+\cos(2\theta)=2(1+\cos\theta)^2.
\]
The resulting lower bound on the first or second power is of order \(\eta^{3/4}\) at \(1+\eta\). Partial summation of the lattice estimate makes the cost to return to one only linear in \(\eta\). A reciprocal integer fourth power works uniformly. This argument avoids both a zero-free region and a lower bound for the central derivative itself.

For a positive character power use the finite convolution for the logarithm of the ideal norm, weighted by \(1/n\). The partial-sum estimate permits replacing the inner weighted sum by its value at one at bounded cost, using only a Chebyshev estimate. The zeroth moment uses the same convolution without \(1/n\) and gives a main term \(\log x\). Removing higher prime powers now controls
\[
 \sum_{p\le x}\frac{A_p}{\sqrt p}\frac{\log p}p,
 \qquad
 \sum_{p\le x}\frac{A_p^2}p\frac{\log p}p-\log x.
\]
A long interval with fixed endpoint ratio forces both signs of the first moment. This gives the decreasing and increasing products. The constants depending on the original equation are deliberately very large, and the lower examples are effective as arithmetic constructions.

## Prescribing precision

For a known witness at the leading index, six more digits give a positive rational approximation of relative error below \(1/100\). To obtain a prescribed least successful precision \(t\), move its \(2^t\)-scaled value across \(11/8\) by taking a prefix of one of the two products. Every step changes the value by less than one percent. The final true scaled value is between \(5/4\) and \(3/2\). This proves success at \(t\) and failure at every smaller precision by the actual error budget. The needed bit length of the scaling integer has optimal order \(t^2\operatorname{len}(t)^2\). This prescription works at an arbitrary leading order. At higher orders the deletion polynomial mixes in the earlier coefficients, which is why the replacement for the rank assertions uses the prefix of the independent tuple.

## A fixed rational point and both extreme prices

At \(d=6\) the point \((12h^2,36h^3)\) has infinite order on \(E_{6h^2}\), and the full derivative is between \(1.89\) and \(1.91\). The least precision differs from the rational price \(b(h)\) by either zero or one. The two prefixes just before and just after a strict crossing of \(2^{-t}\) by the decreasing product realize both cases for each \(t\). For instance the primes with trace greater than one up to 113 are \(37,53,61,97,113\). Taking the first four gives \(h=11603237\), \(\mu=5990400/11603237\), with least precision and rational price both one. Taking all five gives \(h=1311165781\), \(\mu=599040000/1311165781\), with least precision one and rational price two.

The nonzero derivative input for this rank-one example comes from the short rational sum. The argument does not prove a derivative lower bound from the existence of an arbitrary rational point on an unbounded family of distinct twists.
