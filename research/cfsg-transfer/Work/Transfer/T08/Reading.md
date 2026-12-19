# Standard subgroups and the two central covers

References to [the source](https://github.com/AxiomMath/CFSG/tree/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG)
use `CC` for `LocalAnalysis/ComponentClassification` and `R` for
`LocalAnalysis/OddStandard/HigherRank`. The [paper section](section.tex)
uses `CC/StandardRecognitionCatalogRoute` 894–972 for the final split.
Its earlier comparisons have separate hypotheses.

## The simple table

At [the component theorem](../T06/section.tex), `s06:component`,
the first outcome of `Assembly/ComponentType` 2682–88 supplies
$L$ standard **in $G$**. The prior unbalanced exit gives
$O(C_G(u))=1$ for every involution. Thus lines 935–41 of the route
require no further recognition. For $t\in D=C_G(L)$ an involution,
$C_G(t)$ normalizes $L$ by the even intersection at $t$ and equality
of normalizers.

* `CC/StandardRecognitionRank` 77–104 tests for a four in $D$.
  This is the hypothesis of [the rank-two proposition](../T09/section.tex)
  `s09:standard`. Use the isomorphisms of `CC/RankTwoFrontierFinal`
  49–59, including $A_9$ at the lower degree bound.
* Otherwise an involution central in a Sylow $P$ of $D$ is its only
  involution. The ordinary rank-one theorem gives cyclic or generalized
  quaternion $P$, including $Q_8$. For the latter use
  [`s12:quaternion` (ii)](../T12/section.tex), allowing $M_{12}$.
  The [sectional restriction](../T10.md), §9, retains $L$ as a component
  of $C_G(t)$ and $P$ as Sylow of $C_D(t)$. The second outcome at
  `Assembly/ComponentType` instead has quaternion Sylow **inside**
  the component containing $t$, and uses (i). The outer induction
  supplies all smaller simple tables in either case.
* For cyclic $P$, $D$ even forces $L<G$. Apply the proper-section
  answer to $(L,Z(L))$ and transport both quotient maps. In
  `Blueprint/EvenStandardExact` 11–20 the eight tests concern the
  quotient, regardless of its original label. `CC/EvenStandardExceptionOddType`
  19–42 sends the first six respectively to $A_5,L_2(7),A_8,A_6,U_3(3)$
  and $\mathrm{PSp}_4(3)$. The two derived groups use restriction
  after changing field coordinates and the unitary four uses a field
  of order four (`CC/StandardRecognitionTypeExceptions` 97–108,
  `Quasithin/EmptyFaithfulMultiple/G2TwoUnitary` 12–22,
  `GH74/Exceptional/UnitaryFourTwo` 273–91). $L_3(4)$ and He enter
  `Blueprint/OddStandardExact` 11–13 directly. The [alternating](../T13/section.tex)
  argument includes degrees 5–7 and the [odd argument](../T14/section.tex)
  `s14:standard` retains cyclicity and all odd-core tests.
* On failure of all eight tests, [`s15:even`](../T15/section.tex)
  retains the original $P$ and the whole residual conjunction.
  In (B) $|Z(L)|=2$, in (C) no such equality is required, and
  (D) specifies the minus model on $L$ with trivial center.
  In (A) [`s16:standard` (1)](../T16/section.tex) uses `s08:double`
  only after $Z(L)$ is a 2-group. Compare route 957–67 and
  `Milestones/CTSS_sporadic_standard_centerless_M12_J2_and_other_quotients_frontier`
  2580–96. Catalogue conversion composes the resulting isomorphisms.

## A separate calculation of the lift obstruction

I checked the displacement in `CC/M12J2CoverDisplacement` 46–194
also for **all possible restrictions** by binary elimination. Here is
a smaller test. Here $P$ is Sylow in the simple quotient $Q$.
Use the tables in [the source note](../T08.md), §4a, with identity 0.
For a normalized
cocycle $f$ retain variables $f(g,x)$ for $x\ne0$ and generators
$1,2,4,8$ for $M_{12}$ and $1,2,3$ for $J_2$. Fill the remaining rows by adjoining
left products, using
$$
 f(gy,x)=f(g,y)+f(y,x)+f(g,yx).
$$
Impose this equation for every generator and every $y,x$, including
products already filled. These are necessary linear conditions.

For $M_{12}$ equate the diagonal entries at involutions with equal
numbers of fixed letters, using `CC/M12CoverLiftClasses` 177–95.
For $J_2$ take each word $g$ in rows keyed by 3 and 70 of
`CC/J2CoverModelsData` 86, 104. On $I=P\cap g^{-1}Pg$ impose
$$
 f(x,y)+f(gxg^{-1},gyg^{-1})=b(x)+b(y)+b(xy)
 \qquad(x,y\in I).
$$
Indeed conjugating a section by a lift of $g$ changes the section
on the intersection by a central bit. Eliminate the independent
normalized $b$ for each word. I obtained $|I|=128,16$ using the
315-point orbit of the two matrices over $\mathbf F_5$
(`Certificates/Data/CFSGNative/J2/Certificate` 15–33, 89) and
`CC/J2CoverModelsNative` 20–32, 74–86. Both reconstructed permutation
products agree with the Sylow tables. For $J_2$ the two auxiliary
cochains have 142 variables in total and six degrees of freedom at fixed
compatible $f$, which are subtracted in the dimensions below.

The entries below are dimensions on the $f$ variables. The final
constraint makes the indicated lifts commute, $f(x,y)=f(y,x)$.

| Table and pair | Variables | Product equations imposed | After conjugacy | After commutation | Coboundaries |
|---|---:|---:|---:|---:|---:|
| $M_{12}$, $(8,20)$ | 252 | 66 | 61 | 60 | 60 |
| $J_2$, $(2,16)$ | 381 | 130 | 126 then 125 | 124 | 124 |

The last column is the rank of $b\mapsto(b(g)+b(x)+b(gx))_{g,x}$.
All coboundaries satisfy every constraint. Thus commuting lifts
force a split restriction, impossible by transfer to the central
involution through the odd Sylow index and perfection. The displayed
cocycles themselves satisfy all $64^3$ and $128^3$ triple identities.
The ordered bits are $(0,1)$ and the product labels are 42 and 36.

The Sylow identifications, automorphism centralizers and fusion data
remain fixed mathematical inputs. In particular `CC/M12J2CoverData`
13–31 requires $[H_0:L]\le2$ and $C_{H_0}(L)=\langle t\rangle$.
With $Z(L)=\langle t\rangle$ put $H=C_G(t)$ and $J=H/D$.
Here $D\le H$ since $t\in L$. Its characteristic odd complement is
trivial by $O(H)=1$, so $D$ is cyclic. Every square in $H$ centralizes
$D$ since $[H:LD]\le2$. For $|D|\ge4$ and $D^g\le H$ suppose
$u=t^g\ne t$. Then $u$ centralizes $D$ as a square. The preimage of
$C_J(\bar u)$ permutes $u,ut$ and the stabilizer of $u$ normalizes
the order-four subgroup of $D^g$. Thus two distinct conjugates there
have different involutions, are disjoint and normalize each other.
Their images commute and have common involution, giving exactly the
forbidden normal types of `CC/M12CoverAutCentralizers` 695–703 and
`CC/J2CoverKernelCentralizers` 549–55. Only after excluding fusion
into $LD$ does one use $H_0=L\langle p\rangle$ with $p\notin LD$,
so $D\cap H_0=Z(L)$. For $|D|=2$ one may already use $H_0=H$.
The [isolated involution theorem](../../../RankTwo/01-isolation.tex)
(`r01:isolated`) gives the required $p\ne t$ in $t^G\cap H$ since
$O(G)=Z(G)=1$. Thus $|H_0|\le4|Q|$ even for the general simple group
in `s16:standard`, independently of any smaller-table hypothesis.

## Earlier model comparisons

The [unbalanced argument](../T06.md), §6a, uses `CC/GSThmBInputs`
34–41 with **all** simple sections known. `CC/GSThmB7SubS3` 100–102
supplies this on a proper section. `CC/GSThmBCatalog81X11K3` 56–59
separates the simple case before `GSThmBCatalog81X11K2` 182–92
passes it to a subgroup. In `CC/RestrictedStdReduction` 173–264,
a fixed supporting component $A$ has $t\notin C_H(A)$, since otherwise
$J\lhd A$ forces $J=A$, impossible for nonnormal standard $J$.
This preserves the involution in $N_H(A)/C_H(A)$ and the known
socle $A/Z(A)$. A swapped pair gives the diagonal quotient.
The model tests at `CC/RestrictedStdAssembly` 13–80 therefore make
no appeal to standard recognition at the current order.

At [the field-three application](../T14.md), §6, `R/F3/IdentPump`
94–148 uses $X=C_G(w)<G$, $x=v$, $M=K$, $T=J$ in
`CC/GS82PumpInputs` 24–35, 81–89. The common involution $w$
survives the odd kernel. The symplectic case needs its own comparison
because of the unitary-four isomorphism. In `R/BlowUpARigid` 75–84
the other input, lines 91–102, needs no such involution.
`R/BlowUpACentre` 56–75 uses the multiplier
$C_3\times C_4\times C_4$ to exclude elementary center of order
sixteen before invoking it. The odd-kernel map preserves this center
modulo odd core, whereas the subsequent central projection need only
preserve the simple quotient. Thus the $O'N$ outcome of center order
four is impossible.

Finally `CC/FiveCatOddPrime` 67–95 uses the component conversion
before the order-60 test ($60\nmid504$), and
`LocalAnalysis/SeitzReduction/CrossChar` 154–219 uses the order
formula for each of two labels on one table. The [order and fixed-group calculations](ModelInputs.md)
retain the chosen label and finite field data. Variable products use
induction through the input rank. The binary systems above are closed
finite calculations, with no inference from formal proof acceptance.
