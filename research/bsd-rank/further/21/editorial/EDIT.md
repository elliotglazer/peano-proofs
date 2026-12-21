# Editorial audit of the PA rank release

Line numbers refer to the files at the root of work/bsd-rank and draft/general/volNN.tex before the publication edits. Match by phrase or statement label after incorporating corrections. The recommendations assume the joint PA result is being released as proposed. They do not upgrade any conditional theorem, establish the PA proof independently, or settle the uniform rank equality in $\mathrm I\Sigma_1$.

## Front matter and scope

* **I through XVI, each abstract, approximately lines 39–42.** Retain the sentence ending “first-order arithmetic.” Replace “The comparison arguments are under review. The general derivation in Peano arithmetic remains open.” with “For the joint derivation of the two rank inequalities in Peano arithmetic see Theorem~1.1 of \emph{The Birch and Swinnerton-Dyer rank comparison in Peano arithmetic}. Whether $\mathrm I\Sigma_1$ suffices for the uniform rank equality remains open.” This is a guide to the synthesis, with no use of EQ in a proof in the volumes. Apply to the corrected copies too.
* **RC 41–43.** Replace the sentence beginning “The geometric constructions” with “The companion papers supply the geometric applications in Peano arithmetic.” Retain the sentence distinguishing the two induction strengths.
* **PU 43–45.** End the abstract with “Our application to the full geometric construction uses the arithmetic interpretation in PA.” Retain the weaker strength of the numerical contradiction.
* **LW 46–47.** Replace “Their joint application in the general rank problem is under review.” with “The lower rank inequality uses these results together with the simultaneous degree comparison.” The preceding sentence is accurate.
* **EQ 33, 64–67.** If dropping the draft qualification, replace “We give a proposed arithmetic proof” by “We give an arithmetic proof” and delete the sentence beginning “This is a working proof”. Keep the explicit inputs of ML and II, the precision qualification at the end of the abstract, and the distinction between $\mathsf U$ and $\mathsf W$ at 110–138. On a release still described as a proposed proof, retaining “proposed” does no mathematical harm.
* Replace the recurring date strings “Working draft of 20 December 2026”, “Working draft of 21 December 2026” and “working draft, 20 December 2026” for papers **actually included** by the chosen edition identifier in headings and bibliographies. Keep dates of earlier sources and the distinct older reference [R]. In the statement of what is open use “uniform rank equality in $\mathrm I\Sigma_1$”. Some numerical and local assertions already have proofs with that induction, while the PA synthesis uses additional uniform inputs.

## Files to include

**TZ, trace-zero.tex, is an active dependency.** Include the paper or an unambiguous reference to its matching released edition. It is absent from the proposed short list. RA 456–457 uses the degree identity, PU 274 cites Lemma~1.29, and ML 5490, 5961, 7628–7694, 9296, 10625, 36134–36135 and 46517–46544 use the torsion formula, lattice law, degree calculation, Hasse bound and normalized quotients. The existing TZ labels identify Lemmas 1.4, 1.5, 1.20 and 1.29 and equations (1.1) and (1.2). The subsection named at RA 1282–1285 really exists at TZ 1863. Improve RA 456–457 to “is given in Lemma~1.29 of~\cite{Trace}.” In ML 36134–36135 replace the parenthesis containing the source filename and label by “(the chord degree identity in \cite[Lemma~1.29]{TZ})”.

**W.** No separate W.tex or paper key W occurs in inventory/papers.tsv, in EQ's bibliography or among the named root manuscripts. The lower inequality $\mathsf W$ is a statement of EQ, with material in LW, AX, CE and the numbered volumes. References below cover that argument. If W denotes a separate newly named manuscript, its filename must be matched before treating it as a separately audited text.

**The growth and cusp inputs are different.** EQ 5165–5177 applies ML Theorem~1.1 both for its estimate and for membership in the cusp space with zero $U_p$ at every level prime. A coefficient estimate alone cannot replace the latter. I 983–984 (corrected I 1022–1023) should replace “We do not prove that either modularity input holds uniformly.” with “For the uniform PA application take $M=N'$ and apply Theorem~1.1 of~\cite{ML}. The conditional assertion with $\Sigma_1$ induction uses the stated transformation hypothesis.” ML Proposition~7.3 and Theorem~7.23 exist and describe the two earlier criteria. Neither criterion needs to be reproved here.

## Definite corrections to numbered references

The following use the existing numbers. Keep \outside for intervolume pointers and \ref for labels in the same volume. Each pair of numbers separated by a slash gives base and corrected source lines where these differ.

| Passage | Suggested text | Target checked |
|---|---|---|
| V 7507–7508 / 7540–7541 | “Lemma~\ref{b12:flagchart} and Proposition~\ref{b12:charted}” | V 47.13 and 47.14. The current plural description obscures which result is which. |
| IX 11311 | “Theorem~\outside{88.2}, Lemma~\outside{88.3} and Proposition~\outside{88.4}” | VII 2459–2462 gives full loss, 2506–2512 the lower depth, 2552–2564 the full upper depth $(s+hP)N'$. This last bound gives the stated window. Neither of equations (88.3) and (88.4) states the duration claim. |
| IX 15676 and 15689 | “Lemma~\outside{156.3}” in both places | XI 24662 / 24704, projection and vanishing width slack. The reference is forward to XI. |
| X 582 | “Lemma~\outside{62.4}” | V 23242, calculus of predicates. The display (62.4) in its proof gives the tag only. |
| X 33475–33476 | “Lemma~\ref{b23:action} and Theorem~\ref{b23:induced}” | X 136.6 at 13716 and 136.16 at 14789. |
| XI 25072 / 25114 and 25718 / 25760 | “Proposition~\outside{88.45}” at both occurrences | VII 6672–6673, coefficient maps on the initial system. The display (88.45) at 5515 is a different assertion. |
| XI 25683 / 25725 | “Lemma~\outside{88.1} and Theorem~\outside{88.2}” | VII 2387–2396 and 2436–2463, monotonicity, bounded supremum and simultaneous offset loss. |
| XV 7690–7691 | “the Boolean down sets of Theorem~\outside{91.3}, equation~\outside{(91.4)} and Theorem~\outside{91.6}” | VII 12008–12018 gives $g$ and the down-set price, 12067 gives the centered cost, 12269 ff. gives the actual mixed mask cost. Lemma 91.4 at 12108 only gives the tape filtration. There is no Theorem 91.4. |
| XV 18843 | “Proposition~\outside{88.45}” | VII 6672–6673, centered maps as above. |

Keep the replacements of Proposition 11.3 by V Theorem 45.2 already made in the corrected XI. The original pointer to 11.3 cannot be read as the required exactness statement. The coefficientwise extension belongs with those edits.

The type checks used the actual statement environments with the existing locations tables. The first pass matched 26,627 typed references or expressions resembling them, with 626 grouped references checked separately and 2,234 typed numeric citation patterns examined against the available targets. Phrases such as “for example” followed by a formula are harmless. Matching a number and type does not certify an application of the mathematics.

A second pass over 686 patterns such as “XI, Theorem 156.10” found no type or number discrepancy for targets identified in the requested set. This includes the distinctive plain-prose style of AX, CE and EQ. The existing EQ lookup file records 678 resolved readings. Sources [I] and [II] of the originals in the series conventions at 62–67 are different from the arithmetic volumes called I and II in EQ, AX and CE. Within the numbered series prefer an unqualified section number with \outside. For example, the “I, Theorem 4.1” at II 14753 is an original-paper reference and should not be changed to an arithmetic-volume number.

## Replace internal filenames and imprecise pointers

| Passage | Replacement |
|---|---|
| I 8189–8190 / corrected 8229–8230 | Replace “The pure scale lemma of the companion argument on prime words gives this input with” by “Theorem~\ref{b30:density}, with $\varepsilon=\xi$ and $\log(1+\xi)\le\xi$, gives this input with”. This is Theorem 5.2 at 4438. Its $Y,L$ are the displayed $Y_*,d_*$. |
| VI 15563 | Replace the filename 01/packets.tex by “Section~\outside{20}” before the existing list of statement numbers. These materials are already present at II 11774–13279. |
| VI 15932 | Replace 10/interaction.tex by “Section~\outside{159}, in particular Lemma~\outside{159.4}”. The digit proof and projection calculation are at XI 29716 ff. Check the normalization with that paragraph. |
| XV 22000–22001 | Replace “the corollary \emph{The two uses in a distant window} in [30/transfer.tex]” by “Corollary~\outside{131.8}”. This is IX 26536, with the retained clipped profiles. Keep the warning about 131.10 alone. |
| XV 24885 | Replace “The first-power theorem of [06/tapes.tex]” by “Theorem~\outside{84.16}”. This is VI 22077–22078, allowing independent amplitudes. The other first-power result 84.7 at 20938 has a different scope. XV 24893 already calls 84.16. |
| XV 25888–25891 | Use “We now use Theorem~1.1 and Corollary~58.1 of~\cite{ML}.” The source labels bm:full and bm:rank are valid but unnecessary in print. The second begins at ML 62291. |
| ML 36134–36135 | Use the TZ lemma number given above. |

II 13730, 14678, 14778, III 19430, VII 36172–37686 and the named source labels in VI and XV are coordinates in [R] or in the original [I], [II] and other archived papers. Keep version-pinned source links when those lines matter. An additional private copy of rank.tex or separate files for the four numbered sections above are unnecessary.

## Dependencies outside the main argument

* **RC 1562–1565, PU 875–880.** The only uses of MI and AH1 here are alternative sources of the coefficient bound. For a PA-only release end the RC paragraph after “suffices for the change of center.” In PU replace “Corollary~1.3 … does not dispense with the full modular transformation in the prime-window argument of Proposition~209.1 of~\cite{V14}.” with “For the PA application use Theorem~1.1 of~\cite{ML}. The prime-window argument of Proposition~209.1 of~\cite{V14} uses the full modular transformation.” Retain the following order-of-choices requirement. Remove the unused MI and AH1 bibliography entries in those two papers if making these cuts. This leaves no need to include sigma.tex or ray.tex on that account.
* **CE 5873–5916, Section 10.** The optional adjacent cuts and thinning invoke RS (reserve.tex) and IB (blocks.tex). They are real citations if that discussion remains. A narrow excision preserves the array itself and its numbering. End the lemma after “$\operatorname{code}(z)\ll v$.” End the proof after “Countable compactness for the elementary diagram gives the array.” Delete the following paragraph beginning “In particular a coded table” through “disagreement with that model.” Keep the end-of-proof command. Remove the now unused RS and IB entries. The subsequent localized wave estimate at 5918 starts from a supplied primitive recursively closed cut and invokes the independent estimates of Section 9, with no need for adjacent cuts or thinning. Neither file is required by this PA route.
* **AP, adelic.tex.** No separate AP volume is needed for the use of simultaneous prices here. The finite theorem is II 23.1 (16946–16983, proof at 18490 ff.). III 30.2 at 8020–8041 explicitly takes that result, including its Euclidean and tripod factors. XI 160.11 at 32332 / 32374 also invokes 23.1. Retain these actual hypotheses.
* **CM.** The common volume bibliography contains a CM entry but the numbered bodies do not use a \cite{CM} command. A discussion of CM rotations, e.g. I 8107 and 9143, does not invoke the separate rank-zero theorem. Drop the unused entry rather than add cm-rank.tex on that basis.
* **Pinned older results.** Keep ML 95 and 62320–62330, citing the PA Artin paper (AH, version 1.26.0), the PA ERH paper (DZ, 1.24.0) and the $\Sigma_1$ ERH paper (DZ1, 1.28.0). AH and AH1 are different manuscripts. The Z citation at RC 589, 1681 and PU 529 refers to the same archived version 1.28.0. The RA citations Low, BCDT, Stoll, Clay and AF refer to existing outside publications, not files missing from this series.

## Literal labels still printed in the corrected manuscripts

This table uses the **corrected** ML (teams/04), VII and VIII (teams/10) lines. Apply to the whole \textup{...} token, using the displayed target type only once if the preceding words already name it. All surviving keys below have a numbered target. A cross-volume equation uses parentheses even if a theorem shares its number. In particular the two entries at VIII 30907 are a theorem and an equation, both numbered 107.11. At VIII 30418 simplify “the interval theorem [label]” to the numbered theorem. At VIII 32010 use “The proof of the estimate \eqref{b16:ihighest}” unless the entire theorem on high incidence is intended. The corrected VIII has already removed some older occurrences. Avoid restoring them.

| Corrected lines | Printed key | Suggested TeX | Target |
|---|---|---|---|
| ML 14572, 14782 | b02m:torsion | Theorem~\ref{b02m:torsion} | ML 6.1 |
| ML 14572, 15088, 15101, 16186, 16386 | b02m:hilbert | Theorem~\ref{b02m:hilbert} | ML 6.2 |
| ML 16332, 17218 | b02m:towerpoints | Theorem~\ref{b02m:towerpoints} | ML 6.5 |
| ML 16378, 16387 | b02m:cyclic | Theorem~\ref{b02m:cyclic} | ML 6.4 |
| VII 34240 | b18:balance | \outside{(213.9)} | XV 213.9 |
| VII 35430 | b14:hincrease | Theorem~\outside{113.21} | VIII 113.21 |
| VIII 25835 | b28:unolift | Theorem~\outside{224.6} | XV 224.6 |
| VIII 25836 | b28:usigned | Theorem~\outside{224.9} | XV 224.9 |
| VIII 25870 | b28:usignineq | \outside{(224.13)} | XV 224.13 |
| VIII 25872 | b28:uwidth | \outside{(224.9)} | XV 224.9 |
| VIII 25941 | b28:utriangular | \outside{(224.7)} | XV 224.7 |
| VIII 25943 | b28:utel | \outside{(224.11)} | XV 224.11 |
| VIII 25970 | b18:tapecomplex | \outside{(215.25)} | XV 215.25 |
| VIII 25987 | b18:downwidth | Lemma~\outside{215.14} | XV 215.14 |
| VIII 26005 | b18:tapesigns | \outside{(215.26)} | XV 215.26 |
| VIII 26039 | b18:retainenergy | \outside{(215.27)} | XV 215.27 |
| VIII 26088 | b11c:rows | Lemma~\outside{132.9} | X 132.9 |
| VIII 26091 | b16:skernel | Theorem~\outside{65.2} | V 65.2 |
| VIII 26093 | b11c:actual | Theorem~\outside{132.16} | X 132.16 |
| VIII 26093 | b16:tsaturation | Theorem~\ref{b16:tsaturation} | VIII 108.2 |
| VIII 26102, 26171, 26366, 26395 | b19e:tail | Lemma~\outside{90.5} | VII 90.5 |
| VIII 26231, 26341 | b17:ellfiber | Proposition~\ref{b17:ellfiber} | VIII 101.15 |
| VIII 26232, 26281 | b17:fmax | \eqref{b17:fmax} | VIII 101.27 |
| VIII 26285 | b16:sspectral | Corollary~\outside{65.8} | V 65.8 |
| VIII 26308, 26326, 26489 | b28:usystem | Definition~\outside{224.15} | XV 224.15 |
| VIII 26424 | b17:slopej | Lemma~\ref{b17:slopej} | VIII 101.7 |
| VIII 26432 | b17:binarybase | Theorem~\ref{b17:binarybase} | VIII 101.17 |
| VIII 26435 | b17:graphbase | Proposition~\ref{b17:graphbase} | VIII 101.19 |
| VIII 26459 | b17:binaryend | Corollary~\ref{b17:binaryend} | VIII 101.18 |
| VIII 30418, 30538 | b19r:interval | Theorem~\outside{88.25} | VII 88.25 |
| VIII 30436 | b19r:rank | Proposition~\outside{88.6} | VII 88.6 |
| VIII 30539 | b16:mdigits | Theorem~\outside{62.9} | V 62.9 |
| VIII 30732 | b16:ipaired | Theorem~\ref{b16:ipaired} | VIII 107.14 |
| VIII 30740 | b16:igrid | Theorem~\ref{b16:igrid} | VIII 107.2 |
| VIII 30857 | b19r:excess | \outside{(88.34)} | VII 88.34 |
| VIII 30907, 31335, 31365 | b16:ihigh | Theorem~\ref{b16:ihigh} | VIII 107.11 |
| VIII 30907, 32009 | b16:ivar | \eqref{b16:ivar} | VIII 107.11 |
| VIII 30961, 32010 | b16:ihighest | \eqref{b16:ihighest} | VIII 107.9 |
| VIII 31382 | b19r:pnt | Lemma~\outside{88.5} | VII 88.5 |
| VIII 31423, 32154 | b18:route | Lemma~\outside{213.6} | XV 213.6 |
| VIII 31431 | b18:directlabel | \outside{(214.8)} | XV 214.8 |
| VIII 31880 | b19m:two | Corollary~\outside{91.13} | VII 91.13 |
| VIII 31880, 31898, 31974 | b19m:actualmix | Theorem~\outside{91.14} | VII 91.14 |
| VIII 32046 | b16:ipnt | \eqref{b16:ipnt} | VIII 107.4 |
| VIII 32052 | b16:ihighsum | \eqref{b16:ihighsum} | VIII 107.10 |
| VIII 32105 | b19r:witt | Theorem~\outside{88.36} | VII 88.36 |
| VIII 32426, 32443 | b19m:cubeprice | Theorem~\outside{91.17} | VII 91.17 |
| VIII 32443 | b19m:thinrebate | Lemma~\outside{91.16} | VII 91.16 |
| VIII 32476 | b19m:marginal | \outside{(91.27)} | VII 91.27 |
| VIII 32590 | b18:sum | \outside{(213.4)} | XV 213.4 |
| VIII 32592 | b18:balance | \outside{(213.9)} | XV 213.9 |

## Body wording in the publication draft

The exact source replacements for the current edition are in [replacements.json](replacements.json). Use [CHECK.md](CHECK.md) for the checked input hashes, the counts, and the distinction between an internal proof and a historical preprint citation. This supersedes the interim line coordinates above for the actual application. The release RA already uses the finite version. The publication draft has TZ, different bibliographies and revised abstracts.

* EQ 2703, 5823 and 11127 refer to the order of the cycle, matching and two-prefix calculations. Each now points to a subsequent step. UC 3734 identifies an input to the numerical implication.
* ML 2298 distinguishes the completed Fricke data from the incomplete series. Keep the clarification at 2362–2368 about the stronger full parametrization certificate. At 14484, 14574, 16397, 18217, 19317 and 23477 the switch, higher congruence, auxiliary representation and local cost assertions are requirements of their own transfers. The joint PA conclusion is Corollary 57.9 at 62229. It does not prove the success of all alternative criteria.
* Volume I 1022–1023, 3214–3215 and 5187–5189 separate the uniform PA input from the conditional transformation test, the triangular estimate from the synthetic obstruction, and the finite word estimates from the translation hypotheses. Volumes II 14868–14891 and III 24031–24034 concern the limitations of the specified realizations. Retain their local incompatibility and joint-hypothesis requirements.
* Volume IV 11953, 22888 and 25283, V 21438, VI 29722, VII 9565 and 20458, VIII 15650 and IX 16532 and 23017 each describe an input to a reduction or the scope of a particular construction. The revisions preserve the simultaneous register, mixed-image and translated-call conditions. Volume XI 1714 describes the split grids as inputs.
* Volume XV 13737, 21612 and 23956 concern the height price of a local lift, two alternative degree criteria and the scope of a finite implication. The existence of all the stronger alternatives is not a consequence of EQ. Retain the explicit weaker arithmetic caveats.
* X, XIII, XIV and XVI retain their existing geometric restrictions and local warnings. In particular XIV 5124–5135 states what would be missing from two incomplete substitutions, not a claim that the full PA comparison remains open. SG, SR, LW, AX and CE retain their statements of the strengths of their own deductions.
