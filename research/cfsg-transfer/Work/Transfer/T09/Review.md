# Audit of the standard subgroup split and the alternating and odd cases

I compared the paper sections [08](../T08/section.tex), [13](../T13/section.tex)
and [14](../T14/section.tex) with the detailed arguments and the applications
in revision `a41915e0ff87cecea74bdae2913db9b498a39c90`.
CC below means CFSG/LocalAnalysis/ComponentClassification and OS means
CFSG/LocalAnalysis/OddStandard. The check concerns transfer at the actual
callers. A stronger general theorem in the source need only be recovered
on those arguments, with every conclusion consumed there.

## 1. Where the hypotheses change

CC StandardRecognitionCatalogRoute 923–972 ends by proving catalogue
membership. At 931–941 the proper-section hypothesis is transported and
the unbalanced case is taken first. Thus in the remaining argument every
involution centralizer has trivial odd core. We retain the current simple
group and all smaller simple answers throughout. For a standard $L$ and
$D=C_G(L)$, every involution $t\in D$ belongs to $D\cap D^h$ for
$h\in H=C_G(t)$. Tight embedding and the equal normalizers give
$L\triangleleft H$. This is a statement about the actual marked subgroup.

* At 942–949 the test is $r_2(D)\ge2$. Section 09 returns an
  isomorphism to $A_m$ for $m\ge9$, $J_2$, Suz, He, Ru or
  $\mathrm{Co}_1$. The use of the stronger alternating result on a simple
  ambient group is checked below.
* At 969–972 the quaternion Sylow group belongs to **$D$**.
  Section 12(ii) gives odd Lie type, $M_{11}$ or $M_{12}$. The final
  order use of the sectional rank argument has the original standard
  subgroup. The quaternion component case in Section 12(i) has a
  different input and a shorter list.
* At 951–956 only the cyclic Sylow case remains. Although the source
  odd-family input has more general quantifiers, this caller retains
  cyclicity and balance and needs only catalogue membership. Since
  $D$ is even and $G$ is simple, $L<G$ and $Q=L/Z(L)$ is a known
  simple section. Besides alternating and odd Lie models, the early
  cases include $\mathrm{PSL}_3(4)$ and He. The six identifications
  in [08 §2](../T08.md) take the labels $\mathrm{PSL}_2(4)$,
  $\mathrm{PSL}_3(2)$, $\mathrm{PSL}_4(2)$, $\mathrm{Sp}_4(2)'$,
  $G_2(2)'$, $\mathrm{PSU}_4(2)$ to $A_5$, $\mathrm{PSL}_2(7)$,
  $A_8$, $A_6$, $\mathrm{PSU}_3(3)$, $\mathrm{PSp}_4(3)$ respectively.
* At 957–967 the residual input excludes all eight labels. Absent a
  direct catalogue answer, Blueprint/EvenStandardExact 22–38 retains
  $Z(L)$ a 2-group in all four cases. The sporadic case excludes He.
  The $G_2(4),F_4(2),{}^2E_6(2)$ case has center of order two.
  The $\mathrm{PSp}_6(2),\mathrm{PSU}_6(2),\mathrm{P}\Omega_8^+(2)$
  case has no further center test. The minus case identifies $L$ itself
  with $\mathrm{P}\Omega_8^-(2)$ and has trivial center.

The extra implication in the sporadic case at 959–961 concerns $Q$
equal to $M_{12}$ or $J_2$. I checked the argument of Section 08 against
CC M12J2CoverDisplacement 46–194 and M12J2CoverData 13–31. In a larger
central 2-kernel an index-two subgroup containing the lift commutator
exists since the commutator has order at most two. This would kill
the specified displacement in a perfect double quotient. With
$Z(L)=\langle t\rangle$ of order two, $D\lhd H$ and its normal odd
complement is characteristic, hence trivial. The fixed tests now have
bounded domains, either $H/D$ inside $\operatorname{Aut}(Q)$ or an
extension of $L$ of index at most two.

When $|D|\ge4$ and $D^g\le H$, the square $u=t^g$ centralizes $D$
because $[H:LD]\le2$. If $u\ne t$, the preimage of
$C_{H/D}(uD)$ permutes the two involutions $u,ut$ of $uD$. Its
conjugates of the order-four subgroup of $D^g$ are normal in
$C_H(u)$ and number at most two. Distinct conjugates have different
involutions and commute. Their images give precisely the forbidden
normal cyclic four or $C_2\times C_4$. For $|D|=2$ the fixed Sylow
rigidity test controls fusion of $t$ into $L$. Thus in both cases a
second conjugate $p=t^g\in H$ supplied by isolation lies outside $LD$.
The last fixed extension is $L\langle p\rangle$, of order $4|Q|$.
The perfect even subgroup of $C_L(p)$ conjugates back into $L$ since
$H/L$ is soluble. Multiplying $p$ by an involution of that subgroup
produces the excluded fusion into $L$. This argument only constrains
the central cover in the cyclic branch.

## 2. The three uses of alternating recognition

**Simple group and centralizer of rank at least two.** In CC
RankTwoStandardDefs 51–57 the $M_{12}$ disjunct explicitly requires
$X=\langle A^G\rangle\ne G$. This is impossible for a nontrivial
subgroup of a simple $G$. CC RankTwoStandardAssembly 64–80,
OS ResidualAlt 32–47 and Solomon75StdW 49–76 have the simple ambient
group. CGT/PushingUpLit/CGT6K1/Rank2 61–84 even eliminates that
disjunct using $X=G$ at 82. The stronger simple conclusion of
[13 §§2–3](../T13.md) suffices. It gives centerless $A$, centralizer
$A_4$ and $G\simeq A_{n+4}$ or $n=5,\ G\simeq J_2$.

**Arbitrary ambient group.** For $Y$ with $O(Y)=1$, a nonnormal
standard $A$ and centralizer of rank at least two, CC AS76bLemma34
382–404 gives $X=\langle A^Y\rangle=F^*(Y)$ simple without using the
extra HypII field. Two further conclusions require additional work.

1. For the odd-center five-letter input let $R$ be Sylow at two in
   $C_Y(A)$ with no conjugate in $A$. Pass to $XR$. Its odd core
   lies in $X$, standardness restricts, and $X$ remains the normal
   closure. Use [A5 §§1–6](../T13/A5.md), with CC RankTwoAltFiveCases
   20–29, 225–248. In the noncentralizing branch the square of a
   normalizer element induces a 3-cycle on the four $R$ and belongs
   to $X$. Its commutators generate $R$, so $XR=X$. The conclusion
   is $X\simeq J_2$. The centralizing branch gives $X\simeq M_{12}$
   with an involution of $N_{XR}(A)\cap N_{XR}(R)$ outer on $A$.
   The centralizer of order 192 used for that recognition is in
   $X$. The involution survives inclusion into $Y$.

   In particular the intermediate Sylow assertion about the kernel
   of the actions on $V_0$ and $V/V_0$ takes place **in $XR$**.
   CC RankTwoAltFiveEpsDefs 11–17 uses the marked Sylow subgroup
   of order 64 containing $V$ with centralizer there equal to $V$.
   All Sylow subgroups of this kernel are conjugate in the kernel.
   The order-128 table and the character in the other branch likewise
   belong to the intermediate ambient group. This is sufficient for
   CC AS81Open 154–163 and 204–212. The output transported to the
   original group only needs the identification and any outer witness.
2. CGT/PushingUpLit/CGT6/EmbAltK3 270–317 needs the actual embedding
   for $A=A_m$ with odd $m\ge7$. The four in the original centralizer
   need not have been in $X$. In [Embedding §§2–3](../T13/Embedding.md)
   the faithful four acting on $A$ cannot have a two-letter orbit.
   I reran [pairs.py](../T13/pairs.py) on the two displayed actions.
   The subgroup generated by the derived centralizers and its
   commutator group with the four both have order 60 on five letters
   and 360 on six. With just the first generator the commutator group
   is trivial in both tests. The full four therefore puts a perfect
   even subgroup in the group with normal odd complement, impossible.
   One regular orbit leaves at least two singletons for correcting
   parity. Two regular orbits permit the indicated action on four
   pairs. In both cases the commutators give a four in $A\cap C_Y(A)^g$.
   Conjugating back gives the four in $C_X(A)$ required to restrict
   standardness to $X$. The simple argument is independent of proper
   section hypotheses here. Its identification $X\simeq A_{m+4}$
   retains $A$ as the alternating group on $m$ letters by the orbit
   and centralizer argument in Section 13.

**Rank one.** For $H=C_G(t)$, $t\in C=C_G(L)$, set $B=O(H)$ and
$M=LB/B$. We have $B\cap L=O(Z(L))$ and $[B,L]=1$ by perfectness.
The same displacement calculation gives $C_{H/B}(M)=C_C(t)/B$.
A Sylow 2-subgroup of $C$ through $t$ centralizes $t$ and embeds
modulo $B$, so the projected rank is one even for quaternion Sylow
subgroups. At degrees five to seven an even center uses Section 12(i)
on the actual component with central involution. The $M_{11}$ option
fails by the order 48 centralizer. For odd center the line calculations
at five and six have $M$ simple and the ambient rank at least three
by lifting a four and adjoining $t$. Here $M_{12}$ is genuinely
possible at five along with $J_1$. At six the outputs are
$\mathrm{PSL}_4(3)$ and HS. The seven-letter case is excluded.

For $n\ge8$ the [projected double-cover proof](../../T13/DoubleQuotient.md)
removes the odd core before the full centralizer recognition. In the
centerless case the residual $H/B=C_2\times S_n$ occurs only for
$n=10,11$. The bound $|H|=2n!$ requires $B=1$. Inside unbalanced
recognition the available hypothesis is only trivial odd core at double
transpositions in the odd-degree standard $A_n$. The separate
[FourPoint](../T13/FourPoint.md) argument proves $B=1$ at eleven
before using that bound. It avoids an appeal back to the unbalanced
recognition theorem. Outside this internal application, unbalanced
recognition is available directly.

## 3. Odd Lie input and the new component

For CC CatLeafInputs 17–24 the input is an ordinary component $D$
of the fixed group of an automorphism of order two of an odd Lie
model. The output on $D/Z(D)$ preserves the prime. The exception
specifies $p=3$, $G_2(3)$, an outer automorphism and $D$ itself
isomorphic to $\mathrm{PSL}_2(8)$. Sections 08 and 14 agree with
[ModelInputs §§2, 5](../T08/ModelInputs.md) and [14 §7](../T14.md).
For a central invariant kernel the displacement homomorphism gives
an abelian cokernel on fixed points. Lifting a perfect group through
the center and taking the derived subgroup therefore suffices.
For a 2-component in a normal central product with soluble quotient,
subnormality and projection onto a simple factor give that entire
quasisimple factor by repeated commutation. This justifies using
the ordinary fixed-component theorem there.

In CC GS82PumpInputs 24–35 and 81–89 the common involution in
$T\cap Z^*(M)$ matters. The general odd case also excludes even
type, $A_6$ and $\mathrm{PSU}_3(3)$. The separate
$\mathrm{PSp}_4(3)$ case only concludes characteristic three.
At 91–102 the input instead requires a non-elementary center of
$T/O(T)$ and an $\mathrm{PSL}_3(4)$ quotient. The possible O'Nan
alternative forces that center cyclic of order four, hence cannot
occur for order sixteen. No common involution is required there.

CC HarrisLitTheorem1 40–48 and HarrisLit82T1Defs 12–16 justify
the contrapositive in Section 14. If $t\in D$ then $t$ survives
centrally modulo $O(D)$. Under catalogue failure the universal
implication about even-degree linear and unitary labels can fail
only when such a label exists at the specified prime **and** the
two 2-parts differ. A soluble $\mathrm{SL}_2(3)$ cannot be the
quotient of a perfect component. In the auxiliary four-group argument
the application on $G$ retains its original odd-core obstruction
or balanced standard subgroup. The other application is on a section
of a proper involution centralizer. For CC HarrisLitSetup 78–136 the
line model is on $D/O(D)$ and cyclicity is initially required on
$C_G(t)\cap A(D)$ only. The bound on the full action kernel $A(D)$
comes after the maximum. For an actual standard $L$, perfectness
gives $A(L)=C_G(L)$ directly.

The higher-rank comparison at OS HigherRank/Pumpup 12–41 and
ClassicalFalse 37–56 changes the component. We have an involution
$u$ in a 2-component $K$ of $C_G(u)$ and the triples of Section 14.
Write $\bar K=K/O(K)$. Two different continuations are needed.

* For $r=5,9$ the respective degrees are $2a+1,2a$ with $a\ge4$.
  The center of $\bar K$ has order two, $\bar K$ is perfect and
  its central quotient has the specified alternating identification.
  These are exactly CC GSThmBInputs 43–50 and OS HigherRank/BlowUpBC
  14–46. There is no given standardness of $K$, rank-one centralizer
  or trivial odd kernel. Section 07's Solomon lemma accepts this
  input. [Solomon S1–S6](../T07/Solomon.md) keeps both kinds of
  witness in the smaller-order induction and selects a maximum
  before obtaining the full centralizer. The spin calculation in
  [13, Solomon §§1–3](../T13/Solomon.md) is over the given map
  to $A_n$. At degree eleven the sectional rank call at equality
  retains the actual odd-core obstruction. Either native output,
  McL or Ly, contradicts catalogue failure. Invoking only the
  projected rank-one standard argument here would leave a gap.
* For $r=7$ the center of $\bar K$ has order sixteen. OS HigherRank/BlowUpA
  29–68 transports the quotient along a chain and obtains an actual
  standard subgroup at the terminal pair. The original cyclicity
  hypothesis belongs to $C_G(L)$. Section 14 correctly splits anew
  on the terminal centralizer. A four gives Suz or He by Section 09.
  A quaternion Sylow subgroup permits the classical argument of
  OS ResidualOddLie 79–94, and a cyclic Sylow subgroup permits
  the fixed quotient bound of Section 15. Each branch only needs to
  contradict catalogue failure. The full three-way identification
  of BlowUpA 65–68 need not be asserted on these separate arguments.

## Verdict

The sole scope issue was the intermediate normalizer in Section 13.
I checked the revised paragraph on the marked elementary group of
order sixteen and [A5 §4](../T13/A5.md). Both now use $H=XR$,
$N_H(V)$ and the order-128 embedding into $H$, with the correct
conclusions passed back to $Y$. No unresolved mismatch remains
in the specialized inputs and outputs reviewed above.
