# Strong embedding and odd cores · Scope and closing check

**B2 and B4 · First edition · 18 December 2026 UTC · `embedding-v1.0.0`**

[Paper](embedding.pdf) · [Single-file TeX](../../../releases/embedding-v1.0.0/embedding.tex) · [Index of statements](RESULTS.md) · [Findings](REVIEW.md) · [Cumulative research handoff](RESEARCH.md) · [Reproduction](BUILD.md)

This record gives the scope of **Protocol_A tracked author verification** under [edition 2, amended 16 December](https://github.com/elliotglazer/protocols/blob/ed51f74964c5fcddeb6ce0c517c1c1c4937b332a/Protocol_A.md). Codex wrote the paper and performed the author checks. Other Codex contributors read individual chapters within the same project. Neither this paper nor [Part I](https://github.com/elliotglazer/peano-proofs/tree/public-v1.41.0/research/cfsg-transfer/OddOrder) has been externally refereed or formally verified. The assessment is subject to correction.

## Claims at this tag

The [precise ranges](PROJECT.md) apply throughout. A claim over $I\Sigma_1$ means one argument in first-order arithmetic for arbitrary input codes using induction with parameters for existential formulas with bounded matrix. All lists, quotients, actions and choices are represented by natural numbers. See the [interpretation theorem](../OddOrder/01-arithmetic.tex#L180) and the [Part I review](../OddOrder/CHECKS.md).

| ID | Assertion | Proof |
| --- | --- | --- |
| E1 | For a finite nonabelian simple $G$ with a specified strongly embedded $H$, recover the group and the action on the cosets of $H$ as the linear, Suzuki or unitary action in the stated even characteristic ranges. Recover the Sylow normalizer for every such $H$. In a general ambient group obtain the section assertion and normal series with their rank-one alternatives. | [1.18–1.19](01-reduction.tex#L737) and [12.1–12.2](12-recognition.tex#L12). See the argument below for the inputs to 1.19. |
| E2 | For such a simple group, equivalently one with a non-preconnected commuting graph of involutions, obtain a primitive recursive search for a catalogue witness. Every passing input with such a graph or an abelian table has an accepting answer for those same input data. | [2.11–2.12](02-models.tex#L873) and [12.3–12.6](12-recognition.tex#L119), including the linear exception at four and the separate tag for a prime-order cyclic group. |
| E3 | In rank at least three with every involution in an elementary abelian subgroup of order eight, absence of a component in each $C_G(t)/O(C_G(t))$ gives $O(C_G(t))=C_{O(G)}(t)$ for every involution. Any four generates the global odd core from its three values. Under coverage, component type of $G$ and characteristic-two type of $G/O(G)$ are exclusive and exhaustive. Perfect groups in this range satisfy coverage. Thus for a nonabelian simple group in this range the quotient in the alternative is $G$ itself. | [13.1](13-cores.tex#L24), [13.7](13-cores.tex#L240), [proof of 13.1](13-cores.tex#L556) and [13.15–13.16](13-cores.tex#L580). The last example tests the unrestricted generalization. |

The claims include the supporting results with their own printed hypotheses. The [v2 text](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/releases/cfsg-v2.0.0/cfsg.tex) is used to fix input, output and classification conventions. We import no classification assertion from it. The [comparisons](sources.tex) with Bender, Thompson and the Axiom development identify statements and routes. The proofs needed here are given in Parts I and II. No theorem of a proof system, external enumeration or numerical calculation is an additional mathematical premise. The low-rank and higher-rank classifications are outside this assessment.

## Proof and readings

The [working ledger](REVIEW.md) gives the chapter inventories, prior readings and resolutions. The [input index](INPUTS.md) records 233 occurrences when ranges are expanded. These use 50 numbered Part I results. The table here links the closing readings of the complete assembled argument. Each record covers the internal intermediate steps of the indicated chapter. The separate [second check of the hypotheses](../Closure/PartII/additional.md) addresses objections that can arise in passing between proofs.

| Reading | Available data, use and conclusion |
| --- | --- |
| [C01](../Closure/PartII/01.md) | [Chapter 1](01-reduction.tex) excludes rank one in the simple case by transfer and character arithmetic. For every proper $A<G$, the required simple action comes from a section of order at most half that of $G$. A list of isomorphisms on the retained sections supplies $P(G)$ for the next round. The top-level nonsimple use requires no descent. |
| [C02](../Closure/PartII/02.md) | [Chapter 2](02-models.tex) constructs the three actions. The arguments about all stabilizers and the field-size bound supply both model hypotheses of 1.19 before recognition. The projective quotient map used for the output requires simplicity of the input. |
| [C03](../Closure/PartII/03.md) | [Chapter 3](03-transitivity.tex) proves D using the two-point groups. The extra quadratic-action argument explains the prime-three restriction. D needs no simple-section induction hypothesis. |
| [C04](../Closure/PartII/04.md) | [Chapter 4](04-stabilizers.tex) applies $P(G)$ in proper subgroups and tracks the kernels on smaller fixed sets. A nontrivial intersection of a minimal normal supplement with the two-point stabilizer gives the transfer obstruction of 4.22. |
| [C05](../Closure/PartII/05.md) | [Chapter 5](05-frobenius.tex) supplies the regular-subgroup and involution arguments. These constrain the fixed sets for the configuration of 4.22. The two-prime result 5.3 does not depend on the obstruction. |
| [C06](../Closure/PartII/06.md) | [Chapter 6](06-supplement.tex) eliminates the residual intersection in the minimal supplement. This gives N for the same action as D. The normal subgroup is regular off the chosen point. |
| [C07](../Closure/PartII/07.md) | [Chapter 7](07-root.tex) proves the prime-order fixed-point-free theorem for arbitrary finite groups. This gives nilpotence and permits the field construction. Odd-order operators act on a faithful binary image in 7.5. |
| [C08](../Closure/PartII/08.md) | [Chapter 8](08-mixed.tex) eliminates the odd direct factor, retaining the field and fixed-set conditions needed next. |
| [C09](../Closure/PartII/09.md) | [Chapter 9](09-structure.tex) gives the three possible sizes of the regular group, recovers the linear action and supplies the distinguished elements for the two remaining cases. |
| [C10](../Closure/PartII/10.md) | [Chapter 10](10-suzuki.tex) reconstructs the quadratic-order case, including the odd field exponent and the reversing permutation of the Suzuki action. |
| [C11](../Closure/PartII/11.md) | [Chapter 11](11-unitary.tex) compares the two field charts and determines the unitary reversing permutation in the cubic-order case. This completes S. |
| [C12](../Closure/PartII/12.md) | [Chapter 12](12-recognition.tex) applies D, N and S with both model properties. A component determines the field size and the component count determines the row. The actual isomorphisms give the witness for E2. |
| [C13](../Closure/PartII/13.md) | [Chapter 13](13-cores.tex) uses I.11.3 for odd values at two. Fusion extends from fours inside eights to all fours. The strong embedding argument for a general normalizer uses E1 and the exact stabilizer in the simple section. No result from E3 is used in E1. |

## Closing assessment

I checked the title, abstract, guide and concluding claims against these implications. In particular the abstract's recognition and parameter assertions use the simple case. The general odd-core assertion takes the quotient by the local odd core before testing for components. I read the assembled proof after the mathematical repairs in the [working draft](https://github.com/elliotglazer/peano-proofs/tree/public-v1.41.0/research/cfsg-transfer/Embedding). All thirteen mathematical chapters of the tagged edition are byte-identical to those in that draft. The [editorial changes](BUILD.md) and the [use of the tagged companion](INPUTS.md) preserve the implications. Earlier readings retain their original versions and limits. The [historical gaps](RESEARCH.md) concern earlier wording and do not leave a required mathematical step or source check dependent on an unavailable text.

I know of no unresolved mathematical premise or required source check for E1–E3 after these readings. This is an author assessment of the specified branch results only. The catalogue assertion for arbitrary simple input tables is a separate research problem.
