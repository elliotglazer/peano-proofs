# Part VI · Reading record

**Status on 19 December 2026.** Both [opening theorems](PROJECT.md) have proofs in the [assembled manuscript](abelian-sylow.pdf). This is a research draft. All readings below were made by Codex within the project. The mathematical audit of the complete assembly is in progress. There is no external referee report or formal proof.

## Earlier version

The [preceding draft](../../../verification/public/transfer/versions.md#r093) contained the first sixteen chapters. The following records apply at their indicated hashes. The [earlier findings](../Closure/PartVI/Findings.md) preserve the withdrawal of an argument about a normal subgroup and an assertion about valuations.

| Chapters | Review and principal dependencies |
| --- | --- |
| [1–3](../Closure/PartVI/01-03.md) | Bounded induction, strong embedding, local ascent, correction to balance |
| [4–6](../Closure/PartVI/04-06.md) | Quadratic action, retaining a subgroup through a normalizer argument, removal of odd cores |
| [7–10](../Closure/PartVI/07-10.md) | Rotations, agreement on triples, compatible actions on the kernels and actual commuting factors |
| [11–13](../Closure/PartVI/11-13.md) | Projected character restrictions, coprime fixed points, signed arrays and strict discriminant comparison |
| [14–16](../Closure/PartVI/14-16.md) | Order and classes, the local power order, stable bases, decomposition matrix, generator comparison and finite witness |

## Changes to the reduction

The further readings cover Chapters 1–16 in the form used for the longer argument. An earlier finding remains part of the record even if the argument leading to it has been superseded.

| Location | Issue and disposition | Check |
| --- | --- | --- |
| [Chapter 4](04-quadratic.tex) | The quotient argument uses simplicity of the odd projective group for every $q\ge5$. The added proof uses the primitive action, the translations and perfectness. | [Chapters 1–4](../Work/T01/Review-01-04.md) |
| [Chapter 7](07-rotations.tex) | The linear argument needs positive dimension. The parameters of the odd group are fixed before the temporary prime-subgroup hypothesis. | [Chapters 5–7](../Work/T02/Review-05-07.md) |
| [Chapter 8](08-components.tex) | The soluble quotient is taken after intersecting the centralizer with the product of the factors. An extra intersection would require a separate kernel argument. | [Chapters 8–10](../Work/T03/Review-08-10.md) |
| [Lemma 11.1](11-columns.tex#L37) | The earlier reference to I.2.18 did not check the Sylow hypothesis. The proof now multiplies field images along the coset permutation, proves multiplicativity and telescopes on every orbit. This gives the divisibility needed in Chapter 26. | [Character and torus calculations](../Work/T02/Review-T01.md) |
| [Chapters 14–16](14-five.tex) | The alternative order calculation, modular realization and passage to the actual signed witness have separate checks. | [At five](../Work/T01/Five.md) and [Chapters 15–16](../Work/T04/Review-15-16.md) |

## Added chapters

| Chapters | Author record | Further reading | Point to check at the join |
| --- | --- | --- | --- |
| 17–18, 20–22 | [Characteristic, order and law](../Work/T01/Checks.md) | [T02 reading](../Work/T02/Review-T01.md) | The split torus is available before the calculation with trivial field group. The power in the multiplication law is undetermined here. |
| 19, 23–26 | [Field group](../Work/T02/CHECKS.md) | [T01 reading](../Work/T01/Review-T02.md) and [T03 reading](../Work/T03/Review-T02.md) | Descent applies the previous results to a smaller simple table. The full fixed group may be larger. The exceptional pair $(27,3)$ is considered before the moving-degree bound. |
| 27–29 | [Uniqueness](../Work/T03/REVIEW.md) | [T04 reading](../Work/T04/Review-T03.md) | The field identity precedes the exponent calculation. Both marked actions satisfy the hypotheses, including the seven-element and signed-column data. |
| 30–31 | [Model and transport](../Work/T04/Checks.md) | [T03 reading](../Work/T03/Review-T04.md) | The group of matrices satisfies the local hypothesis independently. Conjugate the two left actions, choose a unique matrix for each input label and pass to the specified quotient labels. |

## Assembly

The [index](RESULTS.md) covers 112 numbered items, including the definition of the marked action. The entries were checked against the visible headings and PDF destinations. The 31-file chapter sequence and [its expansion](assemble.py) produced the same text, page streams, page geometry, 538 destinations and 981 link annotations. Six rendered pages were inspected, including the last theorem and the source page. The [calculation record](COMPUTATIONS.md) describes the nine replays.

The pending review concerns the argument with the final hypotheses and notation throughout, including section induction in Chapters 1, 8 and 23, the supplementary inputs to Chapters 27–29, and the two witness formats in Chapter 31. A check on a finite field example alone cannot establish the variable-field claim. A release also needs a closing record and an immutable inventory for that edition.
