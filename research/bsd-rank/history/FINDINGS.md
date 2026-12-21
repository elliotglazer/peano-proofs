# Findings and corrections

**Historical record for the drafts dated 20 December 2026.** [Scope and editing](GUIDE.md) · [Claims](VERIFICATION.md) · [Review](REVIEW.md) · Versions (`inventory/history.tsv`) · Working evidence (`inventory/research.tsv`)

The specialist reviews record additional objections and responses at the named sources and hashes. An earlier check applies to the version it examined. Missing pre-correction files are indicated where they affect reproducibility.

## F1

**Selecting a coefficient.** A finite test at a single precision supplies a successful coefficient. It cannot exclude lower successes at higher precision. The earlier theorem (`finite-v2`, `rank-arithmetic.tex`) used growth. The four-bit version (`four-bits-v1`, `rank-arithmetic.tex`) gives an unconditional seed at precision four. For the least index use minimization of the existential predicate, including its quantifier over all precisions. Both general arguments require this distinction.

## F2

**Rounding a root.** The first stage (`trace-v1`, `trace-zero.tex`) used a verbal rule for approximating the largest root. The [TZ construction](../../../releases/bsd-rank-v1.0.0/trace-zero.tex) takes the square-root floors at denominator $4W^s$ and then floors the weighted sum. The errors sum to less than $3/2$. The formula fixes the order of operations. See [C1](CHECKS.md#c1).

## F3

**Rank-two coordinates.** The raw valuation bits in CM at $65$ cannot be used directly as both blocks of the descent matrix. For odd $d$ the blocks are $(v,v+w)$ over the binary field. For even $d$ use $(v+w+t\mathbf1,w)$ with $t$ the parity of the two-adic valuation of $r$. The independent checker (`test_low_ranks.py`) verifies the printed columns and the transformed kernel elements. The faulty exploratory script was not retained separately.

## F4

**The two-isogeny at invariant 54000.** The sign and value of the quadratic discriminant in an early calculation were incorrect. Factoring the cubic at the exhibited two-torsion point gives $48a^2$, a nonsquare for nonzero rational $a$. The proof (`teams/21/nonmaximal.tex`) and review (`teams/21/nonmaximal-review.md`) check the neighboring values $32a^2,1792a^2$ as well. The old computation is known through the review.

## F5

**The sixth cutoff at $65$.** In `cm-sharp-v1` (`cm-rank.tex`) line 18284 the entry 7 would give $100S_1>389$, contradicting the displayed upper bound 387. The corrected value 5 gives $100S_1$ between 386.92 and 386.93. The comparison (`teams/30/cm-rank-review.md`) led to `cm-corrected-v1` (`cm-rank.tex`). This was the only line changed. The rank checks were repeated on the correction.

## F6

**Even rows in the Eisenstein series.** The early exponent $-1-2u$ missed the numerator factor $2^u$. The derivation (`teams/22/gz-arch-notes.md`) gives $2^{-1-u}$ and the separate check (`teams/30/gz-review.md`) verifies that the pairing at level $16p$ vanishes. The corrected normalization is used before that cancellation in PR. The discarded coefficient is recorded in the derivation.

## F7

**Two local tests for genus traces.** The precheck (`prime-genus-precheck`, `prime-rank.tex`) needed a replacement list of reduction primes for the torsion argument. The choices $3,19,43$ leave two primes distinct from the twist prime, with pairwise gcd four for the group sizes and no missed primary torsion. Also the abscissa after adding a point of order four need not be rational in the residue field. The repaired local proof (`teams/21/heegner-genus.tex`) tests equality to the exceptional point by subtracting the translating point first. This would force $(x+1)^2=2$ in a field where two is a nonsquare. See the review (`teams/22/genus-height-review.md`) and the next stage (`prime-genus-v1`, `prime-rank.tex`).

## F8

**Auxiliary exponents at level 243.** In `uniform-growth-v2` (`modularity.tex`) the module argument needed a comparison at increased precision without a second choice of deck groups. The repair (`teams/15/level243-audit.tex`) keeps those groups fixed and increases the coefficient length for both components. It is used in `uniform-growth-v3` (`modularity.tex`) in the invocation of the two-component calculation. This resolves the particular order of choices in PA. The weak arithmetic version has a separate check in F9.

## F9

**Laurent offsets in the weaker proof.** An early annulus bound lost the starting exponent of the first nonzero reduced denominator term. The counterexamples and repair (`teams/26/annulus-offset.tex`) keep that exponent and both minimum valuations. The updated chart proof (`teams/15/level243-isigma.tex`) and checks (`teams/15/level243-isigma-review.md`) include all 76 counterexamples and 1,536 further mixed precision cases. The passage to the full system in IΣ₁ is under review.

## F10

**The cost of returning a marked column.** A zero integrated cost of the comparison does not give a zero output price in isolation. Use the common tape calculation and the corrected return identity for the actual column. The [price notes](../teams/07/prices-notes.md) explain the distinction and the review (`teams/07/prices-review.md`) records the relevant inputs. The larger question about compatibility after restriction is open in U.

## F11

**Horizontal precision.** The first version of the path cuts applied a one-letter variance bound directly after the spaced comparison. The requirement is $253\delta_0\le170\beta\delta$ before making the horizontal requests. See the review (`teams/24/horizontal-review.md`) and current proof (`teams/24/pathcuts.tex`). The respective recorded SHA-256 digests are `d882e7d00465cda1a931b20ad57cbafdeb74e7b65d2072381c9f2b9f5303e78d` and `227ccc55e5b9ad12895b1a5d68bee19baa6f80048cb6348398cc4b163aa6e40c`.

## F12

**Translating a derived point.** The first version (`two-primes-v1`, `derivative.tex`) said that every translation fixes $D_sX_{m,j}$ modulo $\ell$. Only the $s$-factor has that property in general. The counterexample test (`teams/01/check-kol.js`) separates the factors. In the correction (`two-primes-v2`, `derivative.tex`), multiply $(\sigma_s-1)D_sX_{m,j}=(s+1)X_{m,j}$ by $D(m/s)$ for each $s\mid m$. This gives the invariance of the product actually used in descent. The independent review (`teams/01/kol-review.md`) includes the changed argument.

## F13

**Choosing two reference factors.** A simultaneous choice in the earlier W transport formulation would select the blank factor before the data it must retain are available. Use the angular choice first (`teams/11/placement.tex`), then a separate blank choice (`teams/25/wavebridge.tex`) before displacement. The order analysis (`teams/09/order.tex`) tracks the later competitors. The locator script (`locator.py`) applies the wording correction for the assembly. The source of the earlier claim is preserved. Checking that all later measurements survive this change in the full proof remains open.

## F14

**Two simultaneous trace lines.** In the two-line calculation the comparison is on both factors before cancelling the difference of the roots of unity. In the notation of the local proof (`teams/13/isigma-local.tex`) use $8k+v_3(eB^2 C^2)$ at the target precision $k$. A budget with one power of $B$ in this term does not cover the displayed calculation. See the comparison with the earlier lifting argument (`teams/26/switch-isigma-review.md`). Both versions of MI use the larger bound in §28. The argument for a single line has different hypotheses.

## F15

**Recovering quaternion entries.** In the example (`teams/24/w-review-proof.tex`) every original real test passes. All 896 maximizing ordered pairs give a spurious imaginary entry of magnitude at least $1/16$ on the actual axes. Hence those real tests alone cannot justify the selection. Three real comparisons on lifted data per unordered pair, with both links available together, suffice for the estimate in the review (`teams/24/w-review.md`). The calibration proof (`teams/23/calibration.tex`) uses stronger measurements. The comparison has to be made before induction. See the finite replay (`finite-replay.txt`).

## F16

**Order of the spectral calculation.** The phrase “actual augmented levels” in MI, first draft (`sigma-growth-v1`, `sigma.tex`) §43 could refer to the quotient. For a cyclic permutation of $n=3^h$ vectors on the regular lattice, the projector onto invariants has all entries $1/n$. On the augmentation quotient this projector is the identity. Taking the denominator after the quotient can therefore lose $h$ digits. In the revision (`sigma-growth-v2`, `sigma.tex`), §43 takes the denominator on the full integral modules after fixing the auxiliary primes and deck groups. Section 44 gives the example, simultaneous choices and omitted-level tests. At 243 use $d=h+b$ and $J=d+3\max(d,2)$ with this denominator exponent $b$. See the review (`teams/26/itall-review.md`).

The original source audit (`sigma-growth-v1`, `itall-audit.py`) counted the supplement separately. The revised audit (`sigma-growth-v2`, `itall-audit.py`) checks that its labels occur just once when the supplement is included. Both versions retain the arithmetic tests.

## F17

**Two losses in a pencil.** Let $X\to Y\to Z$ be generically exact and integral. Put $K=\ker(Y\to Z)$ with its saturated structure and $Q=Y/K$. The two losses $l=d(K)-d(X)$ and $s=d(Z)-d(Q)$ satisfy
\[
             l-s=d(Y)-d(X)-d(Z).
\]
Consequently a zero alternating sum can coexist with two positive losses. The earlier image argument (`intervals-precheck`, `point-profile.tex`) attempted to bound the degree of the image from above using only integrality of the row. The row gives a lower bound. Compare the induction argument at that stage (`intervals-precheck`, `point-descent.tex`).

The corrected proof (`teams/12/point-descent.tex`) first compares the pencil to the physical sections before taking a limit. Their row is strict. A comparison of the two saturated kernels gives a bound on the outgoing loss by twice the defect at the middle position. The incoming loss is then bounded using the displayed identity. Each loss separately is multiplied by the frequency moment of a receiving grade. One needs the two tail estimates to pass to the limiting saturated sequence. See the separate computation (`teams/20/point-motion.tex`), translated comparison (`teams/22/point-shifts.tex`), mixed readings (`teams/27/point-profile.tex`) and review (`teams/12/point-descent-review.md`). This repair requires the joint physical and induced diagrams.

## F18

**The zero endpoint of the target.** In the finite graph comparison, intersecting the graph over the kernel with the vertical summand leaves $C_p^B(0)$. At a finite penalty this can be positive. The uncorrected intermediate estimate would have used only $C_p^A(A)-C_Q(G)$ for the graph deficit. PG, Example 2.3 (`pressure.pdf#page=4`) refutes that formula on three weighted lines. The line of weight two is independent of the image. The graph reading can reach the required bound at penalty one even though the inequality of the two sums of pressures fails by one.

The return lemma (`teams/25/weak-return.tex`) now includes the term, as does the direct evaluation proof (`teams/04/window-mixed.tex`). PG, Theorem 2.4 (`pressure.pdf#page=4`) controls it at an internal penalty. The new proof requires a stronger reading of the graph and either trial data or the center change at that penalty. [The notes](../working/pressure-notes.md) specify the remaining geometric inputs. The test (`working/pressure-check.py`) includes a deliberate rejection of the false assertion. The original temporary edit was superseded during drafting. The rejected inequality and its counterexample are preserved here and in PG.

## F19

**Direction of printed references.** Following every numbered reference in the supporting papers as if it were a premise produced cycles. For example, Part XIII describes the inputs to Theorem 207.5 and refers to that theorem when noting its application. Conversely the theorem needs the placement proved in XIII. In a more delicate instance, the label calculation in the point sections uses the initial rational-label argument of the comparison on a matched pair, prior to passage to the matched family.

We retained all printed references. The direction table (`inventory/series-directions.tsv`) records 24 individual references, source lines, contexts and reasons for their treatment. The resulting order (`inventory/series-order.tsv`) is acyclic for the remaining explicit references. The edition register (`inventory/series.tsv`) fixes the versions. An implicit use in prose could still give a circular proof. Checking the mathematical uses remains part of the general audit.

## F20

**Two obsolete test inputs.** The first run (`general-replay-v1`, `initial-general-replay.txt`) found two failures in the supplementary suite. The list of files used to locate the dilation references omitted definitions in the subsequent splitting and state calculations. The current program (`teams/10/check-weak-dilation.py`) includes those definitions and the subsequent frame calculation. A separate test of an earlier author review compared against a source whose contents had since grown. That test still uses its original recorded digests. It now runs in the reviewed tree (`weak-w-reviewed`). The earlier version of the numerical library was recovered by taking the first 818 lines of its extended source and the closing group. The result matches the entire earlier SHA-256 value. The check on the earlier version does not cover later additions.

The previous log (`general-replay-v1`, `finite-replay.txt`) for the first suite names an older digest for the point comparison in group 15. The copy preserved alongside that log is the later program. After the first successful replay (`general-replay-v2`) the logic and dilation diagnostics changed again. All 82 programs were run again. The current copies and logs (`general-replay-v3`) have matching program digests. The archived first failure output omits the local absolute path.

## F21

**Old predicates and the receiving forms.** In XIV, Theorem 209.7, the first-chart paragraph (`teams/29/w-library.tex#L1045-L1056`) points to the offset argument without specifying the stage. The isometric embedding (`teams/08/lift.tex`) sends a state to a Gaussian point. That fact alone cannot give an indicator of the original predicate on the ambient space. The same ambiguity affects the starting comparison (`teams/11/action.tex#L1085-L1095`).

Use the order of the two calculations (`teams/25/source-powers.tex#L128-L293`). The initial digit and station inequalities use the state lattice. The common strict supports and their quotients have to be established before passing to any decreased prices. On the actual residual tapes apply the offset construction, using only its assertion about completion of forms. This is the order already specified in the tape argument (`teams/20/frames.tex#L1407-L1423`), in the column argument (`teams/27/packets.tex#L336-L354`) and later in the receiving comparison (`teams/11/action.tex#L1150-L1161`). This is a correction to the use of a cited proposition. The underlying strict-support, matching and residual comparisons still require review on the joint inputs.

The detailed repair (`teams/25/first-residual.tex`) now builds both interval representatives and genuine saturated quotient kernels. The author review (`teams/25/review-first-residual.md`) records what is used from earlier arithmetic and geometric constructions and where the comparison stops.

## F22

**Frame dimension in IV.** In the first edition (`invariant-v1`, `invariant.pdf`) the proof of Theorem 7.1 uses a bound on the dimension of the orthogonal labels when estimating the number of cells. The theorem statement omitted that bound. The second edition (`invariant.pdf`) requires the dimension to belong to the accuracy cut. Proposition 8.1 gives an exact orthogonal example where the pairwise errors tend to zero but all the substituted cells on a word of length three vanish. The original angular application (`blocks.pdf#page=18`) already assumes the dimension lies in the smaller cut, so it meets this requirement. See [the independent audit](../teams/09/protected-audit.md), the checks (`protected-checks.txt`) and [the mathematical review](../working/invariant-notes.md#second-version).

## F23

**Signs in the Artin interval test.** Proposition 11.14 and Corollary 13.9 of AH1, fourth draft (`ray-growth-v4`, `ray.pdf`) need nonnegative interval heights. In the counterexample (`ray.pdf#page=216`) over the rational field the heights on successive intervals are 1 and −1, all small primes are deleted, and the asserted inequality would bound zero by a strictly negative number. The revised text (`ray.tex`) imposes the sign condition in both places and adds §21 on the sign and the endpoint comparison. Definition 14.1 already imposes the restriction on the application. See the [independent review](../teams/12/ray-review.md) and the finite tests (`box-heights-checks.txt`).

## F24

**The change of base in a uniform height test.** In the first lower bound paper (`returns-v1`, `returns.pdf#page=74`) the proofs of Proposition 7.11 and Corollary 7.12 applied a uniform additive error to heights converted to natural logarithms. Lemma 2.15 of ML gives that error only before conversion. The error after conversion is unbounded in the point at each fixed precision. Example 10.1 in LW (`returns.pdf#page=78`) exhibits the failure on the multiples of the point (3,5) of $y^2=x^3-2$. Lemma 10.2 controls the two matrices after a **common** change of scale. Proposition 10.3 proves both implications at the original precision and Corollary 10.4 gives the original abscissa box by a one-sided comparison. The direct independence test at one precision was unaffected. See the [audit](../teams/10/terminal-audit.md), calculations (`terminal-audit-checks.txt`) and integration (`joint.py`).

## F25

**A prime omitted from a spectral test.** At MI, original lines 14974–14978 (`sigma-growth-v3`, `sigma.tex#L14974`) the justification by Frobenius at a good omitted prime presupposes that it differs from the lifting prime. The [independent review](../teams/25/mi-audit.md) checks that the main application avoids the coincidence. For the broader assertion use the distinct auxiliary prime or the coefficient separation argument in §47.5 (`sigma.pdf#page=341`). They preserve the denominator. The same review gives a ninth-root example at 19 showing why a residual identity need not give the required cubic trace bound. See the finite tests (`mi-audit-checks.txt`).

## F26

**Root orders at three.** In the previous MI (`sigma-growth-v3`, `sigma.tex#L29139`), Lemma 41.2 treated two translated rows as having constant term of order one. The row with $v_3(A)=1$, $v_3(B)=0$ and $v_3(\Delta)=5$ has order two. The example $x^3-3x+11$ gives nine at the center one. In Lemma 48.1 (`sigma.pdf#page=344`) the new root order is $2/3$. Its denominator still excludes any root fixed by inertia. This agrees with the original PA calculation in ML, Corollary 44.9. See [the independent review](../teams/21/mi-audit.md), [integration notes](../working/mi-local-notes.md) and numerical tests (`mi-local-checks.txt`).

## F27

**Which growth estimate is available.** The opening of SG, first draft (`signed-v1`, `signed.tex`) attributed a bound on the sum of the absolute coefficients at radius $R$ to RA. Equation (growth) of [RA](../../../releases/bsd-rank-v1.0.0/rank-arithmetic.tex) bounds each rational approximation separately. At radius $R+1$ one can sum the geometric progression at $R$ with a factor $R+1$. At $2R$ the tail from index $N$ costs $2^{1-N}M_{2R}$. The revised proof (`signed-v2`, `signed.pdf`) includes these factors. It also specifies the integer rank parameter and the absolute bound on the angular entries. Theorem 8.1 (`signed.pdf#page=12`) uses a finite list of rational inequalities at one precision. The upper endpoints and precision are chosen before any test is evaluated. See the independent review (`teams/10/signed-audit-review.md`), [the calculation](../teams/10/signed-audit.md) and the checks (`signed-finite-checks.txt`).

## F28

**The domain of an affine search.** In RS, second draft (`reserve-v2`, `reserve.pdf`), Definition 4.2 mentioned equivalent bounded searches. In the proof of Theorem 4.3 the bounded relation itself must define the alternatives during the pattern calculation. Agreement of prefix existence on the final graph cannot settle an individual request at a prescribed candidate. Lemma 8.2 (`reserve.pdf#page=16`) now separates the hypotheses for these two conclusions. In addition, the third assertion of Proposition 5.2 originally used an approximation to a finite target. For a payoff $-R^2$ and a target $-R$ at negative infinity, both residues coincide while the representative comparison fails. Lemma 8.1 (`reserve.pdf#page=16`) adds a disjunction that allows the target to lie below the negative threshold at the current precision. See [the audit](../teams/26/reserve-audit.md) and calculations (`reserve-affine-checks.txt`).

## F29

**Which maps are integral.** In MI, previous Proposition 6.1 (`sigma-growth-v4`, `sigma.tex#L3001`) the statement about equivariant maps needs a qualification. For an ambient integral morphism, preservation of the indicated generic subgroups suffices. For maps given only on points, Proposition 49.2 (`sigma.pdf#page=347`) gives a necessary and sufficient test over the base at precision $P+v(m)$ for a source of order $m$. The evaluation matrix has inverse with denominator dividing $m$. The original bound for reading integral arrows thus suffices to decide integrality as well. Interchanging two generic copies of $\mu_5$ with generator depths zero and one can introduce a denominator $\pi$ even though the generic diagonal is preserved. See Remark 49.4 (`sigma.pdf#page=348`), the domain review (`teams/25/mi-domains-review.md`) and checks (`mi-domains-checks.txt`).

## F30

**A nonzero cube at conductor 243.** In ML, earlier Lemma 49.6 (`uniform-growth-v3`, `modularity.tex#L56422`), the torsor relation was used to assert that a cube vanishes at $(r,l,s)=(1,5,3)$. The two numerator orders are nine and five. After division by the quotient value the coefficient is a unit. It follows that $t^3$ is a nonzero multiple of $Y$ in the special algebra. The identity forcing it to be zero comes from the direct Frobenius test. This gives the contradiction also at $(3,3,1)$ where the orders are three and seven. ML, Lemma 49.6 (`modularity.pdf#page=614`) and MI, Lemma 53.7 (`sigma.pdf#page=378`) now use this argument in place of the previous dual calculation. [The working notes](../working/growth-bridge.md) distinguish this extension theorem for fixed pairs from F29. See [the original correction](../teams/25/mi-transfer.md) and the tests (`mi-transfer-checks.txt`).

## F31

The second census draft (`census-v2`, `census.tex`) at lines 4528–4532 used the unphased slot result of VII, Proposition 96.9, too early. The state predicate on a tape has the old rank and charge comparisons. To continue the construction with two prime coordinates on the receiving side one first needs actual saturated quotients, and the weights at the refund primes must still sum to one. Using the old predicates themselves as cuts would repeat the issue of [F21](#f21).

CE v3 (`census-v3`, `census.tex`), lines 4528–4545, uses LW 2.2 on the initial states, the strict supports before decreasing prices, CE 7.8 for the common representatives and LW 3.8–3.9 on the empty frame with determinant one. The resulting quotients meet the input at VII 88.2. The proof then uses the part of VII 96.9 starting with two-coordinate forms. AX §2 (`axes.pdf#page=3`) gives the calculation. The review (`working/axes-review.md`) records the earlier hypotheses retained. No other paragraph of CE changed.

## F32

In SF v1, Corollary 3.4 (`scalar-field-v1`, `scalar-field.tex`), the sharpness claim pᵏ for the quotient omitted the restriction d ≥ k. Already m=g=1, H=2 and d=1 give exponent p. The independent review (`teams/04/closed-audit-review.md`) pointed out the small-precision case. The corrected corollary (`scalar-field.pdf#page=6`) gives p to the power min(d,k) under its binomial hypothesis. The new Theorem 6.1 computes the precise exponent at every ramification index and prime without that hypothesis, and Proposition 6.2 handles a product. The matrix test of Theorem 1.1 still applies at its original precision.

## F33

**Local specializations of several rational flags.** The two-flag argument (`teams/29/ordinary-calls.tex`) keeps at most two independent local flags on rational subquotients, or common coordinates under its second alternative. Its closing example explains why the refinement step cannot simply be repeated for three. There is an obstruction to the desired identity itself under the local height axioms. Over the rational function field use the line (1,t) and the three lines (1,a) at distinct rational places t=a. The moving line has height one and gains all three unit charges. At strike 3/2 the excess over the prediction is 1/2. FD 4.1–4.4 (`discrepancy.pdf#page=8`) verifies every cost, including the finite regularization comparison, and gives sharp examples in higher dimensions. This does not assert the existence of such a line in the physical arithmetic system. Theorem 1.2 (`discrepancy.pdf#page=2`) gives a quantitative loss. Proposition 4.5 and Corollary 4.6 (`discrepancy.pdf#page=10`) allow a direct check on the prescribed competitors. The earlier PA comparison makes no use of the unrestricted extrapolation.

## F34

### Simultaneous choices at ties in rank

The first proof of EQ 4.3 took a strict near optimum with a further strict rank test on numerical approximants in the modified interval. The references to II 24.21 and VII 96.3 justify approximations on the original inputs. They need not supply a universal dense list after the limit. EQ 9.2 (`rank-equality.pdf#page=85`) gives a diagonal counterexample even on neutral sums. The revised Lemma 4.3 (`rank-equality.pdf#page=49`) uses the rank perturbations of Lemma 9.3 (`rank-equality.pdf#page=86`) and the specific shifted steps of Proposition 9.9 (`rank-equality.pdf#page=92`). At each fixed perturbation the value passes by the earlier comparison on these steps. Taking the perturbation to zero sufficiently slowly yields a maximizing cut of greatest rank. Its join with any maximizer proves the required inclusion. This argument is in PA. See the [account of the correction](../working/rank-equality-notes.md#why-the-last-prefixes-must-be-chosen-again) and the [additional tests](CHECKS.md#c23).

## F35

### Which simultaneous tests suffice

HC 5.1 (`horizons.pdf#page=9`) gives the implication from feasible lists of length of order the squared reciprocal tolerance to one candidate passing all tests. It uses a numerical traversal of a binary tree. Energies must be available on the complete tree, even if they are read only in a larger model. The last induction would be invalid for arbitrary external assignments. The supplementary analysis (`teams/08/horizons-audit.tex`) gives a counterexample. HC 7.1–7.4 (`horizons.pdf#page=16`) gives a different method for a strict support, with only individual weighted responses. These results isolate which measurements have to be realized on a single physical system.

The fixed-dimension Hilbert approximation for linear measurements cannot simply be extended with uniform norms to all generic incidences. The rational example (`horizons.pdf#page=21`) realizes the required jump by bit flips and diagonal signs. Each family is separately split. Its uniform obstruction concerns mixtures of the original subspaces. Interpolation of the scores has a different outcome even here.

## F36

### A positive coefficient from the two cusps

GT Theorem 10.1 (`growth.pdf#page=33`) uses the deleted series at level $N$ to certify $d_{j,4}>1/16$ at some $j<\lceil13(\operatorname{bits}(N)+136)/28\rceil$. The implied bound using $D=6|\Delta|$ is $\lceil13(\operatorname{bits}(D)+75)/14\rceil$. The circle with real endpoints zero and three balances the growth at the other cusp. The multiplier $N^{3(s-1)/(s+4)}$ has a nonnegative power series in the new variable. This permits the one-sided estimate on the earlier coefficients. On small inputs the finite agreement bound (`growth.pdf#page=31`) may be smaller.

Proposition 5.3 (`growth.pdf#page=17`) replaces the last transfer at AH1 lines 2637–2640 by the comparison of the same integral body on both sides. Theorem 13.1 (`growth.pdf#page=40`) only needs masks for the character of a proposed record. This isolates the part of the argument needing simultaneous ordinary measurements and removes a forward reference.

## F37

### A spanning test before applying the marked argument

LO §8 (`orders.pdf#page=26`) works on the positive summand at $J=h+b+2$. Test simultaneous eigenvectors there. If their sum spans the required multiple of the module modulo $3^{b+1}$, successive substitutions give the full covering. Exact lattice denominators can overestimate the necessary loss, even when the operator has distinct characteristic-zero eigenvalues. Testing the eigenvectors themselves at just the lower exponent would not justify the argument.

The local applications (`working/orders-review.md`) give the calculation at 243 with two additional powers, the distinct construction at 81 with a degree-seven isogeny and the loss in the reverse pairing at five before the common selection. The geometric starting hypotheses still enter.

## F38

### Choices on the two original placements

EQ 10.1 (`rank-equality.pdf#page=96`) shows why one may not introduce an instruction repeatedly choosing the extremal solution of a prescribed tie, even on a numerical family of neutral summands. EQ 10.6 (`rank-equality.pdf#page=102`) shows how the uncorrected output of a rank calculation can lose degree. The revised §3 uses the outer recovering class before applying the inner restoration step of III 31.14. A new presentation retains the earlier measured histories only with the required penalties and witnesses.

The two-copy calculation in §11 (`rank-equality.pdf#page=109`) uses one common reference at multiplication, then compares two copies to check the laws. In Lemma 11.7 the additional cycle gives the mixed second moment in equation (11.6), prior to conditioning on a new event. At the second selection the old edge is identified after the outer passage on its continuity events. The new argument proves the local selection implications subject to the earlier paired positive terms and their joint arithmetic realization.

## F39

### A single scalar word from the linear equations

GD §7 (`descent.pdf#page=37`) replaces the determinant of a sum of squares in the final comparison. Every maximal minor of the vertical stack of the differences is the value of a polynomial identity. The determinant height is at most $r!H^r$. Taking the same test on the dual of the integral operator algebra gives the least precision distinguishing a target by scalar relations. The original lattice can give a strictly larger cost. The greatest order of a primitive simultaneous vector can give a strictly smaller one.

## F40

### One additional comparison at the chosen candidate

BG Theorem 4.1 (`games.pdf#page=7`) applies to $n$ price thresholds by evaluating the same $n$ questions at depths zero through $n+1$. Some consecutive pair has identical answers at every threshold. Keep the witness at the larger depth. A single response supplies all alternatives at the smaller depth. The result also allows the ranges of later instructions to change and keeps the initial comparison before these instructions. The remaining geometric assertion is the supply of simultaneous responses along an actual history.

The price lemma (`games.pdf#page=10`) handles the distinct problem of choosing the earlier penalty. A monotone coloring of pairs by $a$ ordered values has exact homogeneous bound $(m-1)^a+1$. This avoids a general Ramsey estimate for quadruples in the two-move application.

## F41

### A degeneracy on complex labels in the initial grids

On a middle position the two rows $a,za+z'b$ of the path substitution can be proportional, even identical when the label is one. Their difference can pull back to zero. In EQ Proposition 12.7 (`rank-equality.pdf#page=135`) round both complex coefficients and replace a zero second approximant by $1/N$. Both errors are at most $2/N$. Now the two rows are independent and the normalized link derivatives have their original limit. Proposition 12.6 (`rank-equality.pdf#page=134`) identifies the common first action by a graph on the split space. Agreement of individual ranks would not suffice.

## F42

### A sharp error allowance through D steps

For IX 120.5 choose the starting point so that the short interval with a rank excess lies near the center of the displacement distribution. RP (`propagation.pdf#page=3`) gives an allowance of order $\delta^2/D^{3/2}$ at each step. A triangular spike gives the converse order under these assumptions. For IX 120.7 take differences of the actual ranks before iteration. The upper comparison is then needed only in averaged form on a suffix. The application (`propagation.pdf#page=6`) tracks the additional error for a subdivision and the two different directions of the short intervals.

## F43

### A common mixture before any test

SS 7.1 (`search.pdf#page=13`) uses the rational central part of the search statistic to obtain a single distribution on admissible plans, with support of size at most the number of chart entries plus one. The conditional probabilities of success enter only after the mixture has been chosen. This supplies an averaged comparison for every first test on that chart. For individual scales and tests SS 1.2 (`search.pdf#page=3`) gives the error and exceptional measure, allowing the plan to depend on the test.

## F44

### The horizontal square and the reference on a quotient

On each working-field color the residual fraction is $\rho/R^g$. Multiplying by $R^g/[F:\mathbb Q]$ and summing over prolongations gives $\rho/d_0$ on an old color of degree $d_0$. Against the unscaled graph index one must also take the horizontal ratio $\Lambda\sqrt{W[F:\mathbb Q]}$ in EQ 13.4 (`rank-equality.pdf#page=143`). For a quotient by $[k>0]$ test both cuts against $R(f\vee T'k)$ upstairs. Increase $T'$ after choosing the mesh. A calculation modulo four in EQ 13.7 (`rank-equality.pdf#page=148`) shows why a fixed short extension can miss one digit.

## F45

### The exact orbit threshold

In the degree 243 extension of the chart field the different exponent is 3498. The last nontrivial lower group has conjugate difference order 1119. Test at most 82 points chosen evenly in all ramification quotients. The order of the desired divided difference saves the last 81 digits, giving threshold 1459, attained by a twisted line in AC 10.3 (`actions.pdf#page=53`). After descent, AC 10.5 (`actions.pdf#page=54`) recovers all linear tensor operations at precision $P\ge13$ using only the digits necessary for one constant scalar. The normalizer case has a separate allowance.

## F46

### A limit may lose every finite degree test

An example in EQ 14.2 (`rank-equality.pdf#page=154`) retains rank $3/4$ and has no positive part at any finite threshold. Rank approximation suffices for the transported linear conditions. On a fixed section target, use the whole-parent penalty and the original window estimates. Continuity of the section in rank would fail. For targets on a common product EQ 14.6 (`rank-equality.pdf#page=156`) also identifies the complementary slots where the displayed section formula applies. A diagonal shared slot gives a different answer.

## F47

### Choosing a test after the scales

At every scale the mean of a positive test of mass $t$ in the search is at most $t\sum_{j=0}^D\log^j(1/t)/j!$ up to the explicit errors in AE 3.1 (`adaptive.pdf#page=3`). Around an arbitrary fixed reference AE 4.2 (`adaptive.pdf#page=6`) uses a more accurate continuation of each initial segment. AE 6.1 (`adaptive.pdf#page=9`) bounds the number of references for lattice expressions on prescribed chains independently of their lengths. The comparison on the actual restricted rank uses the assumptions of §5.

## F48

### One comparison for a family of Fricke identities

FR 7.2 (`fricke.pdf#page=20`) replaces a search over signed disks by one selected comparison at any given precision. With conductor, degree and discriminant length bounds $C_*,d_*,b_*$, the resolution is at most $[2^{80}(4+d_*+b_*+2C_*+3P_0)]^{138}$ for inverse tolerance $P_0$. Only the resolution has this polynomial bound. FR 9.2 (`fricke.pdf#page=28`) suffices with one scheduled character and one argument $3/4+1/j$ at tolerance $2^{-j}$. Both universal criteria still quantify over precision.

## F49

### Recovering integer coefficients with no independent cusp estimate

For $p\equiv1\bmod N$, the operator $T_p-(p+1)$ sends the full space of periods to its parabolic part. EC 1.1 (`coefficients.pdf`) gives a finite test producing the desired prefix of this difference in the integral cusp lattice. At a prime acting by $-I$ on the three-torsion, the difference has the negative of the intended reduction. EC 6.1 (`coefficients.pdf#page=9`) thus gives a normalized eigenform modulo three with specified values at a prescribed finite list of primes.

## F50

### What has to be fixed on a return

EQ 15.2 (`rank-equality.pdf#page=167`) uses one low-frequency arrangement and a receiver $H(F)$ for each input $F$. Separate means generally require different receiving subspaces. EQ 15.5 (`rank-equality.pdf#page=172`) gives equality of the modified calls under exact repetitions. On two meshes EQ 16.5 (`rank-equality.pdf#page=176`) charges the degree of a recovering representative and both copies of the fixed mesh error. The shift comparison (`rank-equality.pdf#page=181`) cancels the common offset by equality of the kernel ranks. For approximate ranks the error is multiplied by the shifted degree.

## F51

### One coefficient after a group projection

VP 1.1 (`vector.pdf#page=2`) takes approximate transformation identities for several functions and detects an exact system of periods with those group relations. The actual Hecke lists need no exact Fourier identity. A comparison on the finite observation strip suffices by VP 3.2 (`vector.pdf#page=5`).

## F52

### The same eigenvector at every precision

CP (10.1) (`compact.pdf#page=19`) computes the eigenvector using only the reduced Artin coefficients through the first integral basis bound. Each longer test has its own resolution and tolerances. The vector itself remains fixed. CP 10.1 (`compact.pdf#page=20`) uses this to obtain the full coefficient statement from the family of comparisons.

## F53

### A growing point search and the first coefficient

GP §6 (`estimates.pdf#page=20`) keeps one extra possible point above the initial order bound. At any strict gap it suffices to find one longer independent tuple or one earlier success. Both searches may grow, and coding a prefix of a longer tuple can enlarge the stage. Theorem 6.2 (`estimates.pdf#page=21`) specifies the simultaneous obstruction to a provable primitive recursive bound.

## F54

### A face can carry the entire law at a single prime

The trace gives an example in EQ §19 (`rank-equality.pdf#page=186`). A boundary with zero Haar measure need not have zero mass for the observation at a specified prime. Corollary 19.2 (`rank-equality.pdf#page=188`) uses one actual decision, including its tie rule, on every occurrence. Theorem 19.5 (`rank-equality.pdf#page=194`) uses the old intersections to obtain inclusion of the new section in the old. Proposition 19.6 (`rank-equality.pdf#page=196`) uses an upper relaxation on one side of the pairing. The strict induced comparison on the other side remains a separate hypothesis.

## F55

### A direction chosen before any common alignment

OS §2 (`orbit.pdf#page=2`) gives a four-term decomposition of a linear map on the quaternions. Selection from these components leaves at most four times the length of the enlarged tuple in each row. The first part of Proposition 5.2 (`orbit.pdf#page=7`) permits two different estimates for the same mixed square and an exceptional fraction of 1/32 at each end. With a common reading it permits 1/9. The proof does not supply a common filtration from unrelated measurements.

## F56

### One twist suffices for the sign comparison

MR §12 (`residue.pdf#page=30`) uses the rational approximations of the scalar Fricke differences to choose one character before any masks are formed. Comparing absolute errors would overlook the different accuracies of the requests. Division by the permitted errors leaves a factor of two for the grid and evaluation losses. The analytic proof uses only that character in the sign comparison. It still evaluates the other series at finitely many arguments. MR §13 (`residue.pdf#page=31`) records the order of the proposed growth proof, with the sign estimate used before lifting.

## F57

### A fixed sum for two signed kernels

The comparison on the old slots uses the two signs on the same pair of lines. In EQ 20.1 (`rank-equality.pdf#page=198`) the separate pencils imply that the two kernel degrees sum to a specified affine value. The lower bounds on the two limits then force both to agree with their proposed values. EQ 20.8 (`rank-equality.pdf#page=206`) applies the result to the induced solution. The proof keeps the loss on negative pieces in the estimate for padding. The shorter argument (`rank-equality.pdf#page=212`) uses only three sums on consecutive translates and one horizontal and one vertical second difference. For one-sided errors also use their common translate. The extremal real arrays need not occur as geometric kernels.

## F58

### A trace discrepancy lost in a quotient

In the example following MR 2.2 (`residue.pdf#page=4`), the natural plane and the sum of the trivial and determinant characters have different traces above a four-cycle. Passing to the action on the three pairings in this case mixes lifts with equal and unequal traces. When the second projective action is trivial on the even subgroup, the full first action of order 24 detects the discrepancy on an entire class. The other branch still uses the pairing action. The uniform bound of 72 is unchanged. Two checks (`teams/21/residue-audit2-degree.tex`) and the proper-image case (`teams/04/residue-audit-trace.tex`) distinguish the branches.

In §8 (`residue.pdf#page=24`) reflect the actual translations, with their signs, up to removal of the middle operator. Reducing them prematurely modulo the period would require periodicity of a partial sum. §11 (`residue.pdf#page=29`) uses the actual mesh length $m_0$ in every alias.

## F59

### Two lower calls for one interval

At effective width $w+t$ the bottom $B$ enters through $N(B,c-t)$. The union of mass $\mu$ also needs $N(B,w+c-\mu)$. These arguments can differ. EQ 21.3 (`rank-equality.pdf#page=215`) fixes the losses in the original parameters. Corollary 21.4 (`rank-equality.pdf#page=217`) applies to the two grades. Increase the cap at the current index to dominate $1+|t|$ as well as $|t-w|$, and retain every bottom occurring as the preimage of an image. The required list remains finite at each index.

Proposition 21.6 (`rank-equality.pdf#page=219`) separates the old active trace calculation from the reading after identification of the selected metric. Reversal of a neutral step requires conjugating the entire transformed label. The order of the three multipliers matters, as the finite tests (`rank-equality-neutral.txt`) illustrate.

## F60

### Anti-invariance in the two quadratic rows

Two of the raw nonunits in ML (56.4) (`modularity.pdf#page=662`) have norms 16 and $-3$. Their classes need projection. Replace each entry $u$ in either quadratic row by $\bar u/u$. In additive notation on cube classes this acts as $(1-\text{bar})/2$. At each of the test primes in these two rows the residue field has order $p^2$ with $p\equiv -1\bmod 3$. Thus rational units have zero cubic logarithm and the logarithm of $\bar u/u$ is $-2D_p(u)=D_p(u)$. No extension of the existing normal table is required. The review (`teams/04/switch-audit-review.md`) explains the use in MI 42.1.

## F61

### A cover independent of multiplicity

EQ 22.7 (`rank-equality.pdf#page=236`) first refines the possible changes of one stopped column. For a list of histories $\mathcal H$ this gives at most $1+31|\mathcal H|$ types. The finite cover can now be chosen before the multiplicity, because the kernel loss uses the maximum number of grades on a column and their averaged variances. The mixed degree still keeps individual grades. Lemma 22.6 (`rank-equality.pdf#page=235`) supplies a joint error estimate for the two sign choices. This fixes the order in §3 without using a later selected blank.

## F62

### Distinct uses of the prime five

MR 23.1 (`residue.pdf#page=71`) tests the image of the selected equation. In a switch the tested curve is the normalization of a companion. One first returns to the companion in its original twist, then compares the five-torsion and restores the good coefficient at five when required. An input equation with a different discriminant can still call for deletion at five. MR 24.2 (`residue.pdf#page=76`) keeps the equation fixed in this last step.

MR 22.2 (`residue.pdf#page=69`) places the geometric simulation before the graph sign and the elliptic conclusion. At a nonarchimedean specialization a nonnegative Gauss valuation by itself need not give domination. The local calculation (`teams/21/adelic-audit-review.md`) uses integral coefficients of the actual maps.

## F63

### An ordinary upper estimate in the mixed comparison

EQ 23.8–23.10 (`rank-equality.pdf#page=249`) give the one-sided bound from two penalties on one coefficient interval. This use needs the prescribed common source and upper comparisons for varying choices. It does not require lower convergence of all the uninduced degrees. Other applications of tilted products are unchanged. The arithmetic refinement (`rank-equality.pdf#page=253`) records how numerical histories preserve earlier answers. For the two number implications (`rank-equality.pdf#page=255`) one need not apply the exclusion argument to any of the points constructed inside the other interpretation. Once the numerical conclusions hold, the bounded census can use both.

## F64

### The coefficient of the twist at three

The level 338 row of ML (27.3) (`modularity.pdf#page=452`) now has $a_3=-1$ for both forms. The quadratic character at three has value one modulo thirteen because $4^2\equiv3$. The earlier sign in the short row disagreed with the twist identity, the longer row of the same proof and the finite calculation (`teams/04/field-audit-theta.tex`). No slash eigenvalue or later claim changes. See [the correction record](../working/mod-correction.md) and [C53](CHECKS.md#c53).

## F65

### The scalar cost in a Gauss substitution

Nonnegative Gauss valuation can hide a coefficient of negative valuation. AP 7.2 (`adelic.pdf#page=21`) uses a single monomial with coefficient 1/p. The field calculation (`teams/21/adelic-audit-review.md`) checks integrality separately for the unshifted sensor and pays the denominator on clearing a fraction. The weighted substitution (`adelic.pdf#page=44`) uses the polynomial map before reducing to the finite labels.

## F66

### The domain of the ordinary point rows

A divisor over the rationals can have nonrational support. The comparison in XIV 201.4 is on **rational** candidates. In EQ 25.3 (`rank-equality.pdf#page=274`) the normalized factorization retains the algebraic labels and their isolators for the divisor and extension tests. The ordinary point comparison only runs on its computable rational sublist. The final readout requires rationality, so it is still covered. The earlier text could demand the comparison on every algebraic label. See [the list of uses](../teams/11/landing-audit-edits.md).

EQ §24 (`rank-equality.pdf#page=258`) also corrects how the positive masses for the second choice are normalized and explains why strict optimizer cuts cannot simply be shifted through an atom. A separate issue in §26 (`rank-equality.pdf#page=281`) is the direction of the limiting degree bound. An upper bound on representatives alone does not suffice.

## F67

### Loss of degree on a line of vanishing rank

The example in EQ 27.5 (`rank-equality.pdf#page=298`) maps a tuple to the successive differences $v_{i+1}-2^n v_i$. The graph recovers the degree of the source. The missing line has normalized rank $1/n$, yet its degree tends to $-\log 2$. Its limiting cut has degree zero. This is the reason for the caution at the start of §26.

At the relevant stage of the lower argument (`rank-equality.pdf#page=303`) one can use exactness of the two neighbouring arrows in the unrestricted completed word. On raw relations Lemma 27.3 (`rank-equality.pdf#page=297`) instead uses the sum of the kernel and image prices with the strictness identity. The upper calculation (`rank-equality.pdf#page=309`) applies this on the original positive spans. In each case a numerical selector is tested before restoring the shift, using the actual intermediate rank. The argument checks the use of the original systems. It does not construct those systems from weaker hypotheses.
