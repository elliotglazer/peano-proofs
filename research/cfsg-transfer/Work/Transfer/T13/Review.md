# Second reading of T16 on the multiplier

**Claim checked.** For each finite group $X$, [T16 §2](../T16.md)
represents the Griess multiplier and the Hopf cover, including the
specified maps over the base. For perfect $X$ this supplies the
central extension comparisons used in [T09](../T09.md),
[T13](../T13.md) and [T14](../T14.md). The order and exponent
restrictions below use the indicated group identifications in
T16 §§3–4. Paths are under `CFSG/` at the
[revision of Coverage](../../../Transfer/Coverage.md).
Write H for `RankThree/PerfectCover/`, CC and OS as in T13
and M for `Milestones/CL_LIT_Griess_Schur_multipliers_Lie_type`.

## 1. The two quotients of words

At `Open/GriessSchurMultipliersMilestoneDefs` 10–16 and H
`HopfCover` 19–42 the alphabet is all $X$. For the evaluation
kernel $R$ of $F\to X$, $[F,R]\le F'\cap R$. The map at H
`HopfFormula` 654–683 is induced by inclusion of this intersection
in $F'$. So the needed comparison has to identify the same word
in the kernel and the cover.

Use the integral row notation $D,c,e,\partial$ of T16 H1.
In the unnormalized coordinates the full exponent map is
$(a,x)\mapsto\partial a+{\bf e}_x$. In particular the central
coordinate of a word over one in the **additive kernel** is $a+e$.
The central coordinate of $[1]$ is $e$ and that of the empty word
is zero. This checks the identity and signs, since
$\partial e={\bf e}_1$. The input of H `HopfFormula` 19–25,
41–49 uses exactly $\partial$ and the negative of row (1) of H1.


Both directions can be run on word data without forming $F$ as an
arithmetic set. Read signed letters by the given product and inverse,
or expand an integral vector into powers of the central defects,
followed by the terminal letter. The defect for $(x,y)$ has the
word $[x][y][xy]^{-1}$. Associativity on three letters with central
commutation gives the row move. In particular expansion of the
empty product at $(-e,1)$ cancels $[1]^{-1}[1]$. Sorting words
of zero exponent vector into inverse pairs records their membership
in $F'$. The difference between the two multiplication orders at
each swap is a conjugated commutator and conjugating both arguments
absorbs the conjugation.

Write $h=|X|$. For two commutator words giving the same finite
label, collect the first times the inverse of the second to $(a,1)$.
The finite residue equality gives
$$
 a+e=\sum_{x,y,z} b_{xyz}\rho_{xyz}+h d
$$
on integral vectors for the rows $\rho$ of (1), taking
$0\le b_{xyz}<h$. Applying $\partial$ gives $h\partial d=0$,
so $\partial d=0$ over the integers. Summing the rows with fixed
$x,y$ over $z$ proves $h\,c(x,y)=u(x)+u(y)-u(xy)$ in $D$.
Multiplying these derivations by $d_{xy}$ and adding cancels all
the $u$ terms coefficientwise. Consequently the difference has
a word derivation in $[F,R]$. In the other direction the finite
label kills $[F,R]$ directly since every evaluation relation has
central image. No decision procedure for arbitrary integral row
membership is needed. This also handles $h=1$.

Every label of $P$ has a word because the defects give the central
generators. For $P'$ take products of commutators of these words
and their inverses. Retain one per label by closure, using at most
$|P'|$ commutator factors after deleting repeated prefixes. For
a label in $\ker(P'\to X)$ this already gives a word in $R\cap F'$
and an integral cycle by collection. Thus H `HopfFormula` 654–683
uses the identity on the resulting kernel labels, with an inverse
supplied by those words. Surjectivity onto **all** residue cycles
is neither needed nor implied. The injection of integral cycles
already modulo their boundaries is what was proved above.

## 2. Central lifts

For $q:Y\to X$ central and onto, select lifts of the $h$ letters
in $Y$. Evaluation of the commutator representatives is independent
of representative by §1 and of section by the zero exponent vector.
It is multiplicative by applying the same comparison to a product
and the representative at its label. There is no requirement to
extend this evaluation to $P$. For example, $Y$ need not kill
$h$ times every central defect. The comparisons are made first on
$P'$.

For perfect $X$ we have $P=P'\ker(P\to X)$ and $P'=P''$.
Uniqueness over $X$ then follows by central displacement.
For perfect $Y$ the lift onto $Y$ is surjective by lifting both
arguments of each commutator, so its restriction $\lambda$ to
$M_X$ maps onto $\ker q$. The graph of the kernel identification
is
$$
                 m\ker\lambda\longmapsto\lambda(m).
$$
Its inverse is obtained by taking the first preimage followed by
its coset. These give the maps in H `HopfCover` 161–256 and
H `HopfFormula` 690–701, 719–796. Their bounds are independent
of lengths of arbitrary presentations. Reindexing by a group
isomorphism permutes rows and letters. It yields mutually inverse
maps on the derived tables and their kernels. In particular
$M_X$ is central, and for centreless $X$ it is all of $Z(P')$.

The perfect-cover order bound is $h^{1+h^2}$. It holds also for a
perfect cover initially described by products of commutators over
finite $X$, since all products in question already come from that
many labels. At H `HopfCentralCovers` 17–76, its unrestricted
variant 15–46 and M 49–64, 74–89, 123–169, take the quotient
identifications as part of the marks. Divisibility and the exponent
bound use $\lambda$. If $|M_X|_2=2$, every index-two subgroup
of $M_X$ is its odd part. The two maps to perfect double covers
therefore have the same kernel. Their common quotient identifies
the covers over the chosen base. This reasoning does not assert
uniqueness of a double cover when the multiplier has larger
2-part.


The test of T16 H3 is sufficient. A nontrivial kernel of the
epimorphism $P'\to Y$ for a perfect central cover $Y\to X$
is central and finite. A maximal proper subgroup of that kernel
gives a prime-order central kernel after quotient. A splitting would
make the perfect quotient a direct product with a nontrivial abelian
factor. Thus in the applications that identify a proposed universal
cover one may restrict to such finite perfect extensions. At a
nonperfect auxiliary rank-one group a finite pullback remains
necessary, as specified in T16 P1.

## 3. Order restrictions and T09, T13

T16 M1 agrees with `Blueprint/MultiplierDefs` 11–44, including
the two factors in the split orthogonal case and the exceptional
pair of factors. Use admissibility before taking 2-parts. The
arithmetic of the restricted cases is as follows.

* T09 §3 takes $q=2^f$, $f>2$, in $L_2(q)$ and $U_3(q)$.
  Both generic factors are odd and the exceptional factors are
  trivial, also for $U_3(4)$ when needed. For $Sz(2^{2a+1})$
  the only exceptional row has $a=1$. Thus a perfect double
  cover is excluded outside the indicated small cases.
* T09 §6 takes $L_3(2^f)$, $f\ge3$. The exceptional rows are
  $f=1,2$ and the generic multiplier is odd. In CC
  `RankTwoClassicalEvenMultiplier` 83–94, 123–158 the even
  centre survivors after excluding $A_8,A_6$ are
  $U_4(2),U_6(2),Sp_6(2),\Omega_8^+(2)$. The split and
  nonsplit generic even-characteristic orthogonal orders are odd.
  For the linear branch T09's graph pullback is valid. A section
  over $SL_d(k)$ gives an image in the given perfect group whose
  product with the centre is the whole group. Thus it is onto,
  and precisely the scalars map to the centre. Its order divides
  $|k|-1$. The required finite section uses T16 P1–P3 and the
  lifts in `LieType/Steinberg/CentralExt/SLMilnor` 45–145
  for $d\ge5$ or `SLCentrallyClosed` 487–494 for the remaining
  degree four. It requires no section over an infinite target.
* In the exceptional even-type test of T09, CC
  `AS76bSec8Lemma83Mult` 100–200, the even contributions in the
  indicated domain are $G_2(4),F_4(2),{}^2E_6(2)$. The last
  has factors of orders $3,1,2,2$. The Tits row has order one.
  A binary root-lift conclusion when needed is separate from
  these orders, as recognized by T16 P8.
* In [Multiplier](Multiplier.md) §1 the prime-part argument is
  on the perfect table $P'$. The upper bound comes from transfer
  into a Sylow abelianization. For a central extension of a
  perfect group, its derived group is perfect and contains all
  commutators, so both lower-bound constructions in §§2–3 are
  legitimate targets of the surjective restriction in §2 here.
  At six and seven the determinant factors on the four normalizer
  cosets are all $+1$, giving commutator coordinate $8\bmod3$.
  In particular no equality of multiplier order is deduced from
  kernel divisibility by itself.


## 4. The two directions in T14

For OS `OddLieHarris82Mult` 47–64, 68–100, $Z^*(L)=Z(L)$
on the standard input. The test for the full 2-part is made
on the actual multiplier of $L/Z(L)$, computed by H1 and
transported by the supplied quotient map. When the model is
$L_{2d}(p^f)$ or $U_{2d}(p^f)$ for odd $p$ the generic 2-part
is that of $\gcd(2d,p^f-1)$ or $\gcd(2d,p^f+1)$. The exceptional
contributions for $L_2(9)$ and $U_4(3)$ are odd. Equality with
$|Z(L)|_2$ is a separate premise of the conditional implication.
Its failure for some supplied model is decidable using the
[T30 R6](../T30.md) bounds. At OS `HigherRank/F3/HardShape`
17–32 the singleton has trivial H1 kernel. In `HardCentre`
13–55 the plus orthogonal ranks four and six at three have orders
$(2,2,1,1)$. Thus the required exponent two follows on the
whole centre by the kernel epimorphism of §2, including the
specific preimage for a given central element.

At OS `HigherRank/ClassicalMember` 36–73 the map at 65 goes
**down** from the given fundamental model. It is the quotient by
the centre followed by the inverse of the model identification
in `ClassicalInvolution/SmallCases/UpgradeCover` 23–31.
The noncentral involution survives, and the rank-one data descend.
The lift at 68–70 then goes **up** a different central surjection.
Here is the kernel detail of
`ClassicalInvolution/ModelFacts/ClassicalIsFundamentalLift`
54–170, 171–274 on precisely this use.

Let $J$ be the perfect member below with $J/O(J)\simeq SL_2(q)$,
$q$ odd, $q\ge5$. Take $D$ the derived subgroup of its full
preimage. It is perfect and maps onto $J$ since the preimage
is $D$ times the central kernel. Write $M=\ker(D\to J)$ and
$N=\ker(D\to SL_2(q))$. Then $M\le Z(D)$ and $|N:M|$ is odd.
The Sylow 2-subgroup of $N$ is central in $D$, so its normal
odd complement is $O(N)$, characteristic in $N$. Therefore
$D/O(N)\to SL_2(q)$ is central. Its composite to $PSL_2(q)$
is still central. Indeed lifts of the centre commute modulo a
central group and hence commute by perfectness. This composite
has kernel of order $2|N|_2$. The 2-part of the multiplier of
$PSL_2(q)$ is exactly two, including $q=9$. By §2 this forces
$N$ odd. Thus a preimage in $D$ of the marked involution raised
to the odd power $|M|$ is an involution with the original image.
The odd quotient and subnormality transports are the finite
arguments at lines 275–350. Merely lifting an arbitrary element
of order two through the initial surjection would not suffice.

**Verdict.** No missing presentation map or kernel comparison was
found for these uses. The review checks T16 H1–H3, M1 and the
restricted order, exponent and lift implications. It uses T16's
ordinary model row proofs and P1–P7 at their stated specializations.
It does not constitute an independent recalculation of the full
Lie or sporadic multiplier tables.
