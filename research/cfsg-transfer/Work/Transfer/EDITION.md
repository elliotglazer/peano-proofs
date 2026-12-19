# The classification of finite simple groups with $\Sigma_1$ induction

**Version `cfsg-transfer-v1.0.0` · 19 December 2026 UTC · Protocol_A tracked author verification**

[Paper](../Papers/transfer.pdf) · [Complete TeX](../Papers/transfer.tex) · [Scope](PROJECT.md) · [Application inventory](INVENTORY.md) · [Findings](FINDINGS.md) · [Research](RESEARCH.md) · [Reproduction](Checks/EDITION.md) · [Manifest](../SHA256SUMS)

## Result and scope of the reading

The paper gives an informal proof in $I\Sigma_1$ of [Theorem 36.1](../Papers/transfer.tex#L14001-L14037). For every nontrivial finite simple multiplication table $X$ it gives $t,i,w$ passing the indexed test $\operatorname{Hit}(X,t,i,w)$. In the presentation case $w$ contains both the whole tuple of generator images and derivations of the right transitions by each signed generator at every element. The indexed test, numerical coding and small-parameter conventions are those of [the earlier arithmetic specification](../../../../releases/cfsg-v2.0.0/cfsg.tex#L370-L590). The assertion is exhaustion. It does not require uniqueness of the index or simplicity for every permitted parameter.

The scope of the verification is [Objective 2](PROJECT.md). It includes the changes needed in interpreting the existing classification proof, their uniformity in all variable inputs and the applications of earlier arguments. The title, abstract, intervening claims and final deduction were checked in the 174-page assembly after the last substantive repair. I found no outstanding transfer premise or required source check within this scope. The earlier [169-page reading](CHECKS.md), [second readings of the thirty parts](RESEARCH.md), [review of the order induction](Closure.md), [fixed-family analysis](FixedFamilies.md), [subsequent comparison](FixedFamiliesUpdate.md) and [source review](BOUNDARY.md) are internal. They do not constitute external refereeing, a new formalization or independent reconstruction of all finite group theory.

The ordinary arguments incorporated from [AX](https://github.com/AxiomMath/CFSG/tree/a41915e0ff87cecea74bdae2913db9b498a39c90) are located in [the application index](APPLICATIONS.md). For each cluster the numbered supplement and its reading give the interpretation and the changes required. The [96 departure comparisons](DEPARTURES.md) address corrections to prior proofs. The [source ledger](INPUTS.md) identifies earlier project arguments and published results, with the later revisions specified below. A deduction incorporated from mathematical text must supply the requisite hypotheses. Acceptance of a program by an external prover and the bare statement of its conclusion play no role as axioms in the argument.

## Order of quantifiers and the exceptional methods

1. **Recognition and induction.** In [Proposition 1.2](transfer.tex#L198-L247) the finite mask answers one existence question per fixed presentation. It is chosen before varying $X$. Given two successful tuples, evaluating representatives in the other group intertwines each signed transition. Reading a representative twice from different starting states gives the group law. Conversely an isomorphism reindexes the same derivations. This proves both directions of the decision test and permits extraction of an actual row on success. In §36 the [fixed comparison](T29/section.tex) supplies every standard row. The fixed computation rule concerns a specified finite instance, with no reflection principle for variable presentations. Neither derivation requires a classification assumption on a varying group to set up the predicate.

2. **Use in a subsidiary proof.** [The finite interpretation](transfer.tex#L291-L308) and [order induction](T01/Root.md) keep a verified list for every smaller order, including unrelated smaller tables. For any nonabelian simple section of a proper subgroup, the table fits in the earlier prefix. [The map comparisons](T30/section.tex) preserve the actual labels, sections and marking. Supply stronger side data at the corresponding application, including the choice of an automorphism or a particular representation. Equality of the abstract groups by itself need not preserve these data. [C1–C3](Closure.md#L1-L43) checks where the successful triple suffices and where more is required. Only the verified prefix and numerical witnesses are used for the induction. In particular the universally quantified justification of the decision test is available outside that induction.

3. **Abstract and §4.** Theorem 4.2 applies to one rational image on a nonempty principal open over the specified algebraic closure, symmetric and containing the identity. For $d=n^2$, strict growth at all the indicated even lengths would give $d+1$ polynomials distinguishing consecutive product sets. Linear dependence of their bounded monomials gives a relation. Cancelling the highest common power in a rational parametrization before restricting one step down preserves a nonzero formal relation. Descent ends with a nonzero constant vanishing at the identity. The $2n^2$ bound is on whole image factors. For $h$ separate root groups the forward and reverse products cost up to $4hn^2$ letters. Theorem 4.4 requires the constructible graph, product property and specified positive iterate equal to a conjugate of Frobenius. The finite-field count uses a single extension containing the auxiliary points and coefficients before it compares two images. Theorems 4.7 and 4.9 give the identity component and, with the closed defining equations of the latter theorem, the bound $E=(n+1)D_{n^2-d}$ on degrees, where now $d=\delta H$, $D_0=\max(D,n+1)$ and $D_{i+1}=2D_i^2$. The equation count is at most $\binom{n^2+E}{n^2}$. The parameter checks in [C4–C5](Closure.md#L44-L71) and [§7](T03/Edition.md#L379-L469) include simultaneous specialization and the second application in the centralizer. The normalizer orientation gives $F(gz^{-1})=gz^{-1}n_w$ at §35, including the smallest even field.

4. **Words and covers.** [Theorem 5.1](transfer.tex#L1390-L1408) bounds the central extension of a group of order $h$ by $h^{1+h^2}$. The derived part recovers the word quotient. For perfect input the map into another perfect central extension is onto by taking commutators. A closed-valued bound is therefore available before the subsidiary induction. The [sporadic word checks](T29/Edition.md) and [fixed group order comparison](T30/Edition.md) keep this question separate from the abstract order of an automorphism group. They distinguish the two exceptions to determination by order when applying the published tables to the fixed models. No appeal to a uniform classification theorem over the ambient arithmetic occurs in this comparison.

## Checks after changes

| Section and claim | Application checked after the change |
| --- | --- |
| §§7, 9, 35 | [T03](T03/Edition.md) checks the corrected published algebraic group statements, the repeated torus and the joint centralizers. [T05](T05/Edition.md) isolates the abelian Sylow proof on the actual central quotient, before a possible Ree identification. These uses avoid a recursive recognition assumption. |
| §§12–13 | [T29](T29/Edition.md#L106) and [T28](T28/Edition.md) check the signed letters, kernels at 16 and 20, parity and lift orientations, and the connected covering at 25. The graph argument uses both lifts over the four positions through [the code and signs](T29/section.tex#L446-L478). The independent calculation at 24 is available before 25. |
| Proposition 15.1 | The isomorphism carries the intermediate group and involution. An odd normal subgroup maps trivially to the outer quotient of order at most two. The reverse inclusion follows by characteristicity inside the inner centralizer. For the Thompson group, Baby Monster and Monster treated in [the journal comparison](T07/Large.md), only the indicated normal series are used. [The prime-order calculation](T07/Fischer.md), [six additional cases](BOUNDARY.md#L23-L38) and [numerical cross-check](T07/ColumnReview.md) address the full automorphism groups. In the outer Held case the fibre gives order exactly three. |
| Corollary 24.2 and the following normalizer argument | [T16](T16/Edition.md) compares the fixed multiplier and the generator $y^{11}$. For the distinct commutator question, all compatible binary vectors split on a subgroup of order 64. Its odd index in the normalizer makes the transferred projection the identity on the central involution. See [the application](FixedFamilies.md#L62-L93) and [second calculation](T16/NormalizerReview.md). |
| §§25–28 | [T18](T18/Edition.md) and [T19](T19/Edition.md) keep both vertex maps and the edge on which they agree, including the small-field alternatives. They check which order-sixteen action, cohomology bound and subsequent table implications are available after substitution. |
| Lemma 30.2 | The nontrivial deletion image maps onto the Baby Monster since a kernel projecting onto the simple quotient of the perfect source would give an abelian image. [The chain calculation](BOUNDARY.md#L3-L22) supplies $\mathrm{PSU}_6(2)$ in the simple quotient, with exactly the scalar kernel before passage to the quotient. Minimality and the Frattini argument produce a normal nonidentity Sylow two-subgroup in the original numerator. Only then is the odd rank bounded in that numerator and passed to the quotient by a two-group. [The second construction and users](FixedFamiliesUpdate.md) check this for both exclusions. |
| §§32–35 | [The binary argument](T27/Edition.md#L145-L170) restores both factors in $[U',U](U')^2$. The correct quotient is elementary abelian and the fixed dual functional factors through it. The final use preserves the same maximal local, the two marked components at the other exit and the independent smaller-order hypothesis. |

The [findings register](FINDINGS.md) preserves the earlier readings, objections, subsequent corrections and changes of scope. In particular the use of $O_2$ in the old centralizer citation was wrong. The published formula uses $O^2$. The proof in the present assembly uses the series instead. The two 174-page intermediate readings are reproducible from [the archived files](Prior/README.md). The [prefix of BOUNDARY](BOUNDARY.md#L1-L38) through line 38 including its final LF has the earlier digest `b3c91522056985df44ec287ab18768530060123632aefbcb06b2f69d67430a9d` in the column review. Its §§3–4 are additional evidence.

## Conclusion at an arbitrary table

After the initial reductions the strengthened hypothesis of §3 holds. The [four implications](CHECKS.md#final-four-cases) cover component type and the three alternatives $e\le2$, $e=3$, $e\ge4$ in characteristic two type. They invoke the same prefix throughout. In the last alternative, §32 supplies either the local recognition input of §33, the indicated binary local for §34, or the marked standard configuration of §35. [C6](Closure.md#L72-L86) checks the connectedness and fixed coset argument only in its specified ambient class. In a branch arguing by contradiction, apply $W(b,X)$ after obtaining success to write the new row. The prefix thus extends with a genuine witness in every case. Undo any preliminary relabelling. This is the quantified statement at the start of the paper. The [graph application](../../../graph-isomorphism/SOURCES.md#release-comparison) uses this statement and the first conclusion of Proposition 15.1.

## Reproduction and limitations

[R1–R6](Checks/EDITION.md) record the tools, actual input and output files, comparisons, negative controls and the limits of the computations. They cover the specific release calculations. Earlier proofs enter with the checks and qualifications in their linked records. There is no claim to have rerun every calculation in the transitive closure of the cited sources, generated every word derivation for the largest groups, or executed a practical uniform classifier. Proofs of existence by finite constructions do not require a stored expansion. There is no claim concerning the correctness of an external proof-assistant kernel or a translation of every line of its libraries.

The production check matched the complete TeX to the 30 numbered sections, two bibliography files and master, and tested every PDF page. The file has 636 internal links and 723 external links. Its log has no undefined references, missing characters or overfull boxes. Tectonic 0.17.0+20260731 with the cached bundle issued a local font-configuration diagnostic. The output uses the intended fonts. Title, new tables, changed proofs and final theorem were inspected in rendered pages. The [version register](../../../../verification/releases.md) gives the release files and build command. The following source digests use LF endings.

## Source bindings

| Source | SHA-256 |
|---|---|
| [transfer.tex](transfer.tex) | `28ae8a66f6e3e7252acd9e8c32b198f43c3e28b598872f6a6f7a2345bf14540d` |
| [T01/section.tex](T01/section.tex) | `f62d4a00916618443c34c8e375bb5e4c897596368322b3745adcab73bec3fdd1` |
| [T03/section.tex](T03/section.tex) | `58c052299f5d381e90b51c6d1d25594ce6712565363cb2cb328d60a836839e60` |
| [T04/section.tex](T04/section.tex) | `858dbd062f86644f0e1a35e28a3d790eb27704869eb5aab36a73277454643d2a` |
| [T05/section.tex](T05/section.tex) | `f96a929e9dcca9c377a858c0bba2bc09dc27eb05293354638d868ee09e1c78d2` |
| [T02/section.tex](T02/section.tex) | `f0416c56b3a6f9f2abfa6ab08b73fe3a9e7ebdd842c3ea692fa8bff5b81c977e` |
| [T24/section.tex](T24/section.tex) | `fbc0410ee35c6e0dbc124b24a9966239ad039ca7e9f4af491a508abf2e119522` |
| [T29/section.tex](T29/section.tex) | `61566d9c8efe10fe4d115dc65168d8147242f30c9f23c493e2fa6e264f45e0d6` |
| [T30/section.tex](T30/section.tex) | `b63bfa07364856e6465b2d2f08f13c3d8aa7402202ec92e2fe0c0362f3e724ba` |
| [T06/section.tex](T06/section.tex) | `eff943c663275da007ba7358671c92229ebee40132617db8287ece119fed1f6a` |
| [T07/section.tex](T07/section.tex) | `68d3293e2e34c0d215a51536831ee97d7610f5f76c17446a89f5d1f53bbcfa98` |
| [T08/section.tex](T08/section.tex) | `ff25d51f876c233209f1ff4e2377d6d60ef652762da41e35f2fda15516d457c1` |
| [T09/section.tex](T09/section.tex) | `a6bd3dc5d9e83ee6b4448dd2432cf71c0ce261ca002e24a9d0e94811aad283b7` |
| [T10/section.tex](T10/section.tex) | `3282995ec40794747425e0361139573758f5fe2a74615c2ad61cc75714c47fcf` |
| [T11/section.tex](T11/section.tex) | `2e81557aec0cb26d3460ef57149bd61475c33bd4f687895916ba4dbff48c591f` |
| [T12/section.tex](T12/section.tex) | `b8d84d2a10da5095ff32e1ea4523d52551699bc6116832bca39f17e0277a14a1` |
| [T13/section.tex](T13/section.tex) | `bd7c806cc5cdd89a88b65d18a79a893967837e291214ebf45aed5f95fd241b47` |
| [T14/section.tex](T14/section.tex) | `6ec58e889c33767f2cdd6825e2608dea12cb5c1aeb681fc61b42355cf903b747` |
| [T15/section.tex](T15/section.tex) | `8a481bc16f4561990eac76d3c72419d9e343b4e85c39ba9755badbfbb34cb435` |
| [T16/section.tex](T16/section.tex) | `cfc55de9d6868e25cd1bf52706a7c358332a83d042c3e04f14c6e6c00c509066` |
| [T17/section.tex](T17/section.tex) | `656751b851c7cd144dd134740a5cf168917803b8b4acc1bb9dc4ef0bddb1d207` |
| [T18/section.tex](T18/section.tex) | `3f7cddfa59594ae5781b710d2dcd4a63904a014ae0da4dc760d9ffe99e2bc9d1` |
| [T19/section.tex](T19/section.tex) | `d546c9ab73175a66c3a7995f30e0ae3dd4a7e5145f369091363c0ee5d57c3ae9` |
| [T20/section.tex](T20/section.tex) | `8f59218f6d60561ad9d3b39b28e2c838415e1b0537167f3a22ce382f505dbf3f` |
| [T21/section.tex](T21/section.tex) | `c3fd18214232b21eca1d8e42783b596d6a7d230ec2d4b051cc544a59c3514d77` |
| [T22/section.tex](T22/section.tex) | `18504bb278842f792aadc4a1b76fbb09c15e19104e6c924f64b241138c861799` |
| [T23/section.tex](T23/section.tex) | `c9d1eb1eaaf3ba5d9220c3204ac4ee21f82a6927b333f48dd45124d6b5deb797` |
| [T25/section.tex](T25/section.tex) | `9449026a194611336abd4d419941e2e97d067c526c23432924cd414bbcfe2088` |
| [T26/section.tex](T26/section.tex) | `9532661ce179514aef09dd6a9f360c4955fb3d3d61a87c423007cc16be0a69c6` |
| [T27/section.tex](T27/section.tex) | `8a994fd9b22e20899724f3cadd75200b247db5093930625b423a8244390aa3f3` |
| [T28/section.tex](T28/section.tex) | `b3a9b0b0988c770bc299c8e8651816e6d47ea8dd48f4897f17d744483dc5a2b3` |
| [T07/edition-bib.tex](T07/edition-bib.tex) | `ba1815c29013a6032a253b45696c12c26f4834a96124a9f78472a80bd2848f98` |
| [T16/edition-bib.tex](T16/edition-bib.tex) | `d7a44ce235297c6edf1ba1ef251ba5b22bf051358c58859694f48faff583125d` |
