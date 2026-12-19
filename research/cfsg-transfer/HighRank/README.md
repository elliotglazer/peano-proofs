# Higher rank in the arithmetic classification

**Internal research checkpoint · 18 December 2026 · under review.** The [four implications](../FinalRank/22-catalogue.tex#L426) in Part IV are the open problems here. This collection contains working proofs, alternative arguments, historical source comparisons, programs, data and critical reports. No assertion first made in this collection has a release verdict. Read the hypotheses in each file. Several conclusions require hypotheses for which a general proof is still missing.

[History and findings](RESEARCH.md) · [Files and origins](SOURCES.tsv) · [Stored digests](SHA256SUMS) · [Earlier papers](../README.md) · [Exact output test](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/releases/cfsg-v2.0.0/cfsg.tex#L446-L586)

## Two transfer arguments

For a standard finite list of cases there is an important distinction between reducing a variable table to that list and checking a fixed item on it. The [fixed-instance theorem](transfer/Fixed.md) explains when a proof for a fixed parameter suffices, how to bound the ambient order from an involution centralizer and how to obtain the word derivations required by a presentation. For varying parameters these reductions must be uniform. A [case with centralizer of order 28,800](transfer/Five.md) illustrates the distinction.

[Placing virtual characters](transfer/Placements.md) gives a method of determining a finite group order from a partial set of columns. Integral congruences and orthogonality bound all possible positions of the known columns in an unknown table. Products of classes and a least-norm calculation restrict the remaining character degrees. The columns themselves must be proved from the local hypotheses. The two examples below use the same general argument.

## Four double covers

The [first edition of Part V](../Double/README.md) gives the [precise inputs](../Double/PROJECT.md). The argument starts with a nonabelian simple group and a normal perfect double cover of $A_m$, $m\ge8$, in an involution centralizer, under either of two conditions on the centralizer of the cover. See the [history](../Double/RESEARCH.md) for the source comparisons and the decision to prove both recognition and the exact presentations directly.

| Degree | Research notes | Assembled argument |
| --- | --- | --- |
| 8 | [Local structure](standard/DoubleEight.md), [seventeen directions](transfer/Seventeen.md), [recognition](balance/McLShort.md) | [The representation](../Double/10-mcl.tex) and [presentation at index 10](../Double/11-mcl-words.tex) |
| 9 | [Nine](standard/DoubleNine.md) | [Exclusion](../Double/05-nine.tex) |
| 10 | [Ten](standard/DoubleTen.md) | [Exclusion](../Double/06-ten.tex) |
| 11 | [Local argument](standard/DoubleEleven.md), [fives](standard/LyFive.md), [classes](standard/LyClasses.md), [products](standard/LyProducts.md), [powers](standard/LyPowers.md), [forty-two directions](transfer/FortyTwo.md) | [Order](../Double/17-table.tex), [geometry](../Double/18-geometry.tex), [transport](../Double/19-transport.tex), [uniqueness](../Double/20-triangles.tex) and [presentation at index 22](../Double/21-ly-words.tex) |

The [replay instructions](../Double/COMPUTATIONS.md) cover the calculations. The independent [working notes](standard/LyChecks.md) and [order review](balance/LyReview.md) have their own stated scope.

## Abelian Sylow groups

The [Part VI draft](../Abelian/README.md) starts from the [lifting guide](lifting/AbelianGuide.md) and reaches [the Janko comparison](../Abelian/16-janko.tex). See [the readings](../Abelian/REVIEW.md), especially the corrected [balance argument](outer/EightBalancedCorrected.md) and [valuation](projective/02-columns.md). The [Ree plan](projective/ree/Dependencies.md) gives a proposed order of proof for the remaining case. The [strong closure guide](lifting/StrongGuide.md) explains a possible application.

## Further working arguments

These arguments retain their own hypotheses and checks. A conditional comparison on a catalogue input requires a separate reduction to that input before it can be used for an arbitrary group.

* [The standard component guide](standard/Guide.md) states the assumptions on the embedded subgroup and the remaining cases. For one field action see the [determinant case](balance/HS.md), [gluing](transfer/HSGlue.md) and [marked comparison](balance/HSMatch.md).
* For the field-action problem see the [restriction from line orbits](projective/47-lines.md) and [diagram comparisons](projective/48-diagrams.md). The latter draft targets exact orders at indices 19 and 20 and divisibility bounds at 24 and 25. Its published inputs are specified separately.
* [Simultaneous signs](lifting/MarkedClassical.md) treats explicit dimensions in odd characteristic. [Displacement on a single component](outer/SingleDisplacement.md) uses a corresponding mark in the quotient centralizer.
* For characteristic two see the proposed [pushing-up theorem](quasithin/MS93.md), the [multiple-centralizer analysis](quasithin/Empty-centralizer.md) with its full rank condition, and a [rank inequality](three/Twice.md) assuming strong embedding at three.
* [Uniqueness at three](large/UniqueThree.md) uses a hypothesis on proper sections. [One odd plane](large/PlaneNormalizer.md) uses the full displacement argument. The [direct lift tests](large/SporadicLifts.md) and [O’Nan test](large/ONan.md) have separate input records.

## Where the other cases stand

| Open implication | Current work |
| --- | --- |
| Component after factoring out the odd core | The [selection and lifting papers](lifting/Selection.md) and [balance](balance/README.md) address passage from the quotient to the ambient group. [Outer actions](outer/README.md) and [standard components](standard/README.md) give further reductions under specified hypotheses. The [quaternion cases](quaternion/README.md), [projective analysis](projective/01-eight.md), [field character](projective/19-rank-two.md) and [Ree argument](projective/ree/01-action.md) treat particular inputs. |
| Characteristic two type, $e\le2$ | The [local analysis](quasithin/Local-review.md), [linear case](quasithin/MS-linear.md), [binary case](quasithin/MS-binary.md) and [J4 comparison](quasithin/J4-review.md) have separate hypotheses. Read these together with [B6](../B6/). |
| Characteristic two type, $e=3$ | [Local obstruction](three/Gap.md), [involution lifts](three/Lifts.md) and [a minimal lifting subgroup](three/MinimalLift.md) investigate a stronger embedding condition at three. See [B7](../B7/) for the larger reduction. |
| Characteristic two type, $e\ge4$ | [The binary reduction](large/Bridge.md) begins with an additional witness. Examples include the [width-ten](large/E6Closure.md) and [width-sixteen](large/E7Closure.md) identifications. The [width-28 calculation](large/CubicOrbit.md) is preliminary. See [B8](../B8/README.md) for the other inputs. |

The notation $e$ and the allowed uses of the catalogue on smaller sections are fixed in [Part IV](../FinalRank/22-catalogue.tex#L404). In particular a conclusion assuming the correct local witness is useful only after proving that the witness exists or treating its absence. None of the four implications is marked complete.
