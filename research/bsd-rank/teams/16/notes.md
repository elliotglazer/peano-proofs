# Common sections, from masks to a translated motion

These notes concern the upper rank inequality. The input curve and a proposed independent tuple may both vary. I use the [rank manuscript at the pinned revision](https://github.com/openai/math/blob/82134501e62799757b9ca899d24403885c3dd1bf/preprints/The-rank-conjecture-of-Birch-and-Swinnerton-Dyer-for-elliptic-curves-over-Q-December-19-2026/build/main.tex#L25590-L30250). The source calls the two conclusions simultaneous vertical restriction (VF) and simultaneous translated flags. The precise statements begin at 10530 and 10752. The finite implications appear in `teams/16/proof.tex`.

## Distinct kinds of agreement

A return cut has three possible meanings. On a main slot one has the actual image of a supplying section cut, the image at critical width, and the class of one of those images after discarding small rank. Supplying width is the length of the slot plus the total active mask width and a margin. Critical width is just the slot length. It is dangerous to use an estimate on one of these versions at a place requiring another.

A toy counterexample uses a line of length ε, height one, and its zero subspace. Their discrepancy is ε at every precision while their height difference is one. One can also arrange a large difference of heights between lines of equal length by changing the norm. Thus an argument using only pair ranks cannot justify a height statement on a critical image. The literal subcut comparison in the proof applies at the supplying offset. For a smaller competing slot cut take its preimage in the actual supplying cut and use the degree inequality on that quotient. In Chapter 7 a new integral width estimate is still needed to compare degrees at the critical image.

For a bridge there is a similar trap. Identical normalized ranks do not force two images to agree. Two complementary lines in a plane have that property. Reduction can make a joint upper tail larger, even if the two marginals survive. Over the integers the lines spanned by (1,0) and (1,p) give the same reduction at p. Consequently one needs a colength bound at the common section image, then a separate bound on the difference of the high and low marginal lengths. The cost is twice the high colength plus the marginal difference, with a further twice the loss of section containment on the low side.

## Making one list of actual generators

My first approach was to optimize the clipped height of every generated target at every requested width, then take cumulative joins. This works for finite tables under a uniform oracle, but it asks for a large family of compatible answers. Taking actual sums of raw generators without clipping also fails as a substitute for the height estimate. Submodularity would give the number of shifts times the entire height of a block. The needed term is the number of shifts times an increment of height.

For a fixed sampled mask list let T_i be its allowable sections at i digits. Give a proposed lift U the cost

$$
c(U,T_i)=h(U)+F\Delta(U,T_i).
$$

Choose approximate minimizers U_i and replace them by the cumulative prefix joins V_i. Joint submodularity subtracts the cost of the intersection with the previous lift, tested against the previous target. As a result the regret after i steps is at most i times the one-step regret. In a shifted sum the same subtraction works for its overlap. With exact suffix inclusion the target overlap at each new shift is precisely the shortened target. With suffix loss ε the objective comparison costs an additional Fε per shift. This is why an error guarantee after strictifying at the coarse scale is insufficient for this step.

The V_i are nested in the prefix direction. They need not be nested after moving the shorter one to the right edge. If at width m one takes every possible shift through m−i, the last shifts for a short generator could therefore fall outside the corresponding long-generator sum. The repair is to keep shifts through m−b for every score, where b is the number of digits in the active mask width. For example, with a line generator in the first digit and a two-digit generator supported only on its first digit, the full shift sums need not be nested. The common range of shifts removes the offending edge. The supplying width leaves at least the number of shifts needed for stabilization. At a critical width this operation costs at most the active mask width in absolute rank. Remote seeds use instead the common number of shifts equal to the test length rounded up. Their actual section widths vary with score. The twists returning them to zero offset need a fresh near-invariance estimate before joining them.

This construction gives literal prefix compatibility. For a split into mesh blocks, shifted lifts from all the separate blocks lie in the unsplit lift. Thus an approximate isomorphism for the mesh radix follows directly from the summed length errors. A change of radix or an arbitrary scalar still needs intertwining with evaluation.

An approximate minimizer need not be computably recognizable. With a Σ₁ predicate for candidate records and a lower bound on costs, minimize the sum of the integer parts of the costs in units of the allowed error. A record list exists by Σ₁ induction. A better single record would improve the sum. This proves a single list with all the required inequalities without a uniform computable bound on record indices. It is inapplicable to an order in an external quotient with no Σ₁ cost certificates. For that reason the article states a conditional transfer. A separate linear repair bound gives one way to handle small errors on a common table of rank and degree entries. Its factorial dependence on the number of entries has to be paid if used.

## Comparing the two profiles

The height proof at 26372–26496 places two families in the same modified lattice. The first family uses the masks alone. The second uses also vanishing on the test region, and starts at a time displaced by the test length. The loss in the second lower slope bound is exactly offset by removing the extra zero masks. If one compared two separate lattices with two separate degree estimates there would be no bound on the join of the profiles.

I recorded the arithmetic of the two-prime twist explicitly. To express a signed shift after clearing a common denominator, take successive weights p^e q^f whose p-exponent steps by j and whose total size lies in [p^E,q p^E). Each step removes the next digits by a congruence modulo a power of p. This gives a bound of 1+N q p^j on the last coefficient for N steps. The normalized log of this factor must be covered by the width tolerance.

The lower bound from the first digit is on the length of an auxiliary image, and has to hold also after successively vanishing and stripping digits of a sum of two generated spaces. The signed shifts are essential because peeling l digits replaces an original exponent j by j−l. If the bar of depth h detects the projected digit within an additive loss H and shortening the rectangle before factoring loses hθ, the error per peeled digit is H/h+θ. It is multiplied by the number of possible peelings in the final rank estimate.

Once the two profiles and their join have the stated scalar bounds, they each almost exhaust the integral budget of the join. Since the join dominates the profiles up to e, the integral of their absolute difference is at most twice the budget error D. Pointwise comparison fails at jumps. For instance, moving a unit jump a single digit changes its integral by δ but can change its value by one. At a regular digit average on both sides over R digits to get the bound ω+2D/(Rδ)+e. Only the original profile must be regular. This is what permits the same selected times even for tests specified later. Removing irregular times by counting occurrences of jumps gives an explicit positive available width per gap. One must check this width after imposing the score mesh.

## Selection over all slots

Averaging the degree of the mask-modified lattice at a fixed competitor gives a mixed upper-tail pairing. Substituting the random return from the same sample under this expectation is unjustified. Even for one fair random bit, the centered function (b−1/2)z has expected value zero at every fixed z and positive expectation at z=b.

The support inequalities on the sampled return and a second sampled return give a comparison in mean square. They imply

$$
d_2(Y_\omega,Y_{\omega'})\le 2 C_0 h+ D_*
$$

when h is the fraction of changed groups and the squared additive error D_*² covers four times the score bound times the support error. To bound the expectation of the centered degree evaluated at its own return, resample exactly one group in that return while keeping the original group in the degree. Swapping the two copies gives a bound with a single Lipschitz factor per group. To concentrate the two statistics, replace each by its infimum against a Hamming penalty. Applying bounded differences directly would incorrectly charge the same additive defect once per coordinate.

The proof uses the exact even-moment recursion for the martingale of conditional expectations. It gives failure probability at most 2^(−a) as soon as Nt²≥4aK². Hence only the logarithm of the number of slots enters the tolerance. The selected sample minimizes the nonnegative section cost among samples good on every remote slot. The mean-square deviation from the chosen return then lets one average the supporting inequality for any fixed comparator. No covering number for the comparator domain occurs. The cost in the supporting inequalities themselves must use bounds valid for every sample, before the final minimization of J.

One sample per input suffices. All the returns for that input use the same generators. If two inputs are compared, align them through the joint projected systems, counting every occurrence of a predicate. Comparing two laws separately cannot give the law of a score difference.

## Variational transfer and the repeat symmetry

The minimum of displacement plus squared distance involves every flag on the carrier. Global agreement of projected lengths does not by itself transfer an arbitrary optimizer. The polynomial sampling proof instead replaces a binary optimum by a number computed from projected systems. I use the expectation of their scores. For a degree bound with random initial offset 1 to m and m² successive evaluation tests, a Bernoulli increment translates the offset interval by one. This costs at most 2/m in the expected step comparison. The initial dimension costs another 2/m after normalization. The arithmetic requirement is invertibility of each previous-point difference on all relevant subobjects, checked separately on a pool and a slot.

A maximizing sample at least as good as its mean produces one useful cut in the doubled carrier. Taking the join under eight signed permutations recovers a doubled single cut with at most seven copies of the error. Independent cuts for different thresholds are not immediately a flag. Replacing adjacent unordered pairs by intersection and sum increases the sum of their scores when the higher threshold receives the intersection. An insertion sort maintains nestedness on a modular lattice even though arbitrary sorting identities for distributive lattices are unsafe. With equal score gaps the accumulated error in the flag objective is independent of the number of gaps. Thus no pathwise comparison of maximizing choices on the two carriers is needed.

An additional issue is the invariant sector of all common signed repeat permutations. Averages over the entire group can exceed a permitted family size. The short-list construction in the proof uses binary signs, bit flips on a maximal dyadic prefix of the repeats, and one swap covering the remaining suffix. For a sign S let e=(1−S)/2. Replacing a cut V by

$$
(V\cap\ker e)\oplus eV
$$

has exactly the original rank, respects inclusion and contracts the one-norm distance. The more obvious sum eV+(1−e)V can increase rank and allows losses to grow in every later split. With the rank-preserving operation the defects of later commuting signs remain bounded. On a split carrier, copying one half to the other for a bit costs half its displacement. Choose the direction minimizing the sum of the other bit displacements. That sum decreases by at least the current bit defect. One final suffix copy gives an actually invariant representative. The bound is quadratic in the logarithm of the number of repeats and uses no normalization by one repeat's length.

The successor-mean inequality for the pool lift cost requires an approximate minimizer on the whole pool. Its construction uses the modified coefficient 1+t in the lift problem, followed by a segment of parameter t/(1+t). The short-list estimate puts it in the invariant sector, with a charged cost of moving the point. To vary the graph probe one uses an offset, the added probe, and the opposite offset. Those additions require their own low-cost lifts on this very pool. The cost error is divided by the probe step, and the sector error by the small minimization coefficient. All tolerances must be set in reverse order.

## The sign of a finite degree

The source works in a quotient in which a small negative part has already vanished. On a finite table a cut height f can be as low as −e. Replacing it by max(f,0) is unsafe. Take a modular function on three coordinates with weights −1,1,1. At the subsets {1,2} and {1,3} both costs are zero, while the union has cost one and the intersection has cost −1. Truncation destroys submodularity.

Normalize length to one. Subtract |V|f(1) and add 2e on every proper nonzero subobject. The indicator of such objects is submodular simply because incomparable inputs are both proper and nonzero. If the full cost has absolute value at most e, the correction makes the integral nonnegative, homogeneous and shift invariant at a price at most 5Ae on the score interval [−A,A]. One must recognize the literal endpoints, since a proper subobject may have zero measured length.

For convexity the two flags can be handled without an ambient choice of common basis. Sort their product cells by interpolated score and record the actual increments of the cut cost along that path. If I is upward closed, the sum over I of these increments bounds its own cost from below in the sense that the cost is at least that sum. Every retained cell meets earlier cells in the same two border pieces even after omitting cells outside I. Modularity of the lattice identifies this overlap literally. Submodularity of the cost then compares the increments one at a time. Integrating this comparison at the two endpoint flags gives segment convexity.

## Two polynomial replacements

The first concerns the auxiliary marker in the variational lower bound. Using the chord formula directly on the kth power typically produces separate numerator and denominator bounds with the wrong leading coefficient. Instead make a denominator with zeros of order j at −S and a remaining zero at [j]S, by the recursion

$$
D_1=X-X(S),\qquad
D_{j+1}=D_j\,\ell(-S,[j+1]S)/(X-X([j]S)).
$$

The two components in the basis 1,Y are divisible by the monic denominator at each step, by evaluating at both ordinates. At j=1 the line is tangent at −S, which pays for the division by a parameter there. Weighted degree at step j is at most j+1. In the final numerator the reduced chord polynomial has weight four, not six, because the cubic terms cancel. Exact division by (X−X(S))^(2k) follows at S and −S. This yields a single polynomial formula on the full spectrum. I used the sufficient exclusion of jB in the grid up to 8k+8 to keep all divisions and point distinctness valid. That bound is larger than the 4k+1 needed for just the final extra zero.

The second replacement concerns the narrower packed evaluation. The affine short cubic has reduced monomial weights 0,2,3,4,… . When evaluations at n distinct points are processed in increasing weight order, the indices that increase rank are closed under subtracting two or three whenever the target weight exists. Thus they lie at weights ≤n+1. Appending a grid point to n pole candidates shows that vanishing on the candidates need not force vanishing at that grid point even over the residue field. Avoid all grid hyperplanes simultaneously, lift by a unit minor, and multiply by the ratio. A norm-polynomial argument gives injectivity of the evaluation at more than n+2 points, ensuring integral numerator coefficients. This needs either actual simple pole identities or the stated divisibility certificates. It does not prove the geometric identification of the packed theta ratio.

For leakage of a quotient I count the simultaneous span of the numerator and denominator images just once. With powers, split the exponent into residue modulo k and a power of the main test. The trimming loss from multiples of the remainder monomials is controlled by summing the assembled coefficient leakages. Replacing this sum by a single unscaled maximum would lose a parameter-dependent factor.

## Order of stage and pulse parameters

Choosing a stage separately at each remote frequency would destroy the common anchor family. The stage lemma uses a fixed pool potential before any return is selected. At a synchronized prefix advance h default edges. Each requested child can be reached from that start with a controlled increase in square root cost and can return to synchronization on one more edge. If any synchronized endpoint drops the potential by ε, repeat there. The process stops after at most floor(H₀/ε)+1 blocks. At the stopping prefix every child has nearly the same potential. This proof requires only the finite menu and its authenticated successor data. It avoids a single optimum over an externally defined set of paths.

In applying the variational criterion first choose the power k needed in the auxiliary-direction estimate. Then choose the extra-coordinate perturbation ξ. This determines the pulse matrix making the direction orthogonal to the active coordinates. Its upper norm can grow like ξ^(−2). To compare along the fixed quadratic value use two extrapolated endpoint forms and a middle pair with a large common complementary scale. Thus the motion and stage tests have to cover a larger box than the original parameter list. The near optimizer error at the pulse is multiplied by 1 plus the lift cost. This factor and all losses amplified by 1/η or by the number of rank directions must be budgeted before choosing the actual precision and depth.

The article stops at finite implications. In particular, scalar-table repair alone cannot establish a restriction family, the interval prime estimate, the single-twist degree bounds or a register shape estimate. An external saturated family gives no direct algorithm for their certificates.
