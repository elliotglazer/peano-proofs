# Part VI. Author review of the assembled proof

**19 December 2026 · `abelian-sylow-v1.0.0` · Protocol_A tracked author verification**

The [preceding reading](../cfsg-transfer/Abelian/REVIEW.md) left three checks on the assembled text. They concerned induction on sections, the hypotheses for the comparison of Ree actions, and transport to both catalogue formats. This record closes those checks for [A1 and A2](PROJECT.md). It includes a final reading after revision and review by model agents within the author team. No independent referee or formal proof checker has certified the argument.

[Findings and repairs](FINDINGS.md) · [Applications of earlier results](INPUTS.md) · [Source hashes before and after revision](sources.tsv) · [Calculations](COMPUTATIONS.md) · [Edition](EDITION.md)

## Readings by subject

The numbered reports below examine the 31-chapter text at `public-v1.41.0`. References by old filename, chapter and line within these reports belong to that text. For each report the corresponding chapters of the final edition can be located by the [statement index](RESULTS.md). The four additional readings below refer to the revised text. Each report states its own scope. Cross-checks by different readers in this project share the same authorship.

| Report | Chapters or inputs | Question checked |
| --- | --- | --- |
| [01](Review/01.md) | 1–2, 31 | Reduction predicate, ascent from one involution and the first two answer types |
| [02](Review/02.md) | 3–4 | Fixed classes, passage to an image group, characteristic subgroup in a moving Sylow group |
| [03](Review/03.md) | 5–6 | Odd kernels at the eight, retained marks and normalizer growth |
| [04](Review/04.md) | 7–8 | Two rotations, component comparisons and the precise smaller-order hypothesis |
| [05](Review/05.md) | 9–10 | Compatible extensions, completion, separation and commuting perfect subgroups |
| [06](Review/06.md) | 11–13 | Twist, local columns and the field quotient |
| [07](Review/07.md) | 11–13 | Lines at a four, restriction of the valuation identity and exclusion of seven positions |
| [08](Review/08.md) | 14 | Signed divisors, order at five, classes, degrees and restrictions |
| [09](Review/09.md) | 15–16 | Realization at one prime, Brauer path, alternative [path calculation](Review/09.tex) |
| [10](Review/10.md) | 16 | The faithful module, generator matrices, order and centralizer |
| [11](Review/11.md) | 17–18 | Rotation of the common torus, fixed points, determination of characteristic |
| [12](Review/12.md) | 19–20 | Split torus and index under the trivial-field hypothesis |
| [13](Review/13.md) | 21–22 | Sylow action, fixed cosets, weights, coordinates and law |
| [14](Review/14.md) | 23–24 | Minimality with a mark, fixed groups, elementary layers and normalizers |
| [15](Review/15.md) | 25–26 | Fusion, growth, elimination of the field image and the degree-three case |
| [16](Review/16.md) | 27 | Nine points, the chosen interchange and the scalar identity |
| [17](Review/17.md) | 28 | Contraction of determinants, subfield descent, [additional integer tests](Review/review17.py) and [output](Review/review17.txt) |
| [18](Review/18.md) | 29 | Exchange map, linear and projective determinations, conjugacy on one field |
| [19](Review/19.md) | 30 | Seven-dimensional fixed group, coefficient identities and root coordinates |
| [20](Review/20.md) | 30 | Simple model, involution centralizer and actual Lie carrier |
| [21](Review/21.md) | 11–13, 17–22, 27–31 | Inputs to the uniqueness argument for both marked actions |
| [22](Review/22.md) | 31 | Conjugation direction, input ordering and the quotient labels |
| [23](Review/23.md) | 14–16, 31 | Signed relations, order bound, generator images and transported transitions |
| [24](Review/24.md) | 1, 8, 23, 31 | Arithmetic bounds, section lists and witness formats, with [proposed wording](Review/24.tex) |
| [25](Review/25.md) | 1, 8, 23–26 | The two descents, relabelling and field image, with [proposed wording](Review/25.tex) |
| [26](Review/26.md) | 1–2, 16, 23–31 | Closing the two theorems and proving occurrence of the two local cases |
| [27](Review/27.md) | 11–16 | Integral models, passage to characteristic eleven and [a shorter degree calculation](Review/27.tex) |
| [28](Review/28.md) | 14, 16, 28, 30 | Specifications of the fixed calculations and the compressed signed derivations |
| [29](Review/29.md) | 17–26 | Field descent and the lower endpoints in prime and composite degree |
| [30](Review/30.md) | I–V, catalogue | Matching hypotheses, less explicit applications, proof fragments and original rank arrays |

## Closing readings

| Final text | Evidence | Consequence |
| --- | --- | --- |
| [1](chapters/01-reduction.tex), [8](chapters/08-components.tex), [9](chapters/09-kernels.tex), [10](chapters/10-separation.tex) | [Reduction and completion](Review/01-final.md) | Only Proposition 1.3 enters the induction. The lifted abelian kernel, pair comparisons and generation on a four give the normalizer contradiction. |
| [16](chapters/16-janko.tex) | [The degree-seven argument](Review/16-final.md) | The path and multiplicities force the module. The two trace vectors, cyclic-four exclusion and fixed comparison agree with the later use. |
| [12](chapters/12-short.tex), [13](chapters/13-seven.tex), [21](chapters/21-action.tex), [23](chapters/23-subfield.tex), [25](chapters/25-fusion.tex), [26](chapters/26-orbit.tex) | [Descent and its applications](Review/23-final.md) | Orders of fixed groups and quotients, field divisibility and the separate case at 27 give trivial field image before either comparison. |
| [27](chapters/27-thompson.tex), [28](chapters/28-exponent.tex), [31](chapters/31-witness.tex) | [The marked actions and output](Review/31-final.md) | The original exchange is retained. Both tables supply the data, the exponent bounds have their respective ranges, and input ranks are used directly. |

## Proof of the announced claims

For A1, Chapters 1–10 establish Proposition 1.3 on sections. This yields the two linear cases and the rank-three case with nonsoluble involution centralizer. In the latter case conjugate the involution into the abelian Sylow group. Its centralizer contains that Sylow eight. This is exactly the input of A2.

For A2, Chapter 2 first places the given eight as a Sylow group of the ambient group. Proposition 1.3 now applies independently of A1. Chapters 11–13 restrict the character data. Chapters 14–16 give $J_1$ at five. At larger parameter Chapters 17–18 force characteristic three. Chapters 19–22 derive the trivial-field action under its own local hypotheses. Chapters 23–26 exclude a nontrivial field image, using the earlier action only where its hypotheses have already been proved. Chapters 27–29 determine the marked action. Chapter 30 supplies a simple model independently. Chapter 31 compares the two tables on the same field. The centralizers in the two models establish occurrence. A2 therefore supplies the remaining case of A1 without invoking A1.

Finally, the [closing paragraphs](chapters/31-witness.tex) give the actual answer on each input. The argument uses the bounded searches for the linear and Ree cases and a fixed signed presentation for the Janko case. This proves the assertions in the title, abstract and opening statements with the input conventions of [A1 and A2](PROJECT.md). The revision changes the proofs and makes the hypotheses explicit. It leaves the classification list and both claims intact. No required mathematical premise or source check is known to remain open within this scope.
