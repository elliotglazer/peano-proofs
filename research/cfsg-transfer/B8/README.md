# B8 · Larger even rank

**Status.** The proposed paper arguments [HigherCenter](HigherCenter.md) and [CenterFour](CenterFour.md) force the $\mathrm{GF}(2)$ witness to have extraspecial core of width at least four. [Recognition](Recognition.md) gives $C(G)$ with tag 3 and index 15 at width four, using the exact specified Conway presentation. At width $w\ge5$, [WeakUnitary](WeakUnitary.md), [UnitRanks](UnitRanks.md) and [UnitGraph](UnitGraph.md) give $C(G)$ with tag 2 and index $(1,w+1,2,1)$ whenever the central involution is weakly closed in its extraspecial core. [Blocks](Blocks.md) derives that action and the condition $3\nmid w+2$ from $e_3=w\ge5$ alone within the extraspecial witness case. Independently, [E7](E7.md) proves the requested automorphism step and four-group generation for the odd-characteristic adjoint $E_7$ model. The general classification conclusion under B8 in [v2 §§6 and 30](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/releases/cfsg-v2.0.0/cfsg.tex) remains open. No MM0 derivation or closed checker replay is claimed.

## Input and source

Throughout B8 the input is a finite nonabelian simple $G$ with $K_C(G)$, characteristic two type $\mathsf T(G)$ and $e(G)\ge4$. The first hypothesis concerns nonabelian simple quotients $U/V$ with $V\triangleleft U<G$. The second says $C_H(O_2(H))\le O_2(H)$ for each 2-local $H$. For odd primes $p$, let $e_p$ be the largest elementary abelian $p$-rank in a 2-local. Then $e(G)$ is the maximum of these and zero. The set $\beta$ consists of the odd prime divisors with $e_p\ge4$. Trial division and elementary tables suffice to select these primes since $p^4$ divides $|G|$ whenever $p\in\beta$.

The pinned [large-even assembly](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Assembly/LargeEven.lean#L2692-L2727) has four mathematical inputs. The [local definitions](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Assembly/GL83LocalCore.lean), [generated core](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Open/GeneratedCore.lean) and [marked Lie conditions](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Assembly/GL83LieDefs.lean) distinguish the following obligations.

| Assembly input | Paper progress | Remaining obligation |
|---|---|---|
| Reduction | The [B7 graph test](../B7/Graph.md) is available at every selected prime. | Derive the three alternatives under the displayed input. |
| Weak-core exclusion | [Fusion](Fusion.md) excludes the weak core at 3 when an extraspecial width-four witness is present. [Saturated](Saturated.md) extends the exclusion to every width $w=e_3\ge5$. [UnitGraph](UnitGraph.md) proves the whole group is the core at 3 in the natural unitary case. | In general find some $p\in\beta$ for which the weak core lies in no 2-local. |
| $\mathrm{GF}(2)$ recognition | The core is extraspecial of width at least four. [Recognition](Recognition.md) identifies the ambient group at equality. At larger widths [Blocks](Blocks.md) recognizes the group for $e_3=w$ and [UnitGraph](UnitGraph.md) covers natural unitary actions. [WeakUnitary](WeakUnitary.md) derives this action from weak closure. | Handle $e_3<w$ at larger widths when a second class member belongs to the core. |
| Standard-type recognition | [E7](E7.md) proves the odd-characteristic four-group assertions from the manuscript. | Supply marked-model and neighbor reductions and recognize the ambient simple group for every allowed configuration. |

For the last row retain the full source predicates. In particular $B$ is elementary of order $p^{e_p}$ in a 2-local, $1\ne x\in B$, $L$ is a component of $C_G(x)$ and every $p$-subgroup of $C_G(L)$ is cyclic. The marked split requirement includes normalization by $B$ and the indicated induced automorphisms. There is a $B$-normalized 2-group $T\le C_G(x)$ with $[T,B]\ne1$. The remaining clauses quantify over the specified neighbors and all standard subgroups, requiring the marked alternatives, the neighbor witness and odd orders of the given commutators. A four-group lemma alone does not produce these data or a witness for $C(G)$.

## Width-four result and dependency order

Assume an actual $\mathrm{GF}(2)$ witness $M,B$ in the sense of the pinned definitions. Thus $M$ is a maximal 2-local, $Q=O_2(M)$ is of symplectic type and $B\le M$ is elementary abelian of order $3^{e_3}$. For the following conclusion suppose in addition that $Q$ is extraspecial of order $2^9$. Then $Z(Q)=\langle z\rangle$ and the paper arguments give

* $M=C_G(z)$, $Q$ is the central product of four order-eight quaternion groups, $e=e_3=4$ and $\beta=\{3\}$.
* The weak core at 3 contains $M$ for a Sylow 3-subgroup through $B$ and lies in no 2-local.
* $M/Q=\Omega_8^+(2)$ on $Q/Z(Q)$. In particular $|M|=89\,181\,388\,800$.
* All 271 involutions in $Q$ are conjugate in $G$. For $t\in Q-\langle z\rangle$ of order two put $Q_t=O_2(C_G(t))$. Then $Q\cap Q_t=\langle z,t\rangle$.
* There is an elementary abelian $J$ of order $2^{11}$ with $C_G(J)=J$ and $N_G(J)=J\rtimes M_{24}$. The quotient is identified with the two specific permutations generating the pinned model. Its module is the extended binary Golay code modulo constants, with the 759 octads represented by $J\cap z^G$.
* $G$ is isomorphic to the pinned Conway matrix model and to the specified presentation. The proof lifts 44 relations using the incidence of class involutions and conjugates of $J$. An upper bound with the longest relation omitted handles the final step.

The arguments for these local conclusions do not use $K_C(G)$. The terms **weak core at 3** and **weak closure of $z$ in $Q$** denote different conditions. The sheet below records the proof order.

| File | Main assertion | Inputs |
|---|---|---|
| [Width](Width.md) | The generator bounds through dimension eight exclude the final candidate $7^4$. The width is at least four in the extraspecial case. | Finite elementary algebra, $\mathsf T(G)$, $e(G)\ge4$ and the witness |
| [HigherCenter](HigherCenter.md) | A characteristic subgroup with a cyclic center restricts every nonextraspecial possibility to exponent four and center of order four. | Width §1, the elementary three-point conjugation argument and [B3](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B3/ZStar.md) |
| [CenterFour](CenterFour.md) | A cyclic-root argument and two size contradictions exclude the remaining nonextraspecial case. | HigherCenter and the finite checks in [center_checks.py](center_checks.py) |
| [Tori](Tori.md) | The 11,200 orthogonal decompositions give five possible image rows and the weak-core intersection test. | Width, [tori.py](tori.py), [B7 graph theorem](../B7/Graph.md) for the core test |
| [Fusion](Fusion.md) | A rank-two 3-centralizer must occur at a second conjugate of $z$, excluding the weak core. | Tori, [B3 isolated-involution theorem](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B3/ZStar.md) |
| [WeakClosure](WeakClosure.md) | Under weak closure the whole family and both common-axis rows are impossible. | Tori, Fusion §§1,3–4, B3 |
| [Unitary](Unitary.md) | The two remaining weakly closed possibilities are impossible. The last one gives a 693-point action and an incompatible determinant. | WeakClosure, Fusion §§1–2 |
| [Nonclosed](Nonclosed.md) | Outside weak closure only the full decomposition family remains. Mutual membership forces the exact core intersection. | Unitary, Tori, Width |
| [Parity](Parity.md) | The rank parity characters agree on common fixing 2-elements. Transfer excludes the index-two extension. | Nonclosed, Fusion §1, Tori, Width |
| [Geometry](Geometry.md) | Two neighborhoods in the core-membership graph and a conditional action on 759 points. | Nonclosed, Parity |
| [FourSpace](FourSpace.md) | A normalizer acting transitively on 15 points forces the elementary centralizer and the 759-point action. | Geometry |
| [Golay](Golay.md) | A binary character calculation recovers the 276 pairs of 24 labels, the code and its exact automorphism group. | Geometry, FourSpace, [m24_checks.py](m24_checks.py) |
| [Split](Split.md) | A four-dimensional linear group lifts, and an odd-index coset sum splits the Mathieu normalizer. | FourSpace, Golay |
| [Frames](Frames.md) | There are 135 frames through each point, and three through each sextet. The point centralizer and a frame normalizer generate the ambient group. | Geometry, FourSpace, Golay, Split, Unitary §5 |
| [Amalgam](Amalgam.md) | A compatible identification of the point centralizers and sextet normalizers extends the identification of the two frame normalizers. | Frames and finite coset sums |
| [Co1Model](Co1Model.md) | The fixed 45-relator group is simple and has the exact matrix order and specified point centralizer. | Independent matrix and coset calculations in [co1_checks.mjs](co1_checks.mjs) with [co1.json](co1.json) |
| [Recognition](Recognition.md) | The local isomorphisms and explicit fillings of the short relations give the tag-3 certificate of index 15 in the ambient group. | Frames, Amalgam, Co1Model and [frame_checks.mjs](frame_checks.mjs) |
| [Certificate](Certificate.md) | Each coset edge supports a derivation in the signed move relation. The resulting witness exists on paper. The actual ordered lists of $16|G|$ transition paths are not emitted. | Co1Model, Recognition and v2 §3 |
| [E7](E7.md) | Abstract automorphisms, a common fixed element of order $p$, and generation by involution centralizers in the adjoint 133-dimensional model. | Independently, v2 §§18,20,21 and finite algebra |

The [source width bound](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/GorensteinLyons/SteinbergBKGF2ExtraspecialWidthFour.lean) and [source recognition split](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Yardstones/M3aba7dc4b8a8/Definitions.lean) explain the relevance of the equality case. In the source split the core means the generalized Fitting subgroup. The characteristic-two proposition of v2 §5 makes this $Q$ here by excluding components and the normal odd core. The two tests for weak closure and reducibility in that split terminate negatively by Unitary and Nonclosed. The surviving irreducible case leads to Recognition. The only other branch input for this recognition proof is the [B3 isolated-involution theorem](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B3/ZStar.md). The [B7 graph theorem](../B7/Graph.md) is used separately for the weak-core exclusion.

## Unitary actions above width four

[WeakUnitary](WeakUnitary.md) assumes only weak closure of the central involution in the extraspecial core, under simplicity and characteristic two type with width at least five. It forces a rank-two commuting pair by a degree estimate on binary alternating shears. Its five-point set yields the four-element field structure by three isometries, and two opposite planes generate the natural special unitary group. Thus it supplies the action needed below without a hypothesis on $e_3$.

[UnitRanks](UnitRanks.md) assumes that $Q/\langle z\rangle$ is the binary space of a nonsingular Hermitian $w$-space over the field of order four, with norm the square form, and $SU_w(2)\le M/Q\le\Gamma U_w(2)$ in this action. It uses the B3 isolated-involution result, the sign calculation of Fusion §1 and the elementary arguments of Unitary §1. It proves weak closure in $Q$ and determines all commuting pairs in $z^G$. [UnitGraph](UnitGraph.md) recovers the polar point graph and gives $G\simeq PSU_{w+2}(2)$ by identifying each generator. It includes the determinant restriction, the tag-2 table comparison and an application of B7 giving the full weak core at 3. This case does not require the numerical equality $e_3=w$. [Blocks](Blocks.md) supplies the action when $e_3=w$.

## Larger widths at full elementary 3-rank

* [Saturated](Saturated.md) decomposes the linear action into orthogonal blocks using supported rotations and proves weak-core exclusion at 3. It uses the rank equality $e_3=w\ge5$ and the B3 and B7 arguments.
* [Mutual](Mutual.md) shows that $y\in Q_x$ implies $x\in Q_y$ for class involutions at every extraspecial width at least three. With $w\ge5$ and minus type at $w=5$, commuting pairs with disjoint cores have moved ranks at least five. This step has no odd-rank requirement.
* [Orthogonal](Orthogonal.md) uses Mutual and a four-space calculation to exclude a second class member inside the core for a natural orthogonal action containing the full even orthogonal group, with the same width and sign conditions.
* [Blocks](Blocks.md) eliminates all remaining block possibilities except a single unitary block and invokes UnitGraph. Thus the full elementary 3-rank condition forces $G\simeq PSU_{w+2}(2)$ with $3\nmid w+2$. The weak core at 3 is all of $G$ by UnitGraph.

## Reproduction and limits

Run these commands from this directory with Python 3.10 or later, with assertions enabled and no third-party packages.

~~~text
python -B width_checks.py
python -B tori.py
python -B fusion_checks.py
python -B e7_checks.py
python -B m24_checks.py
python -B center_checks.py
python -B unitary_checks.py
python -B saturated_checks.py
python -B weak_unitary_checks.py
~~~

For the order, simplicity, frame and relation checks also run the following command in the same directory. It uses standard Node.js modules and was tested on Node.js 24. It imports the model check automatically.

~~~text
node frame_checks.mjs
~~~

The first script verifies small orthogonal subgroup checks and exterior-square weight counts. The second checks all ten decomposition rows, short words and the closure search giving 29 proper families. The third tests the six lifted involution models, the alternating-matrix orbit arithmetic, all 155,520 linear and semilinear unitary maps, the reference six-dimensional incidence counts and the monomial choices. The reference polar graph is a diagnostic only. The proof in Unitary derives its own graph properties from the hypotheses. The fourth script checks the additional $E_7$ root identities, small-field rank-one formulas and examples of exact rational minimization. The fifth checks the pinned Mathieu generator orbits, code weights, dual pair incidences and two negative cases. The sixth checks symplectic kernels and 448 nonsingular symmetric shears in the exponent-four model. The seventh checks a Fourier word in transvections, character restrictions, binary phase additivity at width five, and the resulting 2,709-point polar coordinates. The eighth checks the triple rotations and support reductions, the 311-vector obstruction and small alternating forms. The ninth checks the binary degree calculation, field linearity, and all 19,635 singular binary planes at width five. These computations do not verify the full proofs. The geometric and ground-field inputs of $E_7$ remain the ones established in the manuscript.

The local files are proposed finite-table proofs using the induction conventions of v2 §2. The bounded calculations and source comparisons are intended for independent review before formalization.
