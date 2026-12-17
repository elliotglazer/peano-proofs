# R39 · Phase transfer and the support cube

Research record, 17 December 2026 UTC. This folder gives five proof sections, their revision history and the supporting checks for a joint paper. [The square brief](PROJECT.md) and [the support brief](support/PROJECT.md) specify the two settings. [PL-A01–07](ledger.md) and [SP-A01–07](support/ledger.md) are the mathematical verification records. [Finite controls and source checks](checks/diagnostics.md) give reproducible evidence. [The main manifest](SHA256SUMS) binds every local file except itself. [The companion manifest](checks/inputs.sha256) binds the separate mathematical inputs and checked versions of their consumers.

## How to read the result

On the fully symmetric square the samples have order $\log n$. The first argument extracts binary rank at a specific near-extremal threshold. The second argument allows arbitrary fixed additive loss and any required divisor by using root-of-unity lists and adaptive estimation. Its global conversion to degree $O(n^2/\log n)$ is in [the partner proof](../../phase-symmetric/log/drafts/04/lossless.tex).

The list induction for arbitrary $d$ allows $O(k^{d-1})$ bits to describe the top-order approximation on $k$ sampled sites. On the support cube with one independent bit per subset of size at most $d$, $k$ has order $(\log n)^{1/(d-1)}$. [The global support result](../../phase-symmetric/log/support/drafts/02/lossless.tex) uses phase degree $O(n^d/k)$. In a physical array with repeated supports, [the chart comparison](support/physical.tex) controls an average of phase tests on the actual copied-bit restrictions with a physical common exterior. Replacing that average by one ambient test would change the assertion. [The mixed-order section](../../phase-review/log/support/optimal/drafts/01-optimal.tex) gives a further degree improvement for those same restrictions.

## Provenance and drafts

| Argument | Research trail | Final local proof |
|---|---|---|
| PL-01 | [Threshold transfer](notes/conversion.md). The [original version](drafts/01/phase.tex) used an angular estimate and the earlier long intervals. [Revision 02](drafts/02/phase.tex) uses the direct interval sign estimate and adopts [the Gaussian rational calculation](../../phase-audit/log/drafts/01/round.tex) with its lemma label changed. | [phase.tex](phase.tex) |
| PL-02 | [List degree](notes/degree.md). The [first argument](drafts/01/dyadic.tex) uses the R38 clipping calculation. [Revision 02](drafts/02/dyadic.tex) also includes the fixed-error sine argument from the coding work. | [dyadic.tex](dyadic.tex) |
| PL-03 | [Signed row relations and divisibility](notes/rows.md). [Revision 03](drafts/03/dictionary.tex) introduced a list at arbitrary constant bias. [Revision 04](drafts/04/dictionary.tex) uses the finite injection comparison in place of the beta integral. | [dictionary.tex](dictionary.tex) |
| SP-01 | [Derivative and arithmetic](support/notes/derivatives.md). [Initial induction](support/drafts/01/dictionary.tex), then the [integer separation proof](support/drafts/02/dictionary.tex). Revision 03 moved the indicator out of the superscript in the derivative formula to avoid a font warning. | [support/dictionary.tex](support/dictionary.tex) |
| SP-02 | [Change of cube and prediction](support/notes/physical.md). [Revision 02](support/drafts/02/physical.tex) contains the direct adaptive proof, retained in revision 03. | [support/physical.tex](support/physical.tex) |

Where a draft directory retains a repeated fragment its bytes determine whether a change occurred. The articles here are prepared for assembly. Historical print numbers cited in the verification records are checked against the preceding R38 input. Source labels in R38 citations are to be replaced by print numbers at assembly.

## PA inventory and dependency order

The sole background arithmetic for these sections is ordinary PA with first-order induction on numbers, including codes of finite sequences and arrays. Pairings, bounded enumeration, subset sums, cellwise products, binomial coefficients, powers, integer roots, permutations and list manipulation use finite recursions. Rational complex arithmetic uses pairs with positive denominators. Direct term estimates for the power series on bounded intervals give arbitrary precision in the elementary phase identities. The scalar arguments use Cauchy, the variance identity, the first and second moment inequalities and finite summation. All exponents in size conditions can be majorized by integers. The following records specify the remaining dependencies.

1. PL-A01–02 use finite Walsh expansion, the clipping and Bernstein proof of [R38 Lemma 20.2](../drafts/02-inverse.tex), the elementary trigonometric inequality proved in the text and dyadic number tests. The clipped projection argument only needs the second moment and works again for positive contractions in SP-A07.
2. PL-A03–04 use the ratio-four [interval proof](../../phase-root/log/drafts/02-intervals.tex) and [sign estimate](../../phase-audit/log/drafts/01/sign.tex). PL-A03 contains the correction proof. The rank conclusion is a finite binary elimination. PL-A05–06 use the real interval estimate, the chord decomposition, a binomial ratio, finite counting and the geometric sum on integer root indices. There is no parameter selection depending on the final function in the size law or dictionary.
3. SP-A01–02 detail the one numerical induction on $d$, including exact comparisons in the presence of algebraic roots. SP-A03 specifies the growth estimates and the alignment of the list with [the predictor](../../phase-symmetric/log/support/drafts/02/predict.tex). SP-A04–06 use [the finite joint measurement](../../phase-review/log/drafts/04-measurement.tex) and the centered-summand tail proof in [R38 Lemma 6.1](../../phase-root/net.tex). The prescribed rules are finite trees and integer-indexed tests. Projection is by rational elimination on a fixed real linear space. Higher-precision approximations of the effects can respect their sum exactly. The law, all learners, the common exceptional set and the individual approximation steps have separate orders of choice recorded in the ledger.
4. The [mixed-order improvement](../../phase-review/log/support/optimal/drafts/01-optimal.tex) follows SP-A06 and draws on PL-A01. Its proof uses the positive contraction directly and gives the needed finite arithmetic on the torus. SP-A07 checks this transfer. Neither of the earlier list arguments depends on that improvement.

For clarity, a testable linear order of modules is the list returned by `files()` in [order.py](checks/order.py). In this order [dyadic.tex](dyadic.tex) comes before the decoder and [phase.tex](phase.tex) comes after the single-mask measurement. [dictionary.tex](dictionary.tex) precedes the predictor for arbitrary losses. [support/dictionary.tex](support/dictionary.tex) precedes the support prediction and inverse, and [support/physical.tex](support/physical.tex) precedes the mixed-order argument. The full manifest includes checked early drafts which are outside this order.

All numerical diagnostics serve as independent controls. No computational outcome, unsupported preprint assertion or formal-system axiom extending PA is an input to these proofs. The named project results are invoked with proofs at the paths given. The two ledgers check the listed dependencies at their use sites. The preceding [R38 dossier](../RESEARCH.md) binds the earlier results. Publication and final assembly of the whole article are separate from this handoff.

## Reproducing the evidence

From this directory with the indicated companion folders alongside the parent folder, run the following with standard Python 3.9 or later. The first four comparisons and the final manifest check are independent of typesetting.

```sh
shasum -a 256 -c checks/inputs.sha256
python3 checks/finite.py | cmp - checks/finite.txt
python3 support/checks/support.py | cmp - support/checks/support.txt
python3 checks/order.py | cmp - checks/order.txt
shasum -a 256 -c SHA256SUMS
```

The option `python3 checks/order.py --tex` writes a temporary TeX harness to standard output with paths relative to this directory. It uses the [companion preamble](../../arity/preamble.tex) and one trial bibliography entry for R38. A reader build using that harness is described under PL-F4. The harness is a diagnostic convenience. No bibliography substitutions or release layout are specified by it.
