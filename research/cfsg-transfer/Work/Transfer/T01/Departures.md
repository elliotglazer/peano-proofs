# Proper arrows and uniqueness in the local arguments

Case numbers refer to [Selected Departures](https://cfsg.axiommath.ai/CFSG_errata.pdf), pp. 36–37,
44. Source locations are relative to
[CFSG at
a41915e0ff87cecea74bdae2913db9b498a39c90](https://github.com/AxiomMath/CFSG/tree/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG),
omitting `.lean`. Write `U/` for `CGT/PushingUpLit/`, `Y/` for `CGT/PushingUpLit/T2KR/`, `X/` for
`RankThree/PartTwo/Sec11/` and `Z/` for `LocalAnalysis/UniquenessCase/`.

## Case 56

In pushing up, step (5.3), an upper quotient $A_5$ leaves open a proper arrow with lower quotient
$C_3$ or $A_5$. In `U/CGT6/Props` 13–43 a strict refined arrow $Y<X$ carries an
identification of $X/O_2(X)$ with $A_{2a+1}$. The image of $Y$ is the prescribed stabilizer and the
action on the binary augmentation space uses **that identification**. The data include the
equivariant surjection from `shortU` of $X$, its specified kernel, the containment of the two
`shortU` groups and the lower alternating quotient.

Follow strict refined arrows in the ambient class to a terminal $W$. Induct on $|G|-|Y|$ as in
`Y/P53NatFinal` 42–66. If $W>Y$, the last step supplies the natural action on $W$. Transitivity of
these arrows is unnecessary. In `Y/P53NatBlocks` 46–62, 80–120, 122–149 maximize $|L|$ among the
eligible pairs $(N,L)$, so the subsequent inclusion $L\le L'$ forces equality. The natural core
argument gives $W$ subnormal in the unique maximal two-local containing it. The alternating parameter
is positive since the class excludes two-groups. Thus `U/Statements` 42–47 bounds the sectional
two-rank of **the original $G$** by four, contrary to this branch. The input is supplied separately
in `RankThree/PartOne/S12/SolInputs` 55–98. This proves stationarity in `Y/P53NatFinal` 68–90 and
yields the new maximal two-local of `U/T2K/FiveA` 75–82 used in `U/T2K/Final` 68–85.

For [T22, Pushing, §§2 and 5](../T22/Pushing.md), both extrema are over subgroup lists of $G$. For
degree $m\ge3$ the alternating quotient has order at least $m$ by transitivity. Hence the refined
arrow, including its module maps, is a bounded test on those lists. One uses the rank theorem at the
same marked group without recursion on its classification.

## Case 74

The rank-three Part II argument bypasses the missing first half of (11.12) and the uniqueness in
(11.13)(3). The symbols `Item112` and `Item113` in `X/Steps` 12–22 mean (11.2) and (11.3). In
particular the latter gives a generation and a cyclicity assertion. `X/Item1112Proof` 11–16 only
extracts consequences of `Final1128`.

* For (11.16) use (11.13)(1) from 8.2, 11.8 and 4.5 in `X/FieldCentRigid82Item1116` 73–88,
  `X/Item1116NoFifteen` 114–127. The separate proof of (11.15) uses a choice from (11.11) in
  `X/Item1115NotFieldProof` 248–253.
* For the setup of (11.18), `X/Item1115Proof` 948–954 asks in the field case with $[r,a]=1$ and
  $\langle r,s\rangle\ne\langle a,s\rangle$ for a suitable nonfield component at **each**
  $e\in(\langle r\rangle\cap\langle a,c\rangle)\setminus\langle c\rangle$. Choose a component at $e$.
  Writing $e=r^j$, one has $3\mid j$, since otherwise $r\in\langle e\rangle$ and the two generated
  groups coincide. The cube root $r^{j/3}$ centralizes $c,e$ and normalizes $L$, excluding field
  action by the local cube test. See `X/Item1115BypassCube` 333–387.
* For (11.19), `X/LaterSteps` 80–103 permits a new marked tuple preserving $G,A,d$. Consider the
  difficult branch of `X/Item1117Res5ProofSymTypes` 16–48. Put $P=\langle R,g\rangle$, $N=N_G(P)$ and
  $D=\langle d\rangle$. Here $N$ preserves $A=\langle a,c,d\rangle\cong C_3^3$ and $D$, but moves
  $\langle c,d\rangle$. In `X/Item1119SymLines` 27–75, 77–199, 209–316 the order calculation gives
  $|x|=27$, $|r|=9$ and $r^3\in\langle a,c\rangle\setminus\langle c\rangle$. Among the four planes on
  $D$, $\langle a,d\rangle$ has no conjugate of $c$ off $D$. Both planes other than this and
  $\langle c,d\rangle$ have one, since otherwise the $N$-orbit of $c$ lies in two planes, excluded by
  `X/Item1119SymSylow` 165–209. Indeed the two-plane bound would make $P$ Sylow. By (11.20),
  $P$ normalizes $\langle s,x,a\rangle$. The Sylow fixed-point contradiction now uses the
  $N$-fixed nonidentity coset of $r$ modulo $\langle A,x^3\rangle$ and the wreath quotient
  exclusion. Thus $N$ preserves $\langle a,d\rangle$. The conjugate test of
  `X/Item1119R2Item111` 18–126 and transport along a plane give the negation of `YNotField` at every
  point off $D$ in the two remaining planes. By `X/LaterSteps` 19–20 this tests **all** eligible
  components there.

  Now $C_P(a)'\cap A=\langle f,d\rangle\le Y$ with $f\notin\langle a,d\rangle$ by
  `X/Item1119SymAYRefine` 165–168. Since $D\le Z(P)$, the group $C_P(a)=C_P(\langle a,d\rangle)$ is
  $N$-invariant, so the plane just obtained is invariant and cannot equal the moved plane. Its points
  off $D$ therefore pass the required test (`X/Item1117Res5ProofSymTypes` 107–184).

The potential backward edge is (11.20). `X/Item1120R1` 20–35 supplies it from 11.3, 11.7–9 and local
model facts independently of 11.19. See `X/Item1119CMFinal` 20–34, `X/Item1119Final` 13–17 and
`X/Item11CloseNarrow` 177–284, 315–361. The setup of 11.18 precedes the exclusion of `Sec11Big` using
11.19 and 11.20. Only then is 11.18 concluded. The resulting small-case exclusion enters
`RankThree/PartTwo/Late/Item2010Item236OfStones` 25–32. All re-markings are finite tuples in one
table and its subgroup list, using the model bounds of [T23 §8](../T23.md) and
[T16](../T16/RankThree.md). No choice invariant under changes of marking or proof of general
uniqueness is required.

## Case 75

For [T26 §17](../T26.md), in the non-TI branch assume $C_G(Z)\le M$ toward contradiction. Use
$E=\Omega_1 ZJ(T)$, $S=C_T(E)$ and $N=J(M)$. Here bars denote images in the action on $U$, the
quotient by $C_M(U)$ since $M$ normalizes $U$. For the direct factors $\bar N_i$ of $\bar N$ take
preimages $N_i$ **inside $N$** and form
$$
 I_i=[[U,N],N_i],\qquad \widehat E_i=[I_i,J(T)].
$$
See `Z/UC22S22a` 73–79, `Z/UC22S22c` 25–32, 51–58 and `Z/UC22P22x` 14–19. The old $[F_i,S]$ can have
odd part. If $J(T)$ fixed $I_i$ pointwise, the pointwise stabilizer of $I_i$ in $M$, normalized by
$N$, would contain $N$, violating faithfulness on the natural section for the nontrivial factor
$\bar N_i$. Thus $1<\widehat E_i\le U$ by `Z/UC22P22xg` 25–34, 54–93, 119–165, 204–219.

For (22.6), take an elementary subgroup of order $p^3$ in $M$, $p\in\sigma$, acting on the factors.
For a fixed factor, some Sylow two-subgroup there has stabilizer of index at most $p$. For orbit size
$p$ with $p\nmid|\bar N_i|$ the factor stabilizer fixes such a Sylow subgroup. Conjugating gives the
requisite noncyclic group in $M\cap N_G(\widehat E_i)$ (`Z/UC22P22yc` 78–114, 134–175). For a moved
factor with $p\mid|\bar N_i|$, use two other factors in the orbit to lift a noncyclic $p$-group
centralizing $\widehat E_i$. In the remaining case the orbit has size at least nine and the rank
estimate gives $3\in\sigma$, so the same construction works at 3. See `Z/UC22P22yd` 91–131 and
`Z/UC22P22yh` 40–173. Now 6.1 applies.

Write $W(X)=\Omega_1 ZJ(O_2(X))$. For (22.7), use the divisibility in the action quotient from
`S22_5_2Bar` to select $i$ with $p\mid|\bar N_i|$ and the associated $H_i\le M$ with $p\mid|H_i|$.
For $g\in N_G(S)$ moving $\widehat E_i$, apply `Z/UC22K339Z` 75–84 to the inclusion of $S$ in $H_i$
and its twist by $g^{-1}$. The class hypotheses and noncentral action on $\Omega_1 Z(S)$ are
preserved. Equality of the pulled-back $W$ groups would make $g$ normalize $W(H_i)$ and thus
$[J(T),W(H_i)]=\widehat E_i$. The noncommuting alternative is ruled out by the block commutation
argument at lines 104–124 of `Z/UC22K227`. The central alternative gives
$H_i\le C_G(g\widehat E_i g^{-1})$. By (22.6), $H_i\le M\cap gMg^{-1}$, forcing $g\in M$ by strong
$p$-embedding. The fixed case follows directly from (22.6). See `Z/UC22KPkg` 22–36 and `Z/UC22K227` 25–184.

Finally, if the tested component $L$ escapes $M$, comparison with
$X=\langle L,S\rangle$ gives $W(H_i)=W(X)$ for every $i$. The identities $[J(T),W(H_i)]=\widehat E_i$
and distinctness leave just one factor. The common subgroup is then nontrivial and equals
$\Omega_1 ZJ(T\cap N\cap C_G(U))$. The Frattini argument and 6.1 put its normalizer inside
$M$, yet $L$ normalizes it. See `Z/UC22KFinB` 95–126, 134–235, 237–399. Both
`Z/UC22Main59` 419–437 and `Z/UC22Steps0ThreeSig3` 288–309
use the corrected (22.2) via `Z/UC22P21o` 22–35, yielding the
centralizer escape used in `Z/UC22Main1` 171–190. The factors are distinct nontrivial subgroups of a
finite quotient, so their lists and the simultaneous choices of $H_i$ are bounded. The actions on $U$
use binary matrices and the orders of the natural $\mathrm{SL}_2$ factors bound their fields. No
uniform choice across tables is involved.
