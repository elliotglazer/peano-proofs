# T07 · Lifting a classical quotient component

Internal mathematical working notes for [PLAN-30](../../PLAN-30.md).
The initial assignment is [PROJECT](PROJECT.md). The results
below are paper arguments in the finite-table interpretation of
$I\Sigma_1$. They are submitted for integration and independent
review. No release or change to any tag is asserted.

## Result and scope

Let $G$ be nonabelian simple, with connected commuting graph on
involutions and $K_C(G)$ of [Part IV](../../FinalRank/22-catalogue.tex).
For an involution $t$ put $H_t=C_G(t)$, $U_t=O_{2'}(H_t)$,
$X_t=H_t/U_t$. Let $M$ be a component of $X_t$ with supplied
identification of $M/Z(M)$ as an odd classical simple quotient,
and $K$ the terminal derived subgroup of its full preimage in $H_t$.
The conclusion is $[K,U_t]=1$. Hence $K$ is an actual quasisimple
component of $H_t$. The dimension is the natural one over the matrix
field. A includes linear and unitary, C is symplectic and O is
quadratic, including both signs. The parameter is $q$.

| Application | A | C | O | Proof and input |
| --- | ---: | ---: | ---: | --- |
| All odd $q$, original requested ranges | 17 | 18 | 33 | [Normalizer §§1–8](Normalizer.md), N1.1 only |
| $q\ge7$ | 11 | 12 | 21 | [TwoStep R1–R7](TwoStep.md), N1.1–2 |
| $q=5$ | 11 | 14 | 21 | TwoStep R1–R7, N1.1–2 |
| $q=3$ | 13 | 18 | 23 | TwoStep and Normalizer, N1.1–2 |
| $q=3$, additional input | 13 | 16 | 23 | TwoStep (R1), also [T06 P1](../T06/Three.md) |

These are sufficient bounds at **every** occurrence. A singleton
of maximal order with $r_2(C_{X_t}(M))=1$ is included, without
excluding a smaller quaternion component sharing a central
involution. The proof does not infer any catalogue answer for $G$.
The original range has no remaining one-sign or paired-sign
case once the stated mathematical inputs are used.

**At a maximum** of simple quotient order among the components
of all $X_i$, [Maximum P1–P8](Maximum.md) proves the conclusion
at every occurrence of the selected type down to **A 9, C 10,
O 17**, uniformly at odd parameters. It includes the singleton
case with projected centralizer of 2-rank one. This uses the
literal ledger and [T06 Z1](../T06/Corollary.md) on the specific
four-position completion. In particular the C ten-space at three
uses the trivial perfect central 2-kernel at 19 and 20 from
[T10 M1](../T10/Perfect.md).

The input references are [T06, N1](../T06/Numerical.md).
They are explicit divisibility tests on the actual supplied
simple entries. The reduction from tag-3 witnesses is recorded
in [Checks](Checks.md). The table gives the implications
conditional on these inputs, with the external fixed calculation
at 24 and 25 and cross-row checks distinguished there. The
additional perfect-cover input for the all-occurrence table
is used only for its last line.
An independent assembly should verify the indicated cross-row
inputs on the final revision.

## Proof map

* [Exchange E1–E4](Exchange.md) constructs five involutions
  with an odd relation in an actual cover. It proves generation
  by fixed elements in odd groups and in the required odd
  classical and exceptional groups with a normalized defining
  subgroup. It handles the case when doubling the basic support
  twice would exceed the available reserve.
* [Exceptional §§1–6](Exceptional.md) excludes quasisimple
  subgroups over A or C from degree 12 and O from degree 17 in
  exceptional and half witnesses. The two commuting quaternion
  factors of a determinant four-space need a check of equality
  of their central signs in the cover. Section 5 supplies it.
* [Normalizer](Normalizer.md) uses the six-position system of
  [T06 F1–F6](../T06/Frames.md). It constructs a proper
  normalizer if the odd completion is nontrivial and recovers
  every involution centralizer inside it. Sections 2–4 check
  simultaneous lifts, paired supports and spinor corrections.
  Sections 5–7 distinguish the actual lifts, their common
  quotient and the simple coordinates of the odd normalizer.
  Section 8 specifies the proper sections and witness transport.
* [Fixed D1–D7](Fixed.md) gives the sharper fixed-component
  test at A from nine, C from ten and O from thirteen. The
  possible split sixteen-space in $E_8$ is explicitly retained.
  This uses [T16 Exceptional §2](../T16/Exceptional.md) and
  [Chambers §§1–2](../T16/Chambers.md) for rational cells
  and proves the connected-piece comparison in D3–D5.
* [Lower L1–L6](Lower.md) uses [T06 Low](../T06/Low.md)
  for the rank-five comparison. It reaches 13,14,25 for
  $q\ge7$, 13,16,25 at five and 15,22,27 at three.
  [TwoStep](TwoStep.md) controls conjugations of the
  doubled signs through a preliminary recovery of their actual
  centralizers. This removes a second basic block from the
  propagation reserve and gives the table above.

## The maximum and smaller fixed labels

* [EndpointBlocks M1–M6](EndpointBlocks.md) gives the fixed-block
  test after one sign at a maximum, including A seven and C eight.
  [ShortExchange V1–V2](ShortExchange.md) gives the actual four
  on three lines or three binary planes and the ten-dimensional
  comparison inside the smaller quadratic complement.
* [FirstSign A1–A5](FirstSign.md) places the full centralizer
  of the first lifted sign in the odd normalizer. This precedes
  recognition of the coordinate in that normalizer. The proof
  treats two exchanged coordinates in the local quotient and
  the possibility of overlapping supports.
* [Recovery K1–K6](Recovery.md) gives a partial assertion for
  a particular component over the starting label, and equality
  of the canonical lists under the additional dimension tests.
  [Maximum](Maximum.md) uses those two conclusions separately.
  The argument at P6 uses a commuting conjugate supplied by
  the isolated-involution theorem. P7 checks the larger
  coordinates by full recovery.

[SmallFixed S1–S5](SmallFixed.md) uses a larger section in the
**same** exceptional table to exclude additional inner fixed
labels for T14. [LowInner I1–I9](LowInner.md) extends this to
smaller labels. The symplectic six-space case there requires
the specified actual lift of a plane sign in the eight-space
section. The additional inner tests are independent lemmas.
The maximum theorem uses [T06](../T06/README.md) for
the repeated-type and larger-centralizer alternatives,
whereas the all-occurrence lifting table does not.
