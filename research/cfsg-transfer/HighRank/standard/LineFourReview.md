# A four in the centralizer of a projective line, proof review

The two results [LF](LineFour.md) and [LE](EvenExchange.md)
assume an actual standard quasisimple subgroup in a finite
nonabelian simple group. The only rank restriction is
$r_2(C_G(L))\ge2$. The arguments at $q=4,5,9$ reuse
the alternating results. In the other cases the following
checks concern the proofs at the revisions in §4.

## 1. The two entries

[Four §1](Four.md) initially has two alternatives and
requires a noncentral involution. At odd $q$, [QF](QuaternionFour.md)
first removes every even center, including a central quotient
of Sylow order four. III.8 removes the remaining odd centers in
the range used by LF. At even $q\ge8$ the Sylow transfer and
commutator argument of [EFT §1](EvenFour.md) removes the center
first. In either application the group to which we apply Four
is then simple, the second alternative requires positive
central rank, and the outer bound used for properness is immediate
from the indicated semilinear action. No premise about the
maximal order of this component is necessary.

At odd $q$, one must allow a projective involution outside
the simple group as a commuting second involution. Its
centralizer need not have the same order as the inner
one. The proof uses the centralizer and the intersection
with the torus normalizer separately. At seven the
order-24 subgroups are genuine survivors of the single
fixed-subgroup test. It is the *reciprocal* application,
giving two normal subgroups of the same intersection
$N_i\cap N_j$, that forces their commutation. The final
attachment count bounds nine elements at each of seven
distinct points by the total of 21. This step has no
analogue based just on the first normalizer.

## 2. Even field and the element of order two at an attachment

The proof in EFT §§2–7 excludes an attached translation.
In particular in [EvenSylow §1](EvenSylow.md) it really is
possible to remove each translation to get an injective
map back to the opposite centralizer. For the increase
from an intersecting Sylow group to the full Sylow group
of $C_i$, normalizer growth is inside $C_i$. Its larger
two-group fixes a member of $U^\#$ and centralizes every
translation in $V$. Hence it fixes an attached member
of the other centralizer. This is the step that would
fail for a general action on two unrelated groups.

In §2, coincident additive groups do not automatically
supply the same multiplication. The two regular cyclic
groups centralize one multiplier $c\in A-\{0,1\}$ on
$V$ and therefore contain it. Their operations on the
two graph groups differ by a nonzero shear. This
argument needs $|A|\ge4$. In §§3–4 the scalar on
the shear coordinate leaves room for the linear square
term $\gamma x$. Keeping it is essential. For nonzero
$\gamma$, the rank bound outside $E$ is $f+1$ even
when $\gamma\in A$. For the index of $Q$ in a Sylow
group the two images on the field and on the two axes
suffice. A simultaneous field and exchange cannot fix
a nonzero singular vector in $Q/V$. If they occur
independently their common fixed space on $V$ has
dimension at most $f/2$. Thus a large elementary group
is always in $Q$ and the normalizer growth test applies.

In [EvenExchange](EvenExchange.md) the two independent
multipliers are used only *after* exchange is known.
The complement is taken modulo $C_T(Q)$ of odd order.
Sylow lifting through that kernel suffices. In §3, when
both field and exchange have order two, the $\alpha$
and $\alpha\beta$ centralizers have the same size but
only the former contains an attached involution. A
conjugacy between them would be a conjugacy between
fully centralized representatives, by the preceding
bounds and exclusions. In §4 the full normalizer on
$X$ is bounded only after excluding conjugacy into $Q$
and showing that all the translates inside $S$ form
one $S$-orbit. Assuming this beforehand would miss the
coupled exchange at four.

## 3. The strong-closure dependency

[EvenClosed](EvenClosed.md) uses [StrongGuide, steps 1–5](../lifting/StrongGuide.md)
only for simple $G$ with an elementary group $A_0$
strongly closed in an actual Sylow subgroup $S$.
The exact needed conclusion is that $A_0$ contains all
involutions of $S$. The two choices are $E'$ of order
$q^2$ and $V$ of order $q$. They meet $U$ trivially,
so both contradict the conclusion. In neither case
does one assume $A_0$ central in $S$.

* In the zero-square case field involutions in $S-Q$
  are either all attached or all unattached. In the latter
  case a proposed fusion from a field involution into
  $E'$ admits a fully centralized target there by
  $eq^{3/2}\le q^2$. This inequality includes equality at
  $f=4$. Adjustment puts the fixed attached involution
  in $E-V$ and forces the target into $V$. The original
  field action on the component of that fixed involution
  contradicts membership in that component.
* With nonzero square term, an unattached elementary
  group of order $2q$ outside $Q$ would have rank $f$
  intersection with $Q$, as $S/Q$ is cyclic. The
  fixed-space bound is only $f/2+1$ for this intersection.
  Hence the groups $D$ in EvenClosed §3 exhaust the
  relevant conjugates. A second hyperplane in their
  normalizer would give a two-group of order $2^{2f-1}$
  where only $qe$ is available. This controls the fusion
  of individual elements, as required by StrongGuide.
* The needed statement is [StrongFinal §5](../lifting/StrongFinal.md)
  before the higher-exponent extension. I checked the
  entry and exit of its simple-group induction in
  [StrongLocal §1](../lifting/StrongLocal.md), the use of
  the smaller-simple hypothesis in
  [StrongDisplacements §3](../lifting/StrongDisplacements.md)
  and the final change from involutions centralizing
  the subgroup to centrality in the Sylow subgroup.
  The former on its own would not suffice. The central
  assertion comes first by StrongGuide, steps 1–4.
  StrongLocal needs only the reduction table at abelian
  Sylow, independent of these standard-line arguments.
  The arbitrary-group conclusion of StrongStructure is
  unnecessary. For the intermediate proofs see the
  separate checks [StrongReview](../balance/StrongReview.md)
  and [StrongSecond](../balance/StrongSecond.md).
  This is an interface check using those paper proofs.
  It does not independently reprove the full theorem.

## 4. Replay and versions

Run Python 3 on [line_four_check.py](line_four_check.py)
with assertions enabled. It uses only the standard library.
The calculations are tests for the uniform arguments.

* In the order $5,7,11,13,17,19$ the sizes generated by
  the two centralizers for inner second involutions are
  $4,24,660,1092,2448,3420$. For the outer choices they
  are $60,168,660,1092,2448,3420$. The calculation
  confirms the need to keep seven.
* At $q=4,8,16$ the additive subspaces containing one
  of dimension at least two number $1,4,15$. The square
  test runs over all $4,32,240$ combinations respectively.
* On all triples in (1) of EvenExchange for $q=4,8,16,64$
  the program checks the involution and fixed-group
  counts. At 16 the pairs of counts (fixed elements,
  involutions) are $(64,64),(16,256),(64,64)$ in the
  three rows. At 64 they are $(512,512),(64,4096),(512,512)$.
  In the coupled case at four the bound from two
  hyperplanes is $b^2/2=b=2$. This agrees with the
  deliberate exception at four. The arithmetic tests
  also include exponents 3 through 256.

SHA-256, 18 December 2026

| File | Digest |
| --- | --- |
| [LineFour.md](LineFour.md) | `F80E979B38A5B1E3EE80FF69026EE172CCC87CE4B75FD69B133E669D92B645A8` |
| [EvenFour.md](EvenFour.md) | `12E55FDF2F34E9B735823293D7674FE9B093206931F7A767C7D83C3613F3AD74` |
| [EvenSylow.md](EvenSylow.md) | `38B218556415D5C96D4CE7951AFB67F10BA2664953AC86F166AD57C67B8F3001` |
| [EvenClosed.md](EvenClosed.md) | `5590BB03609B1A4F70DC4AC467C98AC5EC1933A8E1A065F18BF19E89D98D6CB4` |
| [EvenExchange.md](EvenExchange.md) | `0E939369571946E3CE3E583F35B900796EBAC32B89F08845CDF9C0712CE0EEC8` |
| [line_four_check.py](line_four_check.py) | `31EEF313D6BF60FAA8FC02B15787ABA7A48F5075008FE95C9091B2CBFAA23B44` |
| [Four.md](Four.md) | `CAA53F8719C70C55F6730B0964E2BECD5889A6D238A4405FACD698A714426D12` |
| [../lifting/StrongGuide.md](../lifting/StrongGuide.md) | `28A34457A6666B5D9BEC0C813C1069AE0D4E0F3F0409D0BF3621E75B22247415` |
| [../lifting/StrongLocal.md](../lifting/StrongLocal.md) | `32D6105187A5D6850001446D23232FB10635C6F3F6738350AFDCF14637C7E5BD` |
| [../lifting/StrongDisplacements.md](../lifting/StrongDisplacements.md) | `22256C54E3C7302B9A77568E53869411D33C368B7A0F0048089D757D8CC8F751` |
| [../lifting/StrongFinal.md](../lifting/StrongFinal.md) | `7E5DB51E548E4055C2F01E99E74A18AC484D769776EE3ECABF5DC4AF106B4F42` |
| [../balance/StrongReview.md](../balance/StrongReview.md) | `DFF2D2E864CDA401271D91A36C05B10862E4419576D9887F89523DE720920033` |
| [../balance/StrongSecond.md](../balance/StrongSecond.md) | `97D92044603405C6D303A1E864549AB105E9F595ABFF65582332C7BACDB368D1` |
