# Working notes on effective carries and interval tests

These calculations concern the cyclotomic null profiles and interval comparison of the v1.26.0 papers. The proof in null.tex uses the arithmetic ERH theorem and its explicit weak analytic framework in v1.28.0. It only requires the cyclotomic instance of ERH.

## Where the cutoff matters

For a lifted interval at the label g the carry contains its indicator S. The successive minimum construction uses one and the same carry T on all its steps. A step of height a, with drop Δ from the previous height, contributes the input penalty a(Z−a) W(T). The discarded output has energy W(aT+ΔS). Thus after retaining Δ²W(S) the entire difference is a Z W(T)+2 a Δ Re⟨T,S⟩. No pairing between two different carry functions is required.

Consequently absolute estimates normalized by the field degree, uniform over any list with common bounds, suffice. There is no need to deduce general positivity of the Weil pairing for this task. A direct estimate by absolute values of prime contacts fails because the truncated mass B(T) grows and cancellations with its pole term are essential.

## Replacing the zero sum

A direct transfer of the older proof would select heights avoiding the zeros, form zero lists, prove sample bounds, then transfer a limit of nonnegative sums. The factors occurring here permit a shorter calculation. For one character and any compact step functions f,h put

    F(s) = H_f(s) conjugate(H_h(1−conjugate(s)))
    Q_T = integral on 3/4 up to T less integral on 1/4 up to T

with both lines oriented upwards, integrand F times the completed logarithmic derivative and normalization 1/(2πi). On the diagonal the mass term B R/e cancels the residue at one from moving 2 to 3/4. Reflection and polarization give exactly 2⟨f,h⟩/e in the limit. For a complex character, the conjugate in F reverses the parity of i t and the functional equation pairs the same t on opposite lines. The two finite-height integrals already define a Hermitian difference.

For the full carry each floor is unbounded, so first sum jumps separately on σ>1. Only after combining the floors does one have a bounded integrand on σ>0. In the χ Fourier coefficient, the shifted-floor progression is m≡−ch mod ℓ. This produces χ((−c)⁻¹) times the Dirichlet series including the factor 1−ℓ⁻ˢ for the principal character. In particular H_full is a multiple of the primitive L, with the multiple regular between the two lines. On that strip H_full times the completed logarithmic derivative can therefore be written directly using L and L′. The extension crosses every zero, also those of high multiplicity. This is why a bound on the two exterior lines suffices.

A coarse Abel integral bound O(|s|) for L would only show O(1) on horizontal segments after division by s. Instead split the series at the integer height T on the disks of radius 1/8 around the segments. This gives O(T^(7/8)) for both L and L′. The other Mellin transform need only be bounded. The horizontal error is then O(T^(−1/8) log T). Apply this identity before expanding out the truncated arguments. Existence of limits of individual full-carry integrals is unnecessary.

## The finite Fourier estimate

For one block [Y,2Y) extract Y⁻ˢ. The rest is the ordinary frequency transform of a function bounded by one on [0,log 2]. Frequencies m+θ with θ in [0,1] are useful because Bessel's inequality is then a calculation for a finite set of integer frequencies after changing the coefficient function. Integrating the resulting inequality in θ bounds the transform on [−T,T] by the same constant for every integer T. To insert the weight 1+log(2+|t|), use the variation bound O(AY/|t|) above Y². A split at Y would leave an extra power of Y in the squared bound. The split at Y² costs only the harmless factor 1+log Y in the square. The sum over dyadic blocks is a finite triangle inequality followed by the uniform Mellin tail at the fixed T.

The self term uses the product X^(−3/4) X^(−1/4). The mixed term uses at worst X^(−1/4). The simple common bound C₀ 2⁻ⁿ at X=2^(8n) is intended for arithmetic substitution. The constants can be improved, but the present loss affects only the finite cutoff.

## Arithmetic quantifiers

The analytic proof is carried out with real names and collection in WKL₀+BΣ₂⁰. For the numerical conclusion it suffices to give a universal enclosure test with rational data. Use the group, conjugation and local contact data as a finite certificate. Require inertia to project trivially off ℓ, and require arithmetic Frobenius to act by p there. At ℓ only the different weights for elements with nontrivial image matter. The different sum is part of the definition of the finite form. This separates the numerical estimate from quantifying over number-field completions.

At a dyadic cutoff all jumps are rational for rational slopes. Both kernels reduce to endpoint logarithms, the prime sum has a numerical cutoff and Euler's constant has its harmonic-sum approximation. Comparing squared moduli against the squared rational bound plus rounding allowance gives one universal number assertion. This is the assertion conserved to IΣ₁. The interval implication using the graph hypothesis is a separate theorem within the second-order theory.

For the interval argument the free data can be chosen in the order

    downstairs list, tolerance
    auxiliary prime ℓ and its finite extension
    number J of drops
    common cutoff X
    sufficiently large arithmetic height scale N

The bound after dividing by sN² is 12 L₀ J d B₀² C₀ 2⁻ⁿ. It is independent of N. In particular a graph estimate with a residual loss depending on the entire fixed support partition works if the loss divided by N² can be made as small as requested at arbitrarily large N. The argument makes no uniform demand on the complexity of packet choices across these N.

## A smaller graph inequality

For each interval take one row e₀+Σ eᵢⱼ of order ZSᵢ and the J unit rows of orders aᵢⱼTᵢ. The zeroth column is the first column of the flag and the j columns in each group are in reverse order. At a slot where Sᵢ is present no other S row is present. The new row for column j is the row of partial subtractions e₀+Σ_{l≥j} eᵢₗ. Its available order is aᵢ,ⱼ₋₁. The last subtraction produces the zeroth row e₀ with order wᵢ. If a plateau occurs several partial subtractions are available on the same layer. Consecutive differences recover the unit rows without division, so the determinant in the unscaled rows has absolute value one on every layer. This works also at a final height zero.

For the graph metric multiply each original row by 2^m where m log 2 lies between B/e and B/e+2 log 2 for that row. Keep the partial subtractions unscaled as the adapted basis. The determinant shift contributes at most −BR/e. In the graph's dual norm each scaled row has effective coefficient at most four, so the distance loss of each coordinate from the earlier flag is bounded by half the logarithm of 1+16k(J+1). The number of exceptional rational primes needed just for the multipliers is one. This removes the need to approximate prescribed metrics, construct frames, or prove the general flag-combination theorem for use here.

One tempting stronger shortcut would permit each row to have its own number mᵢ of identical leaves with equal shares 1/mᵢ. With rows all equal to 1, disjoint supports and mᵢ=wᵢ, the single scalar output would immediately carry the desired weights. For such a row mᵢ times the sum of the leaf energies is exactly W(wᵢSᵢ), so the variance vanishes. The v1.26.0 calibration uses a common tree, common old marker data and common growth steps within groups of tensor words. It gives no such row-dependent operation as stated. Padding with zero leaves restores common size Z at the cost wᵢ(Z−wᵢ)W(Sᵢ), potentially much larger than wᵢ²W(Sᵢ) for a small height. The proof keeps the common tree and uses the verified carry estimates instead. The remaining scalar graph estimate is identified explicitly in null.tex.
