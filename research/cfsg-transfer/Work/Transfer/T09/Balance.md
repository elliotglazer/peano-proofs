# The two sporadic actions and the extension test in §14

For [§14](../T06/section.tex) at `e784089` the two rank exclusions need $O(G)=1$ only. The exceptional abelian action test needs the absence of a normal elementary eight in the ambient Sylow group. Here are independent checks of the markings and calculations. Source ranges refer to CFSG at `a41915e0ff87cecea74bdae2913db9b498a39c90`. In §§1–2 short names are under `LocalAnalysis/ComponentClassification`, with `R` standing for `RankTwoSporadic`.

## 1. The subgroup and the two actions

`GrSLitL34Sec5SStdSplit` 22–33, 51–72 takes the actual pair $(b,J)$ with $J\le C_G(b)$ standard, $O(J)\le Z(J)$ and the label on $J/Z^*(J)$. If $x\in Z^*(J)$, commutation with $x$ defines a homomorphism $J\to O(J)$ since these commutators are central. Perfection gives $Z^*(J)=Z(J)$. Thus the identification descends by identity on representatives, leaving $b$, $J$ and $C_G(J)$ unchanged. This matters also in `GrSLitL34SuzStdOddZeroSuzStd` 40–72, where an auxiliary involution $c$ witnesses maximality but the returned element is $b$.

Put $A=J$, $K=C_G(A)$. The rank-at-least-two alternatives of `GrSLitL34SuzStdRank` 17–41 and `GrSLitL34Sec5SStdCentralizer` 103–128, 211–221 assume an elementary four in $K$. Simplicity gives $O(G)=1$ and nonnormality of $A$ since $K$ is even. The conclusion at these alternatives is contradiction. The separate cyclic and quaternion arguments still enter the assertion that every Sylow subgroup of $K$ at two has order two. In particular `GrSLitL34Sec5SStdONan` 190–217 uses odd $|Z(J)|$ and the **original** $b$ for the shear.

Use the notation $P\triangleleft W$ of [the pre-balance argument](Reading.md#two-exclusions-before-balance) for the inner and full automorphism groups. `RONan` 283–299 supplies the census with empty exception set. `RSuzCensusW` 15–46 supplies first the test for actions outside $P$, then the test with one exceptional conjugacy class. This first use gives HypII in `AS76bDefs` 19–30, 47–52 before the Sylow lemmas. The test restricts to $AE$ as in [§2](../T09.md) for a faithful elementary group $E$. In `AS76bSec3Config` 108–155, $T\in{\rm Syl}_2(K^g)$ normalizes $K$, and taking a Sylow of $KT$ through $T$ gives a $T$-invariant $R\in{\rm Syl}_2(K)$. Lemma 3.3(4) gives $|C_R(T)|=|T|=|R|$. Thus $R$ normalizes $A^g$ by tight embedding.

The census applies to **each** such crossing. For the action $\psi$ at $A$, set $F=\psi(T)$ and $M=\psi(K^g\cap N_G(A))$. Tightness makes $\psi$ injective on $T$ and $F\cap P$ is elementary Sylow in $M\cap P$. Lifts to $A$ of $C_P(\psi(t))$ commute with $t$ modulo $Z(A)$ for $1\ne t\in T$, so their commutators commute with $t$ and normalize $K^g$. Hence $[F,\langle C_P(v)':v\in F^\#\rangle]\le M\cap P$. Neither witness of `RDefs` 23–28 can occur. This disposes of O'Nan and forces the exceptional four $E_0$ up to conjugation for Suz.

There is a short way to use the double-cover test of `RSuzCover` 43–85 and `REndgame` 225–236. For $t\in T^\#$ the action is inner, so $t\in AK$. Modulo $A$ it centralizes the Sylow image of $R$ in $AK/A$, hence $t=ar$ with $a\in A,r\in R$. Then $a^2=1$ and $a$ induces the same nontrivial permutation as $t$. If $Z(A)$ were even, take **any** index-two subgroup $Z_0$ of this abelian center. The perfect $A/Z_0$ has center exactly $Z(A)/Z_0$ by centerlessness of $P$. Its map onto $P$ is induced by the very same $\psi$. The 42-fixed-point lift must square to the nonidentity central element, contradicting $a^2=1$. This avoids a separate upper bound on the two-part of the multiplier here.

In `REndgame` 372–728 keep two identifications. In the first conjugate the entire action so $\psi(T)=E_0$, then lift the marked witnesses $e_0,a_0,x_1,\ldots,x_8$ to $t,a,b_1,\ldots,b_8$ as in [Reading](Reading.md). Since $[T,T^a]$ dies both on $A/Z(A)$ and modulo $A$, it lies in $Z(A)$. These commutators have square one by inner action, so vanish. Then $u=tt^a\in A$ equals an odd power of the depth-three word in the $b_i$, since the discrepancy is central of odd order.

In the second action at $A^g$ put the image of $R$ at $E_0$. First commutators of the $b_i$ centralize $T$ and $R$, hence normalize $A^g$ and act in $C_W(E_0)$. Second commutators land in $C_P(E_0)$ since $W'\le P$. Thus $u$ acts in $C_P(E_0)'$. Yet $T^a$ centralizes $t$ and normalizes $A^g$. The commuting Sylows $T,T^a$ cannot belong to the same $K^g$, since $e_0^{a_0}\notin E_0$. Apply the census to $K^{ga}$ opposite $A^g$ using this second map. The image of $t^a$ fixes 42 letters, as does that of $u$ since $t\in K^g$. This is the forbidden action. The two maps need no common choice of conjugator.

## 2. Checking the 42-point test

I computed the following directly in the 1782-point permutations. Take `suzE0Text` from `RSuzData` 1485 and `suzEndText` from `RSuzEndData` 7. Read three hex digits per image, zero-based, multiplying rightmost first. The first two arrays generate $E_0$ and the first is $e_0$. Number the next thirteen arrays from zero as in `RSuzEndTests` 14–70. Array 0 is $a_0$, arrays 1–8 are the leaves, arrays 9–10 generate $L$, and 11 is $\sigma$. The following provides the end test independently of the choice of the auxiliary Sylow subgroup in `RSuzEndK` 35–43.

* Use `Sporadic/SuzOddCore/Arrays` 46–65 and the three files `suz-small-chain.txt`, `SuzG1-p1782B0.m1`, `SuzG1-p1782B0.m2` in `Certificates/Data/CFSGNative/SuzOddCore`. The two original permutations are the first two strong generators and the ten signed products `smallDerivs` reproduce the others. Use the base $(0,1,2,3,4,8)$ and at each stage use the generators fixing its preceding entries. Breadth-first orbits have sizes $1782,416,100,63,32,3$. For representatives $p_i$ carrying the current point to $i$, reducing $p_{si}^{-1}s p_i$ at subsequent levels for every available generator $s$ and orbit point $i$ gives identity in all $21384,4160,800,378,128,3$ tests. Thus the chain is complete. All fifteen arrays sift to identity.
* The three nonidentity members of $E_0$ fix the same 42 letters. The conjugate four commutes with $E_0$ and $e_0^{a_0}\notin E_0$. The leaves centralize $E_0$. Taking successive adjacent commutators $xyx^{-1}y^{-1}$ gives $e_0 e_0^{a_0}$, which fixes **54** letters in this first action.
* To bound $C_P(e_0)$, among images of the first two base points exactly 672 ordered pairs have both entries fixed by $e_0$, by the first two transversals. Choose a representative $p$ sending them to $(1392,1592)$. Of the $100\cdot63\cdot32\cdot3$ products on the remaining levels exactly 240 commute with $p^{-1}e_0p$, testing equality on the base. Thus $|C_P(e_0)|\le672\cdot240=161280$. Since $\sigma$ centralizes $e_0$ but moves the other generator, $|C_P(E_0)|\le80640$.
* Both generators of $L$ centralize $E_0$. Closing the base tuple under them gives 20160 images. Applying the corresponding words also to the three translates of the tuple by $E_0^\#$ gives 80640 different tuples altogether. Hence $C_P(E_0)=E_0\times L$ and $|L|=20160$. Testing the 20160 words by squaring on the base gives 315 nonidentity involutions. Conjugating by the two generators gives one orbit of length 315 with 54 fixed letters per involution. This excludes 42 throughout $C_P(E_0)'\le L$.

The automorphism censuses and double-cover assertion in §1 remain ordinary fixed inputs, as do the tight embedding lemmas. Neither the permutation calculation nor the ambient lifting uses the centralizer bound that assumes balance.

## 3. The extension equations over the group of order 128

Here use [Four F2–F3](../T06/Four.md) and `LocalAnalysis/LargeEvenClassification/C8FourAmbientConditions` 105–129, `C8FourCover` 56–216, 220–300. Let $A=C_8\times C_4$ be maximal abelian normal in the Sylow group $S$ with no normal elementary eight. Then $C_S(A)=A$, since otherwise $C_S(A)/A$ meets the center of $S/A$ nontrivially and adjoining a lift enlarges $A$. Write $H=S/A$ as its action group and $Q$ for the image of the given $U\le S$. Use the matrix $\left(\begin{smallmatrix}a&2b\\c&d\end{smallmatrix}\right)$, with odd diagonal and first row modulo eight, second modulo four. Its code is $16(a-1)+8b+2c+(d-1)/2$, with $b,c$ reduced modulo four.

Suppose $g\in Z(H)$ is an involution with $\ker(1+g)=A[2]$. No lift can square into $(1+g)A$. Otherwise adjust to an involution $x$ in that coset. All its conjugates lie in $xA[2]$, since $(xa)^2=(1+g)a$ in additive notation on $A$. Also $x$ centralizes $A[2]$, yielding a normal elementary eight. For the 128 codes of F3 the involutions with this kernel all have $(1+g)A=2A$. Their nonzero fixed-vector reductions modulo $2A$ are

| Codes | Reductions |
|---|---|
| $4,64,68$ | $(0,1)$ |
| $16$ | $(1,0)$ |
| $80$ | $(1,1)$ |
| $20,84$ | none |

This excludes the last row from the center. The scalar $\delta=64$ is central if present. If $\nu=4$ is central too, take lifts $x,y$ of $\delta,\nu$. Their squares both have parity $(0,1)$. Since $\nu$ fixes $x^2$, writing $yxy^{-1}=xw$ gives $w\in A[2]$. Thus $(xy)^2$ has zero parity, impossible for code $68$.

If $\delta\in H$, adjust its lift $x$ to have square $(0,1)$ using $(1+\delta)A=2A$. With left action and $s$ lifting $h$, write $sxs^{-1}=xw_s$. Then
$$
 w_{st}=w_s+h w_t,\qquad (1+\delta)w_s=(2b_h,d_h-1).
$$
The long coordinate is $3b_h\bmod4$ since $6w_{s,1}=2b_h\bmod8$. The short coordinate $q_h$ depends only on $h$ because the short coordinate of $(\delta-1)A$ vanishes. It satisfies
$$
 q_1=q_\delta=0,\qquad 1+2q_h=d_h\bmod4,\qquad
 q_{hk}=q_h+3c_h b_k+d_hq_k\bmod4 .
$$
Writing $1+2q_h=d_h+4u_h\bmod8$ gives precisely the bit in F3, since $2c_h(3b_k\bmod4)$ and $10c_h(3b_k\bmod4)$ agree modulo eight. The action on the long coordinate is essential here.

I verified the count independently by the following group test. Form the 256 pairs $(h,q)$ over the **full** automorphism group with $1+2q=d_h\bmod4$, multiplying by the last equation. Associativity follows since the short coordinate difference on a triple with last entry $(l,s)$ is $c_h b_k(3(1-d_l)+2s)=0\bmod4$. Both translations are bijective, since $d_h$ is odd and multiplication on the first coordinate is a group operation. The kernel is generated by the central $j=(1,2)$. For $\delta\in H$ write $V$ for the inverse image of $H$. Compatibility is equivalent to
$$
 j\notin \langle (\delta,0),v^2\ (v\in V)\rangle .
$$
Indeed a section with the required normalization has image an index-two subgroup containing $(\delta,0)$ and avoiding $j$. Conversely such a subgroup exists by separation in the elementary abelian quotient by squares and projects bijectively onto $H$.

Starting at the identity, close each recorded subgroup with every additional generator, skipping repeats in the same coset. The counts in order $2^i$ for $0\le i\le 7$ are $1,47,251,355,179,55,7,1$. Counting maximal subgroups as $2^{d(Q)}-1$ gives counts $1,87,452,313,42,1$ by generator rank. The norm, pair and extension filters reject $161,62,141$ successively, leaving $532$. Testing all inclusions $Q\le H$ gives $532,2779,2424,407,11$ pairs by rank and none higher. At rank three $Q\cap Z(H)$ always contains a code with a nonzero reduction above, and at rank four it contains codes for two different reductions.

Each restriction matters. The following action groups pass the other two tests but fail this conclusion if the indicated filter is dropped. Entries are generating codes.

| Omitted | $H$ | $Q$ | $d(Q)$ |
|---|---|---|---|
| Norm | $1,20,32$ | $H$ | 3 |
| Pair | $1,4,32,64$ | $H$ | 4 |
| Extension | $3,4,9$ | $3,4,33$ | 3 |

For actual $U$ take lifts **in $U$** of the qualifying codes. Their squares lie in $U\cap A$ and have the prescribed nonzero reductions by the ambient obstruction. Independence modulo $2A$ implies independence modulo $2(U\cap A)$. These squares die modulo $\Phi(U)$, so the kernel contributes at most $4-d(Q)$ dimensions at ranks three and four, and at most two otherwise. This is exactly `C8FourExtension` 155–208. Every enumeration above is over fixed finite tables. In varying $S$ one only chooses lifts and takes subgroup and quotient operations. In particular no absence of a normal eight in $U$ was assumed.
