# A shared additive-colouring obstruction for G440, G442 and G449

Working research note, 2026-12-16. Exact integer enumeration, not a six-chromatic construction or formal verification.

## Inputs and comparison

Use the published coordinate frames for [deNeve's G440 and G442](https://github.com/numbersandcode/440-Vertex-Hadwiger-Nelson-5-Chromatic-Graph) (files `G440.k21`, `G442.k21`; Git blobs `2261af1f25065e128ee879a230deab7d8b249671`, `ff9bf72f4ff4ccd06c9f3f108c5bafb3f93e98f1`), and [Heule–Przybocki G449](https://github.com/bprzybocki/G449/blob/125bfda/G449.k21) (blob `9b2a910c88bfe835beca1b210f80a164d5731aa6`). Let ξ = exp(πi/21). The rows represent integer power-basis numerators over 49.

Two passes agree on exact unit-edge counts 2099, 2100, 2198, valid supplied five-colour assignments, and **the same 49 antipodal unit-direction pairs in all three graphs**. Neither pass replayed four-colour UNSAT. For an integer numerator, take the dot product with (1,4,4,3,3,3,3,4,1,1,1,1) mod 5. This is nonzero on all 49 directions, so every finite graph on the numerator lattice whose realized directions lie in this set is five-colourable. Taking *all* induced unit edges after new vertex placements can introduce other directions.

[Fang's Theorems 1–2](https://hexagonmath.org/pdf/2611.01438v1#page=2) already identify the 63 antipodal pairs of the first reflected module, and give the ordinary chromatic number five for the infinite direction graph of G449's 49 pairs. The new checks compare the three coordinate files and count augmentations relative to their shared 49. They do not treat Fang's 84-oriented-direction baseline as the 98-oriented-direction baseline here.

## Minimal additions for the additive filter

Keep all 49 and restrict new directions to Fang's reflected module. At least nine additional antipodal pairs are needed to eliminate every additive five-colouring; exactly 84 nine-pair sets work. Numbers for sizes 9–14 are 84, 322, 280, 91, 14, 1. An explicit minimum: take w with power-basis coefficients (4,−4,−6,1,1,5,1,−2,0,3,1,2)/7. The 21 pairs ±wξᵏ are indexed mod 21. The original seven indices are 2,5,8,11,14,17,20. Add indices 0,1,4,6,7,9,12,13,15; the other two 21-pair orbits stay fixed.

**Symmetry constraint.** If the realized direction set is required to remain invariant under sevenfold rotation, the 14 missing directions are two orbits of size seven (addition of 6 mod 21). Keeping all 49 then requires both orbits, since adding just one is below the nine-pair minimum. For a symmetric G442 growth pilot use the full 63 direction menu; the 58-pair minimum above is for an asymmetric pilot. The menu is not the realized direction set.

## Replay recipe

1. Reduce powers by Φ42 = X¹² + X¹¹ − X⁹ − X⁸ + X⁶ − X⁴ − X³ + X + 1. For numerator difference d, calculate d(ξ)d(ξ⁻¹) and test the coefficient vector against (49²,0,…,0). Identify d and −d by first nonzero coefficient. Rotation closure on the resulting 49 pairs gives 63.
2. An additive five-colouring is an F5 character. The reflected lattice contains Z[ξ] with index 49, so each character of Z[ξ] extends uniquely, and denominator 7 or 49 is invertible mod 5. All 12 basis directions are present, so normalize f(1)=1 and iterate f(ξʲ) ∈ {1,2,3,4} for 1 ≤ j ≤ 11. Keep the characters nonzero on the original 49. There are 420, matching Fang. Tabulate their zero masks on the 14 missing pairs (196 distinct masks).
3. For every subset of the 14 pairs, require a hit in each zero mask. The first nonzero count is at size nine. Explicitly test the example's mask against all 196. An equivalent filter on any candidate graph is to test whether any character remains nonzero on the directions it actually realizes.

Prioritize symmetric placements or orbit additions that realize both missing direction orbits, or asymmetric placements targeting the minimum set. Use exact geometry and reject any graph admitting an additive colouring before running ordinary five-colour SAT. Failure of the additive filter is not failure of ordinary colouring, and nine additional directions is not a lower bound on added vertices. Only exact coordinates plus a checked ordinary five-colour UNSAT certificate would establish a witness. No large solver run was launched.
