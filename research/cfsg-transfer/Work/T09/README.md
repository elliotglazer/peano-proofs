# T09. Projective-line fusion

## Selected line with field image

[PROJECT](PROJECT.md) fixes the target and source revision.
[Fusion F1–F7](Fusion.md) gives the exclusion in $I\Sigma_1$ for a
normal simple projective line $L$ in $X_t=C_G(t)/O_{2'}(C_G(t))$
with $C_{X_t}(L)=\langle tO_{2'}(C_G(t))\rangle$, even field
projection and $m=(q-1)_2/2\ge8$. All determinant images and the
arbitrary odd kernels are retained. For the assembled exclusion
use the primary maximum on simple component quotient order and
$K_C(G)$ on the proper sections. There is no ambient positive
witness in this excluded branch.

* F2–F3 give the marked common centralizers and exact residual
  alternative without the selection assumptions. The single support
  has (4)–(5), including the possible loss of index two on lifting
  the fixed group. F4 uses the indexed witness on that section,
  and uses the size maximum only for the indicated Lie and numerical
  tests. F5–F6 complete the two paired branches and both transfers.
* [Parity P1–P4](Parity.md) proves $m_2(G)\le9$ directly without
  a maximum or an indexed witness. Together with
  [T11 D1–D6](../T11/Diagrams.md) and [T10 C1–C3](../T10/Covers.md)
  it excludes literal indices $19,20,24,25$ in the actual central
  cover. This closes the four residual numerical inputs after
  projective chapters 45 and 47. The independent order bound
  of T11 on the larger diagrams is unnecessary here.
* [Direct D1–D4](Direct.md) proves the Sylow normalizer bound before
  selecting supports and gives restrictions on direct transfer.
  It does not remove the selection assumptions for every single
  support. [Rank R1–R4](Rank.md) retains an earlier self-contained
  abelian approach with its limitation on the central kernel.
  [Relative V1–V2](Relative.md) improves its bound for $c\notin K$
  to four and gives six for $X_c$ in the nontranslation cases.
* [CHECKS](CHECKS.md) records source details, replay commands,
  observed results, negative controls and the precise limits
  of the two numerical replays. Its C4 records the independent
  [four-space test](four_space.py) for the additional results
  below. The new rank arguments and the grid results have no
  numerical hypotheses.

## Additional reciprocal grids for T12

These are separate results for a singleton simple projective type
with centralizer of elementary rank at least two, in the setting of
[T08 Theorem C](../T08/04-Singleton.md) and
[T12 07](../T12/07-ReciprocalGrid.md).
They do not assume the order-two action kernel of Fusion.

* [Relative V3–V4](Relative.md) gives the rank bound at a reciprocal
  inner pair and the independent rotation squares on a grid.
* [Exterior E1–E7](Exterior.md) excludes simultaneous exterior
  reflections via the extraspecial group of order $32$ and the
  two-by-two binary matrix action.
* [Grid G1–G5](Grid.md) proves that $X_{bf}$ is a two-group at
  each mixed point of a reciprocal inner grid when
  $n=(q-\eta)_2/2\ge8$ with $q\equiv\eta\bmod4$, using also
  [T12 08](../T12/08-Swaps.md). G6 gives the extension to $n=4$
  in odd extension degree. This supplies the premise of
  [T12 09](../T12/09-GridCompletion.md) in the stated ranges.
  T12 08 gives the direct interchange exclusion independently
  of Grid and Exterior.
* [FourGrid H1–H6](FourGrid.md) gives T12 09 (1a) when $n=4$
  in even degree with $q\ne9$. Its strong-closure step uses
  [T05 N1](../T05/02-closure.tex). The fourteen centralizer
  tests suffice without showing that the whole mixed-point
  quotient is a two-group in this case.

These results use actual reciprocal pairs on grids. For $n\ge4$
the entry arguments are [T12 10](../T12/10-LargeCrossing.md)
and [T12 11](../T12/11-NineGrid.md). The latter also supplies
the two replacements needed to apply FourGrid at $q=9$.

## When the inner Sylow group is a four

Assume the same T08 singleton hypotheses with simple line type,
all projected centralizer ranks at least two and odd $q\ge5$,
$q\equiv3,5\bmod8$. No rank-one assumption from Fusion is used.

* [TwoCrossing K1–K3](TwoCrossing.md) gives a grid or four
  matched planes in a binary four-space with a common inner
  four. [TwoTori M1–M3](TwoTori.md) excludes the latter for
  $q\ge11$ by two uses of FixedCharacters, first on the field
  quotient and then on the odd rotation subgroup.
* [TwoGrid J1–J6](TwoGrid.md) supplies T12 09 (1a) on the
  grid. Use T12 09, T08 G and H with LineFour §2 to exclude
  this case for $q\ge11$. At five use the separate argument
  [T12 13](../T12/13-FiveGrid.md) for $A_9$.
* At five, for the four matched planes, [K4–K10](TwoCrossing.md)
  forces a Sylow subgroup of order $128$ with two elementary
  groups of order sixteen interchanged. This uses T05 S at the
  ambient simple group. [TwoCentralizer L1–L4](TwoCentralizer.md)
  gives the normal extraspecial subgroup of order $32$ in
  the second centralizer modulo its odd core, and the marked
  centralizer test there. [T12 14](../T12/14-SharedFive.md)
  uses this to recover $J_2$. For the positive answers use
  the witness transport in [T12 06](../T12/06-Witness.md).

Multiple occurrences and lines in characteristic two beyond the
field of four elements are separate from these singleton
results. No unrestricted classification is asserted here.

