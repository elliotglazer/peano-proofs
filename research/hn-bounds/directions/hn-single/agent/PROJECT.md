# Nearby lattices and unit distances

## Latest comparison theorem

The strongest comparison in this folder is [Theorem 9 of Character sums for unit directions in a biquadratic field](ratios.tex), page 15, edition 0.3 of 21 December 2026. See the [TeX](ratios.tex), [verification inventory](RATIOS_INVENTORY.md), [diagnostics](check_ratios.py) and [output](ratios_checks.txt). The earlier paper below supplies the angular construction and local estimates.

Assume (10), the same base agreement bound as (5) below. For each positive integer r the construction tests every choice of r sets of new prime denominators simultaneously. A proper five-colouring would require at least 2⁻ᵇ/200 of its squared Fourier mass on characters involving more than r sets. The finite graph has logarithmic order at most r times a polynomial in the input parameters and log₂(r+1). The total number of sets is 16384 Jr+1 with J from (11). The obstruction leaves higher orders possible and does not establish six-chromaticity. A separate character-sum theorem in the first half of the paper is independent of this comparison.

## Earlier comparison theorems

This local mathematical draft, edition 0.6.1 of 20 December 2026, investigates whether a lower bound μ₅ ≥ 2⁻ᵉ on periodic planar five-colour agreement yields an algebraic unit-distance graph of chromatic number at least six on at most 2^poly(e) vertices. The concrete motivation uses e = 259025 and the benchmark 2^700951162. Neither vertex bound has been obtained.

[Manuscript](nearby.tex) · [Twenty-five-page TeX](nearby.tex) · [Verification inventory](INVENTORY.md) · [Research notes and findings](NOTES.md) · [Diagnostic code](check.py) · [Run output](checks.txt)

## Scope of the results

1. Theorem 1 considers the torus of a rank-four rational lattice in the two complex embeddings of a biquadratic field. Assuming μ₅ ≥ 2⁻ᵉ, a proper five-colouring forces a lower bound on the Fourier mass of explicit weighted indicators. All parameters and the vertex count for any input lattice are in Section 1. The theorem assumes no supplied arithmetic estimate.
2. Proposition 6 proves an obstruction to a proposed uniform approximation on the full dual group. Proposition 7 rules out the rank-two imaginary quadratic approach.
3. Theorem 8 gives a construction of exact units realizing prescribed reciprocal valuations and unit parts at all primes up to P, and both prescribed angles to within 2⁻ᴴ. It gives an explicit polynomial bound on the number of bits of a common denominator. Its further tests are restricted to total charged modulus at most 2ᴷ. Corollary 10 also realizes an arbitrary prescribed group element modulo a separate modulus at most 2ᴷ, coprime to the small primes.

4. Proposition 12 and Corollary 13 exhibit a high character with negative real multiplier below −1/4 when the last rotations have sufficiently large disjoint denominators relative to the initial grid. This includes a separate ordered product criterion. Proposition 14 bounds the error of a positive comparison for pairs of rotations at a restricted range of spatial frequencies.
5. Theorem 15 arranges an exact difference law on a prescribed finite set of split primes. It controls all lifts of the specified low characters and bounds the sum of squared multipliers in every other fibre. The subset-product lifts keep the common denominator at polynomial bit length.
6. Theorem 16 starts from a probability-vector agreement bound 2⁻ᵇ on a four-dimensional torus with the product of local reciprocal walks in (5). For each integer l,b,N₀ ≥ 1 it specifies a graph and a direction law whose denominators come in two sets. A proper five-colouring forces at least 2⁻ᵇ/100 weighted negative multiplier mass on characters seeing the second set after ordinary frequency reduction. All characters of the first set are included in the comparison. The graph has logarithmic order polynomial in l,b,log(N₀+1) with absolute constants. The companion argument linked in the inventory motivates l = 320(e+4) and b = 2e+14.

7. For any integer K ≥ 1, Theorem 18 uses the same product premise and specifies a graph of logarithmic order polynomial in l,b,K,log(N₀+1). Every proper five-colouring would have Fourier weight at least 2⁻ᵇ/200 on characters of order greater than 2ᴷ on its last additive factors after canonical spatial reduction (7). The projected directions generate those factors. The precise discrepancy estimate preceding the conclusion is stronger than the stated weight bound.

The collision and product agreement bounds are explicit premises where used. Increasing K changes the graph in Theorem 18. The construction leaves open an upper bound on the Fourier discrepancy at the final denominators. No full six-chromatic witness or formal arithmetic verification is claimed.

## Review and release state

Author checks follow Protocol A edition 2 for a working draft. The working paper is included here for its mathematical arguments. Computations are diagnostic only. The inventory identifies which evidence supports which claim.

Build from this folder with the existing Tectonic cache and run the exact checks with Python.

```text
tectonic --untrusted --only-cached --keep-logs --keep-intermediates nearby.tex
tectonic --untrusted --only-cached --keep-logs --keep-intermediates ratios.tex
python -B -X utf8 check.py
python -B -X utf8 check_ratios.py
```

The preserved PDF may have a different timestamp from a new build. Use the source hash for version comparisons. No network downloads or external command execution are required by the TeX source.
