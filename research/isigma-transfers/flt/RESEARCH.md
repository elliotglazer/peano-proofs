# Research guide to Fermat's Last Theorem with $\Sigma_1$ induction

19 December 2026 UTC. This guide covers the first intended edition, `flt-isigma1-v1.0.0`, and its development. The [edition record](EDITION.md) gives the file digests, status, mathematical checks and test commands. See the [project brief](../PROJECT.md) and [collection guide](../RESEARCH.md) for the larger project. Earlier PA releases retain their own results and histories.

## Question and result

Does first-order arithmetic with induction for $\Sigma_1$ formulas prove one sentence excluding $x^m+y^m=z^m$ for positive integers $x,y,z$ and variable $m\ge3$? The [article](flt.tex) gives such a derivation. The [proof](F.tex) obtains an intermediate inequality for positive coprime $a,b$ with $a+b=c$,
$$
 c\le K_{\rm F}\quad\text{or}\quad c^2\le\operatorname{rad}(abc)^3,\qquad
 D_{\rm F}=2^{2^{2^{1094}}},\qquad K_{\rm F}=2^{D_{\rm F}} .
$$
Here the radical is the product of distinct prime factors. The proof uses $\mathsf{WKL}_0+\mathsf B\Sigma^0_2$ with set parameters through §7. Section 8.1 returns the universal computation-record version of the inequality to $I\Sigma_1$. Sections 8.2–8.3 reduce Fermat to one bounded calculation. Wiles's theorem in ordinary mathematics certifies the success of the generator on those closed bounds. Its complete numerical output has never been expanded here.

## Development and evidence

### 1. The starting arguments

The [bibliography](F-bib.tex) and [source ledger](F-record.md#identified-sources) identify the editions and their evidence. The following links fix the public project revision at `6edd00c8bd8b5f804e899241593ad09293353378`.

* [P, v1.26.0](https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/releases/v1.26.0/flt.tex) gave the two routes in PA. Its [findings](https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/research/flt/FINDINGS.md), [descent notes](https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/research/flt/checks/small.md) and [finite proof and Wiles notes](https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/research/flt/checks/wiles.md) explain the difference between bounding a number of exceptional scales and enclosing every candidate in one standard box.
* [A, v1.28.0](https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/releases/v1.28.0/abc4.tex) supplies the four-exponential scale $168N+590$ and finite algebra. The transfer fixes $N=3$. The [earlier objections](https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/research/abc/FINDINGS.md), [scale calculations](https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/research/abc-three/four/checks/wt4-author.md) and [polarization arguments](https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/research/abc-three/four/checks/wt4-polar.md) are relevant to that choice.
* [E, v1.28.0](https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/releases/v1.28.0/erh-isigma1.tex) supplies the weak-theory price comparison and conservation argument. The [companion](https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/research/erh/erh.tex) numbers the relevant sections P1, P2 and F1. See also the earlier [logic](https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/research/isigma1-review/erh/01-logic.md) and [adelic comparison](https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/research/isigma1-review/erh/05-adelic.md) checks. No statement about zeros is needed.

### 2. Feasibility and working arguments

The [initial study](FEASIBILITY.md) is a proposal preserved at its original scope. The direct one-row height comparison of P would require transferring another table construction. A radical exponent of two could leave the quintic case. At index three the strict comparison $2r>9$ works at every prime $r\ge5$. The remaining issue was the prime choice under restricted induction.

The original [working calculations](F-notes.md) develop this choice. F-N1–2 distinguish standard cutoffs from merely existential ones and identify the demand on rational tensors. A one-sided residue estimate loses the lower bound on the target. F-N3 replaces a charge for every intermediate lift, whose number could grow with $p$, with one charge on each completed output. F-N4 precomputes the comparison lists for paths and preserves the same pairing and inverse on repaired layers. F-N5 isolates the excessive degree growth of successive last-slot determinants. That growth can enlarge the final prime threshold. The separate normal form determinant and its low rows give the degree needed before the prime is known. F-N6 freezes target weights and digits, then proves the two representatives and simultaneous jet conditions. F-N7 derives the exact arithmetic checks.

### 3. Manuscript and application checks

The [author record](F-record.md) tracks the first assembly, intermediate digests, corrected statements and the original 32-page build. Its F-A01–15 table maps the source proofs to the actual consumers. The subsequent notes contain original mathematical arguments at the indicated scopes.

| Note | What to recover or reuse |
|---|---|
| [Prices](Review/prices.md) | Explicit $\epsilon$, width and format bounds, a finite menu of primes, lifting of both rank factorizations, exact copying and the error total $(4m+3)\epsilon$. |
| [Elimination](Review/elimination.md) | The two different determinant lists, the finite normal form cutoff in E2, specialization by coordinate determinants in E4, and the path and rank estimates. |
| [Contacts](Review/contacts.md) | Weighted surplus, derivative losses, realization of the labels and the strict tower comparison. C5 also proves $Z>2r$, allowing the optional additional restrictions $Z^5\le K_{\rm F}$ and $(2r+1)^r\le K_{\rm F}$. |
| [Box](Review/box.md) | A coding of power graphs and a direct derivation in Robinson arithmetic of the particular conditional box. The proof of totality and the uniform implication use $I\Sigma_1$. |

The list $[0]$ disproves a bound on product norm stated for arbitrary nonunits. The manuscript now requires [nonzero nonunits](F.tex#L2337-L2340), exactly the factors encountered when splitting a nonzero element. [Box §3](Review/box.md#3-the-two-descents) explains the correction. The earlier proof hash and the new hash are compared in [F-V03](EDITION.md#f-v03-version-and-disposition). All passages examined by Prices are unchanged. The reviews of Elimination and Contacts identify both versions. The original studies and verdicts remain intact.

### 4. Separate improvement

The [optional TeX corollary](Review/contacts.tex) belongs with [C6](Review/contacts.md#c6-exponent-and-optional-improvement). On a separate copy it can be inserted after §7. It reruns the construction with $s=1024$, $R=2^{122}$, $B=2^{748}$ and $n=k^4$. These choices give $874$ with the cubic height comparison, or $873$ using the sufficient threshold $H>\exp(10000X)$. The same distinction on the original scales gives $1094$ and $1093$. The article retains $1094$ throughout to match A. Failing a sufficient inequality at the smaller number does not show that the corresponding conclusion fails.

## Reproduce and continue

1. Start in this directory with the [master](flt.tex), [body](F.tex) and [references](F-bib.tex). For a local reading build use `tectonic --untrusted --only-cached flt.tex` with a populated bundle and Latin Modern Math. The [collection checks](../CHECKS.md) record the reading build environment. Use the edition manifest for the delivered PDF. The digest in F-V02 pertains to the earlier build.
2. Compare the LF digests in [EDITION.md](EDITION.md). With PowerShell 7.7.0 run the [original exact check](F/check.ps1) against [its 15 lines](F/check.txt), then the [separate check](Review/contacts/check.ps1) against [its 33 lines](Review/contacts/output.txt). [F-C02](EDITION.md#f-c02-computations-and-controls) gives commands and controls. Both are supplementary arithmetic checks.
3. For further verification, follow E §§6–12 through the simultaneous finite diagrams. For a formal treatment, start with the power record of Box §2 and the witness tables of Elimination E2–E3. To pursue a smaller bound, check every change to the scales in Contacts C6 through F §§3–7 and retarget all four closed powers in §8. An economical expansion of the final derivation and any lower bound on required induction remain open questions here.

**Coverage.** The linked feasibility study, working calculations, author record, four review notes, optional proof and two input/output pairs are the available original research material for this transfer. This guide and the edition record are later editorial documents. F-O06 gives the digests of two preliminary source states whose separate typesetting snapshots were not archived. The available proof and notes retain the substantive mathematics. No missing snapshot has been reconstructed or counted as reviewed. The guide makes no claim of full historical recovery beyond these files.
