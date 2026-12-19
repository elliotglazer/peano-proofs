# Extraspecial centralizers and the corrected inspections

Case numbers refer to [Selected Departures](https://cfsg.axiommath.ai/CFSG_errata.pdf). References use [AxiomMath/CFSG at a41915e0ff87cecea74bdae2913db9b498a39c90](https://github.com/AxiomMath/CFSG/tree/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG). Let $M=C_G(z)$, $Q=F^*(M)$ extraspecial, $V=Q/\langle z\rangle$ of binary dimension $2w$, and $\bar M$ its action image. For $a=gzg^{-1}\in Q-\{z\}$ put $Q_a=gQg^{-1}$ and let $\bar L$ be the image of $C_{Q_a}(z)$. Write $E$ for the type $a_2$ elements in conjugates of $\bar L$ under $\bar M$, and $X=\langle E\rangle$ (`LargeExtraspecial/S12Defs:41–68`).

## Case 29

A nonsingular vector lifts to an element squaring to $z$, so the involution argument for a singular lift cannot establish type $a_2$ throughout the fixed space. In `LargeExtraspecial/S12Elim:36–42,115–120` the five generators of $X$ are tested separately for type $a_2$. Three belong to $\bar L$ and two to one marked conjugate. Their difference planes contain respectively $\bar a$ and its translate. Taking their respective sums $A,B$ gives $0<[V,X]\le A+B$ with $\dim A\le4$, $\dim B\le3$ (`LargeExtraspecial/S12Gen:152–199`). Products add no new directions by $uv-I=(u-I)v+(v-I)$. Normality of $X$ gives an invariant proper space for $w\ge4$. Generation and ranks are finite closure and row reduction tests. This is the generation alternative at `LargeExtraspecial/S12InspSplit:61–72` used in [Wide §2](../T27/Wide.md).

The $U_4(2)$ inspection at `LargeExtraspecial/S12InspPSUMain:256–333` uses the distinct bound $w+4<2w$ for $w\ge5$. At width four `LargeExtraspecial/S12I4MMain:145–179` and `LargeExtraspecial/S12I4MVec:27–64` force the difference plane into the image of $Q\cap Q_a$ of dimension at least four, contradicting the kernel count.

### Unitary generation check

Run [unitary.py](unitary.py) from this directory, replacing `CFSG.git` with a local bare or ordinary AxiomMath/CFSG repository containing the pinned commit above. The program uses the Python 3 standard library and Git with `--no-lazy-fetch`. It reads only the local object, with network protocols disabled.

```sh
python -B unitary.py CFSG.git
```

The inputs are the point table and zero-based predecessor pairs at `CFSG/LargeExtraspecial/S12InspPSUGen.lean` lines 33–39 and 41–46. The first five points are $1100,0011,1111,001\omega,0110$ with $\omega^2=\omega+1$. The program checks perpendicularity of the first three, coverage of the isotropic lines and each later point as the normalization of $T_u(v)$ for its two predecessors, where $T_u(x)=x+u\sum_i u_i^2x_i$.

An independent matrix closure contains all 45 point transvections. Counting ordered orthonormal bases gives the order of the full isometry group. The determinant maps onto the three nonzero scalars by diagonal isometries and kills the five involutions. The computed index three therefore proves generation of $\operatorname{SU}(4,2)$ and hence of its projective image. The controls duplicate a point, introduce a self-reference, substitute an incorrect predecessor pair and omit the fifth generator.

```text
135 nonzero isotropic vectors, 45 lines, 40 predecessor checks
U(4,2) order 77760, generated SU(4,2) order 25920
3 corrupted inputs rejected, first four generators give order 48
```

This verifies the finite generation calculation of `LargeExtraspecial/S12InspPSUGen:21–69,124–160`. It does not run Lean or the width-six Hermitian census in Case 31.

## Case 30

With no type $a_2$ in $\bar L$, `LargeExtraspecial/S3bNine:215–240` and `LargeExtraspecial/S3bWeak:133–145,209–221` give uniqueness among nonzero **singular** fixed vectors and weak closure. Under irreducibility and $w\ge3$ the fixed-space order is $2|D|$, where $D$ is the intersection with the point radical (`LargeExtraspecial/S3cD:22–23`, `LargeExtraspecial/S3cFive:32–36`). At width three $\bar L=D$ has order four by `LargeExtraspecial/S3bEleven:35–43` and `LargeExtraspecial/S3bElevenThree:25–30`. The full fixed space then has order eight. The line equality is required separately in `LargeExtraspecial/S4Defs:139–155`.

`LargeExtraspecial/S3cDFour:167–201` excludes order four for $D$ at $w\ge4$. `LargeExtraspecial/S3cMain:195–275` eliminates order two at $w\ge5$ by the two-point and contraction estimates, combines the separate width-four result and excludes width five. The fusion step checks TI, weak closure and the trivial 2-core in $\bar M$ at `LargeExtraspecial/S3bTen:52–89`, using `LargeExtraspecial/TI75Trans:76–78` and [Node §4](../T27/Node.md). [Smith §0](../T27/Smith.md) covers widths three, four and six. [Wide §§2–3](../T27/Wide.md) leaves `LargeExtraspecial/S14Main` at line 678 and uses the cubic calculation, bypassing the later uniform fixed-space issue.

## Case 31

At width six let $V_s$ span the translates of $\bar a$ whose associated conjugates of $\bar L$ contain $s$ (`LargeExtraspecial/S4Defs:165–167`). `GF2Type/Smith1979/SixCases:39–67` keeps the exclusions of Cases I and II for every eligible element. `GF2Type/Smith1979/CaseIIIHyp10:17–63` uses both, transporting the dimension-three witness back by fusion if no element meets the section 10 hypotheses. `GF2Type/Smith1979/CaseIIITheta:31–57,119–164` takes a fixed-point-free $\theta$ of order three from the second factor's derived group and proves $\dim V_s\le2$ for each inverter in $\bar L$. Two distinct nonidentity elements of $\bar L$ centralize $\theta$ and have $\dim V_s\ge4$. Each comes with a generated subgroup of order 1152 in `GF2Type/Smith1979/GammaU/Dict3:19–38`. `GF2Type/Smith1979/GammaU/CaseIIIProof:17–25` assembles precisely these data. The Hermitian comparison in `GF2Type/Smith1979/GammaU/Dict5:149–178`, `GF2Type/Smith1979/GammaU/Model210:12–31` excludes this entire configuration. No natural-module assertion for a four-dimensional quotient enters. `GF2Type/Smith1979/WidthSixKPHolds:17–22` uses this corrected input. [Smith §§0,3](../T27/Smith.md) applies bounded recognition to the marked table. I did not rerun the Hermitian census.

## Case 57

Put $F=\langle de:d,e\in E,\ d\ne e,\ [d,e]=1\rangle$. In the Fischer branch $Z(X)=O_2(X)=O_3(X)=1$ (`LargeExtraspecial/S12Classify:82–98`). `LargeExtraspecial/S12TriQ:219–241` gives simplicity of $X'$ exactly when $E$ occupies one $F$-coset. Otherwise, for each $d$ choose $e$ with $de\notin F$. `LargeExtraspecial/S12TriH:241–257` identifies the centralizer inside $\langle F,d\rangle'$ with $C_F(d)$. `LargeExtraspecial/S12TriH2:107–154` uses six distinct cosets in $\langle F,d,e\rangle$ and faithful conjugation on $F$ to exclude $A_5,A_6$ by the automorphism bounds in `LargeExtraspecial/S12TriG2:100–134`. These bounds are $120<6\cdot60$ and $1440<6\cdot360$, respectively. This leaves $C_F(d)$ nonsolvable with trivial 2-core. For the marked $d\in\bar L$, `LargeExtraspecial/S12TriExcl:59–88` gives solvability. Thus `LargeExtraspecial/S12Fischer:106–120` applies the classification on the original $X$. The coset, kernel and centralizer tests in [Wide §4](../T27/Wide.md) retain these subgroup inclusions.

## Case 58

`LargeExtraspecial/S12Main:20–36` keeps $w=4$, $X=\bar M\simeq\operatorname{Sp}_6(2)$ as a separate possibility. The actual eight-dimensional action remains available. `LargeExtraspecial/S12InspSplit:54–72` carries this alternative forward. Above width four the width condition rules it out in `LargeExtraspecial/S12InspUse:25–43`. At the subsidiary section 14 call, `LargeExtraspecial/S12InspUse:105–120` has the extra bound $|P|\le2^7$ on 2-subgroups, whereas `LargeExtraspecial/S14W4LocOrd:18–29,63–69` gives $2^8\mid|\bar M|$.

The ambient width-four Smith branch instead uses `GF2Type/Smith1979/W4InspNd:119–131` and `GF2Type/Smith1979/W4C1Main:100–145`. It tests the orbit, the marked $\bar L$ and the image of $Q\cap Q_a$ in dimensions one through four (`GF2Type/Smith1979/W4C1Orth:277–330`). This is the exclusion used on the way to $Co_1$ at `GF2Type/Smith1979/W4C2Main:94–110` and `GF2Type/Smith1979/W4AsCo1:41–54`, covered by [Smith §§0,2](../T27/Smith.md).
