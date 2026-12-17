# TG-EQ. ERH source and arithmetic audit

17 December 2026. This is a scoped mathematical review for Protocol A of the ERH material used in the proposed ternary Goldbach discharge. The [project statement](PROJECT.md) fixes the boundary. The reviewed calculations support the interfaces below. No unresolved defect was found in this scope. The corollaries still depend on the proposed proof of the full exclusion in E. This review does not supply the later tensor argument or the logic of the conservation theorems.

## Editions and application

A bare number after a source letter is a one-based line of that TeX file. The linked review notes are original records of this pass, with the historical evidence identified below.

| Key | TeX checked | SHA-256 |
| --- | --- | --- |
| E | [ERH in $I\Sigma_1$, v1.28.0 candidate](../../../../releases/v1.28.0/erh-isigma1.tex) | `4b3771ce84bca78b2643326f93705454d5a8074c5253e03d6255412374747f63` |
| G | [Ternary Goldbach in $I\Sigma_1$, v1.28.0 candidate](../../../../releases/v1.28.0/goldbach-isigma1.tex) | `e3ef0ac0feb135684e9a767702bbfed74e769232378a65360c3e73760127e524` |
| P | [PA working manuscript, 16 December 2026](../../../erh/erh.tex) | `1adbee0ade9391ff1dcec426e2300db77e37751b11ff02fc1f772c794adcd6cd` |
| R | [Earlier research version of E](../../../isigma1/erh-isigma1.tex) | `f8f6927801819ec9de5a0f25fda1e1634d3356d689fcdc74740567a151627167` |

**TG-EQ01, TG-EQ12.** G 111–160 and 3660–3676 use exactly E 83–99, the universal exclusion of the record in E 2006–2132, for the external discharges. An accepting computation trace and the input record are distinct numerical objects. The same Cantor pairing order, signs, polynomial coefficient order, rational conventions, finite lattice search, initial format checks and strict inequalities apply. The conductors in G satisfy $d^2\le12n$. The degree in the record for such a conductor is $\varphi(d)$. The argument in G only needs that a zero of a primitive completed function off the line gives a record. It proves that implication in its own theory using an interior disk and two separate errors, as detailed in [TG-EQ12](analytic.md). It never appeals to E's stronger analysis for that implication. Conversely the proposed theorem of E excludes every such numerical record and so suffices by instantiation, without asserting soundness of another theory inside arithmetic.

**TG-EQ19.** P is exactly the content with Git blob `71150d28b816c1bbf61127aa79af385f6b254f98` specified in E 16557–16561. P 87–90 explains its status. E 524–528 asks for P's mathematical calculations and separately gives the induction arguments in $T$. The references to OpenAI in P 841, 2162 and 2490–2497 identify methods and intended applications. P N1–N4 derive their inputs here from field and ideal arithmetic, finite group calculations, theta continuation, the finite contour argument and the sampling estimates. They do not require an unproved theorem of that preprint for these steps. The PA conclusion and the arbitrary comprehension allowed for some of P's tables are outside this dependency. The [inventory for P](../../../erh/CHECKS.md), in particular ER-01 and ER-04–08, is useful for orientation. Its unfinished review of later material does not provide a proof of the universal exclusion.

## Claim and source ledger

The cited lines are all direct citations in E 522–4112. The linked entries also cover the uncited steps, their hypotheses and the conclusions needed at later locations.

| Entries | Claim checked in E | Direct citations and available calculation |
| --- | --- | --- |
| [02–03](fields.md) | 522–764, matrix traces, root tables, integral lattices and ideal factorization | 524, 539, 590, 639, 704 use P §§3.1–3.2. Root tests, bounded monic factors, residue indices and norm valuations are finite. |
| [04–07](fields.md) | 765–1349, box lemma and cyclic reciprocity | 819, 1209 use P N1 and N1.4. The two index bounds and the auxiliary cyclotomic map identify arithmetic Frobenius outside the finite omissions. Only ray functions already defined are needed for the pole calculation. |
| [08–11](analytic.md) | 1350–2005, analysis, zero lists, continuation and the boundary | 1404, 1552, 1569, 1600, 1669, 1760, 1816, 1878 use P §2.4, §3.2 and N2. Finite lists are made at given heights. The ray group and the unit lattice precede the reciprocity identification. |
| [12](analytic.md) | 2006–2232, exactness of the arithmetic record | 2009, 2078 use P §3.2. P gives the decoded mathematics. E fixes the numerical convention and its trace. G 863–1135 uses the same convention. |
| [13–14](analytic.md) | 2233–2608, poles, finite weighted counts and intervals | 2372, 2401 use P N3.1–N3.2. Fourier inversion and the centered disk calculation apply on finite contours, including multiplicities and common cutoffs. |
| [20–23](grid.md) | 2609–2954, grid and bounded list of records | E's zero margin, explicit error terms and search recover an accepted disk from a failed grid without a separation estimate. |
| [24–27](grid.md) | 2955–3389, the two integer implications | At height $\lceil\sqrt n\rceil+7$ a grid implies the inequalities at $n$. The inequalities through $2^{1024MB_M}$ recover the grid at $M$. Both transfers use E 16399–16406. |
| [30–33](integer.md) | 3390–3595, computing the norm and changing the discriminant bound | The index correction precedes the residue count. Replacing $D$ by $b_f$ requires a fresh reverse bound with primed parameters. Polynomial cost uses the value of $n$. |
| [34–37](integer.md) | 3596–3755, all input strings and bit complexity | 3611–3612 refer to Berlekamp and Lenstra, Lenstra and Lovász. Entry 34 identifies the journal editions, precise locations, available texts and correction search. Entries 35–37 derive all required special cases in full. |
| [15–18](excess.md) | 3756–4112, common data from one record | 3758, 3764, 3778, 3926, 4075 use P §3.2 and N4, especially N4.1, N4.4 and N4.5. The reciprocal class, pole subtraction, fixed split prime, averaging and simultaneous choices are checked before the subsequent applications. |

The branches at E 2609–3755 prove equivalences and algorithms advertised at E 104–142. These are additional claims. They are unnecessary for the proof of G's conditional inequalities or the deduction of E §5 from an accepted record. Their verification uses the numerical transfer rule of E from $T$ to $\mathsf{PRA}$ only after replacing named analytic assertions by conclusions with primitive recursive matrices.

## Findings and earlier evidence

**TG-EQ28.** The [previous review of R](../../../isigma1-review/erh/README.md) calls P by the name A. See its [logic](../../../isigma1-review/erh/01-logic.md), [input](../../../isigma1-review/erh/02-input.md), [arithmetic and analysis](../../../isigma1-review/erh/06-analytic.md), [excess](../../../isigma1-review/erh/07-excess.md), [integer inequalities](../../../isigma1-review/erh/08-lcm.md) and [rechecks](../../../isigma1-review/erh/14-rechecks.md). I compared the arguments to the current text, including the following sensitive points.

* E 522–912 and 915–4112 agree with R 522–912 and 914–4111. E 913–914 incorporates the earlier rounding clarification. At an exact tie the fixed rule of R could have chosen nearest-even and produced different remainders for the same class, as in the earlier recheck at line 52. P's ties-down and E's ties-up both give translation invariance. Entry 04 rechecks the residue use. The size reduction at E 3705–3710 only requires distance at most $1/2$.
* Counting disjoint disks could miss another zero inside one chosen disk. Entry 08 checks the maximality argument on a new family of rational disks around all selected points and the missed one together. The induction uses finite witnesses. No selection of zeros simultaneously for unbounded heights is needed.
* At $p=2$ the cubic in the earlier integer review gives a wrong count in the power order. Entries 31–32 check the enlargement argument and reproduce the adverse case by hand. Entries 36–37 also check the unit coefficient required to prove full divisibility by the prime power, and the bound on coefficient sizes between swaps.
* The [older cyclotomic check](../../../isigma1-review/erh-extras/tg.md) ER-X2 concerns the original article with SHA-256 `10aa75dfe52fe24827e4082ed952fbd07fc75ed042d124e390c6c53d3cad8a43`. Its conductor limit, threshold and constants belong to that earlier article. ER-X2e records a corrected diagnostic in which an extra power in a coefficient error changed the answer. At E 2039–2043 and G 863–914 the factor outside the error bracket is $a_n/(n^2j!)$. Entry 12 rechecks these formulas and the exceptional Euler factors against the candidate.

These records resolve the cited issues in the scope of E §§3–5. In particular the current verification uses no numerical outputs of the [P diagnostics](../../../erh/COMPUTATIONS.md), [R diagnostics](../../../isigma1/COMPUTATIONS.md), any Lean project or a factorization package. The tests in E are proved by algorithms and inequalities uniform in the input. A test on one finite list of fields would not establish those conclusions.

## Reproduction

**TG-EQ29.** [sources.py](sources.py) checks the exact four editions, computes the Git blob digest directly on the bytes of P, verifies the identifier in E, compares the old and new lines, and enumerates citation keys and locations. It prints the digests of the earlier records for comparison with [sources.txt](sources.txt). Five input alterations must be rejected in memory. They substitute R for E, append a newline to P, change E's bibliography identifier, replace the rounding rule, and alter a citation. These checks control provenance alone. No substantive proof rests on the scanner.

Using CPython 3.9.6 and the standard library, run in this directory of the handoff with the repository root as argument. The equivalent invocation against the staged input used the relative path to that root. The expected output is independent of that path.

~~~sh
python3 -I -B sources.py ../../../.. | diff -u sources.txt -
LC_ALL=C shasum -a 256 -c SHA256SUMS
~~~

The [manifest](SHA256SUMS) identifies these notes and diagnostics. Any changed TeX bytes require a new source comparison and a recheck of affected mathematics before reusing this judgment. This file reports a paper-level supplementary check. It does not represent a complete review of all manuscripts, a formal verification or a publication decision.

