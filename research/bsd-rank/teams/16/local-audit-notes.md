# Research notes on local lifting in the growth argument

I worked with the local manuscripts ML version 4 and MI version 6. Page and line references, dependencies and precise inputs are in local-audit-review.md. These notes record the computations leading to the supplementary arguments, including failed approaches.

## Relative ramification

The determinant of a conjugate integral basis controls a general simultaneous equation. In the chart problem the equation has columns of powers of a uniformizer, so a single column of its inverse has denominators dividing the derivative. Taking the column with leading numerator one shows that the different exponent is optimal on arbitrary tuples. This distinction matters numerically. The determinant has order 425007 while the derivative has order 3498 in the splitting-chart valuation. Special tuples can lose fewer digits.

I used the following names in the calculation.

\[
 E=U(3^{1/4}),\quad E'=E(\zeta_9),\quad
 T=E'(\pi^{1/9},(-2)^{1/9},(1+3i)^{1/3}),\quad
 K=E((\pi g)^{1/3}).
\]

The advantage of the intermediate field \(E'\) is the abelian group of exponent nine. A cyclic quotient contributes the difference between its different and the different of its maximal proper subextension. For a degree-nine radical \(x\) write \(L=E(x), M=E(x^3), B=E'L, M'=E'M\). The three conjugates \(M(x\zeta_9^j)\) have equal different over \(M\). Subtract the tower through \(M'\) from the one through \(L\). The contribution is

\[
 3d(L/M)+6(d(M/E)-d(E'/E)).
\]

An early total of 3066 for \(d(T/K)\) dropped a contribution of 432 in the base change. The corrected calculation uses every term. For the 27 valuation cases the last term contributes \(27\cdot24\). For the nine unit cases it contributes \(9\cdot(-24)\). Their net is 432.

For the unit cases the cancellation can be read before extracting the second cube root. If \(a=3s\) in the exponent of \(\pi\), put \(x^3=\pi^s(1+y)\) and \(C=3/((1+y)^3-1)\). Dividing the cubic radicand by the cube of \((y/\pi)^s\) gives

\[
 C^s (1+y)/(1-Cy-Cy^2)^s.
\]

Since \(C\bmod3=-1/b\), the coefficient of \(y\) vanishes precisely at \(s=b\bmod3\), and the next coefficient is nonzero. Thus the last cubic exponents are 38, 30 and 22. The contributions over \(E'\) are 138, 66 and 42 in counts 27, 6 and 3. The cubic terms add \(9\cdot22+4\cdot6=222\). This gives 4470 over \(E'\), 6900 over \(E\), and 3498 over \(K\).

For a separate numerical derivation I kept the nonabelian group over \(E\). Write an automorphism by four exponents on the radicals and the cyclotomic generator. Group together conjugates of generators for each cyclic subgroup. On the resulting 76 unknowns \(i(g)\), solve the equations obtained by summing outside each explicit stabilizer. The nine-degree fields in this test are \(E(x)\) itself, before adjoining the ninth roots of unity. The resulting equations determine all 76 unknowns. The counts on the 242 nonidentity elements over \(K\) are

| \(i(g)\) | 3 | 21 | 39 | 1119 |
| --- | --- | --- | --- | --- |
| Multiplicity | 216 | 18 | 6 | 2 |

They sum with weights to 3498. The subsets above each value are subgroups. The supplementary proof does not require the computation of these individual breaks.

## Descent to the actual base

The first multiplication by three gives agreement modulo the uniformizer only after passing to the kernel supported on the new leaves. From one digit the iteration \(s\mapsto\min(3s,2916+s)\) reaches 2187 at seven steps and 5103 at eight. The first multiplication and these eight steps give \(t=\lceil9/h\rceil\). A two-layer interval at \(h=8\) cannot be justified by this bound alone. No optimality of nine on the actual orbits is claimed.

I initially expected a second interpolation penalty for locating the invariant coefficients. If the order and action matrices are reductions of exact ones, every approximate solve is already congruent to an exactly invariant coefficient list after just one loss. A unit minor of that list gives a basis whose multiplication table, normalizers and transposes are exactly defined over the lower ring. Recovering a scalar in the lower truncated ring uses the injective residue inclusion and costs no extra loss. This reasoning would fail on arbitrary truncated actions. Use MI 33.1 first for orders specified through compatible digits.

A generic map can be transported to a new order by using its own image. Between two pre-existing orders a generic map may fail to be integral. On the marked subinterval the map is multiplication followed by closure and torsor projection. On the special intersection the map from the upper group is a composite known to be faithfully flat. Therefore only a coordinate surjection on the leaf side and an injection on the bottom side are needed. Taking transposes reverses both. There is no need for a flatness assertion about the intersection itself. The last deck generator acts on the three-translate ambient group. Stability of each selected layer under that generator would be an extra assumption.

## The reduction kernel and the valuation reader

A nonzero point of order \(p\) reducing to zero has an augmentation coordinate of valuation at most \(e/(p-1)\). For \(e<p-1\) this excludes trivial inertia factors from that kernel by taking the induced orders. Its character dual has only trivial constituents and the same assertion forces its reduction map to be injective. This yields the actual cyclotomic inertia action on the original kernel. One prime-to-\(p\) inertia element gives a projector on the entire ambient group even if only a subgroup carries an order. The assertion that the complementary group is unramified needs either the full order or the determinant on the rank-two column. An extension of two unramified modules can itself be ramified.

For the simultaneous valuation test I first considered splitting every relevant unit over the final maximal unramified field. Introducing those units after selecting the last field would force an unnecessary repetition. Instead take representatives over the old unramified field, indexed modulo \(p^{D+1}\). Taking a \(p\)-th root lowers the exponent in the congruence by one by the simple-root calculation in the proof. Add all unit radicals, the roots of unity, the uniformizer radical and the prescribed action tables, then take the maximal unramified subfield in this fixed normal table. The double annihilator argument over the cyclotomic extension produces the one element acting trivially on all the original units and reading one on the uniformizer. Any later enlargement permits a lift in inertia.

The smaller valuation-zero subspace at five is chosen before the auxiliary set, using the residual class space. The actual reading element is chosen afterwards on the supplied finite list. The separate trial value \(r_5=5\) on a test ring does not impose any global value of that parameter.

## Kummer depth and the two cubic line calculations

For the irreducible representation at three the scalar contractions of the restricted cocycle should be taken with the twist, on \((\operatorname{ad}^0 V)^\vee(1)\). Ignoring the twist interchanges the unramified and fourth-character checks. The residual splitting field has residue degree two, ramification eight. The possible augmentation minima are \(1/8,3/8\). Under special inversion at ramification four the nonzero leading linear forms at \(3/8\) all have the same weight. The order-eleven coefficient in the tripling equation then equates that weight to its unequal cube. The only possible minimum is \(1/8\).

For a lift of one quotient vector the translations form a group of order at most nine. Its cubic quotients have different at most eighteen. Equality at one of them forces the full rank-two group and equality at every nonzero character. In the Kummer filtration, eighteen is exactly depth four. Two independent characters of that depth would inject into the fourth layer, but the corresponding weight has multiplicity one in the twisted dual. After removing the cube layers the next allowed depth is ten. This proves the dimension bound directly from Kummer equations, without computing the norm annihilator. The global class-space calculation still has its own inputs.

The common degree-nine correction in the local torsor problems solves \(c-c^{p^2}=b\) for \(b\) in \(\mathbb F_{p^2}\). All roots occur in \(\mathbb F_{p^{2p}}\). The important ordering at level 81 is to take a difference at equal special entry before changing either parameter over larger constants. Every positive-layer correction is linear or pure Frobenius. The later unscaled linear correction lies in the original field of nine elements and preserves the solved layer. The numerical check enumerates the 729 residues using a primitive root satisfying \(T^6=T+1\).

At level 81 the graph lemma on the two endpoints applies over every unramified extension, with the norm condition on the full special group and connectedness on both sides where required. This gives a decision procedure over fixed constants for the residual conditions by enumerating submodules between \(nW\) and \(W\). At the residual test \(n=81\) and \(w(n)=12\). For a mixed extension \(n=81^2\) and \(w(n)=24\). The torsor coefficient calculation uses twelve digits in both cases. The degree-seven mixed comparison in lift81-proof.tex enters later. No actual mixed point is used to choose the prime set.

For the two rows at levels 27 and 243 I checked the abscissa quartic and pair-product resolvent separately. Both complementary cubics have discriminant exponent five. The translated root at order \(2/3\) requires the integral basis \(1,X,X^2/3\), whereas in the other row the dropped linear factor is responsible for the loss of two discriminant digits. The line minima over the two good bases are five and three respectively. The latter uses the filtered pair and the full special equation. In the proof the congruence for the potential order-two cubic coefficient of \(f\) would equate \(1+3h\) and \(1+5h\) through order seven, with \(v(h)=6\). This contradiction is where the tangent consequence of the direct test matters.

## Away places

For elliptic inertia on integral-invariant targets, a single element has order dividing the order of one permutation on at most 72 letters. Its \(\ell\)-part is bounded by the largest \(\ell\)-power at most 72. This yields the smaller simultaneous digit bound by a pointwise binomial calculation. The original larger ordinary trace estimates remain in force on the modular sources, including the squared resultant cost.

The norm equation at two for the inverted quartic forces \(d\) to have the class of \(-2\) over the unramified quadratic base. Untwisted the upper radicand has odd valuation and the two-step different is eleven. Twisting changes the quadratic subfield to the one cut out by \(i\). The top radicand now has even valuation and the first wild quotient forces upper different four. Thus the corresponding two faithful characters have total conductors eight and six. The temporary operator \(y\) tests two different systems on one module. Only the local selector from \(x_2\) is taken through the later transfers.

## Checks that caught calculation errors

The nonabelian table was first solved with incoming pivot indices assumed increasing. This is unnecessary and unsafe. The current routine eliminates every new pivot in all previous rows, then substitutes into the entire original list. The modular rank test originally read the stale pivot of a row that had already been replaced. It now reads the updated row at each column and separately checks every claimed nonzero generator. The full output is retained in local-audit-checks.md.
