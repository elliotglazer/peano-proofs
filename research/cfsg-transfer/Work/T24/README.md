# T24 · Recognition at odd local rank three

This is mathematical working material for [the T24 target](PROJECT.md)
in [the plan](../../PLAN-30.md). The proofs are paper implications for
finite tables over $I\Sigma_1$. **The unrestricted B7 implication is open.**
The local recognition theorems and the fixed-model consequences below
do not by themselves produce the required subgroups on every B7 table.

## Guide

| Source | Usable conclusion |
|---|---|
| [Linear, L1–L7](Linear.md) | $\mathrm{PSL}_4(q)$ for $q\ge4$, $\mathrm{PSL}_6(2)$ or $\mathrm{PSL}_7(2)$ from one affine point group with the centralizer of one nonzero translation contained in it |
| [Affine, A1–A12](Affine.md) | In all three linear cases it suffices under B7 to have a single full 2-local of the indicated affine type. No centralizer or Sylow assumption is required |
| [Interchange, I1–I5](Interchange.md) | Excludes a normalizer interchanging the two ends by reconstructing the projective incidence component and comparing correlation centralizers |
| [Boolean, D1–D5](Boolean.md) | Excludes the remaining binary alternating shears by producing a section on sixteen letters and lifting its five commuting threes |
| [Polar, P1–P9](Polar.md) | The common symplectic and unitary geometry, the single-chart criterion, proof of the exchange map and the four parameter checks |
| [UnitaryFive, U1–U3](UnitaryFive.md) | The distance-two common neighborhood in the residual unitary three-space, where the higher-rank argument breaks down |
| [UnitaryCentral, C1–C6](UnitaryCentral.md) | $\mathrm{PSU}_5(q)$ from one matching centralizer of a 2-central involution |
| [SymplecticSix, S1–S8](SymplecticSix.md) | $\mathrm{Sp}_6(q)$ for $q\ge4$ from one matching centralizer of a 2-central involution. Also a full 2-local matching a point stabilizer suffices in all four polar cases |
| [Binary, B1–B8](Binary.md) | $\mathrm{PSU}_6(2)$ and $\mathrm{Sp}_8(2)$ from a single involution centralizer of the indicated type |
| [Orthogonal, O1–O9](Orthogonal.md) | $O^-_8(q)'$ and $O^+_8(2)'$ from one point stabilizer with two centralizer tests and the two fusion tests in O1 |
| [OrthogonalLocal, H1–H8](OrthogonalLocal.md) | A single full 2-local of point type suffices for $O^-_8(q)'$. For $O^+_8(2)'$ it suffices if it also contains the normalizer of one of its Sylow 2-subgroups |
| [Four, F1–F6](Four.md) | The actual $(9,0,2,1)$ row from four generating copies of $S_3$ with the indicated pair subgroups. Simplicity, exact full 3-rank four, exact local 3-rank three |
| [Exceptional, E1–E5](Exceptional.md) | The two literal generating-tuple criteria using T11 and T29, exact full 3-ranks four and five, and $S=\{3\}$ under B7 |
| [Checks](Checks.md) | Complete computational inputs, scripts, hashes, replay, outputs and the corrected unitary reversal test |

## Joining the four alternatives

Use [B7, §§1–3](../../B7/B7.md) on the original table. At each selected
prime $p$ write $A(P)$ for the competing core on a Sylow $p$-subgroup.
By [Graph](../../B7/Graph.md) it contains $P$ and is local precisely when
$O_2(A(P))\ne1$. Thus a selected full rank exceeding three forces a
nonlocal core, since the local rank is three. A connected triple graph
gives $A(P)=G$. If every selected core is local, all selected full
ranks are three and all those graphs are disconnected. These are the
competing-core cases of T21–T23.

The candidate outcomes are separated as follows by the prime and
full-rank calculations in L7, P9, O9, F6 and E2.

| Selected primes and full ranks | Candidate groups |
|---|---|
| $S$ contains a prime above three, some selected rank at least four | $\mathrm{PSU}_5(2^f)$, $f\ge4$ |
| $S$ contains a prime above three, every selected rank three | $\mathrm{PSL}_4(2^f),\mathrm{Sp}_6(2^f)$ for $f\ge3$, $O^-_8(2^f)'$ for $f\ge2$ |
| $S=\{3\}$, full rank at least four | $\mathrm{PSU}_5(2),\mathrm{PSU}_5(8),\mathrm{PSU}_6(2),\mathrm{Sp}_8(2),O^+_8(2)'$, the 52-row, indices 16 and 23 |
| $S=\{3\}$, full rank three | $\mathrm{PSL}_4(4),\mathrm{Sp}_6(4),O^-_8(2)',\mathrm{PSL}_6(2),\mathrm{PSL}_7(2)$ |

Every candidate in either full-rank-three row is classical, hence has
connected selected graphs by [ModelCores](../../B7/ModelCores.md).
So the disconnected selected graphs at full rank three require
**exclusion**, including a proper nonlocal core in that case. The
nonlocal reduction [T21, Radical](../T21/Radical.md) supplies strong
normal-subgroup constraints on that case. Its proper almost simple
overgroup conclusion at full rank three gives an indexed **proper**
socle, which is not an identification of $G$. Likewise the competing
local and strong odd embedding hypotheses in the other rows do not
supply a chart in $G$.

The remaining work includes ruling out the incompatible exits and
forcing at least one of the displayed recognition hypotheses, or an
independent catalogue identification, at every surviving table. Even
$A(P)=G$ does not give pairwise compatible matrices. No appeal to full
classification or to soundness of another formalization is made.

## Scope and provenance

The B7 notes, [v2, §§3 and 23](../../../../releases/cfsg-v2.0.0/cfsg.tex),
and the internal sources linked at their applications are the starting
mathematical material at the baseline recorded in PROJECT. The upstream
row specification is pinned in B7. The working arguments here use
ordinary finite proofs and explicitly bounded operations. The T28
connectivity proof [N1](../T28/Normalizer.md) is used at a 2-central
class. The two literal presentation proofs use
[T29, K2–K6](../T29/Conway.md) and [T11, T1–T9](../T11/Thompson.md).
The matrix seeds are read from the established project files
with provenance in [B7, Sporadic](../../B7/Sporadic.md), and the 52-row
is generated from the integral specification. The computations and
mathematical notes here were prepared for this assignment. They form
an author check and are not a claim of formal verification, complete
classification or independent review.
