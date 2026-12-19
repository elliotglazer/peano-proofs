# Reading index and source versions

Read the [application ledger](README.md) together with this index. The key in column two is the stable TeX label. The link locates the section by line. The third column indicates the corresponding primary working note where the label and file coincide. Derived sections, supplementary arguments and grouped applications are identified in the ledger. The final column is an aid to navigating explicit references between the listed labels. Implicit dependencies and individual results of the appendices are discussed in the ledger.

| Section | TeX key | Corresponding note | Cross-references |
|---|---|---|---|
| 1 | [intro](Binary.tex#L83-L184) | see ledger | tests |
| 2 | [tests](Binary.tex#L185-L418) | see ledger | — |
| 3 | [groups](Binary.tex#L419-L779) | see ledger | c03, r01 |
| 4 | [BWidth](Binary.tex#L780-L905) | [source](../../B8/Width.md) | — |
| 5 | [BHigherCenter](Binary.tex#L906-L1022) | [source](../../B8/HigherCenter.md) | BWidth, r01 |
| 6 | [BCenterFour](Binary.tex#L1023-L1091) | [source](../../B8/CenterFour.md) | BWidth, BHigherCenter |
| 7 | [BFusion](Binary.tex#L1092-L1144) | [source](../../B8/Fusion.md) | r01 |
| 8 | [BMutual](Binary.tex#L1145-L1208) | [source](../../B8/Mutual.md) | BWidth, BFusion |
| 9 | [BSaturated](Binary.tex#L1209-L1281) | [source](../../B8/Saturated.md) | BWidth |
| 10 | [BWeakClosure](Binary.tex#L1282-L1379) | [source](../../B8/WeakClosure.md) | BFusion, BSaturated |
| 11 | [BUnitary](Binary.tex#L1380-L1524) | [source](../../B8/Unitary.md) | BWidth, BFusion, BSaturated, BWeakClosure |
| 12 | [BNonclosed](Binary.tex#L1525-L1608) | [source](../../B8/Nonclosed.md) | BWidth, BMutual, BSaturated, BUnitary |
| 13 | [BParity](Binary.tex#L1609-L1680) | [source](../../B8/Parity.md) | BWidth, BFusion, BNonclosed |
| 14 | [BGeometry](Binary.tex#L1681-L1757) | [source](../../B8/Geometry.md) | BWidth, BFusion, BWeakClosure, BNonclosed, BParity |
| 15 | [BFourSpace](Binary.tex#L1758-L1839) | [source](../../B8/FourSpace.md) | BWidth, BFusion, BWeakClosure, BNonclosed, BGeometry |
| 16 | [BGolay](Binary.tex#L1840-L1933) | [source](../../B8/Golay.md) | BGeometry, BFourSpace |
| 17 | [BSplit](Binary.tex#L1934-L2001) | [source](../../B8/Split.md) | BGeometry, BFourSpace, BGolay |
| 18 | [BFrames](Binary.tex#L2002-L2053) | [source](../../B8/Frames.md) | BUnitary, BParity, BGeometry, BFourSpace, BGolay, BSplit |
| 19 | [BAmalgam](Binary.tex#L2054-L2105) | [source](../../B8/Amalgam.md) | BGeometry, BFourSpace, BFrames |
| 20 | [BCo1Model](Binary.tex#L2106-L2291) | [source](../../B8/Co1Model.md) | tests, BWidth |
| 21 | [BRecognition](Binary.tex#L2292-L2455) | [source](../../B8/Recognition.md) | tests, BGeometry, BGolay, BSplit, BFrames, BAmalgam, BCo1Model |
| 22 | [TSigned](Binary.tex#L2456-L2492) | see ledger | tests, BCo1Model, BRecognition |
| 23 | [BWeakUnitary](Binary.tex#L2493-L2671) | [source](../../B8/WeakUnitary.md) | BWidth, BFusion, BUnitary |
| 24 | [BUnitRanks](Binary.tex#L2672-L2704) | [source](../../B8/UnitRanks.md) | BWeakUnitary |
| 25 | [BUnitGraph](Binary.tex#L2705-L2825) | [source](../../B8/UnitGraph.md) | BFusion, BUnitary, BWeakUnitary, BUnitRanks |
| 26 | [HSeven](Binary.tex#L2826-L2898) | [source](../../HighRank/large/Seven.md) | — |
| 27 | [HCommuting](Binary.tex#L2899-L3016) | [source](../../HighRank/large/Commuting.md) | BWidth, BMutual, HSeven |
| 28 | [HTensor](Binary.tex#L3017-L3114) | [source](../../HighRank/large/Tensor.md) | BMutual, HCommuting |
| 29 | [TOppositePairs](Binary.tex#L3115-L3170) | [source](../../Work/T27/OppositePairs.md) | groups, HTensor |
| 30 | [BOrthogonal](Binary.tex#L3171-L3242) | [source](../../B8/Orthogonal.md) | BWidth, BFusion, BMutual, BGeometry |
| 31 | [HNatural](Binary.tex#L3243-L3317) | [source](../../HighRank/large/Natural.md) | BFusion, BMutual, TOppositePairs, BOrthogonal |
| 32 | [HPure](Binary.tex#L3318-L3407) | [source](../../HighRank/large/Pure.md) | BWidth, HTensor, TOppositePairs |
| 33 | [HOverlap](Binary.tex#L3408-L3417) | [source](../../HighRank/large/Overlap.md) | TOppositePairs, HPure |
| 34 | [HShared](Binary.tex#L3418-L3537) | [source](../../HighRank/large/Shared.md) | HTensor, TOppositePairs |
| 35 | [HLift](Binary.tex#L3538-L3607) | [source](../../HighRank/large/Lift.md) | HTensor, TOppositePairs, HPure, HOverlap, HShared |
| 36 | [HLagrangian](Binary.tex#L3608-L3685) | [source](../../HighRank/large/Lagrangian.md) | HShared, HLift |
| 37 | [HLinearExclusion](Binary.tex#L3686-L3785) | [source](../../HighRank/large/LinearExclusion.md) | HTensor, HShared, HLift, HLagrangian |
| 38 | [HFull](Binary.tex#L3786-L3857) | [source](../../HighRank/large/Full.md) | HOverlap, HShared |
| 39 | [HTensorProduct](Binary.tex#L3858-L3946) | [source](../../HighRank/large/TensorProduct.md) | HTensor, TOppositePairs, HShared, HFull |
| 40 | [HPolar](Binary.tex#L3947-L4068) | [source](../../HighRank/large/Polar.md) | HTensor, TOppositePairs, HShared, HFull, HTensorProduct |
| 41 | [HOrthogonalClosure](Binary.tex#L4069-L4197) | [source](../../HighRank/large/OrthogonalClosure.md) | BMutual, HTensorProduct, HPolar |
| 42 | [HSpinModels](Binary.tex#L4198-L4283) | [source](../../HighRank/large/SpinModels.md) | HShared |
| 43 | [HClifford](Binary.tex#L4284-L4450) | [source](../../HighRank/large/Clifford.md) | HShared, HFull |
| 44 | [HSymplectic](Binary.tex#L4451-L4492) | [source](../../HighRank/large/Symplectic.md) | HTensor, HShared, HClifford |
| 45 | [HMovement](Binary.tex#L4493-L4602) | [source](../../HighRank/large/Movement.md) | BWidth, HPure, HShared, HFull, HClifford, HPureSpinors, r01 |
| 46 | [HGrid](Binary.tex#L4603-L4730) | [source](../../HighRank/large/Grid.md) | HTensor, HPure, HOverlap, HShared, HClifford, HMovement |
| 47 | [HLabels](Binary.tex#L4731-L4833) | [source](../../HighRank/large/Labels.md) | HTensor, HOverlap, HShared, HFull, HMovement, HGrid, HGridSix, HGridRank, r01 |
| 48 | [HGridSix](Binary.tex#L4834-L4955) | [source](../../HighRank/large/GridSix.md) | HTensor, HShared, HClifford, HSymplectic, HMovement, HGrid, HLabels, HGridRank |
| 49 | [HGridRank](Binary.tex#L4956-L5060) | [source](../../HighRank/large/GridRank.md) | BWidth, HTensor, HShared, HFull, HGrid, HLabels, HGridSix |
| 50 | [HPureSpinors](Binary.tex#L5061-L5179) | [source](../../HighRank/large/PureSpinors.md) | HClifford, HMovement |
| 51 | [HSharedCentralizer](Binary.tex#L5180-L5245) | [source](../../HighRank/large/SharedCentralizer.md) | HShared, HClifford, HMovement, HPureSpinors |
| 52 | [HSocle](Binary.tex#L5246-L5371) | [source](../../HighRank/large/Socle.md) | BWidth, TOppositePairs, HSpinModels, HClifford, HMovement, HPureSpinors, HSharedCentralizer, c03 |
| 53 | [HTwelve](Binary.tex#L5372-L5476) | [source](../../HighRank/large/Twelve.md) | HTensor, TOppositePairs, HShared, HClifford, HMovement, HPureSpinors, HSharedCentralizer |
| 54 | [HWidth28Point](Binary.tex#L5477-L5573) | [source](../../HighRank/large/Width28Point.md) | HClifford, HMovement, HPureSpinors, HSharedCentralizer, HTwelve |
| 55 | [HSixteen](Binary.tex#L5574-L5701) | [source](../../HighRank/large/Sixteen.md) | HTensor, TOppositePairs, HPure, HShared, HClifford, HMovement, HPureSpinors, HSharedCentralizer, HSocle, HTwelve, HWidth28Point |
| 56 | [HGrassmann](Binary.tex#L5702-L5773) | [source](../../HighRank/large/Grassmann.md) | HPure, HClifford, HPureSpinors, HSharedCentralizer, HSocle, HSixteen |
| 57 | [HTen](Binary.tex#L5774-L5882) | [source](../../HighRank/large/Ten.md) | TOppositePairs, HShared, HClifford, HMovement, HPureSpinors, HSharedCentralizer, HSocle, HTwelve, HWidth28Point, HSixteen, HGrassmann |
| 58 | [HCayley](Binary.tex#L5883-L6024) | [source](../../HighRank/large/Cayley.md) | HTensor, HShared, HSpinModels, HClifford, HSharedCentralizer, HSocle, HWidth28Point |
| 59 | [HTenOrbit](Binary.tex#L6025-L6060) | [source](../../HighRank/large/TenOrbit.md) | HTensor, HLift, HMovement, HTen, HCayley |
| 60 | [HHalfSpin](Binary.tex#L6061-L6078) | [source](../../HighRank/large/HalfSpin.md) | HTensor, HLift, HMovement, HGrassmann, HTenOrbit |
| 61 | [HCubicOrbit](Binary.tex#L6079-L6137) | [source](../../HighRank/large/CubicOrbit.md) | HTensor, HLift, HMovement, HSocle, HWidth28Point, HCayley |
| 62 | [TCharts](Binary.tex#L6138-L6268) | [source](../../Work/T27/Charts.md) | HTensor, HClifford, HMovement, HCayley, HCubicOrbit |
| 63 | [HTenLayer](Binary.tex#L6269-L6327) | [source](../../HighRank/large/TenLayer.md) | HTensor, TCharts |
| 64 | [HSpinLayer](Binary.tex#L6328-L6353) | see ledger | HTensor, HSpinModels, HGrassmann, HHalfSpin, TCharts |
| 65 | [HFreudenthal](Binary.tex#L6354-L6379) | [source](../../HighRank/large/Freudenthal.md) | HCayley, TCharts |
| 66 | [HTenFusion](Binary.tex#L6380-L6483) | [source](../../HighRank/large/TenFusion.md) | BMutual, HTen, HTenOrbit, HTenLayer |
| 67 | [HCubicFusion](Binary.tex#L6484-L6560) | [source](../../HighRank/large/CubicFusion.md) | TCharts, HFreudenthal, cells |
| 68 | [TFusion](Binary.tex#L6561-L6684) | [source](../../Work/T27/Fusion.md) | BMutual, HSpinModels, TCharts, HSpinLayer, HTenFusion, HCubicFusion |
| 69 | [TLifts](Binary.tex#L6685-L6831) | [source](../../Work/T27/Lifts.md) | HCommuting, HLift, HGrassmann, HTen, HCayley, TCharts, HTenLayer, HFreudenthal, HCubicFusion, TFusion |
| 70 | [HTransitions](Binary.tex#L6832-L6876) | [source](../../HighRank/large/Transitions.md) | BFusion, HTensor, TCharts, HCubicFusion, TLifts |
| 71 | [cells](Binary.tex#L6877-L7028) | see ledger | HCayley, HFreudenthal, HCubicFusion, TExceptionalClosure |
| 72 | [TExceptionalClosure](Binary.tex#L7029-L7122) | [source](../../Work/T27/ExceptionalClosure.md) | tests, HCayley, TCharts, HTenLayer, HSpinLayer, HFreudenthal, HCubicFusion, TLifts, HTransitions, cells |
| 73 | [finish](Binary.tex#L7123-L7130) | see ledger | BWidth, BHigherCenter, BCenterFour, BRecognition, TExceptionalClosure |
| A | [c03](Binary.tex#L7131-L8237) | see ledger | — |
| B | [e01](Binary.tex#L8238-L8631) | see ledger | c03 |
| C | [r01](Binary.tex#L8632-L9314) | see ledger | c03, e01 |

## File bindings

The hashes below are SHA-256 on UTF-8 bytes with LF. Paths start in the project analysis directory containing PLAN-30.md. The manifest under Work/T27 binds the earlier proof and replay inputs. The versioned release supplies the finite target specification. These local copies were read solely as mathematical sources or as fixed numerical data. The inputs of the earlier computation have their own provenance in [Replay](../T27/Replay.md).

~~~text
5fa688dbc613ec707a868e1eac2103eddf3404f27fa057c6e906af57262eb594  ../../releases/cfsg-v2.0.0/cfsg.tex
a1f7c567882a5c12b0c8b254826e3c404803568c0b234e54c12ea8840f129c49  B8/Amalgam.md
b3e8af014b607b6ec856868cc56fae433a3b1d07b60c99be1e0289524944c451  B8/CenterFour.md
8d9c58ef36aa89a20afc96951c50d2abd04d7bd7b8bf053323cae021fcb0c88c  B8/co1.json
30170eff123b813b3c5183f0983e5aca53e8e3f03e06373f73726a24438ed692  B8/co1_checks.mjs
cd9324a224dcac9d5359e9ef6fd42828665724b4c2c5eda1d147a24def315bb9  B8/Co1Model.md
3492215b795f92cf9d02f8fddd2143fa1cc89299b77e8b1067d80a8c59bf1883  B8/FourSpace.md
78ef3d878a926a4fc3787ada11587e5d53756c5d6b39fe4a0c2d47bebdc007c8  B8/frame_checks.mjs
2e8c30b4a42636b9d6728e2dd8f2166137fe93a7ba052be0f9ba6c00978bac26  B8/Frames.md
42c93e2692939c4878ad1abf569fcc82fb0d3ebfa451a851a52588fcd51b938e  B8/Fusion.md
e9a8d6d0c4c64eeb5631a7b877c16aa1c85da220d51291126fc512da63425136  B8/Geometry.md
fb917086a5afae0b67bac9595ffd2b9ea590994488704cd5a3b12d2233192b88  B8/Golay.md
665bd910b72fec92c4d1d53b808976b24ffcc02332cc8364601e0e839b1168f4  B8/HigherCenter.md
03dfbf59e4e2c004a06dedcabdfe43f4d724ebfc7acb5b812908f3b3bf39b385  B8/Mutual.md
b019b191f23b0d15e299c406e3571fac1468d3ebb188127b01caf84d514244a0  B8/Nonclosed.md
ad959361d5f68f0f083c278296e6195fd87d2c1cff2a8d3f6f76663cd25724e8  B8/Orthogonal.md
0b55bb68e5be1ec43bf80010571987e2a37da40e0a4303a69ca50a6718b7febd  B8/Parity.md
dc63706303430e0bf1444c537a96ef97f55d932f4adc787c443213b18a1c713d  B8/Recognition.md
86975000bd092df4e757483a271c941f2abb985c85c1b3ff37e06c11dbb4c234  B8/Saturated.md
94dcb8dd7d88bf36b334e00b7d8d33c147aaf290a580ef26d73eb29b29215750  B8/Split.md
1687f19e6e50aa1e9fbc93e84a17ee135f991427f933f172371034be795ef054  B8/Unitary.md
e39909db522a36393bef6ad79443eac7850ed06618f33072fa9e33cd8532b79d  B8/unitary_checks.py
bf6a4f478499811f79be2a1aced7dede10e8fe06c46dbeb77f298cf4c8ec9fde  B8/UnitGraph.md
1040bc2236fdddc61923c049e050026bf4e91d0b3f235b2d5665349ec38ecfcd  B8/UnitRanks.md
1128e9eff3ea7e44f9fcd8aa3866d3856a745c17a7c49cb5fa9fd9988da4250e  B8/weak_unitary_checks.py
458862975f50ecc1d55bc2cba85d8029d5c86ab5df55601e9d4982a0462e58d1  B8/WeakClosure.md
a9887f07f3e8b501416e13893a21b64d83f748e7fce3471eb9761d511e48dedb  B8/WeakUnitary.md
46d9f793113b899e4c72869a5f1097610de848936b49d8706e80fba810ed419a  B8/Width.md
50a1202766836562ff36aa4a0f02cfe512f995368761f971d8e4f06189fd40d3  Embedding/01-reduction.tex
b2778cb5497781dfb73316c3a8cdc9fd5bf4d62893d35baeb99b3b7d880424c6  HighRank/large/Cayley.md
dd554594aaecac03798982a117ae5343ad077e5287055f8080bd1db89cf17b8e  HighRank/large/Clifford.md
7106f743fdd317405f3f3a379d24625885a628dfc0a168dda0b083f63f71ab8b  HighRank/large/Commuting.md
da8d9e03dbf8e56439d7b9778e6c51bd57ba5e15221a4251fd8961e1c1abda2c  HighRank/large/CubicFusion.md
ead1b34fd3d207b6546fae372ec8e4865b8af8171e41e02b9b6a012e4e8cbfb4  HighRank/large/CubicOrbit.md
700035a1f18902ba9c134a1840a1f98d1168b317c2eaf394f9e3e35dae9b28f5  HighRank/large/CubicPairs.md
45d19eb51c94dcce3bf2ccb1c3fc66ed9b6a347d754f53004f2d3d1e03538316  HighRank/large/E6Matrices.md
f256dfac89d405b4ac0445648ee0ee53a7384368ade7d86622df925c71e7f456  HighRank/large/E7Closure.md
f90662ce50d463254d4ffedea735f02ae86959af61d3ce97b590f69fbf549321  HighRank/large/Freudenthal.md
b1a809d8e1b340c2db03a0db4e9d5e5313a4e14a75bf0ff29d6ce10ab648208e  HighRank/large/Full.md
4da3686cf73195f54acdb8dabbd84a6b90c9a4978b00ecd0689645f5eac87be8  HighRank/large/Grassmann.md
2abeb6da1499bb453d8ab705dfbbf4897f1ea88db8aae6b9be5cb557f7798261  HighRank/large/Grid.md
d8ae2a0c6efcf9e6fdac6789b4b622493eab5c6b9d80aa2c949dd535a3acdb87  HighRank/large/GridRank.md
b7727a98189036939be63410690523a56bdc4d30b2b15457279de4715454f898  HighRank/large/GridSix.md
ae6a09e5c95d6b519225ac2021b9f63e2f0fb0482db8a5e28c471908ab7cc62a  HighRank/large/HalfSpin.md
d6e70a293321090c3165c6fe5ac3d2755c2cf2175f87cc391663c0dc8a1818c0  HighRank/large/Labels.md
cb3921c322698d85572de7e28ff09d10de1778f0b05939e8d670dccd3c78312b  HighRank/large/Lagrangian.md
834fe00e82209b792c4664d2ef86c51452ce163eaabfc1d57e8b6a602ccdb6b0  HighRank/large/Lift.md
c34a40df140033f228f3c5eccb7fb423495965f4a9015360d8be275500641d77  HighRank/large/LinearExclusion.md
4f44b5e8ca85d0508ce4b52ef98a51be3aea64b3188b2a48388674f28cfd5b91  HighRank/large/Movement.md
7deab251b6fc97913450334ff5922b367e125ffa267621ba3095971c35b997df  HighRank/large/Natural.md
cf8212922ff954b62c7ca8ffcc78bc42162dfba7854b1c9657f38a61b6196c43  HighRank/large/OrthogonalClosure.md
5cede17b5aff9c00c21f7914286b542a3b481302408f816b0875f90d88527354  HighRank/large/Polar.md
352294d863bdc9c4b89a395f7c97f8b2253e77946943260d851202e6fdf7de14  HighRank/large/Pure.md
c7484b3ad9e8fd79d4aaab6a32807c5a5d5d524a7ec8b8a48770f6d6576bbe82  HighRank/large/PureSpinors.md
6da127e81a68758e3dc657c73f47d3bfa85b1b3b2b5a4547eb39478552ce1f1c  HighRank/large/RootPairs.md
5a332b4f05db8f92856cb4f3111ba097a6633a5aeab35f718a0c4e94a4b04e78  HighRank/large/Seven.md
ccc716c8b3c2bdedd37a114a0bff827866002e4d23887f385acece072417711e  HighRank/large/Shared.md
a9ab43dcc31b88a4f5b0e0ccfbc5bc9c05b6625c1584d23b89ff4054def7ba0b  HighRank/large/SharedCentralizer.md
9d3286450d13335cf527beea478f7f0fd4246852bd2939a3f5516b5454e69205  HighRank/large/Sixteen.md
b8add02f12c845a1a3c67353db7abfe19532ac3180656e17c133f76410cb43a3  HighRank/large/Socle.md
491ce9ee4e8f06cd261a9e4eb3d0d1e14844a5fd960bafd2d5c0ad2ba22a3568  HighRank/large/SpinModels.md
153f6cc6eaa47553ea0221e2f1fbb1f81abeffc502cc955f540f01063fef1603  HighRank/large/SpinPairs.md
7ac70af39a9656e75fdf39459056102e15002d612f420b733d83ac9642c796dd  HighRank/large/Symplectic.md
6a4e9feb5ce1efa7cb18bba8fcfe7ccc51ada704736515cd8e0fb2575d20b753  HighRank/large/Ten.md
cf788418f197810bfafcbe908978b4962962171bda519e6d3fe8b44e8b37cf63  HighRank/large/TenFusion.md
3d9015d60d806f21f2bffc41f1491c1a18702ff7fed9478fe6e9a95837f3d638  HighRank/large/TenLayer.md
97b1869835e96628fed80f0fa7bc9eae7b3f99f6bfdb69da76a34bf14791ee58  HighRank/large/TenOrbit.md
d1235adef861c13082f1a0695bf2b76f9968b3e88b56b2cbba7efe51dfdcd272  HighRank/large/Tensor.md
e2839ee8f9e47c17162051711ff0099825c58c87de44b293f3068b4c3fb5c461  HighRank/large/TensorProduct.md
2f487cabcaf68ad69b9519544a938e3a277424239fadfbabe857d1019498f5ec  HighRank/large/Twelve.md
98cf54fca6f2f7185e4231395bc062614e81f2d2bec916f28010ebfea4bdf1c5  HighRank/large/Width28Point.md
4f5268f324e12a02df15ea31e16e3b484b4f4f865d2684f58626c2597b009b25  HighRank/outer/RootMatrices.md
53e98209cf47b509081805a3c7ba1e65a77c2ddece77db70148bbf7785ee3c79  OddOrder/02-solvable.tex
d08045bb2d0c4f493bf8192914cf39912f126abcee23fae2996b2b1e4f19009d  OddOrder/03-characters.tex
12ef60ab16768a323bff7cd1578b16028590da901523dbb58b363887f779a44e  RankTwo/01-isolation.tex
49deba8cdf3efdaafbc7f5da4c3053b41745c6ae8dbeac0a8806197c4fb5d198  Shared/catalogue_data/words.json
94cdd47ec431b2f13ea3e249a3f2f641c1bb04d41ba98bc760439f341663b910  Work/Binary/Binary.tex
ff5721714023462573553da768d7513ff68e4745fe33a4602af2e3b007509fcc  Work/Binary/check_article.py
b7f0aa5e6fb05aa10b2d56e07d71fe99cbd26ad0430447d5f0d4c7be7937fad1  Work/T27/Charts.md
969dedaf84845deb5b2e490a3f2fae36d887bf9918768f65309bbeeab8d6ade7  Work/T27/Conway.md
8212ddee3fe706343cf1ddb4a493fa120447d01c869e44dda90f501918a5b7ac  Work/T27/ExceptionalClosure.md
8abcff40dfc00e48e66b6f124ad2d3895c4c952bf263d8627f01e1de87d80e94  Work/T27/ExceptionalPoints.md
62d6719138c8819844b702db9c55131e541c3988bdbf8eab994fdd687676d97a  Work/T27/Fusion.md
06ea29f277c169556826b3bcc58c3d989f03247982d06a638125df43804f1f33  Work/T27/Lifts.md
8c286afbee893a269bf173d286cd114b136f83bfa981d341f2df8ad068dcbca7  Work/T27/OppositePairs.md
aa3f9f7e73dd3d0d0348f19f5637702179d91b1785a3ea0e17805298ff71e5fc  Work/T27/Orthogonal.md
45ca3c908bf60dd7e92d9cf4314b9540855bf8bdfd775ed5b93b3fcbdf978d7d  Work/T27/ProofHashes.txt
729e3eb3df7bee9aec541b0e1ffd07a1501abd7d3d3737f8563ee64f837cffd8  Work/T27/SharedSelection.md
86b4d297e9268c48d5256b67a75b890938ab791fbd7535cb45097a2930ffb736  Work/T27/Weak.md
~~~

## Correction for the classification transfer, 19 December 2026

The preceding bindings refer to the first assembly. For the revised application replace the entry on line 165 by the next one. The other 88 inputs agree with the [recheck of the quotient](../Transfer/T27/Edition.md#L145-L170). The earlier reading and its hashes are preserved in the [first text](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/verification/public/transfer/earlier/R100/research/cfsg-transfer/Work/Binary/Binary.tex#L886).

~~~text
213d2bc83549e53dd246f33e8fabe501c5e536fccb75fd086e585dd8c1778e7d  Work/Binary/Binary.tex
22475c5d3902e6a6318c9b3ba03110a23798b40ce8269c242f2a9e5a5baa6731  Work/Papers/binary.pdf
~~~
