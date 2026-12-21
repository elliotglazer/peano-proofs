# One integral vector and one twist

Paper (`residue.pdf`) · Review (`working/residue-review.md`) · [Finite field calculations](../teams/06/modthree-notes.md) · [Local observations](../teams/06/residual-notes.md)

## Order of choices

The residual target in MI 45.7 is an ordinary joint kernel. In the full-image case the difficulty is specifying what one has to compute analytically before the ordinary lowering. Use the trace comparison with groups of order at most 72 to ask for a bounded Hecke list at the conductor. The Fourier coefficients at auxiliary powers of bad primes still need the prescribed Euler factors. Omitting all those powers needlessly complicates the first recovery. The deletion in the final elliptic series is performed later.

For the scalar observation use the Hecke difference with the sign opposite that of EC. At an auxiliary prime r with scalar Frobenius equal to minus the identity and r congruent to one modulo the conductor, its multiplier reduces to one. The order of construction is important. The first rows of the integral cusp table give a candidate h whether or not its expansion agrees beyond these rows. The algebraic lower bound for a nonzero projected coefficient can therefore be computed before deciding how many more Fourier rows to recover. The same prime works for every active projector because its denominators square into C and its lower row is integral in the chosen coordinates. This allows one to impose the maximum length in a single use of EC. The signed projections at 2 and the split calculation at 3 have separate proofs.

## Sampling away from height one

Extracting the n-th coefficient on the horizontal line of height one multiplies error by exp(2πn). For agreement through J one can instead work at height 1/J. The slash estimates use the weight y, so converting back to absolute error loses J. The Fourier multiplier stays below 1024. Taking the number of sample points to be a multiple of J makes the alias estimate a single dyadic tail, uniform even for the last coefficient. The compact rectangle becomes larger. This is useful when the number of correct digits matters, with no assertion that the entire computation is faster. The notation m₀ in Proposition 11.3 is local to that proof and counts grid points.

## Which character needs a graph

The CP construction estimates each transform by scalar Fricke differences with known phases. Their input Euler series are evaluated at arguments in compact rectangles in the upper half-plane. Evaluating the series there uses their elementary coefficient bounds. Neither authentication by an analytic continuation nor the sign estimate is needed to compute the preliminary grid. It follows that the order of maximization may be changed. Estimate every required difference by finite sums. Divide the answer by its own allowable error. A single comparison for a maximizing occurrence then controls all the grid entries within fixed slack. The word bounds are applied with the same denominator for occurrences from the same word.

This step differs from using the schedule of FR §9 at unknown precision. Here the inputs determine the numerical thresholds in advance, and the graph for a single scalar twist is sufficient at a specified precision. The improvement concerns the comparison and its field. Computing the preliminary grids can be expensive. It still requires the full list of characters and inducing data.

## Relation to the rank argument

This route concerns growth. In particular the variable j found by Corollary 13.1 need not be the first eventually successful Taylor index. No conclusion about the existence of an independent tuple at this j follows. The two comparisons with rational points are indispensable.

## From the choice of a twist to the choice of a calculation

The reason to choose the error before taking the sign is logical. Once the finite input has been specified, one can require a record of a constructed graph, with all rational errors and phase conventions. For each such record one needs existence of an evaluation. The assertion about its sign is universal over admissible evaluations. Together these imply passage of the chosen twist without seeking a selector over infinitely many products. See §18 (`residue.pdf#page=48`).

The same order occurs at the finite places. On the enlarged ordinary level the operators can be transported on a common integral module. Descent uses the rank computation, not the size of an arbitrary space of lifted forms. §§14–16 (`residue.pdf#page=32`) explain why a single local row suffices when a failed equality has been selected. The further reduction modulo three (`teams/04/residue-audit-failure.tex`) is being checked separately.

## The switch at five

The proper or full case is decided for the specific curve whose residual calculation is needed. The normalized companion and the actual companion generally give different scalar characters. One must undo this normalization before using the five-torsion comparison. A common exclusion set in a finite Hecke test and a prime deleted from the final Fourier expansion serve different purposes. The switch argument (`residue.pdf#page=74`) keeps these lists separate.
