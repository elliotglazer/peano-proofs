# Algebra and coherence of the PL four-manifold obstruction

These are original mathematical review notes, begun 17 December 2026 UTC. They concern the algebraic passage from disk data on generators to the ordered list, grid and cut constructions. The scope is author verification under Protocol A. A positive check here does not check the geometric existence assertions, the later numerical obstruction, or the assembled theorem as a whole. All the arguments below use arithmetic of finite lists and specified tables. They require no published theorem about higher categories. The labels `A0` and `C4` below identify particular texts, regardless of later edits.

## Version anchors

| Name | Object | SHA-256 |
|---|---|---|
| [A0](../../drafts/a0/pl4.tex) | PL4 assembly 02, `pl4.tex` | `49bfd42ee53510274ead57591ead030bf8a0301465469262214fa74139ea58a5` |
| [A0-N](../../drafts/g0/numbers.tex) | `numbers.tex` in A0 | `a6637b5bff0faca80acb74a7551eb2075af8729fffa3083349a52736e7bbf406` |
| [A0-C](../../drafts/review-01/cloud-calc.tex) | `cloud-calc.tex` in A0 | `534ffc51beedee698e46313e6efc6e86b54a92a48c41ce3ba01514fff28c97e3` |
| [A0-D](../../drafts/review-01/cloud-disk.tex) | `cloud-disk.tex` in A0 | `47fe595a4bd0bad8b6fd0912b0edf8bdc17a78ab3b2ae519e99a66282d8a1d28` |
| [A0-T](../../drafts/cloud/01-cloud-top.tex) | `cloud-top.tex` in A0 | `c79674038acfb972bab2750b54586eccced60da3270ccb3047ddd555a70cc1ab` |
| [A0-G](../../drafts/cloud/01-cloud-grid.tex) | `cloud-grid.tex` in A0 | `e6446039db9a7f8811732d57a14d21d4a6485a88d8c70582f0b21922321a309b` |
| [A0-L](../../drafts/cloud/01-cloud-lifts.tex) | `cloud-lifts.tex` in A0 | `ad26314a9be46b31abad5d30f6fed0df3b6f9f4f0bda5cac0db0c1d65aa88029` |
| [A0-P](../../drafts/cloud/01-cloud-cap.tex) | `cloud-cap.tex` in A0 | `bfc24faf74880abbf0d299879e47538fa09355231d0956baf983478f753789c4` |
| [C4](../../drafts/cloud/04-cloud-calc.tex) | `drafts/cloud/04-cloud-calc.tex` | `bccad7a76d7b08ce32ac6e88475a9f653b96285ab3f58ef63d8848cf46010038` |
| [N1](../../drafts/g7/numbers.tex) | `numbers.tex` with array coding expanded | `55f6fc35c2c8211d744ab459ddd33fcdd88eaf40df443be2c8d8b160dd7cc1e0` |
| [CLN33–34](../../notes/cloud-coherence.md) | `notes/cloud-coherence.md` | `86ce28b33724d7aeba892cf8d5b0de5a2dacc15d7530293112131d5334ca38c4` |
| [CLN15–16](../../notes/cloud-grid.md) | `notes/cloud-grid.md` | `c18bc66a1ae2f299057a83e7856fb963b0d61f4d8ccf05e0473b15db2be33ef1` |
| [CLN05–06](../../notes/cloud-frames.md) | `notes/cloud-frames.md` | `8f6e98ea9b609b08ed7132a73ecb23c6d303fa82b8567587c047f19e14b20ff9` |

Line numbers tagged `A0` refer to the assembled source. Other line numbers refer to the individual files. The notes preserve the distinction between mathematical repairs proposed here and their incorporation in any revised manuscript.


### Further local versions

In this table the labels with numbers identify `drafts/cloud/NN-cloud-…tex`. They refer to the module, not a full assembly.

| Name | Object | SHA-256 |
|---|---|---|
| [C5](../../drafts/cloud/05-cloud-calc.tex) | `05-cloud-calc.tex` | `dd46115027080e3f802960c8de59b1e138fb22619219e766dc8fdd5264a85ba0` |
| [C6](../../drafts/cloud/06-cloud-calc.tex) | `06-cloud-calc.tex` | `17239b00431d3fa292dbcf7585c45849ef96f3242c6150f3e80b821d2a9527e9` |
| [D2](../../drafts/cloud/02-cloud-disk.tex) | `02-cloud-disk.tex` | `cb702b61e9213d3d3e91bdf88efdc26f7fb47ef28abc265e091c3e6b026cfb75` |
| [D3](../../drafts/cloud/03-cloud-disk.tex) | `03-cloud-disk.tex` | `3d910be7b93db897aa60923120c2467aeb1a0a28e79f3e519e661da6a9fc4359` |
| [T3](../../drafts/cloud/03-cloud-top.tex) | `03-cloud-top.tex` | `0f29d6940860dafabf9abc35aaaef0e37219694b8cd979eb8a90a54346b8b244` |
| [G2](../../drafts/cloud/02-cloud-grid.tex) | `02-cloud-grid.tex` | `9e0037a4536b1bea12e5f4ce2632fa184fb7ea0fcf84dfbd082b9cfee9f1a1c5` |
| [G3](../../drafts/cloud/03-cloud-grid.tex) | `03-cloud-grid.tex` | `584c7b0255d3396be17437326bc9735a71aff054ebf3ea6bebeae70296da094c` |
| [G4](../../drafts/cloud/04-cloud-grid.tex) | `04-cloud-grid.tex` | `16a0ab00398d39eeb1f11b71edde68e2658569b25fe9c1d7bcff731d3ed9aa43` |
| [G5](../../drafts/cloud/05-cloud-grid.tex) | `05-cloud-grid.tex` | `42317910ccaa83354799b2f8500284d90918f83a896653a49c67a8c11be124f8` |
| [W4](../../drafts/cloud/04-cloud-weight.tex) | `04-cloud-weight.tex` | `9814cb0dbe869a82a70ffc37302f3fe9d0ac12125c680c48618e736fa74d1d48` |
| [W5](../../drafts/cloud/05-cloud-weight.tex) | `05-cloud-weight.tex` | `e324db15d6f65430364d574118f953a33fde2805f4fd79ac3a6d0553bcde3d5e` |
| [IR](../../assemble/rows.md) | `rows.md`, IR01–03 | `afad0a07707b788b87d400d403fad8604f26e9cda9cf32fd571c71943baa86b9` |

### Reading order

* [P4-GR01–04](permutations.md) identify the obstruction to using an ordered interval diagonal after a permutation. They give the connected edge calculation, its finite contraction and the split-bar lifting rule. Rechecked against C5, `cl:forest` and `cl:multibars`, lines 825–1091. C6 changes only a sentence joining the preceding flag-degree observations. The four arguments are incorporated at those loci.
* [P4-GR05–09](mixed.md) describe the failure of an unrestricted junction test and a longer alternative via a resolution of rewrite paths. These are working research notes for a specified labelled template, including the hypotheses on its positions and marks. They are **not required** by the shorter argument used in the revised article. The geometric use of the word “elementary” in P4-GR06 must have the separate end convention of T3, as specified in the correction below.
* [P4-GR10 onward](direct.md) examine the direct method in IR and the transition D2–3, G2–5, T3, W4–5. They include the correction to the earlier use of end transports and the retained argument at the product turn.


### Later modules rechecked

| Name | Object | SHA-256 |
|---|---|---|
| [G6](../../drafts/cloud/06-cloud-grid.tex) | `06-cloud-grid.tex` | `f43d9f13408193cbeeed57b76d55c349eee7312fca025dbd5f8873b0b6a6e417` |
| [G7](../../drafts/cloud/07-cloud-grid.tex) | `07-cloud-grid.tex` | `31c320b8a279b5e68ad9d774c97a80494ede1a6418f203a4998484535fe7e157` |
| [P3](../../drafts/cloud/03-cloud-cap.tex) | `03-cloud-cap.tex` | `1af495bdaa532b8e5c39515e50f296e8712955534ab15fd7b544a199f5a0afce` |
| [S-*](../../drafts/cloud/04-cloud-sweep.tex) | `cloud-sweep.tex` with the local product-bend comparison at lines 927–960 | `8e3cd490f599017be4274030fc8ae98db2d7d2360d43452b01d31715e8267871` |


### Chain, family and order checks

[P4-GR16–24](algebra.md) give the successive checks of the free and telescope presentations, coefficient rings, signs for the ordinary and relative bars and the dg quotient, the passage from ordered flags to a directed diagram, the block-module calculation with output variables, change of index order, applications to disk and cut formulas, lowest-degree filtrations and the relative extension of coherent maps. S-* in the preceding table is S4. The scope of each application is indicated in the note. C7, C9 and P4 are retained version markers between the compared texts.

| Name | Object | SHA-256 |
|---|---|---|
| [A0-PL](../../drafts/cloud/01-cloud-planar.tex) | `cloud-planar.tex` in A0 | `ffcf69957487b9969628e4a9099c32874778ae536998659ff40acfc0e7265803` |
| [C7](../../drafts/cloud/07-cloud-calc.tex) | `drafts/cloud/07-cloud-calc.tex` | `1b49da81078041ed90e29a9c3db24dc6f0b5832033aeeb5ead2fabc820a6efef` |
| [C8](../../drafts/cloud/08-cloud-calc.tex) | `drafts/cloud/08-cloud-calc.tex` | `208249dcda6a7696eb5689a626e25d6ecf8182889ebc018acd929ea0e1f2489f` |
| [C9](../../drafts/cloud/09-cloud-calc.tex) | `drafts/cloud/09-cloud-calc.tex` | `6f142c257ea28071eebe7bffb80a6f375a4ac802521d353f2e09e1c7fd92eb61` |
| [C10](../../drafts/cloud/10-cloud-calc.tex) | `drafts/cloud/10-cloud-calc.tex` | `81a5607e0a46dbe0bb794dcc2a0f08a489339eb15a9fc6723adaebeb1a7e6e99` |
| [P4](../../drafts/cloud/04-cloud-cap.tex) | `drafts/cloud/04-cloud-cap.tex` | `07eb481f56aab52f7b35893c53733113fc6f29927be0f6acd5e7ec649ad4de94` |
| [P5](../../drafts/cloud/05-cloud-cap.tex) | `drafts/cloud/05-cloud-cap.tex` | `76a2319177586e188df7bed9b02a2508a9ef9dee7d50bec71222302eca084827` |
| [S4](../../drafts/cloud/04-cloud-sweep.tex) | `drafts/cloud/04-cloud-sweep.tex` | `8e3cd490f599017be4274030fc8ae98db2d7d2360d43452b01d31715e8267871` |
| [Graphs](../../drafts/cloud/04-cloud-graphs.tex) | `drafts/cloud/04-cloud-graphs.tex` | `50b8a607373521992e465a23309573cb02b671b41a44b930c4932b87fc55b924` |
| [Handles](../../drafts/g15/handles.tex) | `drafts/g15/handles.tex` | `5cd20e34833ba44e89f7f83edfc996471e435e7d3642f93476bef4e09052244c` |
| [Cable](../../drafts/g4/cable.tex) | `drafts/g4/cable.tex` | `2f70ec8e079bdd958f630ede45967eaab1a908a860f259adc32c5b7318c35231` |
| [Page](../../drafts/g14/page.tex) | `drafts/g14/page.tex` | `b7bc196660545cfbbd6e95b74cf42cab18f20802999cbd394eeb5bdf65dd8b46` |
| [Relative](../../drafts/g8/relative.tex) | `drafts/g8/relative.tex` | `817461c29878fd4876c502186744971baf9c5d1a22d81e7316a66aa99ea31e9c` |
| [Polygon](../../drafts/g8/polygon.tex) | `drafts/g8/polygon.tex` | `1d60c391345f7ec6394a73268a82b825d1f0e2f8d016178a9ff5a0ac6ba80031` |
| [Sew](../../drafts/g13/sew.tex) | `drafts/g13/sew.tex` | `19bf7f801b6710a8d1c08fe134d28531512d25f3c484b736ee5f433c5d83e23d` |
| [Charge](../../drafts/g17/charge.tex) | `drafts/g17/charge.tex` | `b8148d2fb4ce38c0165b9bec181b67d8585416ff0328c93b6e470bb59ae28b74` |

The direct consumption of the continued-turn comparison is P4-GR14. The change of strip placement and the half counts from P3 to P5 are checked in P4-GR22. For C8 the substantive additions are the module comparison and the qualifications about coefficients, units and the objects of strict maps. C10 supplies the explicit order and cofinality calculation of P4-GR21. In particular, the ordered diagonal of P4-GR01 is used only for serially separated intervals with a fixed order. The comparison at arbitrarily ordered horizontal lists uses P4-GR02–04. The handoff here is a mathematical argument. No numerical sampling or program result is used as a premise.


### Follow-up on the orbit calculation

[P4-GR25–26](algebra.md) give the direct torsor decomposition, its incorporation in P6, and the separate closed-face loop check. They explain why no transport group has to be used as a strictly decreasing index. On a closed component the loop must actually be taken into account.

| Name | Object | SHA-256 |
|---|---|---|
| [L2](../../drafts/cloud/02-cloud-lifts.tex) | `drafts/cloud/02-cloud-lifts.tex` | `50f9afd9906aa9fd8a4f387245f7590955f1d4badf8f73809930e8c2aebdb4e7` |
| [P6](../../drafts/cloud/06-cloud-cap.tex) | `drafts/cloud/06-cloud-cap.tex` | `27e42e41b1d357e0652c0b29ec96aab1801d01b229129197e198fb4d9205fa8e` |
| [Assembly](../../drafts/g16/assembly.tex) | `drafts/g16/assembly.tex` | `96d13ed681948ccba394de7086b162b88341ff64a49bb7778ff0c3e3fc2d1d4f` |
| [Polygon-20](../../drafts/g20/polygon.tex) | `drafts/g20/polygon.tex` | `70626ee7f708f7a3c47d2763ddbb11181b34aa4a9ebf82272790b3c79631c66a` |
| [Sew-20](../../drafts/g20/sew.tex) | `drafts/g20/sew.tex` | `48e9940408d9fa1602ab9164539c82c4fd2f5d887eaf9f5d366be2e425ec28e2` |


[P4-GR27](algebra.md) adds the explicit family of signed comparisons between the different orders of contracting intervening identity bimodules. This is a supplementary calculation for P6, including the unrestricted intermediate index of `cl:continue`.

As of C10, D3, G7, T3, L2, P6 and W5 the objections in this scope have the resolutions described above. The evidence concerns the indicated proofs and their listed uses. The longer path approach in P4-GR05–09 remains a working alternative with the stated restrictions. A check that cannot be inferred from these notes alone is whether a later manuscript assembly contains exactly these versions. Use the file anchors and recheck any changed passages.


### P4-GR28. Check of the assembled fifth revision

I compared the assembled [A5](../../drafts/a5/pl4.tex), SHA-256 `7e850572fcba84e2a3f39ab76986d6440b357953cf722a14891932bb8d67b30e`, with the module texts used here. Ignoring trailing blank space at the end of each separate source, the following passages are the same texts. The arithmetic convention N1 occupies 279–473. C10 is 2948–4672, D3 is 4675–5422, T3 is 5425–6255, G7 is 6258–7366, L2 is 7369–7631 and P6 is 7634–8611. W5 is 9058–9736, S4 is 9739–10863 and the planar module of A0 is 12100–12800. The graph, handle, relative, charge, cable, page, polygon, sewing and assembly passages use the anchored versions Graphs, Handles, Relative, Charge, Cable, Page, Polygon-20, Sew-20 and Assembly respectively. The two changed consumer versions from P4-GR23 are covered by P4-GR26. The checks in the notes thus apply to the corresponding passages in A5. For the Fubini comparison, the order used there is the strict-rank calculation followed by the two independent string resolutions. For the cap it is the torsor calculation on resolved indices, with the separate loop rule in the closed case. Both application orders are material.

The findings in this directory are scoped to the chain models, the indicated geometric comparison interfaces and the listed applications. They do not certify the rest of A5, or imply a formal verification of the paper. All paths in this index are relative to the research handoff.


### P4-GR29–35. Lifted summands and both vacuum classes

[Following the two classes](survival.md), SHA-256 `5652148780703f06245427e79e102fa06e252a856f91b3fffb0703551455f02e`, checks the changes through A6 and the later carrier restrictions in A7. P4-GR29 covers the deck and retraction rules. P4-GR30–31 track units, both incidences of a comparison, and the pair-action signs at the page and cable. P4-GR32 gives the slot calculation on the full match bar, and P4-GR33 checks the comparison of the two paths before the last relative bar. P4-GR34 follows both vectors from the puncture through those operations. P4-GR35 verifies the revised finite basis and uniform slack calculation used in the product cut. The note includes three counterexamples to weaker abstract comparison principles and records exactly which hypotheses the applications use.

