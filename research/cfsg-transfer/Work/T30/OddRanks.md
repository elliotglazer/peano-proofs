# B7 and B8 on the original table

Use [A3 and A6](Assembly.md) at $e(G)=3$ or $e(G)\ge4$. Write $r_p$ for elementary abelian rank. Local rank $e_p(G)$ is measured in the entire normalizers of nontrivial $2$-subgroups. Equalities with $r_p(G)$ below are proved or explicitly assumed. In particular $K_C(G)$ is never applied to a join of normalizers without first proving the join proper.

## 1. The common tests

For odd $p$ with $e_p\ge3$ and $P\in{\rm Syl}_p(G)$, set
$$
 \begin{aligned}
 A(P)&=\langle N_G(X):X\le P,\ r_p(X)\ge2,\ r_p(XC_P(X))\ge3\rangle,\\
 \Gamma_{P,j}&=\langle N_G(X):X\le P,\ r_p(X)\ge j\rangle.
 \end{aligned}
$$
Let $W(p)$ mean $A(P)$ lies in a full $2$-local. By [Graph](../../B7/Graph.md) this is equivalent to $O_2(A(P))\ne1$. The weak core $A(P)$ is the stabilizer of the component of the triples of $P$ in the graph of elementary groups of rank three with edges along common planes. A line, plane or triple has order $p,p^2,p^3$ respectively. A single choice of Sylow group suffices by conjugacy. Since $X=P$ occurs in the test, $P\le A(P)$. Thus
$$
                         W(p)\implies r_p(G)=e_p(G).
$$
In general $A(P)\le\Gamma_{P,2}\le\Gamma_{P,1}$, so containment of the weak core in a given subgroup does not supply containment of either larger core. At $p=3$ and $r_3(G)\ge4$, [T25 Planes](../T25/Planes.md) proves equality with the middle group.

For an elementary abelian $p$-group $E$ of local rank in a $2$-local, and a binary module $A$ normalized by a $2$-group $D$, the quantities $r_p(E)$, $r_2(D)$ and $d_A(D)=\dim A-\dim C_A(D)$ have distinct meanings. In tests on an elementary image of a subgroup of a quotient it matters whether the preimage is required to contain an elementary subgroup with that image.

## 2. Rank three

Put $S=\{p:e_p=3\}$ among odd primes. Select $S_*$ as the set of members above five when nonempty, otherwise $\{5\}$ if possible, otherwise $\{3\}$. Part I has a member of $S$ above three. In Part II, $S=\{3\}$. Let $L$ mean $W(p)$ at **every** selected prime.

### 2.1 Local cores

If $L$ holds, $r_p(G)=3$ at all selected primes. A sufficient intermediate statement is the uniqueness condition in [B7 §4](../../B7/B7.md). It needs a maximal full $2$-local $H$ containing $\Gamma_{P,2}$, with
$$
       r_p(X\cap H)\ge2\ \Longrightarrow\ X\le H
                \quad\text{for every full }2\text{-local }X,             \tag{U}
$$
and one of $\Gamma_{P,1}\le H$, the exceptional clause B at $p\ge5$, or clause C at $p=3$. The first alternative gives strong $p$-embedding by the Sylow intersection argument. [T21 B](../T21/ClauseB.md) with [Actors](../T21/Actors.md) excludes clause B on precisely these additional hypotheses. [Isolation](../../B7/Isolation.md) gives the first alternative from clause C. Thus one such selected prime with the full uniqueness conclusion suffices if the following strong-embedding exclusions are available.

The implication from $L$ to those stronger premises is separate. [T21 Escape](../T21/Escape.md) maximizes the $p$-part and then the core order in the escaping case treated there. [Constrained](../T21/Constrained.md) forces an almost simple quotient on the original side when the escaping quotient is constrained. [Commutator](../T21/Commutator.md) addresses the two-constrained obstruction using the priority of the prime. The remaining almost simple configurations and the derivation of the full containment and alternatives must be checked before deleting $L$. [T21 Sections](../T21/Sections.md) treats the actual escaping quotient. For $p\ge5$ with constrained escaping quotient, [Classical](../T21/Classical.md) precludes alternating and classical indices on the simple socle of the original quotient. The remaining indices, or a nonconstrained escape, are separate.

### 2.2 Strong embedding at the selected prime

Require a strongly $p$-embedded maximal full $2$-local $H$ satisfying (U). Then $H$ contains a Sylow $p$-subgroup of $G$ by normalizer growth. Let $K=O_{p'}(H)$, $D=H/K$, $T\in{\rm Syl}_2(H)$, $U=T\cap K$, $\Sigma=TK/K$ and $A=\Omega_1 Z(U)$. Do not assume $T$ Sylow in $G$.

* [T22](../T22/PROJECT.md) covers the target at $p\ge5$ and the separate target at $p=3$ with $\Sigma$ nonabelian. At three [22.2](../T22/TwiceAny.md) assumes a rank-three $3$-subgroup normalized faithfully by $\Sigma$ in $D$ and a nontrivial involutory action on $A$. In the displayed circumstances it produces the small displacement, with [plane transport](../T22/TransportPlane.md) using the specified commuting subgroup. At $p\ge5$ [22.6](../T22/Active.md) assumes the action on an odd rank-three group modulo the kernel on a central space is faithful, plus one of its two normalizer conditions. It uses T26 N and M1–M2 specialized to rank three, with $e_3\le3$. [22.7](../T22/Kernel.md) takes a rank-three $p$-group normalized faithfully before this quotient and bounds the two centralizers in its statement. [22.8](../T22/OneMore.md) further uses the inactive and strict displacement assumptions to get an elementary quadratic subgroup with displacement exactly one above rank. The existence of the normalized group, the other kernel configurations and the ensuing exclusions must all be supplied for an application.
* At $p=3$ with $\Sigma$ abelian use [T23](../T23/PROJECT.md). For $R=O_3(D)$ split by parity of $C_D(R)$. [T23 M](../T23/Mixed.md) treats $D=P_3\rtimes\Sigma$ with $P_3$ Sylow at three and $\Sigma=C_{2^a}\times C_2$, $a\ge2$, using [the natural action](../T23/Natural.md) and [the strict bound](../T23/Strict.md). This requires that decomposition. With $C_D(R)$ even, [T23 E](../T23/Even.md) uses VI.1.3, the index-5 result or the order and action at $q=3^f$ from the [abelian route](Cases.md). The latter input is weaker than final Ree identification. E yields $D=(R\rtimes\Sigma_0)\times D_*$ with $k$ simple factors in the specified $D_*$ and $k+r_3(R)=3$. [Return](../T23/Return.md) and [Weights](../T23/Weights.md) exclude the conjunction $J(T)\le U$, $C_G(\Omega_1 Z(T))\le H$ there. Retain the other structural possibilities, including failures of these extra conditions and any complement types not handled by the preceding calculations.

These are local restrictions. The strong-embedding branch is discharged only when the remaining cases give a contradiction or $C(G)$.

### 2.3 Nonlocal cores and the model list

If $L$ fails, fix a selected failing prime. [T21 Radical](../T21/Radical.md) gives trivial radical of every overgroup of $A(P)$. If $r_p(G)=3$ these overgroups are almost simple. The socle of a **proper** one has its own answer by A2. The possibility $A(P)=G$ remains. In particular $r_p(G)>3$ suffices for failure, without forcing a model.

The following is the conditional target list of [B7 §3](../../B7/B7.md). The rank split is exhaustive. The assertion that one of the indicated answers exists in each row is a substantive additional step, not inferred from the numerical split.

| Part | Full ranks at selected primes | Proposed outcomes, $q=2^f$ |
|---|---|---|
| I | Some at least four | $\operatorname{PSU}_5(q)$, $f\ge4$ |
| I | All three | $\operatorname{PSL}_4(q)$ or $\operatorname{Sp}_6(q)$, $f\ge3$, or $\Omega^-_8(q)$, $f\ge2$ |
| II | At least four | $\operatorname{PSU}_5(2),\operatorname{PSU}_5(8),\operatorname{PSU}_6(2),\operatorname{Sp}_8(2),\Omega^+_8(2),F_4(2)$, Co2, Th |
| II | Three | $\operatorname{PSL}_4(4),\operatorname{Sp}_6(4),\Omega^-_8(2),\operatorname{PSL}_6(2),\operatorname{PSL}_7(2)$ |

Use the derived projective models for the orthogonal groups. Require the actual prime set and full ranks in [LocalRanks](../../B7/LocalRanks.md), not merely lower bounds. In each row with all selected ranks three a disconnected triple graph at a selected prime contradicts **every proposed model**, by [ModelCores](../../B7/ModelCores.md). Therefore such a graph must be excluded or treated by another route. The list supplies a sufficient strategy for B7. An independent proof of $C(G)$ need not prove this more specific outcome assertion.

[T24](../T24/PROJECT.md) reduces the classical recognition assumptions as follows. In each case the relevant subgroup is in $G$ with its stated action, or the centralizer is the full one.

| Required local object | Indexed output at tag two |
|---|---|
| [An affine subgroup](../T24/Linear.md) $V\rtimes\mathrm{GL}_m(q)$ and containment of the centralizer of one nonzero translation. Here $m=3,q\ge4$ or $m=5,6,q=2$. | $(0,m,2,f)$ |
| [A matching centralizer](../T24/SymplecticSix.md) of a $2$-central involution in $\operatorname{Sp}_6(q)$ at $q\ge4$, or the stated point normalizer | $(2,3,2,f)$ |
| [A transvection centralizer](../T24/UnitaryCentral.md) of $\operatorname{PSU}_5(q)$ at a $2$-central involution, or its stated full point normalizer | $(1,4,2,f)$ |
| [One involution centralizer](../T24/Binary.md) isomorphic to the corresponding transvection centralizer in $\operatorname{PSU}_6(2)$ or $\operatorname{Sp}_8(2)$, with its fixed matrix checks | $(1,5,2,1)$ or $(2,4,2,1)$ |
| [An orthogonal point stabilizer](../T24/Orthogonal.md) with the translation normalizer, containment at a second-type element, centralizer index at most $q+1$ at a root element, and the two fusion tests in O1 | $(5,4,2,f)$ or $(4,4,2,1)$ |
| [Four marked node groups](../T24/Four.md) generating $G$ with each pair matching the prescribed eight-generator model | $(9,0,2,1)$ |

The two additional outcomes of [T24 E](../T24/Exceptional.md) are tag three at 16 or 23. They use respectively two generators satisfying the ten relations, or eight satisfying the 39 relations, on the original table. [T29 K](../T29/Conway.md) and [T11 T](../T11/Thompson.md) are needed here in the output direction.

The missing step is to produce the applicable object and any required tests from the measured ranks and local data, or identify another output. The other proposed outcomes need the actual group at $(9,0,2,1)$ for $F_4(2)$, or literal output at 16 or 23 respectively. An input bound in [T29](../T29/Catalogue.md) does not give those ambient witnesses.

## 3. Larger ranks

Write $\beta_j=\{p\text{ odd prime}:e_p\ge j\}$. Assume $\beta_4\ne\varnothing$. The following alternatives target $C(G)$ on this whole domain. The steps called GL A, B, C below denote the **remaining implications** of [SourceRoute](../../B8/SourceRoute.md). The fact that they have been stated in an external formal development is not a proof of the required internal arithmetic versions.

### 3.1 Independent binary entries

At any $p\in\beta_4$, [T25 R](../T25/Radicals.md) takes a nontrivial normal odd subgroup in $A(P)$ to $p=3$, $e_3=4$ and the binary hypothesis in §3.3. One may therefore continue the other routes assuming $O(A(P))=1$ for all these primes, conditional on that entry and its recognition. [OddTest](../T25/OddTest.md) uses, in particular, a nontrivial common odd core over all the lines of a hyperplane of a local elementary group $E$ of rank $e_p$. It also gives the binary input, without the weak core assumption.

For such an $E$, consider extensions by a larger elementary subgroup **containing it**. By [T25 Constrained](../T25/Constrained.md), with $Y_F=C_G(F)/O_{p'}(C_G(F))$, an extension gives either the binary hypothesis at three or a subgroup $F\le E$ of rank $e_p-2$ with no nontrivial subgroup $B\le F$ satisfying $C_{Y_B}(O_p(Y_B))\le O_p(Y_B)$. Then $Y_F/\bar F$ has rank at least three, with the stated local rank bound for elementary subgroups having elementary full preimage. This is a proper-subgroup section by $F\ne1$. It need not have characteristic two type. Without an extension the constrained-subgroup conclusion is instead containment of the indicated invariant $p'$-groups in the $p'$-kernel. Neither assertion by itself gives GL B.

### 3.2 The weak-core split

If some $W(q)$ fails, choose $m$ maximal among the $e_q$ at failing primes in $\beta_4$. Then $W$ holds on $\beta_{m+1}$. For a local elementary group $E$ of rank $e_p$ and plane $D\le E$ set
$$
              \Delta_p(D)=\bigcap_{1\ne x\in D} O_{p'}(C_G(x)).
$$
Let $\Delta_0(p)$ assert for **all** such $E,D$ that $\Delta_p(D)$ has odd order for $p\ge5$, and $[\Delta_p(D),E]$ has odd order for $p=3$. GL B would give $W(p)$ or $\Delta_0(p)$ for every $p\in\beta_m$. At the chosen $q$ this forces $\Delta_0(q)$. GL A would then give a possibly **different** prime $p$ with $e_p=m$ and $\Delta_0(p)$ and either the binary input at $p=3$ or the complete marked standard-type data at $p$. All marked subgroups, normalizers and bounds in the next step must be those for this new choice. [T25 Signals](../T25/Signals.md) reconstructs a compatible system of binary subgroups on the marked lines. It needs equivariance under $A(P)$ and $C_{D_L}(J)\le D_J$ at all paired lines. Obtaining the requisite nontrivial system or the specified oddness conclusions, then the marked data, is the unresolved bridge. [T25 Completion](../T25/Completion.md) supplies one sufficient test for a soluble system on an elementary group of rank $m$. At some $1\le j\le m-2$ all rank-$j$ intersections must have Fitting height at most $m-1-j$. [TwoPrimes](../T25/TwoPrimes.md) drops the height condition when all line groups involve only two fixed primes. These conclusions require the fixed-input inclusions, solvability of the line groups and the indicated $p'$ property before completion.

If $W$ holds throughout $\beta_4$, the proposed GL C step requires the full uniqueness alternatives, with their prime choice and all exceptional clauses. For the [T26 domain](../T26/PROJECT.md), supply a strongly $p$-embedded maximal full $2$-local $H$ satisfying (U), $r_p(H)=e_p\ge4$, taking $p=3$ whenever $e_3\ge4$. The exceptional alternatives need their own proofs of exclusion or conversion to this input. The B7 priority rule differs.

Use $T,U,\Sigma,A,D$ from §2.2. [T26 N](../T26/Normalizer.md) takes [U3](../../HighRank/large/UniqueThree.md) and the [plane normalizer](../../HighRank/large/PlaneNormalizer.md) as indicated to give $r_p(N_D(\Sigma))\le1$, so $D$ is even. [T26 L](../T26/Large.md) applies at either priority with $U_*$ normal in $T$ containing $O_2(H)$ and with the given rank-three normalizer. On $A_*=\Omega_1 Z(U_*)$, $S=T/U_*$, it excludes the conjunction of $d_{A_*}(B)\ge32r_2(B)$ on all elementary images of elementary subgroups and $d_{A_*}(b)>\max(8,4\log_2|S|)$ for every involution of $S$.

For $p\ge5$ [T26 K](../T26/KernelRank.md) with its [verification inputs](../T26/Verification.md) excludes any $p$-subgroup of $D$ of rank at least three normalized faithfully by $\Sigma$. It uses the strict and equality cases of [T26](../T26/README.md), including [22.10](../T22/Layers.md), [22.11](../T22/Ratios.md) and the rank-three extension under the **B8** rank and priority hypotheses. Thus $C_D(O_p(D))$ has even order and $E(D)\ne1$. This implication alone does not exclude that nontrivial layer or prove the $p=3$ alternative. It does not automatically apply on the B7 domain.

### 3.3 The binary case

The sufficient input of [T27](../T27/README.md) here has $\max e_p\ge4$, a maximal full $2$-local $M$ with $r_3(M)=e_3$ and all characteristic abelian subgroups of $Q=O_2(M)$ cyclic. This allows the rank-four prime to differ from three. For the T25 entries choose the maximal full local **before** proving cyclicity. The stronger conclusion that all $E$-invariant abelian subgroups of its core are cyclic supplies this, since $E\le M$ normalizes $Q$. No property is transferred to a larger core by inclusion. This route needs neither $\Delta_0(3)$ nor $K_C(G)$. [Conway §§1,6](../T27/Conway.md) gives $M=C_G(x)$, $Q$ extraspecial of order $2^{1+2w}$ with $w\ge4$.

| Test | Conclusion with the cited recognition and comparison inputs |
|---|---|
| $w=4$ | Literal position 15 via [the fixed computation](../T27/Replay.md) and the ambient identification of Conway |
| $w\ge5$, $x^G\cap Q=\{x\}$ | [Weak](../T27/Weak.md) gives $\operatorname{PSU}_{w+2}(2)$ at $(1,w+1,2,1)$ |
| $w\ge5$, $x^G\cap Q\ne\{x\}$ | [Opposite pairs](../T27/OppositePairs.md) and [selection](../T27/SharedSelection.md) feed [orthogonal](../T27/Orthogonal.md) or [exceptional points](../T27/ExceptionalPoints.md), [charts](../T27/Charts.md), [fusion](../T27/Fusion.md), [lifts](../T27/Lifts.md) and [closure](../T27/ExceptionalClosure.md) |

In the last row $w\ge6$ is even. The orthogonal case uses the sign of the second quadratic form on the tensor factor to choose row 4 or 5 at rank $(w+4)/2$, $p=2$, $f=1$. At $w=10$ the two exceptional determinant models use rows 6 and 11. At $w=16$ the Pfaffian uses 7 and at $w=28$ the last cubic uses 8, all at rank parameter zero, $p=2,f=1$. This dispatch uses the geometry, equality of the full generated group and the indexed fixed-group calculation. The bounded replays and identifications are supplied in [T27](../T27/README.md), separately from existence of the required local.

### 3.4 Marked standard type

[SourceRoute §4](../../B8/SourceRoute.md) requires the full configuration, including the specified neighboring components and their markings. [T28 A](../T28/LinearRoots.md) gives a direct split linear implication for $d=k+2\ge5$, $q=2^f$, $p\mid q-1$. It needs two aligned charts on $d-1$ coordinates with the marked common block on $k$ coordinates and the conjugate-mark compatibility. Use [LinearCover](../T28/LinearCover.md) to obtain homomorphisms from the special linear groups on the stated perfect central-extension input. The compatibility of the two maps does not follow from separate existence.

For the subsequent application require cyclic $p$-subgroups of $C_G(L)$, $e_p\le d-1$, the marking group $B$ of [P1](../T28/LinearLayer.md) containing the endpoint plane $E$, with $C_B(K)=E$ on the shared block, and its specified neighbor containment. [T25 LinearPump](../T25/LinearPump.md) supplies entry at unequal mixed scalings. [Unequal](../T28/LinearUnequal.md) and [Five](../T28/LinearFive.md) use this with the common choice of scalar for the two marks, including $(k,p)=(3,3)$. With these inputs the [fusion](../T28/LinearFusion.md), [extension](../T28/LinearExtension.md) and [normalizer](../T28/LinearNormalizer.md) arguments give $G=\operatorname{PSL}_d(q)$, tag two $(0,d-1,2,f)$. The earlier odd-index and ambient fusion tests need not be assumed separately on this strengthened route.

The shorter input [T28 I1](../T28/LinearInput.md) at a split $\operatorname{PSL}_n(q)$ mark with the full $S^*$ and specified GL83 data, $p\mid q-1$, $q=2^f$, gives $n-1\le e_p\le n$ and equality at the upper bound if $p\nmid n$. For $e_p=n$ it suffices that one coordinate plane has a single neighbor line and at least one such neighbor has the same simple quotient, or the line is conjugate to $\langle x\rangle$. [LinearMatch](../T28/LinearMatch.md) gives the common marking for that route. The answer is $(0,n,2,f)$ since the ambient natural dimension is $n+1$. The source exception at $q=2,p=3$ is outside this test.

[T28 N](../T28/Normalizer.md) also rules out a proper normalizer with the stated unique fixed coset for one $2$-central involution. Fixed points agree along commuting edges, and the relevant conjugacy class is connected. Keep the production of the requisite markings, the remaining neighbor and rank alternatives and the other standard types. In particular an internal subgroup isomorphic to a proposed group does not give $C(G)$ without the full ambient comparison.

## 4. Arithmetic

For $n=|G|$ all prime selections run over integers through $n$ and use subgroup masks of length $n$. The triple graph has at most $2^n$ vertices. Its closure and the line incidences use bounded iterations on these masks. Joins and commutators are subgroups generated inside the original table. Actions, ranks, marking and transport are functions on finite lists or on the specified matrix fields. Determinant and form calculations can use the parameter bounds in the indexed specification once a model size is controlled. For the variable classical charts a translation group already gives $q\le n$. Numerical tests on fixed presentations are separated from ambient witness formation as in [A1–A2](Assembly.md). There is no appeal to an order-unbounded enumeration of presentations or to a truth predicate for the external source.
