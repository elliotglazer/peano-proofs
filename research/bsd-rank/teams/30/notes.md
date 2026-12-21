# Prime scales, phases and central samples

These are mathematical working notes for the two arithmetic arguments (`teams/30/proof.tex`). The review (`teams/30/review.md`) records the source comparison, dependencies, checks and gaps.

## Why the order of the phase argument matters

The rank manuscript uses a weighted supply of small positive angles in every sufficiently late octave. The companion elliptic RH manuscript also invokes Sato–Tate upstream of the joint phase law. In the Lean lower-bound argument a different decomposition is available. One first produces translation invariance and identifies the limiting group from restriction-family geometry and integral traces. Then a weak Rankin bound supplies just enough scalar control to force quaternion covariance. This avoids a circular justification in which one obtains the endpoint supply from a phase law that already used that supply.

There are two separate requirements.

1. For the octave it suffices that independent draws from one phase window give a quotient distribution close to the inverse distribution, tested on **one** bump at the identity. Overlaps of cells in the unit sphere give the lower bound.
2. For covariance, the upper bound on the scalar second moment and a difference estimate at degree two replace a full description of the marginal distribution. An earlier collection of windows can supply the necessary translations. This matters if applying a geometric estimate at a prime costs an amount that grows with that prime.

Neither requirement follows merely from writing down the Frobenius angles. For instance, an abstract family assigning the single phase \(i\) at every prime has integral trace zero and has zero scalar second moment. It gives no small angles. Its quotient distribution is concentrated at \(1\), while the inverse is concentrated at \(-i\). This is a counterexample to a deduction from integrality and the weak prime upper bound alone, independent of whether such a trace family can arise from a curve.

## Removing the graph obstruction

The scale group is written multiplicatively. This lets all scale comparisons use integers, even when the proof involves times smaller than the reciprocal of the largest prime considered. In the continuous proof a closed subgroup with a finite vertical kernel has a locally injective time projection. Local minima then contradict a strict comparison between an exponential and a real part. A naive finite proof would have to find a radius on which that projection is injective. A group can have nontrivial elements arbitrarily close to the identity, and the desired radius has no immediate uniform bound.

The replacement is a dichotomy for **words**, with no test for isolation. A repeated-trace triple at scale \(X\) gives two separated times and matching endpoint values of a geometric progression. A second collision provides a tiny step \(h=1+\nu\) in scale. The phase of this step either moves by more than \(A\nu\), or it barely moves over the whole first interval. In the latter case compare powers of the step with the other two points of the triple. If either comparison moves by more than \(A\nu\), it is the desired word. Otherwise the three real parts are approximated too accurately by a strictly convex progression.

There is a real sign issue here. The trace can be as small as one and the allowed phase motion over the interval can be much larger than \(1/\sqrt X\). It is invalid to declare that the intermediate real parts have the sign of the endpoints just because the phase motion is small. The repair divides by the positive sequence \(s_i=\mathrm{Re}(w^i)\). The quotient of two sequences obeying the same symmetric three-term recurrence is a weighted mean of its neighbors whenever the denominator and the averaging coefficient are positive. The endpoints control the sign. The original real parts are then concave. The gap is at least \(1/(1024X^3)\), while the interpolation errors cost at most \(1/(4096X^3)\). These inequalities do not depend on any transcendental separation estimate.

When the repeated trace is zero, fourth powers of the *individual* prime phases are one. The word must retain the order \(g_p^{-4}g_r^4\). Interleaving to \((g_p^{-1}g_r)^4\) can change the phase. For example \(i\) and \((3i+4j)/5\) are pure imaginary units and their quotient has real part \(3/5\). Its fourth power is not one. Blocking costs a larger intermediate scale, already covered by \(Y\ge X^{24}\).

For a word with \(A\nu<d\le\lambda\) the first multiple of \(d\) exceeding \(\lambda\) yields a phase step comparable with \(\lambda\), by the norm of the geometric sum. Pairs of opposite powers ensure one direction of the real-part recurrence initially decreases. The first sign change costs at most \(8/\lambda^2\) amplified steps. Taking the fourth power then returns close to the identity. This gives a polynomial bound in the scale ratio, the omitted prime threshold and the reciprocal tolerance. The complexity claim is about word length and maximum prime, not the bit complexity of a particular multiquadratic arithmetic implementation.

The same construction has a useful direction-sensitive variant. In a forward inequality it is unsafe to apply an inverse letter without further information. If opposite-time letters with arbitrary phase exist, repeat a product of two nearly cancelling letters until its phase returns near one. A four-dimensional cell argument bounds the number of repetitions. Charge this simulation at each original starting point. Carrying the approximate endpoint along the whole path would require a larger domain and a new accumulation estimate.


## A finite alternative to the tilted Euler product

The Lean Rankin argument damps the Euler product by \(p^{-\epsilon}\) and compares it against bounds on multiplicative bands. Directly multiplying all subset terms from a long list of windows makes the maximum possible product far too large for a linear shell bound to contradict it. Two changes repair this.

* Allow at most one prime from each window and thin the weights to exactly \(d_n=(1+\gamma)/(n+1)\) under the negated conclusion. No assumption on the distribution of weight *within* a block is needed.
* Charge the selection \(n+1\) for using block \(n\). Its normalized expected total charge is at most twice the horizon \(H\). Half the product weight now occurs below \(2^{4wH}\), even if other products are far larger.

The product of the thinned block sums splits into the telescoping factor \((H+1)/(N+1)\) and the excess \(\prod(1+\gamma/(n+2))\). Each doubling of the shifted interval contributes at least \(1+\gamma/2\) to that excess. The use of a binary length in the horizon prevents introducing a second exponential in the coefficient constant. For fixed \(\gamma>0\) the horizon is bounded by a polynomial in \(C,w,N+1\). The highest coefficient tested is still exponential in the horizon.

The proof works with a weaker hypothesis than the displayed coefficient bound. It suffices that
\[
 \sum |c_m|^2/m^2\le(16w+4)CH
\]
over squarefree products of at most one selected prime per block and at most \(2^{4wH}\) in size. Indeed this replaces exactly the dyadic summation at the end. This variant may be useful if the geometric input estimates only selected coefficients. The full modular inequality is a convenient way to obtain it.

A wide block of \(w\) octaves avoids a further prime distribution issue. At \(2^l\), compare the prime logarithmic sum to the logarithm of the factorial divided by \(2^l\). The first-power floor error and the higher-power error have opposite signs and are each at most two in base two. Over a block the total loss is then at most six. This gives rational normalization with the weights \(n/p\), or the needed lower bound for a taper with two one-octave margins. It does not yield the fine translated prime distribution used for the restriction-family estimates.

## What can be obtained from earlier windows

If \(M=\mathbb E QQ^{\mathsf T}\), then the real square of the difference phase has mean \(\operatorname{tr}(M^2)\). The relation \(\operatorname{tr}(M^2)\approx M_{00}\) alone allows the normalized law on the complex circle, for which the common value is \(1/2\). The weak Rankin comparison marks the scale \(1/4\).

There is an additional pitfall with the mean. The uniform law on \(1,i,j,k\) has second moment \(I/4\), and the scalar first moment of the difference also equals its own scalar first moment. Its vector mean is not zero. All four linear coordinates in the difference test remove this ambiguity by bounding the product of the mean with its distance from one. Approximate Haar under one scalar polynomial does not automatically give the other conditions.

An initial approach was to require the same scalar moment in all sufficiently late windows. That asks for a stabilization result which by itself might already involve nontrivial compactness. Another approach was to choose \(O(1/\eta)\) mutually separated blocks and use the difference bound at precision \(\eta\). The number can in fact be kept equal to 64, independently of \(\eta\). The observation is that in the trace pairing of a target moment and a rotated earlier moment, **both traceless errors appear as factors**. An absolute error smaller than \(1/8\) on the earlier average makes this a contraction once sixteen quadratic tests read every entry of the target. The cross estimate needs only the function \(q\mapsto(\mathrm{Re}\,q)^2\) for the 64 earlier windows. All finer tests use the resulting list as a fixed input.

The same idea has a packing version for the endpoint. If the endpoint failed arbitrarily late, choose \(4C_0\) bad windows, each satisfying the difference upper bound against all preceding ones. The difference probability for the equal mixture must be large by the cell count, while diagonal pairs have probability only \(1/(4C_0)\). The records need only the \(\Sigma_1\) existence of the finite successful comparisons. Requiring each record to carry statements about all *future* indices would invalidate that induction.

A different useful variant is available if pointwise comparisons are supplied for every earlier supported phase. Choose a largest finite list of occupied cells in a mesh of the quaternion sphere, using one realized point from each cell. Occupancy of at least \(k\) cells is existential over finite records. It has a maximum below the finite cell count in \(I\Sigma_1\). Any later point lies near one earlier representative. A Lipschitz test then allows averaging against the moving window itself. This version needs simultaneous estimates on internally finite lists and the same family of phase coordinates for the earlier observations and the later tests.


## The central-order entry point

The short-curve lower proof consumes the exact order at the stage producing the energy estimate. The later stages receive the numerical multiplicity and the geometric conclusions of that estimate. This suggests a smaller target than an internal construction of an entire completed function with its global zero set.

Let \(a\) be a least index with a nonvanishing witness. For each positive \(a\), seek a **common** integer \(B\) for all finite pairs of requested arguments in the ramp test. Include \(a\) in the central correction in the elliptic table. The coefficient \(b\) of the linear drift may vary with the entire table, including both requested points. It cannot vary between the two points without losing a term proportional to their absolute positions. The final estimate controls their separation. This distinction matters for translated profiles at high log frequencies.

The finite test can be motivated by taking the moments of \(R(v)\) with \(v=e^{-2x}\). The ramp term has Mellin moment \(k^{-2j}/(2j^2)\), and the quadratic correction has moment \(m/(4j^3)\). The two polar exponentials have opposite shifts and the constant term must be subtracted before taking moments. Failure to subtract it creates an extra \(8/j\) in the scalar equation. The log-derivative residual at \(s=2j\) then appears divided by \(s\), which is the Stieltjes transform of the reciprocal squared ordinates under the ordinary critical-line formula.

A finite list of ordinates with small tails would be convenient but would require substantial analysis to produce internally. Instead encode the functional on powers of \(y\), with denominator \(\prod_j(1+4j^2y)\). Positivity on squares and on \(y\) times squares is enough. The polynomial bounding the alternating sum need not have nonnegative coefficients. Write \(u_j=2j\) and take four consecutive indices. The coefficient of \(D+NU\) one degree below the leading degree in \(y=z^2\), divided by the leading coefficient of \(D\), is
\[
 \sum_j u_j^{-2}-\sum_{i<j}(u_i u_j)^{-1}.
\]
For \(j=10,11,12,13\) this equals \(-1102001/294465600\). Thus entrywise positivity of the moment vector alone is the wrong condition. Completing squares with the real and imaginary parts of \(\prod(2jz+\mathrm i)\) gives a direct polynomial identity in both signs. The argument needs no real algebraic geometry theorem.

To invert the moments, \(R\) itself is poorly behaved at \(v=0\). Multiplication by \(v^2\) compensates both the growth of the polar term and the number of prime powers. The derivative bound for a single clipped logarithm becomes \(3/k^2\), summable even before the amplitude is used. A Bernstein polynomial centered at the argument has enough concentration by a variance calculation. Two such polynomials suffice for a difference estimate. Consequently two explicit alternating sums suffice and the unknown bounded drift can be removed by interval intersection. The resulting arithmetic object needs no witnesses for positive semidefinite matrices.

The real-variable argument with the spectral sum is only an interpretation. One possible route to the positive matrices would be a family of rational symmetric determinantal approximations to the centered completion with matching logarithmic derivatives at the requested positive even samples and with a common bound on the ratio of its second noncentral coefficient to the first. The example in the article proves the implication if these approximations are supplied. There is no derivation here of such approximations for general elliptic curves. The local triangle estimate of the short-sums argument gives a different way to reach the same ramp conclusion.

## Positive kernels and the missing central row

Write \(s_j=2j\) and \(F_j=H_j(b)/s_j\), where \(H_j(b)\) is the sample after subtracting the claimed central pole. The usual half-plane matrix
\[
 K_{ij}=\frac{s_iF_i+s_jF_j}{s_i+s_j}
\]
has no direct control on remaining poles at zero. For \(F_j=1/s_j^2\) it is the rank-one matrix \(f f^{\mathsf T}\), \(f_j=1/s_j\). This passes every positivity test on the lower block, even though a residual pole would create quadratic drift in the ramp argument. Adding a row \(F_j\) and a finite corner makes it fail. The vector with first two noncentral coordinates \(f_2,-f_1\), interpreted as the first two entries of the list, is orthogonal to \(f\) and has nonzero pairing with \(F\). The mixed term against the corner can then be made negative and dominate its square term.

The augmented kernel has exactly the right dimension for a converse. The \(n+1\) sample values determine the moment functional through degree \(n\). The single remaining moment in degree \(n+1\) goes only into a final diagonal entry and can therefore be increased to saturate the mass bound. Clearing the denominators of a linear combination of \(1,(1+\mathrm i s_jz)^{-1}\) gives an arbitrary real polynomial in \(\mathrm i z\) of degree \(n+1\). The squared modulus splits into a square and \(z^2\) times a square. This proves a congruence between the two moment blocks and the augmented kernel.

The resulting positivity test could still be unstable at singular data. Changing the common drift by \(\varepsilon\) adds \(\varepsilon\) times a strictly positive Cauchy matrix to the lower block. The right corner price for the extension is only \(\varepsilon\sum 1/s_j\), by rational interpolation of the reciprocal function. A fixed unit of spare corner suffices at every resolution if the drift mesh refines at that rate. A fixed positive drift shift independent of the grid would cost an unbounded corner as the mesh grows. This is why the mesh size is part of the finite test.

One can also obtain an orthogonal realization directly. A first idea was to define a skew operator on the sample Gram vectors \(v_j\) by \(A v_j=(g-v_j)/s_j\), where \(g\) is the corner vector. This formula need not respect linear relations unless its values are projected back to the sample span. The reflection proof avoids the difficulty. The two lists \(v_j\pm a(g-v_j)/s_j\) have identical Gram matrices even at singular data. Successive reflections give the required partial isometry extension in the original rational Gram space. Its powers generate a positive coefficient matrix to every depth. This is a realization of the **sample data** only. It does not establish equality of the resulting series with any predetermined analytic continuation at other arguments.

For a direct coefficient test the center must move with the largest requested sample. With a fixed center and degrees tending to infinity, the disk in Cayley coordinates that contains all samples eventually reaches real parts arbitrarily near zero, where the Euler expansion is no longer directly controlled. Taking the largest sample as center makes all sampling coordinates nonpositive and the relevant disk stays to the right of the first sample. The rational substitutes for \(k^{-s}\) use a large reciprocal power \((1+\theta s)^{-L}\). Bounding by binomial coefficients would introduce large dependence on \(L\). The partial square-sum contraction in the proof removes that dependence completely. Positivity of this particular truncated expansion remains an additional condition.

## Interaction with the arithmetic rank assertions

For the upper rank bound, the dyadic endpoint is a local input to a motion argument and cannot by itself exclude an independent tuple with a nonzero coefficient. For matching witnesses, a finite Taylor witness somewhere bounds the least witnessed index, and failure at all smaller indices is a universal condition. Given the least witness, the zero index needs only the empty tuple. For a positive index, the new conditional inputs isolate two earlier steps, covariance and the energy ramps. The remaining tasks include producing actual compatible phase tables, establishing the collision and scaling inequalities, varying the auxiliary directions with rank-dependent precision, aligning the translations, and extracting rational points. The threshold in the new phase assertions must be uniform for the current internally coded curve, omitted list, prior support and requested precision. A threshold that works only externally for each standard parameter would not suffice.

