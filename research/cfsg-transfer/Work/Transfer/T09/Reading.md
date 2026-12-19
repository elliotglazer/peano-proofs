# Centralizing fours and the ambient group

Use $K=C_H(A)$, $Q=A/Z(A)$ and $X=\langle A^H\rangle$ as in the
[paper section](section.tex). At AxiomMath/CFSG
a41915e0ff87cecea74bdae2913db9b498a39c90 paths below are under
CFSG/LocalAnalysis/ComponentClassification unless prefixed by O
(LocalAnalysis/OddStandard), S (StandardComponent/AschbacherSeitz)
or given in full. R abbreviates the file prefix RankTwoSporadic.

## Where the simple-group conclusion applies

At [T08's rank split](../T08/section.tex), StandardRecognitionCatalogRoute
923–949 disposes of unbalance **before** applying RankTwoStandardAssembly
42–97. Now $O(C_G(u))=1$ for every involution. The even centralizer
forces $1<A<G$, so the proper-section data label $Q$. Simplicity gives
$O(G)=1$, nonnormality and $X=G$. Compose each output map with the
inverse of the inclusion $X\to G$. In RankTwoStandardDefs 51–93 the
alternating output has degree $m+4\ge9$, the $J_2$ branch has $m=5$,
and the $M_{12}$ branch needs $X\ne G$. The other four images are
$\mathrm{Suz},\mathrm{He},\mathrm{Ru},\mathrm{Co}_1$.

In the crossing lemma the odd kernel on $A^g$ is normal in $C_K(u)$.
It lies in $O(C_K(u))$, characteristic in $C_K(u)$ and therefore
normal in $C_G(u)$, hence trivial. Thus $C_K(u)$ embeds on $A^g$
and $C_G(u)/C_K(u)$ on $A$. By perfectness both actions descend
faithfully modulo the respective centers. This gives the fixed
bound $|C_G(u)|\le(|Q|!)^2$ for sporadic $Q$.
For $M_{12}$, Asc76S5Dihedral 240–248 and RM12EndOverlap 432–509
give the elementary Sylow overlap in the two cases. A nonidentity
element in the kernel on the outer group of order two suffices.
ROddCore 186–206 carries the proper-section assumption only through
the preliminary quotient. The subsequent bounded comparison uses
the local conditions of the [source note, §9](../T09.md).

Two broader source binders occur inside independently bounded
implications. O/SmallF3/HypA2/EndRankQuat 13–24 has balance explicitly
(EndDataDefs 37–40). O/SmallF3/Omega/S7FStdRk2 15–27 omits it.
AschA1 at Omega/Defs 55–57 only concerns components. Use the ordinary
small-field implication of [T14 §2.1](../T14.md) at Wire/Top 377–509.
Likewise LocalAnalysis/EvenSporadicStandard/Frontier/HSSection5Inputs
60–85 uses HSStd/S5Thm38 41–67 and HSStd/Zassenhaus/OuterPumpKill
47–54 inside [T16 S1–S3](../T16.md). These closed implications do
not require passing the restricted proposition to an unrestricted binder.

## Transport and descent

Let $N=O(H)$ and let $E\le K$ be a four-group. By coprime generation
$N=\langle C_N(e):e\in E^\#\rangle\le N_H(A)$ by tight embedding.
Thus $[N,A]\le N\cap A\le Z(A)$, and perfectness gives $[N,X]=1$.
In $H/N$, the preimage of the normalizer of $\bar A$ is $N_H(A)$
since $(AN)^{(\infty)}=A$ by odd-order solubility. The preimage of
its centralizer is $K$ by central displacement on $A$. Hence
nonnormality, normalizer equality and odd intersections descend,
and $E$ injects. Commuting images of $A,A^h$ would have commutators
in $N$ centralizing both, impossible by perfectness. The map
$aZ(A)\mapsto\bar a Z(\bar A)$ is an isomorphism by the same argument.
See ROddCoreBasic 77–153 and ROddCore 68–181.

The image of $X$ is the new normal closure, with odd central kernel.
For degree three over four its simple image forces the kernel to
equal $Z(X)$. The fixed perfect-cover tests give order dividing three
for Suz and one for He. In the latter case the four in the center of
the marked image lifts isomorphically since $A\le X$. RankTwoL3FourReduce
49–160,174–239 first proves the odd-core-free implication at order $k$
using the strict prefix, then the general implication using the quotient
of order **at most** $k$. Use all marks and separate positive model
tests at $f=2$ and $f>2$ as in the paper's marked induction.

The strict call at AS81Step18Fix 107–175 and AS81Step18NoHolt 18–43
uses $1\ne W=O(C_H(z))\le D=O(K)$. Then $N_H(W)<H$ contains $A$
and the frame four in $C_H(z)$, preserving standardness by restriction.
If it normalized $A$, so would $C_H(D)$. Step 17 supplies
$n\in N_H(D)-N_H(A)$. Both $A^n,A^{n^{-1}}$ centralize $D$, so
$A,A^n$ normalize one another. Distinct mutually normalizing
quasisimple groups commute, a contradiction. This smaller normalizer
has odd core.

The other restriction $XR$ (AS81Reduce 19–61, S/BenderNF 75–207)
retains a Sylow $R$ of $K$. Here [T13 A5 §2](../T13/A5.md)
gives simplicity of $X$ independently of the later alternating-five
identification. Thus $A$ stays nonnormal, its closure is $X$ and
$O(XR)=1$ since $XR/X$ is a two-group. In [T13's embedding
argument](../T13/Embedding.md) §§2–3 the permutation test precedes
the crossed Sylow construction. The four obtained in $A\cap K^g$
conjugates into $C_X(A)$. In CGT/PushingUpLit/CGT6K1/Rank2 61–84
the simple ambient gives $X=G$. At exponent two apply T13 to
$\mathrm{PSL}_2(4)$. At larger exponents the linear exclusion of
[§5](../T09.md) needs no balance. [T07 §5.3](../T07.md) uses
the earlier subgroup arguments of §3, with the induction restricted
to the generated join before comparing orders.

In S/ExceptionalNF 80–100,134–148 the configuration proves standardness
and nonnormality of $L=E(C_A(U))$ in $B=C_H(U)$ before quotienting.
The original four centralizes both $U$ and $L$, and $B<H$ since
$U\ne1$ and $Z(H)=1$. A central involution would lie in every $K^g$.
In the degree-three triality case first force $f=2$ in $B/O(B)$.
Apply the general conclusion again **in $B$**. Odd $Z(L)$ rules out
He. For $J=\langle L^B\rangle$, $J/Z(J)\simeq\mathrm{Suz}$ and
$C_B(J)$ is odd by tightness and nonnormality. Thus the elementary
Sylow of $K$ embeds on $J/Z(J)$ by perfectness. The prescribed
$3$-element of $A\cap B$ normalizes $L$ and centralizes that Sylow.
RankTwoExceptionalDefs 193–201 and RankTwoExceptionalSuz 128–206
give inner action modulo $Z(L)$, hence on $L$, contradicting the
mark (S/ClassicalNF 75–132).

[T14's terminal pair](../T14/section.tex) transports $K/O(K)$ with
center of order 16 in O/HigherRank/BlowUpA 29–65. Only after
standardness and quasisimplicity does the marked quotient become
$K/Z(K)$. Line 50 bounds rank in $K$. Split again on $C_G(K)$.
The four branch and [T06 §6](../T06.md), GS79bSec5/CanonicalRoute
2142–2147 and GS82CIInputsL34 32–51, need just the degree-three
result with $O(G)=1$ and $X=G$ (O/ChildL34 36–69).

## Two exclusions before balance

CanonicalRoute 2075–2077 uses GrSLitL34Sec5SPumpUpFour 20–66.
GrSLitL34SuzStdRank 17–41 and GrSLitL34Sec5SStdCentralizer
103–128,211–221 invoke the Suz and O'Nan exclusions with $O(G)=1$
but without the crossing lemma's centralizer hypothesis. Use the
following argument on the given ambient table.

Put $P=\operatorname{Inn}(Q)\le W=\operatorname{Aut}(Q)$.
First use the fixed inner-action test of [§9](../T09.md), then
AS76bSec3Config 86–112,164–191 to get elementary Sylows $R,T$
of $K,K^g$ normalizing $A^g,A$ respectively, $K^g\ne K$.
In the action on $Q$, $T$ embeds with image $F$ by odd intersection.
Let $M$ be the image of $K^g\cap N_G(A)$. For $1\ne t\in T$,
$C_P(\bar t)'$ normalizes $M$. Indeed commutators of lifts in $A$
centralize $t$ by central displacement and hence normalize $K^g$.
Thus $[F,\langle C_P(v)':v\in F^\#\rangle]\le M\cap P$,
whose Sylow $F\cap P$ is elementary. Both alternatives of RDefs
23–28 fail. RYCriterion 154–229 and RONan 283–299 exclude O'Nan.

For Suz the fixed tests RSuzCheck 22–29, RSuzEnd 23–38 and
REndgame 372–385 give, up to conjugacy, $F=E_0\le P$ with
42 fixed points on 1782 letters for each nonidentity member.
Each $1\ne t\in T$ splits as an $A$-element times a Sylow element of $K$
by projecting to $K/Z(A)$. Hence its action has an involutory lift.
Removing the odd part of $Z(A)$, the double-cover test would make every such
lift square to a nontrivial central involution if the remaining center
were nontrivial. Thus $Z(A)$ is odd (REndgame 225–370).

Choose the fixed $e_0\in E_0,a_0\in P$ with
$[E_0,E_0^{a_0}]=1$, $e_0^{a_0}\notin E_0$, and
$e_0e_0^{a_0}$ a depth-three derived commutator of eight members of
$C_P(E_0)$. Lift to $t\in T$, $a,b_1,\ldots,b_8\in A$.
Then $[T,T^a]\le Z(A)$ is trivial by oddness, since
these central commutators have square one. The involution $u=tt^a\in A$
differs from the lifted word by an odd central element, hence is a
power of the word. The first commutators centralize $T$,
hence normalize $A^g$, and centralize $R$. On $A^g/Z(A^g)$ identify
the image of $R$ with $E_0$ by the same census. Since $W'\le P$,
the second commutators land in $C_P(E_0)$ and $u$ in its derived
group. But $K^{ga}\ne K^g$, else the commuting Sylows $T,T^a$
coincide. As $T^a$ centralizes $t$, it normalizes $A^g$. The census
there gives 42 fixed points for $t^a$, hence for $u$, forbidden in
$C_P(E_0)'$ (REndgame 386–728). Only the fixed model and cover
tests are closed calculations. With $s=|Q|$, the $s^2$ central
section defects generate the kernel of a perfect cover, and transfer
kills their $s$th powers. This bounds each cover by $s^{1+s^2}$.
The lifts and actions use finite search in the supplied groups.

## Integral multiplier comparison

The separate multiplier application in [the paper](../transfer.tex)
uses [Cohomology §4](Cohomology.md) on integral cycles. The offset
$-c(1,1)$ gives the correct identity in the defect group. A cycle
difference equal to rows plus $hd$ has $\partial d=0$ by integral
torsion-freeness. Summing the bar relations then kills $hd$.
Reducing the cycle equation modulo $h=|X|$ first would admit extra
classes, already for the cyclic group of order two with zero multiplier.
