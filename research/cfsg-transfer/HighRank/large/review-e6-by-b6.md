# Width ten, second read of fusion, complements and recognition

18 December 2026. I checked [TenFusion](TenFusion.md), [RootPairs](RootPairs.md) and [E6Closure](E6Closure.md), also the comparisons in [Transitions](Transitions.md) and [E6Matrices](E6Matrices.md). Result: the two matrix identifications follow on the stated rows of Bridge with the cited local and matrix inputs. I found no need to change a mathematical conclusion. Below are the tests and two interface clarifications sent to the author. This read assumes the preceding construction of the width-ten rows and the general matrix saturation and cell calculations. It does not independently prove or certify those larger steps.

## 1. Centralizer fusion

* On extension of the binary form, the Hermitian coordinate conjugation is a correlation, since it acts by transposition on the two Hermitian matrix spaces. The determinant normalization for a block $g$ is valid as $(\overline{\det g})^{-1}=\det g$ in $\mathbf F_4^\times$. In particular the outer involution has to be tested on the exterior cube with this linear correlation. A test on the semilinear six-space for fixed binary rank would not suffice.
* I recomputed the rank-one-loss test in TenFusion §2. For correlations at ranks one and two the relevant dimensions are $10-6=4$ and $4-2=2$. At rank three the transpose relative to a symmetric form has fixed dimension at most six in the nine-space, so already loses two from the trace-zero part. For linear involutions the exchange of a Jordan pair gives rank three on the indicated five-space exterior tests. At rank two the symmetric matrix variables give full two-coordinate projections if either adjacent off-diagonal block is nonzero. Testing the scalar condition on the last block uses the symmetric off-diagonal sum as well as both diagonal generators. At rank three the additional fixed four-term product has three top terms from the first three monomials, canceled by the last. Its single-$f$ outputs kill every off-diagonal coefficient and equate the diagonal entries when they vanish. A nonscalar block therefore gives a difference independent of the nonzero trace functional. Self-adjointness then leaves exactly $\lambda=1$ also in minus type.
* In §3 the second functional descends only when trivial on the first central generator. After elimination the Hermitian test is two binary equations on six coordinates, of total degree at most four. The common zero at the origin cannot be the sole one by parity. If both images are nonlinear, the isotropic plane with alternating quotient supplies three fixed points on a binary line, which suffices for the one remaining functional.
* In (5) the intersection Sylow subgroup contains each of the two fixed roots since the first centralizes the initial root and the second centralizes the first. The intersection with $Q_z$ is normalized by this Sylow subgroup and is a 2-group. Hence the displayed equality and the one-dimension loss use the same two central roots. In the next step $S\le O_2(N_G(S))$ and the reverse inclusion is proved by the two stabilizers. Characteristic two type is used for this actual normalizer. The argument forcing one involution class in a proper strongly embedded stabilizer can compare each involution to the same root of the other component. The rank-two residues are singular but are absent from the root orbit.

## 2. Opposite pairs and the lifts

* For fixed $y,z$ the orders in RootPairs §1 have binary exponents $20,20,11,29$ for $A,B,K,R$. The two sets of $2^{10}$ choices use regularity at the vector level and two independent toggles. The stabilizer has order $2^9$ in $R$ and maps bijectively to $K/T$. The cube acts trivially on the quotient $C/R$ before its order is known. The fixed-vector calculations then put it in $T$ and the three-cycle kills it. This avoids assuming the order-three conclusion in the argument for it.
* The point stabilizer injection uses both opposite fixed vectors at $y$, then $Q_x\cap Q_y\cap Q_z=\langle y\rangle$. For the full centralizer, neither lift of $p$ centralizes $d$. In particular $(yxd)^3=1$ by multiplying all three nonzero toggles of $T$. The dimension-two intersection graph used to show primitivity is connected also in minus type, since a single paired coordinate interchange and the Hermitian shears stay in the special unitary group.
* The common nine-space has the same rank-one residues on the two sides. Each of its nonzero residues has four lifts, toggled by the two independent central involutions. The evaluation counts $16,24,28$ or $16,8,12$ distinguish the three dual ranks. The parameter of $x$ is nonzero since it pairs nontrivially with $z$, hence rank one by TenOrbit. This gives actual transvections. Their product fixes exactly dimensions $4+4$ on the extended exterior cube. Odd averaging yields a nonsingular binary fixed space.
* In §4 the use of [Lift §1 (1)](Lift.md) is valid independently of the all-linear hypothesis of that document. The common shear group projects into the annihilator, the rank formula gives equality by incidence alone, and the reverse annihilator follows by duality. In the chosen coordinates this gives the five-space of the first row and column and hence the four-space modulo $e_{11}$. In plus type read “independent copies of $\mathrm{GL}_2(2)$” in place of “linear two-groups”. Their order is six. In minus type the action of $\mathrm{SL}_2(4)$ and its binary dual both have no nonzero fixed vector. Thus the possible lift functional vanishes on the whole eight-space by subspace and quotient. In §5 the odd-order lift centralizes $g$ by Sylow conjugacy in $Q_a\langle g\rangle$, then centralizes $x$ since the only possible difference is $a$. This is stronger than acting trivially on the quotient.
* For the transition formula, right conjugation in the abstract group gives left action on the next vector when moving the complementary factors to the right in a collected product. Their product vanishes in the complement by trivial intersection. This verifies Transitions (5) also when the model complement has a central kernel on the vector space. The additional *actual* commutation for $p\in X_q$ is used separately in (6).

## 3. Matrix comparison and the two implications

The coordinates in [v2](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/releases/cfsg-v2.0.0/cfsg.tex#L4198-L4244), blob 6311a9ddc06b9867b034c2b12fb5ad503ca5a1cc, give the chain in order $0,2,3,4,5$ with node $1$ attached at $3$. The reversal exchanges $0,5$ and $2,4$. In characteristic two the doubled sign disappears while the exchange of summands remains. The fixed coordinates therefore use $c,c^2$ for every pair, contributing two binary coordinates. The plus radical has twenty binary degree-one coordinates and one degree-two coordinate in either index. On complementary triples the commutator has parameter given by exterior multiplication. For one common index the mixed commutator is a chain root with precisely the evaluation parameter, and for two or three common indices the actual letters commute.

The nonchain simple letter at $456$ and the negative one at $123$ are fixed singletons. A positive letter outside that simple group centralizes the highest letter and the $123$ positive letter. The negative check uses $456$ instead and lower triangular substitutions. Thus the transition is applied inside the required parabolic even for two-root orbits. E6Closure (5) has both sides equal to the matrix with successive rows $(c,1),(1,0)$ in a rank-one factor, with the conjugated parameter in its mate. The paired Weyl representatives have no new relation kernel since the second component of such a relation centralizes every image generator. Disjointness is needed only in the matrix group, then injectivity of the first projection follows from the triangular graph. A negative root cannot map into the image of that graph, by $Q_d\cap M_x=1$ in negative degree and the nonzero lower entries modulo scalars in degree zero. The centralizer lifts since the remaining kernel is in the odd torus. The early part of FixedCells used here is independent of its later simplicity hypothesis as required.

For clarity in invoking the **conjunction** in [WidthTenE6Case](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Yardstones/M3aba7dc4b8a8/Definitions.lean#L93-L100), blob 67ef85330f37c003401b361523385af4bd2c9783, the following two short checks can be included.

1. $F^*(M_x)=Q_x$. An odd normal subgroup centralizes $Q_x$ and is trivial. For a subnormal quasisimple subgroup $J$ of defect $h$, the iterated commutator of $Q_x$ with $h$ copies of $J$ lies in $Q_x\cap J$ by descending a subnormal chain. This is central in $J$, as $J/Z(J)$ is nonabelian simple. One more commutator vanishes. Perfection removes the steps in reverse, since if $[A,J,J]=1$, then $[a,-]$ on $J$ takes values in a subgroup of the 2-group fixed by $J$, forcing $[A,J]=1$ by perfection. Thus $J$ would centralize $Q_x$, impossible.
2. $\mathrm{PSL}_6(2)$ contains an order-31 element by multiplication on the binary five-space with one fixed complement. The projective special unitary group does not. A lift of an order-31 element has a power of order 31, since the scalar kernel has order three. Any eigenvalue of order 31 of that power would give all ten members of its orbit under $\lambda\mapsto\lambda^{-2}$ by inverse adjoint reciprocity, impossible in dimension six. Thus on either row the other antecedent cannot also hold.

The index uses $q=2$ even in the doubled row and the derived group before the central quotient, as in [v2](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/releases/cfsg-v2.0.0/cfsg.tex#L471-L497). The maps just verified suffice for that output. This review does not assert an independent Lean theorem or a classification of inputs outside these two rows.

## Versions

SHA-256 of the reviewed files and surrounding inputs, with the last three files under the sibling outer directory. No program or external numerical database is used.

```
TenFusion.md CF788418F197810BFAFCBE908978B4962962171BDA519E6D3FE8B44E8B37CF63
RootPairs.md 6DA127E81A68758E3DC657C73F47D3BFA85B1B3B2B5A4547EB39478552CE1F1C
E6Closure.md 0F13465A0C8622C6AD7ECDFCEB9A38CB58226F723A132AFC640DDA6DA591D92A
E6Matrices.md 45D19EB51C94DCCE3BF2CCB1C3FC66ED9B6A347D754F53004F2D3D1E03538316
Ten.md 6A4E9FEB5CE1EFA7CB18BBA8FCFE7CCC51ADA704736515CD8E0FB2575D20B753
TenLayer.md 3D9015D60D806F21F2BFFC41F1491C1A18702FF7FED9478FE6E9A95837F3D638
TenOrbit.md 97B1869835E96628FED80F0FA7BC9EAE7B3F99F6BFDB69DA76A34BF14791EE58
Clifford.md DD554594AAECAC03798982A117AE5343AD077E5287055F8080BD1DB89CF17B8E
Bridge.md 6E3D3938235B8AB54F3F1F24244A77B18FDE3027A87DB55869E5CEA9F776802D
Transitions.md 6541BC0C6C1EFEC2442F247E5E457AE8EA366642D74FCDE3F597659966A641A9
Lift.md 834FE00E82209B792C4664D2EF86C51452CE163EAABFC1D57E8B6A602CCDB6B0
Commuting.md 7106F743FDD317405F3F3A379D24625885A628DFC0A168DDA0B083F63F71AB8B
Opposites.md 20D3A13D8146C4742283C7C11F1AABD79500E000F069178D387352A88DBD8D2A
Shears.md F2C348772D9EB7CE636F10A115E97D30BF13B76530C6E1477A55645558ED11A1
Tensor.md D1235ADEF861C13082F1A0695BF2B76F9968B3E88B56B2CBBA7EFE51DFDCD272
Socle.md B8ADD02F12C845A1A3C67353DB7ABFE19532AC3180656E17C133F76410CB43A3
OrthogonalClosure.md CF8212922FF954B62C7CA8FFCC78BC42162DFBA7854B1C9657F38A61B6196C43
RootMatrices.md 4F5268F324E12A02DF15EA31E16E3B484B4F4F865D2684F58626C2597B009B25
IntegralSaturation.md 29425CEA500588C7096BC4277D4D07915D3EF9D2FF77015D223C9B0A0C30B617
FixedCells.md F50C649BEA3354E777E5351FF74B1832357EF52818C17E2FA557DF7335C88ED7
```

**Recheck.** The revised E6Closure.md §6 at SHA-256 2239D124231ED084F245616EB1B06D185FA231F2CCBF5BD6B75E1494DE76AAC9 includes both interface checks. The product reversal in the commutator map there agrees with the conventions of Commuting. The 31-orbit and projective passage are correct.
