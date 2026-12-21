# Working notes on the analytic input to W

2026-12-20. These notes accompany teams/10/weak-w.tex. I used the original deleted Euler coefficients throughout.

## What the determinant actually supplies

The tempting direct substitution was growth at radius eight. That controls the local Taylor tests but supplies no rank-one inequality on primes over many dyadic scales. The slash tests are an independent use of the vector in the cusp space. I checked the implication from the vanishing determinant to the whole cusp vector in sigma.tex, including the operator at five omitted from the determinant. For a variable family the maximum Fourier cutoff is enough. Two reconstructions agree on the determining prefix, so these are samples of the same series. The good coefficient at five matters for both the second moment and the central coefficient.

The squarefree product trick works with any factor 1+1/k. In the lower bound one obtains M to the power 1+1/k and loses (n₀+1) to that same power. After division by M, taking M=(2³²C)^k(n₀+1)^(k+1) gives exactly 2³²C against the upper factor 2¹⁰C. The first successful window is a numerical choice by the explicit separation of exp(n) from integers.

I wanted a normalized pulse for a distribution of rotations irrespective of any short-interval prime theorem. Moving one triangular hat over all integer starts causes its two neighboring weights at a prime to add to one. Multiplying each pulse by 1/(n+1) changes the prime mass to approximately 1/p. The finite Euler product at exponent one gives the required lower bound on the accumulated mass. A product at exponent 1+1/n₀ bounds the preliminary portion with the correct leading constant. Thus if every pulse of mass at least 1/16 had real second moment above 1/3, the squarefree contradiction already follows with k=6. The version with the smaller lower mass 1/32 and larger moment 3/8 permits exact rational selection. An arbitrary later deletion preserves the unnormalized upper bound. The normalized pulse requires its exclusions to be fixed first.

## A generator without a prime packet

The needed rotation need not be close to the identity. If its trace is a nonzero integer divided by 2√p, the trace recurrence mod p rules out finite order, and the same identity gives a bound on the length of a power net. I looked for one nonzero trace outside a finite list by forcing a rational flex mod p. Adjunction of one abscissa of a flex, its ordinate, and a primitive cube root of unity gives dimension 16. Working in the rectangular algebra avoids constructing a Galois group. A separating linear combination can be found among 241 elements. A prime divisor of a polynomial value then gives all three residues after the denominators are excluded. In particular p is 1 mod 3 and a_p is 2 mod 3. The argument allows either trace sign. The normalized pulse excludes an action contained in a single circle under the stated right invariance test.

On the normalizer, the unoriented line of γiγ⁻¹ gives an invariant choice of representative off a small set. The 3-by-3 orthogonal projector onto that line has diagonal entries summing to 1. A threshold between 1/5 and 1/4 always selects a usable coordinate, with a fixed bound on both normalizations. Forcing small boundary measure directly with nested intervals and numerical positive margins is important. Looking for a limiting subsequence of increasingly precise arbitrary choices could require a stronger comprehension principle. The resulting coordinates can be smoothed on each orbit by the same three weights. Actual geometric projections at those coordinates still need a cost argument.

## Balanced probes and the finite Laplace argument

Write V_L for the good elliptic log weights convolved with a hat of radius L in [1,9/8]. A balanced pair with coefficients 1 and −1 bounds V_L from below. The balanced triple 1,1,−2 with its negative coefficient between the other two gives

    V_L(x) ≤ 4V_L(x/2) + C.

Moving the negative coefficient outside gives

    V_L(x) ≤ 2V_L(y) + 2V_L(y−x) + C.

After adding a constant, the first inequality bounds the nonnegative function by a quadratic. This is strong enough to propagate a truncated Laplace identity from the Euler germ at 3 down to one small positive real argument. The second inequality then bounds every value by four times an average over a window comparable to the reciprocal of that argument. The term −r/σ from the logarithmic derivative improves the required upper bound. There is no count of zeros at large imaginary parts in this calculation. The exact hat identity is

    2 V_t(x) = V_(a+t)(x) + V_(a−t)(x) − V_a(x+t) − V_a(x−t),

with a=17/16. It supplies the whole mesh 0≤t≤1/16, including arbitrarily narrow triangles. This replaces a one-sided high-order growth argument with three ordinary balanced placements on the same chart.

I first considered using a bound on V_L at every real x and then conserving the implication. That would hide the cutoff needed before a response. Instead the target diameter X gives Y₀ by the finite central calculation. Set X₁=Y₀+3. The second, longer cutoff Y controls the finite transform at σ≤1/(16(1+X₁)). Use one projected polynomial satisfying both coefficient thresholds. Decreasing its lower-test tolerance does not increase the original mesh diameter. Thus the lower-test descent can take the entire augmented request at a node before selecting a smaller index. The contradiction from a too-small coefficient occurs in the same numerical descent as the finite central theorem. The least index can instead be chosen first using witnessed decreasing lists, which does not provide a bounded procedure to compute it.

## Why a finite penalty is enough

At the old kernel K compare a prospective cut X by f(X)+vΔ(X,K). Switch the old dual input of the row to X perpendicular. Its source error is exactly the rank distance of the old competitor. Each retained local duration costs at most twice the duration times that distance, once on the source and once on the saturated quotient. A cost loss B times the distance accounts for the generic kernel. A finite terminal penalty therefore requires a finite old penalty at least B+2ΣD_p plus the larger of the two terminal penalties. This argument does not require that X lie in K.

The sign of the pressure inequality is important. A larger penalty lowers a maximized pressure, raising the centered infimum. For matching rotated costs one asks for an upper bound on the pressure on the left by a prescribed pressure on the right. The second penalties are chosen from right to left. An endpoint upper bound follows by taking all finite tests, and an endpoint lower bound takes a single large finite witness at each accuracy.

A simpler way to use the resulting near optimizer is to test it again at a lower penalty m. Its rank distance Δ is at most (L+D+2ε)/p by the high penalty p and nonnegative raw cost. Thus its cost is at least L−ε−m(L+D+2ε)/p. This explicit single choice works even when a fixed nonzero wave gives a nonvanishing error allowance D.

## The skew defect on an aligned row

An average over signed units is an arithmetic identity but need not preserve the physical pressure. The conditional moment law of the aligned row gives directly the trace term plus a skew matrix J at every lag. It is the imaginary part of the mean right multiplier. A change of sign of all angular coefficients leaves the quadratic skew expression unchanged. Reflecting the log intervals while leaving the coefficients intact does negate it. This protocol compares two applications of nonnegative cost and requires no equality of their prices.

The first absolute bound contains an unwanted r|q|². I remove it by adjoining a long interval with coefficient −q and center just beyond the original support, overlapping the entire list. In the skew cross term, center that interval separately at each original interval. The centered contribution is zero by reflection. Only the two short edges introduced by the recentering remain. Their normalized two-band costs may still contain r, but their actual coefficients are smaller by the ratio of edge length to long length. This gives an upper bound of constant times δ² even for unbalanced profiles. Applying this to two signs of a scaled second list gives a mixed bound by polarization. Merely subtracting the two separate estimates would have retained an old-list error in the lower wave inequality.

This construction uses a common skew matrix for a given prime and lag across the tests. Distinct unconstrained tables per placement would invalidate both reflection and polarization. If only scalar trace readings are known, the separate route through 32 rotations uses the less restrictive reading condition but needs the pressure comparisons.

## A scalar interval on the left

A free-width auxiliary test can use w so close to its mass that nonnegative raw cost already implies the desired terminal lower bound. For a prescribed w the right opposite interval alone has a very large comass. Centered nonnegativity at its terminal width could have been a substantial extra assumption.

Place a very short scalar profile far to the left. Its mass fills all but an arbitrarily small part of the prescribed slack. Its normalized amplitude and comass tend to zero with the left displacement. The remaining gap must be chosen after bounding the comass of the right interval, with an absolute product error. The row now has an old packet after the scalar filler. At p above the old diameter cutoff there is at most one old packet. Projection of the pair relation onto the earlier new summand accounts for the one possible old contribution. One then adds the later summands in their original order. Dropping the filler-to-old savings would leave an uncontrolled term close to tν(P). The full aligned row includes them directly.

## Two ways to use mean prices

The additive threshold changes only the scalar part of a profile. Add s times the sum of the outward mesh enlargements, with one s for the whole list. This preserves every angular coefficient, costs at most a fixed multiple in the scalar rectangle estimates, and works for all auxiliary probes, including the skew estimates. The original old profile never needs to be priced as a new slot in the lower-bound proof. The scalar filler can be an ordinary constant-height rectangle, avoiding exact level selection there.

For the exact prescribed upper profile a good level for a variable scalar offset is not enough. The second sort makes the threshold a common multiplier s applied to the entire profile. Within each full cell group adjacent atoms by total variation of all active coefficients, charging every stopped group to the events at its boundaries. This bounds the sum of squared group heights even when many small intervals end in one cell. Work in full enclosing boxes and trim only at the end.

At normalized age α use z=g−dα with d=1/16 and g the normalized physical profile numerator. After the grouping z is in [1/4,2]. The first sort prices the upper levels of z in mean. The function −α/(z+dα) is increasing in z, decreasing in α and has positive mixed partial derivative. Its representation by unions of a z upper level and an age prefix has bounded nonnegative weights. The second sort prices levels of this function in mean. The threshold −s/4 is exactly the subgraph of sP. For the upper estimate on P itself the remaining input is a directed scalar dilation inequality.

Use fixed outer width 2w and slope 2a for all s in [1,2]. In the centered convention transposition preserves the scalar reference and a central translation multiplies it by its frequency factor. Two of each operation and monotonicity of the two slopes give the pointwise dilation inequality. With a common pressure table, continuity of the receiving call at the fixed outer width covers the scale interval by strict open tests. Weak König's lemma gives one finite penalty for all scales. This avoids choosing a good level whose required slope might exceed every preceding accuracy estimate. A proof only at separately chosen rational scales without a finite uniform comparison would leave this step open.

## Boundaries of the result

The coefficient, window and elementary prime constructions are uniform in the curve. The geometric implications are conditional on simultaneous numerical rows, widths and price data. When full short costs are available, the aligned proof uses neither scalar nor angular pressure symmetry. With only mean prices the original lower bound still works, while the exact upper bound uses the stated dilation test. The existence of a same-chart arithmetical family of all of these inputs, and the other horizontal arguments for W, are separate problems. The tests do not identify a physical rotation from its trace or imply that a chosen product of the two marginal probability laws is the physical joint law.
