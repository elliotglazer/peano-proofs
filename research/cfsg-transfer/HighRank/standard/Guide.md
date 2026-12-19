# Standard components, hypotheses and remaining cases

This guide concerns ambient recognition in [B5](../../B5/README.md).
The [local index](README.md) gives the proof order, especially
for the alternating groups. The entries refer to paper proofs
with the computational and catalogue inputs specified below.

## 1. Starting assumptions

Let $G$ be finite nonabelian simple, $L$ an **actual**
quasisimple subgroup, and
$$
       S=L/Z(L),\qquad C=C_G(L),\qquad N=N_G(L).
$$
Assume $C$ even, $N=N_G(C)$, $|C\cap C^g|$ odd for
$g\notin N$, and no conjugate of $L$ commuting with $L$.
Call this standard. Rank means two-rank. The split in
the guide is by the rank of $C$.

For each involution $t$ in $C$ put
$$
 H=C_G(t),\quad B=O_{2'}(H),\quad X=H/B,\quad
 \bar L=LB/B,\qquad Q=C_X(\bar L).
$$
We have $H\le N$ by the intersection condition, so
$L\lhd H$. Also $L\cap B$ is the odd part of $Z(L)$
by normality, and $[B,L]=1$ by perfectness and central
displacement. The same argument gives
$$
             Q=C_C(t)/B,\qquad \bar L/Z(\bar L)=S .
$$
If $r_2(C)=1$, the Sylow subgroup of $C$ containing
$t$ has $t$ as its unique involution. Thus $|Q|_2=|C|_2$
and $r_2(Q)=1$. If $|C|_2=2$ then $Q=\langle\bar t\rangle$
since a central Sylow subgroup gives a normal odd complement,
characteristic in $Q$ and therefore trivial in $X$.

This passage explains the entries stated for $X$. Its
converse needs work. A perfect canonical lift $K$ can
act nontrivially on $O(K)$ even when $K/O(K)$ is
quasisimple. In particular the passage from
[Universal](../lifting/Universal.md) and [Defect](../lifting/Defect.md)
to an actual component must be checked separately.
[StrongCross](../lifting/StrongCross.md) works before
centrality of the odd kernel when distinct centralizers
intersect oddly and the lifts are subnormal at their
attached involutions. Its conclusion for a product
is about the whole product.

## 2. A four in the centralizer

With standardness the following results require neither
a maximum nor a catalogue of proper simple sections.

| Simple quotient $S$ | Conclusion for $r_2(C)\ge2$ | Main argument |
| --- | --- | --- |
| $A_m$, $m\ge6$ | $L=A_m$, $C=A_4$, $G=A_{m+4}$ | [Alternating](Alternating.md), [Overgroup](Overgroup.md), [Covers](Covers.md), [Seven](Seven.md), [Six](Six.md) |
| $A_5$ | $L=A_5$, $C=A_4$, $G=A_9$ or $J_2$ | [SmallFive](SmallFive.md), [PureFive](PureFive.md), [SharedGlue](SharedGlue.md) |
| $\operatorname{PSL}_2(q)$, $q\ge4$ | Only $q=4,5,9$, precisely the preceding rows | [LF](LineFour.md), [LE](EvenExchange.md), [review and checks](LineFourReview.md) |
| Odd classical simple groups outside the projective line | Impossible for every central cover | [FixedGeneration](../outer/FixedGeneration.md), [Separation](../outer/Separation.md), [FS](FiveSpace.md) |

In the last row the ranges are linear and unitary dimension
at least three, symplectic dimension at least four and
orthogonal dimension at least seven. FS is needed for
$\operatorname{PSp}_4(3)$, since there the three fixed
subgroups of an automorphism four can generate a proper
monomial subgroup. [FS §4](FiveSpace.md) also works
through an odd kernel under the stated noncontainment
condition. For an exceptional isomorphism any applicable
row suffices.

The general test is [Four](Four.md), with [StrongCross](../lifting/StrongCross.md)
for the stronger four-existence statement. If
$|\operatorname{Out}(S)|<|S|$, some faithful four $U$
acts on a conjugate of $L$ and $\langle C_L(u):u\in
U^\#\rangle<L$ after conjugating that component back to
$L$. The properness is Four §5. Thus fixed-group generation,
including lifting past the center, suffices for exclusion.
The higher-rank even-field proof uses
[StrongGuide](../lifting/StrongGuide.md) through its simple
elementary statement only in [EvenClosed](EvenClosed.md)
on the actual Sylow groups of [EvenSylow](EvenSylow.md).

## 3. Rank one and the projective lines

Assume $r_2(C)=1$. Use the first row independently of
the two-part of $C$. In the rest write $S=\operatorname{PSL}_2(q)$,
$q\ge4$, with odd $Z(L)$. The field projection is onto a
subgroup of the cyclic field automorphism group.

| Entry | Conclusion | Inputs |
| --- | --- | --- |
| Even $Z(L)$ and dihedral Sylow in $S$, including order four | The five rows of [SQ §1](StandardQuaternion.md) | [QF](QuaternionFour.md) gives quaternion Sylow in $L$ and forces rank one. SQ uses normality of $L$ in $H$ at its central involution and $r_2(C)=1$. |
| $q=2^n$, $n\ge2$ | $q=4$, $Q=\langle\bar t\rangle$, $G=J_1$ or $M_{12}$ | [EF](../balance/EvenFour.md) assumes just $\bar L\simeq S$ normal in $X$ with $r_2(Q)=1$. See [JankoModule](../balance/JankoModule.md) and [Twelve](../balance/Twelve.md). |
| Odd $q$, $\lvert C\rvert_2\ge4$ | $q=r^2$, $L$ simple. At $r\equiv3\bmod4$ obtain $\operatorname{PSL}_4(r)$ and cyclic $C$ of order $r+1$. At $r\equiv1\bmod4$ obtain $\operatorname{PSU}_4(r)$ and cyclic $C$ of order $r-1$. | [LG](LineGlue.md), [review](LineReview.md), [SP6](SixSpace.md) at $r=3$. The actual lift is used from [LinePair §4](LinePair.md). |
| $q\equiv3,5\bmod8$, $\lvert C\rvert_2=2$ | Odd outer image gives $J_1$ at five or a small Ree group at $q=3^f$ with $f\ge3$ odd. Even image gives $M_{12}$ at five. | [Projective theorem](../projective/README.md), [Ree proof](../projective/ree/README.md), [even-image review](../projective/28-review.md), [Twelve](../balance/Twelve.md). Odd center here is trivial by III.8. |
| $q\equiv1,7\bmod8$, $\lvert C\rvert_2=2$, field image odd | Impossible for either determinant image | [22](../projective/22-dihedral.md), [29](../projective/29-diagonal.md), [30](../projective/30-four.md), [31](../projective/31-transfer.md) |
| $\lvert C\rvert_2=2$, even field image, odd $q$, $(q-1)_2=8$ | Only $q=9$, $H=2\times\operatorname{Aut}(A_6)$, $G=HS$ | [32](../projective/32-field.md), [33](../projective/33-fours.md), [PureFour](../balance/PureFour.md), [HS](../balance/HS.md), [HSGlue](../transfer/HSGlue.md). Here $B=1$, excluding a triple cover. |
| Same with $(q-1)_2\ge16$ | One support remains without selection. Conditional exclusion in §4. | [34](../projective/34-descent.md) through [46](../projective/46-review.md) with [47](../projective/47-lines.md) |

SQ gives $\operatorname{PSL}_3(s)$ or $\operatorname{PSU}_3(s)$
at ambient rank two, and $G_2(s)$ or $\,{}^3D_4(s)$ at
ambient rank three. The three-dimensional cases have cyclic
centralizer, the other cases have a second $\operatorname{SL}_2$
as centralizer. SQ gives the field sizes on both factors.
In particular this leaves no open projective-line case
with $|C|_2\ge4$ under the standardness hypothesis of §1.

## 4. The remaining single support on a projective line

Here $q=r^2$, $r$ odd, $m=(q-1)_2/2\ge8$ and
$r\equiv\pm1\bmod8$. The quotient data are exactly
[32 (1)](../projective/32-field.md). The reductions
[34 §§2–3](../projective/34-descent.md) and
[39 §§1–2](../projective/39-support.md) distinguish
one component from a pair interchanged by the involution.
For the pair see the ordered account in
[46](../projective/46-review.md) including
[ThreeTori](../outer/ThreeTori.md). The use of a maximum
is confined to one support.

For that support $J$ is simple with an involutory
automorphism $x$. Put $F=C_J(x)$. There are a normal
subgroup $\Delta=\operatorname{PSL}_2(r)$ of $F/O(F)$
and a four $U\le F$ projecting into $\Delta$.
One has $F_1\lhd F$ of index at most two, $O(F_1)=O(F)$,
with centralizer of $\Delta$ in $F_1/O(F)$ equal to
$\langle x\rangle$ for inner $x$ and trivial for outer
$x$. One can take $F_1=F$ in [34](../projective/34-descent.md).
For each $u\in U^\#$, $x$ is conjugate to $xu$ by
an element of $C_J(U)$ by [InnerShifts](../balance/InnerShifts.md).
The lift and support constraints of [39](../projective/39-support.md)
are retained. A simple group meeting only these fixed-group
conditions need not realize the original configuration.

The selection route assumes a bound on the orders of simple
component quotients in the other $X_i$
[as in Selection §5](../lifting/Selection.md) and a
catalogue of proper simple sections. For the size test the
bound used is $|J|\le r^2(r^4-1)/2$.
[45 §2](../projective/45-orders.md) and [47](../projective/47-lines.md)
leave the following numerical inputs for their sporadic
test, with zero-based indices. In each row prove that the
literal order divides the corresponding integer $N$ of
45 §2 and exceeds the displayed number.

| Index | Strict lower bound |
| --- | ---: |
| 19 | 122070000 |
| 20 | 6920642400 |
| 24 | 6920642400 |
| 25 | 11649042546960 |

This route by itself gives no such bound on $J$ for
arbitrary standard $L$. The independent local tests
[SwappedDihedrals](../balance/SwappedDihedrals.md),
[TerminalDihedrals](../balance/TerminalDihedrals.md) and
[DihedralAscent](../balance/DihedralAscent.md) concern
part of the outer case and have their own local hypotheses.

## 5. Rank one and alternating simple quotients

For $A_5,A_6$ apply §3, including the central covers,
using [III.15](../../RankTwo/15-indices.tex). For $A_7$
the entire case is impossible by [SevenOne](SevenOne.md)
and [its checks](SevenReview.md), without a proper-section
assumption. These are all the short degrees.

For $m\ge8$ and $Z(L)\ne1$, [DoubleCover](../outer/DoubleCover.md)
gives the actual $H=2.A_m$, $8\le m\le11$. The middle
two cases are impossible by [D9](DoubleNine.md) and
[D10](DoubleTen.md). At eight use [D8](DoubleEight.md),
[Seventeen](../transfer/Seventeen.md) and
[McLShort](../balance/McLShort.md), giving McLaughlin of
order $898128000$. At eleven the same smaller result is
an input to [D11](DoubleEleven.md) and [L5](LyFive.md).
[FortyTwo](../transfer/FortyTwo.md), [LyTriangles](LyTriangles.md)
and [the signed presentation](../transfer/LyPresentation.md)
give Lyons of order $51765179004000000$. The literal words
and final comparison are treated in
[Part V](../../Double/21-ly-words.tex). These applications
need no general catalogue on proper sections.

For $L=A_m$, $m\ge8$, [Roots](Roots.md) gives $|C|_2=2$.
The results below use a proper simple section and its
specified fixed-subgroup test. In particular the proof of
the double-cover cases does not justify treating the simple
cases as unconditional.

| Degree | Reduction for the simple $L$ | Further verification needed for the exclusion |
| --- | --- | --- |
| $m\ge12$ | [N9](Nine.md) gives a fixed normal $A_9$. [NineClassical](NineClassical.md) and [AlternatingTest](../outer/AlternatingTest.md) handle the Lie rows. | [Sporadic §§4–5](../balance/Sporadic.md) for the table and outer hypotheses |
| $m=11$ | [E11](Eleven.md) gives a fixed normal $A_8$ with a conjugacy. See [EightClassical](EightClassical.md) for the extra field test. | The corresponding eight-letter [sporadic test](../balance/Sporadic.md) with the actual conjugacy |
| $m=10$ | [T10](TenTransfer.md) uses seven- and eight-letter tests, then transfer from an extraspecial normalizer. | The exact list in T10 §5 includes [Normal](../balance/Normal.md) and the model comparison for [TenLocal](../balance/TenLocal.md) at index nine |
| $m=8,9$ | [F5](Five.md) uses one common five-letter test. The six classical survivors of [FiveClassical](../outer/FiveClassical.md) are excluded by [FiveAmbient](../outer/FiveAmbient.md). | [FiveLetters](../balance/FiveLetters.md) and [MixedFour](../balance/MixedFour.md), including the $M_{12}$ configuration |

For these four rows one may use a catalogue for simple
nonabelian sections of proper subgroups, with the indicated
automorphism and fixed-group verifications. Equivalently
it suffices to exclude just the sections produced in the
respective arguments. Numerical data from an ordinary
character table must be proved applicable to the signed
word witness for that section, or replaced by direct
arguments proving the required tests. Replaying the
arithmetic of a test alone leaves that assumption in force.

## 6. Other standard components

The large odd classical case has a precise rank-one test.
[ClassicalCharts §1](../outer/ClassicalCharts.md) takes a
normal component in $X$, centralizer rank one there and
a one-sided bound on simple component quotient orders
at the specified support-sixteen signs. Under the section
hypotheses of [SmallFields §§5–6](../outer/SmallFields.md)
the dimension range is $n\ge160$ at every odd parameter.
A sufficient section condition is that each nonabelian
simple proper section be alternating, have an indexed Lie
witness or have order at most $2^{740}$. The ambient
projective simple group has the same type and parameter
on a space larger by one or two dimensions, with an
orthogonal sum in the formed cases and the increment two
in symplectic type. [ClassicalMaximum](../outer/ClassicalMaximum.md)
can instead start at a maximum among simple component
quotient orders in the $X_i$, allowing ties and obtaining
the rank condition and normality itself. For the other
parameter ranges see the [outer guide](../outer/README.md).
Standardness alone gives no bound at the other signs.

The residual work for an unrestricted standard-component
theorem includes the following families, always removing
exceptional isomorphisms already covered.

* In odd classical type beyond the projective line,
  rank one below the dimension bounds and the situations
  without the section and size tests.
* In even characteristic beyond the projective line,
  the remaining classical and exceptional types. At
  higher rank [Four](Four.md) imposes the fixed-subgroup
  test. Failure of that generation test alone gives
  no ambient identification.
* Exceptional groups in odd characteristic and sporadic
  groups as components. Their appearance as proper
  sections in a test on the preceding pages is a
  different assertion.

The [outer action bounds](../outer/FullOuter.md),
[fixed-component comparisons](../outer/LocalTransfer.md)
and [canonical lifts](../lifting/Universal.md) provide
general inputs. A failure to centralize the odd kernel
or to secure the normalizer and intersection hypotheses
of §1 remains a separate obligation before applying the
actual-component conclusions here.
