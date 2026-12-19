# Width and the two coupled inductions

In the last case of [binary recognition and TI subgroups](section.tex), the general Stroth and Smith assertions are used on auxiliary groups that need not be simple. They must be transferred **together**. Here is an order of proof, including the field comparisons in the recursive cases. Paths in §§1–3 below are relative to `CFSG/RankThree/GF2n/` at `a41915e0ff87cecea74bdae2913db9b498a39c90`.

## 1. The width on the TI side

Use the notation of `Stroth80/Defs` 43–55 and `Ctx` 14–20. Thus $Z$ is the original TI subgroup and $B$ a particular conjugate distinct from it in $Q$. Put $q=|Z|=2^f\ge4$. The width $k$ in this argument is given by
\[
                  |Q|=q^{2k+1}.
\]
Indeed `Tim79Defs` 17–28 gives commuting $D_i$ with common centre $Z$, isomorphic to $\mathrm{UT}_3(q)$ and generating $Q$. The multiplication map $\prod_i D_i/Z\to Q/Z$ is injective. If a product is central, commuting with an element of $D_j$ shows that its $j$th factor is central in $D_j$. This proves the formula and bounds the length of the witnessing list even though the definition only requires generation and pairwise commutation. Both $f,k$ are bounded by $|Q|$.

Here are the bounds on `Stroth80/Conclusion` 13–117 and `Smith81/Statement` 22–125, 168–195, indexed by the Smith case names.

| Condition | Restriction or forced parameter |
|---|---|
| D1 | $n=f$, $k=1$ |
| D2 | $k=2$ |
| D3, E1 | $k=4$ |
| E2 | $k=2m$, $m\ge2$ |
| E3, E4, E5 | $k=10,16,28$ respectively |
| E6, called VI by Stroth | $n=k$ |

In the last line the two `SectionAct` maps identify $V_i/Z$ with the additive group of $K^n$. They have the **same** group homomorphism, with natural and contragredient actions. Since $Q/Z$ is abelian and $V_1\cap V_2=Z$, $V_1V_2=Q$, comparison of orders gives $q^{2n}=q^{2k}$. In `Smith81/Bridge` 44–55 the other branch of `TypeE6` explicitly sets $n=2$. These bounds apply under negation and to every antecedent in `SmithConclusion`. For `QuotSat` use the actual coset table. In `IsProdOf` the groups can be replaced by the two specified matrix models, by composing the given isomorphisms. Keep the factor projections. The fields required have sizes $q,q^2,q^3$, with $q^3$ in D3. The auxiliary minus form retains the pair $b,c$ with $s^2+bs+c$ rootless. For `FrobClause` use one additive bijection on $Z$ simultaneously for every $m\in M$.

There is no claim that the cases are disjoint. At $m=2$, E2 implies E1 with the same sign and the same $t$. Both give rank four in `Smith81/Derivation` 85–99. The common order $q^9$ of the core in D3 does not identify the quotient or its action. At $m=3$ the six-dimensional orthogonal model admits a linear or unitary description, but E2 retains the sign of the actual form and gives rank five. The independent linear alternative VI is a test on the two section maps and their interchanging element. An isomorphism of an abstract factor cannot supply them.

## 2. What must be computed before the next order

For a bound $N$ list all group tables of order at most $N$ with all subgroup and element marks. On each row compute `StrothHyp`, `Ctx`, `StrothConclusion` and `RemCfg` by §1, including `SubConfig` in its specified quotient. The latter tests just the new hypotheses. Preserve three assertions through each order.

1. For every `Ctx` obtain `StrothConclusion` for the given $B$.
2. Given that conclusion, retain every clause of `SmithConclusion` for the same data, including the claims on $F^*(X)$ and outer automorphisms in cases to be discarded at the simple root.
3. For every `RemCfg` and $1\ne z\in Z$, each length-three commuting walk $x,z',w,y$ in $z^X$ has a common neighbor of $x,y$ in that class. The precise conditions allow coincidences (`Smith81/Bridge` 71–80). Store a vertex for each such walk.

Use `Stroth80/AssemblyOrder` 289 ff. for the first step, with both preceding results on strictly smaller groups. For the second and third see `Smith81/Bridge` 66–108, `Sec2Induction` 30–40 and `Sec2Stmt` 32–40. The third source assertion has the additional antecedent that the Smith theorem holds at all smaller orders. This is already verified in the prefix. A stored common neighbor therefore supplies the conditional assertion, and its production uses both smaller Smith assertions. A varying implication between unbounded theorems never enters the induction formula. Model tests in §1 have fixed parameters or the displayed bounds, including for the generalized Fitting subgroup when proper. Thus the prefix assertion has a positive witness test. For the odd transposition inputs the reduction to strict smaller sections in [Odd §1](Odd.md) still applies to every current row, since $Q\ne1$.

In particular `Stroth80/Sec12OrderBelow` 16–22 and `Smith81/ERecursion` 70–112 use
\[
                  Y=C_M(Z)/Q,\qquad |Y|\le |X|/|Q|<|X|.
\]
Recompute the normalizer of the new centre there. Choose a new opposite $B'$ by the failure of weak closure in the new core, and take both smaller answers with that same $B'$. This strict order drop holds before any identification of the new field. An induction solely on the numerical width would require proving the comparison of fields too early.

At width ten, `Stroth80/AssemblyOrder` 239–253 and `Sec12Omega6Order` 24–36 distinguish the two signs. In the plus subconfiguration the Smith input is precisely VI with $n=4$ on $Y$, including the failure of the quotient TI condition. It gives $F^*(Y)\simeq L_6(q')$ for the new central order $q'$, by `Tim81Stroth/Sec12Omega6PlusStepBBelow` 15–31, 45–58. The outer assertion would contradict simplicity on the root. Discarding this clause for nonsimple $Y$ would lose the required isomorphism. To see $q'=q$, `Tim81Stroth/Sec12Omega6PlusQ` 24–36, 47–93 takes the specified centre $Z_0$ with $|Z_0|=|Q|q$. The image of $R_t$ centralizes the centre of the new core. Indeed it is generated by that core and a perfect lift of the simple $\Omega_6^+(q)$ quotient. The core centralizes its centre and the perfect lift acts trivially through the soluble semilinear group of dimension one. Hence the new centre equals $Z_0/Q$ by the defining centre condition. Finally $hQ\mapsto hQ$ from $Y$ onto the image of $C_M(Z)$ in $M/Q$ carries $F^*(Y)$ to the required subgroup (`Sec12Omega6PlusStepBBelow` 59–69).

## 3. Widths sixteen and twenty-eight

Here the order drop in §2 makes available the smaller semilinear clause **before** choosing its case. In `Smith81/SubConfigWidth` 65–143 set $R=R_t$, $N=N_t$, $Q_1=N/Q$, $Z_1=Z(Q_1)$, $|Z_1|=2^g$, $|Q_1|=2^{gh}$ with $h=2k_1+1$. In E4 and E5 respectively put
\[
       (a,L,b)=(4,17,6),\ (6,33,10).
\]
Then $R/N\simeq\Omega_{2a}^+(2^f)$ and $gh=Lf$. The quotient acts faithfully on $Q_1/Z_1$ over the new field. Indeed $R/Q$ normalizes $Q_1$, centralizes $Z_1$ by the preceding perfect-quotient argument, and the action on the linear space has kernel $Q_1$ there (`SubConfigSetup` 180 ff.). Thus $2^{bf}-1$ divides $|\mathrm{GL}_{h-1}(2^g)|$. Here $f\ge2$ matters. A primitive prime for exponent $bf$ exists by [the integer estimate of T02 §6](../T02.md), since $bf\ge12$. Hence $bf\mid gj$ for some $1\le j<h$, giving $bh\mid Lj$. If $17\nmid h$ in E4, $\gcd(bh,L)=1$. If $11\nmid h$ in E5 this gcd is at most three. Both contradict $j<h$. Thus $17\mid h$ or $11\mid h$, respectively. This is the arithmetic test in `SubConfigArith` 142–170. In particular the exceptional exponent six is avoided. The calculation assumes no equality of the two fields.

Of the possibilities in §1 only E2, E4 and VI remain in the smaller group. In E2, $h=4m+1$ and the divisibilities give $m\ge4$ in the first case and $m\ge3$ in the second. In particular the plus factor here is simple, unlike the plus factor for $m=2$. By `SubConfigHolds` 100–135 the subgroup $S_1$ generated in the smaller local normalizes $R/Q$. Indeed it centralizes the image of $t$ in $Z_1$ and $R_t$ is unchanged by multiplying $t$ by a member of $Q$. Conversely $R/Q$ normalizes $S_1$. By simplicity, $R/N$ therefore centralizes $S_1/Q_1$ or is normal in it (`SubConfigDich` 49–77). The first possibility violates the centralizer test, also in VI where the allowed factor $2^g-1$ is odd.

In E2 the projection onto $\mathrm{SL}_2(2^g)$ cannot be faithful, since $g\le f$ or $g\le3f$, respectively, whereas $R/N$ has 2-part $2^{a(a-1)f}$. The other projection is onto the simple orthogonal factor by normality. Comparison of 2-parts gives
\[
                  \frac{m(m-1)}{4m+1}=\frac{a(a-1)}{L}.
\]
The left side strictly increases. In E4 this forces $m=4$, $g=f$ and plus sign by the distinct order factors $q^4\mp1$. In E5 the target lies strictly between the values at four and five.

One can exclude VI directly. Here $h=2n+1$, so $n\ge5$. The normal nonabelian simple subgroup must be the whole $\mathrm{SL}_n(2^g)$ by quasisimplicity (`SubConfigNorm` 192–252). Thus $n(n-1)/(2n+1)=2a(a-1)/L$ by the 2-parts. In E4, $n\ge8$ already gives too large a ratio. In E5, monotonicity gives $n=5$, $g=3f$. But
\[
 |\mathrm{SL}_5(q^3)|=q^{72}\prod_{i=2}^5(1-q^{-3i})>q^{72}/2,
 \qquad |\Omega_{12}^+(q)|<q^{66},
\]
a contradiction for $q\ge4$. The product estimate follows by subtracting the sum of the four omitted fractions from one.

Consequently E4 requires the smaller E2 plus case at $m=4$, and E5 requires the smaller E4 case ($h=33$, $g=f$). These are exactly the projections in `ERecursion` 144 ff. The corresponding widths $16\to8$ and $28\to16$ and the earlier $10\to4$ are consequences of the marked comparisons. The smaller answers are available by order independently of these decreases.

## 4. Distinguishing the two width-six uses

The extraspecial width $w$ has $|Z(Q)|=2$, so the preceding $q\ge4$ argument is never needed on that same core. In `CFSG/GF2Type/Smith1979/WidthSixKP` 43–71 the quotient $C_G(z)/F^*(C_G(z))$ maps to the faithful image on the twelve-space. Compose the inverse of the isomorphism from the image to the coset group with the supplied product identification. Keep the *six*-dimensional form on the orthogonal factor even when $\Omega_6^+(2)$ also has the name $L_4(2)$ or $\Omega_6^-(2)$ the name $U_4(2)$. The sign of this form chooses the ten-dimensional answer. The square form of the entire extraspecial module does not choose it. In the other viable branch lines 73–89 use the same $z$ and the inverse of the nonclosure conjugator after transporting $O_2=F^*$ to the ambient group.

At $w=5$ or $w\ge7$, [Wide §§1–3](Wide.md) stops at `LargeExtraspecial/S14Main` 672–678, before the subgroup induction at 706–708. In `S12InspUse` 33–42 the actual rank-two singular difference space in the image of $C_{Q_y}(x)$ gives reducibility or an excluded configuration. Hence a zero endpoint cubic is impossible there. This excludes odd $w$, and the exceptions at $w=6$ in [the binary paper](../../Binary/Binary.tex) cannot enter. No universal list at a fresh width or hypothesis about attainment of the local rank at three is required. For the separate maximal-rank branch, the binary paper itself treats $w=6$ with its extra rank hypotheses.

## 5. Maps at coincident names

For the model comparisons in §1 and §4 there are elementary realizations of the potentially ambiguous factors. The conventions are `CFSG/Open/StatedDefs` 42–68, with $\Omega$ the derived isometry group. Keep the quadratic form when changing coordinates.

For even $q\ge4$ the plus four-space is the determinant on $2$ by $2$ matrices. The action $X\mapsto AXB^{-1}$ of $\mathrm{SL}_2(q)^2$ is faithful since equality on all matrices forces $A=B$ scalar, hence trivial. For minus take the Hermitian matrices over $\mathbb F_{q^2}$ with determinant $xy+u^{q+1}$. The action of $\mathrm{SL}_2(q^2)$ is $X\mapsto AX\bar A^{\,t}$. The Hermitian matrices span all matrices over the larger field, as seen by taking two independent off-diagonal choices. Thus a kernel element is again scalar. In both cases the groups are perfect and the orders $q^2(q^2-1)^2$ and $q^2(q^4-1)$ give the two derived isometry groups. This argument in dimension four is only used for $q\ge4$.

For dimension six take the exterior square of the linear four-space with form
\[
 P(x)=x_{12}x_{34}+x_{13}x_{24}+x_{14}x_{23}.
\]
The exterior action scales $P$ by the determinant, by expansion of the six minors. Its kernel fixes every two-space and thus every line, hence acts on the original space by a scalar of square one. For the minus case extend to $\mathbb F_{q^2}$, in orthonormal coordinates, and take the fixed space of conjugation followed by exchange of complementary indices. This involution commutes with the special unitary action since the exchange matrix represents exterior multiplication into the volume line, and the exterior matrix is unitary. The fixed space spans over the larger field and the restricted form is the orthogonal sum of three norm planes, of minus type. The two images are perfect, with orders
\[
 q^6(q^2-1)(q^3\mp1)(q^4-1)=|\Omega_6^\pm(q)|.
\]
This works also at $q=2$. The order and perfectness facts here are the ordinary classical group calculations of [Classical](../T30/Classical.md). Match a specified minus plane by using $1,\alpha$ with $\alpha^2+b\alpha+c=0$ in the norm model, and complete to a hyperbolic basis on the remaining summand. All maps and conjugated subgroup marks now have finite graphs. This gives a change of named carrier, with no assumption that an arbitrarily chosen isomorphism fixes a given root subgroup or distinguishes the natural module from its dual.

This distinction also settles the negative small-group test in [the adjacent standard-type section](../T28/section.tex). At `CFSG/Assembly/GL83LocalCore` 93–104 first tabulate every preliminary pair $(D,K)$, then test **the whole $K$** against $A_6$ and $U_4(2)$. The latter in `GL83LieDefs` 71–92, 538–552 uses exactly the unitary matrices over the field of order four with parameter two and the same scalar quotient as `Open/StatedDefs`. It is also the minus six-space just constructed. A nontrivial central cover with that simple central quotient does not pass the test by virtue of its quotient. At three discard small pairs only if a nonsmall preliminary pair exists. In contrast `GL83LieDefs` 560–574 uses a marked simple **central quotient** for the actor condition, with one fixed isomorphism for all elements of $B$. Changing coordinates there requires transporting the two automorphism sets and the action through that same map. This preserves the universal actor test even when another model of the same order is available.
