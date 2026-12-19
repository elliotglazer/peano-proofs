# Findings on the unrestricted graph algorithm

These entries record the first manuscript sections of 19 December 2026 and the proposals they supersede. [Versions and proof locations](INVENTORY.md) · [Checks](CHECKS.md).

| ID | Question and evidence | Disposition |
| --- | --- | --- |
| C1 | Do two different revisions identify the same simple groups? A change in a name, small parameter or stored matrix would affect the application. | [G1.1 and G1.5](Notes/G1.md) compare the models and data. The prefix check was replayed, including a changed digest. This comparison has no implication for unrelated code at the two revisions. |
| C2 | Is existence of a small-index supplement sufficient for the running time? | [G1.3](Notes/G1.md) checks the subgroup supplied by the algorithm. Its index enters the [cost proof](Sections/G4.tex). |
| M1 | The theorem with a product alternative and the recognition routine have different numerical thresholds. A merely existential answer cannot supply coordinates to a program. | [G2](Sections/G2.tex) separates the tests. [G5](Sections/G5.tex) reconstructs coordinates and treats the equal-valency case before recognizing stars. |
| R1 | A binary floor can stay constant on a strict decrease. At $3\to2$ the two floors equal one. At $2276\to2048$ both equal eleven. | [G4, §3 of the notes](Notes/G4.md) uses the rational bases $4/3$ and $10/9$. [Arithmetic tests](Checks/arithmetic.py) reproduce both examples. |
| R2 | Bounding each new interval by some old one loses multiplicity. Two intervals of ratio seven and five of ratio two already obstruct the simple rounding argument. | [G3, §3 of the notes](Notes/G3.md) uses the actual subdivision and [G4](Sections/G4.tex) charges the resulting groups of intervals. Check that each constructor in the assembled proof uses this stronger conclusion. |
| R3 | Does a complete-tree count assume that execution terminates? | Separate the decrease and the phase estimate. [Independent estimates](Notes/ResourceCheck.md) explain the finite truncation argument. |
| E1 | Can one use an arbitrary coset intersection routine at polynomial cost? | [G5](Notes/G5.md) identifies the normalized special cases. The [finite comparison](Checks/normalized.py) tests the orientation of nonempty cosets and empty answers. Only the proved special operation is available. |
| P1 | A theorem requiring a soluble acting group does not cover a soluble linear image with arbitrary kernel. Nor do lattice identities alone bound the running time. | Open in the first sections. Supply a direct algorithm for the stated image hypothesis, a polynomial bound on the integer routines and a proof of lifting. |
| E2 | Do finite choices and per-input recursions produce one arithmetic proof with a fixed machine? | [G3](Notes/G3.md) and [G5](Notes/G5.md) give the local arguments. Their integration and final review are pending. |

“Open” distinguishes a missing argument in the present draft from a source-access problem. The initial sections and notes record the mathematical changes already made. They do not constitute final review of the assembled proof.

## Findings on the assembled proof, 19 December 2026

* **P1.** The [integral and affine algorithms](Sections/Primitives.tex) treat the original permutation group through lifts. The proof uses solubility of the linear image only. The bit estimates control the two multipliers and the subgroup actions. The [affine audit](Notes/AffineAudit.md) verifies the non-soluble kernel and the small-rank cases.
* **E2.** The [machine](Sections/G5.tex) and the final proof of [Theorem 1.1](graph.tex) choose $P$ and $c$ before $n$. The comparisons include the two small direct answers and the length of the generator list. The [review](Notes/Review5.md) checks the distinction between execution and the much larger correctness tables.
* **R2 and R3.** [The full-coset check](Notes/Review3.md), [rank check](Notes/Review4.md) and [phase check](Notes/PhaseAudit.md) cover the constructor-specific subdivision and descent. The abstract column data would permit a tie followed by an increase of the floor bit. The generated column child preserves it.
* **R4.** [The earlier assembly](Notes/First/G3.tex) said to assign one common number to each class. Two lists could have $2q^\kappa$ classes. The [repaired proof](Sections/G3.tex#L967-L982) uses the first source position, and $q^\kappa$ when none exists. The positions separate source classes. Any target-only class rules out an isomorphism. The code in `Impl/AggStructMath` 55–85 and `Impl/AggStructCol` 34–49 has exactly this convention. It meets `Cited/AlgoRefinement` 55–84 and keeps the source design, target pruning and coverage arguments valid. An additional application check confirmed these consequences after the change.

* **R5.** The historical assertion in [the primitive group notes](Notes/G2.md#L50) that subgroup monotonicity of $b$ might fail is superseded. Intersect the series with the subgroup and refine the factors, as in [the proof](Sections/G3.tex#L294-L299). The orbit-block argument using $JN/N$ remains valid directly.

## Disposition after the classification revisions

**C3.** Does the new proof of the two sporadic section exclusions require new assumptions in G1? The [local calculation](Notes/Applications.md) takes the rank bound in the original subgroup, before any quotient. The [final version check](SOURCES.md#release-comparison) verifies that the new conjugacy-table calculations and the $M_{22}$ normalizer proof strengthen the justifications inside the classification argument. The table classification and the output on outer automorphisms are unchanged. [The whole-paper reading](EDITION.md) covers the remaining applications.
