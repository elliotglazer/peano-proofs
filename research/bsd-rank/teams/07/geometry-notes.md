# Two-band geometry, working notes

These notes accompany geometry.tex. The target is the actual finite short-interval condition in proof.tex. Its strongest use has variable clipping radii and both signs. A weaker use in the central-order argument needs only a signed linear statistic.

## What changes at the width of the scalar mass

In I (9.42) put the old profile equal to zero and add the two disjoint bands at once. If the new profile has mass w and the generic evaluation is onto, the source kernel has rank zero. There is no cost of a remaining kernel to estimate. The positive residual width argument of I Chapter 10 is unnecessary at this step. Taking an arbitrary large width instead gives a term wM(Q) that can exceed the scalar counterterm by an exponential factor.

The actual common width in the finite construction is within 4η of μ₀, the mass of the scalar terms averaged over the direction, slightly on the low side. The reason for this choice is twofold.

* A uniform excess test can kill the kernel to within η without proving an identity for the phase distribution at every age.
* Generic target deficiency r costs at most r times the sum of the local durations, plus the degree cost of the residual quotient. The first cost is paid on average over directions. The second can be paid by changing widths on each whole enclosing box to its own mass. Each box then loses at most 2h²VH² ≤ 50h². The residual quotient can be a diagonal across the boxes. Filter it by the saturated image of the first box and then the quotient by that image. Each piece receives a generically onto map from a quotient of the corresponding whole box.

The generous scales W = 2^{2(ceil d+4)}, η = 2^{-24}W^{-6}, duration 32W give total duration at most 32W². They leave room for errors in approximate evaluation, the finite grid of directions and the nonlinear row estimates.

## Odd functions and phase alignment

Distant windows have normalized prime weights log p/p. For a clipped coordinate b only a bound on T b(g) − T b(g k₀) is needed. Here k₀ is a single supported rotation of one good prime. The trace zero case reaches −1 at the second power. For nonzero trace use the integral recurrence at p₀ ≥ 5. The values A_j are nonzero modulo p₀, giving |4p₀^j − A_j²| ≥ 1 and a lower bound on the step found by a finite square pigeonhole argument. Iteration up to half a turn is therefore bounded. Oddness removes the entire angular mean. This argument uses the geometric hypotheses of the one-generator window comparison. Getting the trace at p₀ alone gives no comparison for other primes.

At a local prime, a tempting calculation replaces the weight of each cell at thickness a by its total phase probability times a. This would use the independence of age and phase that one is trying to avoid. Instead write a sum of row defects before averaging. At a fixed evaluation, each row has a representative pair (v,v′) of unit quaternions with prescribed inner product. Rotating the random direction separately in each summand makes the two packet heights common across all cells. The canonical direction has the same law in each summand. This works after the estimate by the sum of defects. Doing it before taking the length of the image in the common tape need not preserve that length.

In the two-cell trapezoid, for n=(a+b)/η the common joint width after projection past kFη is (n−k)η. Only the lower-to-upper inclusion is needed. The exact summation in units of η² is

    Σ_{r=0}^{A+B−1} (min(A,r)+min(B,r)−(r+1)) = AB−A−B.

The linear rank schedule appears only after summing over all cells. If a projected prefix crosses into the desired packet only up to error, pay that directed distance at each of at most (8/η)² occurrences. Actual independence across cells can similarly be replaced by an upper bound on the sum of their lengths minus the length of their sum.

An additional economy applies even to arbitrary clipping. Powers j≥2 cost at most 76 on a short pair. Squares are handled by a dyadic central-binomial bound in one log window of length h, and the higher powers by the absolutely convergent n^{-3/2}log n sum. The scalar term costs nine times as much. Thus +760 suffices in the final test for the total loss. This removes the need for a realization of the higher-power horizontal graphs in this argument.

The amplitude dither should have mean 5/2 so that the two amplitudes have product mean 25/4. With second slope s and no clipping the mixed term coefficient after division by the scalar term is s/50. In particular s=−1/√2 gives −√2/100. Keeping the scalar contribution instead of bounding it leads directly to the single comparison used in teams/30/geometry.tex. This version still requires a scalar weighted prime theorem at the distant windows.

## Finite prices of cuts

The dyadic proof in I takes infima over all intermediate cuts. That argument does not automatically identify a bounded arithmetic search. On the finite grid there is an explicit substitution. Let s=2^{-j}, u=t−s/4. Use the rational source X_j(u) and set

    Y_j(u) = X_j(u) ∩ g_j^{-1} V_{j−1}(t)
    V_j(t) = V_{j−1}(t) + g_j X_j(u).

Then Y_j contains C_{u−2s}, so use Y_j for X_{j−2} at the same u. Process u from left to right and j from large to small. The old target V_{j−1} used a smaller u. Consequently these are actual finite choices. The two parities telescope separately. The pole term cancels on shifted grids except for the end fraction 2s. A bound C(j+1)² on the pole therefore gives average cost 28C at every resolution. Just bounding the pole by its maximum at the finest scale would grow with the requested accuracy.

The source needs genuinely nested prefixes. A sum of matched rectangular generators on a finite mesh approximates the target well in rank. A small rank mismatch cannot automatically be discarded in a degree comparison. In the cost proof I use the two exact inclusions at each scale, with room for an age mesh and horizontal rounding in the rectangle replacement estimate. The finite generator estimate near b07g:rel is used for rank alone.

Average a disjoint reference batch into Z and normalize. Pair moments control E|Z|², but this does not force Z near the unit sphere. Use one fresh trial with a positive two-marker form on every reference grade. Then the conditional mean of the fresh trial has norm ≤1+τ and its pairing with Z has mean ≥1−τ. This gives the missing lower bound on E|Z|. The same computation bounds a marginal near-null row for the short-interval graph comparison. No conditional law of the whole sequence of trials is needed.

At the two thresholds, combine opposite signs before subtracting the deterministic coefficient. This removes age from the angular coefficient exactly. The remaining coefficient of negative age is made nonnegative by a fixed M₀. Maxima and minima implement clipping. Use the same level mesh for signs, directions and both amplitudes. Sorting compares by sum and intersection in a modular rank lattice. Only the ideal outcomes need a distributive event law. The rational cone approximants need not commute. The level cost and rank distance are both bounded in average, and that is precisely how they enter the width argument.

## Three quotient maps and full duration

The projected triple packet map in I.9.14 has a feature stronger than a general map in I.9.8. It is onto on a tail of the diagonal domain, and the packet targets have fixed lengths there. On the linked test diagram one can therefore start at A₀ with the crude upper bound by the entire source length, and finish at A₁+1 using a surjection on the tail. This avoids identifying the image of the linked map at all previous widths. A short positive gap at the last width must remain when extending to the test variables.

For the bad cells write u₁=y−az, u₂=y−bz′, u₃=z−cz′. When |b−ac|≥d₀, set q=b(b−ac)^{-1}. The identity y=qu₁+(1−q)u₂+qau₃ works with noncommuting entries. Three changes of width along the corresponding real rows dominate the first step along y². Concavity of image length in y² bounds the total increase by n times that first increase. Separate affinity bounds the error in the leading term explicitly from the length polynomials. Summing over all bad cells before using the marginal forms removes any dependence on a minimum nonzero cell mass.

A filtered rank inequality in the wrong direction would invalidate the next step. The associated graded image can be strictly larger than the image of the graded map. Two remedies are recorded. For an approximate projection use the second application and the strict thickness inclusion on its image, losing the degree of failure of idempotence in length. For two almost complementary upper cuts B,C use Π(E)=B∩(E+C) on the lower cut E. This is a relation, requiring no splitting of the integral category. Its failure to preserve a sum in the required direction costs at most twice the missing upper mass, by trimming both inputs to B+C. Its failure to land in the displaced lower cut is bounded by adding the elementary leakage errors through the formula. The surviving intersection embeds on each grade in the intersection of the graded cuts, the direction needed for an upper bound.

The upper complementary cuts must have errors small compared to the number of lower gates. Choosing one approximation accuracy for both formulas can therefore be circular. Fix a coarse phase grid and its lower test first, controlling the boundary strip in both marginals. The number of lower gates is then fixed. Move the upper faces by a still smaller offset, and select new upper trials disjoint from the lower axes to attain the required finer accuracy. The effect of moving the face on the lower test is a single strip error. The remaining geometric input involves joint grades and their three quotient factorizations at short durations. A probability measure constructed only to have the correct separate marginals does not certify the intersection lengths or these maps.
