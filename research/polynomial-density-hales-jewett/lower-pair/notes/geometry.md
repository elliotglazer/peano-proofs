# Geometry under a binary edit

## Word selection and changing the law

A useful toy example has one alternating character on a binary word, for instance $(-1)^{\sum_i x_i}$. If a block has even size, the response at that block is constant as its logical bit varies. This does not force constancy along any particular old single-site variation. One can also vary the parity support with auxiliary marks and choose a block according to this support. Recovering the law by averaging the resulting selected tests over all blocks would require controls on the selection probabilities and their dependence on the applied edits. The criterion for a lower response applies to *one jointly coupled chart*, with the original marginal at every logical word. This is why the measurable invariant data in the application must be collected before selecting the map. The common-law assertion is supplied separately by the off-mark argument. Finite color selection alone does not prove it.

For a deterministic label table depending on the entire word, summing labels over all physical sites without extra coordinates loses the distinction between mixed blocks, single blocks and exterior coordinates. One extra bit at each singleton suffices for the first and second sums in `lp:mask` if it is copied also on internal pairs. A separate pair bit is needed to vary a single transversal without varying the projected input. Both bits are forgotten *after* selecting the map. This gives all three differences even when exterior labels are arbitrary functions of that input.

## What a matching detects

Let $E=JPJ^\top$ toggle a set of disjoint complete bipartite rectangles. The two polars $Q,Q'$ represent the initial and final relations in extension coordinates. Although $Q'-Q$ has finite rank for every finite edit, that comparison by itself gives a bound growing with the number of affected sites. To prove closure under multiplication one needs a different bound. A functional annihilating $T$ has bounded disjoint rank at either end, with a cutoff chosen from the invariant law *before* the number of matched pairs. Compare it on a rectangle joining two untouched sets $U,U'$. The resulting form up to fixed rank errors is the form on the two lists
\[
       (GJ)_{U,\cdot},\qquad (J^\top G')_{\cdot,U'}
\]
given by $\sum_i f(x_i y_{P(i)})$. A nonzero value on a product gives a matching minor of full size despite the two spans only having bounded codimension. No inversion of $P-J^\top QJ$ and no control of the compressed diagonal discrepancy is required for this step.

An alternative algebraic calculation suggested trying to work with $U_0=\{a:TaT\subset T\}$ and an approximate inverse $Y$ of a matching plus a compressed polar. It would require $Y$ to be approximable in $U_0$ up to bounded rank on every matched list, and the compressed polar to be approximable in $T$ with uniform errors, including the diagonal. The latter is precisely the problematic direction. The two untreated pools avoid both conditions. Subsequent algebraic restrictions on the diagonal can be obtained after closure.

## Prescription and unobserved sites

Prescribing an arbitrarily large all-zero rectangle and dividing a rank failure probability by the reciprocal of its probability need not work. A conditional bound may deteriorate like the exponential of the rectangle area. The retained information matters. Hold the candidate list sizes fixed and randomize their placement in a much larger reservoir. Forgetting every placement except a sublist containing no prescribed pair makes the conditional density close to one by a variance estimate over completions. This cannot include a prescribed pair itself. Keeping both endpoints of one required fair edge gives variation distance $1/2$ for every reservoir size.

For the rank calculation after the edit, keeping the thinning bits and all placements could reveal the endpoint pattern exactly. Use only the colors from the two external sets to each candidate site. Although computed from the same realization, a fixed finite palette costs only a finite sum of cut discrepancies, uniform over every coloring. With the number of candidates fixed, this sum tends to zero. Thus the event of a failure of the thinned span can be estimated by a pivot test in the unconditioned model. Any choice of extension must have the same interpretation for all placements compatible with this color argument.

## The symmetry obstruction

This example records the adverse calculation behind the revision of `lp:sym`. A matching finite model is in the companion check `compact-pair/checks/idealizer.py`. Use characteristic two, $H=\mathbb F_2^6$, with the symmetric pairing exchanging the first and sixth basis vectors and the middle pairs $(2,3)$ and $(4,5)$ in order. Let $A=E_{25}$ so $A^*=E_{34}$, and $N=A+A^*$. Take $T$ spanned by all first-row and last-column units and by $N$. The adjoint interchanges the first-row and last-column units. The middle term has square zero and its products with the outer units stay in their span. The algebra has zero common kernel. Both $A$ and $A^*$ idealize it. Consider
\[
 Q_{ij}=\begin{cases}
 A&i<j,\\ A^*&i>j,\\0&i=j .
 \end{cases}
\]
It has the decomposition into $N$ strictly below the diagonal, $A$ on the diagonal and the constant array $A$ everywhere. The last array factors through a single $H$ and has finite rank. If desired, add a symmetric $T$-valued array on disjoint pairs of sites so that every nonzero functional on $T$ has infinite disjoint rank. For example assign infinitely many private edges to each basis vector of $T$, with that value and its adjoint on the two orientations, all other entries zero. On rows formed from the smaller endpoint of each of these edges and columns from the larger, taken in a successive disjoint ordering of the pairs, the original $T$ contribution is strictly lower triangular and the added diagonal is nonzero for a detecting functional. The constant error costs bounded rank.

The scalar functional $f(X)=X_{25}+X_{34}$ vanishes on $T$ and on every self-adjoint block, and $f(A)=1$. Hence $f(Q)$ has all entries one off the diagonal and zero diagonal. Its leading $n$ by $n$ section has rank at least $n-1$. If a symmetric approximation with off-diagonal blocks in $T$ and self-adjoint diagonal blocks were possible, $f(Q)$ would have finite rank. This disproves that strengthening even in the presence of zero common kernel and complete disjoint-rank detection, as a consequence of the algebraic hypotheses alone. It does not construct a full density counterexample.

What survives is enough. Correct the skew discrepancy of a matrix over the idealizer using a common finite pivot system on rows and columns, in the idealizer itself. The images on simple components are already onto on $T$, so this correction loses no tested infinite rank. There is no need to construct a self-adjoint lift through the quotient by $T$ in characteristic two.

## Two different uses of tags

For linear rows whose values must merely be retained, dependence on the candidates before thinning causes no problem. Their Fourier factors are separate in the two sets of bits used for the rank test. For injectivity on a finite space of covectors, the initial space must itself be chosen before the placement. Otherwise the span of the vector equal to zero on all candidates and one elsewhere is permutation-natural on the enlarged sample, yet every tested sum vanishes. The actual spaces are intrinsic vertical and annihilator spaces in the initial diagrams. Their equivariance is on the original realization. This difference explains the separate hypotheses in `lp:law` and `lp:inject`.
