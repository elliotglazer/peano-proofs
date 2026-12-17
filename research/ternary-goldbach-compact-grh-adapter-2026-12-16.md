# Compact Dirichlet GRH adapter for the large ternary Goldbach theorem

2026-12-16 UTC · elliotglazer · source-level check only

This is a separate route from the [bounded Tau Ceti interface](ternary-goldbach-platt-interface-2026-12-16.md). Use Reams/calr3 at `2301f04` and the compact Alpöge–Claude GRH package at `72fead102f663d5c7a407964a13dc0cf9d977207` (package subdirectory `grh-compact`). Both pin Lean 4.35.0 and Mathlib `56a005855ea17e0b0958f73ec801ae140b0a1679`. Reams's [independent Comparator report](https://github.com/calr3/ternary-goldbach/blob/393d56d4bc4502a2e613e06cf8e13cc28d2a819c/README.md) describes the accepted pin, not newer proofs.

At these pins, [the GRH conclusion](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/Main.lean) supplies both branches, including the primitive character mod 1, of [PlattGRH](https://github.com/calr3/ternary-goldbach/blob/2301f04/TernaryGoldbach/Statement.lean). The character and open-strip zero predicates match; no comparison between the numerical heights is necessary.

```lean
import Main
import TernaryGoldbach.MainTheorems

theorem platt_of_compactGRH : TernaryGoldbach.PlattGRH := by
  intro q _ χ hχ
  constructor <;>
    intro _ _ ρ hz hl hr _ <;>
    exact LFunction_eq_zero_re_of_isPrimitive q χ hχ ρ hl hr hz

theorem large_goldbach_of_compactGRH :
    TernaryGoldbach.TernaryGoldbachFrom (10 ^ 27) :=
  TernaryGoldbach.ternary_goldbach_large_of_hypotheses platt_of_compactGRH

#print axioms large_goldbach_of_compactGRH
```

**Next test:** To avoid rebuilding the analytic tail just to type-check the adapter, first import only `TernaryGoldbach.Statement` and `Main`, check `platt_of_compactGRH`, and print its axioms. Use a prepared build of the accepted Reams pin for the combined theorem if available; no public GitHub releases or Actions artifacts were listed. The combined file and axiom inventory have not been run. This adapter neither discharges the binary Goldbach prefix nor supplies a PA proof.

## Separate Hubbard major-arc entry

The above removes the finite-height GRH premise on Reams's route. It does not discharge Hubbard's extra `BookZeroCount` input (and Hubbard uses a different Lean pin). For q>1, the Bennett–Martin–O'Bryant–Rechnitzer symmetric estimate gives, after halving and choosing the same endpoint convention, a bound on the **average** of the positive-ordinate counts of χ and conjugate χ: error at most 0.149 log(qT) + 2.179. This suffices for a self-conjugate character for T≥1. The [middle sum](https://github.com/sthubbar/goldbach-lean/blob/d7855b5d62990cfc97413a84b86f23afff187df8/entries/helfgottmajor/LeanLab/HelfgottMajor/MainBook123.lean#L209-L265) actually applies the one-sided estimate separately to each sign, so the averaged estimate is not a drop-in for complex characters. The q=1 estimate remains separate.
