# Graph isomorphism. Claims and applications

[Problem](PROJECT.md) · [Mathematical development](RESEARCH.md) · [Findings](FINDINGS.md) · [Checks](CHECKS.md)

## Versions

* GI is [GraphIsomorphismLog2, revision e8619b6](https://github.com/mahdi-jfri/GraphIsomorphismLog2/tree/e8619b6f6d1ec3be87b79aa1de09359e856e51aa/Workspace). The general program is [Assembly/Main](https://github.com/mahdi-jfri/GraphIsomorphismLog2/blob/e8619b6f6d1ec3be87b79aa1de09359e856e51aa/Workspace/Assembly/Main.lean). HR is the [paper of Hajiaghayi and JafariRaviz, v2](https://arxiv.org/abs/2611.01399v2), used to identify the construction. Neither is an external theorem assumed on authority. The TeX sections use file and line references to the underlying arguments.
* M is [MarotiOrdersOfPrimitiveGroups, revision 024b9e6](https://github.com/mahdi-jfri/MarotiOrdersOfPrimitiveGroups/tree/024b9e6b063e6f74f60025cf52f70a0578f1eca0/Maroti). M02 is A. Maróti, *On the orders of primitive groups*, J. Algebra 258 (2002), 631–640, [Theorem 1.1](https://www.renyi.hu/~maroti/primitive.pdf#page=2). The arithmetic application uses the family arguments from M with the numerical comparisons in G2.
* C is [The classification of finite simple groups, Theorem 36.1](../cfsg-transfer/Work/Papers/transfer.tex) at commit `21115db5cceb25fff3bce4fcfbb27600ee69eb6c`. See the [application inventory](../cfsg-transfer/Work/Transfer/INVENTORY.md). G1 compares the [older model definitions](https://github.com/AxiomMath/CFSG/tree/b78a4e29973b8eaa19bd9f951f597338d80ff356/CFSG) with [those used in C](https://github.com/AxiomMath/CFSG/tree/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG).

## Application ledger

The rows identify the arguments being reviewed. Each note supplies the conventions, individual comparisons, standard lemmas and additional locations for the indicated application.

| ID | Available input and required map | Consumer and evidence |
| --- | --- | --- |
| C1 | C gives identifications of arbitrary simple multiplication tables. Transport each through the concrete low-parameter coincidences and sporadic certificates to the five families in M. | [G1, catalogue and outer groups](Sections/G1.tex), [model notes, §§1–2 and 5](Notes/G1.md) → G2 family estimates. |
| C2 | Use the action on the simple factors of the quotient by the soluble radical. Check the index of the actual subgroup produced and the eight-letter tuple bound. | [G1, final three subsections](Sections/G1.tex), [notes §§3–4](Notes/G1.md) → G3 and G4. |
| M1 | M02 has three alternatives. Degree at least 25 excludes the exceptional degrees. The family estimates in M and their variable-domain justifications give the product coordinates and the two distinct order tests. | [G2](Sections/G2.tex), [thresholds, induction and numerical comparisons](Notes/G2.md) → dispatch, alternating kernel and G5 recognition. |
| P1 | A permutation group with a soluble linear image acts affinely. The required operation returns the transporter, including lifts and stabilizer generators, in polynomial bit cost. The integral routines must bound multipliers as well as output lattices. | Additional proof required for [G3](Sections/G3.tex) and [G5](Sections/G5.tex). See [P1](FINDINGS.md). |
| R1 | Restriction, local tests, gluing, configuration refinement and rectangle calls must preserve the entire transporter on the active domain and supply the new intervals used in the count. | [G3](Sections/G3.tex), [notes §§1–7](Notes/G3.md) → G4 rank and phase estimates, G5 execution. |
| R2 | Replace strict real drops by integral ones. Show the visible quotient inequality, decrease, local work and total phase mass for the chosen children. | [G4](Sections/G4.tex), [integer estimates](Notes/G4.md), [separate counting argument](Notes/ResourceCheck.md) → G5. |
| E1 | Realize the permutation routines, product reconstruction and normalized coset intersections on finite strings. The cost includes rejected trials, simulated program accesses and output bits. | [G5](Sections/G5.tex), [implementation notes](Notes/G5.md) → final theorem. |
| E2 | A fixed program and time constant must precede the input quantifiers. Tables proving correctness may be much larger than the run. | Final arithmetic assembly and cost comparison pending. |

The [computation ledger](CHECKS.md) separates comparisons of versions and finite error tests from proof of the quantified statements. The manuscript and its dependencies will be checked again after integration.

## Applications in the first assembly

This update supersedes the initial outstanding entries in the table. The underlying individual verdicts remain as recorded.

* **M1.** The fixed sporadic uses of M02 are the four-transitivity exclusion by divisibility for $25\le s\le31$ and the $B(s)$ comparison for $s\ge32$. The [family argument](Sections/G2.tex) and [review](Notes/Review2.md) address uniform parameters separately.
* **P1.** The new [primitive algorithms](Sections/Primitives.tex) give full-column-rank and nonsingular reductions with integral multipliers and affine transport with a soluble linear image. See [the derivation and consumer checks](Notes/Primitives.md) and [affine review](Notes/AffineAudit.md).
* **R1, R2 and E1.** The [findings](FINDINGS.md) record the source-only numbering of represented classes and the floor convention on actual column children. The quantitative comparison uses [the integer estimate](Sections/G4.tex) with [the execution algorithm](Sections/G5.tex).
* **E2.** In the [final proof](graph.tex), $A(n+2+E_a(n))^h\le E_c(n)$ with $c=ah+h+\lceil\log_2 A\rceil$, since $L(n)\ge1$ and $n+2\le E_a(n)$. The single fixed program handles both small inputs before the diagonal action. The [machine review](Notes/Review5.md) checks its actual output. See [all additional computations](COMPUTATIONS.md).

## Exact source ranges and bit operations

The [application register](SOURCES.md) checks the 250 references to the graph project and 26 to the primitive group project. The [integral audit](Notes/IntegerAudit.md) supplies two-way list certificates for row operations and checks the finite abelian section coordinates and both terminal lifts. These additions concern P1 and its consumers after R4.

## Application at the tagged texts

The [final reading](EDITION.md) and [classification comparison](SOURCES.md#release-comparison) supersede provisional status entries. G1 takes Theorem 36.1 and the outer group consequence of Proposition 15.1 at their arithmetic quantifiers. [The supplementary index proof](Notes/Applications.md) addresses the unitary order estimate in G2 even in small residual dimension. G3–G5 use the same models, coordinate actions and cost estimates as in the preceding reading. The stated result concerns one fixed multitape machine on unrestricted graphs.
