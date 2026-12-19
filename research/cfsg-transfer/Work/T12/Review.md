# T12 research handoff and findings

## Scope and provenance

The result for assembly is [15 R1–R4](15-Selection.md).
The [project brief](PROJECT.md) fixes the problem and its
current scope. The [guide](README.md) indexes the original
working papers by input. This record concerns the
assignment based on revision
a353e318d13a88a08780c78c7e65853d8389bec6. The working
checkpoint c0afd6099fede429671c8d55db75b83cd5e0fce6 preserves
the first twelve papers and the first replay. It preceded
the two five-letter arguments and the join R1–R4. It did
not make the present joined claim. No tag is covered by
this working checkpoint.

The fifteen numbered Markdown files are the mathematical
source papers written for T12. Their present versions
include corrections and typesetting edits. The assembled
[article](projective-lines.tex) is generated from them by
[article.py](article.py). It retains their separate local
notation. The following ledger records the mathematical
substance of alternatives that did not enter the proofs.
It is an edited account of the development. Preliminary
ideas without separate manuscript versions are identified
as such below. The alternative arguments described here
are not additional hypotheses.

The [manifest](SOURCES.sha256) records this snapshot, including
the direct project sources linked by the papers and records.
Paths are from the repository root and SHA-256 is computed
with LF line endings. Run the following from this directory.

~~~text
python -B -X utf8 inventory.py
python -B -X utf8 article.py
python -B -X utf8 grid_tests.py
python -B -X utf8 replay.py
~~~

[Inventory](inventory.py) checks each linked path, the cited
line ranges, the comparison with the saved hashes and rejection
of a modified record. The manifest excludes itself. Directory
links are checked for existence. The numerical driver separately
pins the computational inputs by their exact byte digests.
For changed companion proofs compare the lines cited by the
consumers before recording a new snapshot. The manifest
does not certify those proofs. [Checks](Checks.md) specifies
inputs, observed output, rejected mutations and build details.

## Application ledger

The step labels below refer to the proof with that local
number, in both the working notes and the assembled article.
For each application the numbered proof gives the local
identification, parameter and any further hypotheses.

| ID | Available input and use | Proof and consumers |
| --- | --- | --- |
| A1 | Odd solvability, coprime generation, invariant Sylow transport and the normalizer identity, applied only to the compatible odd subgroups and their indicated normalizers. | [01 §§1–6](01-SparseSignalizer.md) gives completion when values are known on ten edges. Used by [02 §6](02-RedKernels.md) and [12 N7](12-NineRecovery.md). |
| A2 | Normal simple line in the odd-core quotient, projected rank one, two-part at least four. Local torus and pair comparison first, no assumed centrality in the preimage. | [02](02-RedKernels.md) produces the edge kernels, [03](03-PairedTransport.md) proves their normalizer is all of the original group. This supplies [05 P2](05-Projective.md) at all odd parameters, including the separate construction at three for the smaller field. |
| A3 | A largest rank-one cover over a fixed simple quotient of maximal order, or an actual normal quaternion component with its own rank hypothesis. The first input uses support at all involutions. | [04 §§1–5](04-Quaternion.md) checks the fixed-component support and both pair fusions. Its §6 compares the marked groups with the integral models. Used in P1, P5 and [15 R2](15-Selection.md). |
| A4 | A simple projected line with projected centralizer rank one. The actual nonsoluble centralizer with elementary Sylow eight is the input to [T04](../T04/02-witness.tex). The single support at large field image takes the quotient and order bound of [T09 F3–F4](../T09/Fusion.md). | [05 P1–P4](05-Projective.md), [15 R2](15-Selection.md). The inverse images are taken in a proper involution centralizer. The order and divisibility inputs concern the supplied sections. The central-extension rank test concerns the actual lifts in [T10 C](../T10/Covers.md) and [T11 D](../T11/Diagrams.md). |
| A5 | For a selected component of rank at least two, [T08 J++](../T08/10-ThirdPoint.md) excludes repetition. [T08 C](../T08/04-Singleton.md) gives the large crossing for a simple occurrence whenever all projected centralizer ranks are at least two. Restriction requires closure under all matched points. | [07 §§1–3](07-ReciprocalGrid.md), [10 L1–L5](10-LargeCrossing.md), [11 N1–N4](11-NineGrid.md), [14 J1](14-SharedFive.md), [15 R3](15-Selection.md). The two definitions of the component preimage have identical two-elements by odd index and normality. |
| A6 | An internal reciprocal pair and two commuting matched fours in the opposite component preimages. All mixed points satisfy the centralizer condition (1a) of [09](09-GridCompletion.md) in the indicated parameter ranges. | [08](08-Swaps.md) feeds [T09 G](../T09/Grid.md) and [H](../T09/FourGrid.md). Use [T09 J](../T09/TwoGrid.md) at two-part four. [10 L6](10-LargeCrossing.md) verifies the generation required for [T08 G](../T08/05-Reciprocal.md) and [H](../T08/06-Pairs.md) where applicable. At nine use N2–N4 separately. |
| A7 | For the two exceptional line types recover an actual component before using the theorems on standard subgroups. | [12 N5–N10](12-NineRecovery.md) uses the normalizer of the inner four. [13 F1–F5](13-FiveGrid.md) uses the two sign projections. [14 J1–J4](14-SharedFive.md) uses the [K10](../T09/TwoCrossing.md) Sylow group and [L](../T09/TwoCentralizer.md) at the central class. Standardness is checked separately at each exit. |
| A8 | Even field size at least eight, simple selected line and all projected ranks at least two. For the case with no internal labels the common translation action enters the Sylow argument only after the matching comparisons. | [T08 L](../T08/12-EvenLine.md), [axes](../T08/13-Axes.md), [L+](../T08/14-EvenShears.md) in [15 R3](15-Selection.md). This uses [T05 S](../T05/01-statements.tex) in the simple group. The shared case in A7 also uses [T05 N1](../T05/02-closure.tex) in a possibly proper normalizer. |
| A9 | An identification of the input table with a specified finite model. At a literal index one needs the presentation upper bound as well as the relators and order of the generated image. | [06 W1–W4](06-Witness.md) and [15 R4](15-Selection.md). [T29 Table L](../T29/Catalogue.md) with [Fixed F1–F3](../../HighRank/transfer/Fixed.md) supplies the fixed direction for the four signed indices. |

For A1–A9 the repeated elementary operations are the
subgroup, coset, transfer, element-power, Sylow, coprime
action and finite-field operations of Parts I–III. We use
multiplication tables, masks, bounded lists and actions by
explicit conjugation. The relevant bounds are given at the
ends of 01, 03–10, 12–15, with 02 and 11 feeding 03 and 12
respectively. The claims about $I\Sigma_1$ are paper
arguments using these bounds. The statement is conditional
on the named companion proofs and their respective external
and fixed-computation inputs. No additional published result
is introduced directly by T12.

## Findings and corrections

**F01. Entry at the larger two-part.** The baseline
[LinePair §4](../../HighRank/standard/LinePair.md) uses an
actual lift at the point where the projected hypotheses
alone give a perfect preimage with soluble kernel. Treating
this as automatic would leave a gap in P2. The correction
in 01–03, present in the first checkpoint, takes the cyclic
quotient at each edge, completes only its kernel and uses
the two classes to control the normalizer. Cyclicity of the
remaining odd group then forces the perfect lift to centralize
it. At the smaller field three its order bound is one.

**F02. Missing points.** In the early square-line and
six-letter reductions the data were available only on the
ten pairs. Applying full rank-four completion to those ten
values alone was unjustified. The pair-of-hyperplanes and
all-selected-four conditions in 01 allow the missing five
points. The test in [Checks](Checks.md) shows why even one
further omission cannot be ignored with that lemma. This
correction was already present in the first checkpoint.

**F03. Isolation at a mixed point.** An early approach before
08 attempted to infer isolation from the two dihedral factors
alone. A central product of two equal quaternion covers
with an interchange warns against this. For a torus
generator $u$ of order $2n$ and its copy $u'$ with
$u^n=(u')^n=v$, the element
$b=u^{n/2}(u')^{-n/2}$ is an involution. Both coordinates
are roots of $v$. The corresponding pairs of quaternion
inverters are conjugate to this element when the roots are
conjugate in each cover, as for $\mathrm{SL}_2(s)$ over odd
fields. Indeed all such roots have polynomial $X^2+1$ and
are conjugate over $\mathrm{GL}_2(s)$ by the two-dimensional
rational form. The scalar roots $\pm I$ are excluded, and
a scalar with square $-I$ has determinant $-1$. Correct
the determinant in the centralizer of a root by a diagonal
matrix in the split case or the surjective norm from the
quadratic extension in the other case. Thus
one must use the global labels. The correction uses the
mixed-point obstruction in 07 and the reverse pair in 08.
The proof in 08 also handles the possible opposite field
projection at rotation order four. This example is an
edited reconstruction of the discarded local test, without
an assertion that it realizes the global hypotheses.

**F04. The mixed centralizer bound.** It was too strong to
demand a two-group for the entire quotient at every mixed
point. The exact sufficient test is (1a) of 09. In the
ten-letter comparison and at five with reciprocal membership,
the marked centralizers can be two-groups although the
centralizer of the omitted point itself still has odd
divisors. The models in [grid_tests.py](grid_tests.py)
test this distinction. This affects T09 H and J, 10 L6,
11 N4 and 13 F4. Also, at seven the centralizers of the
three points of one inner four generate only its normalizer.
The correction in 10 L6 uses both
fours through the common half-turn and verifies independence
of the completed odd group there.

**F05. Field involutions at nine.** Nonsolubility of the
smaller fixed group fails at nine, and the two odd
involution types on six letters cannot be interchanged by
an inner relabelling. The correction in 11 N2 uses
divisibility by three after killing the indicated odd
images. The correction in 12 N5 uses the whole normalizer
of the regular four. In the six-letter replay four odd
involutions centralize that four and just one centralizes
the normalizer. Both corrections were in the first
checkpoint.

**F06. A shared four at five.** A preliminary version of
the reduction to an internal grid at inner Sylow order four
would have ruled out the semilinear interchange of the two
elementary subgroups of order sixteen. It did not account
for an interchange without a separate determinant action.
The configuration belongs to the shared five-letter case.
The revised split [T09 K](../T09/TwoCrossing.md) keeps
K10 explicitly. The torus exclusion [T09 M](../T09/TwoTori.md)
is used only at $q\ge11$. For five the new proof in 14 uses
the nonnormal Sylow four inside the projected simple group
and strong closure in the proposed normalizer. It recovers
both full centralizers and vanishing of both odd cores
before applying the shared recognition. This gives $J_2$,
separate from $A_9$ in 13. The initial exclusion was a
working proposal, never an established T12 theorem.

**F07. Scalar and field adjustments.** At [T08 12 §5](../T08/12-EvenLine.md)
the adjusted representative must remain in the common
centralizer. Both representatives fix the marked point, so
the odd adjustment lies in that intersection, and hence in
its odd core by normality. This justifies taking the indicated
intersection before projection. In [T08 13 §5](../T08/13-Axes.md)
one must treat independent field powers. In its notation
the product character has image of order $e$ and base
image of order $e/2$. Squaring an interchange gives both
coordinates of order $e$, so $d\ge e$. At $d>e$ the two
coordinate signs agree and the proper square powers have
positive sign. At $d=e$ the middle involution cannot fuse
into the translation group by its action at a fixed marked
point. These are application checks of A8, with the
no-internal case treated separately in L+.

**F08. Witness direction.** The generated image calculations
alone cannot prove existence of the signed transition
derivations. The dependency in A9 is retained. The
small-model image replay was repeated after the assembly
changes. No exhaustive enumeration of the much larger
transition paths was carried out here.

## Review boundary and next use

The author checked the joins, the restrictions and corrections
above, and the final application and parameter tables against
the numbered papers. The T09 work also included a comparison
of 14 J1–J4 with K10 and L1–L4 and the initial five-letter
hypotheses. No independent review of the full proof or formal
verification is claimed.

For assembly use R1 at the chosen maximum. For an actual
standard component without that maximum retain the
single-support qualification in [05 P5](05-Projective.md).
An application outside these hypotheses would need either
the section and order data there or another exclusion of
that support. The next check for the assembly is
to compare revisions of the companion proofs against the
consuming locations in A1–A9 and ensure that the aggregate
inventory retains their proof and source dependencies.
There is no full classification or tagged release claim
in this directory.
