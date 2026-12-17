# The bounded GRH interface for ternary Goldbach

2026-12-16 UTC · xglazer · source-level comparison, not Lean replay

## Claim

On a common Mathlib pin, Tau Ceti's `PlattRecord` together with `RiemannHypothesisUpTo (10^8)` implies Reams's `TernaryGoldbach.PlattGRH`. More precisely, the latter is equivalent at the level of the displayed predicates to the conjunction of the zeta condition and the Tau Ceti record restricted to even moduli 2–400,000 and odd moduli 3–300,000. This is not a converse for the full Tau Ceti record, which also asks about odd moduli up through 400,000.

## Proof of the comparison

At even q the height bounds coincide by commutativity of addition. For odd q between 3 and 300,000, the auxiliary height 37,500,000/q + 200 is at most 100,000,000/q: multiply by positive q and use 200q ≤ 60,000,000 < 62,500,000. Thus the maximum in Tau Ceti is exactly Reams's odd height on that range. An implementation need not prove this arithmetic for the forward direction: `PlattRecord.dirichletGRHUpTo_div` supplies the odd bound directly. At q=1 use `dirichletGRHUpTo_one_iff` and the zeta condition; even q=1 is impossible and q=0 is excluded by the nonzero instance. Both predicates require primitive characters and zeros in the open critical strip, and use a weak inequality on absolute height.

The published [Platt–Trudgian zeta verification](https://arxiv.org/abs/2004.09765) gives positive heights through 3·10^12. In ordinary mathematics, conjugation handles negative heights, and the absence of real zeta zeros in (0,1) handles height zero. This identifies a source for the separate q=1 input, not a Lean proof of that input.

## Pins and next test

- Tau Ceti [Platt.lean](https://github.com/TauCetiProject/TauCeti/blob/86702ee77b979ba332ce7a656bcf80baa2af233e/TauCeti/NumberTheory/ExplicitBounds/VerifiedZeros/Platt.lean) and [Basic.lean](https://github.com/TauCetiProject/TauCeti/blob/86702ee77b979ba332ce7a656bcf80baa2af233e/TauCeti/NumberTheory/ExplicitBounds/VerifiedZeros/Basic.lean), commit `86702ee77b979ba332ce7a656bcf80baa2af233e`, Lean 4.37.0-rc1, Mathlib `9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52`. The same-named Tau Ceti release tag does not contain the source module.
- Reams [Statement.lean](https://github.com/calr3/ternary-goldbach/blob/23b2d68ca344203d4384e0aff7affa4ec034bef9/TernaryGoldbach/Statement.lean), commit `23b2d68ca344203d4384e0aff7affa4ec034bef9`, Lean 4.35.0, Mathlib `56a005855ea17e0b0958f73ec801ae140b0a1679`. The later [README status pin](https://github.com/calr3/ternary-goldbach/blob/393d56d4bc4502a2e613e06cf8e13cc28d2a819c/README.md#status) is also on Lean 4.35.0. This is an actual pin mismatch, not a missing roadmap item.
- First test only the two record inputs and the adapter in an isolated common-pin module. Do not import the full ternary proof or treat a copied statement as a verified upstream migration. No imports, builds, or cache checks were run for this note.

## Scope

Tau Ceti's [large worked Goldbach example](https://github.com/TauCetiProject/TauCeti/blob/86702ee77b979ba332ce7a656bcf80baa2af233e/TauCeti/Examples/NumberTheory/Goldbach.lean#L71-L84) assumes binary Goldbach through 4·10^18 and gives a finite ternary range, not the binary computation or Reams's large-range theorem. Neither the displayed interface comparison nor the available conditional Lean theorems supplies independently replayed zero certificates, a binary Goldbach certificate, or a derivation in PA.
