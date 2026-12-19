# Two normalizers for HS and Ru

**Theorem.** Neither the HS nor the Ru presentation can supply a primitive socle factor of [Socle.md](Socle.md).

Use [the direct presentation argument](SporadicRank.md), §2 and the invariant overgroup criterion in [SmallActors.md](SmallActors.md), §1. The [numerical data](binary-data.json) and [script](binary.mjs) give the following checks on the two specified v2 tuples. Each check uses the literal relators of [the catalogue](../Shared/catalogue_data/words.json). The comparison is made in the generated binary matrix groups, so the overgroups can be applied at the simple factor level even with an odd central kernel.

## 1. Group orders on the generated images

Each generator array gives the rows of a binary square matrix as integers, least significant bit in column zero. For HS the size is 20, for Ru it is 28. Check the ranges, invert by binary row reduction and check inverse products in both orders. Multiply the signed generators in each relator and compare to identity. Evaluate the two recovery words, with capitals for inverses, giving matrices $a,b$, and verify that they do not commute. Conversely evaluate the images words in $a,b$ and compare to the original tuple. These tests prove equality of the generated groups in both descriptions.

The following column vectors in bit notation, in order, give separating bases for the group actions, with the orbit sizes in successive stabilizers as shown.

| Row | Vectors | Orbit sizes | Product |
| --- | --- | --- | ---: |
| HS | $175,821587,852623$ | $1100,280,144$ | 44352000 |
| Ru | $1,87581437,24181201,203366506,111403798$ | $4060,2304,300,13,4$ | 145926144000 |

Here is the order verification in [strong-order.mjs](strong-order.mjs). Maintain generator lists indexed by the base positions, putting each generator on all levels up to and including the first base point it moves. Start with $a,b$. At each level construct the orbit of its base point by its list of generators, with representatives carrying that point to each orbit point and identity at the original one. Store the inverses as well. In every orbit each generator edge $y\mapsto gy$ gives a stabilizer element $r_{gy}^{-1}g r_y$ where $r_y$ denotes the chosen representative. Remove representatives at successive later levels on the left using the image of each base point. If a needed image is missing, add the current residue to the generator lists as above and recompute. All residues are in the given group since all representatives were products of its elements.

Require that in the final pass all edges of all levels yield identity after stripping through the later levels. This proves each point stabilizer is exactly the next generated subgroup by the telescoping argument of SmallActors.md, since stripped residues are products of later representatives and all later generators fix the point. In particular the last stabilizer is trivial. Both order checks needed seven insertions, within the caps of 128 passes and 10000 orbit points per level.

## 2. Characteristic subgroups and generators

Start with registers 0 and 1 equal to $a,b$ respectively. For each pair in the prog list append the product of the two indicated registers. The three entries specified by q generate a subgroup $U$. Enumerate it from identity by right multiplication, suppressing duplicate full matrices, stopping on closure. The sizes in the table are the entire 2-parts of the orders above. Hence $U$ is a Sylow group.

Starting with $Z_0=1$ retain successively
$$
 Z_{i+1}=\{x\in U:\ xt\in tx Z_i\text{ for each indicated generator }t\}.
$$
These are the terms of the upper central series by induction, since the test means that $xZ_i$ centralizes the generators in the quotient. Put $Q=C_U(Z_3)$ for HS and $Q=Z_3$ for Ru.

| Row | $\lvert U\rvert$ | $\lvert Z_1\rvert$ | $\lvert Z_2\rvert$ | $\lvert Z_3\rvert$ | $\lvert Q\rvert$ |
| --- | ---: | ---: | ---: | ---: | ---: |
| HS | 512 | 2 | 8 | 16 | 64 |
| Ru | 16384 | 2 | 4 | 8 | 8 |

The two registers selected by factors give $g,h$ with $g$ normalizing $Z_1$ and $h$ normalizing $Q$. Check by conjugating all members. The exchanged normalizations fail in both rows. Finally start a new register list with $g,h$ and apply the same product rule to wprog. For HS the registers numbered 1024 and 1026 equal $a,b$ respectively. For Ru the corresponding numbers are 1061 and 1065. Thus $\langle g,h\rangle=\langle a,b\rangle$ in both cases.

Since $Z_1$ and $Q$ are characteristic in $U$, their two normalizers are invariant under all automorphisms preserving $U$. Both are proper by the tests and both contain $U$. Together they generate the full group. This contradicts (42) of [OddLinear.md](OddLinear.md).

## 3. Data and replay

The numerical starting points are the [native ATLAS matrices](https://github.com/AxiomMath/CFSG/tree/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Blueprint/Data) used in B5. R. A. Wilson et al. are the authors of the ATLAS of Finite Group Representations. The Ru conversion uses the [bridge words](https://github.com/AxiomMath/CFSG/tree/a41915e0ff87cecea74bdae2913db9b498a39c90/Certificates/Data/CFSGNative/Bridge). The generator instructions were converted from [SporadicHSInputs](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/QuasithinUnique/K1/SporadicHSInputs.lean), [SporadicRuInputs](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/QuasithinUnique/K1/SporadicRuInputs.lean), [X1HSData](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/QuasithinUnique/Constrained/Setup/X1HSData.lean) and [X1RuData](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/QuasithinUnique/Constrained/Setup/X1RuData.lean). We use the original paired product references in a flattened list and the designated element indices. Matrix rows are packed as integers. The AxiomMath/CFSG data are [Apache-2.0 licensed](../B5/LICENSE). The order and subgroup checks work directly on these arrays. All loops have fixed bounds or run on the finite records. No general termination assertion for a search for strong generators is used.
