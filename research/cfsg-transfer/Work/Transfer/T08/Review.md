# T08. Review of the component route and two case A reductions

At [T06](../T06.md) and [T07](../T07.md) the issue is whether
the component branch of `Assembly/Reduction` 58–79 can be run with
only the proper-section hypothesis there, even when the unrestricted
local B theorem has not been invoked. I reviewed this against
[AxiomMath/CFSG a41915e](https://github.com/AxiomMath/CFSG/tree/a41915e0ff87cecea74bdae2913db9b498a39c90).
Paths start at `CFSG/`. CC means `LocalAnalysis/ComponentClassification/`,
CI means `LocalAnalysis/ComponentInitial/`. Use $H_a=C_X(a)$ and
$O$ for the largest normal odd subgroup. $C(X)$ denotes an accepting
catalogue answer with its witnesses. For proper sections and comparison
between the two catalogue tests use [T30](../T30.md) and [T29](../T29.md).

## 1. What the caller actually supplies

By `Foundations/KCore` 37–40 one has the answer on $B/D$ for
$D\triangleleft B<X$ with $B/D$ nonabelian simple. This does give the
whole nonabelian section test on $Y=H/N$ with $N\triangleleft H<X$,
including sections whose numerator equals $Y$. Pull the two groups
of the section back along $H\to Y$. It does **not** give $C(X)$,
even when one has proved $X$ simple. When cyclic simple sections are
requested as well, a nonidentity element generates by simplicity and
its powers give the cyclic prime witness and both label maps.

The involution graph assumption and rank lower bound in T06 section 1
are available at that inlined call. The graph assumption need not hold
for an unrelated use of `Assembly/ComponentType` 2678–2688. Two cuts
are legitimate in the inlined proof.

1. On finding $z$ with $O(H_z)\ne1$, use CC `UFrontierBranches`
   47–61 on $X$ itself. The preceding deduction of simplicity at
   43–46 is unnecessary. The alternatives of
   `UnbalancedCorrSectionalFour` 81–169 use perfectness, a Sylow
   subgroup and failure of the odd-core inclusion. The involved
   2-components need not be ordinary components. The generation
   alternative needs no stronger section assumption in
   `UFrontierCoreBranches` 25–46, 159–176. Likewise
   `LocalAnalysis/ProperTwoGeneratedCore/Lemma37/Main` 12–19 has
   no section premise. T06's propagation from $\Gamma_1$ along the
   involution graph works since $\Gamma_1$ contains the Sylow subgroup
   and the centralizers of its involutions. The separate graph on
   elementary eights does not provide this hypothesis.
2. Otherwise $H_a\to H_a/O(H_a)$ is an isomorphism at every
   involution. In a normalizer of an order-two subgroup this proves
   exactly the local B conclusion, since that normalizer equals
   $H_a$. There is no corresponding conclusion here for an arbitrary
   2-local subgroup. The first alternative at
   `Assembly/ComponentType` 2683–2685 hands the embedded $L$ and its
   standardness to [T08](../T08.md), with these trivial odd cores still
   available. Lines 2686–2688 hand a different, ordinary component
   to [T12](../T12.md). Neither use requires local B again at the
   interface.

## 2. The local use in T07

I checked CI `FrontierAssembly` 14–35, `KProperPumpUpStatement` 12–29,
`KProperLocalBPumpUp` 14–36, `KProperOddCoreFreeLayer` 22–42 and
`OddCoreFreeInvolutionLayer` 19–48 against T07 sections 2–4.
The source platform takes full local B. The substituted argument
can be written with no such universal hypothesis.

For a component $J$ at $a$ and a commuting involution $b$ centralizing
$J$, the target $H=H_b$ is proper since $Z(X)=1$. Intersect the
source chains with $H$, obtaining an ordinary component in $C_H(a)$.
If $E(H)=H$ no section comparison is needed for containment in the
layer. Otherwise each component $D$ of $H$ is proper in $H$. The
Schreier use is on $D/Z(D)$ via the proper kernel pair in $H$ and hence
in $X$. Even the stronger test allowing the numerator $H$ would be
available here. For the specialization $O(H)=1$ one can go directly
to `OddCoreFreeInvolutionLayer` 19–48, using the ordinary component
and these Schreier witnesses. There is no quotient of an arbitrary
2-normalizer left to lift. The orbit-location argument at
`KProperLocalBPumpUp` 32–36 needs the resulting actual layer membership.

In T07 section 4 all three maxima can be taken at once on the
stated finite list. In the swap case the surjection has domain the
new factor $L$ and target the old $J$. It induces a surjection on
the odd-core quotients. Equality in the second maximum makes the
kernel odd, in the direction needed. The bound on $|U|$ uses that
an involution in $U_0\cap L^t$ would be fixed by $t$, hence in $L$
and killed by $x\mapsto xx^t$. In the rank-one case the second
application at $H_c$ is necessary to obtain a component containing
the distinguished involution. If a further swap occurred, the
commuting perfect factor would fix both factors and centralize
each by the diagonal action. This contradicts the exhibited swap
by the product of the two central involutions.

I also checked the replacement normal-four proof. In its last step
$B=V$ would force $|P|=8$, hence $P$ elementary by its rank, contrary
to the nontrivial action on $V$. The coset fixed by $t$ is chosen
among the nonidentity cosets of the nontrivial 2-group $B/V$, an
odd number. The commutator map on $V$ has the same image as kernel,
so a fixed representative exists as stated. This proves the universal
centralizer property for the same embedded $J$, sufficient at
`FrontierAssembly` 31–35. No appeal to CTU at a proper section has
entered. The proof here concerns the domains of the Schreier calls.
Their finite model inputs are treated in [T07/Models](../T07/Models.md).

## 3. The Gorenstein–Solomon case A calls

At CC `KProperComponentLocalBLeavesFlat` 1080–1107, 1335–1345
the required case conclusions are exactly CC `GSThmB82FinalA` 12–19.
In this section a file name beginning with `82/` abbreviates the
**file prefix** `CC/GSThmB82`. Thus `82/FinalA` means
`LocalAnalysis/ComponentClassification/GSThmB82FinalA`.

### 3.1. Domain of the auxiliary calls

Use the original finite configurations. `82/Set` 41–69, `82/Set3`
18–22 and `82/CA7` 17–26 give `Setting3` and `CtxA0`. Their fields
already include simplicity and noncommutativity of $X$, the blueprint
proper-section test, an offending involution, failure of the specified
U outcome and $J$ normalized by $H_a$. The Sylow choice here starts
in $H_a$. It cannot be silently promoted to a Sylow subgroup of $X$.
`CtxA0` adds $b$, the element $z$ of the chosen data, the conjugation
$t^{-1}zt=ab$, the displayed normalizer containment and the other
constraints of `82/CA7`. The stronger `CtxA` asserts in addition
membership of $b$ in an upper subgroup. Neither reduction below needs
this stronger input. Retain all original maps into the section, including
its $F^*$ and the flags on the selected Sylow subgroups.

Under the full original domain, CC `CatalogueUStatement` 12–17
and [T07/Models](../T07/Models.md) M4–M6 give $\neg C(X)$ from
failure of the U outcome. Indeed $F^*(X)=X$ since $X$ is itself a
component. Transport a putative answer through the identification
of the top subgroup, as in CC `GS82HConfigAmbient` 11–32. In the
other direction a model conclusion on the open version of $F^*(X)$
gives the required U outcome using the two top-subgroup
isomorphisms of CC `GSThmB71Step1` 40–63 or `82/CI3Red` 35–59.
This argument uses no proper-section answer on $X/1$. Keep this
conversion, in particular for CC `GS79bSec5/CanonicalRoute`
1672–2069. For the inlined exhaustiveness application alone, stop
at the first answer on $X$ and use the negative branch for the
remaining argument.

### 3.2. The alternating section of degree ten

The two larger inputs in `82/KStatements` 15–31 have precisely
the interfaces of `82/TcA10TDefs` 14–24 and `82/CIA0Fuse`
42–46. There is a shorter route at **both** calls, retaining their
original domains.

For the first, `82/A10THolds` 15–27 discards the commutator
noncontainment hypothesis at 20. The proof therefore gives
`82/FinalA` 12–15 directly under $N_X(S)\le H_a$ and
$F^*(\mathrm{subQuot})\simeq A_{10}$. Supply the arguments from
`82/A10TFinal` 18–42. There is no need for the intermediate
transfer assertion, nor the complementary commutator case
`82/A10E1` at `KProperComponentLocalBLeavesFlat` 1336–1337.
If a caller literally wants the transfer assertion, return it
by contradiction as at `82/A10THolds` 34–36.

The four choices of `82/A10TCases` 118–142, 177–198 are taken
on two commuting involutions $a',z'$ with product $az$.
The image alternatives are the orderings of $1,\sigma_2 z_0$
or $r_0,\sigma_2 z_0r_0$ in the fixed permutation action. A trivial
image gives membership in $B_0$ here. In cases i and iii the
size comparison with 360 forces trivial action, contradicted by
the displayed permutation or its action on the fixed points
(`82/A10TCaseA` 66–112, 114–178). In ii use `82/A10TCaseII` 35–73.
An alternating section of even degree at least ten has order divisible
by 64 since $v_2(10!)=8$. This supplies the comparison identifying
the conjugated 2-component with the one in the forbidden configuration.
In iii prime, `82/A10TCaseIIIp` 115–202, 203–268 leaves the alternating
case after the HN and $\mathrm{PSL}_4(4)$ or HS tests, and uses the
same configuration contradiction. The conjugates, fixed-point
masks and action kernels are computed on the supplied tables.
Exponents in cyclic subgroups may be reduced modulo the element order.

The potentially stronger K-group hypothesis in CC `EvenPumpDefs`
32–43, `EvenPumpHNMain` 38–45 and `EvenPumpA8Defs` 29–41 is on
the *local* group $H$. In `82/A10TCtx` 493–517 and
`82/A10TPropM` 159, 360–380 the relevant normalizer is that of
a nontrivial subgroup $F$ of $B_0$, a 2-group. It is proper by
simplicity. The associated involution centralizers are proper by
trivial center. Section 1 gives the full local section hypothesis.
Each fixed-component comparison is made after passing to the
simple central quotient of a quasisimple odd-core quotient. The
nontrivial hypothesis on the inverse image of its center in the
alternating and degree-eight arguments is retained (lines 38–39
and 35–36 of the respective definitions). The three outputs concern
even alternating degree at least ten or HN, HN preservation, and
even alternating degree at least eight or $\mathrm{PSL}_4(4)$ or HS.
Use the actual model comparisons in `82/A10TFinal` 18–42,
with the common varying-model inputs of [ModelInputs](ModelInputs.md).
The HN, HS and $\mathrm{PSL}_4(4)$ action tests there involve fixed
finite models and automorphism groups. Variable alternating degrees
are supplied by witnesses. For a subgroup quotient of order at most
$n$, an alternating degree $m\ge5$ satisfies $m\le m!/2\le n$.

### 3.3. The other case and the branch at three

The `82/FinalA` 17–19 input is `CtxA0` and
$F^*(\mathrm{subQuot})\not\simeq A_{10}$. In CC
`GS82Step2Assembly` 12–19 the supplied index inequality is discarded.
For $(p,f)\ne(3,1)$ its second argument **already gives a contradiction**
in this configuration. For $(p,f)=(3,1)$ its first argument produces
$g$ with $a^g=\delta=abz$ and $z^g=b$ without the index restriction.
Use these two arguments as supplied at `GS82Step2L34Free` 294–311.
Thus at `KProperComponentLocalBLeavesFlat` 1098–1107 one can delete
`h6U0`, the $q\ne3$ use of `CFL4U4Prod` and the
`CFQPUJ6Classical` comparison **at that call**. The comparison
at three remains, including the shared proof for classical groups in
characteristic three. No such deletion is inferred at unrelated uses.

At three the two applications share `82/CI3Cfg` 11–23. In its
configuration a quasisimple $M$ with 2-group center has a proper
2-component $L$ of a fixed subgroup for a 2-group of automorphisms.
Its odd-core quotient has type $\mathrm{PSL}_4(3)$ by the congruence.
There is a noncentral involution $t\in L$, a 2-component of $C_M(t)$
with odd-core quotient $\mathrm{PSL}_2(9)$, and a subgroup in its
intersection with $L$ surjecting onto that quotient. The comparison
excludes a catalogue witness on $M/Z(M)$.

For the family exclusions use `82/CI3Rows` 13–75,
`82/CIUCl3` 14–20, `82/CIUCl` 14–24 and `82/CIU3Spor` 24–77.
The fixed labels on the two small sections do not bound the order
of a proposed ambient classical group. The inputs to the classical
arguments are a specific field, form and classical model, the two
successive centralizer or fixed-group inclusions with their
2-component tests, and the noncentral involution. For cross
characteristic retain the split into even and other odd at lines
65–70 of `82/CI3Rows`. The comparison is performed on these
models with the quotient maps, and the elementary field, form,
group action and section constructions have the finite interpretation
of [Fields](../../../Transfer/Fields.md) and
[General](../../../Transfer/General.md) sections 2–5.

The first use is `82/Q3Psi` 408–539, with the
$\mathrm{PSL}_4(3)$ fixed-$A_6$ test of `82/Q3G` 76 ff.
Then `82/Q3Thm8` 156–160 takes $g=tu$ for the element $u$
of the selected 2-group obtained there. The second use,
`82/CI3Glue` 282–457, 463–474, takes the same $g$.
`82/CIUDiag` 83–166 uses Schreier at the proper $Y=H_b$.
The catalogue in `82/CI3Glue` 296, 452–456 is again local to
$Y$, then to $Y/O(Y)$ and a simple quotient of a subgroup
there. It is available by section 1, even if the indicated
subgroup equals $Y/O(Y)$.

The resulting $N\le H_b\cap H_\delta$ with $\delta\in N$ and
$N/O(N)\simeq\mathrm{SL}_2(3)$ is only **subnormal**.
In `82/CI3Red` 62–95 conjugate $N$ back by $g^{-1}$ to $N'$
inside $H_a\cap H_z$. Apply `82/CI3Sub` 121–159 to get
$N'O(J)$ subnormal in $H_a$ with the same odd-core quotient.
This uses $J\triangleleft H_a$, $z\in J$ of order two and the
specified section-eight type of $J/O(J)$. It is not an application
of local B. The involution $a$ lies in the enlarged subgroup.
The quotient map by the odd core restricts to an isomorphism
of a Sylow 2-subgroup onto a Sylow of $\mathrm{SL}_2(3)$, hence
onto a quaternion group of order eight.
CC `HarrisLit82T1F3FGSolCI` 14–91 and the classical involution
input [T11](../T11.md) now give odd Lie type or $M_{11}$ on
$F^*(X)$. Use the conversion in 3.1. Neither step asserts
quasisimplicity of $\mathrm{SL}_2(3)$.

### 3.4. Away from three

Here `GS82Step2L34Free` 232–292 constructs the configuration of
`GS82HDefs` 12–29 for an odd prime power $q_0=r^e$, with
$t\in E_2(H_t)$. In particular $K$ is a 2-component of $H_t$,
the 2-group $R\le H_t$ normalizes $K$, and $T$ is a 2-component
of $C_K(R)$ with $T/O(T)\simeq\mathrm{SL}_2(q_0)$. The involution
$w\in T$ is in the preimage $Z^*(K)$ of $Z(K/O(K))$. The
equality at `GS82Step2L34Free` 241–244 identifies $r^e$
with $p^f$ in the original section.
The condition on $T$ excludes $q_0=3$ since $\mathrm{SL}_2(3)$
is soluble. The negative catalogue premise in `GS82HDefs` 21–24
comes exactly from 3.1.

For $q_0\ge11$ use CC `GS82HLargeInputs` 87–124. The K-group
test at 94–95 is only on involution centralizers. The other input
is `GS82PumpP1` 15–23 applied to the actual odd Lie component
and the catalogue of the ambient simple quotient. Its common
model arguments are in [ModelInputs](ModelInputs.md). For the
lifting through a 2-group use `GS82PumpP3` 35–48, 199–235,
and for the alternative with $q_0\in\{5,7,9\}$ use
`GS82P10` 152–189, 278–332. Both inductions require specialization.

* Fix the local table $H$, the upper 2-component $M$ and the given
  parameters. Vary $B$ inside the prescribed 2-group and the component
  $T$ inside $H$, by masks. The recursive call is on the **same**
  $H,M$. At `GS82PumpP3` 217 it retains $r,q_0$ and the divisibility
  $q_0(q_0^2-1)\mid |T/O(T)|$ for the replacement lower component.
  At `GS82P10` 313–315 it retains the larger acting group $B_s$,
  its orbit-join condition on $w$, and uses a $B_s$-invariant
  index-two subgroup in $B$. Compute the join by the ordinary
  closure table over the finite orbit. Both orders strictly decrease
  in the $B$ coordinate. At $B=1$ the component relation forces
  equality. The fixed or exchanged component choices are exactly
  the alternatives of `GS82PumpP3Loc` 156 ff. and `GS82P10Loc` 14 ff.
* Use [Induction](../../../Transfer/Induction.md) I2 to fix the
  truth tables, with positive witnesses, for the component quotient
  questions in `GS82HLargeInputs` 14–19 and `GS82ResidueDefs` 15–48.
  In particular compute the positive characteristic-two question
  **before** negating its bit. The double alternating tests use
  the actual central quotient and its degree witness. The small
  $\mathrm{PSL}_3(4)$ and center tests, including nonelementarity,
  are finite. Thus the induction on the upper bound for $|B|$ is
  bounded on the fixed tables. No induction quantifies over all
  groups or over arbitrary predicates on groups.

The general predicates in `GS82DPrime` 11–54 are instantiated only
at the named model tests. Its first fixed-factor step is at $H_c$.
In the diagonal case the next step is at $H_u$, and the indicated
element of the 2-layer stabilizes the factors so a second swap is
excluded. The general theorem does not require a recursive choice
of new ambient groups. The resulting odd Lie component with
the central $\mathrm{SL}_2$ section gives the Schur type by
`GS82PumpP4` 16–108. Use the Harris theorem with $X$ simple
and its actual proper-section witnesses. This is the Harris input
in T06 and `GS82Step2L34Free` 302–305.

For the small alternatives retain the extra exclusion in
`GS82ResidueL34Free` 17–23 of a central extension of
$\mathrm{PSL}_3(4)$ with center of order 16 after removing the
odd core. CC `GS82Step2L34Free` 36–120, 189–229 first forces
$q_0=7$ in that configuration. Trivial action downstairs would
give $20160\mid q_0(q_0^2-1)$, impossible. For nontrivial action
take an involution in the action image, with the given fixed
$\mathrm{SL}_2$ section, and use `GS82L34P11` 114 ff.
The central square-root test at 124–188 and the actual
normalizer constraint at 232–273 exclude the remaining case.
The root used here is in a specified finite group. Its preimage
and the congruences are coset tests.

In `GS82ResidueL34Free` 175–231 the K-group input is again on
involution centralizers only. For the exceptional output of the
diagonal comparison, lines 135–173 choose a prime divisor of $q_0$,
lift an element of that prime order and force its odd order to divide
a power of two. For deciding whether some 2-power of a single
element lies in a normal subgroup, the exponent need only run up
to the order of the finite quotient by periodicity. The remaining
odd Lie output uses the same Harris input. For an alternating
double cover of degree at least eight keep the supplied Solomon
input, yielding McL or Ly. At degree seven the central double
cover has 2-rank one and the classical involution argument applies
with the given quaternion witness. The final conversion is exactly
3.1. These are conditional deductions with the Harris, Solomon
and classical involution inputs supplied at `GS82Step2L34Free`
302–311. They introduce no local B premise.

## 4. Recheck of the maximal triple and the block argument

### 4.1. The extra hypothesis at the last order

One must distinguish the interface of the source theorem from
the assumptions retained when specializing its proof. Write
$N=|G|$ for the current nonabelian simple table in the simultaneous
classification induction. In addition to `KProper` retain the
classification witnesses for **every nonabelian simple table of
order less than $N$**. This is the stronger induction of
[T30](../T30.md). A section with proper numerator has smaller
order. The converse reasoning is unavailable, since an unrelated
smaller simple table need not be a section of $G$.

This matters because the pointwise version of the sectional-four
input of [T10](../T10.md) section 9, [T11](../T11.md) section 3.1
and [T12](../T12.md) section 10 retains strict rows over all
tables. At the last order one may restrict to the actual simple
group and its copies with arbitrary markings. I checked the
following uses.

* In the unbalanced case the marked $G$ already has an
  involution centralizer with nontrivial odd core. It meets
  the first condition in T10. The GH74 call in the small
  rank alternative of CC `UFrontierCoreBranches` is on this
  group. In a minimization using `FooteLitSkeleton` 12–23,
  29–62, failure at the initial marking permits choosing the
  initial marking at order $N$ if no smaller failure occurs.
  All candidates of smaller order with their arbitrary
  markings must still be admitted. Thus the subgroup-generator
  test at `Foote5GH74` 144–154 is at a smaller simple table
  or at the original unbalanced group. The minimum
  need not preserve the original unbalanced mark below $N$.
* In the other case T07 F gives either a quaternion component
  containing the involution or an actual standard component.
  The first meets the second condition of T10. For a standard
  component the rank-at-most-one centralizer exits meet the
  cyclic condition or its quaternion extension in T10. These
  are hypotheses at **different marked subgroups**. For the
  latter quaternion use, if $t$ is the unique Sylow involution,
  put $D=C_{H_t}(L)$. Both $D$ and $L$ are normal in $H_t$
  by standardness. In the restricted even case $O(D)=1$
  and $O(Z(L))=1$, so $Z(L)$ is a central 2-subgroup of
  $D$ and lies in the center of its quaternion Sylow.
  This verifies the center inclusion in T10's square-root
  step. The conjugacy argument there uses only nonidentity
  of the induced automorphism, since the centralizer of
  the inner simple group in its automorphism group is trivial.
  Thus it also covers inner automorphisms.

This is the pointwise version used in [T08](../T08.md)
section 1. It also applies when changing the marking on $G$.
It does not supply a theorem for a different group of order
$N$.

### 4.2. The maximum in T06 section 5

CC `GSLitMaximalTriple` 27–71 optimizes among **all** triples
on the original simple table, ordered first by the index of the
odd core in the marked lift. Keeping this global bound in
addition to reachable maximality is necessary in `GSFMMaximal`
77–101. The same $G$ and proper-section answers occur in the
small-type exclusions and the call to Foote at `GSFMTripleBranchU`
15–32. The latter needs Foote maximality of a component, not
just the triple predicate. T06 section 5c tracks both conversions.

Three uses of local information require different hypotheses.

1. In `GSLitTripleBranch` 181–285 a conjugate 2-component
   different from the original gives a subgroup centralizing
   it modulo its own odd core. The required 2-rank lower
   bound is on that lift, by transport. In the fixed case the
   subgroup normal in $H_a$ with a quaternion Sylow subgroup
   is the intersection of $H_a$ with the action kernel.
   One uses the tight subgroup clause of the classical
   involution theorem. No ordinary component assertion about
   that intersection is needed.
2. In `FooteLitGeneral` 19–29 the subgroup $H\le G$ need
   not be proper. The catalogue for the argument there is on
   $C_H(b)\le H_b<G$, for an involution $b$. This is proper
   even if $H=G$. In contrast, lines 1189–1212 of
   `FooteMarkedRelative` assume $H\ne G$ before passing to
   $H/O(H)$. The full section hypothesis there follows by
   pulling sections back inside $H$. That proper-section B
   result uses the catalogue almost simple outcome, the
   Schreier statement and the bounded Held assertion. It
   does not invoke B on $G$.
3. The section assumption in [T06/Balance](../T06/Balance.md)
   B1 includes the full numerator of the group in that result.
   CC `GSThmB51` 22–43 needs the section Schreier assertion
   to apply the element case. For `GSThmB82CIRed` 78–95
   that group is $H_a<G$, so this too is supplied. The
   extension to arbitrary $p$-subgroups in the full balance
   theorem is unnecessary at this particular call.

### 4.3. T07 sections 5 and 6

I checked the use of `AschbacherTheorem5Hyp` 11–30 in CI
`BlockAschbacherTheorem5` 28–141 against the two transporters.
At the first, centralizing modulo the odd core forces actual
centralization of the perfect factor since the displacement
is central and gives a homomorphism into an abelian group.
Pass to the involution power only after this. At the second,
if $K_i\le XO(D)$ then $K_i\le(X\cap D)O(D)$. Commutators
in the latter subgroup lie in $X$ since $O(D)$ is central
here. This proves $K_i\le X$, precisely the containment
input. It does not assert that $X$ normalizes $D$ before
the transporter is used. The full theorem on arbitrary
groups in T07 section 5.2 is separate. Its induction on
the central quotient uses marked subgroup data, without
a proper-section hypothesis on that ambient group.

At T07 section 6 the initial unbalanced split in an arbitrary
simple argument may also have to treat the disconnected and
low-rank tests. The classification implication at T06 is
already past them. The conversion of a positive catalogue
answer to the stronger unbalanced outcome uses the almost
simple result at the same $X$ via $F^*(X)=X$, independently
of the theorem being proved. If $F^*(X)<X$ is nonabelian
simple, the answer on $F^*(X)$ follows from its own subgroup
and trivial denominator, and then the almost simple result
is again used on **$X$**. At the specialized simple last
order retain 4.1. This qualification is also needed when
invoking the relative implication by equality $F^*(X)=X$.

### 4.4. The sectional-four call at the auxiliary simple subgroup

A further check is CC `GSThmB81FinalE6` 28–52. Here GH74
is invoked on $F^*(H)$, which is simple and nonabelian by
31–50. The disjunction in `GSThmB81Statement` 12–14 does
**not** say that all of $H$ is catalogued in both cases.
The following specialization follows the actual path from
the current $X$.

* `GSThmBOpen` 563–590, `GSThmBSections` 31–47 and
  `GSThmB8Statements` 50–58 use Lemma 8.2 on the original
  unbalanced simple $X$, with the same proper-section data.
* `GSThmB82FinalNF` 40–46 calls Lemma 8.1 through
  `GSThmB82Kappa` 207–214 and `GSThmB82Sec` 253–264.
  In both, $H$ is the marked `subQuot` of `secSub` and
  `GSThmB82Sec` 192–214 supplies its alternative.
* If `secB0` is nontrivial, `IsKGroupCat` is available for
  all of $H$, hence also for $F^*(H)$, including the case
  of equality. Apply the known-model filter of T10. Otherwise
  the numerator `secSub` is the whole of $X$ by 197–205.
  The quotient is nontrivial since it contains the indicated
  involution. Simplicity of $X$ makes its kernel trivial,
  so it is a marked copy of $X$. Its generalized Fitting
  subgroup is the whole group. Transport the unbalanced
  involution of $X$ to this copy and use 4.1.

In particular this comparison neither needs local B on $X$
nor supplies a catalogue answer at $X$ in advance.
