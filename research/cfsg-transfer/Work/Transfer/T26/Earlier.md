# The section 8 inputs before 19.30

In [the common end of the uniqueness argument](section.tex), use 8.2, **full 8.69** and 8.80 before 16.69 at rank three. The later call with 19.30 and TI of $\langle(\Omega_1 Z(T))^M\rangle$ needs only the normalizer consequence of 8.69. The earlier proof cannot assume those later hypotheses. Here $D$ denotes `LocalAnalysis/UniquenessCase`, $S=D$/`PartOne/Section8` and $P=D$/`PartTwo` at `a41915e0ff87cecea74bdae2913db9b498a39c90`.

## The marked group

Fix a nonabelian simple $G$ with the strict smaller-order prefix, $\mathcal T(G)$ and $e(G)=3$. Work on the negative catalogue branch with rank-three uniqueness, AGL C and the priority setup of [rank three](../T21/section.tex). Use $P$/`DataThree` 14–27, 74–90 with all three prime classes. The inputs of [Final §§1–3](../T21/Final.md) are already available. Indeed $D$/`PartOne/Theorem82E3/R82Setup` 71–86 gives 8.2 with these hypotheses. At `ExitsAssembly` 287–291, $P$/`SixThirtyNine` 15–24 and `SixThirtyNineClause` 15–21, the TI test uses **this** $G$ and maximal local $M$, with a maximal normal elementary abelian $2$-subgroup. Apply [the TI proposition](../T27/section.tex) under the strict prefix. No assumption about TI of the later core is involved. Then $P$/`R869Three` 50–118 gives 8.69 using 8.2 at 106–114.

In 8.69 uniqueness is among **all maximal proper subgroups** ($D$/`UC22Defs` 54–67, `UCFront08` 80–83). In $S$/`Eight56Spine` 94–103 minimize the order of the supplement $X$ with $XO_2(L)=L$. A contrary overgroup $H$ is proper. In `Eight69R878` 314–351, 390–405, $Q$ is Sylow at three in $H\cap M$ and also in $H$. Thus $r_3(H)\le r_3(M)\le3$ here. The 3.35 argument is on $H$ with $X,Q\cap X$ marked. Its strong induction (`Eight7xK335HMain` 810–837) may use all tables up to $|H|$, each with its own marks. Every simple section has order at most $|H|\le |G|/2$. The prefix therefore supplies the K-group hypotheses even for unrelated tables, with no catalogue test on $G$. The rank split at 827 is the elementary **three-rank** of the auxiliary table.

## The equality in 8.85

Take $L\in\mathcal C(M)$ with $L/O_2(L)$ on `List880`, $M$ not strongly $3$-embedded and $R\in{\rm Syl}_3(M)$. In $S$/`Eight8xK85` 567–631, in the case $L/O_2(L)\not\simeq J_2$, choose a prime of $\sigma(M)$ outside the centralizer-rank exception, using the second prime in the unitary case at 575–582. The centralizer-rank tests and 7.6 put the first cores of the elementary nines in $R\cap L$ inside $M$. Each order-three subgroup there lies in such a nine. Apply 6.3 at those nines as in 612–618. The resulting first-core containment contradicts 8.56 with the indicated exclusion. The surviving 8.85 conclusion is
$$
 L/O_2(L)\simeq J_2,\qquad \sigma(M)=\{5\},\qquad e(G)=3 .
$$
Indeed $r_5(L)=2$ in the $J_2$ case by the Sylow lift through the $2$-core. By 8.83, $r_5(M)-1\le r_5(L)$, whereas $5\in\sigma(M)$ gives $r_5(M)\ge4$ at large rank. This is the contradiction at `Eight8xK85` 552–565, **on the same table** ($P$/`SlotsFourSection8` 249–274, $S$/`Eight56Spine` 255–261). There is no call to the rank-three classification.

At rank three retain the survivor. In fact $5\in\sigma(M)$ forces the selected prime set of `Open/RankThreeDefs` 19–24 to be $\{5\}$. Since $M$ contains a nontrivial perfect subgroup, the soluble alternative B is impossible and the witness gives $\Gamma_1$ containment at five. Keep $R$ at three. By $P$/`R880SpineThree` 385–448, 463–480 and $S$/`Eight56Spine` 142–185, 235–253, 8.89 gives $R\le L$ and 8.88 gives uniqueness for $Z(R)$ among conjugates of $M$ (`LocalAnalysis/RankThreeUC/Basic` 41–43). By 8.81 and 8.56, $\Gamma_1(R)\le M$ would give strong $3$-embedding or the excluded linear-three type for $J_2$. Retain also the solubility of the subgroup acting trivially on $L/O_2(L)$ from 8.90. These are the full outputs in $D$/`UCFront08` 85–95.

The apparent call in 8.90 to a section list at $e\le3$ can be eliminated. In $S$/`Eight90Main` 137–174, 191–199 the parameter `hSLB` goes only to 5(d)(7) and 5(e)(2). Expand those arguments.

* `Eight90T7Uc410` 88–124 does not use that parameter. It applies 4.10 to a maximal $2$-local $N<G$ with $\max_{p\text{ odd prime}}r_p(N)\le3$, keeping the perfect residual in the intersection with the marked Suzuki subgroup and the Sylow normalizer bound. The K-group input is on $N$.
* `Eight90E2` 114–126 discards the parameter. The group in the zero-core test is $N_G(Y)$ with $|Y|=3$, proper by simplicity (18–35, 75–94). For nontrivial core take that core itself. In particular no conclusion about $G$ follows merely from its having even rank three.

Finally $P$/`SlotsThreeAssembly` 312–322, 348–350, 377–382, 449–476 uses 8.69 in 11.9, 8.2 and 8.80 in 15.3, then all three in 16.8 on the way to 16.69. Keep them also at `SlotsEighteenTwentyFourLoc` 1067–1089 and `SlotsSectionNineteenLoc` 690–719, 1076–1077. Only after 19.30 and 22.19 use `S23HeadsThree` 57–93 with 8.2, 8.69N and the two additional 21.14 cases as in [§17](../T26.md).
