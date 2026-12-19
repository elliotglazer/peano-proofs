# Bounded recognition in T08–T16

**Conclusion.** The fixed applications in these sections meet the
hypotheses of [the closed computation argument and involution bound](../transfer.tex)
in §2, with the smaller groups and changes of marks of §3. The ordinary
inputs are the indicated local recognition and model theorems and the
fixed comparisons in [T29](../T29.md) and [T30, R5–R7](../T30.md).
No instance requires exhaustiveness on the group to be recognized.
This checks the reductions and the cited hypotheses. It does not
enumerate the lists of bounded groups.

Source references are to [CFSG at a41915e0](https://github.com/AxiomMath/CFSG/tree/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG).
Below CC, OS and ES abbreviate the directories under `LocalAnalysis`
named `ComponentClassification`, `OddStandard` and `EvenSporadicStandard`.
File names omit `.lean`.

## 1. What may be fixed

Let $S\triangleleft H$ be nonabelian simple and $C_H(S)=1$. A nontrivial
normal subgroup contains $S$, so the action on any nonidentity class
is faithful. For $c=|C_H(t)|$, $t$ an involution, let $d=|H|/c$.
When $d>c^2$, counting ordered distinct pairs in $t^H$ gives a
nonidentity product with class size at most
$c^2+c(c-1)/(d-1)<c^2+1$. Otherwise use $t^H$ directly.
Thus $|H|\le(c^2)!$. The looser $(2c^2)!$ in some supplements is sufficient.
To deduce a fixed list by this argument one needs a standard bound
on the **whole** centralizer.

On a fixed list use canonical tables and masks for *all* the required
marks. Each premise has a primitive recursive test there. A positive conclusion
can have unbounded witnesses, since one actual finite witness suffices
at each true position. For an exclusion test the stated premises and
use the ordinary proof that no marked position passes them. A variable
proof of minimality, or an existentially supplied mask of answers, would
not itself be a test on this list.

For proper sections use $V\triangleleft U<G$ and retain the maps on
$U/V$. For a section of order $m$ the Blueprint bounds are
$n\le1+\max(4,2m)$ and $p,f,q\le\max(9,m)$ for the Lie labels.
Use the specified omissions and rank changes in T30. For sporadic
indices fix all 26 certified tables with their native identifications,
including the commutator model at index 25. A supplied signed certificate
gives the graph to the corresponding table by evaluation in both
directions. Conversely pull the tuple, representatives and signed
transition proofs back by a graph. This justifies both the proper-section
test and the negative catalogue test when required. It puts
no length bound on an incoming word proof. CC/StandardRecognitionCatalogRoute
931–972 uses the forward comparison on sections and the reverse one
on the output.

## 2. Standard components

For a perfect central extension of a group of order $s$ put
$b(s)=s^{1+s^2}$. The lifts of a normalized section generate by
perfection. Their $s^2$ multiplication defects generate the central
kernel since the section becomes a homomorphism modulo them. Transfer
kills the perfect group and raises each kernel element to the $s$th
power. Thus $b(s)$ bounds the whole extension. In [T08](../T08/section.tex)
the displacement tests use double covers. CC/M12J2CoverData 13–31
uses groups of order at most $4s$, and the other tests run between the
inner and full automorphism groups. These tests do not bound the
original ambient group. In [T16](../T16/section.tex) the fixed multiplier
tests are on the actual Hopf kernels. For example
LieType/Steinberg/CentralExt/TwistedE6TwoMultiplierRow 140–205 gives the
product $C_3\times C_2^2$. Sporadic/Recognition/M22Multiplier 107–116
gives cyclicity and divisibility by twelve, with equality from T16 M3.

For $L$ standard in the simple $G$, put $Q=L/Z(L)$ and
$a=|\operatorname{Aut}Q|\le|Q|!$. Here $t$ is the involution of the chosen
Sylow 2-subgroup of $C_G(L)$ and $c=|C_G(t)|$. The cyclic estimate
of [T15](../T15/section.tex) gives $c\le2a^3$.
The normal odd complement in $C_{C_G(t)}(L)$ is characteristic and
vanishes by $O(C_G(t))=1$. In the quaternion estimate of
[T10](../T10/section.tex) the corresponding bound is
$a\max(48,4a^2)$. Restricted even type gives trivial odd cores
(GH74/GLS/Types 31–43) and the finite shape list applies to the
**original** $L$ (GH74/E2/Components 17–28, Shapes 18–46).
A component of $D=C_{C_G(t)}(L)$ contains $t$ by Sylow conjugacy.
Thus GH74/E2/K0Rest 43–48 excludes it by the three-generator lower
bound. If $O_2(D)=Q_8$, its self-centralization gives
$|D|\le2|\operatorname{Aut}Q_8|=48$.

Both large-order arguments use [isolation](../../../RankTwo/01-isolation.tex)
795–803 also on $\langle\operatorname{Inn}Q,\alpha\rangle$, whose
odd core centralizes the simple inner group and is trivial. For the
normal cyclic group $A$ used in either argument, a distinct commuting
conjugate $u=t^g$ has $|C_A(u)|\le a$. Indeed in these cases $D$ is
a Sylow 2-subgroup of $C_G(L)$ and $D\cap D^g=1$ by uniqueness of their
involutions. Thus $C_A(u)$ embeds in $C_G(u)/D^g$. If $|A|>2a^2$, then
$[A,u]^2$ contains $Z(L)$, of order at most $a$ by transfer and
cyclicity. This justifies the square correction in both proofs.
The fixed GH74 implication tests only simplicity, noncommutativity
and the two ranks (Milestones/CL_LIT_GH74_sectional_two_rank_four
1311–1341). Neither restricted even type nor a previous classification
at this order enters that test. [T11](section.tex) and
[T12](../T12/section.tex) use the resulting list at the marked group
and its copies, and the smaller answers below it. The $\mathrm{PSp}_4(3)$
square-root test and the $G_2(3)$ Sylow test take place in fixed models.
The three-block
calculation at field size three bounds a simultaneous image, with
kernel nine, without bounding the varying target.

## 3. The changing ambient groups in [T09](../T09/section.tex)

* For a sporadic $Q$ of order $s$, CC/AS76bDefs 19–30 tests faithful
  $T$ on $A$ and tight embedding inside $AT$, of order at most
  $b(s)s!$. This restriction needs faithfulness. At $M_{12}$ the two
  branches give elementary Sylow groups even in the dihedral case
  (CC/Asc76S5Dihedral 240–248, RankTwoSporadicM12End 29–36).
  An involution inducing an inner action in the overlap suffices. Its
  component in $K/Z(A)$ for $K=C_G(A)$ lies in the image of some
  Sylow 2-subgroup of $K$.
  The two actions give $c\le(s!)^2$ after balance kills the odd kernel
  of the second action. The exclusion is on the original simple $G$,
  so one could even retain the bounded proper-section test in
  CC/RankTwoSporadicFinal 461–497. For the weaker tests of T09 §9,
  the Suzuki and Monster arguments use only standardness, rank and
  nonnormality from the original hypothesis
  (RankTwoSporadicSuzCensusW 34–46, RankTwoSporadicMovedPerfect 451–464).
* For $\mathrm{Sz}(8)$, CC/GMS78Setup 81–106 gives the simple normal
  closure $X=F^*(H)$ with trivial centralizer. The strict induction in
  GMS78Sec5RuB1Ind 116–133 precedes the full equality $C_H(e)=T_0A$
  in GMS78Sec5RuLeaf 53–69. Thus $c\le4b(|\mathrm{Sz}(8)|)$. Apply
  GMS78Sec5Setup 14–17 at $m=1$, before the proper-section wrapper.
  It gives the Rudvalis graph on $X$. The separate call at $U_3(4)$
  without proper-section data uses StandardComponent/AschbacherSeitz/BenderNF
  217–268.
* For $L_3(4)$, CC/AS81Sec2SuzNWC 175–209 gives trivial centralizer
  odd core and the normal extraspecial $P$ of order $128$.
  The characteristic odd complement of $\langle z\rangle$ in $C_H(P)$
  is therefore trivial, giving $c\le2\cdot128!$. In the other parity
  AS81Sec4HeCase 63–71 removes the odd core from the two kernels in
  AS81Sec4Defs 103–109, giving $c\le128\cdot336$. Use AS81Open 199–246
  and RankTwoL3FourReduce 174–193 for the Suzuki or Held maps, retaining
  the central quotient and divisor three at earlier orders with odd core.
* At $G_2(4)$ apply the bound in $X$ using $2^9|\Omega_8^+(2)|$,
  after CC/AS81Sec3End 444–520. Keep the distinct conjugate in the
  extraspecial subgroup and all of RankTwoExceptionalCo1HoltFreeTwoB
  57–65. Its unrestricted field quantifier reduces to four elements by
  AS81Sec3Model 228–232 and AS81Sec3Co1TwoB 68–79. The conclusion of
  RankTwoExceptionalCo1HoltFreeGen 180–187 is an isomorphism to
  $\mathrm{Co}_1$. The earlier control argument on a varying normalizer
  remains separate.

## 4. Fixed exclusions and positive outputs

* [T13](../T13/section.tex) uses $c=2n!$ at ten and eleven only after
  $B=O(C_G(t))=1$. In the four-point variant $B$ centralizes
  $F^*(C_G(e))$ and lies in its center, a 2-group. This uses the
  two disjoint double transpositions in [FourPoint §§2–5](../T13/FourPoint.md).
  OS/AltStdCycTwoDefs 23–30, 52–55 and AltStdCycTwoTwoExElevenMain
  112–163 retain the original alternating isomorphism and four-point
  balance. The balanced exclusions at ten and eleven are respectively
  Yardstones/M0362f3a873a3/AltCyclic 39–61 and OS/AltStdSecTwoEleven
  75–81. Similarly OS/Solomon75NineTen 16–28 first removes the odd
  core. OS/Solomon75LyLeaf 12–15 alone gives no such bound. In
  GF2Type/Aschbacher1977/SectionalRankFour 20–30 the actual generalized
  Fitting subgroup has order $32$, giving $c\le32\cdot32!$.
* [T14](../T14/section.tex) uses the cyclic bound at $A_5,A_6,L_3(4)$,
  Held and the eight models of Yardstones/M0362f3a873a3/Definitions
  13–17. Blueprint/OddStandardExact 11–13 includes them all.
  Milestones/CT_odd_standard_recognition_frontier 2672–2700 requires
  proper sections and supplies model maps. At the direct consumer
  any such map suffices. The line and Ree parameters remain variable.
* In T15 the Suzuki double, $U_3(4)$, $U_5(2)$, $G_2(4)$,
  $\,{}^3D_4(2)$ and Tits specializations are on the original marked
  group. In particular LocalAnalysis/SeitzReduction/RankOneU3StarCat
  66–75 at $f=2$ retains $t,w$ and the nonconjugacy test. The
  seven quotients of alternatives (B)–(D) give the nine implications in
  LocalAnalysis/EvenSmallLie/Children 13–61. The minus model is on
  $L$. Milestones/CT_even_small_Lie_standard_frontier 598–614 supplies
  the extra input for the centerless symplectic case. The surviving
  outputs are $B,\mathrm{Co}_3,\mathrm{Fi}_{22}$.
* T16 applies the bound to the **outer** marked implication of
  ES/Reduction 107–171. ES/Induction/Balance/UHered 87–129 separates a
  copy of $G$ (balance) from the proper sections. Its nested Held and
  $L_3(4)$ assertions do not assume cyclicity. At $Q=G_2(3)$ the
  cyclic bound applies to $G$ itself. Keep all of
  OS/HigherRank/Leaves 27–43, including the negative catalogue test,
  negation of OS/ResidualOddLie 49–52 and the multiplier alternative.
  OS/HigherRank/G2Three/Case3False 47–73 takes $E/Z(E)$ inside a proper
  involution centralizer. This supplies the indexed witness there
  without an answer on $G$.
