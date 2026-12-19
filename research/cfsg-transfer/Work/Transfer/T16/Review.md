# T16 second read of the centralizer bound

**Result.** The bounds in [T15 §§1–2](../T15.md) and
[T10 §9](../T10.md) hold on the stated domains. The quaternion
argument uses an extra local restriction obtained in the
restricted-even case of GH74. The order bound concerns the
whole involution centralizer. All Lean paths below are relative
to [the pinned CFSG tree](https://github.com/AxiomMath/CFSG/tree/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG).

## 1. Which marks reach the application

In `LocalAnalysis/ComponentClassification/StandardRecognitionCatalogRoute.lean:923–972`
the odd-core split comes first. Lines 940–944 retain $O(C_G(x))=1$
for every involution, the **original** standard $L$ in the simple
nonabelian $G$, and a Sylow 2-subgroup $P$ of $C=C_G(L)$.
The standardness definitions in `Assembly/ComponentTypeDefs.lean:23–30`
and `Open/StandardComponentRecognitionMilestoneDefs.lean:11–21`
both expand `Foundations/FullStandardCore.lean:22–30`. Neither
the odd core nor the standardness in this test is taken after
a quotient.

* For cyclic $P$, `Yardstones/M41b0c98b3153/MilestoneProof.lean:561–572`
  has the needed marks at line 957. Its output in
  `Blueprint/EvenStandardExact.lean:11–38` puts a 2-group
  restriction on $Z(L)$ and gives four alternatives. Before
  this output, an arbitrary even Lie label is still variable.
  After it, B and C specify fixed models of $S=L/Z(L)$ and
  D specifies a fixed model of **$L$** with trivial centre.
  These are precisely the alternatives in
  `Milestones/CT_even_small_Lie_standard_frontier.lean:598–614`.
* A supplies the native sporadic label at lines 959–961.
  The [CTSS statement](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Milestones/CTSS_sporadic_standard_centerless_M12_J2_and_other_quotients_frontier.lean#L2580-L2595)
  itself requires the same $L,P$, the odd-core hypothesis,
  the even type, exceptions excluded, residual, proper-section
  catalogue and the conditional centre test for $M_{12},J_2$.
  That last test comes from [T08 §4](../T08.md). None of these
  is inferred from the order bound. The 26 native labels give
  a fixed maximum by [T29](../T29.md).
* At lines 969–972 the quaternion group is $P$. In the same
  directory `StandardRecognitionQuaternion.lean:42–87` passes
  $R=C\cap C_G(t)$ to the classical involution theorem for the involution
  $t$ of $P$. The marked $P$ is Sylow in $R$. It is legitimate
  to retain $L$ **on this table** when the restricted GH74
  argument returns to $G$ via the pointwise versions of
  [T11 §3.1](../T11.md) and [T12 §10](../T12.md). A different
  application with quaternion Sylow in a component containing
  $t$ uses T10's second condition. It has no such mark in $C$.

## 2. Checking the kernel in each case

Write $H=C_G(t)$, $D=C_H(L)$ and $a=|\operatorname{Aut}(S)|$.
Tight intersection at $t$ puts $H$ in $N_G(L)$, so $L,D$
are normal in $H$. Since $P$ centralizes its unique involution,
$P\le D\le C$ and $P$ is Sylow in $D$. The kernel on $S$ is
exactly $D$ by central displacement on perfect $L$. Thus
$|H|\le a|D|$. Only $O(H)=1$ at this particular $t$ is needed
to kill the characteristic $O(D)$. Knowing $H/O(H)$ alone
would leave the factor $|O(H)|$.

**Cyclic.** $N_D(P)/C_D(P)$ has odd order and embeds into
the 2-group $\operatorname{Aut}(P)$. Burnside's normal
complement is therefore available and equals $O(D)$, so
$D=P$. Now $Z(L)\le P$, hence cyclic. Transfer on $L$
kills its $|S|$-th powers. This gives $|Z(L)|\le |S|\le a$.

**Quaternion.** Retain all eight fields of `GH74/E2/Basic.lean:11–19`
at `GH74/RouteH.lean:58–70`. In particular `GH74/GLS/Types.lean:31–51`
gives $O(H)=1$. The component predicate in
`GH74/E2/Local.lean:11–12` and `GH74/GLS/Basic.lean:55–56`
is on $H$ itself. `GH74/E2/Components.lean:17–31` supplies
both the shape and uniqueness in `GH74/E2/Shapes.lean:18–46,96–107`.
The application at `GH74/E2/BoxFinal13.lean:63–70` precedes
the thin conclusion and AS16 step in `GH74/FinalAssemblyG.lean:77–82`.
This bounds $S$ because $L$ is already a component of $H$.
For a double the simple quotient in the shape suffices.

There is a shorter check of the layer of $D$ requiring only the
shape. Every Sylow 2-subgroup of $D$ contains the central
involution $t$ and has no other involution. A component $K$ of
$D$ would have even order by odd-order solvability. Thus
$t\in Z(K)$, and $K$ is also a component of $H$ by subnormality.
`GH74/E2/K0Rest.lean:43–48` gives a 2-subgroup of $K$ needing
at least three generators, impossible inside $P$ by intersecting
with its cyclic subgroup of index two. This verifies $E(D)=1$
independently of the uniqueness step.

Now $F^*(D)=Q=O_2(D)$ and $C_D(Q)=Z(Q)$ by self-centralization.
When $Q=Q_8$, $|D|\le2\cdot24=48$. In the other cases
$\operatorname{Aut}(Q)$ is a 2-group, so $D=P$.
Normality of $P$ in $H$ is used only on this latter route.
Without the control of components this inference would fail
even with $O(H)=1$. For example the local product
$H=A_5\times SL_2(5^{2i+1})$, $L=A_5$, has $O(H)=1$ and
unbounded $D$. The second factor has 2-part eight and contains
$Q_8$ via $\operatorname{diag}(j,-j)$ with $j^2=-1$ and the
matrix $\left(\begin{smallmatrix}0&1\\-1&0\end{smallmatrix}\right)$. This tests only
the local implication, with no simple ambient asserted.

## 3. Checking the size estimate

It remains to check the large $D=P$ case. Take $A=P$ for
cyclic $P$, and the characteristic cyclic subgroup of index
two for quaternion $P$ of order greater than $4a^2$. In both
contradiction arguments $A\lhd H$ and $|A|>2a^2$.

For any $u\in t^G\cap H$ distinct from $t$, $P_u=P^g$ for $u=t^g$
is well defined by normality in $H$. The intersection
$P\cap P_u$ is trivial by the two different unique involutions.
Consequently $C_A(u)$ embeds into $C_G(u)/P_u$ of order at
most $a$. Thus $J=[A,u]$ has order $>2a$. Its square subgroup
contains $Z(L)$ by cyclicity and the centre bound in the first
case, and by $Z(L)\le Z(P)=\langle t\rangle$ in the second.
Since $uJ=u^A$, this also proves closure of the class under
products of distinct commuting members.

[Isolation](../../../RankTwo/01-isolation.tex), lines 795–803,
applies both to $G$ and to $X=\langle\operatorname{Inn}(S),\alpha\rangle$
for the image $\alpha$ of $u$ on $S$. The latter involution is
nontrivial since $u\notin P$. It is noncentral and $O(X)=1$
by the trivial centralizer of $\operatorname{Inn}(S)$ in
$\operatorname{Aut}(S)$ and simplicity of $S$. Inner $\alpha$
is allowed. With the lift $l\in L$ of the resulting inner
conjugator set $v=u^l$. Then $uv\in L$ induces a nontrivial
involution, and $[A,v]=J$. Taking $p\in J$ with $p^2=(uv)^{-2}$
makes $uvp$ an involution centralizing $A$. The point of
$p\in J$ is that $vp$ is still conjugate to $v$, so $uvp$ is
a conjugate of $t$, distinct by its action on $S$. This contradicts
the bound on $C_A(uvp)$. Centralizing all of $P$ is unnecessary.

Thus $h=|H|$ is at most $2a^3$ or $a\max(48,4a^2)$,
respectively. Ordered pairs of distinct members of the class
of size $m=|G|/h\ge2$ give $m(m-1)\ge m^2/2$ products counted
with multiplicity. For a fixed product the first coordinates
are distinct inverters in a single centralizer coset. Thus
some nonidentity product has centralizer of index at most
$2h^2$. Simplicity gives $|G|\le (2h^2)!$ as claimed.

## 4. Scope of the bounded argument

On a fixed list replace $a$ by the maximum of $|S|!$. The
marked subgroups and elements are then bounded. An isomorphism
to a generalized quaternion group of order $2^r$ bounds $r$
by $|G|$. Keep the field and native model tags via
[T30 R5–R6](../T30.md) and the signed comparisons of T29.
The fixed-domain assertion uses the ordinary proof with its
actual hypotheses. The order estimate alone supplies no
recognition or classification. At the outer induction the
smaller-table assumption covers all smaller simple tables.
Only copies carrying the original marks are admitted at
the current size. These are the restrictions in T10 §9.

The following checks are useful for the GH74 uses of
[T16 S3](../T16.md) and T10 §9.

* `LocalAnalysis/OddStandard/Solomon75NineTen.lean:16–28`
  kills the odd core before using the full centralizer bound
  $10!$. In the same directory `Solomon75LyLeaf.lean:12–15`
  and `Solomon75T11b.lean:20–45` give only a double cover of
  $A_{11}$ **modulo** the odd core. If that core is trivial
  the desired nondivisibility by three is immediate. Otherwise
  T10's first condition holds on this table. A bound of $11!$
  on the whole centralizer would require the trivial core.
* In `LocalAnalysis/EvenSporadicStandard/TwoHS/GH312/AlmostSimple.lean:41–52`,
  the involution $u$ belongs to the nonabelian simple $T$
  and $|C_T(u)|\le |C_X(u)|=960$. The size estimate applies to
  $T$. In `HNRecog/GH73/Reduction.lean:32–45` under the same
  directory, `IsKGroupCat` already supplies the catalogue in
  the simple case by `LocalAnalysis/SectionRank/NativeKGroup.lean:85–102`
  on the whole group. Use `GH74/Filter/Final.lean:29–43` there.
* `GF2Type/Aschbacher1977/SectionalRankFour.lean:20–30`
  specifies $|F^*(H)|=32$ for the entire generalized Fitting
  subgroup of the involution centralizer $H$.
  Its self-centralization bounds $|H|$ by $32\cdot32!$.
* The auxiliary He and $L_3(4)$ inputs under hereditary
  unbalance do not in general provide the cyclic or odd-core
  conditions. S3 uses those ordinary proofs **inside** the
  bounded outer CTSS implication. They acquire no independent
  size bound by this review.

These checks verify the stated localizations. The separate
unrestricted sectional-rank theorem, ordinary fixed-case
recognition results and fixed model comparisons retain the
dependencies recorded by their respective audits.
