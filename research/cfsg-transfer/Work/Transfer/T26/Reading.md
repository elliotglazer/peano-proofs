# The weak core and the two TI tests

The [section](section.tex) supplies the implication at the first branch of
[large even rank](../T25/section.tex) and the [final assembly](../transfer.tex).
The common end also supplies the last implication in [rank three](../T21/section.tex).
All three uses retain the answers on **all** strictly smaller nonabelian simple tables.
Source references below are relative to `CFSG/` at
`a41915e0ff87cecea74bdae2913db9b498a39c90`. Write $R$ for
`LocalAnalysis/RankFourTheoremC`, $D$ for `LocalAnalysis/UniquenessCase`
and $J$ for its `PartTwo` directory.

## The exceptional alternative and the order of the arguments

`Assembly/LargeEven` 2692–2719 needs only the indexed answer on the
original $G$ in the universal branch. Thus after the reverse comparisons
one may assume the negative model answer on $G$ throughout that branch.
This eliminates exactly `Yardstones/Mf4cdcdf2e013/Assembly` 107–108.
Neither the binary nor the standard branch needs a failing prime from
this argument. See [T30 §2](../T30.md).

In `Open/GeneratedCore` 11–17 and `Open/GLBDefs` 16–49 the weak join
runs over arbitrary $X\le P$ of rank at least two with
$r_p(XC_P(X))\ge3$. It contains $P$ by $X=P$, but a rank-two $X$
with product rank two contributes no generator. The upgrade has to
work in **each** maximal local $M$ containing this join.
In the universal branch a local witness exists for every Sylow group
at every $p\in\beta_4$ and can be extended to maximality.

* D1 has its own increasing prime induction
  (`LocalAnalysis/AGLEmbedding/Induction` 21–51). At $e\ge4$ the prime
  set in the shared local-core definitions equals $\beta_4$ by
  `LocalAnalysis/AGLEmbedding/D1GlobalU` 14–45. Suppose $P$ normalizes
  $X$ for an extremal escaping normalizer $N_G(X)$. If $X$ is abelian,
  it is an isolated plane excluding even a normalizing elementary
  abelian group of rank three. If $X$ is nonabelian, the extraspecial
  calculation bounds every elementary abelian subgroup of $P$ by $p^3$.
  Both contradict rank four
  ($R$/`FullCoreSignalizer` 363–371, 394–419). Now the constrained or
  layer reduction, invariant Sylow and relative pair results give a
  maximal $X$-invariant 2-subgroup $S$ with $N_G(S),C_G(X)\le M$ and
  transitivity under $C_G(X)$ ($R$/`FullCoreRank4` 37–66, 83 ff.).
  For $g\in N_G(X)$ choose $c\in C_G(X)$ carrying $gSg^{-1}$ back to
  $S$. Then $cg\in N_G(S)$, so $g\in M$. This is
  `LocalAnalysis/RankThreeCoreUniqueness/SignalizerCore` 195–219.
  The conclusion is full $\Gamma_2(P)\le M$, with no use of D2.
* At three the normal elementary result supplies $E\triangleleft P$
  of order $3^4$. An order-three $x\in P$ centralizes $E$ if in $E$.
  Otherwise $(x-1)^3=0$ on $E$ gives at least two fixed dimensions,
  to which $\langle x\rangle$ adds one. Thus point exclusion gives
  $C_G(x)\le M$. Both results precede D2 ($R$/`PPointRankFour`
  15–22, 95–171 and `PPointPrimeFive` 18–47). A Sylow subgroup of
  this centralizer extending $C_P(x)$ is $M$-conjugate into $P$, so
  its normalizer lies in $M$. Frattini gives the line normalizer.
  Use the characteristic line for nontrivial cyclic 3-groups and
  rank at least two for noncyclic ones. This gives strong embedding.
  D1 identifies all maximal locals through $P$ by their common
  rank at least four. Hence even
  the first disjunct of the second delta condition holds
  ($R$/`PPointDelta` 41–150). In the strong case take a plane in
  $H\cap M$ for D2, since all its nontrivial subgroups have normalizer
  in $M$ ($R$/`Refined` 54–77).
* At $p\ge5$ the point results supply both confinement and the full
  exception independently of the descending induction. In
  `Yardstones/Md8ed6d263d89/Reduction` 140–174 the line is generated
  by $mxm^{-1}$, $m\in M$. The inverse conjugator at 167 converts the
  weak closure convention. For this same line $A$ keep $C=C_G(A)$,
  solubility of $M$, abelian $P$, the escaping layer
  $L\simeq L_2(p^a)$ with $a\ge2$, cyclic $p$-subgroups in
  $C_C(L)$, the Frobenius kernel $O_2(M)$ and complement $O_{p'}(C)A$
  in $O_{p'}(M)A$, and *all other* line normalizers
  (`Open/GLBDefs` 68–89). The no-point argument at 102–135 uses those
  point answers at any prime and the joint conclusions only at
  strictly larger primes. The descending table starts at $|G|$.
  Even the negative exceptional test is bounded since $p^a\le |G|$
  by the projective unipotent subgroup.

Extending the rank-$e_p$ witness at any maximal local to a Sylow and
using D1 gives the same maximal local by intersection. Only after this
universal conclusion does the plane argument of
`LocalAnalysis/AGL81TheoremCD/RankFour/CStarGenFour` 23–57 recover
membership in $\sigma(M)$ for $p\in\beta_4$ from rank two. The exceptional priority
chooses a **prime**, leaving the local free among those with this prime in
$\sigma(M)$ as in
`Yardstones/Mf4cdcdf2e013/Definitions` 22–57.

## TI of the initial mark and the correction to 9.3

Suppose $B$ is TI and maximal among elementary abelian normal
2-subgroups of $M$. For $Q=O_2(M)$,
$1\ne\Omega_1 Z(Q)\le B$ by maximality and $N_G(B)=M$. At order
two this gives $M=C_G(B)$. For abelian characteristic $A\le Q$,
$\Omega_1 A$ centralizes $B$, so $\Omega_1 A\le B$ and $A$ is
cyclic. This uses the centralizer conclusion of [T27](../T27/section.tex)
even when $M$ misses $e_3$. For $|B|\ge4$ the cases in
`RankThree/GF2n/Assembly` 157–172 use weak closure in $M$, weak
closure in $Q$ alone, or failure in $Q$. The first gives the
normalizing-conjugate condition since $N_G(B)=M$. The second retains
the unitary and Parrott inputs. In the third, $Q'=B$ implies $Q\ne B$.
The upgrade to maximal abelian normal precedes both recognitions
with the same opposite $B^g$ (`Smith81/Derivation` 45–68).

The delicate field case in [Case 2](Departures.md) survives $q=4$.
For a torus multiplier $a\ne1$ the eigenvalue $\mu=\sqrt a$ can equal
$a^{-1}$. Eigenvalue pairing alone therefore cannot dispose of the
marked singular vector $e$ of eigenvalue $a^{-1}$. Since $\mu\ne a$,
$\mu$-vectors pair trivially with fixed vectors. Those in $e^\perp$
lift to elements centralizing $B^g$ by the kernel of the local
parameter. The abelian centralizer argument then gives zero pairing
on the $\mu$-space inside $e^\perp$ (`Tim79Hyper` 63–129, 244–285). Split off $e$
with a partner $y$ in the paired eigenspace with polar product one.
Replace $y$ by $y+Q_f(y)e$ to make it singular. The perpendicular
complement is unchanged and invariant. On it the $\mu$-space is
orthogonal to itself and to every other eigenspace, hence zero by
nondegeneracy. The remaining pairs give complementary singular spaces
(`Tim79Quad` 332–496). This uses finite field operations in the
given coordinates, including when the paired eigenvalues coincide on
the removed plane.

For [§15](../T26.md) and [Case 40](../T05/Departures.md) put
$W=$ `LocalAnalysis/WeakClosure81`. In the 9.3 configuration let
$\Delta$ be the conjugates of $V$ in $S$, and put $R=N_T(A)$.
Every conjugate inside $R$ lies in $C_T(A)\le S$ by
$W$/`NineThreeFour` 68–86. If $\Delta=\{V,A\}$, each
$t\in N_T(R)$ takes $A$ into $\Delta$. Since $t$ fixes $V$ it
fixes $A$, so $N_T(R)=R$ and $R=T$ by normalizer growth.
Writing $A=V^g$, both $T$ and $T^g$ are Sylow in $N_G(A)$ by the ambient Sylow hypothesis. Choose $k\in N_G(A)$
with $T^{gk}=T$. Then $gk\in N_G(T)\le N_G(V)$, forcing $A=V$
($W$/`NineThreeNGeOneSyl` 30–140). Both premises follow from
$D$/`UC22Defs` 30–33 and $J$/`Basic` 18–22 at the nontrivial marks
of $J$/`TwelveSevenBAS` 19–23, `Section17/ComposeRows` 169–176
and `SlotsSectionNineteenLoc` 1239–1241. The trivial mark in the
middle call fails the rank premise.

The marked [odd transposition inputs](../T27/Odd.md) here stay below
top order. In $W$/`NineThreeT79Bar` 155–160 the ambient is already a
section by `NineThreeT79Defs` 33–34, and a subgroup of order above
two maps to one of order two in the class quotient. For the auxiliary
groups in `W16LSixCAssem` 218–238, $K\le A\rtimes\rho(H)$ gives
$K\cap A\le O_2(K)$, so $K/O_2(K)$ is a section of $\rho(H)$.
The module $A$ comes from an $H$-normalized elementary 2-subgroup
of $G$ by `W19ModE` 38–49. If $H=G$ simplicity makes the module
and image trivial.

## The common end used at rank three

[T21](../T21/section.tex) takes the numerical bounds of
[§4](../T26.md) in its pushing-up lemma. The returning use of
[T21's block argument](../T21/PushingUp.md) assumes no rank equality.
The bounds are independent. They use the odd part $3^2\cdot5\cdot7$
of $|\mathrm{GL}_4(2)|$, paired weights in dimension four, and in
projective degree three either diagonal ratios or an irreducible
pair with scalar commutator of order three. The latter pair gives an
injection by commutators into $\mu_3^2$. Retain the classical
involution and inspection inputs with all smaller answers.

The shared calls in [T21's inputs](../T21/Inputs.md) §§3,5 are on
labelled sections. The four twisted rows of
`LocalAnalysis/RankThreeTheoremC/SmallRankE3/SlotsFrontierE3Leaves`
56–74 use precisely $R$/`PEmpty/L6LeavesKD291OuterLieDefs` 21–25
with $p\ge5$ off characteristic and prime to the order divisor.
Use [finite Lang descent](../T03/Twists.md) for the actual actor.
At $R$/`PPointTypes` 90–110 the component outside the weak core
need not be normal. The nongeneration list additionally assumes
normality, nontrivial Sylow centralizer and escape from the full core.
The shared XII call in [T21's module argument](../T21/Modules.md)
takes `LocalAnalysis/AGL81TheoremCD/Section14/HypC` 105–116 with the plane,
its first core and the marked $H$. `Preamble` 21–23 excludes the fourth
family for every admitted $p,Q$, including $p=q=3$.

Assume rank-three uniqueness and retain the chosen $p,P,M,T$ with
prime priority, the negative model answer and the non-TI mark
(`LocalAnalysis/RankThreeUC/Assembly` 40–75, `Asc1930` 73–82).
Use $J$/`DataThree` 14–27, 74–90 with the third prime class intact
and the rank-three Theorem C on every odd prime. Failure of 19.30 gives 12.4 since list A implies list B
(`LocalAnalysis/RankThreeUC/Asc1930` 21–65). Keep this failing
$H$ when choosing the 12.3 pair. At rank three the split is
$|V_0|\le2$ versus larger, retaining the conditional codimension
bound through order four and the no-involution clause
(`Yardstones/Me2c15c2c995a/Definitions` 87–106). Only at
$e>3$ can one instead use 17.64(3) at the index of 17.64(2) to
contradict rank four ($J$/`Section17/RankFourVacuous` 21–39).

Hence 19.30 holds for **every** $H\in h(T,M)$. Put $Z=\Omega_1 Z(T)$
and $U=\langle Z^M\rangle$. If $U$ fails TI, 22.2 gives
$C=C_G(Z)\nleq M$. For $N=N_G(Z)$ one has
$O_2(N)\le T\le C\triangleleft N$, so
$C_C(O_2(C))\le C_N(O_2(N))\le O_2(N)\le O_2(C)$.
This justifies the second application at $C$ itself in
$D$/`UC22Main1` 171–190. Thus $U$ is TI, irrespective of the
initial non-TI mark.

Now [T21's final inputs](../T21/Final.md) may use **both** 19.30
and TI. The inputs include 8.2 and 8.69N. In the latter the proper
normalizer of the marked line $A$ lies in a maximal proper subgroup
containing $C_L(A)$, hence in $M$ by uniqueness among *all* maximal
proper subgroups ($D$/`UCFront08Use` 19–50). In 21.14 test type on $L/\mathrm{Rad}(L)$ and faithfulness on
$L/O_2(L)$ ($D$/`UC22S2114E3Defs` 15–31, `UC22S21d` 17–18).
$J$/`S23HeadsThree` 48–55, 57–93 supplies 21.21B directly,
avoiding $e>3$ at $D$/`UC22S23Four` 877–881. For $J$/`Section23/ChoiceZ`
150–179 prime support recovers the positive exponent even at six
by orders two and three. Exponent zero cannot match a finite group,
by a prime divisor of $|B_0|+1$. With $B=B_0$ and $d=r_2(Z)\ge2$,
centralization would force $\pi(2^{2d}-1)=\pi(2^d+1)$, impossible.
Then 23.10 forces a nontrivial Sylow at a marked prime in exactly
the Fitting group of $M/O_2(M)$, whose order avoids all marked primes
by 23.43 ($J$/`Section23/Assembly`
675–693, 741–785 and `Contradiction` 24–103).

These applications use the cited local structure and recognition
results and the [fixed model calculations](../T29/Applications.md)
as inputs. Subgroup joins, conjugacy, maximality and priority tests
range over masks in fixed finite tables. For variable modules the
induction in $D$/`UC22K148Ind` 118–162 needs only the restrictions
to subgroup and invariant
subspace pairs of one action. The two children at `UC22K148Step`
119–126 and `UC22K148NonSplitA` 152–173 act on a fixed subspace.
Their groups miss a nonidentity normal factor, in the latter case
by faithfulness and the forbidden action in the other coset.
Ordering the finite list by group order suffices. No additional
induction over arbitrary modules or top-order classification
assumption is needed.
