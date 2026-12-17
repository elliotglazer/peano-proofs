# Final assembly reviews and changes

The entries below apply to the original editions at their respective tags. See the [v1.1.1 checks](papers.md) for the revised articles.

**AV-1 · 12 December 2026.** This is the closing part of the [inventory](README.md). It records the author rechecks on the assembled papers. The earlier opinions, objections and hashes in the topic records still refer to the versions they identify. The sections below retain candidate digests even where a later correction changed the bytes. The [release register](releases.md) and [file hashes](evidence/v1.0.0.json) identify the final arguments. All reviews here are on the author side. They include checks by additional AI agents from the same family. None is a formal derivation or an independent review.

| Check | Candidate and disposition |
| --- | --- |
| [AV-SZ](#av-sz) | Uniform recurrence and quadratic window. The lattice convention and the strict density threshold are spelled out below. |
| [AV-SP](#av-sp) | Sums and products. Two editorial issues in the candidate are corrected in SP-V6. |
| [AV-ER](#av-er) | Euclidean Ramsey. The bound on the size of the grid precedes the specialization. |
| [AV-ST](#av-st) | Smith–Toda. The supplements about the maps, coefficients and reductions are present. The earlier typesetting error is recorded below. |
| [AV-CS](#av-cs) | Chromatic Smith. Includes tests on the shared comparisons, nilpotence and the single gluing stage. |
| [AV-CU](#av-cu) | Curtis. The detector, Arf interpretation and cutoff boundary were checked together. |
| [AV-HN](#av-hn) | Transfer. A domain clarification after HP-R2 is recorded in HN-F6. |
| [AV-PL](#av-pl) | Planar application. The first assembled extracts mixed two versions of the exceptional-set argument. PF1–PF5 and the recheck below show precisely what changed. |
| [AV-2](#av-2) | Final comparison of the claims, cover links, formulas and finite evidence. |

## AV-SZ

This author-side reading uses the claim numbers in [the ledger](sz.md). The checked papers are [Polynomial recurrence](../research/history/editions/5390345f042f-sz.tex) and [Two quadratic shifts](../research/history/editions/513a55176464-parity.tex). I found no remaining mathematical obstruction to SZ-C1, SZ-C2, SZ-P or SZ-Q in the scope below. I checked the assembled source, rendered pages and links, and reran the literal parity expansion and its two regression tests.

### SZ-R1. Quantifiers and a coefficient convention

In (P) the rank, integral lattice coefficients and positive rational density precede $H$. With $r=kd$ and $p_{ib}=e_{ib}$ the group and every actual coefficient are chosen afterwards. Box side lengths must additionally exceed the displacements through $H$. Distinct images under an arbitrary homomorphism are unnecessary.

Read “$\Lambda$-valued polynomials” in §4 with coefficients in $\Lambda$, as in (P). This puts the coefficient grid $v_{ij}(m)$ in the lattice in §6. For the wider integer-valued convention, first replace every $p_i(n)$ by $p_i(bn)$ with one positive common denominator $b$. Nonnegativity gives the original lower Cesàro bound with loss $1/b$ by retaining the multiples of $b$. This clarification leaves (P) unchanged.

### SZ-R2. Relative kernels and the recurrence lift

In §§5–6 and SZ-A11–A12 only $K_\ell$ needs diagonal invariance. The approximation $L_\ell$ can be any sufficiently close bounded finite tensor sum. Translation by $r\in D$ passes to the input of $K_\ell$. Conditional Jensen then bounds the kernel error using the unshifted relative square. The contractions in SZ-A11 are the two conditional projections. A kernel operator has the supplied kernel bound.

Thus (14) gives $T^r e_1+e_2$, becoming $T^{r+s}e_1+T^s e_2$ after the complementary shift. The two products of $B_p$ each control one summand by $\epsilon^2/2$ wherever the weight is positive. Compare mesh values within each coloring before summing its weight into $\lambda_{z,m}$. The lower factor at lengths $MN$ is $(a^u/2)^s/(|Q|M^2)$. The erroneous common shift from the older SZ-F6 calculation is absent.

### SZ-R3. PA conclusion

SZ-A6 identifies intrinsic projections with the ambient restrictions. In §7 and SZ-A13 the pair comparison justifies finite commuting products. Relative squares and their invariant and span projections are local tables, never new ambient systems. Rank and prefix induction use number indices for programs relative to the same seven jumps, with totality expressed by traces. AC-2 eliminates these fixed definitions by reverse substitution. I also checked AC-1, including extension of conditions, fresh constants for number universals, arithmetic names for comprehension and induction with no bound set quantifier. This is an informal derivability argument. It gives no numerical rate for (P).

### SZ-R4. Exact scope of the second paper

SZ-P is SZ-C3. The 7,235 terms at $1,2,3,4,7$ expand to 10,300 distinct rows. Only the origin has odd multiplicity, namely three.

SZ-Q proves the strict quadratic window part of SZ-C4. Even dilations $s=2v$ work for binomial coefficients without division in the group, including $ut+wt^2=(u+w)t+2w\binom t2$. One law handles all fifteen pair estimates. In the first large block the same $q\le4R$ controls both phase coefficients. Since $q\mid F$ and $y/N_j\le F^J/B$, later real parts are positive. All times are at most $14F^{J-1}N_1$. For rational $10852/21705<\delta\le1$, missing all triples would give $12\epsilon\le\alpha(6\alpha-3+1/7235)\le6\epsilon$ with $\epsilon>0$. Coincidences are counted with multiplicity. This excludes the endpoint and makes no claim about general multiplier search in SZ-A15.

### Checked files and additional work

SHA-256 of the four release files follows.

```text
5390345f042f29bef42ecfdcfe652e96e196621888596f0c57b65c757ad88078  sz.tex
665ac09c6a482f3a27165c46d59b24a3bf76b6be8120997aba8b03deea4ae662  sz.pdf
513a551764648a60d3b9ffc33e26e09344626e1b671b2a1f90cf7dacdae072e7  parity.tex
de3e51da655e711775ff5dba0540c3c0119ddf41b0c020305be83774fd0158b8  parity.pdf
```

Additional assembly pass on 2026-12-12 from 11:17:04 to 11:20:36 UTC, 212 seconds. The estimated split is 172 seconds of review, tests and reporting and 40 seconds of mathematical reconstruction and clarification. This excludes the earlier ledger work. Token counts are unavailable.

## AV-SP

I checked the assembled 70-page paper and its application supplement against SP-V5. These SHA-256 values identify this candidate.

| File | SHA-256 |
| --- | --- |
| `releases/v1.0.0/164.tex` | `f4ed923857450460565fc80c636ce9668d9217ea478463c560fa90e966f0cbc9` |
| `releases/v1.0.0/164.pdf` | `4067b652d666e40c1bddeec2aacebd665ce1eeef7f7b074fa811eff0f1221376` |
| `research/164-finite-sums-products.md` | `735ffb89a6be83fdfe10aecff9e36ec0ad1a9d43b100f54cddb6342b127e7035` |
| `verification/164.md` | `ebf8441a83aa794ddcc43f5ad1470671be98e953aa63a3f683e2d5731ca3e60c` |

**Quantifiers, pp. 2–5, 13–15.** For $r,m,q,D\ge1$ and $R\ge2$, one $N$ precedes the coloring and all tuple choices. The maximum over finite supports includes the possible master sublists. The real parameters in the source can be rounded upwards. The energy argument first fixes the degree from $m$, then the lists and alignment mass, then the accuracies and complexity ladder. No color-dependent witness fixes an earlier threshold.

**Inverse theorem, pp. 18–34, 55–57.** Presentation, prime and correlation bounds precede the group and table. In the additive assertion every $b\ge1$ is allowed. The $RJ$ direction operations precede the error requests. A new relation lowers its level, a deletion lowers the weighted rank, and the realization reduces $(s,t)$ with total loss at most $3u+\alpha/2$. The enlarged period $P^{(1+rD_r)b}$ covers the inverse evaluation. The return map in the translation group restores period $P^b$ without charging coefficient heights. The last call uses the smaller order at rational threshold $\zeta^{2^s\prod_{i=1}^s(s!/i)}$. These choices address variable order.

**Descent, pp. 35–51, 58–61.** The distribution argument needs comparable boxes and the inclusion $[G,G]\subseteq\ker\eta_2$ at refinement. The retained rough-step class precedes exposure of the factor being removed. One list of programs includes hypothetical histories, so the offending-character predicate uses only number quantifiers over the fixed table. Each step lowers the sum of filtration dimensions. The moving-box estimate fixes the modulus and relative width before the length, then sends the width to zero. The final integration concerns continuous functions independent of the chosen lifts. The coding and conservativity appendices suffice for these uses. I found no additional external premise or unresolved mathematical issue in this pass.

**Editorial items.** On p. 51, TeX line 514 and manuscript line 975, replace `Taking Here each` with `Here each` and insert `Taking` immediately before the display defining $\delta$ so it joins `proves (2)`. On p. 2 the words `verification record` point to the application supplement, which omits the historical findings. The front page already links to the full record. Use that link here too, or refer to the supplement for applications and the front-page record for changes. These items do not affect the estimates. Update hashes for any material changed.

This was an author-side final check. No independent review, formal derivation or computation of a bound is claimed.

Elapsed time on 2026-12-12 from 11:16:49 UTC to 11:19:35 UTC was 166 seconds. Approximate split was 145 seconds of mathematical review and source checking, 0 seconds of proof changes and 21 seconds of reporting and release checks. Times include tool waits.

**SP-V6.** The final [research text](../research/164-finite-sums-products.md) has SHA-256 `89e829efb2732a260fd638e45aa396ccd31cc66e5fc9ff5afe715c30f776fdab`. In the last paragraph before the display the word “Taking” now immediately precedes that display. The earlier clause starts “Here each preceding path decision”. Moving that one word back recovers SP-V5 (including its original hash). The TeX also links directly to the [full record](164.md). Rechecking the end of §11, the event for a preceding path is still measurable in the earlier variables, while the next coordinate keeps its given law. Each loss is bounded by its unconditional uniform error times the event probability. Summing over the partition therefore gives the same $\delta$ with no dependence on complexity or the later tolerance. The $2,799$ inline formulas and 90 displays in the assembled argument and its supplements still match the edited sources. The conclusions and consumers are unchanged.

## AV-ER

The [31-page paper](../research/history/editions/ea8416e177e0-172.pdf) includes the reviewed numerical arguments of [ER-A1–A16](172.md), finite algebra and arithmetic conservation. Its [TeX](../research/history/editions/7c1ab74639b4-172.tex) matches the 949 inline and 40 displayed formulas of the selected texts. This check includes the displayed denominator in the lattice argument, the unit scale after splitting the alphabet and the $s=1$ convention. The theorem on p. 2 and the coding on pp. 11–15 separate the algebraic and relation-ideal inputs. In §9, finitely many patterns suffice once dimension and alphabet size are bounded, and multiplying the nonzero separating polynomials over these patterns is valid in the integral domain. The exceptional polynomial in the positive implication is fixed first. For the converse one fixes the sample and its box, takes the alleged uniform bound for that box and colour count, and only then chooses a specialization avoiding the corresponding bad polynomial, by the triangular argument of §10. A possibly different forcing grid at each sample with no common size bound would not supply the contradiction.

The check at §11 uses independent parameters for the two tensor factors. Evaluating the two copies separately on $\{0,1,-1\}^2$ gives the Kronecker square of a three-row matrix of determinant two, hence nonzero determinant 64. Choosing the rational specialization after the degree and alphabet bound are fixed yields the claimed nine-point examples. The ordinary comparison on p. 15 uses an exact ideal and is distinct from computing one from real approximation names. No calculation in an external proof assistant, or fixed list of examples, is needed. No unresolved premise remains for ER-C1–C3 at author review.

## AV-ST

**ST-Z0.** In an internal TeX conversion before the following review, a leading minus in the cone expression $C_j(B_j(\eta_{MU}\wedge 1)\mu_j\Sigma^{d_j}u_j-A_j(a_j\wedge u_j))$ was converted into a list marker. This was an error in the conversion. The reviewed Markdown retained the subtraction. The correction confined list conversion to prose. The new manuscript was checked against all 2,626 inline and 138 displayed formulas of its sources, including the subtraction. Its use in the comparison and the subsequent reductions is checked below.

12 December 2026. I found no remaining failed implication in the reviewed chain for **ST-C1, equation (2)**. I found no further mathematical correction needed for this version. The Brown–Peterson interpretation ST-C3 and numerical bounds for the cutoff are outside this assessment.

I compared [the TeX](../research/history/editions/81a4956442d2-308.tex) and [the 93-page PDF](../research/history/editions/254dfb6d0dfa-308.pdf) with the [main manuscript](../research/308-smith-toda.md), [ST-A1–28](308.md) and [ST-R1–3](308-recheck.md). In these sections, the 132 display bodies and 2,457 inline formulas occur in order in the TeX after allowing for whitespace, display numbering and the 28 added heading arrows. I checked the relevant PDF passages, including the rendered formulas on pp. 56, 62, 65 and 83.

* **Comparison of cones and flags** (TeX 540–557, 765–766, pp. 56–57, 83). From $dc=\pi a-\iota b$ the flag attaches with $\iota y=z-c$. Substitution of $c'$ gives $dF_Gz=f_G\pi a$ precisely with the correction $-H_\pi a$ in $F_Gz$. The two discrepancies are $H_\pi a$ and $H_\iota b+dw$, absorbed by extending on $x,y$ by $0,w$. Using the same path on all levels containing the new word preserves the flag. Corrections lie in the old term and leave the quotient generator intact.
* **Moving weights** (TeX 531–535, 557, 569–579, 760–767, pp. 54–59, 82–83). For arity $l$, both residual orders $-ls,-u-ls$ are nonpositive, so the comparison from order zero holds at every weight at each construction prime. The degree-one part of the auxiliary square-zero extension gives the module map in ST-R2. Its free quotient uses $p\lambda+\delta-\alpha$ and $Fi-\alpha$. This invokes actual pair evaluation and the preceding order comparison. It does not substitute a moving weight into (23). Free adjunction propagates the finite list of leading entries, including zeros, on one tail. The slope $2(\nu(\lambda)+m)>0$ in (29) then requires a cutoff only for each fixed index and degree.
* **One pair and equality before inversion** (TeX 393–415, 527–529, 601–624, 637–641, 657–666, pp. 40–43, 54, 60–66). The two resolutions lift the same vertex. The positive free level for $x_j$ is one, even when the sphere dimension and the comparison to the finite Thom carrier grow with $p$. The full $K^{\wedge P}$ evaluation adds no Euler factor. The diagonal of (13) serves vertical stabilization. The opposite Thom twists in (41) cancel. At $w_j$ the boundary row is $-1$, so every transition out of row zero and higher is an equivalence. This gives (36) in the universal cube before evaluation. Equation (33) descends the evaluated equality to (38) with no inversion of the nilpotent target.
* **Variable height** (TeX 630–638, 684–706, 819–844, pp. 63, 68–71, 91–93). For $n>0$ the sphere cost $2(2^n-1)$ plus the largest single auxiliary cost $2(2^n+n-1)$ leaves six coordinates. Equation (44) recovers just the reduction, which suffices. One bottom homotopy at each stage acts on the entire cyclic quotient by linearity. The common cutoff uses the finite tower record only. After fixing $p$ one clears the denominators and compares the finite carriers for that tower simultaneously. Height zero is the Moore case. The fixed predicate table and AC-1–2 support one proof with number parameter $n$.

### SHA-256 of checked files

| File | SHA-256 |
| --- | --- |
| 308.tex | `81a4956442d266352c1adc09ba2176496a3d79c154fdeb069e3b68cff5fdf9ee` |
| 308.pdf | `254dfb6d0dfa0f057fd8df185f881ea340ebb6c8c7b5e205e0aba9b4b4390251` |
| 308.md | `e33f943a340836c51f0d9ad98becd8f447c3226aa16c2c5dc15dc60b223345a6` |
| 308-recheck.md | `2a9159ae0624c8a2333f37a1a9eebf10802a4947345fce0da6a04e105b34c517` |
| 308-smith-toda.md | `9c1526f391eb241270ff5404d94edcad6c915acf70d98beeb51a28b93f10f7ff` |

**Elapsed time.** The final comparison ran from 11:16:39 to 11:20:29 UTC on 12 December 2026, 230 seconds. Estimated allocation was 126 seconds for review, 48 seconds for mathematical checks and 56 seconds for release verification. This interval is additional to the two earlier checks. No token telemetry was available.

## AV-CS

**CS-Z1.** Author review applies to the following version 1.0.0 candidate bytes.

| File | SHA-256 |
| --- | --- |
| `releases/v1.0.0/314.tex` | `60b618cece04a2e7aa8839fc6765c28f80b1c3977ca1e389ecfea716ae1c1b43` |
| `releases/v1.0.0/314.pdf` | `42a07aae451b88dec758d3ebacf1d494e1d1868d01e480b3d48a076724ebb9b0` |

The 126 pages include CS-A01–A38 on pp. 102–111, CS-R1–R5 on pp. 112–117 and the algebra and arithmetic supplements on pp. 118–126. I checked the staged #308 and #316 manuscripts and reviews against the CS-R0 inputs. The source comparison accounted for 4,525 inline formulas and 224 displays. I inspected rendered contact sheets and detailed pages 3, 55, 97, 100 and 116. The CS-X1 replay on the staged script matched the recorded output including rejection of the three negative cases. These are assembly and regression checks.

**CS-Z2 · CS-C1, C2 and C5.** The three assertions on p. 3 include simultaneous sharpness, stronger than the separate witnesses listed in M.1. M.3–M.6 obtain representatives of the coefficient generators before localization. The checker seeks both an attaching vector and a witnessing path using the preceding basis, then takes kernels and cokernels by parity and the witnessed lifts. This proves termination and independence of the bit by induction. In M.7 the Euler exponent works over all finite lens stages. The reduction preserves annihilation of a cokernel, sufficient for the contradiction without preserving injectivity. Iterating on a shortest chain proves the exclusion. The inner descent on finite representatives, the two fixed table enlargements of T.3 and the quantifier order in (G18) match pp. 4–5. AC-1 therefore applies to the single numerical conjunction.

**CS-Z3 · Nilpotence used for CS-C3.** In D.9–D.10 the connective cone concerns the weight telescope. For the append telescope first kill a represented class at a later append stage, then choose a weight stage. The scalar multiple in D.5 suffices since the resulting action is invertible by (D8). No scalar is divided out. For the outer descent the finite part supports both the map and its unit null. After taking power $b$ the lower bound becomes $-bd$ and the next exponent is $bc$. CS-R2–R4 verify connectivity and the unit comparisons in (B5). In G.3 the finite map $1_V\wedge z_k\wedge i$ is killed below $k$ by $V$, at $k$ by injectivity on field homology of the unit into the finite coefficient, and above $k$, including the mod-$p$ test, by $z_k$. H.1 therefore supplies the hypothesis of (D1) for a smash power of this finite map.

**CS-Z4 · Gluing and the common witness.** G.8–G.10 keep the full $Q_m$ inside each naive test. The comparison in (G19) uses the first term and its shift at finite free stages. A fixed line kills each nonnormal term, and (G22) treats every normal conjugate. The common coefficient piece in (G18) precedes all finite tests. Squaring converts this assertion to actual zero, giving the orbit-cell recurrence $b_{i+1}=2b_i+e$ and final exponent $2b_r+1$. G.11 chooses a completed finite stage carrying both geometric comparisons. The finite smash over the proper subgroups survives at $(G,n)$, so CS-C2 forces every required top test to survive simultaneously. The inflated factor handles $G$ itself, including $n=0$ and the trivial group.

**CS-Z5 · Ordinary CS-C4.** The additional assertion (G25) on pp. 100–101 is supported for the finite genuine $p$-local suspension calculus and its idempotent completion in M.1–M.2. The equal residual is needed before passing to $H/N$. In the reverse direction the Sylow mark sum gives exactly the divisibility at $p$ of the orbit diagonal. The resulting cone removes all different residuals. Use (G23) for each remaining conjugate, then induce. The identity coset survives at $H$, while every $K$-fixed coset gives zero. This includes the empty fixed-coset case. For terminology I compared the [published Balmer–Sanders text](https://www.sas.rochester.edu/mth/sites/doug-ravenel/otherpapers/Spc_SHG.pdf#page=8), *Inventiones* 208 (2017), §2(A)–(C), (L)–(N), pp. 290–294. Its generators are orbit suspensions and its geometric functors commute with suspension spectra. No applicable correction surfaced. CS-R5 compares the usual field test on finite objects. This ordinary interpretation is separate from the three PA assertions. It requires no equivalence theorem for arbitrary infinite genuine categories.

**CS-Z6 · Disposition.** I found no outstanding mathematical or required source issue within CS-C1–C3 and C5, and no correction to the candidate paper is needed. All 378 internal link annotations resolved. The cover's link to `verification/releases.md` awaits the release register in the assembled tree. Check that target when the register is staged.

Elapsed from 11:16:44 to 11:20:43 UTC on 12 December 2026 was 239 seconds. Estimated primary activities were 121 seconds for mathematical and source rechecks, 78 seconds for assembly checks and replay, and 40 seconds for recording findings. No separate token or cost meter was available.

## AV-CU

### CU-R1. Final assembly of the Curtis argument

Author check on 12 December 2026. This adds to [the claim, application and findings record](316.md) for the same CU-M and CU-P bytes. The reviewed [TeX](../research/history/editions/3de168086833-316.tex) has SHA-256 `3de168086833dc4002f4b92b4923ccbc5700dd3238371332ff25e51b6622f855`. The [64-page PDF](../research/history/editions/654712acecb8-316.pdf) has SHA-256 `654712acecb83cfdced80026cd24311bdb6aea40a608ae43754503beabb4da8c`. The inventory used here has SHA-256 `63ae168b5b88037ababd369ad711ad491d057d7f761f83ece67ac0b8015579a8`.

**CU-C1, CU-C2 and CU-C4.** Pages 1–2, 22 and 27–30 restrict (1) to $d>0$ and the mod-two image. Each finite lift through $Y_3$ can be tested on a common suspension of carriers enlarged in source-to-target order. The three bars force weight at least eight, contradicting the terminal-stage-zero weight four. In the even stems the first obstruction vanishes. Changing a second lift runs through exactly the cobar boundaries, giving kernel $F^3$. This justifies subtraction of any one detected representative in a stem where one exists. The six finite calculations passed again on the release input. They give the detector dimension and pairing only. Page 29 explicitly leaves the cutoff of 126 to a separate argument.

**CU-C3 and CU-C5.** Pages 30–42 and 46–55 retain the same right-first pairing in (21), the suspended input of (22) and the two restrictions of (24). The absolute primitive on the disk fiber retains the boundary term $\delta c=v_{\rm rel}$. Subtracting the two caps gives (27) up to a sign which vanishes mod two. The functional on the Lagrangian then gives (28) and the translated Gauss sum gives (29), including $q=1,3,7$. CU-X1 through CU-X6 supply the finite comparisons and the corrected normalization argument. The numerical violation traces of §9 and §11.5 use fixed predicates before the conservation argument on pp. 62–64. The finite algebra supplement supplies the sign decisions for the regular representatives.

**Sources and assembly.** CU-S6 remains a final-text access limitation for a historical citation. The arithmetic proof supplies the requisite elementwise comparison internally. It also uses the functional-square convention of CU-S5 without the omitted low-dimensional surgery proof. No preprint or cutoff enters as a required premise. All 1,641 inline and 79 display formulas of the main argument and application supplement match their sources in order after normalizing display whitespace and tags. All 156 internal PDF links resolve. All pages rendered within the checked margins. The cover’s release-register link requires `verification/releases.md` at the final tag. No mathematical change to CU-M was required by this check.

**Labor.** One agent, 11:17:00–11:19:19 UTC. Of 139 elapsed seconds, 0 were new mathematics, 82 were review and 57 were release preparation. Categories are activity allocations. Token counts were unavailable.

## AV-HN

### HP-R2. Post-assembly check of the transfer paper

Author-side check on 12 December 2026. SHA-256 of the assembled files and the records consulted follows.

| File | SHA-256 |
| --- | --- |
| releases/v1.0.0/transfer.tex | 961d8ae3bdc4587a27879313e33c9064d902028274049cebeeb50e43b10c283d |
| releases/v1.0.0/transfer.pdf | 77c441a7a9cc3b8787af3aeae9ebaaac11566c55d24f68ecc9a98ee4d1ab947f |
| research/hadwiger-nelson-core.md | d6c05e68c0ccf5fcf95d3a994dd655d393cc82c534d54c78018bd65052cc5700 |
| verification/planar.md | dab4af6b148f60bd48f593f2bd164b4c56b29029daad41b2eeba5428a5b9a0a0 |
| verification/transfer.md | 6051ec7b11556bcf6deb25ca082933d72c5dac37b70e3cc17ae41059a7c4a2b6 |

**Assembly.** The six body digests in HP-R1 agree with Parts I–VI reconstructed by the splitting rule of the transfer record. In order, all 1,053 inline math bodies agree exactly with the TeX. All 111 displays agree after removing whitespace and separating out equation tags, which also agree. The 44-page PDF contained all 69 named formula labels. The rendered pages 4, 7, 9–10, 14–15, 19, 22–23 and 25–32 were inspected at the relevant claims and estimates. The seven tests of HP-K1 passed again. These comparisons supplement the paper proof.

**Every character.** Pages 7–10, 25–27 and 31–32 preserve HP-A12–A15 and HP-A19. The subgroup basis is obtained by unimodular reduction before extending real phase lifts by rational linearity on its span. The basis itself is rationally independent, so no relation on the physical group is lost. In (12) the untouched coordinate bounds every good suffix projection below in length. In reverse averaging order each new input is a product of an ordinary character and the remaining coordinate character. One retained mixture covers every suffix. The fresh index in (CC21) is averaged over the whole list after freezing the product. Thus the total error is at most $(n-1)\eta+2\epsilon/16+\epsilon/8$, including the bad pairs separately for each test. The unmodified sphere law is common. In (Y6) the same planar estimate precedes the preliminary circle average.

**Domain reading.** On page 26, V §5.1, “any chosen real number with $K(w)\ge v$” presupposes the domain of (CC19). For explicit wording one can use “any real algebraic $w$ in the domain of $K$ with $K(w)\ge v$”. Only $1$ and $x_d=(b^d-b^{-d})/\mathrm i$ are used. Both belong to the fixed algebraic field after adjoining the finitely many generator coordinates. No extension to all physical real inputs or extra hypothesis is required.

**Sizes.** Pages 28–32 give $\log_2 b_{\rm out}\le2^{X^{570}}\le Y_0$ and $Y_0^{100}<h_0$ since $100X^{600}<\lfloor X^{1024}/8\rfloor$. In (Y13) every horizontal term uses a continuation with field operations alone. A single prefix supplies every generator, so a sum stays in a field of degree at most $2^{h_0}$. The product of term denominators gives the bound of HP-A18. Finally $12h_0^3\le2^Z$ and $I^6=2^{6\cdot2^{Z-4}}\le E_2(Z)$ give exactly the two rows on page 4. No blocking issue was found in this scope.

**Time estimate.** The earlier Protocol A planar pass from 10:26:30 to 10:34:58 UTC took 508 elapsed seconds, estimated as 428 review and 80 mathematical elaboration. About 20 additional seconds of the mixed 10:39:05–10:39:37 interval went to HP-R1, estimated as 16 review and 4 elaboration. The remaining activity on other projects is excluded. No separately metered category or token counts are available. The post-assembly check from 11:17:13 through 11:20:09 UTC adds 176 seconds, estimated as 142 review, 14 mathematical elaboration and 20 release preparation. Across these passes the estimated total is 704 seconds, split into 586 review, 98 elaboration and 20 release preparation.

**HP-R3.** The domain change is now incorporated as recorded in [HN-F6](transfer.md). The two applications of the Gram inequality are at $1$ and a real algebraic difference of chord powers divided by $\mathrm i$. For the first application $K(1)$ comes from the chosen event. The second uses the lower bound from the first with the same $K$. Neither argument is chosen as a function of the random word. Thus the common line test and (CC21) still give (P1) on the requisite list. This resolves the only suggested qualification in HP-R2. The lower bound on lengths, retained mass and cap are unchanged in the overlapping-plane and horizontal-slice uses. The recheck of transfer VII with the separate geometry paper is below.

## AV-PL

### Initial assembled candidate

The comparison covers the author manuscripts in releases/v1.0.0 and the application of the transfer theorem to PL-C1 through PL-C3. It does not independently establish the inverse theorem inside the transfer paper.

### Changes needed in the planar manuscript

Line numbers refer to the TeX identified below. The first three items correct inconsistent instructions in the excerpts. The SM proof and the PL supplement already contain the required replacements.

**PF1. TT introduction, line 595, p. 37.** Delete the identification $N_0=N'$ of SM. Use the following text.

> In TT and in the roles of $N$ in O and AA, use the protected $N_0$ of (SC6) and SM §4. Its area is below $\eta$ and it satisfies the sample conditions. The filling argument starts with the original $N$ of (SM9). Only after the actual fillings do we obtain $N'$ of (SM14).

The area estimate $10^{-8}$ on $N'$ does not supply the angular area or the sample traces. Substitution of $N'$ would also put the angular inputs after the fillings that need them. SM §4 and PL-A5 already give the correct order.

**PF2. M §§4–6, lines 278, 294–295, 299 and 314, pp. 14–17.** The excerpt omits (M15) but still states that every connected midpoint component has diameter below $1.95$ using one map at every target. In SM the implication at a fixed scale is conditional on goodness there. Keep the spindle construction and the polygonal argument. Suggested text for the start of §5, up to the spindle formula, is

> Fix a short scale in SM §6. The connected components of the inverse image of each edge midpoint are finite polyhedral sets and hence path connected. Their diameters are below $1.95$ by the definition of shortness. For the spindle used in SM §6 to prove that more than half the scales are short, take the origin and tips

Keep the description through the coordinate differences, replacing the last three sentences of line 295 with “SM §6 translates this spindle by at most $0.005$ in the disk of a common record.” At line 299 work for all $z$ in the inner square and after the exact crossing say “The dominant label is excluded at $z$ if $z\notin N'$ and the scale is good for $z$. SM §6 selects a common label on more than $n/10$ short scales before choosing such a scale for each $z$.” End line 314 with “This gives the contradiction in SM §6.” Drop the references to (M1) and (M15) also in the introduction. The common record and the second pigeonhole in lines 219–222 and PL-A18 supply both quantifiers.

**PF3. Forest and variance.** At line 179 cite TT §1 and PL-A11 for the margins in place of the omitted TT §4. At line 182 cite PL-A5 for the rectangle test. The selected excerpt of SC §1 defines the test but omits its proof. At line 702 replace the old $m=2$ application with “In SM use five ordered families and $s=r/4$. Exclusion is required at good indices for each target, as in SM §§4–5.” The full forest at a pole within $r/32$ works on the whole $s$-ball since $r/32+r/4+\sqrt2h<r/2$ by (SM3). The smaller $r/8$-ball of SM §4.1 suffices for the common component comparison.

At line 679 replace (SC3) by (SM4) and omit the reference to (SC3) at line 644. At line 684 replace the text beginning “In the filling lemma” through the end of the paragraph with “SM §§4–6 use the original $N$ and all the chosen scales for the filling argument.” The single-scale contradiction cited there comes from a different area selection. At line 685 cite PL-E1 for the grid-line modulus in place of M §4.

The excerpts also omit M §7. In place of the references at lines 233 and 979 cite PL-E1–E4 and insert at (M12) the following finite decision argument.

> Translating the averaging squares changes the bounded variance integral by at most a constant times the relative area of the symmetric difference. Thus $V_h$ is continuous with a known modulus. The retained closed rational mesh squares are exactly those containing a rational point with $V_h>v_*$. Real comparisons and these existential tests are arithmetical. Use the mesh over $Q^{+2}$ in SM.

**PF4. Shell references.** At line 244 replace “this improves (23) to” by “this gives”. At line 246 replace the final reference to (5) and (23) by “Conditional on a positive projected radius the planar direction is uniform by rotation invariance. At zero radius both values agree. See Part III §3 of the transfer paper.” Only the planar bound is needed. At the beginning of B §4 identify (CC1), (CC24) and Theorems 1 and 2 as references to the companion paper. Add “Write $I_{ij}=1_{i=j}$ and $L_{ij}=(5I_{ij}-1)/4$ for colour labels, as in its Part I.” The concluding sentence at line 275 can call the near-unit object the auxiliary shell. It is a test on all assignments.

**PF5. Missing claim identifiers.** The supplement starts at PL-A1, yet lines 971–974 refer to PL-C1–C3 and line 981 refers to a baseline above. Introduce the supplement with “PL-C1 is (SM15) for every finite rectangular step colouring, PL-C2 is (SM16) and the shell certificate in B §4, and PL-C3 is the claim for (CC24) in SM after (SM1). The linked verification record identifies the versions used for the computational checks.” Remove “The baseline above fixes both code and mathematical statements.” The cover link to verification/releases.md had no local target at the time of inspection. Include the register when assembling the release.

### Checks and remaining scope

The ten research sources and the PL record agree with the earlier reviewed texts after line-ending normalization. All 179 displays, including the 123 tags, and 2,472 inline formulas in the selected source agreed in order with the assembled TeX after whitespace and display-wrapper normalization. This check includes the incorrect equality in PF1 originating in the new introductory prose. All 444 and 205 internal destination references in the respective 73-page and 44-page PDFs resolved. Rendered spot checks covered the openings, the shell, the affected M, TT, SC and I pages, and the supplement.

The shell formulas agree with Part VII §2 of the transfer paper. The local assignment margin exceeds $215/128-1=87/128$. The ordered matrices in (B11) give $g=3/4$ and radial margin $1/4-(4/5)(3/64)=17/80$. This is a direct proof of (3) in transfer I §2, so no adjustment to $z$ is needed. With $W>0$, the reciprocal-gap test permits $u=2^{q-6}$ since $3/(4W)\ge64r$. At $n=2$ the vertical block is empty. Transfer I and VI use the same $h_0=2^{\lfloor Z/8\rfloor}$, and the smaller graph is covered by (CC24). Its size and description bounds give PL-C3 since $\log_2 Z\le1024 L<T_6$. The companion theorem does not require its Part VII example. I found no further loss affecting this implication after the corrections above.

### Reviewed SHA-256 values

| File | Digest |
| --- | --- |
| plane.tex | ba5fd4bca8ae23caee69ee44ff9d22c646272e081137c1066350795e1b27363d |
| plane.pdf | f2e902a57cf497ee2271d4c623f135b382a86ce1208576b2e75dc8e0b325be02 |
| transfer.tex | 961d8ae3bdc4587a27879313e33c9064d902028274049cebeeb50e43b10c283d |
| transfer.pdf | 77c441a7a9cc3b8787af3aeae9ebaaac11566c55d24f68ecc9a98ee4d1ab947f |

This pass ran on 12 December 2026 from 11:17:08 to 11:21:08 UTC. Elapsed time was 240 seconds on one agent. The estimated activity split was 158 seconds of mathematical and textual review, 46 seconds of mathematical repairs and 36 seconds of assembly and link checks. No repository changes were made.

### Resolution in the final papers

The five mathematical and cross-reference corrections are present. I found no remaining mathematical conflict in those passages or their uses in PL-C1–C3.

* **PF1 resolved.** TT p. 36 supplies the protected $N_0$ of (SC6) for O and AA. SM §4, SC §3 and PL-A5 consistently keep the original $N$ for the fillings. The larger $N'$ first enters after actual fillings.
* **PF2 resolved.** M p. 15 takes a short scale. SM §6 and PL-A18 supply the common record, the spindle with translation allowance $0.005$, then a single dominant label on more than $n/10$ short scales. That leaves an index good for each target before the four-colour contradiction.
* **PF3 resolved.** The variance test now covers $Q^{+2}$ and uses strict rational witnesses by continuity. SM §4 cites the rectangle and margin proofs. SC uses (SM4) and no longer infers a contradiction from just one scale. I p. 43 uses five families and distinguishes the $r/4$ and $r/8$ radii. The ball inclusion follows from (SM3) and the good-index restriction is explicit.
* **PF4 resolved.** B §§1, 4 now specify the projection argument, label convention and companion references. The shell matches transfer VII §2 with $g=3/4$, Fourier margin $17/80$ and $1/u=64r$. The smaller graph in transfer I and VI uses exactly the height parameter in SM, with empty vertical block in dimension two.
* **PF5 resolved in the text.** The supplement p. 60 defines the three claims and identifies the source of the replay versions. The separate cover link still requires verification/releases.md in the release tree. That file was absent locally at this check.

All 179 planar displays and 127 transfer displays retained the same tags and mathematical contents as in the preceding review. The 451 and 205 internal PDF destination references respectively resolved. Rendered spot checks included the changed passages and the shared shell.

| Reviewed file in the release | SHA-256 |
| --- | --- |
| plane.tex | c8845a4fffba72bba2102acda1295bfc0adf3e5c0ee70afb318f59c3ead3ef67 |
| plane.pdf | 1a0a17da00ede882295f5a399feb25a780525d246eebcd94c6066b4a59fbe085 |
| transfer.tex | 7bc292f43c2e749d97e50910c70083a97a44e959e6c490ed4d121cb9ce25c14f |
| transfer.pdf | 8628a320dcb347846832b8d3d5b4fd88ce2f4d894e55bd2118a9d47d8bf2c987 |

Additional review ran from 11:26:03 to 11:26:57 UTC on 12 December 2026. The 54 seconds split approximately into 39 seconds of mathematical and textual review, 15 seconds of assembly and link checks and zero seconds of new mathematical repairs.

## AV-2

**Final disposition.** The candidate references to a missing release register concern the assembly stage. The [register](releases.md) is part of the tagged files. The arithmetic, transfer and geometry papers have their own opening summaries. The parity paper states the strict threshold in its abstract. The printed summaries, assertions and conclusions were checked against the topics above and the [project scope](../PROJECT.md). The joint check preserves the common hypotheses in each use. In particular the plane paper uses the transfer theorem in its direction from input to graph, and the proof of that theorem never assumes its own five-label example.

The equation comparison reads the typeset mathematical text with display whitespace and equation wrappers normalized. It checks for transcription errors. The source programs used to set the pages are not needed to read or build the supplied TeX. The [replay record](evidence/v1.0.0.json) binds the actual TeX, PDFs, research files and checks together. These mechanical comparisons do not establish mathematical truth. The scope is **Protocol_A tracked author verification** for the named claims only.

## AV-RG

**R2-A · 12 December 2026.** I read the assembled [two-layer transfer](../research/history/editions/2ca016e9b341-radicals.pdf) against [RG-A1–A23 and RG-F1–F6](radicals.md). The cover, abstract, reader's guide, table in I, Theorems 1 and 2, (Y5) and VII have distinct scopes. The list used to retain configurations in II can grow with the probe field. The estimate in I uses the pair construction of III and VI. The certificate enters that argument only through the gap bound on periodic tables. The graph bound therefore remains uniform in $n,u$. The result for real sites carries the hypotheses in I §2.

I rechecked IV §5 through V §1 with the common denominator chosen before the field size, including degree one of the algebra, reducible quadratic input, complex idempotents and $D=2$. I checked the orders in the two-basepoint walk, the two losses in the midpoint count and the passage from the per-coordinate lower bound to the common upper bound in V §§2–3. No use of group closure for the rational tag list remains. The new frequency cap was substituted into (9), the suffix construction, the rational circle sample, (RG5)–(RG7) and the dyadic isolation estimate. The integer sampling witnesses and inward rounding in VI §3 also cover the repeated replacements with one arithmetical predicate.

I checked the angular units and signs in (RG8)–(RG9) against the verifier, recomputed the gap and grid in VII §1, and checked the use of (SM16) against the unchanged R1 plane PDF and the estimates at (B8)–(B11). The width of the near-unit annulus is used only to prepare the local test. I checked the two drawings against their point and edge data, including the translated heights in VII §3. Changed callers of the numeric validators are covered by the full replay. The earlier R1 verdicts remain bound to R1. The later spatial and other working proposals are outside R2.

The additional author-side checks covered the progression with rational tags, the pair construction, then the new all-length inverse estimate and the strengthened progression. Their mathematical findings and the versions they concern are in RG-F1–F4. I rechecked the changes after those passes. The released paper is 54 pages. The comparison with the mathematical source found all 1,823 inline expressions and 173 displays, with 100 equation tags. The PDF check covered 263 link annotations including 18 distinct URIs, internal destinations and paths in this repository. The external web resources are comparison links. The PDF was rendered for layout inspection. These are transcription and assembly checks.

| File | SHA-256 |
| --- | --- |
| [Manuscript](../research/hadwiger-nelson-radicals.md) | 6366a09d83c8531ac2a8f4286b686d75818f12e074c1daef3c5e6f648273c8d2 |
| [TeX](../research/history/editions/N493.txt) | f7a83dcf130b96bbb683d6d807d426136d56ce296ae7eaf86a1c8b0f29fab18a |
| [PDF](../research/history/editions/2ca016e9b341-radicals.pdf) | 2ca016e9b3414330102fc2c49b10333e791026b53c4ac8d9be6d96f3e6aeb0d9 |
| [Compiler](../scripts/hn_radicals.py) | 7e7be90f569f1b6962681332718b2748106a87c430f48742040e5500922c2475 |
| [Finite checks](../scripts/check_hn_radicals.py) | df5a926f2cfe699a1b5ed78179c4177a066f29ba33ec4e0f142c0873634153e4 |
| [Tests](../scripts/test_hn_radicals.py) | 7fcf6eb937b6f89e32c02d8fd36506ab6862ce5813aef16ee22da95901093935 |

The [R2 record](evidence/v1.1.0.json) binds the rest of the checked files. This is **Protocol_A tracked author verification** of RG-C1–C6. No known required mathematical or source check remains unresolved within those claims.
