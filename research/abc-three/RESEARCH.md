# Working history

[Results at a glance](README.md) · [Target](PROJECT.md) · [Checks and versions](CHECKS.md) · [File hashes](SHA256SUMS)

## Starting points

The [first PA manuscript of this series](../../releases/v1.25.0/abc.tex) and its [research guide](../abc/RESEARCH.md) give the five-level bound. The [OpenAI source record](../abc/notes/wt-01-route.md) covers the two-contact arithmetic and tensor arguments. The [Alpöge notes](../abc/notes/wt-alpoge.md) and [criterion comparison](../abc/notes/alpoge-criterion.md) identify the sharper assignment and its different input. Importing the latter criterion as an axiom would change the PA question.

## From five to four

* [A shorter list of slots](four/wt-stronger.md) uses a weighted count of the restrictions from the three marked forms. [Sharpening the scales](four/obstruction-scales.md), [elimination variants](four/attempts-price.md), [an alternative height estimate](four/wt-height-attempt.md) and [one linear factor](four/wt-linear-row.md) record intermediate and unsuccessful attempts. The [finite controls on integer copies](four/checks/alternate-wires.md), [choice of wires](four/checks/wt-wires.md) and [plane comparison](four/checks/ps-plane.md) belong to these explorations.
* [Capping the degrees](four/wt-polar.md) makes the tolerated fraction of failed channels independent of the much smaller aperture parameter. [Four levels](four/four-level.md) gives the calculation, combined in [the manuscript](four/abc4.tex). The [original assembled source](four/drafts/assembled-01/abc4.tex) and [module hashes](four/drafts/assembled-01/modules.sha256) are retained. See [the earlier reading](four/checks/wt-previous.md), [arithmetic check](four/checks/wt4-author.md) and [polarization, transport and application check](four/checks/wt4-polar.md).
* The degree of the eliminant need only affect certain logarithmic losses. The representation of large integers by small digits still has too many coordinates for a three-level result at these scales. Changing a constant in the displayed threshold alone does not address this.

## Reducing the number of variables

The two lines of work start with [T3-P01–03](attempt/price/notes/starting-point.md) and [AR3-F01–05](attempt/arrays/notes/roots.md). The older [scale record](attempt/price/drafts/starting-point-01.md) and [module drafts](attempt/arrays/drafts/01/) are preserved. The linear modulus, binary powers, ordinary Taylor rows and the choice of a residue place are all relevant. In the [basic paper](attempt/arrays/checks/partial.tex) the degree of the number field can be large even though the number of labelled entries is polynomial in the slot count. The [prime calculation](attempt/price/modules/primes.tex) and [finite variant](attempt/arrays/modules/finite.tex) give explicit alternatives to an unspecified density claim.

The [multiple-column version](attempt/arrays/checks/branch.tex) has a different value of $k$. See [AR3-B01–04](attempt/arrays/notes/branches.md) for the reason for the additional ordinary variables, the common multiplier and the full column count. Its estimates are for that version alone. The [local scalar](attempt/arrays/modules/clearing.tex) clears denominators at other places over a simulation prime after a full product has been formed. It does not enlarge the available set of offsets. [AR3-C01–08](attempt/arrays/checks/arithmetic.md) records what has been checked in the two arithmetic arguments.

## Why the existing obstruction stops

The proof in [§6 of the earlier paper](four/modules/transport.tex) needs simultaneous congruence, joint height bounds at every place and two estimates on matrix ranks. One rank estimate concerns a kernel shared across labels. The other concerns each label separately.

1. The [displacement calculation](attempt/arrays/notes/displacement.md) gives a height obstruction to some direct interpolation schemes. It records a withdrawn multiplicity estimate and the corrected calculation. The rank in that argument is a characteristic-zero displacement rank, a stronger condition than the required error on the packet spaces.
2. [Elementary dilation](attempt/price/notes/dilation.md) works over the new fields. In the three-by-three example one conjugated offset in the upper right is irrational. Increasing the length of an integer list cannot create the missing coincidences. Over a formal coefficient ring even the differential condition on a moving line is relevant.
3. [Polynomial boxes](attempt/price/notes/polynomial-masks.md) make more products possible. A Taylor lift of the root variable makes its displacement vanish to the required order. Its correction to the actual record still has a unit derivative. An exact equality which uses the full minimal relation of the root could escape this objection. The current degree and size estimates do not establish one.
4. An experimental method introducing a common scalar in several channels is described in [the note on extra parameters](audit/parameters.md). A decoder on the outside sites still needs the scalar, and the price estimate does not allow sending the whole list of scalars there.

## A family in place of local representatives

The [Laurent family](attempt/arrays/cyclotomic/records.tex) produces integral labels at roots of unity and the target at a specified tuple. If the complete array to be appended is polynomial in the parameters within the stated range, a linear map at the stack site can append it exactly. At split certificate primes lift the parameters first, then evaluate all record expressions by Witt operations. The [certificate](attempt/arrays/cyclotomic/certificate.tex) tolerates the resulting lift of the target. [AX3-1–3](audit/ordinary.md) give a separate small-degree test. Any successful projection must retain nonvanishing on a target column as well as identity on the helper family. A projected zero row does not help.

The [initial assembly](audit/cyclotomic-01.tex) stopped there. The [new projection argument](attempt/arrays/cyclotomic/projection.tex) gives a further limitation. One can shift the quotient and Bézout representatives in the construction while retaining all the original numerical bounds. For this choice, the graded degree of a nonzero product with the required divisibility exceeds that permitted to a projected row on the full Laurent family. This is an identity over every field. See [the proof checks](attempt/arrays/checks/cyclotomic.md) and [five other attempts](attempt/arrays/notes/attempts.md). The proof uses algebraic independence of the parameters and the degrees of the shifted representatives. It leaves open other specializations and methods which retain the higher Witt coordinates.

These are distinct possible continuations. Any new argument needs to specify which family of probes it uses, where each index is read, how the common comparisons are obtained, and how its costs fit the triple tower. A new result using an additional unproved premise should retain that premise in the theorem statement.

## Records retained

This directory preserves the substantive working TeX, arithmetic and geometric notes, checks, and earlier versions listed above. The two project paths were shortened to `four/` and `attempt/`. Links to older repository files were changed to fixed revisions after comparing the actual bytes, and the module assemblers were adjusted for these paths. [The reverse patch](original-layout.patch) records these edits. It restores the old text inside this directory and presupposes the old checkout layout for its links. Use an expendable copy for that operation. The [prior hashes](prior.sha256) refer to repository paths at revision `599f44a7a6319fa96c7f26f97a00e8564160a801`. There is no claim to preserve unsaved work or external source archives.
