# Artin source and the full Goldbach Palomar replay

2026-12-16 UTC · elliotglazer · source audit, no compilation or submission

**No new cyclotomic factorization proof is needed.** The exact [Prizmic Artin submission source](https://github.com/markprizmic1-source/artin-lean/blob/2d3fe54851211576235cba6c82e85b45a2ba8dda/OAI/NumberTheory/ExtendedRiemannHypothesis/FormalConjectures.lean#L176-L208) already contains `OAI.NumberTheory.GRH.generalized_riemann_hypothesis` for primitive Dirichlet characters as a companion to the RH and Dedekind ERH declarations. The submitted Artin solution did not export this target. Its runner time is not a timing for primitive Dirichlet GRH, much less for Goldbach.

At Farland pin `60aab052b4e31651e296b27e8e5360b2df60c920`, [the final theorem](https://github.com/jkfarland-bot/ternary-goldbach/blob/60aab052b4e31651e296b27e8e5360b2df60c920/CompletedGoldbach.lean) is one application of [`GoldbachFinite.completed_of_release`](https://github.com/jkfarland-bot/ternary-goldbach/blob/60aab052b4e31651e296b27e8e5360b2df60c920/CompletedFiniteRows.lean) to RH and primitive open-strip Dirichlet GRH. The Artin source's theorem instead excludes membership in its integer-cast trivial-zero set. Unfold that set; its three branches imply real part at most zero. Thus positive real part suffices to apply the theorem, including at modulus one. No mathematical change to the Goldbach proof or its finite certificates is required at this interface. The Prizmic port uses Lean 4.36.0 whereas Farland uses 4.35.0: a common source pin and fresh axiom audit are still required.

## Isolate the Goldbach cost before porting a foundation

Keep the closed target unchanged. Make a separate baseline solution that imports `CompletedFiniteRows`, not `CompletedGoldbach` or `Main`. Export this target with the same ordinary arguments as `completed_of_release`:

```lean
theorem ternary_goldbach_from_RH_GRH
    (rh : RiemannHypothesis)
    (grh : ∀ (d : ℕ) [NeZero d] (χ : DirichletCharacter ℂ d),
      χ.IsPrimitive → ∀ s : ℂ, 0 < s.re → s.re < 1 →
        χ.LFunction s = 0 → s.re = 1 / 2) :
    ∀ n : ℕ, Odd n → 5 < n →
      ∃ p q r : ℕ, Nat.Prime p ∧ Nat.Prime q ∧ Nat.Prime r ∧ p + q + r = n :=
  GoldbachFinite.completed_of_release rh grh
```

Write the separate challenge with the same binders and explicit arithmetic conclusion, importing Mathlib only; put the single matching declaration in a separate Comparator config with just `propext`, `Quot.sound`, and `Classical.choice` allowed. Use a separate Lake target rather than the current default `GoldbachSolution`. Check the actual transitive export cone (the direct module imports are not enough). On the same runner, record build time separately from export time, artifact size, peak RSS, and kernel/Con-Ron/NanoDa time. If that conditional baseline already exceeds the runner budget, prioritize the extended runner or Goldbach certificate optimization, not a foundation port. Otherwise measure both foundations and the joined verdict, without assuming additive timings. This is a proposed measurement, not a registry submission or a performance claim.
