# Chief factors, rank-two amalgams and pushing up

Case numbers refer to Axiom Math, [*Selected Departures from Published Arguments*](https://cfsg.axiommath.ai/CFSG_errata.pdf) (28 October 2026). All source references are to [CFSG at `a41915e0ff87cecea74bdae2913db9b498a39c90`](https://github.com/AxiomMath/CFSG/tree/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG), with `.lean` understood.

## Case 41

**Adjoining the prescribed centralizer**

Use `SignalizerFunctorTheorem/McBride` as root for Cases 41–42. In the near-soluble induction of [T02 §6](../T02.md), take $|A|\ge p^3$, $X\in\widetilde{\mathcal M}$, $D=C_X(A)$ and a prescribed $Y$ from `Near/Defs` 88–105. For the $DA$-invariant terms of a nonsoluble chief factor $X_1/X_2$ of $X_1DA$ inside $X$, assume $X_2\cap D\le Y$. If $X_1\cap D\not\le Y$, the comparison in `Near/Sec3/Thm36` 170–203 gives $C_D(X_1/X_2)=Y$. The distinguished pair is **$(X_1Y,X_2Y)$**.

Indeed $[X_1,Y]\le X_2$ and centerlessness gives $X_1\cap Y\le X_2$. The enlarged section is the same chief factor and $X_2Y\cap D=Y$. If $xd\in X_1D$ centralizes the section, $x\in X_1$, $d\in D$, then $xX_2$ is $A$-fixed since $d$ is fixed and the section is centerless. Coprime fixed-point lifting puts $x$ in $X_2C_{X_1}(A)$, so $xd\in X_2Y$. This proves the required centralizer equality in `Near/Sec3/Thm36Aux2` 34–114, 152–292. The two joins in `Thm37` 51–67 take this enlarged pair. Outside the class admitting a pair inside $X$, only $X_1\cap D\le Y$ survives (`Thm36` 205–213), as used in `Thm310` 29–68, 129–153 for the new signalizer. All pairs, joins and lifts range over subgroups or elements of the same finite group.

## Case 42

**Overgroups of the smaller fixed subgroup**

For an order-$p$ automorphism $\phi$ in the near-simple setting put $C=C_X(\phi)$, $P=F(C)$ and $C_1/P=Z(C/P)$. Uniqueness of the maximal overgroup in `Models/Theorem28` 37–55 applies to $C$. The assertion needed for $C_1$ is that for a suitable prime $r\mid |X|$, $r\nmid |N_X(P)|$, every $y$ of order $r$ satisfies $\langle C_1,y\rangle=X$.

In $X=\mathrm{PSU}_3(2^p)$ we have $p\ge5$, $P\cong C_3^2$, $|N_X(P)|=72$ and $C_1$ contains $P$ and an involution. Take a prime $r\mid 2^p-1$. A proper overgroup $H$ of $C_1$ has a normal subgroup of order prime to six containing all elements of $H$ of order prime to six (`Models/UnitaryC1/Normal`, `exists_normal_coprime_six_of_overgroup`). If $H$ contains $y$ as above, coprime action of the soluble $C_1$ gives a nontrivial invariant abelian $r$-subgroup $V$ there. Generation by $C_V(u)$ for $u\in P^\#$ yields an element of order $r$ centralizing such a $u$, excluded by the unitary calculation in `Models/UnitaryC1` 139–188, 192–228.

In the other three models $C_1=C$. The four model arguments in `Models/Extra` 123–147 supply the prime used in `Near/Sec6/SummaryAux3` 23–45, 60–124, 173–229. One prime works across the relevant isomorphic components because the cyclic order-$p$ actors are Sylow in their automorphism groups. Conjugating the cyclic subgroups transports $C,P,C_1$ and the generation test. Primes are bounded by the initial component order and the maps are among the finite isomorphisms of [T02 §6](../T02.md).

## Case 55

**The linear rows of F.6.18**

In `Quasithin/Background` take the oriented Goldschmidt alternatives and their reverses (`F6F613` 630–632, `F6CatAssemblyMS` 237–300). The actual list is `F6SQTK` 180–187 and `F6Cat` 43–71. Write $D_m$ for a dihedral group of order $m$.

* With common Sylow $D_8$, row six admits $L_2(q)$ for $q=p^e$, $p$ prime, $e=1,2$, $q\equiv7,9\bmod16$. Besides $S_4,S_4$ it allows $D_{24},S_4$ when $q\equiv\pm1\bmod24$, including $q=23$. The latter restriction comes from Dickson applied to the first vertex (`F6CatAssemblyMS` 73–96).
* With common Sylow $C_2\times D_8$, the field cases keep $\mathrm P\Sigma\mathrm L_2(p^2)$ and first vertex $C_2\times S_4$. For the same second vertex the residues are $p\equiv3,5\bmod8$. For $S_3\times D_8$ they are $5,19\bmod24$, allowing $p=5$. In `F6CatAssemblyMS` 141–155 and `F6ResPSigmaL2` 456–506 the second embedding gives commuting linear elements of orders three and four. A semilinear reflection fixes the first and inverts the second. The residue test uses this field action.

The quotient images of both vertices and the common Sylow are finite marks. The field size is bounded by the translation subgroup as in [T19, Local §6](../T19/Local.md). The enlarged alternatives occur at `EmptyFaithful/S14610C4` 36–69, `H13/A5S1327f` 316–333 and `H13/KGFactF618Big` 10–23. Chapter 15 inspects both orientations (`EmptyFaithful/Insp9Top` 18–66, `Insp9Final` 15–18, `T1531InspTop` 119–200). Row six uses only the linear parameter and intersection order eight in its linear branch (`Insp9Cases3` 35–47). With intersection order sixteen, rows eight and nine pass the full semilinear group to `case9_psigma`, except that row eight treats $p=3$ by $S_6$ (`Insp9Cases11` 229–251, `Insp9Cases10` 191–208). In [T19, Sixteen §4](../T19/Sixteen.md) the required centralizer containment already contradicts the escaping subgroup before this inspection.

## Case 92

**Alternating covers in the symmetric case**

Cases 92–93 concern the local $C^*(G,T)$ theorem at `RankThree/PartOne/S12/FinalRemaining` 1268–1272. Use `CGT/PushingUpLit` as root. In `SYMB/IHInterface` 20–50, 122–156 the symmetric assertion for degree $2m+1\ge5$ uses the conclusions for smaller $|G'|$ with $G',T'\le\Gamma$. This is precisely the induction of [Pushing up §5](Pushing.md). In the cover argument for degree at least seven, one smaller block supplies order-three lifts $a,b$ of two overlapping three-cycles with **$(ab)^2\in[K,E]$**, $K=C_E(V)$, for the join $E$ of the blocks. This additional relation gives $K=[K,E]$ by `SYMB/Seven` 17–65 and `SevenSchur` 21–71.

For degree five let $E$ be the join of the three-point blocks and put $W=[V,E]$. If $K\not\le W$, `SYMB/FiveReduce` 27–51 produces a central involution $z$ outside $W$ with $e^2\in zW$ for every $e\in E$ mapping to an involution. The image of $B=\operatorname{Baum}(T)$ is generated by disjoint transpositions $s,t$. Write $w(P)$ for the number of elementary abelian subgroups of maximum order in $T$ with image $P$. They are also exactly the maximum ones in $B$. Let $D$ be generated by elements belonging to at least
$$
w(1)+w(\langle s\rangle)=w(1)+w(\langle t\rangle)
$$
such subgroups. Thus $D$ is characteristic in $B$.

Every element of $C_W(s)$ or $C_W(t)$ meets this threshold and the two spaces generate $W$. Outside the action kernel the counts are strictly smaller. For instance, for a lift $x$ of $s$ the two possible images of a maximum subgroup containing $x$ are $\langle s\rangle$ and $\langle s,t\rangle$. Restricting the image to $1$ and $\langle t\rangle$ respectively and adjoining its fixed subspace in $W$ gives injections. When the second family is nonempty, interchanging the transpositions produces a missed member by the square relation above. For image $st$ the count is at most $w(\langle s\rangle)$ and $w(1)>0$. See `SYMB/FiveBound` 33–108, `FiveNonSurj`, `exists_avoid`, and `FiveStrict` 20–124. Thus $W\le D\le\ker\phi$, where $\phi$ is the permutation map. Since $[\ker\phi,E]\le W$, both $E$ and $T$ normalize $D$. They generate $G$, contradicting $C^*(G,T)\ne G$ (`FiveMult` 18–71, `FiveRigid` 56–134). These counts require only the subgroup list of $T$ and its incidence relation. This proves the symmetric step under the stated induction hypothesis.

## Case 93

**The field of four elements**

In `BHS6/ThreeEightLinBlock` 37–73 the required equality is $[O_2(E),E]=O_2(E)$. The field of two elements has a separate alternating-three argument. For $q=2^n>4$ divide the perfect group $E$ by $[O_2(E),E]$, obtaining a central two-cover of $\mathrm{SL}_2(q)$ (`BHS6/ThreeEightSL2` 57–105, `RankThree/PartOne/KEXC/SL2Final` 10–14 from the source root). The commutator of root lifts is biadditive and invariant under simultaneous nonzero scalars, hence zero in this range. The kernel is the derived group of the lifted Sylow subgroup and vanishes. See `LocalAnalysis/ShultStronglyClosedTI/LinearCentralCover` 40–53, 125–188 from the source root.

For $q=4$ take the actual minimal parabolic $P'$ with Sylow subgroup $S=\operatorname{Baum}(T)$, $E=O^2(P')$, $Q=O_2(P')$, $U=[Q,E]$. Here $P'$ has characteristic two, no nontrivial characteristic subgroup of $S$ is normal in $P'$, and $[J(S),V]\ne1$. The stronger Campbell conclusion used at `BHS7/PushUpPerfectTwo` 16–51 and `CoverCampbell` 45–107 supplies $U\le Z(Q)$ and $\alpha\in\operatorname{Aut}(S)$ with
$$
 S=Q\alpha(U),\qquad \alpha(U)\cap Q=\alpha(U\cap Z(S)).
$$
Comparing centralizer orders under $\alpha$ gives $Q=U C_Q(\alpha(U))$. Thus $(S\cap E)/U$ is abelian, since $\alpha(U)$ is abelian and $[Q,E]=U$ (`CoverKey` 27–108, 122–185). Transfer from $E/U$ to this Sylow subgroup acts by its odd index on the central subgroup $(Q\cap E)/U$. As $E$ has no nontrivial two-group quotient, $Q\cap E=U$ (`CoverTransfer` 11–60 and `le_of_central_mod_of_commutative_mod_sylow`). Hence $O_2(E)=U$, identified with $[O_2(E),E]$ by `CoverCampbell` 86–107. Automorphisms and transfer products use permutations and cosets of the indicated finite groups. This excludes the obstruction locally while allowing the abstract cover $\mathrm{SL}_2(5)$.
