# T06 working record and corrections

The objects here are mathematical working notes for the current
assembly, relative to a353e318d13a88a08780c78c7e65853d8389bec6. The
claims refer to the sections named below in this directory. None is a
review of an earlier tag. Earlier scratch calculations incorporated
during writing were not separately committed. The superseded argument
in R4 is an edited mathematical extract of that draft.

## R1. Multiplicity

The original [brief](PROJECT.md) asked for another component. A
component of rank one can share the central involution of the
selected component. The split $\operatorname{PSp}_{d+2}(q)$ example
in T1 demonstrates that the rank inference from two components fails.
It is not a counterexample to lifting. T1–T6 now count each chosen
simple type separately, preserving ties. The one smaller quaternion
possibility is sent through the singleton route. The [ledger](README.md)
records the residual dimensions.

## R2. Commutation through central kernels

The prescribed elementary groups must be actual systems even at
$q=3$, when a supported plane has no perfect rank-one group. F2
gives commutator lifts in central covers. It only uses the perfect
witness on a larger eigenspace in F3, ignoring a solitary soluble
position. F5 moves two blocks at a time and fixes the rows with
equal coefficients there. This avoids the invalid inference that a
one-dimensional spare must carry a hyperbolic pair. For the
self-adjoint restriction-of-scalars sign in L4 the plane lift is
chosen by the normalized special linear group, since a fixed
projectivity need not have a fixed lift.

## R3. Displacement on a hyperplane

A fixed missed position need not work on every short word. In F6
the displacement is the same for any two positions in the support
of the functional because their product fixes the given element.
The weight-three construction stated there even works with a single
chosen position. [Checks](Checks.md) records a second valid choice
detected by a failed negative control, and the replacement test.
The even-five proof D3 uses a position varying with the row.

## R4. Superseded reverse-diagonal calculation

Originally the reverse comparison of F4 chose a general $k$-space
in a hyperplane of $\langle t,\Gamma_1\rangle$. At
$c=t^b x_1x_2$, if only negative blocks occur, the first positions
and $t$ can then have rank $s+1$. At $s=l-2$ a faithful action
requires $x_2$ to act, since otherwise the relation with $c$ would
lower this bound to $s$. Both negative lifts must then be received.
The minimum negative dimensions on each component were

| System | A | C | O |
| --- | ---: | ---: | ---: |
| M, $q\ge5$ | 4 | 4 | 8 |
| M, $q=3$ | 8 | 8 | 16 |
| M5 | — | 6 | — |
| H | 8 | 8 | 16 |
| U | 8 | 8 | 8 |

In H and U the two exponents sum to at least 24. In M5 the sum is
at least 18. For the little symplectic orders at nine, two factors
of $\operatorname{PSp}_4(9)$ require $41^2$ in a literal group
with 3-valuation at least 16. At five the two four-dimensional
symplectic orders would require 5-valuation at least eight.
For U at three the two split eight-spaces also needed separate
alternating and projective-line exceptions. For example, an
alternating fixed factor is impossible by the order and sectional
rank. Its degree is at most 27 by the 2-rank bound 12 and even
products of disjoint transpositions. The 3-valuation would have to
be twelve, but it is at most ten through degree 26 and thirteen at
27.

The current F4 takes a pure $k$-space in **every** relevant
hyperplane, possible by dimension alone. No extra point direction
then remains, so the negative rank is at most $s$. This eliminates
the entire extra table and the $41^2$ test in N1. It does not apply
unchanged in P3, where the initial system is already pure. P3 treats
the surviving weight-three pair by 3-valuation and the central
kernel result at 25.

## R5. A small spare after field restriction

An earlier L2 bound of three on the spare in O over three failed
for a doubled block of dimension seventeen over nine. The four
transported signs then have size eight and the spare has size two.
Their positive dimensions at weight two are at least 18. After one
block is reduced the spare is at least six. L2 and D5 now include
this transition explicitly. The lower bound of three for a standard
size-four list is unchanged.

## R6. Balance versus actual quasisimplicity

An order obstruction to an arbitrary section is stronger than the
quasisimplicity needed in displacement. In particular the group in
dimension six at five in M5 and the group in dimension eight at
three in P4 were retained in the displacement calculation. F6 and
P4 bound the chief factors of the odd kernel and rule out noncentral
action. P2 uses a different argument when only a negative block of
dimension eight survives. The point is absent there, so the entire
negative sign is central in the receiving group and is still in the
supported lift. This is exactly where a perfect central 2-kernel
over index 25 matters.

## R7. Review scope

The author checked the local arguments and the attached replays.
The T07 work reviewed the shared C1–C3 and the H system in F1–F6
before the reverse-diagonal simplification in R4. This is
collaborative checking of a prior working draft. No separate hash
of that draft was retained and no independent verification of the
whole present manuscript is asserted. Passage from the smaller
frames to actual host identifications must be justified separately
wherever it is used.

## R8. The literal index 23

The original valuation statement retained a hypothesis at 23.
The author-copy computation was checked on the particular words,
but the final publication comparison remained unavailable. The
direct enumeration in [T11 T5](../T11/Thompson.md) now proves
the needed index upper bound. T11 T1–T8 therefore replace that
input. This is an internal dependency on the T11 computation,
not a second independent replay of its large enumeration here.
The local arithmetic and negative controls are in [Checks](Checks.md).

## R9. Two sides of a sign word

Earlier proofs bounded the image on a single side by the number
of positions there. A shorter argument for many small systems
is to test all individual signs first. If $e$ is already tested,
then on a component centralized by $e$ every action induced by
the odd intersection has an $e$-fixed preimage by parity. This
forces it to be trivial. [C5](Completion.md) gives the precise
version, with the intersection restricted to the stabilizer of
the component. This additional condition avoids assuming that
every element of the intersection acts on that component.
In [S2](Singles.md) the signs on both sides are therefore needed
at weights two and three. The same argument allows the pure
comparisons [I](Lines.md) and [V](Twelve.md). In V3 a weight-two
functional requires care, since its own two positions would
not leave a missed supported sign. Use three outside positions.

## R10. Removing the last difference at three

The initial approach left dimension ten in type C at three.
For a nontrivial full product of the five plane signs all five
are independent, making it possible to use only pure words.
For a trivial full product the pure rank drops to four, so one
must justify a larger system or a different completion argument.
The two simultaneous quaternion products then commute and
square to one, and every newly introduced row has a unitary
five-dimensional block. The prime 61 removes the literal rows.
These two cases also apply to a diagonal cover whose full
product vanishes although the individual products do not.

In the independent case an attempt to use a positive six-space
at every hyperplane encountered an unnecessary characteristic
three kernel problem. In [X6](Ten.md), only characters of
support one and two need be removed by direct displacement.
On an odd chief factor a smallest remaining nonzero support
would have size at least three. Two positions in that support
supply a perfect four-dimensional group centralizing the other
positions, where the noncentral plane sign cannot act as a
scalar. This argument covers higher weights without an
unproved assertion about all odd kernels of an involution
centralizer on the literal rows.

In [X7](Ten.md) the completion omits the point, so membership
of a product of that point and a sign in the original frame is
unavailable. The exact simultaneous fixed group inside the
proper normalizer instead supplies both pairs of eigenspace
blocks. Their total valuation excludes every literal host.

## R11. Quadratic dimensions thirteen to sixteen

[Six](Six.md) replaces the four disjoint signs by the even
products on six pairs. At weight four the smaller side has
only two pairs left. Its sole pair sign still forces that
side by C5. For displacement the support of size two and
its complement must both be omitted, and one can choose
a three-space in their common hyperplane doing this. The
support size three uses a crossing pair in the complement
of each four-position row. [EqualPlanes](EqualPlanes.md)
checks the independent version on nonsplit planes using
the two possible signed exchanges. The pointed extension
uses a possible central correction at a weight-two row.

In [ShortOrthogonal](ShortOrthogonal.md) the smaller labels
over the normalizer require marks even on a quadratic
seven-space. A central involution gives a mark when present
but need not normally generate its component. R3 therefore
uses the terminal derived subgroup over the **whole**
centralized component and its normal closure by odd index.
For a centerless seven-space take the sign on six coordinates
of square determinant. At three they form a nonsplit
six-space, so six split coordinates would give the wrong
spinor class.

## R12. The two thirteen-valuation literals

At 19 and 24 a four-space paired with a six-space over three
has combined 3-valuation thirteen, equal to the full available
valuation. This does not exclude their product by order.
In [Thirteen](Thirteen.md) a Sylow subgroup of this product
must instead yield a section of index or kernel three from
the split orthogonal eight-space action. Its center or
abelianization respectively rules that out. This argument
uses an actual common product section in (F2). At the other
two literals with sufficient valuation the perfect-cover
assertion is needed at a matched row, where one negative
receipt forces the other.

## R13. Central quotients at 25

At 25 an order comparison alone leaves room for a nine-space
or a symplectic eight-space at three. [TwentyFive](TwentyFive.md)
addresses central extensions using the commuting action of a
parabolic on a large elementary abelian 3-group. Restricting
to central extensions suffices only after Q5 or P4 has been
applied to the odd chief factors. The crucial local input is
the six-dimensional fixed space in type a of the $2Suz$
action. Its pointwise action kernel has 3-part three.
Fixing a four-space inside it gives at most a further factor
three by the Cayley transform even when the subspace is
degenerate.

In W5 the stabilizer of a vector of symmetric rank two would
be too small in the split case. The stabilizer of its **line**
preserves the extraspecial group at that vector and permits
interchange of the two coordinates. The test in [Checks](Checks.md)
detects loss of one row if that interchange is omitted.
The additional published input in W is dispensable in the
maximum statements. The author checked the W2 data and
local proof. There is no claim of a separate independent
verification of the Monster's entire subgroup structure.
