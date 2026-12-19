# Second reading of the rank-three core argument

**Scope.** In row III of the paper, assume simultaneous catalogue
answers on every strictly smaller simple table. Keep $G$ fixed,
including its negative answer $\neg C(G)$ when deriving a
contradiction. The two implications of [T21](../T21.md) are valid
with these restrictions and the shared transfers cited there.
This note supplies the stronger three-embedding input needed in
both of them and checks the changes of domain and witnesses at the
two ends of the argument. It does not infer a transfer from proof
assistant soundness.

Use [the pinned source](https://github.com/AxiomMath/CFSG/tree/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG)
and the revisions of [Coverage](../../../Transfer/Coverage.md).
All source paths omit `CFSG/` and `.lean`. Put
$R=$ `LocalAnalysis/RankThreeTheoremC/`,
$V=$ `LocalAnalysis/RankThreeUC/`,
$U=$ `LocalAnalysis/UniquenessCase/`,
$Y=$ `Yardstones/Mdac756b924db/` and
$Z=$ `Yardstones/Me2c15c2c995a/`.

## 1. Output and selector checks

At `Assembly/RankThreeEven` 2734–2771 the input for the first
outcome is the existence of **some** prime $q>3$ with local rank
three. Under $e(G)=3$, `Assembly/RankThreeEvenDefs` 24–37 gives
exactly the following alternatives.

| Positive rank-three tests | Selected primes |
|---|---|
| At least one prime above five | Every such prime above five |
| No such prime, rank three at five | Five alone |
| Neither | Three alone |

An odd prime of positive local rank divides $|G|$. In the last
row the rank-three maximum must be attained since there are
only finitely many primes up to $|G|$. Thus the hypothesis
$\rho_q<3$ for every prime $q>3$ holds exactly in that row.

In either of the first two rows [T22](../T22.md) supplies a model
or locality for **each** Sylow at **each** selected prime. A model
is handled by [T24](../T24.md) at this same $G$. In the last row
[T23](../T23.md) gives locality for each Sylow at three under
$\neg C(G)$, with no use of 4.33. Thus the same antecedent of
$R$`Basic` 16–24 is obtained. A counterexample at $G$ says
nothing about the catalogue of a proper subgroup. The additional
negative Blueprint answer used at $Z$`Assembly` 303–306 follows
from [T30](../T30.md) on this nonabelian simple $G$. It suffices
there to omit the positive branch. The stronger source exclusion
of all catalogue groups satisfying uniqueness is not required.

In `Open/GeneratedCore` 11–17 denote the second join at $k=2$
by $A(P)$ and the first by $\Gamma_2(P)$. If $p$ is selected then
$r_p(P)\ge3$ by Sylow conjugacy. Thus $N_G(P)\le A(P)$ by taking
$X=P$. In particular a maximal 2-local $M$ over $A(P)$ contains
$P$, and both ranks are now exactly three. The inequality
$A(P)\le\Gamma_2(P)$ goes in just one useful direction here.
After obtaining a uniqueness witness at one $P$ for each $p$,
conjugating the witness to any other Sylow at that prime gives
locality again. This is $V$`CoreWitness` 81–88. In the other
direction preuniqueness has to prove containment of the full
$\Gamma_2(P)$.

## 2. The full strong-three input

Write $D=$ `LocalAnalysis/AGLEmbeddingD2/McLaughlin/TightPairAndPureRank/`,
$F=$ `HardMathSupport/RichardWeiss/RecognitionPresentation/StrongThree/`
and $B=$ `LocalAnalysis/AGLEmbedding/KFactProofs/` in this section.

**Statement.** $R$`KFactProofs/StrongThree` 81–120 and
$U$`PartTwo/S23HeadsThree` 36–45, 76–86 require
$F$`Gls3Plus` 14–64. Let $X$ be any finite K-group, $K$ a
nonabelian simple normal subgroup with $C_X(K)=1$, $P$ Sylow
at three of rank at least two. Put $Q=P\cap K$ and
$$
 D_X=\langle N_X(V)\mid 1\ne V\le P\rangle,\qquad
 D_K=\langle N_K(V)\mid 1\ne V\le Q\rangle .
$$
Suppose $D_X<X$. Then $D_K$ is maximal proper in $K$, and
one of the seven rows below holds with the indicated data. This is
strictly more than the conclusion in [T23 §4](../T23.md), which
only needs to exclude a simple subgroup of a proper centralizer.
In particular there is no hypothesis $e(X)\le3$ here.

**Preliminary argument.** $P\le D_X$. For every nontrivial
3-subgroup of $D_X$ its full normalizer is in $D_X$ by Sylow
conjugacy inside $D_X$. This implies strong 3-embedding. Indeed
if $D_X\cap D_X^x$ has Sylow 3-subgroup $S\ne1$, then $N_X(S)$
lies in both groups. If $S$ were not Sylow in either, normalizer
growth in a larger 3-group there would give a contradiction.
Now Sylow conjugacy in the two groups gives $x\in D_X$ using
$N_X(P)\le D_X$. If $Q\ne1$, the Frattini argument gives
$X=K N_X(Q)=K D_X$, so $K\nleq D_X$ and $D_K\le K\cap D_X<K$.

**Generation cases.** The given K-group data identify $K$ with
a catalogue entry. Conjugation embeds $X$ into its automorphism
group, taking $K$ exactly to the inner group. Alternating degree
at least seven is excluded by $D$`Gls3PlusAlt` 102–328, and
in Lie type of characteristic three and relative rank at least
two the minimal parabolics give $D_K=K$ as in [T23 §4](../T23.md).
In other characteristic, first deal with $Q=1$. The order
calculation in $D$`Gls3PlusLieOffChar` 141–173 leaves only
a Suzuki model. There $X/K$ embeds in a cyclic outer group. A
plane in $P$ would embed there too. Thus $Q\ne1$ in all the
remaining Lie cases. For a nonexceptional label choose any plane
$E\le P$. Apply [the plane theorem](../T28/Seitz.md) to its
faithful image in $\operatorname{Aut}K$. This gives
$$
               K=\langle C_K(a)\mid 1\ne a\in E\rangle\le D_X,
$$
impossible. This proof needs neither a plane in $Q$ nor the
stronger statement that the witness plane necessarily acts by
inner automorphisms. The four exceptions $U_4(2),B_3(2),B_4(2)$
and the Tits group use the fixed tests of
`LieType/SeitzGeneration/ConsumerEx` 86–119 and
$D$`Gls3PlusLieOffChar` 20–49, 195–207. Each is a calculation
on a fixed model and its automorphism table. The other two Lie
exceptions are among the rows below.

**Defining characteristic, relative rank one.** Put $J=N_K(Q)$.
The point stabilizer calculations in
$F$`RankOneA1Case` 13–85, $D$`Gls3PlusU3` 25–142 and
$D$`Gls3PlusReeG2` 24–118 give a TI Sylow $Q$, cyclic torus
supplement to $Q$ in $J$, $J$ maximal in $K$ and
$[K:J]=|Q|+1$. Hence $D_K=K\cap D_X=J$.
The index check $F$`RankOneIndex` 59 ff. admits a short proof.
There are $|Q|+1$ left cosets of $D_X$ in $X$ by the Frattini
argument. On the cosets other than $D_X$ the group $P$ acts freely
by strong embedding. Hence $|P|\mid |Q|$, so $P=Q$ and
$3\nmid[X:K]$. This uses only the given permutation table.
The three remaining data rows are as follows.

| $K$ | Sylow data retained |
|---|---|
| $L_2(q)$, $q=3^f$ | $Q$ elementary of order $q$ |
| $U_3(q)$, $q=3^f$ | $Q$ nonabelian of order $q^3$ with an elementary subgroup of order $q^2$ |
| $ {}^2G_2(3^{2m+1})$ | $Q$ has an elementary subgroup of order $3^{2m+1}$ |

These are the actual subgroup calculations in the three citations,
on the marked Sylow after conjugation. For example in the unitary
case the center and a line over the small field in the upper
root coordinates give the elementary subgroup. The unitary
coordinate field has order $q^2$. All coordinates and their
Frobenius maps use the degree supplied by the index. No order on
a proper cover has been substituted for an order in $K$.

**Fixed possibilities.** For fixed $K$, every extension $X$
in this statement is represented by a subgroup of the fixed
$\operatorname{Aut}K$ containing the inner subgroup. This preserves
$[X:K]$, all the Sylow data and the marked joins. Thus the
following citations of finite group calculations give closed
table assertions, including the action of the supplement. They
are used at the indicated label with its supplied isomorphism.
The automorphism group orders exclude $A_5$ and $J_1$.

| $K$ | Data, in addition to maximality of $D_K=N_K(Q)$ | Source |
|---|---|---|
| $L_2(8)$ | $[X:K]=3$, $Q$ cyclic of order nine, $D_K$ dihedral of order 18, $P$ nonabelian of order 27 | $D$`Gls3PlusL28` 176–378 |
| $A_6$ | $3\nmid[X:K]$, $Q$ a plane, $D_K$ stabilizes the unordered partition into triples and is the join of $Q$ and a cyclic irreducible supplement | $F$`FamilySix` 681–705 |
| $L_3(4)$ | $\lvert K\rvert=20160$, $[X:K]$ a power of two, $Q$ a plane with an irreducible quaternion complement of order eight in $D_K$ | $D$`Gls3PlusL34` 33–276 |
| $M_{11}$ | $X=K$, $Q$ a plane, supplement of order 16 acting faithfully and irreducibly, generated by $a,b$ of orders eight and two with $bab^{-1}=a^3$ | $F$`SporadicM11` 142–229 |

In the $A_6$ row the stabilizer description is equality. The
line and irreducibility tests are over the four order-three
subgroups of a plane. The power-of-two exponent in the third
row is bounded by $\lvert X\rvert$.

**The remaining sporadics.** Use $D$`Gls3PlusSporadic` 44–146
and [T29](../T29.md) for the finite marked carriers. Here the
Baby Monster and Monster must also be excluded. The following
direct argument explains the generation tests on these two
carriers. It also explains why a negative catalogue hypothesis
on the initial group cannot be the reason for their exclusion.

For the Baby Monster use the eleven marked involutions $t_i$ of
$B$`BCoxeterB` 16–48 and T29 §6. The edges $(0,1),(6,7)$
give commuting elements $t_0t_1,t_6t_7$ of order three. Each
$t_i$ either inverts or centralizes at least one of them by
$B$`BThreeTc` 107–125. For the Monster, use the marked
$Y_{443}$ extension from T29 §3, with involutions $x_i$,
$0\le i<12$. The derived group is generated by $x_0x_i$,
since they are in it and every even word is a product of
them and their inverses. Indeed all letters have the same
abelian image by the connected odd bonds, so every $x_0x_i$
is in the derived group, and a commutator word is even.
The products on edges $(3,4),(7,8),(10,11)$ are pairwise
commuting elements of order three. Each $x_i$ inverts or
centralizes at least two of them, and $x_0$ centralizes all
three. These are $B$`ONanMonsterThreeY` 30–76, 158–210,
236–252, 278–283 and $B$`ONanMonsterThreeIdent` 14–27.
In both diagrams the products on edges are nonidentity.
Equality of adjacent letters would propagate across the
connected tree, since at the next edge the product has order
dividing both two and three. This would leave a group
generated by one involution, impossible here.

In each case conjugate the commuting triple or pair into $Q$.
Every generator, conjugated by that **same** element, normalizes
one of its cyclic groups of order three, so lies in $D_K$.
Thus $D_K=K$, a contradiction. The generator argument uses
a fixed list and finite multiplication only. The identification
of the derived group retains the prescribed involutions in
the extension. An unmarked table size would be insufficient.

**Passage to the two consumers.** In
$F$`AutomizerMain` 42–124 and $F$`Transfer` 16–83 the
strongly 3-embedded subgroup $N_0<N$ has rank two. The core
$B_0$ of $N_0$ is a $3'$-group. The quotient carries strong
embedding by preimages and is injective on a Sylow 3-subgroup
$R$ in $N_0$. In particular the elementary rank on that
Sylow remains exactly two. For any element normalizing
$\bar R$ downstairs, strong embedding puts it in $\bar N_0$.
Lift to $g\in N_0$. Inside $B_0R$ the Sylows $R,R^g$ are
conjugate, and the conjugator can be chosen in $B_0$ by
removing its $R$ factor on the appropriate side. Correcting
$g$ gives an element of $N_0\cap N_N(R)$ with the very
same quotient image. Thus the normalizer action downstairs
lifts, including irreducibility and transitivity.

The core-free reduction $F$`Core` 15–233 supplies the
normal simple self-centralizing $K$ and the preceding
statement applies. In particular, for the odd-index
automizer argument, $N_0/B_0$ meets $K$ in $D_K$ by
maximality and core-freeness. Hence its index is
$[K:D_K]$, by $N_X(Q)\le D_X$. The three rank-one
indices are even. The fixed indices for $L_2(8),A_6,
L_3(4),M_{11}$ are $28,10,280,55$ respectively. In the
last case the element of order eight acts transitively on
the eight nonzero vectors. Its fourth power is $-1$, since a
faithful element of order eight in $GL_2(3)$ has a primitive
eighth root as an eigenvalue and hence its Frobenius mate
as the other. For the abelian-Sylow assertion without odd
index use the irreducible supplements above and the
rank-one calculation in $F$`AutoX`.

More explicitly, an abelian Sylow of rank two rules out
$U_3(q)$ and $L_2(8)$ by noncommutativity, and the large
elementary subgroup excludes Ree and $L_2(q)$ at valid
indices by $F$`AutoX` 29–48, 96–114. The small $q=9$
linear case is indexed as $A_6$, with the partition action
above. The three remaining rows all have $P=Q$ and the
claimed irreducible action.

For the other consumer $U$`UC7P3ThreeKIB` 26–108, the
additional premise $O_{3'}(X)=1$ belongs to that consumer,
not to the seven-row statement. At 45–59 the generalized
Fitting group supplies $K$, a Sylow of $X$ in the given
strongly embedded subgroup supplies $P$, and its rank and
proper generated core are checked there. The assertions
about the overgroup of $Q$ use the actual $D_K$ including
its maximality. Thus lines 61–108 can use all seven rows.
For the separate small-case cover calculation use
[T21, Final §1](../T21/Final.md) and [T26 §14](../T26.md).
No strengthening of the ambient rank assumption is needed.

## 3. Preuniqueness

### The early D1 argument

At $Y$`FrontierPrintBlockCExtremal` 1501–1518 the result denoted
11.20 is an input to D1. Lines 1757–1761 already **have D1**
before projecting the residue list used by $Y$`Assembly`
1383–1404. Accordingly keep D1 rather than rebuild it from the
list. In the proof at 1522–1732, the local name `hD2` at 1534
denotes the exclusion of a subnormal block on the original
table. It is available from [PushingUp](../T21/PushingUp.md)
without D1 or the later conditional D2. The local factorization
at 1559–1561 likewise has the BHS local input of
[Modules §2](../T21/Modules.md). In particular no application of
8.13 through uniqueness is hidden in that argument.

Here are the checks on witnesses in 11.20 and at 8.13.

* At $Y$`FrontierPrintBlockCExtremal` 1733–1755 keep $p,P,M,R$
  when changing the competing local. In $R$`AGLHyp111E16`
  123–145, 164–224, each ascent strictly increases the order
  of the marked quotient subgroup, at most $|G|$. In particular
  the first ascent from the $A_6$ row cannot end on another
  $A_6$ row, since the first order is 360. Preserve the list
  and involvement conditions at that step. The conclusion
  has $p=3$. In the $L_3(4)$ row, $R$ gives the lower bound
  three on the intersection rank and $e(G)=3$ the upper
  bound. In the other row the maximal local supplied by
  $R$`AGLHyp111ElevenTwentySeven` 670–766 has its **own**
  quotient and component. Call the output local $H_0$ in
  either case. It differs from $M$.
* The mark for 9.12 is a component of $H_0/O_{3'}(H_0)$.
  The 8.13 argument requires a perfect subnormal subgroup
  of $H_0$ with quotient $L_3(4)$ modulo **its own** 2-core.
  The change of kernel is exactly $R$`AGL81NineTwelveLThreeFourOf`
  26–120, [Inputs §1.4](../T21/Inputs.md). It cannot be made
  merely by taking the full inverse image. In particular the
  noncentral branch uses K data at $H_0<G$, and the central
  branch removes a $3'$-part of a multiplier after removing
  the 2-core.
* At $R$`D1CaseOne3AEightThirteenR3` 55–106, 114–124,
  take an elementary $A\le H_0\cap M$ of order 27. There is
  no requirement that $A$ lie in the original $P$. A Sylow
  of $M$ over $A$ is $P^m$ for some $m\in M$ since $P\le M$.
  For every $B\le A$ of rank at least two we have
  $A\le C_{P^m}(B)$ and hence
  $N_G(B)\le A(P^m)=A(P)^m\le M$. The join here is
  $\Gamma_2(A)$, the Part II $\Gamma_0(A)$ on this elementary
  group. Membership in the local $H_0$ gives the other
  elementary-group test. Now $3\in\Sigma$ implies the
  universal strict bound for larger primes by §1. Thus
  [T23 §7](../T23.md) applies on **this very $G$** with its
  negative answer. It gives 20.12 with 23.6 and contradicts
  $H_0\ne M$. Neither a smaller negative answer nor a model
  exclusion on a positive branch is required.

### From D1 to the universal intersection test

At $R$`RefinedAssemblyCond` 50–82, D2 is conditional, whereas
the full core assertion $U_0$ is proved separately at 56–76.
The latter requires varying the Sylow and the containing
local together. For fixed $p$ maximize
$$
 (n+1)|N_P(D)|+n-|D|,\qquad n=|G|,
$$
over the escaping triples of $R$`FullCoreReduction`
14–30, 48–122. The score is at most $n^2+2n$. A subgroup
$X<D$ of rank at least two normalized by $N_G(D)$ would
still escape, with $N_P(D)\le N_P(X)$ and smaller last
subgroup, impossible. Also $r_p(DC_P(D))=2$ by the weak
core test. If $N_P(D)$ has rank at least three and is not
Sylow in $N_G(D)$, take $N_P(D)<S\le N_G(D)$ a $p$-group,
then $S\le P'$ and choose $M'$ over $A(P')$. Now
$N_P(D)\le M'\cap M$, so D1 gives $M'=M$ by maximality.
The triple $(P',M',D)$ improves the first comparison since
$D\le N_P(D)$ and $S\le N_{P'}(D)$. This proves the
conditional Sylow conclusion. It says nothing when the rank
of $N_P(D)$ is two. The remaining signalizer and transitivity
arguments use this conclusion separately as in
[T21 §3.3](../T21.md) and [Inputs §3](../T21/Inputs.md).

$R$`PrimeInduction` 14–54 uses induction on $n-p$, retaining
all pairs for every larger selected prime. $p\le n$ is essential
for strict descent. Check the three exits as follows.

1. If $\Gamma_1(P)\le M$, then for **every** $p$-subgroup
   $Q\le M$ one has $\Gamma_1(Q)\le M$, by conjugating
   into $P$ inside $M$. An elementary subgroup attaining
   intersection rank at least two is noncyclic. At
   $R$`StrongEmbeddingCase` 66–89 the first D2 antecedent
   for every admissible pair over $M$ uses $U_0$. The
   second, when applicable, has $p=3$ by §1 and holds for
   every such Sylow at three by the preceding conjugation.
   D2 then gives the intersection conclusion.
2. A large obstruction at $R$`GenericCase` 47–125 is
   first replaced by one in $P$ with the Sylow centralizer
   property. This uses $U_0$. Once $P$ is abelian every
   offending order-$p$ point in $P$ has this property.
   The fusion step at 82–90 is necessary to cover all
   conjugates of the chosen line lying in $P$. The
   structural and plane assertions are used at this
   marked point, giving clause B and containment.
3. With no large obstruction and $\Gamma_1(P)\nleq M$,
   $R$`SmallRankCase` 110–164 gives $p=3$, solubility
   and the wreath product in clause C. Solubility makes
   the last implication of the second D2 antecedent
   vacuous. The first part uses absence of large
   obstructions also at the other admissible Sylows of
   $M$. For an obstructed elementary subgroup containing
   $y$, choose $z\in Z(P)$ of order three. The generated
   plane contains the subgroup by the small centralizer
   test and is contained in it by comparison with nine.
   Thus the plane result applies to the actual competing
   local.

Consequently the disjunction and intersection conclusion
hold **together** at each pair. Use $U_0$ at that pair and
only then pass to the existential witness for each prime.

### A variable-field check

I checked the two residues in [Inputs §4](../T21/Inputs.md)
against $R$`Generic41Spor/Sylow5OmegaE8Witness` 139–145,
166–235. In row multiplication by the simple reflection
at $i$, add the old $x_i$ to each adjacent entry and
negate $x_i$. With the displayed word, $x_2 w^4$ and
$x_3 w^4$ modulo five have entries $(2,3,4)$ and $(3,2,4)$
respectively in positions $(2,5,7)$, zero elsewhere, and
$x_r w^5=r x_r$. The last congruence is the character
equation for $w^5(F(b))=b$, since the torus action is
contragredient. The Lang conjugator satisfies
$F^{4(q-1)}(g)=g\nu^{20(q-1)}=g$. Thus the extension
in the cited calculation suffices even when $q=2$ or
$q=3$. In those cases the respective exponents $e$ are
one and six, both one modulo five. The single marked
subgroup is stable under the element acting by $w^4$ and
the changed entries prove noncentralization.

## 4. The rank-three uniqueness argument

In this section write $Z_T=\Omega_1 Z(T)$ and
$W=\langle Z_T^M\rangle$. The source calls these `D.Z` and
`D.U` in $U$`UC22Defs` 44–46. The second is the join at
$V$`Assembly` 92–93.

### The configuration and 19.30

At $V$`Assembly` 26–44, 56–75 and $Z$`Assembly` 307–321,
the normalizer assertion D is for every witness at its
selected prime. Theorem C has the wider prime range of
**any odd prime** and applies to $Q\le M$ of rank at least
two with $\Gamma_1(Q)\le M$. The conditional D2 above does
not imply this directly. I checked the distinctions used in
[T21 §4.1](../T21.md).

* The section 15 and 16 inputs partition the tests in
  $V$`TheoremDResidual7` 16–47 according to the quotient of
  the subgroup generated by $p$-elements modulo its 2-core.
  The conjugator in lines 35–37 can depend on $1\ne Y\le T$.
  Both Thompson tests, the condition on $C_T(W)$ and
  $\Gamma_1(P)\le M$ remain present on this residual branch.
  In the module step, the natural alternatives in
  $V$`AGL81U4FFDefs` 22–35 include dimension four over
  $\mathbf F_{q^2}$ and minus orthogonal dimension six over
  $\mathbf F_q$. Both matter even at $q=2$. In
  `HardMathSupport/U4FF/FromDichotomy` 20–61 the outer
  case $A\cap L=1$ first yields a small **inner**
  involution before using the inner rank bound. In the
  other case that bound directly contradicts
  $|A|\le2q^4$.
* $V$`Asc1930` 73–92 prioritizes the **prime**. If three is
  absent the preference for a prime admitting a witness in
  clause B leaves the choice of witness unrestricted at that
  prime. D makes a Sylow 2-subgroup $T$ of $M$ globally
  Sylow. Otherwise its normalizer in a larger 2-subgroup
  would contradict $N_G(T)\le M$.
* At $Z$`Definitions` 75–85 and $Z$`Assembly` 216–231 the
  maximal normal elementary abelian subgroup of $M$ is chosen
  before applying [T27](../T27.md). TI for it would give a
  catalogue answer for this same $G$. Its failure of TI
  is part of Setup. This imposes no failure of TI on $W$.
  The other input, [PushingUp](../T21/PushingUp.md), gives
  a member of $h(T,M)$ by an escaping maximal 2-local.
  Membership in $h(T,M)$ only requires containing $T$,
  escaping $M$ and characteristic two.

The quantifier in 19.30 is over **all** $H\in h(T,M)$.
At $V$`Asc1930` 21–67 list A implies list B since an odd
exponent greater than one is at least three. List B includes
the explicit triality rows of degrees one and two, the
unitary and minus orthogonal rows over four and $A_9$.
The failure test is 12.4. Use $Z$`Assembly` 193–214 on the
very same failing $H$. The new pair $V_0,V$ satisfies
12.3. With a minimal member of the nonempty family one
has $V_0=1$. In the empty case `CentralizersUnique` at
$Z$`Definitions` 43–47 tests **every** nonidentity element
of $Z(T)$, including any of order above two. In both cases
the index at 26–29 is $[K:K\cap C_G(V)]$. This tests
$O_2(M/C_M(V))=1$ by passage to preimages. The fixed-space
inequality at 58–62 counts in $V$ the full preimage of the
fixed space on $V/V_0$, so the index is unchanged. The
vacuous-action clause still requires $|V:V_0|\ge16$.
At $Z$`StageBAdapters` 9–24, $|V_0|\le2$ activates 18.24.
When $|V_0|=4$ it is section 19 that applies, **with** the
bound from 16.69. Above four only the conditional form of
the bound is needed. This gives 19.30 by [T26 §§15–16](../T26.md).

### Why the change of subgroup in 22.19 works

The first implication $V$`Asc1930` 103–105 **concludes**
TI for $W$. Its specialization is $Z$`Goals` 1155–1159,
$U$`UC22Steps77ThreeSetup` 167–178 and
$U$`UC22Main79Three` 69–129. In particular lines 116–119
use the stronger seven-row input of §2. The argument at
$U$`UC22Main1` 144–190 uses the true choice predicate with
all the other conditions of 20.11. For $H\in h(T,M)$ take
the marked member of $\mathcal L$ and then a minimal one
inside it. The resulting 21 configuration and failure of
TI would imply $C_G(Z_T)\nleq M$ by 22.2.

Here is a short verification of lines 119–127 on these
inputs. Put $N=N_G(Z_T)$ and $K=C_G(Z_T)$. Since
$1\ne Z_T\le T$ and $T\le K$, the group $N$ is 2-local
with Sylow subgroup $T$. Hence
$$
 O_2(N)\le T\le K,\qquad O_2(N)\le O_2(K),\qquad
 C_K(O_2(K))\le C_N(O_2(N))\le O_2(N).
$$
Thus $K\in h(T,M)$, even without a maximality assertion.
Apply 19.30 again to this $K$ and construct the **new**
21 configuration, keeping the containing member of
$\mathcal L$ for this choice. A minimal nontrivial
$M$-invariant subgroup of $W$ exists since $1\ne Z_T\le W$
and $W$ is $M$-invariant. It is irreducible by minimality.
This is precisely the conjunction used at 187–190 with
the terminal section 22 implication of [T26 §17](../T26.md).

### The separate rank-three inputs for 23

The second implication $V$`Asc1930` 121–123 excludes TI
for that same $W$. The extra inputs at $Z$`Goals` 1161–1190
agree with [Final §§1–4](../T21/Final.md).

1. In $U$`UCFront08` 50–58 the group $L$ must be perfect
   subnormal of 3-rank above two. Retain the alternative
   of a **set product** of three rank-one factors alongside
   the quasisimple quotient. In
   $U$`PartOne/Theorem82E3/CaseOneONanExit` 112–125,
   $7\in\sigma$ coexists with a Sylow subgroup at **three
   in $M$**. Taking the Sylow from the selected-prime
   witness here would be unjustified.
2. In $U$`UCFront08` 16–27, 80–83, an ordered product of
   members of $\mathcal C(M)$ has increasing partial sets,
   since every factor contains one. Erasing a repeated
   partial set preserves the final product. At most $|G|$
   factors therefore suffice. For 8.69N restrict to normal
   $L$ of this form with the nonthin hypothesis. For the
   odd prime-order $A\le M$ put $X=C_L(A)$, so the given
   coverage is $X O_2(L)=L$. The normalizer of $A$ is
   proper by simplicity and noncommutativity. Every
   maximal proper overgroup of it contains $X$. Thus
   8.69 gives the desired normalizer containment via
   $U$`UCFront08Use` 19–50. The relevant family is
   `calNOf` at $U$`UC22Defs` 57–58. Uniqueness among
   maximal 2-locals alone would be insufficient.
3. For 21.14 use $U$`UC22S2114E3Defs` 15–31 and
   $U$`OpenThree/S2114D4T` 17–26,
   `OpenThree/S2114K2T` 17–24. Keep the conditions on
   the normalizer and kernel of $B_0$, and test the
   rank-one conclusion on $L/\operatorname{Rad}(L)$,
   the other two on $L/O_2(L)$. Both implications hold
   for the unrestricted choice predicate, so apply to
   the restricted contexts. The finite proof in Final
   §4.1 has the required lower threshold in
   $U$`PartOne/Section8/Eight105SuzukiPGroup` 16–43.
   At $q=16$ use $17\nmid20160$, and at $q\ge32$ compare
   group orders. In odd characteristic only the
   2-subgroups have been simultaneously diagonalized
   when abelian. No assumption of semisimplicity of the
   whole representation is needed.

At $U$`PartTwo/S23HeadsThree` 25–55, 57–93 use §2
again. The same `ChoiceZ` relation supplies 21.8N and
21.21B. The latter comes directly from `s21_21For` at
line 55. This avoids the implication from 21.21EB that
requires $e>3$.

Write $J=$ $U$`PartTwo/Section23/`. At $J$`ChoiceZ`
153–179 priority at $d=r_2(Z_T)$ cannot invalidate a
choice for a different exponent $n$. Indeed
$\eta(n)=\pi(2^n-1)$ determines $n$ by [T26 §17](../T26.md).
In particular $\eta(0)$ cannot equal the prime support of
any finite group $B_0$, by a divisor of $|B_0|+1$,
$\eta(1)=\varnothing$ and $\eta(6)=\{3,7\}$ has orders
two and three with least common multiple six. At $n=d$
the replacement must satisfy the full 20.11 output and
the 21.4 conditions, as at 170–175.

At $J$`AssemblyUC` 13–37 and $J$`Assembly` 534–564,
675–785, keep the original rank equality and the same
relation for 8.99, 21.8N and 21.21B where applicable.
At 687–707 one has $B=B_0$, $n\ge3$ and $n=d$ or
$n=2d$, so $d\ge2$. With the intervening marked results
of [T26 §17](../T26.md), 741–773 give 23.10 and 23.43.
The final numerical contradiction at $J$`Contradiction`
24–103 checks out. Since $\pi(B)=\eta(n)$, $B\ne1$.
If $B$ centralized $Z_T$, 23.5(3) would force $n=2d$
and $\pi(B)=\pi(2^d+1)$, impossible at any prime of
$2^d-1$. Now 23.43 says $F(M/O_2(M))$ is cyclic with
no prime of $\sigma$ dividing its order. But 23.10
gives a Sylow subgroup of precisely this Fitting group
at some prime of $\sigma$ which the image of $B$ fails
to centralize. It is necessarily nontrivial.

## 5. Assessment

I find no further missing implication in the rank-three
specialization. The strengthened three-embedding assertion
in §2 is essential on the K-group calls. The proof uses the
shared model, representation, local and classification
inputs referenced in [T21](../T21.md) and [T26](../T26.md)
on their stated domains, together with the smaller-order
assumption in the paper. This is a review of the mathematical
transfer and its dependencies. It does not independently
recompute the fixed model certificates or establish the
unrestricted positive-catalogue exclusion.
