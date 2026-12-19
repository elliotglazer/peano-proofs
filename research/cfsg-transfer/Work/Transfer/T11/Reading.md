# Classical involutions at the last order

The [paper section](section.tex), Proposition s11:classical, matches
Milestones/CL_LIT_classical_involution_theorem 1422–1436 at
a41915e0ff87cecea74bdae2913db9b498a39c90. Its model is for the nonabelian
simple $F=F^*(X)$. Transport to $X$ itself in the simple applications uses
$F=X$. Write C for ClassicalInvolution, Q for C/Q3, M for C/ModelFacts,
P for CGT/PushingUpLit/SolKNA and L for LocalAnalysis/ComponentClassification.

## One map throughout the family

C/Generic/Induction 111–163 and Q/LieSystem 12–52 require one map per
factor, with incidence in both directions. In the centerless simple
quotient of quasisimple $Y$ with $O(Y)=1$, the commuting generating
images are normal, so one nontrivial image gives an epimorphism
$\psi:K\to Y/Z(Y)$. The central lift through the 2-group $Z(Y)$ gives
$\theta:K\to Y$ with $\pi\theta=\psi$. Its image times $Z(Y)$ is $Y$,
so it contains $Y'=Y$. Keep this $\theta$ as the member $L_0$ varies
(C/Generic/StepQuasisimple 319–371, Q/Quasisimple 269–326, 337–363).

* For $q\ge5$ take $D=(\theta^{-1}L_0)'$. This is perfect and maps
  onto $L_0$ since the kernel is central and $L_0$ perfect. The kernel
  of $D\to\mathrm{SL}_2(q)$ has a central subgroup of odd index.
  Its Sylow 2-subgroup is therefore central in $D$. Factoring out the
  kernel's characteristic odd complement leaves a central 2-extension.
  Rank-one splitting and perfection kill this residual kernel. Thus an
  involution lifts by taking an odd power, and central commutator
  displacement on $D$ vanishes by perfection. Intersect the inverse
  subnormal chain with the lifted centralizer. The model comparison now
  gives a fundamental subgroup mapping to $L_0$
  (M/ClassicalIsFundamentalLift 171–257, 308–346).
* At three Q/ClassicalFundamentalModels 19–41 and Q/Q3PlanProved 17–43
  use trivial odd core of the involution centralizer **in the central
  quotient**, hence $O(L_0)=1$ by subnormality. The model center is a
  2-group. A section on $\mathrm{SL}_2(3)$ sends $-I$ to a lift of the
  marked involution and is normal in the preimage by centrality
  (Q/ClassicalFundamental 41–109). This preserves order 24. Splitting
  here uses Sylow transfer and uniqueness on odd generators
  (LieType/CentralExt/SL2Lift 48–114, QuaternionCover 144–245).
  In LieType/Steinberg/CentralExt/SUThree 362–480 the second unitary
  block supplies the lift of order $q+1$ normalizing the first, allowing
  transfer through odd index $q^2(q^2-q+1)$.

The soluble closing argument Q/Closing 32–78, 249–269 uses the least
subnormal overgroup $H$ of $J$. It contains $F$ by $C_X(F)=1$ and has
trivial odd core. The factor meeting $J$ is onto by minimality, ruling
out order 24 and giving $H=F$ by quasisimplicity. The perfect branch
C/PerfectCase 34–103 retains $t$ inside $F$, with a separate double
alternating case C/SmallCases/Hat2A7Induction 88–142.

## The induction boundary

Use the paper's $A_n,B_n$. The [score argument](../../../Transfer/Induction.md)
applies before induction to the finite family of marked tables, since
$q\le |Y|$ and model lists, fields and maps are positive existential
witnesses even with unbounded ranks. A failure at the chosen order $n$
table falsifies unrestricted $A_{n+1}$. Thus $A_m$ forces $m\le n$ and
then $B_m$. In [T12](../T12/section.tex)'s member-free test even an
unrelated order $n$ table uses the sectional list only on a proper socle
(Q/Q3TKStmt 12–18, Q/Q3JIStep3 26–55). At nine the two apparent larger
cutoffs in C/MilestoneAssemblyWired14 667–676 reduce to strict ones.
Q/Q3JIRes10 48–87 works inside $C_W(b)$ with $b$ outside a subgroup.
Q/Q3JITyped9 55–85 uses a subgroup of $C_W(a)$ and its odd-core
quotient, with the centralizing Sylow order halved on the specified
subgroup (C/Asc77/AscT3WStmt 27–33, WP2Thm7c 18–21). Both centralizers
are proper.

## Applications

* [T06](../T06/section.tex) and [T08](../T08/section.tex) use (2) at
  L/GSLitTripleBranch 215–246 and L/StandardRecognitionQuaternion
  42–87. Intersecting the action kernel or $C_G(L)$ with the involution
  centralizer keeps the quaternion Sylow group. Normality there gives
  tightness since an even intersection identifies the unique involutions.
  L/QuaternionComponentWitness 34–70 and L/QuaternionComponentBridge
  26–46 use (1) on an actual component containing $t$, including the
  [T13](../T13/section.tex) small alternating applications.
* In [T14](../T14/section.tex), L/HarrisLit82T1F3FGFourSub 238–257
  retains the involution in the join with the odd core and checks the
  soluble quotient $\mathrm{SL}_2(3)$. L/HarrisLit82T1F3FGFourInd 84–98, 183 works inside
  a proper involution centralizer. At top order the original unbalanced,
  quaternion component or standard marking supplies [T10](../T10/section.tex)'s
  local theorem independently of this new witness. [T09](../T09.md)
  uses L/RankTwoOddLieModel 86–130 with identity map at $q\ge5$,
  excluding both $G_2$ and triality before inferring longest root.
  [T16](../T16.md) S3 takes Yardstones/M1442643da6f2/Reduction 37–63
  inside the bounded outer implication ([bounds](Bounds.md) §4).
* For [T21](../T21/section.tex), [T22](../T22/section.tex),
  [T23](../T23/section.tex) and [T26](../T26/section.tex), characteristic
  two type and $e(G)\ge3$ supply the top marking. RankThree/PartOne/S12/PartOneCIT
  14–35 and Yardstones/Me2c15c2c995a/Assembly 233–249 combine (2) and
  s11:inspection, keeping $M_{12}$ on the separate sporadic branch.
  See also CGT/Harada80/Leaf 78–90, CGT/Hall82/Leaf 26–38 and
  LocalAnalysis/UniquenessCase/PartOne/Theorem82/CaseTwoC4 582–599.
  Inspection uses maximal 2-local $M=N_X(K)$ with self-centralizing
  $O_2(M)$. Apply P/QuatLieCITLift 32–74 directly at $P_0=O_2(K)$.
  P/TightR4Reduce 110–146 restricts to $H\le X$ and Q/TL3Induct
  92–115 needs only strict rows for a new marked step. This preserves
  $P_0\le L_0=\theta_i(R')$ at the given sign. P/QuatLieLarge 122–162
  chooses that factor by incidence, onto by normality. The final
  $Q_8$ tests concern the original Sylow group of $K$.

## Coefficients

The [source note](../T11.md) §4 and [Clifford calculation](Clifford.md)
use finite field arrays even in variable dimension. For exceptional signs
M/ClassicalIsFundamentalE7Conj 57–94, 140–220 uses [Lang](../T03/Lang.md)
on the connected kernel-root group with torus in fixed matrix type.
Solving $a^{-1}wF(a)w^{-1}=u$ corrects $gF(g)^{-1}=uw$ to $w$.
Auxiliary tuples may need larger finite extensions ([field interpretation](../../../Transfer/Fields.md)).
For diagram order $j$, $F^j$ is plain $Q^j$-power. Fixed entries thus
descend, and each orbit parameter of length $d$ satisfies $c^{Q^d}=c$.
LieType/Chevalley/OddDiagramFrobeniusFixedDerived 98–200 leaves an abelian
torus quotient, with reverse derived inclusion by perfection. The images
in M/ClassicalIsFundamentalTwistedE6Model 25–76 and M/ClassicalIsFundamentalTrialityD4Model
28–83 are precisely these derived groups. For instance, P/QuatLieLTExcTw
230–279 uses the trivial model center at three to obtain injectivity,
so the image centralizer is the intersection with the derived group.
The Phan coset counts and
small permutation tests in §§5.4, 7 are fixed closed inputs. Ordinary
finite group comparisons are used as cited. I found no outstanding
transfer implication at the applications above.
