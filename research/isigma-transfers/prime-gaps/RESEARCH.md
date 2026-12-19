# Research guide to the 156 bound with Σ₁ induction

19 December 2026 UTC. Intended version `gaps156-isigma1-v1.0.0`.

[Project](../PROJECT.md) · [Original study](FEASIBILITY.md) · [Manuscript](prime-gaps.tex) · [Reading copy](prime-gaps.pdf) · [Mathematical edition](EDITION.md)

## Start here

The fixed target is the existence of consecutive primes above **any** bound at distance at most 156. The paper proves the stronger assertion that every sufficiently large integer $x$ has such a pair strictly between $x$ and $2x+156$. It does not bound the next gap after every prime. The opening project questions G1–G3 in [the collection's findings](../FINDINGS.md) describe the earlier stage. For this edition see [the final arithmetic argument](EDITION.md#arithmetic-of-the-combination).

The proof has two separate sources of uniformity and one fixed calculation.

1. [G1](G1.tex) works over $\mathsf{WKL}_0+\mathsf B\Sigma^0_2$ with set parameters. It treats arbitrary prime, extension degree, tensor power, cover and coefficient precision. The result is precisely [PG's predicate][ktest] for ranks two to four, the mixed bound $27\sqrt p$ and the four-kernel bound $10^9/\sqrt p$ with **either** good endpoint. Its refutation has a finite integer test.
2. [G2](G2.tex) takes those inequalities at the varying prime divisors of a modulus. It proves distribution for the required convolutions and bands, then identifies the lower bound on the normalized average of $rH-D$ with the restricted integral $\mathfrak L$, up to an arbitrarily prescribed fixed error beyond one threshold. $D\ge0$ and $D\ge H$ force at least two prime translates when the summand is positive. Bounded search then gives a consecutive pair.
3. The ordinary inequality [PG Theorem 1.5][pg15] gives $10^{18}\mathfrak L\ge72944011408252$. The [specified lower sum][mesh] at $m=2^{30}$ loses less than $10^{-5}$ and so exceeds $1/20000$. Its successful calculation has a finite arithmetic proof on numerals. Only $l(m)\le\mathfrak L$ is needed inside the comparison. The eventual error $1/40000$ leaves a strictly positive average. This step uses no uniform claim in arithmetic about the quadrature software.

Both the universal estimate and the implication to the eventual assertion pass separately to $I\Sigma_1$ by the [model argument in IE Appendix A][cons]. For the implication one needs the $\Pi^0_3$ conclusion of that proof. The implication itself is $\Sigma^0_2$ since both prime searches are bounded and a failure of the estimates is existential. [The wrapper](prime-gaps.tex#L73-L80) combines the two conclusions.

## How the argument developed

**17 December 2026, earlier PA project.** All public paths here use `6edd00c8bd8b5f804e899241593ad09293353378`. Use [pg156-v1.0.0][pg], TeX `ad8bad1621b2eb69ab259cace776b9589469a71bbcd8d87460bbbc650d5b26a6`. The [original research inventory][research] preserves the [first assembly][firstassembly], both source differences [H55][draft55] and [H57][draft57], then W60, W95, W103, W116 and W256. The first three assemblies overstated what a proof by reference could establish. The conditional drafts separated the field, distribution and numerical obligations. The [versioned findings][history] explain their scope and the changes to PG156-1. The [source concordance][sources] distinguishes external antecedents from arguments actually proved.

Read the [curve notes][curves] on frames, arithmetic Frobenius and even-order groups with the [distribution sheets][distribution] on signs, diagonal terms and exponent margins. [Quadrature][quadrature] treats the failed mixed scaling of a node and its weight. [Frequencies][frequencies] treats the unsuccessful short absolute tail at 192 frequencies, the change of center, reflected lines, power sums and mesh count. [Integer parameters][integers] treats directed rounding on the full vector lengths and both comparison budgets. The [additional calculation sheets][calculations] were prepared for the earlier handoff. They are distinct from the retained assemblies.

**Initial transfer study.** [FEASIBILITY.md](FEASIBILITY.md) is the original study, with its former open issues and estimate of effort. It identifies the fixed numerical witness, gives a direct recurrence for polynomial systems and proposes tests for marked lifts and arbitrary tensor powers. It also considers a conditional disk argument from cyclotomic exclusion. The final proof supplies a direct small-conductor argument and uses the stronger conservation conclusion for the interval version. The earlier collection revision `0edd90f95f5d3c9b582be00ca9c4c1b9f97ed9a9` preserves a reading copy at its then current stage. Use the present file identities for subsequent revisions.

**Geometric work.** [G1-notes.md](G1-notes.md) is the mathematical development, and [G1-record.md](G1-record.md) supplies the claim list G1-A through G1-L and changes R0–R10. The first complete G1 source was `073df4e5…`. These are the principal changes that matter when resuming the proof.

* A uniform bound for arbitrary bad monomial sequences in varying dimension runs into $F_{j+1}(t)=F_j^{\circ(t+1)}(t)$. This warns against importing the generic termination argument. It says nothing about independence of this theorem. Full-degree monic pivots, saturation of a single endomorphism and two finite jet comparisons suffice. The [module calculations](Review/modules.md) include size recurrences. The notes also preserve a different monogenic construction of symmetric powers.
* The initial group envelope still needed its component structure. Direct infinitesimal equations now use a rational trace form and scalar remainders at unbounded tensor degree. Only the bounded-rank second moment needs splitting. The [tensor review](Review/tensors.md) explains the mixed-multidegree and Hom corrections.
* An enumeration of the first list known to be universally complete would need an unavailable decision. On the cover killing the coefficients the Kummer character count gives a positive stopping rule. The generic Smith loss $E$ gives the stable reduction from precision $a+E$. See [the Jacobian and frame calculations](Review/jacobian.md) and the [additional reading of the finite-field proof](G2/G1-audit.md).
* In `ba268f99…` finite generation over the parameter ring was clarified by a least-valuation minor. After the inhomogeneous membership and nonreduced-base changes in `a3b77bbd…`, `729aafeb…` used the shorter Laurent calculation $v=zTv$. Both arguments survive in the notes. The [algebraization review](Review/algebraization.md) gives another finite grid argument. The [specialization review](Review/trace-sheaves.md) gives a second proof of the lattice injection by finite row spans and checks the character conventions. A solution at every order does not ensure every auxiliary tuple lifts. The two actual section bases and unique map coordinates give the stronger property.
* Incorrect display openings in `71336371…` affected the theta, stable reduction and presentation equations. They were restored in `f7e36c93…`. The [complete-sum reading](Review/complete-sums.md) at that revision follows the signs and changed poles and even gives smaller optional constants. The final `40197198…` clarifies the finite free algebra before specialization and the generic nonzero Hensel algebra. Its local constants agree with PG. The [edition](EDITION.md#from-finite-presentations-to-the-local-estimates) checks the combined use.

**Analytic work.** [G2-notes.md](G2-notes.md) contains the choices of constants, contour alternative, discontinuities, probe inversion and two arithmetic calculations. [G2-record.md](G2-record.md) preserves the successive checks and changes F1–F9 from the continuous draft `ef9011e9…`. A fixed exceptional branch for one chosen conductor exponent replaces the use of an ERH hypothesis. [The conductor review](Review/conductors.md) includes the rational mesh variant. The alternative [Goldbach implication][gb] is confined to a remark. The [distribution review](Review/distribution.md) traces the two-period calculation down to the rows with just one millionth before division by eight.

The assembled reading at `d44918e3…` was followed by the explicit dyadic box at `25d31129…`. Reduced ratios alone do not give the required spacing. At `bf33921d…` the two factors lost on reflection, the pointwise totient estimate and the units of the terminal margins are explicit. The [sieve review](Review/sieve.md) supplies the direct inverse supported on positive marks, now in G2:probe. It also proves that the old two prices cannot be reused on the reduced supports. The [numerical review](Review/numerical.md) distinguishes the original enclosure proof from recombination of exact dyadics and proves agreement of the restricted scalar and mesh.

**19 December 2026, joint reading.** [EDITION.md](EDITION.md) records the transfer after the last corrections, including the application of the three complete sums in the four ranges, the reciprocal prices, the signed comparison, conservation and extraction. This guide and the edition record are editorial additions. The notes, scripts, earlier verdicts and their reported versions are original project records, each at its stated scope. Neither addition replaces an underlying notebook or certifies a new native run.

## Reproduction and further work

Use the public checkout at the pin above for PG and IE. Compare the LF digests below with the article files and [the edition table](EDITION.md#statement-and-sources). For a reading build in a fresh directory place `prime-gaps.tex`, `G1.tex` and `G2.tex` together. Use a Unicode TeX engine with `unicode-math` and `latinmodern-math.otf`, repeating the master until the table of contents and cross-references stabilize. The reading PDF is a derived artifact, outside the mathematical source hashes here.

1. Check [PG's 55-entry manifest][pins] (SHA-256 `3f7578e8a732c68eb8c9635088a89b9a7cdef21dc3c0587967956a96dd25e0ab`) against raw bytes relative to the root of the public checkout. [The PG register][comp] describes each program in the [script directory][scripts]. The [claim inventory][checks], [recorded arithmetic][arith], [enclosure output][live], [stored-data output][offline] and [original receipt][receipt] separate what was verified in the full run from smaller subsequent tests.
2. For the numerical files use [parameters][numbers], [shell intervals][shells], [Gauss table][gauss], [mask bounds][masks], [Fourier moments][bands], [contraction bounds][contraction], [radial report][radial] and [paired frequencies][paired256]. Use an arbitrary-precision integer parser. Decimal-to-binary64 conversion for the paired rows uses nearest with ties to even. The earlier evidence includes the full comparison with the actual vector lengths and orderings. No native binary belongs to this transfer.
3. [The integer substitutions](G2-notes.md#integer-substitutions-for-the-distribution-estimates) and [the two-mark polynomial calculation](G2-notes.md#independent-polynomial-calculation-for-the-two-marks) have runnable ECMAScript 2020 excerpts. [G2-C2–4](G2-record.md#computations) gives extrema, the endpoint arithmetic and the effects of the deliberate divisor and sign changes.
4. The additional two checks below use CPython 3.12.16, the standard library and assertions. From this paper directory set `PUBLIC` to the public checkout and `ZIP` to the [archived numerical input][archive] with SHA-256 `356e3b1e6a5bc5b8177694fff1e8a786735658d92a7b67b98186470122a3fbcc`. The price check needs just the checkout. The second reads the ZIP as data without extracting it.

~~~sh
python -B Review/sieve/check_prices.py "$PUBLIC/research/prime-gaps-156/data/numbers.json"
python -B -X utf8 -I - "$PUBLIC" "$ZIP" < Review/numerical/endpoint.py
~~~

Compare [the price code](Review/sieve/check_prices.py) with [its output](Review/sieve/output.txt) and the [two-sided derivation](Review/sieve.md#4-an-independent-two-sided-check-of-the-prefix-prices). Expect all 3189 prices to pass and 174 to fail below the lower endpoint when the corrections are removed. Compare [the endpoint code](Review/numerical/endpoint.py) with [the command, digests and exact output](Review/numerical/RUN.md). At scale $10^{18}$ the required upper cost is **954976963730268195**. A different auxiliary budget gives **954975308723322911** and would change the proof. With the required budget, the three costs subtracted after the signed integral are $19679649802718$, $302887000899400$ and $135521313791279$. Expect a margin of $72944011408252$ and a strict lower bound of $62944011408252$ after the mesh error. Reversing frequency pairs, using a negative radius or lowering either radical cap by a unit fails the corresponding test.

**Recovery and limits.** The original ZIP and the very large intermediate arrays of the native calculation are outside this directory. The PG data and selected outputs above preserve the evidence used here. The ZIP is necessary for the full identity comparison. The derived arrays would require the separate historical generation procedure and its specified numerical environment. The stored sums alone cannot establish the outward enclosures. The full rational mesh and numeral derivation were specified mathematically and never expanded. Some intermediate working revisions are identified by hash and change record only. No claim is made to recover all transitory edits. No research text was reconstructed from conversation for this edition.

For a further check start with the largest original uncertainty of interest. For specialization, vary the nilpotent auxiliary variables and verify that the chosen basis still lifts. For the sieve, retain the common support witness before Fourier separation and re-evaluate S18 and S79 before changing a cutoff. For a numerical change, follow the signed expression back through PG I–L, keeping the two reflected copies, norm restoration, 511 multiplicity and corrected prices together. The sharper 192-frequency premise N3, a practical value of the onset $x_0$ and a proof-assistant derivation remain separate questions. None is needed by this argument.

## File identities

These are the LF SHA-256 digests of all article sources, earlier notes and review artifacts included in the mathematical reading. The two editorial files and derived PDF are deliberately outside this list.

| File | SHA-256 |
| --- | --- |
| [prime-gaps.tex](prime-gaps.tex) | `0fccbdbfd4f1ec336ff441d7e73746287c8b74f856a348a7321de52ee540368e` |
| [G1.tex](G1.tex) | `4019719898dd8f67322f2f60d3113914da89323cdb4cda06d15954065d95caa4` |
| [G2.tex](G2.tex) | `bf33921d7ea52ec4a6fb22c6843d70c6f11dbf3eb48953dc4672cd17d35ec410` |
| [FEASIBILITY.md](FEASIBILITY.md) | `502509a74ecfffaa3d69dbfb7d522ddb1417b97e6d44d6faeb29eb740c449359` |
| [G1-notes.md](G1-notes.md) | `da322da8df110dfe38c76105b8126856889ca0369c3a31715205f0750693ed8b` |
| [G1-record.md](G1-record.md) | `8b43189272385b72e93fae0b4436c681bcb11409fe5cfe144a075e4ae10082d0` |
| [G2-notes.md](G2-notes.md) | `5e4d5e79cd29059c8945a335fb5243cf9c991521883a8ff8ad6b89a85aad37ac` |
| [G2-record.md](G2-record.md) | `7c1a6e0beaa7056319c835d738709af47684ad1caa1defb2797cb68ec99099b5` |
| [G2/G1-audit.md](G2/G1-audit.md) | `05bb7bdec40f5732b663c5033f2d51da51efe81b467c1e163e1858a153cf90dc` |
| [Review/tensors.md](Review/tensors.md) | `d8f78cd38102a9413d11e696e129e23fd6423030e63f22183ab595faa3df79d3` |
| [Review/modules.md](Review/modules.md) | `d75ebca652e9a6cce839901abbe2441e3e765637730a560fe9246ccb41293618` |
| [Review/jacobian.md](Review/jacobian.md) | `b43f3428e33bdcd11b2fdf36f10e0fff84545fd32d6dc3869260bbc910c312cb` |
| [Review/algebraization.md](Review/algebraization.md) | `bc524eb570802effd17da2cfe0f58726efcf43c676ec0d6a24ec848f42638439` |
| [Review/trace-sheaves.md](Review/trace-sheaves.md) | `2277cba161b7fd71f289a4f58a0c8bc88e527c8d69f50b396700fa01cc397567` |
| [Review/complete-sums.md](Review/complete-sums.md) | `8ffdea787567edb50ecafdfe68b488c88992170e7a5822cd21ce27b4296c1c13` |
| [Review/conductors.md](Review/conductors.md) | `189a72bcee30aa16a6d44eecd9ae7b23335d9a1ae904e56cf15055373205d11d` |
| [Review/distribution.md](Review/distribution.md) | `53bccf0545a6033ed16341381a1253bb230bf341f136b3835cd0b5cf73dd9db2` |
| [Review/sieve.md](Review/sieve.md) | `fd8e40c79f6b7f264f59dc0d4a22735bc5312a4beb5b86830036c9b1540490a9` |
| [Review/sieve/check_prices.py](Review/sieve/check_prices.py) | `f3a655b1fcfd491b290c0f376c21d41b44a62838d4085eeb6d6df4b4723fe5cc` |
| [Review/sieve/output.txt](Review/sieve/output.txt) | `5792f7a9dca5a7b9211aa6c2fd5a7d8b47cfb177704903be12b405ea83c1f58f` |
| [Review/numerical.md](Review/numerical.md) | `9945ae1b450dcddb41e2f6860b3f2aecb9fa99775023396f202f2d36d04496ef` |
| [Review/numerical/endpoint.py](Review/numerical/endpoint.py) | `3f85f087ab8a39522f6b834252e6fc22b67a20cc8c9c730d3b217d6a43e608a2` |
| [Review/numerical/RUN.md](Review/numerical/RUN.md) | `9f29635e9901991d1a50a9da2dc66c8db7e2ac07dbd1afa2f3de444fc35c2ef2` |

[ktest]: https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/releases/pg156-v1.0.0/prime-gaps-156-pa.tex#L2660-L2744
[pg15]: https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/releases/pg156-v1.0.0/prime-gaps-156-pa.tex#L213-L244
[mesh]: https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/releases/pg156-v1.0.0/prime-gaps-156-pa.tex#L5140-L5448
[cons]: https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/releases/v1.28.0/erh-isigma1.tex#L16190-L16388
[pg]: https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/releases/pg156-v1.0.0/prime-gaps-156-pa.tex
[research]: https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/research/prime-gaps-156/RESEARCH.md
[firstassembly]: https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/research/prime-gaps-156/notes/first-assembly.tex
[draft55]: https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/research/prime-gaps-156/notes/draft55.diff
[draft57]: https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/research/prime-gaps-156/notes/draft57.diff
[history]: https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/research/prime-gaps-156/REVIEW.md
[sources]: https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/research/prime-gaps-156/SOURCES.md
[curves]: https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/research/prime-gaps-156/notes/curves.md
[distribution]: https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/research/prime-gaps-156/notes/distribution.md
[quadrature]: https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/research/prime-gaps-156/notes/quadrature.md
[frequencies]: https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/research/prime-gaps-156/notes/frequencies.md
[integers]: https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/research/prime-gaps-156/notes/integers.md
[calculations]: https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/research/prime-gaps-156/notes/calculations.md
[gb]: https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/releases/v1.28.0/goldbach-isigma1.tex#L1047-L1204
[pins]: https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/research/prime-gaps-156/SHA256SUMS
[comp]: https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/research/prime-gaps-156/COMPUTATIONS.md
[scripts]: https://github.com/elliotglazer/peano-proofs/tree/6edd00c8bd8b5f804e899241593ad09293353378/scripts/prime-gaps-156
[checks]: https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/research/prime-gaps-156/CHECKS.md
[arith]: https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/research/prime-gaps-156/arithmetic-output.txt
[live]: https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/research/prime-gaps-156/enclosure-output.txt
[offline]: https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/research/prime-gaps-156/offline-output.txt
[receipt]: https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/research/prime-gaps-156/data/receipt.json
[numbers]: https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/research/prime-gaps-156/data/numbers.json
[shells]: https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/research/prime-gaps-156/data/shells.tsv
[gauss]: https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/research/prime-gaps-156/data/gauss.tsv
[masks]: https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/research/prime-gaps-156/data/masks.json
[bands]: https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/research/prime-gaps-156/data/bands.json
[contraction]: https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/research/prime-gaps-156/data/contraction.json
[radial]: https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/research/prime-gaps-156/data/radial.json
[paired256]: https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/research/prime-gaps-156/data/paired256.txt
[archive]: https://jihaoliu.org/papers/prime-gaps-156-verification.zip
