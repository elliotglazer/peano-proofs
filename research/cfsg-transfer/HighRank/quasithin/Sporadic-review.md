# Sporadic inputs in the unique-local branch

Author verification on December 18, 2026. This is a check of **exclusions for a nonabelian simple factor with a supplied v2 certificate**. It does not presuppose any order, simplicity or automorphism theorem for the groups normally associated with the names. The proof and data sources are linked at each row. Use [the index and literal words](../../Shared/catalogue_data/README.md), the supplied transition proofs of [v2 §3](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0/parts/03-target.tex) and the [project's presentation account](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/Shared/Presentations.md). The common relator input is the project's transcription of the [Tau Ceti presentation list at 8da081f3](https://github.com/TauCetiProject/TauCeti/blob/8da081f38942c3b2b4930ac863f772106d6ef9d8/TauCeti/GroupTheory/SpecificGroups/CFSG/Sporadic/Presentation.lean#L62-L90). Its revision-specific extractor and exact input hash are recorded below. This replay starts from those words. It does not recompile the external source. Preserve the [Tau Ceti license](../../Shared/catalogue_data/LICENSE) and [AxiomMath license](../../B5/LICENSE) with any transport of the associated data. The individual papers below give the numerical conversions and original ATLAS credits.

## Claims and consumers

**S1.** Evaluate the word for each prescribed group label in any tuple that kills the relators. Each insertion or deletion in every transition path preserves the matrix or permutation product, so this evaluation respects right multiplication by each signed generator. Induction on the supplied word for a second element proves the homomorphism identity. At the identity the transition yields the assigned image of each generator, so the image is exactly the generated subgroup. The simple factor embeds as soon as the image is nontrivial. The certification direction matters. A model merely satisfying the relators would not identify the group without the transition derivations in the supplied answer. Reordering relators does not affect the argument.

The following list accounts for every position exactly once. For the odd-rank and overgroup tests see [Lie-review L1–2](Lie-review.md) and the proof in [Classical §1](../../B6/Classical.md). In particular the bound two applies to actual elementary groups in the odd central lift and the bound three to sections. Overgroups of a factor need invariance under the actuating group preserving the chosen Sylow subgroup.

| Positions | Factors | Check |
|---|---|---|
| 19, 20, 24, 25 | \(\mathrm{Fi}_{23},\mathrm{Fi}_{24}',B,M\) | S2 |
| 10, 13–18, 21–23 | \(\mathrm{McL},\mathrm{Suz},\mathrm{O'N},\mathrm{Co}_1,\mathrm{Co}_2,\mathrm{Co}_3,\mathrm{Fi}_{22},\mathrm{HN},\mathrm{Ly},\mathrm{Th}\) | S3 |
| 7 | \(J_3\) | S4 |
| 1–4, 6 | \(M_{12},M_{22},M_{23},M_{24},J_2\) | S5 |
| 0, 5 | \(M_{11},J_1\) | S6 |
| 9, 12 | HS, Ru | S7 |
| 11 | He | S8 |
| 8 | \(J_4\) | S9 |

**S2.** [SporadicRank §1](../../B6/SporadicRank.md) uses only the specified diagram relations. Equal endpoints of an edge force equality at all adjacent endpoints by the simultaneous exponents 2 and 3, because the graph is triangle-free. The three isolated edge products at positions 19, 24 and 25 have independent inversion signs. For position 20 the same propagation uses the subdiagram on \(b,\ldots,i\). If its letters all agree, the two exponents on \(ab^{-1}=ac^{-1}\) force \(a=b\), then \(a=1\) by orders. Conversely \(a=1\) forces \(b=1\), collapse of the diagram and \(j=k=1\). Thus \(a,de,gh\) have order three with distinct nontrivial signs under the two stated conjugations. The signs separate all three coordinates and kill all lifted commutators as in L2.

**S3.** The ten matrix calculations in [SporadicRank §2](../../B6/SporadicRank.md) and [B7 §1](../../B7/Sporadic.md) give \(3^4\) distinct commuting products of exponent three in each model. The two B7 lists are checked against the same signed relators. The other eight use generation instructions starting with words evaluated in the verified tuple. The tests compare full matrices for equality. In particular a repeated eigencharacter or a short relation eliminating one generator would fail the distinctness test. The contradiction is the **sectional** bound.

**S4.** In [SporadicRank §3](../../B6/SporadicRank.md) the elementary group has order only \(27\). On the first two generators, conjugation by \(h\) gives matrix with columns \((2,1),(1,0)\) over \(\mathbb F_3\). It has determinant \(-1\), and its fourth power is \(-I\). The commutator pairing on that plane is fixed on its values and inverted on its argument wedge. The same argument with \(h^4\), which centralizes the remaining generator, kills the two other pairings. The full preimage is abelian. Its Sylow 3-subgroup must have elementary rank at least three because its quotient by cubes has that rank and cubing has equal kernel and cokernel sizes. No assumption on the multiplier of \(J_3\) occurs.

**S5.** [SmallActors §1](../../B6/SmallActors.md) computes exact point orbits and uses the stabilizer identity \(r_{gj}^{-1}g r_j\) for left actions. On the full point list the final stabilizer is trivial. The reduction of a list by first moved point is a sequence of elementary generator replacements. A sorted list of fixed-length permutation strings uniquely determines the subgroup, since the strings have no variable-length fields. The flag enumeration of normal elementary groups is exhaustive by the fixed-point count on each successive quotient. For \(M_{22}\) and \(M_{23}\), the two normal elementary groups of order 16 are distinguished by their different normalizer orders. Uniqueness at orders 2 and 4 works in \(J_2\). In \(M_{12},M_{24}\) the second group of order 16 is a centralizer of the Frattini subgroup or its center, respectively. These are characteristic since the Frattini subgroup of a 2-group is generated by squares. All five pairs generate the verified order. In \(M_{12}\) equality of the two overgroup orders causes no ambiguity since the subgroups being normalized are characteristic individually.

**S6.** In [SmallActors §§2–3](../../B6/SmallActors.md) every automorphism must take the given generating pair to a pair passing the relator and word-order tests. Counting by the first generator's conjugacy class gives \(720\cdot11+720\cdot0=7920\) and \(1463\cdot120=175560\). These are upper bounds already attained by inner automorphisms. The products of three and two conjugate involutions, respectively, have orders 11 and 19. The order of 2 modulo these primes is respectively 10 and 18, so the displacement ranks of the involutions are at least four and nine. In a lift their product still has order divisible by the prime on the module because the action kernel lies in the odd kernel of the primitive map. A power isolates that prime order and does not increase rank. \(M_{11}\) already has a noncyclic odd Sylow subgroup. Two \(J_1\) factors preserving coordinates have elementary rank at most six. For an exchange its centralizer projects injectively from the preserving part into one coordinate, bounding an elementary group containing the exchange by rank four. Commuting the exchange with a single-coordinate involution gives the incompatible rank bound even when no preserving element is present.

**S7.** [BinaryActors](../../B6/BinaryActors.md) verifies reverse words and recovery words, then checks the orbits of column vectors and all stabilizer edges. At termination, all stabilizer generators strip through to identity, so the proposed orbit products really are the orders by induction from the last level. The number of passes is bounded by 128 and the individual orbit cap is 10000. The Sylow orders \(512,16384\) are obtained by exact matrix closures and the odd part of the index. The tests of the upper center terms use \(xt\in txZ_i\) on generators, which is centrality in the quotient. The two selected normalizers generate by explicit reverse register products. Neither conclusion relies on the discovery algorithm.

**S8.** [Held](../../B6/Held.md) uses a finite vector orbit only to obtain the two permutations. Their inverse products and all seven relators are checked directly. The five-point lookup key in the 1024-element Sylow closure is supplemented by full permutation equality at every repeated key. Both odd-power transports were recomputed, giving orders 21 and 7. The normalizers of \(Z_1\) and \(C_U(Z_3)\) contain the respective elements. The subgroup generated by the latter two elements contains both original generators by final stabilizer stripping, so its order \(8330\cdot4480\cdot27\cdot2\cdot2=4030387200\) is the generated order. Its 2-part is 1024 as used.

**S9.** Use [J4-1 through J4-5](J4.md) and the separate [J4 review](J4-review.md) with independent replay instructions, hashes and mutation tests. No global group order is required. The odd-index divisibility is stronger than a bound by the same odd integer, which would not by itself suffice. The two normalizers are characteristic-subgroup normalizers in the certified Sylow group and the argument works for either possible factor count.

## Replay and checks

The [combined results](checks/sporadic-results.txt) include separators and normalized line endings. The five B6 scripts and the extra subgroup check all exited zero on Node v24.22.3. Run from the workspace root.

```powershell
node --max-old-space-size=512 outputs/B6/sporadic-rank.mjs
node --max-old-space-size=512 outputs/B6/mathieu.mjs
node --max-old-space-size=512 outputs/B6/smallactors.mjs
node --max-old-space-size=512 outputs/B6/binary.mjs
node --max-old-space-size=512 outputs/B6/held.mjs
node --max-old-space-size=512 outputs/HighRank/quasithin/checks/subgroups.mjs
```

The [additional comparison](checks/subgroups.mjs) recomputes the orders of the five Mathieu groups and \(J_2\) with both the first-moved-point reduction and the iterative stabilizer routine. \(M_{11}\) is also closed directly. Four independent invalid tests are rejected, with one extra letter in a relator, a duplicate point image, an insufficient base and an odd transposition proposed for membership. For the normal elementary enumeration the test group \(D_8\times C_2\) has 11 answers by both the flag algorithm and the exhaustive subset comparison. This is a check on the routine, distinct from the proof of exhaustiveness above.

All loops used for these fixed data have the indicated order or orbit bounds, finite record lengths or the full finite permutation or matrix set as a bound. For the small odd field matrices each entry's product sum is at most \(154\cdot10^2\), accumulated in an unsigned 32-bit slot before taking a residue. The larger binary matrices use words of bits, with nonexistent final-block coordinates treated as zero. Integer orders and point indices are below \(2^{53}\), including the Ru order. The degree-8330 permutations use 16-bit indices and the smaller permutations use integer arrays. The checked algorithms use the ordinary semantics of the indicated Node implementation. This is executable arithmetic evidence, with the associated risk of implementation error.

### SHA-256

The files through held-data.json lie under [B6](../../B6). The next two are in [B5](../../B5), followed by [B7](../../B7) and its data directory, [Shared/catalogue_data](../../Shared/catalogue_data), [checks](checks) here, and the J4 paper and review.

```
SporadicRank.md 7276998A3AFA140476CFF84B194830EB560B673C9A65958C3B3F1AB888B2E3F5
SmallActors.md CCA8BFDE221ACEFC5E4F682608F8F24871BAF867905C3A3B3E83B096A6D23F54
BinaryActors.md 959DE7E48909DB43FEA85A4BE4B95B671DF24BACBCB65F62ADE38117FF26F609
Held.md BD5AC11965C439C20396D8ECA2A70AEFADF986600E124B5002D7A43C2FCF22CD
sporadic-rank.mjs 7F0A442D7252CFA173E7AC7E52946C7260B30EDC7BB23465CA146A0E1BDAA70C
mathieu.mjs 4DA25A1EF10D0E05243016411B0316B0A618BFBA0666EE9EFB21D2282B6BF6BF
smallactors.mjs 8F8AC0D9C643906DBE4A57F55C328E35890364C1B0B43FCAFF97B6CA9DFEC4CF
binary.mjs D2BA36058DBAB3E9E8FC4B6E3FE7D07A8F26BBFC0995B8CED52A684F5E8CB474
held.mjs 08776D9B59D569A97C495CEE35C609B8498CDE76AF975A711274E12051846F2E
strong-order.mjs 2EC6578501FD91DD4CDF10EAAD67F165621DF506B885D583619CC5C0F76EC95C
permutation.mjs EA5A8CC6AF78483560E8EEFC6500E6AB891EE002A6984C31F7D0FB630D694544
rank-data.json DBCFD6AE9155A36900767DF33B5A40D34851183703C76390785A647EFBE5727D
mathieu-data.json 95F24EC8C07EEC1479CA19D594C24E31FE54C34E3525B4C4141E81F9DDC9F852
j2-data.json C6785C6A719F76BB373AEFD8B275F5DC244BCB1C52EA600ED7B6FCE18A43C88E
binary-data.json 44948EFF893B5B3675ED26CD65765F963C4EE8D8E90A0E731563495519930A7D
held-data.json A5AFB77E755C7930EAE5974EE497C9C700694F646340CFA904F5B6625B8A83A8
tuple.mjs 8410504EB0E455EEDA4C4F01102191B04DD8E4BEE0FCBF156AFD1B2C8481446E
eights.json 5D3A69D9B29B60A8B900AD3C90763C12C2DFE394E6E8B826E1A1178E5A1CE75A
sporadic.mjs 06BF56DE91A0F58D38CB0F915849C5976D3D13C4A519030192D17A8210F92CE9
sporadic.json 72AD64167E7DF3AD8F18A97FF68EB1E2A273B9ED0FF9FED8BC01B1FD1C162A75
ThImages.txt CBCB459EA21D52ABF86B66273669944DFC70D24445816F9D219DE9F137E977CD
words.json 49DEBA8CDF3EFDAAFBC7F5DA4C3053B41745C6AE8DBEAC0A8806197C4FB5D198
extract.py 0CEAE1CA23C3761FB89656ABE8FB011D8116BC2EFCF518AA1C39F8BC80FB578E
subgroups.mjs BC2265A17A8B2A5B9493A4C4EA535780B0D8776D4ED885E009ABFE250C10A887
sporadic-results.txt 4D788E3D719148F6039CC624F3FC200BC5243C1B940DE0A0339A055C81F46613
J4.md 6DF67FACC8B2ED1A89E47D9375EC8F79F5D59D2F388734971C76CCDE2AF370D2
J4-review.md D53D8E7A8B1CE26E0E3E14A113F9C68F7815B1B2AF814181468AF56DACA40CB8
```
