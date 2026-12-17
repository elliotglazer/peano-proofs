# From the proposed weak-arithmetic ERH proof to the Goldbach corollaries

17 December 2026. This is an additional paper review of the **proposed discharge of the arithmetic hypothesis**, concentrating on the transfer in §§6–12 and §§21–27 of the ERH manuscript. I found no unresolved mathematical or source objection in these parts on the readings detailed below. I use the companion records for the remaining parts of that proof. This review is informal and does not certify an internal derivation by a proof checker.

## TG-EL01. Editions, changes and scope

The following keys are local to this folder. The older [application record](../protocol-grid/erh.md) and [ERH review](../../../isigma1-review/erh/README.md) call **S** by the name R.

| Key | Text and version | SHA-256 of TeX |
|---|---|---|
| S | [Earlier ERH text](../../../isigma1/erh-isigma1.tex) cited by the Goldbach paper, [revision 9646e970c8](../../../isigma1/erh-isigma1.tex) | `f8f6927801819ec9de5a0f25fda1e1634d3356d689fcdc74740567a151627167` |
| R | [ERH with the three conventions explicit](../../../../releases/v1.28.0/erh-isigma1.tex), v1.28.0 | `4b3771ce84bca78b2643326f93705454d5a8074c5253e03d6255412374747f63` |
| A | [Earlier PA project argument](../../../erh/erh.tex) referred to as [PA] in R, 16 December, Git blob `71150d28b816c1bbf61127aa79af385f6b254f98` | `1adbee0ade9391ff1dcec426e2300db77e37751b11ff02fc1f772c794adcd6cd` |
| G | [Ternary Goldbach paper](../../../../releases/v1.28.0/goldbach-isigma1.tex), v1.28.0 | `e3ef0ac0feb135684e9a767702bbfed74e769232378a65360c3e73760127e524` |

[The exact comparison](checks/compare.log) has seven replacements. The date at line 50, the scope and review link at 153–155 and the two reference links at the end are editorial. The other three are substantive clarifications. They agree with the qualifications in the [previous reread](../../../isigma1-review/erh/14-rechecks.md).

* S 913, R 913–914. Use $\lfloor r+1/2\rfloor$ for integral-basis rounding. Then $[r+j]=[r]+j$ for every integer $j$, including at negative half ties. Ties to even would give different results at $1/2$ and $3/2$ after subtracting the same shift. The representative calculation needs equivariance to make the translated index independent of the original lift. See also the [field and input review](../erh-qualification/README.md).
* S 4347–4348, R 4348–4350. Relabelling transports positions together with the party names. Without this convention a labelled wire could be moved to a different distance at zero cost. TG-EL02 checks this against the collision and motion tests.
* S 9207–9208, R 9209–9211. The common power clears the products of mesh parameters as well as the parameters. At $u=t=1/2$ a power $4j+2$ would not allow the stated count $nut$. A common multiple of the finite list of denominators and witness lengths removes the issue. TG-EL07 checks that no later upper restriction on this multiple is used.

S 2005–2230 is byte-identical to R 2006–2231 and S 13354–16186 is byte-identical to R 13357–16189. Thus one may use the clarified argument for precisely the same test in G. None of the three changes alters the primitive recursive predicate, the field quantifier, or the cyclotomic specialization. The third change restricts a free choice inside the proof. It adds no hypothesis to the result.

### Route through this review

| Checks | What they test |
|---|---|
| [TG-EL02–08](comparison.md) | R §§6–12. Strict multiplicative comparison, extension, metric, the finite witness for simulation, compression, the diagonal, support and the order of obtaining $H,J$. Includes direct finite controls on the shared binary labels. |
| [TG-EL09–11](assembly.md) | R §§21–24. Finite fitting, the wire between pages, fixed split tables, numerical propagation and the tangent computation. |
| [TG-EL12–14](assembly.md) | R §§25–27. Signed slots, the two prime calculations, the quotient with a fixed list of tests, carry prefixes, and the quantifier order needed for the upper and lower bounds on one tensor. Includes a split-prime example with nonunit multipliers. |
| TG-EL15 below | Source applications and the precise logical dependence of the two Goldbach corollaries. |

For the adjacent regions see the [earlier logic check](../../../isigma1-review/erh/01-logic.md), [current field and grid qualification](../erh-qualification/README.md), [reads and masks](../../../isigma1-review/erh/09-pressure.md), [closed obstructions and extraction](../../../isigma1-review/erh/10-obstructions.md) and [collection index](../../../../verification/induction.md). These are review records. The substantive arguments used are the indicated proofs in the papers. The earlier [author questions](../../../isigma1/REVIEW.md) and the [Goldbach dependency analysis](../protocol-grid/erh.md) distinguish a flaw in the proposed exclusion from a flaw in the implication.

## TG-EL15. Sources and the exact discharge

**Source use within the audited transfer.** The citation inventory in [the comparison log](checks/compare.log) indexes the beginnings of explicit citations. It is supplemented by the checks of actual constructions in the two linked records. In particular a reference to a stronger system can identify a finite construction even when the existence statement in that stronger system would be unusable.

* R 4116, 4462, 4557, 4565 and 4589 refer to A P1–P2. The new order is an enumerable derivation order. The old preorder on all requested accuracies and the existence of an optimal spectral point for it are not premises. TG-EL02–03 check the replacements. Strassen's name at A 6258 specifies the type of function. The occurrences of Bryant and Tupper and Zhou at A 6183–6185 are historical attributions about widths. The width calculation used here is obtained from the wire, polygon and motion inequalities.
* R 6016 and 6261 refer to A P1 for local norms and the lift. The stochastic part is a finite sum at bounded algebraic inputs. The averaging and trace checks are in TG-EL04. R 6807 traces the construction to the arithmetic and Euclidean tensor manuscripts through A P1.4 and F1. R 6945, 7065, 7139, 7235, 7441, 7699, 7836, 7938, 7944 and 8586 take the graph lists, layouts, sorter, shortening, reports and final control from those passages. These are actual uses of project proofs, especially A 18298 ff. TG-EL05–06 check the finite algorithms in their use with a variable number of ports, the iteration and the two common rank tests. Merely applying a theorem about a standard graph size would not discharge the induction.
* R 8995, 9035 and 9302 refer to the earlier simultaneous comparison, local saving and cut identity in A. R needs the pointwise local comparison at each selected place. The local saving is proved at the selected price in R §§17–20. The observation at 9035 does not require a maximizing local price. TG-EL07–08 examine the new support argument, the common power, the two sign averages and the lift giving $J$.
* R 13362, 13645, 13672 and 13681 identify A §§16 and G1. The matching cited by name at A 12439 is proved by transitivity, counting and augmentation in R. The separation and support selection needed here are finite calculations and a closed diagram, as checked in TG-EL09. R 13868, 13974, 14033, 14148, 14270, 14364, 14553 and 14597 use A §§13–18 and G2–G3 for the actual digit and profile rules. TG-EL10–11 check their hypotheses and the revised existence predicates.
* R 14904, 15608 and 15752 concern A §§19, G4.4 and 14. The named precedents for factorization and Hasse derivatives at A 14192 and 14307 are unnecessary as premises. Degree recursion, projection and square-zero coefficients give the actual identities. The residue module is a new finite construction in R replacing the earlier use of comprehension. TG-EL12–14 check the two evaluations and the common comparison. No spectral calculation on the residue side assumes the geometric inequality one is trying to prove.

R identifies the original OpenAI preprints by revision `d8a83e95f2784780115951f4e26343f0de305676` and the earlier Peano Schanuel comparison material by `32a2feb5895c77649b649b1be6ef6610955c7b09`. The parts of the constructions used here are the actual finite arguments of R and A identified above. I did not use a conclusion of a preprint, an external asymptotic spectrum theorem, or the theorem on Schanuel as an additional premise. I make no claim here about the remaining results of those works. Questions about the polynomial-time variants of the ERH test or their references do not affect the original trace predicate. The [separate checks](../erh-qualification/README.md) distinguish these variants.

**Return to first order.** R 16049–16180 excludes accepting records in $\mathsf{WKL}_0+\mathsf B\Sigma^0_2$. The transfer in R Appendix A uses the bounded trace presentation. A countermodel to the universal trace exclusion has a particular field, record and accepting run as numerical witnesses. Preserving their bounded checks through the construction of the cut and the new path sets contradicts the internal exclusion. Neither taking each standard field in turn nor citing ordinary analytic ERH would give this numerical assertion. In particular the proof does not lift a statement about an external family of cyclotomic fields into arithmetic by reflection. The [logic review](../../../isigma1-review/erh/01-logic.md) covers the model construction itself.

G 113–160 defines $\mathcal E$ by this very test. The specialization to $\operatorname{Bad}_\Phi(d,w)$ combines the input polynomial check with the same acceptance predicate. For each $d$ and $w$, including $d=1$, acceptance implies $\operatorname{Bad}(w)$ by the defining equations. The degree is still a variable. G 3231–3266 proves the implication to a record with $d^2\le12n$ on failure of the bounded Goldbach assertion, and proves the indicated conditional multiplicity estimate. The existence of a record on failure uses no exclusion hypothesis. The count estimate takes only the indicated finite range of conductors as its local exclusion hypothesis. The finite range in G §2 uses no record hypothesis. G Appendix A also proves existence of a primitive recursive selector with a common bound. Its final corollary gives the corresponding finite-test implication. The [Goldbach ledger](../protocol-grid/APPLICATIONS.md) records the direct argument, including the proof of the primitive recursive bound by finite satisfiability and an initial segment.

Exactly two uses in G require the proposed universal exclusion as a proved premise. G 149–160 would obtain the unconditional statement in $I\Sigma_1$ and the analytic-range count by modus ponens. In G 3660–3678 the **second** conclusion of the final corollary would then obtain the unconditional primitive recursive arithmetic assertion, by G's own cut argument. It does not require the extra grid or least-common-multiple consequences in R. A defect in the proof of R Theorem 1.1 would prevent these uses of this proof. It would leave the numerical implications, the finite proof and the bounded selector in G intact.

## Replay

The [comparison](checks/compare.py) reads the four local TeX sources in a complete checkout, checks their hashes and A's exact Git blob, and repeats the version and citation inventories. The two finite diagnostics have no data dependencies. From this folder use Python 3.9 or later with assertions enabled.

```text
python3 -B checks/compare.py
python3 -B checks/label-test.py
python3 -B checks/carry.py
```

The [comparison log](checks/compare.log), [rank and sign results](checks/labels.log) and [carry results](checks/carry.log) preserve the outputs. The mathematical checks apply at variable internal size by the indicated induction arguments. The finite tests only challenge selected algebraic and counting steps. [File hashes](files.sha256) cover this folder except for the manifest itself.

