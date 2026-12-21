# Working notes on the PA upper comparison

The argument is in `teams/27/uc-joint.tex`. The review and reproducibility record are in `teams/27/uc-joint-review.md`. These notes explain the reductions I found useful and the shortcuts I discarded.

## What is actually needed at the end

Suppose an order witness and one too many independent points were given. The signed analytic test supplies one layout with a strict score gap on an entire specified half of the level range. This allows the following order.

1. Fix the exceptional set and a cap on the original mean price, then take the layout.
2. On the original observations fix the level and a finite net of directions. Retain both choices of sign at each station.
3. Form the coefficient comparison for the entire net. At each accuracy one invariant part and one initial cap control the four translates and all the repeated rows. Only then use the entry near the conjugate of the limiting unit.
4. Keep each of the eight evaluations on its own source and target. Their common features are the original chart, level, masses, sign convention, repeated rows and selected data. No isomorphism between the four translated tapes occurs.

In particular, the geometric price constant may depend on the curve and the requested rank. It cannot depend on an endpoint of the layout it is to pay for. In contrast all tolerances in the subsequent tests may depend on the layout, including a tiny interval and its actual moment. The analytic score includes no charge for the number of intermediate tests.

The first potential circle was the reference in XIV 209.7 to XI 150.16. The latter's geometric word conclusion assumes a least witnessed order at least one. XIV requests its list of numerical observations, with number arguments for fields and all the cleared tests. Its proof gives the numbered source before that word conclusion. XVI 244.2 explicitly takes this interpretation. This matters even when the input order is zero.

## A single upper test

Write the evaluation as a restriction through the square of b27uc:square. For the source and target images X and Y, set k₀ = w − μ and ρ = k₀ − |X| + |Y|. If u is the generic colength, the true kernel has rank k₀ − ρ + u. The sign of u is positive. The source lower evaluation's colength u₋ bounds u since its further target image is all of Y before imposing the lower evaluation. The saturated restriction is the same map on which the weighted local loss is measured.

For α = ν − tr(G)/J² let A be the maximum of

    d(Z) + α |Z| − λ [Z : T]

on the upper containing space, with T its full evaluation kernel. Test this functional at the actual mixed kernel X ∩ T. The determinant bound on the map into its saturated image and the target put give

    d(X) + Λ − d(Y) + α k₀ ≤ A + P_Y(p) + α ρ + (p + D − α)₊ u₋.

The correction α ρ is signed. If replacing T by T′, only λ [T : T′] must be added. Reversing that directed error fails for a strict inclusion T′ ⊊ T with a positive-degree direction in the difference. This deliberately uses an upper test, since the actual kernel of a non-strict evaluation need not itself recover in degree.

The admissible λ follows from X 136.17 on the whole profile. Let L be the image of top sections already vanishing there, modulo the lower sections. A class in T evaluates to the induced lower endpoint. Its obstruction to vanishing after subtracting a lower section lies in a quotient of rank

    N(B, v − μ) − N(B, v),

where B is the adjusted lower endpoint, v the actual section width and N the reverse call. Hence the old near-kernel price at L pays for the true T by an error bounded by λ N(B, v − μ). The old constant can be chosen before this last accuracy. Requiring only the individual puts fails even for a one-slope lower object. With effective width one and two masses 3/4 each, both individual deficits vanish while the total deficit is 1/2.

The upper split line is invertible. Its shift affects each rank once. For a sum of copies use the successive coordinate filtration of Z. A member of Z ∩ T projects into the appropriate kernel on every grade. This is the correct direction for the sum of the penalties. Neither the slope bound nor the final term tr(G)/J² acquires a multiplicity.

## Four kinds of height

* The abscissa height in the modularity calculation has a convergence modulus depending on the initial point. For gridded comparisons I first take the actual point list, including sums for polarization. The ordinary fiber convention gives half its limiting logarithmic height.
* Literal rational points Qᵢ have heights Hᵢ and a common normalization denominator d₀. The diagonal hᵢ is Hᵢ/d₀². There is no equal-height hypothesis. If a strict order is useful, rationally approximate a congruence aiming at 1 + i e/(2s) to accuracy e/(8s). This fits the original tolerance e. Never perturb two occurrences of the same Qᵢ separately.
* The physical packet uses [k]Qᵢ with the same power of two for the entire menu. Its frequency-one height contribution at offset A₀ and amplitude Uᵢᵢ is (A₀ + Uᵢᵢ/d₀²)Hᵢ. Remove A₀ Hᵢ on that factor. The uncentered jet in the pole line at the origin retains its ordinary height. The centered jet has the pole at the packet label itself. Translation to the origin applies to the second one. Division by k and d₀ is implemented by clearing the levels, without division of any rational point in the Mordell–Weil group.
* Station thickness is independent of all the above. Two old relative ages on parent heights H and H′ must be converted to physical ages before comparison. For nested heights use VII 88.10. On rows of different heights use one thick source with buffer D/η at the lower frequency rate η. The arithmetic order in the polygon is increasing frequency. The imposed heights need not be monotone.

At a contact the two labels have equal reduction. A proof using a decomposition that included both of them would have no local unit test. Use a complementary dyadic label separately for each packet. The complement can be chosen after the contact places. The old excluded places must already have been fixed before choosing k. No removal of a prime from the original analytic sum is allowed on account of an auxiliary matching window.

## The two signs have different jobs

The station signs swap the two age functions without changing the old mean price. A single sign χ is used throughout the evaluation and its containing squares. Averaging χ independently on the two ends of a prime-power pair would kill the elliptic autocorrelation. The other sign ε reads the polarization by the two signed kernel tests. Hold the actual profile fixed for these tests even when it depends on χ. The real test has one horizontal kernel rank. The paired imaginary test has rank 28, and its two summands stay together. On each actual positive profile an upper inequality for both ε gives the equality needed there. Then subtract nested endpoints.

For the full preimage let u be 1 or 28, B the product bottom and V the horizontal source. The moving degree comparison function is

    f + (|V| d(B) − u c) R + |B| d(V).

The receiving integral has the additional term (u + |B| |V|) d(D,w+c). The lower cylinder must subtract |B| |V| d(D,w+c) + |V| d(B) M_D + |B| m_D d(V). The remaining shift u c M_D cancels exactly. A calculation that discards the bottom as a low-rank error can be wrong by an unbounded amount. A horizontal line contributes with m_D whereas the induced coefficient is measured with M_D.

A second sign error to avoid concerns a three-term generic pencil. Its incoming and outgoing degree losses are nonnegative, but the degree defect is their difference. First bound the outgoing loss on the actual strict physical row by the doubled middle comparison loss. Then use the affine progression to control the other loss, prior to any use of induced degrees.

## How little focus is needed

The final result b27uc:inside is useful when reading only the needed implication from UC. Take the lower one eighth of the first occupied station. This full box B is present in every imposed profile since every lower height is at least one quarter of the parent. It is an additional test on a nested quotient. It contributes nothing extra to the imposed mass. For C² equal to the supremal frequency on this station, its mass m and moment M satisfy C²m/2 < M ≤ C²m.

Take a chain of grades on B and a single common angle and frequency sample on each grade. For v_q the four frame coordinates, the mean-square cell error is at most ε² M if the sample accuracy is ε C/2 and the discarded mass at most ε²m/16. The squared error of replacing P₀Xᵢ by P(v_q)Yᵢ is hᵢ times this error. The second replacement, of P(v_q)Xⱼ, has norm error bounded by C times the first one with j. Polarization and the exact sampled four-frame identity kill the main term on each grade, since the purely horizontal array is common. The averaged imaginary tape reading is consequently at most

    (1 + 3√2) ε √(hᵢ hⱼ)

in absolute value. This uses ordered focus on B itself. No focus statement on a tiny grade and no absolute positive lower bound for m is needed. Only the absolute precision of the intermediate tests depends on the size of B.

In the alternating determinant the external last column is fixed across q. Therefore the averaged last row suffices. For V the average vertical derivative one only needs positivity and its prescribed diagonal. With e = 1/(128s²), tr(V) differs from r by at most 1/512 and Σ Vᵢⱼ Gᵢⱼ < r + 1/64. SG 1.2 contradicts the resulting estimate even with the two menu and upper-width losses and 7/8 further error. Thus the more informative identity V = G and the full-band contraction of UC §6 are avoidable in this application.

## Arithmetic scope

The old sources include generators approximating both degree and rank. A rank-dense set on its own cannot be used to recover values of an upper semicontinuous degree. The selected-system construction in XIII 195.7 retains whole tilted calls by instruction lists on the old numerical sources. Operations use earlier rank outputs and a fixed near-optimizer evaluator. The filter is used to read a table of large sections at fixed depth. The moving-label comparison then has both sides uniformly on the band by the numerical envelope. Fix the coefficient index and the resulting penalty, then the first mesh, then clip on those actual grades and only then take the second mesh.

The PA proof can stop with the common ordered graphs. The numerical-replacement arguments need more care about acyclic incidence and the cost of image preimages. They are useful for identifying what the inner tests mean. They do not supply a bound in weak arithmetic for the first successful coefficient index. All statements of sufficiency are relative to the named proofs in the research manuscripts.
