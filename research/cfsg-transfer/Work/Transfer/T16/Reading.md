# Central quotients and the varying Ree component

This checks the [paper section](section.tex) against the [source note](../T16.md) and the applications
below. Paths in monospace are under `CFSG/` at `a41915e0ff87cecea74bdae2913db9b498a39c90`, with `.lean`
suppressed. Write `S/` for `LieType/Steinberg/`, `CE/` for `S/CentralExt/` and `O/` for
`LocalAnalysis/OddStandard/`.

## The two model statements and the maps

`Milestones/CL_LIT_Griess_Schur_multipliers_Lie_type` 37–47, 66–72 requires perfectness and an isomorphism
of the multiplier for either supplied model. The orders in `Blueprint/MultiplierDefs` 11–44 agree with
`s16:mult`, including the two independent generic factors for plus type of even rank over odd fields. The
odd orthogonal tag requires odd characteristic (`Open/StatedDefs` 18–31). No simplicity assumption on the
supplied carrier is added. In the missing cell of the two general reductions, `CE/GriessTwistedE6Two`
30–65 transports the quadratic field and squaring together. The ordinary fixed calculation
`CE/TwistedE6TwoMultiplierRow` 140–226 supplies $C_3\times C_2^2$.

For $X$ perfect and a perfect central surjection $p:Y\to X$, the map $U_X\to Y$ in
[the Hopf theorem](../transfer.tex) carries $M(X)$ **onto** $\ker p$. Its restriction is essential. Equal
kernel orders make the comparison an isomorphism over $X$. If the kernel of the comparison were
nontrivial, factoring by a subgroup of prime index in it would produce a perfect central extension of $Y$
by a prime kernel, of order at most $|X|^{1+|X|^2}$. Thus the variable-rank induction can include the
changing extension by taking the maximum bound over the smaller matrix models. For an arbitrary central
extension of a perfect group its derived subgroup is perfect and still maps onto the base. This also
explains the passage back to a section in splitting arguments.

One subtlety in the finite presentation step concerns double roots. The open cone uses **positive
integers** (`S/Basic` 23–33). For two distinct positive indivisible roots $u,v$, if $mu+nv=2w$ is doubled,
the necessary inequality is
$\operatorname{ht}w>\min(\operatorname{ht}u,\operatorname{ht}v)$.
Equality would require $m=n=1$ and equal heights. In the nonreduced signed list, two distinct such roots
summing to $2e_i$ must be $e_i-e_j,e_i+e_j$ with $i<j$, of different heights. See `S/CoreBasic` 242–291
and `S/CoreUnipotent` 93–134, 149–192. This suffices for each earlier group to normalize its tail even
after a simple direction is omitted. For split groups the coefficient used to isolate the simple letter is
a unit by `S/PartB` 37–43. In `S/PartBHalfSpace` 458–526 the two parameters are
$C_{\delta,\gamma}(1,j)^{-1}u,1$. Independence removes all other factors from the simple line. Reversing
the Weyl word uses $w(t)^{-1}=w(-t)$. Thus the rank-one and cone calculations apply in the finite paired
group. A failed relation has a shortest path of length below the size of that group. The row-specific
splitting and isogeny calculations in P5–P6 remain ordinary inputs.

## The Ree half

`O/Children` 12–16 and `O/L2Ree/Halves` 30–38 require this even without balance, also at
`O/SmallF3/Wire/Top` 397–409. Standardness gives the even centralizer and the intersection and normalizer
conditions in `Foundations/FullStandardCore` 22–30. Write $q=3^{2a+1}$, $a\ge1$. The comparison in
`CE/GriessSmallRee` 16–50 and `LieType/Ree/SmallReeModelSchreier` 33–40 retains this $a$ and identifies
the derived central quotient with the perfect centreless fixed group. Here are independent checks of the
varying inputs.

* **The three-cover.** Put $s=3^{a+1}$ and $m=q-1$. With torus parameter replaced by its $s$-th power, the
  three layers from the centre out have weights $1,s-1,2-s$ modulo $m$ (`CE/SmallReeThreeCover` 309–320,
  363–399, 568–642). Their gcds with $m$ are $1,2,1$ since $\gcd(a+1,2a+1)=1$ and $s^2\equiv3$. For
  weights $u,v$ the pairing test reduces to $u+3^k v\equiv0$, $0\le k<2a+1$. Equal weights fail since
  $1+q/3<m/2$. Mixed parity fails, and the two distinct odd weights would require $3^k=s-2$ after
  interchanging them if needed. Reduction modulo three forces $k=0$, impossible even at $q=27$.

  In a central extension by $C_3$, let the torus act on the Sylow preimage by conjugation via lifts. Build
  invariant complements to the kernel up the central series, normal in the Sylow preimage. Modulo the
  preceding complement, commutation of the new layer's preimage with that Sylow preimage gives invariant
  bilinear pairings into $C_3$ on successive layers. They vanish by the test just proved, restricting the
  second argument from the bottom upwards. The new preimage is therefore central in this quotient. Cubing
  gives an invariant linear map from the layer into $C_3$, zero since a torus generator fixes no nonzero
  vector there. Average a linear retraction to the kernel over the torus and pull back its kernel for the
  next complement. Transfer now excludes a perfect extension.
* **The other primes.** `Walter/Ree/Model/Fusion` 312–336 gives the actual elementary Sylow eight and the
  single class, so the binary quadratic square function has sum zero and must vanish. For $r>3$ the
  $L_2(q)$ subgroup in `RankThree/Chevalley/SmallReeCentralExtension` 73–85 has index $2q^2(q^2-q+1)$ by
  `LieType/Ree/SmallReeBorelCosetAction` 179–186. If $r\mid q^2-q+1$, $q$ has order six modulo $r$. The
  faithful restriction of `LieType/Ree/ShortRepresentation` 44–81 then places every such $r$-group inside
  a conjugate of the cyclic Sylow group from $\mathbb F_{q^6}^\times$ in $\mathrm{GL}_7(q)$. In the
  prime-to-index case the split and nonsplit tori of $L_2(q)$ give the cyclic Sylows. In both cases the
  abelian preimage suffices for transfer.
* **Odd outer order.** In the first coordinate of the unipotent group the weight $2-s$ gives all scalars.
  Its commutator in the second coordinate includes $x^s y-y^s x$ by `LieType/Ree/SmallReeCoordinateData`
  12–19 and the multiplication above. This is nonzero for some $x,y$ and its scalar span under the squares
  is the whole field, since every element is a difference of squares. Commuting with the second layer
  gives all of the last by the term $-by$. These are therefore characteristic layers. The chambers are
  intrinsic via the Sylow 3-normalizers (`LieType/Ree/SmallReeBorelCosetAction` 146–206). After fixing two
  chambers the normalizer of the full scalar action on the first layer consists of scalar times field
  power. Removing these leaves equivariant additive displacements to the other two layers successively.
  Parity excludes the first and $q/3<q+1-s<q-1$ excludes a Frobenius match with weight one. Regularity off
  the first chamber and faithfulness finish the argument. Only field powers of odd order remain modulo
  inner automorphisms.

Thus $Z(L)=1$ and $P=U\times B$ in `s16:ree` is Sylow in $C_G(t)$. Fusion in the abelian $U$ gives the
seven-cycle in $N_L(U)$, which centralizes $B$. Once $|B|=2$, any square root of a conjugate of $t$ would
have order four in its centralizer, impossible. The affine ascent uses $|C_{E_i}(t)|=16$ throughout. At a
strict step the stabilizer of $\bar t$ has odd order, so the even orbit consists of $\bar t$ and one
seven-cycle. Its sum must be fixed. This forces the affine coset, giving index eight and
$t^{E_{i+1}}=tV_i$. Consequently $V_i$ is abelian with $\Omega_1(V_i)=U$ and $V_i^2=\Phi_i$ by orders. The
last nonzero power induces an isomorphism $\bar V_i\to U$ by irreducibility. In the translation case the
preimage of translations is the product of the action kernel and $E_{i+1}$, so the Sylow adjustment can
use the kernel alone, preserving this action on $U$.

In the faithful linear case at $i=1$ the inverse image of $\langle\bar d^2\rangle$ has Sylow subgroup
$\langle P,d^2\rangle$ since the kernel has Sylow subgroup $P$. Hence the second conjugation really gives
$y=d^2v$. The order-four linear part on $U$ has one block of size three. No affine point is fixed, so
$J=D-1$ on $P$ has just one block of size four. Although $d^4$ need not have been assumed trivial,
$Jd^4=0$ suffices to give $v\in\ker J^3=\operatorname{im}J$ and $y=(dw)^2$. At $i>1$ the fixed product
$vv^y$ outside $\Phi_i$ has order at least four by the power map. Both tests exclude fusion to $t$. In the
terminal translation case the class of $b$ has at least $|E_j|/16=|\Phi_j|$ elements and lies inside
$b\Phi_j$. The resulting involution cosets force exponent two on all of $V_j$, as in the paper. No ascent
or fusion test ranges outside subgroups of the given finite group.

## Fixed recognition

* At `LocalAnalysis/ComponentClassification/StandardRecognitionCatalogRoute` 930–961 the balance, cyclic
  Sylow and proper-section hypotheses precede the sporadic call in
  [the centralizer split](../T08/section.tex). `LocalAnalysis/EvenSporadicStandard/Reduction` 107–171 uses
  only the 2-group centre from the residual and excludes He. The proof of `s08:double` uses precisely the
  local conditions available for $M_{12},J_2$. `RankThree/PartTwo/Sec4/Census/Item44TwoCoverList` 34–40
  includes the separate O'Nan model. For $M_{22}$ apply `Sporadic/Recognition/M22Multiplier` 107–116 with
  its fixed presentation bounds to $U_X$, whose central quotient is the given $X$. This gives cyclicity in
  addition to order twelve. The four surviving inputs $M_{12},2.HS,2.Fi_{22},2.B$ give the five claimed
  model possibilities on $G$, with both Fischer outputs retained.
* [The odd standard argument](../T14/section.tex) invokes `s16:standard`(2) after the exclusions and
  centre alternative of `O/HigherRank/Leaves` 27–43. `O/HigherRank/YamadaG23/Y7CLie` 12–25 uses
  $GL_3(2)=L_3(2)$ with multiplier two. In `O/HigherRank/YamadaG23/Lit2/L2Y6F` 23–45 the required sections lie inside the proper
  centralizer of a cyclic four. In `O/HigherRank/G2Three/Case3False` 41–101 one first obtains $K\le E$ in
  $C_G(z)$. For equality, $K/O(K)$ has centre four, the full 2-part of $M(U_4(3))=C_4\times C_3^2$. For
  strict containment the section at 60–73 is $E/Z(E)$ inside that proper centralizer. The row tests and
  absence of a central four in $J$ exclude every relevant even-degree label on this section, while
  $z\in Z(E)$ supplies evenness. These are the two distinct ways to obtain the Harris condition.

Both fixed reductions use `s15:cutoff` on the **original** mark before applying the closed-instance rule.
For the hereditary unbalance test, a nonabelian simple section is either an image of a proper subgroup or
an isomorphic copy of $G$, where balance is already given. The ordinary recognition proofs and fixed row
computations in M2–M3 and S1–S4 are inputs here. No catalogue answer for the ambient group is assumed.

## Other uses of the multiplier

* [Even standard subgroups](../T15/section.tex) use
  `LocalAnalysis/ComponentInitial/SteinbergEvenTwoMultiplierFrontier` 18–44, 93–133. The odd generic
  factors disappear in the cyclic 2-image. At $G_2(4),F_4(2),{}^2E_6(2),Sz(8)$ the remaining exponent is
  two. This gives order two for nontrivial image, without identifying arbitrary double covers. For
  [rank two](../T09.md) §§3, 6–8 the same parity check uses the separate ranges $L_2,U_3,L_3$ over $2^f$,
  $f\ge3$, and Suzuki over $2^{2a+1}$, $a>1$.
  `LocalAnalysis/ComponentClassification/RankTwoClassicalEvenMultiplier` 96–135 excludes $(4,2)$ in
  dimensions at least four. Its pullback over $SL_n$ splits by P5 and projects onto the perfect cover.
  `LocalAnalysis/ComponentClassification/AS76bSec8Lemma83Mult` 100–200 uses only its exceptional tag list.
* [Harris and the line covers](../T14/section.tex) and [the rank restriction](../T10/section.tex) use
  $|M(L_2(q))|_2=2$ at odd $q\ge5$, including nine. This identifies perfect double covers over the
  prescribed quotient. In the lifted member calculation the kernel of size $2|R|_2$ therefore forces $R$
  odd. `O/OddLieHarris82Mult` 47–64 keeps equality as a hypothesis. `O/HigherRank/F3/HardCentre` 13–49
  needs exponent two for the plus ranks four and six, supplied by $C_2^2$. For
  [the full cover](../T06/section.tex) of $L_3(4)$ the multiplier is $C_3\times C_4^2$. The order-sixteen
  centre gives exactly its full 2-part. In [the 3-local application](../T21/section.tex) a central
  $O_{3'}(B)$ consequently has 2-power order and $O_2(B)=1$.
* `Quasithin/Background/SmithA36` 15–53 covers $SL_3(2^a),SL_4(2),SL_5(2)$. The preimage of scalars is
  central by perfectness and central displacement. Scalar order already exhausts the odd multiplier,
  including $L_3(4)$, as required by [the shared quasithin inputs](../T19/Shared.md). The kernel bound for
  [the level test](../T25/section.tex) and [torus test](../T28/section.tex) enumerates covers with
  projections, retaining the same prescribed base map or common exponent respectively.
* For [rank three](../T23.md) §§5–6, `RankThree/PartTwo/Sec4/Item41NarrowGriess` 15–41 needs the extra
  input `RankThree/PartTwo/Sec4/Census/CoverCenterThreeRest` 17–24. The four rows $G_2(3),J_3,McL,O'N$ have multiplier 3-part
  three. In `RankThree/PartTwo/KFacts/KS21Mult` 73–145 odd $m$ excludes $5\mid 2^m+1$, while positive even
  $m$ excludes the field-two exceptions on the four rows and gives $2^m\equiv1\bmod3$ for $U_6$. The
  [exceptional triple covers](../T26.md) require $3\mid q-1$ or $3\mid q+1$ for split or twisted $E_6$
  respectively. In `UC6ProjRepL2` 95–113, 134–174 the base field has size $r^2\ge25$, excluding nine.
  The $SL_2$ splitting in P5 applies to both finite pullbacks there.
* In `LocalAnalysis/StandardType/GGTablePThreeTableZHopf` 33–42, 73–135, put $u_R=\theta_0\nu$ for the
  canonical quotient and lift $\theta\theta_0^{-1}$ by relabelling. Then $p\kappa=\theta\nu$ for the given
  marking. The kernel of $\kappa$ has index three in $M(R)$ because $p$ has central kernel three.
  This gives exactly the 2-part, $C_2^2$ at field two and trivial otherwise. The separate long and short
  root lift orders at $G_2(4)$ remain a fixed input (multiplier milestone 171–177).

These applications use the stated finite comparisons, with no extra uniform recognition or induction
hypothesis.
