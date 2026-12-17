# PS-MX verification and findings

17 December 2026 UTC. **Disposition.** The localized calculation in the original Schanuel manuscript needs an extension for the full domain of the minimization. [Theorem 1 in the companion](maxwell-pa.tex) supplies the extension. The projection argument benefits from an explicit uniform estimate before projection. The dual clipping calculation requires the appropriate pure endpoint. The heat normalization is already present in the original. None of these items changes the statement or primitive recursive bound.

This is Protocol_A tracked author verification of those changes and their uses. It relies on the earlier linked proofs for unchanged inputs. It is a mathematical review, without formal verification. The [project scope](PROJECT.md), [working proof](notes/finite-stops.md), [application and downstream checks](notes/use-sites.md), [research guide and reproduction instructions](RESEARCH.md) and [file manifest](SHA256SUMS) form one record. The earlier tag and its verdicts are preserved. A later finding here supplements those verdicts and does not backdate the additional argument.

## PS-MX00. Versions and record conventions

PS means the [original TeX](../../../releases/v1.23.0/schanuel.tex), R27, revision `61c65a27139ab76a55582056ee75f876c21ca669`. All PS line numbers below and in the companion refer to that file. MX means the checked co-release manuscript. R means the full revised Schanuel text obtained from [the exact patch](r27-maxwell.patch). Files are bound by SHA-256.

| Object | Digest |
| --- | --- |
| PS | `a13255a1c08f6edb53e0cef779db380ad133ffc184d2005e08f124cf287f2fb1` |
| MX [source](maxwell-pa.tex) | `4bf7614e5e4ebd00aab7a4ba091c8ccc6feefe5f2c8b7fd2d202a7a17bc1318a` |
| MX [PDF](maxwell-pa.pdf) | `a16b8f97ac3786277c774037f659cd79747eb9cf079bfbee5d30ee1776ed30aa` |
| Patch | `d4a2294c90013a02b2b1aeeb620786bedeaa27e5eb8f897f9a36bbb77bb18bbb` |
| R [source](../../../releases/v1.28.0/schanuel.tex) | `26cbc647df849985d378c14d905703300459057b4901f82748657aec54a95559` |
| R [local build](../../../releases/v1.28.0/schanuel.pdf) | `3cca7c4fd268cad6157fccd9c5db639d24243fc72a54d0b6855d422970aee5b7` |

The [source inventory](checks/releases.txt) includes the earlier PA verification and research notes, with the later tagged texts checked for dependence. [Related hashes](checks/related.txt) bind the earlier review and odd zeta papers used for the comparison. The tag, date and release status are matters for the repository log. The hashes above are those actually checked.

## PS-MX01. Scope objection to the localized calculation

**Affected claim.** PS 9404–9425 computes a defect by subtracting lengths of a localized Maxwell state and a scalar dilation. PS 11041–11060 minimizes over the entire Maxwell locus and the variation uses repeated-pair orbit bounds at the minimizer. PS 11412–11416 and 12954–12970 state the formula without an explicit localization hypothesis. The [earlier grid record](../../../verification/schanuel/record-grid.md) PS-G05 and PS-G11 verifies the rotation calculation and the minimization setup. The [assembly record](../../../verification/schanuel/final-grid.md) binds that review to R27. They do not supply the missing passage from localized states to arbitrary completed Maxwell states.

**Evidence.** In [A, lines 9607–9649](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/build/main.tex#L9607-L9649) and [V, lines 16003–16180](https://github.com/elliotglazer/astra-6-3-math/blob/f85acaa66a368c350b9083ea1793fdc5fc294115/exponential-graph/manuscript/exponential-graph.tex#L16003-L16180), the length argument likewise assumes localization. The longer [earlier review](../../isigma1-review/schanuel/maxwell-supplement.md) examined other routes. Its [short alternative](../../isigma1-review/schanuel/amend/README.md) and the [odd zeta argument](../proof/clarifications.tex) give the global upper estimate. Lower semicontinuity alone gives no greater conclusion. The objection to using two unspecified lengths in the completion is sustained.

**Repair.** PS-MX02–06 below give the exact result by retaining the discarded outputs. The argument is new relative to the earlier upper-bound repair. R states this at the first use, cites MX and retains the original order and speed constants.

## PS-MX02. Pad, restrictions and the test class

MX 31–129. Use the same register and birth-one metric as PS 8579–8630, 8731–8740. PS 8945–9021 gives the contractions grading a product by a quotient and kernel, with the summed defect inequality (X.3). The lower output of the comparator is the difference quotient, and the higher is the diagonal kernel. The canonical band restriction first retains the kernel for discarded low digits, then quotients by discarded high ones. On the ambient union with product tails this is contractive by PS 9026–9058. The canonical restriction is capped for a localized input by limits from larger genuine presentations. Closedness and contraction extend this to the completion. An extended core need not satisfy a cap as an enlarged register.

PS 9327–9347 defines the defect as the supremum over bands, including different bands on different coordinates. Each test is continuous by the end-function bounds of 8793–8808 and the contractive grades. The finite inequality applies simultaneously to the four common restrictions in MX (2). At each fixed output band its left terms are bounded by the full finite outputs, by (X.3) with the unused terms nonnegative. The output restrictions converge to the restrictions of the limiting outputs. Taking independent suprema of the two tests yields (2). Both input terms are bounded by their pad suprema throughout. This proof works with extended nonnegative values and requires no transitivity of general restrictions.

For a dyadic shift, PS 9213–9218 realizes the change in the ambient union and therefore on its completion. Translating both ends of each tested band gives isomorphic finite grade tests in both directions. PS 9270–9274 gives simultaneous real matrix equivariance by balancing, hence equivariance of the comparator for all scalar dilations used here. No unproved invariance of an individual bit under real rotation is assumed.

## PS-MX03. Entropy price and signed implementation

MX 130–163. PS 8731–8740 and 8790–8791 give (X.1) for rays from a common starting product. The gate fixes the start with the fresh factor cold, by PS 8850–8869. If the change of the fresh label is $E$, each value is determined by the other and $E$. Thus the sum of the two conditional square-root costs is at most $2\sqrt{H(E)}$. The conditional entropy bounds use monotonicity under a deterministic map and that conditioning cannot increase entropy, from the chain identity and concavity of $-x\log x$ with the zero term taken by continuity.

The last gate $C$ at a fixed first coordinate $w$ gives the permutation $z'\mapsto w-\pi(w-z')$. The two change entropies coincide since $w-z'$ is uniform on the group. The intervening $L$ fixes the product with the fresh coordinate hot, by the upper test. Checking $CLU=L(\pi\times1)$ and using isometry proves the factor $4T$. Finite cardinalities are dyadic and the calculation only uses a fresh copy of the given group. [The diagnostic](checks/control.py) includes the failure of a final gate that forgets to recover the original first coordinate.

## PS-MX04. Ordered shear and the two stopped comparisons

MX 165–229. Write $X=AP+R$ with $A=2^{n+i}$ at radius $n>4i$ and use $B=2^{n+2i}$. The first gate subtracts $R$ modulo $B$ on the low digits. The next subtracts $AP$ on the full cyclic group. Their supports overlap. The suggested commutation fails already at $n=5$, $i=1$, $X=65$, $Y=0$. In the specified order $S^{-1}U$ changes each target by $B$ with probability $(A-1)/(2B)$. This is at most $2^{-i}\le1/2$, giving the stated binary-entropy majorant by monotonicity and the entropy chain inequality. Apply PS-MX03 to the **whole actual capped pair**.

For the displacement of the first gate use only the shifted core of the target, which supplies the cold lower digits. Retain the true cap on the control. For the second gate use only the core of the source, which supplies the hot high digits. Retain the actual capped target. Each replacement costs twice the one-factor approximation by isometry. The inequality for a product of two isometries sums their displacements at the original point. No estimate on the cap after the preceding gate is used. In coordinates $(Y-X,X)$ grading is a contraction with the split product fixed. Taking the band limit first proves Lemma 3. Apply it to the reversed inputs and shift both outputs down for the other stop. The [working calculation](notes/finite-stops.md) records all signs and the two separate error allowances.

## PS-MX05. Existence of the marker, equality and the absence of circularity

MX 231–277. The localized marker comes from the integral-digit start $R=0$ in PS 9098–9123 and the uniform prefix argument 9354–9403. It uses the upper projection, finite piece counts and conditional orbit bounds of PS 8891–8913, 9148–9218, 9367–9383 and 11637–11662, followed by the common fixed-point argument. The integer prediction and boundary estimates there precede the use of any Maxwell scalar speed bound. The construction uses independent scalar products and the real-pair construction for complex coordinates. The fixed point is localized because the prefix orbit has common exponential tails in the normalized metric. By PS 9059–9069 and 9074–9096 the constraints pass to the closed orbit hull. In the complex case mixing is by the unitary subgroup of real rotations on the real pairs.

For a localized state, PS 9220–9229 and 9334–9339 give the result by length, with the sign of $\ell(g_t a)$ **negative** in $t$. For a general Maxwell input $x$, $c_i$ is localized by PS 9291–9325. It stays Maxwell by the simultaneous linear grade rule at 9270–9274 and by products. The two stopped outputs recentered by $g_{-h}$ and $g_h$ converge to the same marker $b$, by Lemma 3 and contraction at the second comparison. In the pad metric the errors are at most $E_i,2E_i$ respectively in the notation of the [working calculation](notes/finite-stops.md).

Write $C=\Phi(b)$ with $\Phi(z)=D(g_tz,g_vz)$. Lower semicontinuity gives $\Phi(x)\le C$. Apply the summed inequality twice with the displayed dilations and cancel the common dyadic shifts by reindexing. The left side is $C$ plus both shifted discard terms and the right side is $\Phi(x)+2C$. The marker has a finite test within $\epsilon$ of $C$. At that fixed test both discarded outputs are eventually above $C-2\epsilon$. Hence $\Phi(x)\ge C-4\epsilon$. No length of a discarded output and no continuity of the full defect are used. This restores the exact domain needed in PS-MX01.

## PS-MX06. Arithmetic and uniformity

MX 279–292. The [logic record](../../../verification/schanuel/record-logic.md), PS §§2, 7 and §9.1 give the interpretation and table rules. At PS 8489–8542 this includes executing finite operations on one given family of names, with convergence tests expressed by number quantifiers and slack. Bands and entropy sums have internal finite shapes. The action of a shift by a variable integer can be checked on the dense list to each rational tolerance by arithmetical induction from the one-position identity. The latter extends by continuity before the induction. Products of a marker are finite calculations from the same prescribed tables. There is no induction on an assertion quantified over arbitrary functions.

At any fixed model values of $m,T$ the estimate $H_2(2^{-i})\le3\cdot2^{-i/2}$ suffices. The convergence of cores requires no uniform modulus on the Maxwell locus. Given a point, first take one localized approximation, then its radius estimate, with the two errors from contraction and extension. At the chosen $i$ take the band limit. In the reverse inequality select a single test at $b$ before invoking convergence. The number of new comparison operations is fixed. No outer size or variable-accuracy grid iteration calls this proof to obtain a new table.

## PS-MX07–12. Consumers and separate findings

The [application record](notes/use-sites.md) checks the constants and hypotheses at each site. It includes the speed at the nonlocalized minimizer, the finite test on a repeated node, the hot translation and upper projection, the correct power of the Lipschitz bound in heat, the clipping qualification and the interval, frame and tree calculations. The dual clipping assertion without purity is false on anchors. The proper dual hypothesis was already recorded in [PS-GP07](../../primitive-schanuel/notes/review-grid-pa.md). The revised statement makes that hypothesis explicit. The heat formula in PS already covers the use, so no heat amendment was made.

## PS-MX13. Verification, later texts and limitations

I read the companion source at the final hash and the patch in context, including the assembled references to MX Theorem 1, Lemma 3 and §3. The revised introductory notice and abstract agree with the retained arithmetic theorem. The changed estimates apply before any new precision is counted. The [downstream record](notes/use-sites.md) includes the PA articles through v1.27.0 and the earlier odd zeta texts. No change was identified in the proof inputs used by the later tagged articles.

A separate reader checked MX 4bf7614e §§1–2 against the PS register, grade and localization passages, and also the activation estimate and upward clip error in §3. That check confirmed cancellation on recentered discarded outputs and the corrected ordering of gates. A repeated “Indeed” in the shift explanation is editorial. This review covered those inputs, without claiming an independent audit of all of PS. No open mathematical premise was identified within the stated scope. [The reproduction record](RESEARCH.md) distinguishes tests of files and finite examples from proof.
