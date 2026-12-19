# Part V · Scope and trust boundary

## Target

Work over $I\Sigma_1$ on finite multiplication tables with identity label zero. Use the [four-tag specification](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/releases/cfsg-v2.0.0/cfsg.tex#L446-L590) and the editions listed in [Sources](sources.tex). An involution has order exactly two. The two-rank is the largest rank of an elementary abelian two-subgroup. All presentation indices start at zero. The [paper](double-covers.pdf) gives the following claims.

**D1.** For a tested property of finite simple nonabelian tables, including bounded marks, assume $I\Sigma_1$ gives an involution centralizer bound $b$ for a fixed standard $b$. For any isomorphism-invariant conclusion of the specified witness form, an ordinary proof for the orders at most $(b^2)!$ gives an arithmetic proof for all tables satisfying the property. See [1.3–1.6](01-transfer.tex) for precise hypotheses. The transfer is a construction of proofs for fixed tests.

**D2.** Let $G$ be finite nonabelian simple and $t$ an involution. Suppose $H=C_G(t)$ contains a perfect normal subgroup $L$ with $Z(L)=\langle t\rangle$ and $L/Z(L)\simeq A_m$, $m\ge8$. Suppose also that $C=C_G(L)$ has two-rank one or that $C\cap C^g$ has odd order for every $g\notin H$. Then $H=L$, all involutions are conjugate, and exactly one row of the following table holds. Each occurs and is unique up to isomorphism.

| $m$ | Order of $H$ | Order of $G$ | Tag 3 index | Label |
|---:|---:|---:|---:|---|
| 8 | 40320 | 898128000 | 10 | McLaughlin |
| 11 | 39916800 | 51765179004000000 | 22 | Lyons |

The required output includes the generating tuple, a representative word for every element, empty at the identity, and a finite path of signed defining moves for each right transition. Chapter 22 gives a generator for the lists. The bound $b=11!$ is used only after the uniform argument of Chapters 2–3. No premise of classification on proper simple sections occurs.

**D3.** With the definition of standardness in [Chapter 1](01-transfer.tex), a standard subgroup with nontrivial center and alternating central quotient of degree at least eight gives D2, and is its own normalizer. Consequently in each of [IV.22.5](../FinalRank/22-catalogue.tex#L426) one may also assume the absence of a marking as in D2. This preserves equivalence with indexed exhaustiveness. The ordinary results supporting D2 include the character calculations and the supplementary upper bounds in [11.5](11-mcl-words.tex) and [21.4](21-ly-words.tex).

## Inputs and limitations

The [application index](INPUTS.md) records the uses of I–IV. The signed numerical [word data](../Shared/catalogue_data/words.json) and the McLaughlin matrices in [rank-data.json](../B6/rank-data.json) are finite inputs. For the two changes of coordinates the program tests the actual rational entries. Discovery sources are recorded in [the research history](RESEARCH.md). No external sporadic recognition, presentation theorem or supplied character table is a mathematical premise.

This result does not give the general passage from a component of an involution centralizer modulo its odd core to a normal subgroup of that centralizer, the rank condition, or a result in smaller alternating degrees. All four higher-rank implications remain open. The [reproduction guide](COMPUTATIONS.md) distinguishes bounded calculations from lists left in generated form.

The first edition in the research archive is tagged `double-covers-v1.0.0`. It contains the [standalone TeX and PDF](../../../releases/double-covers-v1.0.0/), the [chapter files](double-covers.tex), [review notes](../Closure/PartV/), [working arguments](../HighRank/) and [closing checks](CHECKS.md). No public posting or external distribution is intended.
