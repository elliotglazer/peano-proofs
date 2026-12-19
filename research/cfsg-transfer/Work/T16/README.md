# T16 · Odd exceptional and sporadic components

The [target](PROJECT.md) is the B5 implication on the
specified input families. These are mathematical
working proofs with arithmetic details, not formal proof
assistant files. They are **partial**. The fullest
conclusion so far is the exclusion of four entire maximum
types, including the case of ties.

## Usable results

| Input and hypotheses | Conclusion | Proof |
| --- | --- | --- |
| Tag 2, odd prime, ordinary rows 6–12 in the target | For every four in the automorphism group, fixed elements of defining-prime power order generate the simple group. Every automorphism of order at most two of a perfect central cover fixes a noncentral involution. | [Chambers C1–C5](Chambers.md), [Exceptional E](Exceptional.md), [Covers L1–L3](Covers.md) |
| The same inputs, or row 14, or signed index 5 | All three local covers tests of ConnectedBlocks. For an actual standard component the centralizer has rank one. For an active connected product the rank conclusion is on its actual centralizer, with the hypotheses of ConnectedSelection and ConnectedBlocks. | [Covers L4–L5](Covers.md), [Elementary §§1–2](Elementary.md) |
| Tag 2 row 14 or tag 3 index 5 as normal component in $X_t$ | Rank-one projected centralizer is impossible, with arbitrary odd kernel. | [Elementary A](Elementary.md) |
| Tag 2 row 14 or tag 3 index 5 as maximum simple quotient type | Excluded, using T08 J, C, G and H. | [Eight](Eight.md) |
| Tag 3 index 0 as normal component in $X_t$ | Rank-one projected centralizer is impossible, with arbitrary odd kernel. | [Semidihedral U](Semidihedral.md) |
| Tag 3 index 0 as maximum simple quotient type | Excluded, using T08 J, C, G, H and S. | [Semidihedral §8](Semidihedral.md), [Eleven](Eleven.md), [Reciprocal R](Reciprocal.md) |
| Odd tag 2 rows 10 and 12, or signed index 23 as maximum simple quotient type | No proper perfect central 2-cover. No repeated occurrences or large crossings in the projected singleton case of T08 C. Some projected centralizer has rank one. | [Perfect §§1–6](Perfect.md), [T11 Local23](../T11/Local23.md), T08 C, G, H, J |
| Signed index 23 as normal component or maximum simple quotient type | The projected rank-one case is impossible. Thus this maximum is excluded. | [Spin V and §10](Spin.md) |
| Tag 3 indices 0–6,9,10 as simple sections | Centralizer, outer, fixed-involution and four-action tests. Every four generates by odd fixed elements at 0,5,9,10. Explicit exceptions at the others. | [Signed](Signed.md), [Sixty §2](Sixty.md) |
| The same nine indices for an actual standard component | Its centralizer has rank one. The implication still holds when individual fours fail generation. | [Covers L4](Covers.md), [Crossings](Crossings.md), [Sixty](Sixty.md) |
| The same nine indices under T08 C with **at most one occurrence of the chosen maximum cover at each involution**, and projected centralizer rank at least two at every occurrence | No large crossing. T08 C therefore excludes the case for simple covers and covers with a global fixed central involution, or with the elementary strongly closed exclusion cited in C. | [Reciprocal R](Reciprocal.md), [Eleven](Eleven.md), T08 G and H at ranks two and three, T08 S in Eleven |
| Repetition of a maximum simple type with largest occurring cover simple | The general argument of T08 excludes repetition. ThirdPoint gives a special case of its odd completion step. | [ThirdPoint](ThirdPoint.md), [T08 J](../T08/07-Multiple.md), [its exclusion](../T08/08-Blocks.md), [the general rank argument](../T08/10-ThirdPoint.md) |

For comparison, the rank-one and multiple-occurrence
hypotheses concern $X_t=C_G(t)/O_{2'}(C_G(t))$.
Actual standardness has the stronger assumptions in L4.
The central kernels of perfect covers in those tests are
distinct from the possible noncentral odd kernels in the
canonical lifts. In particular the proofs of R and Eight
begin in the projected groups.

## Verification and status of dependencies

The [replay ledger](Checks.md) gives the exact numerical
inputs, observed outputs and negative controls. Signed
calculations start with **supplied** transitions for the
literal row. They give necessary properties of that
input and no converse identification by name. The
external contextual reference in Chambers is not a
premise. Other cited local mathematical inputs are at the
baseline specified in PROJECT, or at the indicated working
proofs in T08, T11 and T29. Conclusions using other rows depend
on those precise general results and their review.

## Remaining work

* General recognition or exclusion of rank-one projected
  singletons remains open here outside the two elementary
  Sylow cases of Eight and indices 0 and 23. The ordinary exceptional
  fixed-generation test does not yet exclude a projected
  crossing on rows 6–9 and 11.
* A repeated proper central cover still requires a
  selection or reduction argument in the cases where a
  cover has not been ruled out. At indices 0 and 3 no
  such 2-cover occurs by Sixty §2. The test at 1 and 6
  there needs involution lifts in both classes.
* The remaining literal indices need separate local or
  global arguments. The order comparisons of
  [T29 table L](../T29/Catalogue.md) do not alone give
  those arguments. No new unconditional ambient
  catalogue witness is inferred from these reductions.
