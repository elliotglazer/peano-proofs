# Working notes on the old point rows

The question is how far the upper comparison can be pushed on numerical data. I kept the supplied tuple and the one old system. The article (`teams/11/oldrows-audit-proof.tex`) gives the calculations. The author review (`teams/11/oldrows-audit-review.md`) gives the dependencies, limits and checks.

## Keeping the numerator honest

The point code tests independence by the bounded relation criterion. This immediately gives independent initial segments, because any relation on a segment extends by zero. No monotonicity of the numerical cutoffs is needed. It also handles the zero-index analytic test, which still calls for one nontorsion point.

The useful lower bound for the leading minors of the point Gram matrix is \(d=(2^{-r-1}\mu_0)^r/2\). In transferring ML 2.17 I divided the abscissa determinant of order \(a\) by \(2^a\). Losing this factor changes the row normalization. A rational approximation at a scale fixed before the input point heights is given would also be unsafe. Instead a single sufficiently large \(n\) makes the determinants and every later bounded rounded row accurate. Projection gives squared lengths at least \(d/(2D)\) with \(D=r!(M+1)^r\). Choosing the largest dyadic multiple below each prescribed squared length avoids a square-root decision. One further dyadic denominator gives actual group combinations. The optional diagonal separation leaves all copies of one input row identical.

The expression \(Q_i/d_0\) belongs to the test. The ordinary horizontal group operation uses \(Q_i\). The moving packet uses \([k]Q_i\). At the scalar calibration the cancellation is
\[
 ((A+u)/k^2)\widehat h([k]Q_i)-A\widehat h(Q_i)=u\widehat h(Q_i).
\]
Here \(u\) already contains the divisor \(d_0^2\). This is why the lower contact bound uses the unreduced physical height.

## Finding a finite set of contacts

A direct trial for all pairs of algebraic labels and discarded places would work in PA, but its decision test is awkward over moving fields. I instead multiplied every difference by the order of the full dyadic grid. Its abscissa is rational. At a retained odd good prime any negative abscissa valuation persists under doubling, with the same value. At 2 the change is exactly two in denominator valuation. Thus a rejected finite place can only grow linearly in the number of doublings. The bit height grows geometrically. A rejected large real abscissa stays in the large chart if the first exponent has the margin for every remaining doubling. This explains the term \(4FL+8\) in the initial test. With the number of rational point and place pairs denoted by \(F\), the next trial has rejection threshold above \(4h\), against a future obstruction below \(2h\). No pair rejects twice.

For a particular torsion label, the discarded contribution can be bounded by the same rational one plus the additive local duplication costs. The discarded places above a fixed rational prime have total normalized weight one. Maintaining the per-label statement also deals with the origin separately. For equal depths the retained sum over the grid can be computed from half the log of the retained denominator. At a single place one point pays at one label. A second point can meet the same label there, so I used separate packet comparisons at such a coincidence.

Three lists must be distinguished.

* The fixed omissions \(S\) belong to the old arithmetic family, before the signed layout.
* The finite analytic list covers every prime power of size at most \(2^{194T}\) outside \(S\). It can be larger than the positive overlaps.
* The rational denominator list is obtained after fixing the dyadic grid and the contact exclusions. One may exclude all the analytic primes here. Later windows in X 136.4 can in turn avoid both lists. These local omissions remove no old analytic summand.

At a retained prime, the reduction of the point selects its label after the extra \(n\) doublings certify membership in the grid. The elementary identity \(\Phi(x)D_h'(x)^2=4^h\Phi(D_h(x))\) for the iterated duplication abscissa shows that the distinct roots at odd good reduction have the same count as in characteristic zero. Even if a leading derivative vanished, the order inequality at a pole of multiplicity \(m\) first forces \(m\le2\). Thus no inseparability issue remains. Distinct residue tuples of all embeddings then give a unit trace determinant by interpolation. This is enough to enlarge the dyadic field at the paid primes.

## A basis independent of the list of good primes

I first tried clearing the rows of the ordinary Taylor matrix individually. This can give a primitive row while the lattice of the first several rows has nontrivial index. The correct object is the lattice of the rational flag. On each increment the coefficient of the latest order generates a subgroup \(\lambda_j\mathbb Z\). If \(\lambda\) makes the product-evaluation vector primitive then at each prime a maximizing product \(R\) gives a corrected Taylor row with leading coefficient \(\lambda\) integral locally. Clearing denominators off that prime shows \(\lambda/\lambda_j\in\mathbb Z\). This replaces any denominator containing a product of designated primes. Descending coefficient reduction in one frame per row keeps the height bound while preserving unimodularity.

The finite formal-series argument has two essential details. Near \(O\), directly dividing the slope by \(t-z\) needlessly introduces a small constant denominator. Subtraction of the two cubic equations cancels it. For order \(i\), cut off duplication at \(4^k\le d/i\). A higher factor is a homogeneous polynomial in the chart entries at stage \(k\). Its log cost is \(O_E(4^{l-k})\) on the small disc. The sum of those exponents is at most \(2i\), so coefficient extraction costs \(O_E(i\log(ed/i))\) uniformly in the point.

The lattice generated by the product list gives only the forward bound of IV 43.2. That works for the single packet estimate. The split translations in XVI 233.2 also expand a section in an output basis, for which this choice gives no reverse bound. I therefore addressed the two-sided choice directly.

## Removing the quantifier over algebraic abscissas

Square every product in the pencil list. Each becomes an ordinary polynomial in \(x\). For \(s=f+yg\), the local bound at both signs is equivalent at a finite place to tests on \(4f^2\) and \(f^2-\Phi g^2\). Testing \(f\) and \(yg\) separately at 2 can lose a unit. On \(y^2=x^3-2\) at \(x=3\), the section \((1+y)/2\) has values 3 and \(-2\) although each summand has a denominator.

Testing rational abscissas alone also fails. The condition
\[
 |X|_p\le\max(|X^2|_p,|p|_p)
\]
holds for every rational argument and fails at \(\sqrt p\). The issue is the rational slope \(1/2\) of a valuation. I considered splitting all denominator polynomials and cataloguing every valuation of every derivative at every root. A single resultant avoids this potentially large family of choices. Give each Taylor coefficient an independent variable, with weight \(\rho^j\) at order \(j\), and take the resultant of their generic linear combination with the product of the denominator polynomials. Its weighted norm is the product of the disk maxima at all the roots. On adding one numerator all factors increase weakly, so equality of the products detects each inequality. A closest denominator root attains the disk value for every denominator, even at a tied distance. A strictly larger numerator disk value gives an algebraic counterexample after choosing a residue off the zeros of one polynomial. The comparison itself uses only integral affine functions of \(\log_p\rho\).

At infinity, uniformly bounded rational sampling on the affine and reciprocal charts follows from polynomial Bezout lower bounds and derivative upper bounds. A maximum determinant among the finite real evaluation rows gives the reversing Euclidean norm. The nonzero lattice lower bound can be obtained by taking the resultant against the torsion abscissa polynomial after deleting its common roots with one nonzero numerator. On these roots the last nonzero duplication coordinate has rational product, so all its place logs cancel. This is a substitute for an unbounded search for an algebraic evaluation with good size.

The small-step lattice estimate also has a discrete proof. After rational rescaling the successive projected orthogonal directions to within a factor two of their lengths, clear the common denominator. A cube of side \(\lfloor m^{1/k}\rfloor\) has more than \(m\) integer points when the index is \(m\) in dimension \(k\). Subtraction in a common coset gives the required bound on the projected shortest vector. This avoids a volume argument on a changing dimension.

## Integer fiber identities

The formula for \(x(P+Q),x(P-Q)\) on different abscissas suggests using the numerator of their product, the numerator of their sum and the squared determinant denominator as one triple. On equal abscissas it becomes the duplication pair with final entry zero. The ordered signs therefore need no choice of a divided difference in this norm test. Rigidification follows from the value at the two origins. Compatibility with simultaneous doubling is exact by comparing two triples of equal bidegree without common zeros. Applying the local maximum comparison after many doublings and dividing by \(4^h\) gives the isometry with an explicit uniform tail.

The parallelogram identity on a free group of row symbols needs care. Formally \(B(x,y)=q(x+y)-q(x-y)\) need not be additive without cancelling a factor two. The identity proves additivity of \(2B\) directly, giving the expansion of \(8q\). Here \(q\) denotes the doubled theta line. Taking the common integer level divisible by four times each row denominator makes the power actual by two doublings. For a previously given rigidified identification comparison on the sixteenth power suffices for equality of norms.

In the split translation the marker difference is evaluated at \([D/(kl)]\,(x_0-Q)\) with \(Q=[k]P\). A translation on the same pole divisor would require torsion. The correct translation starts at \(N[Q]\) and ends at \(N[O]\). Its argument change contributes no second point factor. Point widths at the two split vertices are \(-2C\) and \(3C\), whereas the intermediate pullback has its center in the argument. The successive costs are \(2CH,3CH,5CH\) per square scale. Both directions use the same saturated Taylor flags even over primes where the point reduces to infinity.

## Ties and the final prefix

I checked five different kinds of ties.

1. Repeated scalar offsets are assigned one integer realization. A finite nonnegative system of linear equations can first be solved in a rational box about the desired exponents. Then decompose by nonnegative rays of minimal support and round the coefficients down. The determinant bound on those rays limits the initial loss. Independent rounding of summands and sums failed in 230 of the 900 small trials.
2. Angular rounding on a rational approximation of the orthogonal map keeps the \(5^4\) fiber bound. The shell argument actually gives angular radius \(11\beta/20\) before the last center match, so a positive numerical tolerance is available there. The PA cluster choice of prices is retained.
3. Different station heights can coincide. Use a strictly larger containing height and physical ages. The station charge stays on the original parent.
4. Endpoints shifted by a logarithm can touch. For one prime take \(x_j=u+j\log p\) on the whole active band, dropping time cells touching a rational enclosure of any possible endpoint. This costs a known amount depending on the actual finite list. A row retains every active occurrence. Prices on these cells use the smaller frequency, at the larger time. Pairwise payments without the common polygon would have no cokernel justification.
5. The first polynomial threshold of SG 8.1 is a rational weak test. The first hit can be at any index below \(r\), including zero. The normalization uses \(1/\delta_m\) and every earlier polynomial coefficient is bounded by \(2^{-20T_m}\). Those facts suffice for the signed test. If there is no hit, taking the initial precision \(v=u+3\) yields all the inequalities \(|d_{i,t}|<2^{-t-2}\) for \(i<r,\ t\le u\). The no-hit calculation uses the true individual bound \(M_8 8^{-k}+2^{-b_*}\) on the polynomial tail. There is no induction on the analytic order.

The endpoint comparison requires the original first charge, the proper joint realization of the eight profiles and the mixed graph, with the ordered choices in EQ12. The results here reduce the arithmetic calculations entering that comparison. They leave open a complete derivation in weak arithmetic of the geometric input on the resulting signed layout.
