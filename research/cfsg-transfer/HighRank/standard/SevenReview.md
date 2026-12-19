# Checks on the seven-letter obstruction

This is an author's mathematical check of [Theorem 7
and Corollary 7C](SevenOne.md). The first applies even
if the group $A_7$ is known only modulo the odd core,
provided the two-part of its centralizer in that
quotient is two. The reduction from a larger
centralizer at odd center uses [ShortRoots](ShortRoots.md)
and requires an actual standard component. The
even-center part of Corollary 7C is independent of
Theorem 7. Neither proof needs a proper-section
catalogue assumption.

## Versions

| File | SHA-256 |
|---|---|
| SevenOne.md | 5B433EF116D97A94197E55C7C7AD19EDBB8E71E293F2ACF125847A8F63FF2006 |
| SevenPair.md | E1B5859ACA03185CCF1F8F43734A6DA25272DF1434F618185F943360CCFEF610 |
| SevenRank.md | 7B08751953823C5E63297DE875C52CE5162FB436814BF6B0283DBA561BB17856 |
| SevenAscent.md | 9B06A327497CF727A8DAAF5553CF888BD911DC85ECF6255AAE9630A4162BE8D7 |
| SevenMixed.md | D37B86D4566E42F9099EAA6085F74B2D9BDE3412AC247C639C403E899681D144 |
| seven_check.py | D79B866829CE0585896BA161B0E79F385E3E3021724D0266B202B8D2BCBBCC5F |
| ShortRoots.md | 51BF2FF0AD7C7741EC3BBBA0223DBF88B9F96E4998AE73077E7D014DFF2B37DE |
| ../projective/22-dihedral.md | 2BED62B0B74BBCF894643A92633E667F07E924D23A5312E37D58130217F60463 |
| ../quaternion/01-crossings.md | E409B3610C026FFCE3A7D070B6D3A315005DE8A2D023F5B46C5167B529FC3768 |
| QuaternionFour.md | 6E6C6B81BA9E177E39A557DD11A35C9476C9E616AAE7E9EC7D101A114E5BA198 |

## Local hypotheses and comparisons

* At odd center it suffices to transport whole
  two-subgroups over an odd kernel, using Sylow
  conjugacy in the preimage of the target subgroup.
  For a larger centralizer calculated in two
  different groups, the comparisons are after
  deleting the **full** odd core. For example, at a
  regular four there is a spare normal three-group.
  It disappears in the calculation of the unique
  nontrivial square in SevenOne §2. In the split
  case the distinction among the orders $480,32,96$
  would not be justified by comparing two subgroups
  modulo unrelated odd normal subgroups.
* The use of the dihedral paper in SevenOne §2 is
  only for the $2\times A_7$ alternative. At each
  letter the five nonidentity involutions of a
  Sylow dihedral eight are squares, the central
  coset consists of red involutions when restricted
  to elements of order two, and both types of
  square four have the required normalizer action.
  This supplies the local premises of the ascent.
  The split $2\times S_7$ case starts afresh. In
  particular the argument on a plane of three red
  involutions in §3 only needs $S_5$ on the spare
  letters. No $S_6$ automorphism assertion is needed.
* Centralizing an elementary group of order sixteen
  that contains **no** red involution prevents a
  red involution from lying in that centralizer.
  The reason is the extra independent generator,
  giving rank at least five in its own centralizer.
  An elementary group already containing a red
  involution would not give this obstruction.
* In SevenPair the action on the four red cosets
  is linear on a basis only in the rectangle case.
  The order-six alternative instead uses the two
  different fixed lines at the same three-space.
  The opposite-corner products in the rectangle
  square to $d$, while their total product squares
  to one. The order-four elements themselves
  cannot be used as elementary generators.
* At even center tightness and the unique involution
  imply $C_G(z)=N_G(L)$ and supply universality at
  once. In Crossings §2 the two outer permutation
  types fix quaternion eights for different reasons.
  The three-pair type uses even products of the
  three disjoint transpositions. A spare four
  would not be available there. Exchange turns the
  commutator condition in the opposite centralizer
  into inner action here, and a cyclic eight
  then embeds in $S_7$, impossible.

## The rank-five calculation

In SevenRank §2 normalizer regularity uses the
equality $|C_R(x)|=32$ at every red $x\in R$.
Transitivity requires conjugacy both of the Sylow
groups of the red centralizers and of their Sylow
normalizer subgroups. The second adjustment may
move $t$, but stays inside $tV$. The pointwise
stabilizer of $P$ fixes $R/P$ by the commutator
with $t$, so its image has two-power order.
This proves regularity before it is used to bound
$\Theta$.

Run **python seven_check.py** in this directory.
The replay uses the standard library and exact
binary operations. For the two transposition
parameters of SevenPair it gives orders $4,12,12,6$.
For SevenRank it runs both operations on every
vector of the five-space, including the relevant
action on the two-dimensional center. A string
records $\delta_0,\delta_1,m_0,m_1$ in order.

| Parameters | First operation | Second operation | Order generated | Possible full orders |
|---|---|---|---:|---|
| 0000 | 0000 | 0000 | 4 | 4 |
| 0011 | 1110 | 1110 | 6 | 6, 12 |
| 0110 | 0101 | 1000 | 8 | 8 |
| 1001 | 1000 | 0101 | 8 | 8 |
| 1111 | 1000 | 1000 | 6 | 6 |

The third and fourth lines are a renaming of the
indices. This does not presume conjugacy. The
negative control removes the extra $\delta_i$
from the coefficient of $r_i$ in SevenRank (5).
Only the first two lines would then survive.
Conjugating the action on $E_i$ actually takes
$t$ to $t+d+\delta_i z_i$. Dropping the last
term would lose two different cases.

## The two longer normalizer arguments

* SevenAscent does not assume a Sylow group of
  $C_G(U)$ stops at order $128$. In the possible
  order-twelve normalizer action both possible
  extra directions survive the fixed-space test.
  Correction of the operation on $U$ takes place
  inside the same two-group as the chosen lift.
  During the ascent the four distinguished classes
  remain distinct even when the cyclic factor
  grows. Each stabilizer calculation is made at
  a red representative, whose centralizer inside
  the chosen Sylow group has order sixteen. Only
  after establishing index two can one infer that
  all eight available classes are red. In the last
  step when the inverted factor still has exponent
  four the displacement of the classes supplies
  the invariant vector in place of highest powers.
* SevenMixed (5) uses the nontrivial commutator
  $[w,f]=d$. It rules out the second candidate for
  the center modulo $z'$. The three scalar forms
  on $\bar R$ have three different one-dimensional
  radicals. A hypothetical red involution over
  $H=(AB)^2$ would yield a conjugate group with
  a radical of dimension at least two. This
  comparison does not require identifying its
  basis with that of $R$.
* The replay checks the five singular directions
  $1,2,4,8,15$ in $K/U$. The four red ones form
  two pairs over $F$, with three independent
  matching values. Only half of each of the four
  cosets in (11) is red. What is needed is which
  cosets **meet** the red class. The sign is
  constant on each of these whole cosets.
* In a larger normalizer the two conjugate groups
  of order $128$ are recovered as inverse images
  of the two commuting planes through red vectors
  in $X$. This uses the order-two image alternative
  first, since otherwise their intersection need
  not yet be $F$. The replay checks all sixteen
  vectors in (15) against the four red ones and
  the action (16). In (17)–(18) it is $S^+$ that
  is characteristic in $T_*$ by the two center
  calculations. No characteristicity of $S$ there
  is required. Finally in $gjS^+$ the two-pair
  action makes the kernel and image of displacement
  coincide. The remaining ambiguity in the sign
  can therefore be removed by adding the sign of
  $T_*/S$.

The computations check the small arithmetic claims.
The lifting, fusion, characteristic subgroup and
transfer arguments are in the five papers.
