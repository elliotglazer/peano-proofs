# T06. Lifting at a classical maximum

This is a working manuscript for [PLAN-30](../../PLAN-30.md),
based on revision a353e318d13a88a08780c78c7e65853d8389bec6 of the
research project. The initial scope is in [PROJECT](PROJECT.md).
The present directory is the T06 handoff for the untagged research
assembly. It does not replace a tagged handoff.

## What the results give

The ambient hypotheses are nonabelian simplicity, connectedness of
the commuting graph on involutions, and the proper-section catalogue
in the sense of [IV.22](../../FinalRank/22-catalogue.tex). The extra
literal inputs are in [N1](Numerical.md) and the table below.
Write $X_t=C_G(t)/O_{2'}(C_G(t))$. A means projective linear or
unitary, C symplectic, O either quadratic type. Dimensions use the
natural matrix field.

| ID | Result | Proof and use |
| --- | --- | --- |
| T, B, X, Z, R | At a maximum of the simple quotient order, a selected component lifts if its type occurs twice at that involution or its projected centralizer has 2-rank at least two. Bounds for **all odd parameters** are **9,10,13** in A,C,O. | [Maximum T1–T7](Maximum.md), [Endpoints B1–B6](Endpoints.md), [Ten X1–X8](Ten.md), [Corollary Z1–Z2](Corollary.md), [ShortOrthogonal R1–R4](ShortOrthogonal.md). Includes the witness on the actual component and ties of distinct types. |
| C | Odd completion of balanced intersections of rank $k$ for an elementary abelian system of rank at least $k+2$. A surviving simple coordinate would have to receive a faithful rank-$k$ action. | [Completion C1–C5](Completion.md). C5 propagates a single fixed-group test by parity in odd fibers. No classification on the ambient group. |
| F | Four, five and six supported involutions, including quaternion commutators through central kernels and matched pairs. | [Frames F1–F7](Frames.md) and [Numerical N2–N3](Numerical.md). Row H normalizes at 13,14,25 and gives displacement at 17,18,33. Row U gives both at 19 in every family. |
| D | A common $k=3$ comparison at lower dimensions, with no maximum. | [Low D1–D5](Low.md). A from 9 except 11 at three, C from 10 except 12 at five and 18 at three, O from 17 except 19 at three. D4 treats an adjacent sign with a common rank four. D5 needs the natural identification on each transported label. |
| P | C over three in dimension at least 14 also has a $k=3$ comparison. | [Three P1–P6](Three.md). Requires the extra literal tests there. P5 restores the point when one has only three other common positions. |
| Q | Rank-six even words on seven hyperbolic pairs in O over three from dimension 17. | [Seven Q1–Q6](Seven.md). Q2 checks the actual central-cover relation. Q6 gives a pure eight-pair overlap. |
| S | Ordinary four positions with the point, $k=3$. At a maximum from 9,10,17 in A,C,O except C at three in dimension ten. | [Singles S1–S5](Singles.md) and D. A at three in linear dimension nine and C at three in dimension twelve use the maximum for this choice of system. |
| I,V,X | Pure four-position overlap without the point. At three it gives linear dimension nine and C dimension twelve **without a maximum**, C dimension ten **at a maximum** or using Y,W below. | [Lines I1–I4](Lines.md), [Twelve V1–V4](Twelve.md), [Ten X1–X6](Ten.md). The stronger systems have ranks five to seven. They require the specified perfect-cover facts below. Point-plus-three overlap is not asserted in these cases. |
| O, H | Pure even products on six hyperbolic pairs in O from dimension 13, or separately on six equal nonsplit planes. | [Six O1–O7](Six.md) and [EqualPlanes H1–H5](EqualPlanes.md). At three in 13 or 14 plus use a maximum, the local exclusion in O7 or the extra published input W below. H4 adds a point, requiring the separate exclusion of 25 at three in 13 and 14. |
| Y | $\operatorname{PSp}_4(3)\times\operatorname{PSp}_6(3)$ cannot occur as a section at 19 or 24. | [Thirteen Y1–Y5](Thirteen.md). Extends X1–X6 when only 25 is excluded. |
| W | No central extension of $\operatorname{P}\Omega_9(3)$, $\operatorname{P}\Omega_{10}^+(3)$ or $\operatorname{PSp}_8(3)$ embeds at 25. | [TwentyFive W1–W7](TwentyFive.md), using Wilson's local data. Gives pure O and X systems without maximum or local hypothesis. |
| L | With one component of dimension at least 45, every eligible component there of dimension at least 19 lifts, with no maximum or centralizer-rank assumption. A stronger-input version starts at 37 with lower conclusions in L1. | [Nonmaximum L1–L5](Nonmaximum.md). Uses U and the independent block tests. The last doubled orthogonal sign in L4 is normalized through the actual cover. |
| Handoff | The independent normalizer proofs in T07 include the singleton. | [T07 Maximum P1–P8](../T07/Maximum.md) gives 9,10,17 at a maximum using Z1. [T07 Normalizer](../T07/Normalizer.md), [Exchange](../T07/Exchange.md) and [TwoStep R1–R7](../T07/TwoStep.md) use separate host tests. TwoStep gives 11,12,21 for $q\ge7$, 11,14,21 at five and 13,16,23 at three using P. With N1.1–2 alone replace 16 by 18 at three via H. See the [current T07 ledger](../T07/README.md) for subsequent improvements. |

A **selected type** is one isomorphism type of order equal to the
maximum, with a supplied witness in the stated range. If it occurs once
at $t$ and its centralizer in $X_t$ has rank one, the component is
normal there and that centralizer has the unique involution $tU_t$.
There might be one smaller commuting component with generalized
quaternion Sylow groups and that same involution. T1 checks the
possibility on actual classical blocks. Thus counting any two
components alone would not prove the needed rank condition. The residual case at a
maximum is handled by the cited T07 argument in A from 9, C from 10
and O from 17. R1 by itself still leaves that configuration in
O from 13 to 16. See [T07](../T07/README.md) for updates to the
singleton argument and [T14](../T14/README.md) for the separate
identification and witness on the ambient group. No statement
here asserts the B5 implication.

## Numerical inputs and their status

Use the zero-based signed presentation indices of
[the fixed catalogue](../../../../releases/cfsg-v2.0.0/cfsg.tex#L496-L573).
The simple group $J$ in each test is a section with proper upper group,
including when taken inside an odd normalizer. For calculations at a
literal index, it suffices to use an upper multiple in the table of
[45 §2](../../HighRank/projective/45-orders.md), enlarged by six at
14. The exceptions requiring a **lower** assertion are at 25 and
in X1 also at 24. There the exact orders are used. For perfect
central 2-kernels use the indicated facts at 25 in P,I,V,O,W
and at 19 and 20 in X. At an O maximum in the small dimensions
the exclusion by order alone suffices.

| ID | Indices | Reason and status |
| --- | --- | --- |
| N-a | 0–12,22 | [45 §2, items 1–3](../../HighRank/projective/45-orders.md) applies to supplied simple tables. In particular at 8 only the proved upper multiple is needed. |
| N-b | 13,14,18,21 | [47 §§1–5](../../HighRank/projective/47-lines.md). At 14 the remaining pointwise stabilizer may have size 96, so the multiplier six is retained. The others have the displayed exact orders. |
| N-c | 15–17 | [Co1Model §§1–3](../../B8/Co1Model.md) and [T29 Conway K1–K5](../T29/Conway.md) give the signed comparisons. |
| N-d | 19,20 | [T11 Diagrams D1–D6](../T11/Diagrams.md), on the tree and even-subgroup inputs respectively. [T10 Perfect M1–M6](../T10/Perfect.md) gives trivial perfect central 2-kernels for X. |
| N-e | 23 | [T11 Thompson T1–T8](../T11/Thompson.md). T1 gives the lower divisor. T2–T5 prove the upper indices directly, including 143127000 with 18528206 slot scans. T6–T8 complete the identification. See [T11 Checks](../T11/Checks.md). |
| N-f | 24,25 | [T11 Orders O2](../T11/Orders.md), [Checks S1 and R3](../T11/Checks.md). The fixed quotients, including their kernels and the indices in the universal groups, give exact orders. [T10 Perfect M1–M6](../T10/Perfect.md) at 25 supplies the trivial perfect central 2-kernel for P,I,V,O,W. |
| N-g | 19,24 | The additional product obstruction [Y2–Y4](Thirteen.md) uses the verified signed permutation action [T10 E4](../T10/EvenPresentation.md) and the common subgroup of T11 D1–D6. |
| N-h | 25 | Only [W2](TwentyFive.md) uses the additional fixed local data of Wilson (1988), §§2–4,11. W2 records the exact journal pages examined, definitions, corrections search and relevant centralizer bounds. |

[Checks](Checks.md) and [check.py](check.py) give the local arithmetic
and binary replays, observed output, hashes and negative controls.
At the listed multiples the maximum valuations at three, five and
all larger primes are $20,9,6$. Only 20 and 25 reach 16 at three,
and neither has factors 61, 73 or 1181. Of those two only 25 has
factor 41 or 5-valuation at least three. Only 25 reaches eight at five. Only 25 has factor
$11^2$ together with 3-valuation at least ten, and no entry has
factor 61. At least thirteen at three occurs only at 19,20,24,25.
Together with the indicated exact orders and covers these are
the order tests for N1, P, Q, B, S, I, V, X, O, R and H. Exact
divisibility for an abstract group bearing a familiar name alone
would be insufficient.

For N-f the external fixed result is A. A. Ivanov,
[*Y-groups via Transitive Extension*](https://doi.org/10.1006/jabr.1999.7882),
Journal of Algebra **218** (1999), 412–435. The [journal PDF](https://old.math.nsc.ru/conference/g2/g2s2/exptext/A.%20A.%20Ivanov-%281999%29-Y-groups%20via%20transitive%20extension.pdf)
gives the definition on p. 413 and Table I on p. 414. Sections
3.8–3.9, pp. 429–431, identify the two quotients used by O2.
The T06 source check revisited the table and quotient maps. T11 R3
records the correction check. The arithmetic use is solely on the
fixed presentations, as explained in O2 and
[Fixed F1–F3](../../HighRank/transfer/Fixed.md).

For N-e the independent comparison is G. Havas, L. H. Soicher and
R. A. Wilson, *A presentation for the Thompson sporadic simple group*,
in W. M. Kantor and Á. Seress, eds., *Groups and Computation III*,
Ohio State University Mathematical Research Institute Publications
**8**, de Gruyter (2001), 193–200. The
[author copy](https://staff.itee.uq.edu.au/havas/CDMC16.pdf),
Theorem 3.1 and §5, especially author p. 6, reports the index
$143127000$ for the subgroup generated by the first seven letters
of exactly that presentation. This particular reported computation
does not require their separate use of maximal subgroup
classification. [T11 R4](../T11/Checks.md) records the access
limitation on comparing the final published version. This reference
is retained for comparison only. N-e now uses the direct signed
presentation calculation in T11, independent of the reported
index.

## Internal dependency ledger

The files linked in the proofs contain the local checks of these
applications. The following groups the recurring inputs.

* **I-a.** [Part I.1](../../OddOrder/01-arithmetic.tex), the odd-order
  theorem there, and [B4 OddSpan](../../B4/OddSpan.md) supply the
  bounded group operations, odd solvability and rank-three odd
  completion. C1 only uses the balanced normalized values in that
  theorem. C4, F7, T7 and L5 give finite bounds for the new constructions.
* **I-b.** [LocalTransfer §§1–3,7](../../HighRank/outer/LocalTransfer.md)
  applies in odd-core-free $X_c$ and in $N/O(N)$, and transports
  the actual canonical lifts via the corresponding operator orbits.
  C3 and [RootFrame §2](../../HighRank/lifting/RootFrame.md) handle
  the even central kernel by a displacement homomorphism.
  The simple-coordinate four tests use the indexed
  [balance table](../../HighRank/balance/README.md). [MarkedAction](../../HighRank/outer/MarkedAction.md)
  is invoked on a projected lift with the extra inner sign and
  factor five verified in N3. No assumption that every lift is
  quasisimple is used to obtain the sign.
* **I-c.** [TypeAFactors §§2–3](../../HighRank/outer/TypeAFactors.md),
  [FixedInvolutions §1](../../HighRank/outer/FixedInvolutions.md),
  [FixedGeneration](../../HighRank/outer/FixedGeneration.md),
  [FourAxes §1](../../HighRank/outer/FourAxes.md) and the B5 matrix
  notes cited in F5 give the form operations, component subnormality,
  generator supports and genuine signs in covers. F2 uses quaternion
  commutators even at three, where the plane group itself is soluble.
  F6 and P4 use [Orders §5](../../HighRank/projective/45-orders.md)
  on a section of an odd chief-factor action in different characteristic.
* **I-d.** T3–T5 recheck the exact hypotheses in
  [MarkedPairs §§4–7](../../HighRank/lifting/MarkedPairs.md),
  [MarkedClassical](../../HighRank/lifting/MarkedClassical.md),
  [MarkedHosts](../../HighRank/lifting/MarkedHosts.md),
  [MarkedRecovery](../../HighRank/lifting/MarkedRecovery.md),
  [SingleSign](../../HighRank/outer/SingleSign.md) and
  [SingleHosts](../../HighRank/outer/SingleHosts.md). The maximum
  is used on full coordinates at **good involutions**. No such
  maximum is imposed on components of a proper normalizer.
  T4 recovers the layer before identifying the canonical preimages.
* **I-e.** T6 uses [ProjectedFour §§1–3](../../HighRank/outer/ProjectedFour.md)
  through fusion control, [Separation §2](../../HighRank/outer/Separation.md)
  on odd automorphisms of the actual perfect 2-cover, and the
  isolated-involution theorem of [III.1](../../RankTwo/01-isolation.tex).
  It avoids invoking the strongly closed classification.
* **I-f.** L2 and L4–L5 use [T14 Blocks](../T14/Blocks.md),
  [T07 Exceptional](../T07/Exceptional.md) at the smaller threshold,
  and [NaturalSections §4](../../HighRank/lifting/NaturalSections.md).
  The point of use is a component of a fixed group modulo its odd core.
  If one of these identifications is withheld, L2 states the exact
  replacement premise. D5 and P6 are compatibility results under
  supplied natural identification.

* **I-g.** O2 and R3 use [SeveralTests §4](../../HighRank/outer/SeveralTests.md)
  for the small quadratic group and the form operations in
  [T14 Blocks §2](../T14/Blocks.md). O5 and Q5 use the
  positive-block comparison before the odd chief-factor test.
  H2 extends [T07 ShortExchange V1](../T07/ShortExchange.md)
  to coherent signed systems on six equal planes. The
  transvections and forms in W3–W5 are given explicitly and
  use only the elementary matrix and orthogonal order formulas.

## Original work and findings

[Project brief](PROJECT.md), [C](Completion.md), [F](Frames.md),
[N](Numerical.md), [T](Maximum.md), [L](Nonmaximum.md),
[D](Low.md), [P](Three.md), [Q](Seven.md), [B](Endpoints.md),
[S](Singles.md), [I](Lines.md), [V](Twelve.md), [X](Ten.md),
[Z](Corollary.md), [O](Six.md), [R](ShortOrthogonal.md),
[Y](Thirteen.md), [W](TwentyFive.md) and [H](EqualPlanes.md)
are original working notes of this assignment, with incorporated
corrections. They include the separate longer path in L, alternative
sign systems and the small-field arguments. [Findings](Findings.md) records substantive changes,
superseded arguments and review status. These documents belong
to the research assembly. The assembler controls the
immutable revision. No public release, tag or ambient theorem is
claimed here.
