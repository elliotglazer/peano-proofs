# Signalizers in the retained rank-three and large-rank arguments

**Scope.** This checks the signalizer steps of [T21](../T21.md), [T22](../T22.md), [T23](../T23.md) and [T25](../T25.md) on the branches used for exhaustiveness. Paths in the text start at [CFSG, revision a41915e](https://github.com/AxiomMath/CFSG/tree/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG) and omit `.lean`. Write P for `RankThree/PartOne/`, R for `RankThree/PartTwo/`, T for `RankThree/Theta/`, U for `LocalAnalysis/UniquenessCase/PartOne/Theorem82E3/` and S for `HardMathSupport/Solomon/Coordinator/`. Each application below uses the mathematical theorem of [T02 §§1–2, 5–9](../T02.md), with the local hypotheses supplied at the specified call. This is conditional on the local group and model results cited there and in the respective branch arguments.

| Consumer | Operator and indices | Sufficient input for completion | Output used |
| --- | --- | --- | --- |
| T21, the $A_{10}$ case of 8.2 | order $27$, lines | K-groups on all values in a section of a proper 2-local | order prime to three |
| T22, §9 | odd $p$, order $p^3$, lines | 2-group values | 2-group containing the plane subgroup |
| T23, 11.6 | order $27$, lines | 2-group values | a 2-group for the normalizer test |
| T23, 12.10, 13 and 15.10 | order $27$, lines | soluble $3'$-values | solubility and $3'$ order of the plane subgroup |
| T23, 14.6 | order $27$, lines | K-groups on all values inside the specified $Y$ | exact fixed groups. The identification of the join with $Y$ uses fixed-point generation |
| T25, Theorem One, Case I | odd $p$, rank $m\ge4$, planes | K-groups on all ordinary values | order prime to $p$ |
| T25, Cases II, IV | $p=3,5$ with $m\ge5$ in II, $p=3$ with $m=4$ in IV, planes | K-groups on all enlarged values | order prime to $p$ |

For each row marked K-groups the implication is available with just soluble completion if one separately knows that **every** value is soluble. No such extra assumption is used here. In particular a $3'$-group need not be soluble. The rows describe the premises at the indicated calls, without asserting necessity of a particular proof of their conclusions.

## 1. Arithmetic and scope of the catalogue

Let $G$ be the current simple table, $n=|G|$. In a call on $X$ let $A$ be elementary abelian of rank $r$ at $p$, acting by conjugation. The indices are all subgroups $D\le A$ of order $p^k$, $k=1$ or $2$, and $r\ge k+2$. For each such $D$ check
$$
 K_D\le C_X(D),\quad p\nmid |K_D|,\quad A\le N_X(K_D),\qquad
 C_{K_D}(D')\le K_{D'}\quad (|D'|=p^k,\ D'\le A).
$$
Write $W=\langle K_D\rangle$. At $k=1$ a family indexed by nonidentity elements gives the same system, since two generators of one line have the same centralizer and balance gives both inclusions. Extend any total function off its required indices by the trivial subgroup. Exactness means $C_W(D)=K_D$, with either orientation of the equality. These are the interfaces at `Milestones/CL_LIT_signalizer_functor_theorem` 18–40, 46–55 and `S/SignalizerFunctor` 14–30. The join is invariant since all the generators are. If all values are soluble the soluble theorem suffices. If all are 2-groups and $p$ is odd, for each prime $q\mid |W|$ choose an $A$-invariant Sylow $q$-subgroup $V$ of $W$. It exists by orbit counting on Sylow subgroups since $p\nmid |W|$. Fixed groups of hyperplanes of $A$ generate $V$, so some $C_V(D)$ is nontrivial. Exactness puts it in a 2-group and hence $q=2$. This also covers $W=1$ by the empty prime test.

**Catalogue transport.** `Foundations/KCore` 26–40 and `LocalAnalysis/SectionRank/NativeKGroup` 85–103 distinguish the two quantifier domains. An input `KProper` gives the nonabelian simple sections with numerator strictly inside $G$. The native `IsKGroupCat` on a value $K$ includes **all** simple sections $J/I$ with $J\le K$, including $J=K$. At the direct calls $K\le G$ and $p\mid |A|\mid |G|$, so $p\nmid |K|$ gives $K<G$. At the quotient call let $\pi:H\to X$ be the epimorphism with $H<G$. Use
$$
        I^*=\pi^{-1}(I)\ \trianglelefteq\ J^*=\pi^{-1}(J)\le H<G,
   \qquad J^*/I^*\longrightarrow J/I,\quad uI^*\longmapsto\pi(u)I .
$$
This bijection supplies the transport of witnesses in either direction. Repeating this operation handles nested sections. On abelian simple tables choose a generator and its prime cyclic coordinates. On nonabelian simple tables use the indexed answer and [T30](../T30.md), in the direction of `P/TCB/Final` 30–31. This converts markings of the given section. The transfer makes no inference of catalogue membership for an arbitrary automorphism group, the full join, or $G$ itself.

**Finite records.** Use [General §§2–5](../../../Transfer/General.md), [Induction I1–I3a, I5](../../../Transfer/Induction.md) and [LocalGroups LG-01–03](../../../Transfer/LocalGroups.md). Each subgroup mask and quotient here uses at most $n$ letters. Quotient projections and the displayed isomorphisms are tables on least representatives. One subgroup-valued family uses at most $n2^n$ bits and a family of subgroups at most $2^n$ bits. Closure of a list of values, including an empty list, uses the identity and at most $n$ strict enlargements under products and inverses. Core tests use normal masks and order, with derived series of length at most $n$ for solubility. These constructions commute with marked isomorphism. All occurrences of $p$ in an actual call satisfy $p\le n$. For the proper sections retain the positive witnesses from the prefix, composing the maps above. A finite mask with positive witnesses as in I2 suffices if a label test occurs inside a further induction. No bounded search through unspecified classification certificates is assumed.

In the general theorem every such simple section of a value has order prime to $p$. Its given model supplies McBride hypothesis A, hence the value satisfies B. In the reduction from planes to lines, the joins on planes through a fixed line inherit **B** by the first application to lines on a complement of rank $m-1\ge3$. The next application uses that same property. There is no need to classify these new joins. The two minima in [T02 §6](../T02.md) are for the near class and for B, using table order and then the sum of value orders. The class tests use the four explicit near models and finite action tests, independent of any general classification oracle. In particular a smaller family on the **same table** uses the inner induction, never the outer classification conclusion.

## 2. A common calculation for plane and triple comparisons

This calculation will also check the normalizer steps that accompany completion. Write $\Delta(E)$ for $\bigcap_{D\le E,\ {\rm rk}\,D=k}K_D$ and, for $E$ of rank $k+1$ inside an elementary abelian actor $A$, put
$$
        \alpha(E)=\langle [K_D,E]:D\le E,\ {\rm rk}\,D=k\rangle\vee\Delta(E).
$$
Here each $K_D$ is an $A$-invariant $p'$-group centralizing $D$. We use weak balance
$$
       [C_{K_D}(F),A]\le\Delta(F)\qquad({\rm rk}\,F\ge k),
       \tag{1}
$$
which follows by intersecting the weak inclusions at the rank-$k$ subgroups of $F$. These $K_D$ need not themselves be the balanced system being completed.

For a $p'$-group $Z$ acted on by an elementary abelian $F$ of rank $k+1$,
$$
       [Z,F]=\langle[C_Z(D),F]:D\text{ a hyperplane of }F\rangle .       \tag{2}
$$
Indeed $Z$ is generated by the $C_Z(D)$ by coprime generation. Each equals $[C_Z(D),F]C_Z(F)$ by coprime factorization. The common factor $C_Z(F)$ normalizes every commutator subgroup displayed, hence the right side of (2) is normal in $Z$ with trivial $F$-action on the quotient. The converse inclusion is immediate. This verifies the restricted generation input of `S/AlphaEngine` 54–56 without additional model assumptions. Factorization itself follows by counting fixed points in the invariant cosets of $[Z,F]$, each of size prime to $p$. It also gives $[[Z,F],F]=[Z,F]$.

For rank-$k$ $D$ anywhere in $A$ use (2) on $K_D$. At each hyperplane $D'\le F$, (1) gives $[C_{K_D}(D'),F]\le K_{D'}$, hence by commutator idempotence this subgroup lies in $[K_{D'},F]$. Thus $[K_D,F]\le\alpha(F)$. Now take another rank-$(k+1)$ group $E\le A$. For $Y=[K_D,E]$ with $D\le E$ we have $Y=[Y,E]$ and $Y=[Y,F]C_Y(F)$. Since $[Y,F]$ is normal in $Y$ and invariant under $E$, we get
$$
        Y\le [Y,F]\,[C_Y(F),E]\le\alpha(F).
$$
The last inclusion uses $Y\le K_D$ and (1). Finally $[\Delta(E),F]\le\alpha(F)$ since $\Delta(E)\le K_D$ for any one $D\le E$. It follows by factorization that
$$
        C_{\Delta(E)}(F)\le\Delta(F)
       \quad\Longrightarrow\quad \alpha(E)\le\alpha(F).                 \tag{3}
$$
This proves the comparison without applying completion at rank $k+1$. When it holds both ways for all $E,F$, and the values are conjugation-equivariant, $N_X(Q)$ normalizes the common subgroup for every $Q\le A$ of rank at least $k+1$. Choose $E\le Q$ of rank $k+1$ and compare $E$ and $E^g$ inside $Q$ for $g\in N_X(Q)$. There is no requirement that $g$ normalize $A$.

## 3. T21. Two kinds of signalizer argument

**The constrained centralizer.** The split in `LocalAnalysis/RankThreeTheoremC/SignalizerSplit` 16–82 concerns individual $p'$-subgroups, with the marked normalizer $P\cap(D C_G(D))$. At 50–53 the constrained implication uses `LocalAnalysis/AGLEmbedding/Signalizer` 108–114. Here is a bounded proof of precisely the result in `LocalAnalysis/RankThreeCoreUniqueness/PrimeComplementCore` 83–114, `SignalizerBaer` 12–23, 112 ff. and `CriticalReduction` 113 ff. in that directory.

Let $p$ be odd, $A\le H$ a $p$-group normalizing a $p'$-subgroup $Y\le H$, and suppose that every element of order $p$ in $C_H(A)$ belongs to $A$. In $H/O_{p'}(H)$ suppose there is a normal $p$-group $V$ containing its centralizer. Then $Y\le O_{p'}(H)$. Pass to that quotient. The order-$p$ hypothesis survives since a coset fixed by $A$ contains a fixed element by orbit counting. If the coset has order $p$, the lift has order $pm$ with $p\nmid m$. Raising it to a multiple of $m$ congruent to $1\bmod p$ gives a fixed lift of order $p$. In the quotient suppress bars. Each element of order $p$ in $C_V(A)$ belongs to $A$ and therefore centralizes $Y$, as its commutators with $Y$ lie in $V\cap Y$.

In fact for any $A,Y$-invariant subgroup $J\le V$ this last fixed-element condition implies $[J,Y]=1$. Induct on $|J|$. In nilpotence class $c\ge3$, the subgroup $U=\gamma_{c-1}(J)$ is characteristic, proper, noncentral and abelian, since $2c-2>c$. Thus $Y$ fixes $U$ and $C_J(U)$ pointwise by two smaller calls. For $x\in J$, $y\in Y$, the element $x^{-1}x^y$ centralizes $U$, hence is fixed by $y$. Iterating $y$ shows it has order dividing $|y|$, so it is trivial.

In class at most two, with $[x,z]=x^{-1}z^{-1}xz$, set
$$
               x+z=xz[z,x]^{1/2}.
$$
The half power is computed by the inverse of $2$ modulo $|J|$ for $J\ne1$. Centrality and bimultiplicativity of the commutator give commutativity and associativity, with unchanged powers and automorphisms acting additively. The averaging projection $e=|Y|^{-1}\sum_{y\in Y}y$ onto the fixed points has $A$-stable kernel since $A$ normalizes $Y$. If the kernel is nonzero, its elements killed by $p$ have a nonzero $A$-fixed element by orbit counting. That element is fixed by $Y$ by hypothesis, contradicting membership in the kernel. This proves the induction. In particular $Y$ centralizes $V$ and so is trivial in the quotient. All smaller calls are on masks in the same quotient, and the class, integer inverses and additive sums use its finite table and the marked action. No hypothesis that $A$ be elementary is necessary here.

In `SignalizerSplit` take $H=C_G(z)$ and actor $D$, contained in the indicated normalizer of $Y$. The centralizing order-$p$ test is supplied there by extremality. The nonconstrained and noncentral reductions and the two marked model statements in [T21, Inputs §3](../T21/Inputs.md) concern individual subgroups as well. In particular `SignalizerNoncentral2_7KFact` 12–21 uses a plane in the indicated automorphism setting, and `GL83Generic5KFacts` 11–16 uses the inner image of a Sylow subgroup and excludes $\mathrm{Fi}_{22}$. These local inputs do not assert completeness for a family on a plane.

**The completion used at 8.2.** In contrast, follow `Yardstones/Me2c15c2c995a/Goals` 1168–1175, `U/R82Setup` 71–86, `U/ExitsAssembly` 251–291. On the $A_{10}$ alternative, lines 276–291 build the layer implication with `S/SignalizerFunctorInstance` 10–14 and the catalogue bridge. `U/A10EndFinal` 616–626, 659–664 uses it via `U/A10EndSignalizer` 193–207. For trivial layer the separate constrained argument at 165–191 works as above. Its order-three test follows also from $A$ abelian of order $27$ and a nonabelian Sylow subgroup of order $81$ with centre of order $3$. A commuting element of order three outside $A$ would generate with $A$ an abelian Sylow subgroup.

For the other branch the actual local group in `U/A10EndUnique` 222–252 is an escaping 2-local $H$ with $Q\vee R\le H$, $Q$ the marked Sylow 3-group containing $A$, $R$ the nontrivial $Q$-invariant 2-group. The proof at 238–241 gives $H<G$ before 248 uses the core inclusion at 37–64. Keep this strict inequality. The input from `balance_of_trichotomy` gives, inside $H$, for each $a\in A^\#$,
$$
  Y\le C_H(a),\quad Y\text{ an }A\text{-invariant }3'\text{-group}
       \quad\Longrightarrow\quad Y\le O_{3'}(C_H(a)).                   \tag{4}
$$
See `U/A10EndStarLocal` 22–67, 124–131 and `U/A10EndStarCore` 17–105, 106–146. In $X=H/O_{3'}(H)$ the projection $\pi$ is injective on $Q$ and $A$, and $O_{3'}(X)=1$. It maps $C_H(a)$ onto $C_X(\pi a)$ by counting $\langle a\rangle$-fixed points in each fixed coset. For an eligible subgroup $\bar Y$ downstairs use $\pi^{-1}(\bar Y)\cap C_H(a)$. Its order is prime to three, it is $A$-invariant, and it maps onto $\bar Y$. The image of the core in (4) is normal of $3'$ order in the entire downstairs centralizer, proving (4) downstairs. Even if the kernel is trivial the section remains smaller than $G$.

`U/A10EndStarSeitz` 12–22 takes the component, one-component, almost-simple and Sylow reductions with these markings. In `U/A10EndStarGamma` 166–189, the four exceptional **component** tests $A_9$, $\mathrm{PSp}_4(3)$, $\mathrm{PSU}_4(2)$ and $\mathrm{PSp}_6(2)$ go to their own implication. Otherwise the two-generation and normalizer arguments supply $\langle N_X(B):B\le A,\ {\rm rk}\,B\ge2\rangle=X$, now writing $A$ for its image. This is the input of `U/A10EndStarGammaCore` 91–124.

For each line $D$ of $A$ put $K_D=O_{3'}(C_X(D))$, the common relative core for its two generators. It is invariant and (4) applied to $C_{K_D}(D')$ gives balance. Every value inherits its K-group markings through $H$ as in §1. Completion gives $3\nmid|W|$. For every $B\le A$ of rank at least two, coprime generation on each $K_D$ by the fixed groups of hyperplanes in $B$ and balance show
$$
                 W=\langle K_L:L\text{ a line in }B\rangle .
$$
Hence $N_X(B)$ normalizes $W$, so $W\trianglelefteq X$ and $W=1$. For any $A$-invariant $3'$-group, (4) puts all its line fixed groups in $W$, forcing it trivial. Apply this to $\pi(R)$ and pull back to obtain $R\le O_{3'}(H)$, exactly the input of the local contradiction. The fact that $R$ is a 2-group supplies no solubility condition on the $K_D$.

## 4. T22 and the soluble rows of T23

Here is a common proof of the precise outputs that also permits the fixed subgroup calculations to be checked independently. In an ambient $X$ let $A$ be elementary of order $p^3$, $p$ odd. Use either $\mathcal R(H)=O_2(H)$ or the largest normal soluble $p'$-subgroup of $H$. Put $R_a=\mathcal R(C_X(a))$, $R_A=\mathcal R(C_X(A))$ and take $K_{\langle a\rangle}=R_a$ in §2. Thus for a plane $E\le A$,
$$
 \Delta(E)=\bigcap_{a\in E^\#}R_a,\qquad
 \alpha(E)=\langle[R_a,E]:a\in E^\#\rangle\vee\Delta(E).
$$
These are `RankThree/GroupTheory/SteinbergCETwoCoreAlpha` 13–21, `T/TwoPlaneAlpha` 12–20 and `RankThree/LocalRank/ThetaPlaneAlpha` 15–25. In the soluble case the cores here incorporate the solubility condition throughout.

The mixed bound is $[C_{R_a}(b),A]\le R_b$ for $a,b\in A^\#$, exactly (1) at lines. Complete on the **full triple** with values
$$
                    L_a=[R_a,A]R_A .
$$
The second factor normalizes the first and centralizes $A$. Both factors lie in $C_X(a)$, are invariant, and the product is a 2-group or a soluble $p'$-group respectively. For $Z=C_{L_a}(b)$ one has $Z=C_{[R_a,A]}(b)R_A$, so $[Z,A]\le R_b$ by the mixed bound and hence $[Z,A]\le[R_b,A]$ by idempotence. Also $C_Z(A)\le R_A$ since $R_a\cap C_X(A)$ is normal in $C_X(A)$ and has the required type. Factorization of $Z$ proves balance. Thus the soluble theorem of §1 gives a soluble $p'$-join $W$, a 2-group in the first case. Each $\alpha(E)$ lies in $W$. The commutators do by definition. For the intersection use $\Delta(E)=[\Delta(E),A]C_{\Delta(E)}(A)$ and choose $a\in E^\#$ to bound the two factors by $[R_a,A]$ and $R_A$.

**T22.** The required statement is `P/S9/StatementsAlpha` 34–39. The local bound here means that for every $d\in A^\#$ and every plane $E\le A$, the subgroup $\alpha_{C_X(d)}(E)$ computed **inside** that centralizer lies in $R_d$. For a plane $J$ through $d$, choose $b\in J\setminus\langle d\rangle$ and a complementary plane $E$ to $\langle d\rangle$ containing $b$. Then
$$
 [\mathcal R(C_X(J)),A]=[\mathcal R(C_{C_X(d)}(b)),E]\le R_d .
$$
For independent $a,d$ take $J=\langle a,d\rangle$. The group $C_{R_a}(d)$ is normal of the required type in $C_X(J)$, proving the mixed bound. Dependent elements give the same core. Also $C_{\Delta(E)}(d)$ lies in the intersection term of $\alpha_{C_X(d)}(E)$ since $R_b\cap C_X(d)$ is normal in $C_{C_X(d)}(b)$ for each $b\in E^\#$. Thus (3) in both directions gives equality across all planes. This proves both outputs of `P/S9/Alpha/LocalCompletion` 70–79.

This argument uses $L_a$ directly for the 2-group conclusion. The source at `P/S9/Alpha/Setup` 17–24 and `Signalizer` 47–156 uses instead, for fixed plane $E$,
$$
             \gamma_E(a)=[R_a,E]\big(O_2(C_X(E))\cap C_X(a)\big).
$$
Its second factor normalizes the first. The essential fixed-group step there is
$$
 C_J(E)=\langle C_{[C_J(b),E]}(E): b\in E^\#\rangle,\qquad J=[R_a,E].
 \tag{5}
$$
For a direct check of `P/S9/Alpha/FixedGeneration` 55–90, pass down the lower central layers of the 2-group $J=[J,E]$. On $J/\gamma_2(J)$ there are no fixed points by averaging. For $i\ge2$ the abelian layer $\gamma_i/\gamma_{i+1}$ is generated by the images of $[u,v]$, with $u\in\gamma_{i-1}$ and $v$ from one of the groups $[C_J(b),E]$, by (2). Average first over $\langle b\rangle$. As $v$ is fixed, bilinearity on the layers replaces $u$ by its average modulo $\gamma_i$, which lifts to $C_{\gamma_{i-1}}(b)$ by orbit counting. The commutator now lies in $[C_J(b),E]\cap\gamma_i$ since the former is normal in $C_J(b)$. Averaging over $E$ stays in its image and lifts to a fixed point there, again by orbit counting. These projections generate the fixed subgroup of the layer. Successively correcting a fixed element down the series gives (5). The class is at most $|J|$ and all averages use inverses of odd orders on 2-groups. Mixed balance bounds $[C_J(b),E]$ by $R_b$, so each fixed summand lies in $O_2(C_X(E))$. For $C_{\gamma_E(a)}(d)$ the fixed groups on the two factors multiply, by counting fixed points on the set of factorizations of a fixed element, of size the order of the intersection. The $E$-commutator lies in $[R_d,E]$ by mixed balance and idempotence, and the $E$-fixed part lies in $O_2(C_X(E))\cap C_X(d)$ by (5). This checks the original family as well.

The local bound is supplied in `P/S9/Alpha/VerificationReduction` 34–88 before 106–109 take the conclusion. `UniformVerification` 33–39 and `P/S9/Assembly` 55–62 use the uniform statement and the product normalizer. The same completion also enters `P/MB3/CVD` 53–58, used at `P/S12/FinalRemaining` 1245, 1255. No catalogue answer for $X$ occurs in either completion.

**T23.** At $p=3$, `T/TwoPlaneSignalizer` 18–23, 86–179, 206–210 uses the full-actor construction $L_a$ with $O_2$. For the soluble core, `T/PlaneConditionSolvability` 87–159, `T/CompletionCentralizers` 12 ff. and `T/SignalizerCompleteness` 111–240 use that construction on the action by conjugation. Read the latter as the action table $(a,x)\mapsto axa^{-1}$. The generated subgroup for this action is the same $W$, since the nonidentity elements of the actor subtype and the embedded nonidentity elements are in bijection. At `PlaneConditionSolvability` 128 the data used are solubility and coprimality of the join. No assumption on the whole group's solubility occurs.

The local input called the star condition at $d\in A^\#$ computes $\alpha$ in $\bar H=H/\langle d\rangle$, $H=C_X(d)$, on the image $\bar A$ of order nine, and asks $\alpha_{\bar H}(\bar A)\le\mathcal R(\bar H)$. The quotient is a test here. Applying line completion on that quotient actor would violate the rank bound. Here are the required comparisons for both kinds of core.

* For a plane $J=\langle d,b\rangle$ the preimage in $H$ of $C_{\bar H}(\bar b)$ normalizes $C_H(b)$, since it sends $b$ to $b$ times a central power of $d$. Thus the image of $\mathcal R(C_X(J))=\mathcal R(C_H(b))$ lies in $\mathcal R(C_{\bar H}(\bar b))$. The image of $[\mathcal R(C_X(J)),A]$ therefore lies in $\alpha_{\bar H}(\bar A)$. The preimage of $\mathcal R(\bar H)$ is a direct product of the central kernel of order three and a characteristic Hall $3'$-complement. Indeed this preimage is soluble in both cases. Take a complement by the soluble Hall theorem, use centrality, and identify the complement as the set of $3'$-elements. The complement lies in $\mathcal R(H)$. The commutator subgroup upstairs already has order prime to three, giving the plane bound needed in §4. When all lines have the star condition the mixed bound follows, as above.
* Given planes $E,F$, assume the star condition for all $d\in F\setminus E$. For $t\in C_{\Delta(E)}(F)$, each such $d$ has $t\in C_H(b)\cap R_b$ for every $b\in E^\#$. This puts $t$ in $\mathcal R(C_H(b))$ for all those $b$. The preceding normalizer calculation puts its image in the intersection term of $\alpha_{\bar H}(\bar A)$, since $E$ maps bijectively to $\bar A$. Hence $t\in R_d$. For $d\in (E\cap F)^\#$ this holds from the definition of $\Delta(E)$. This proves the antecedent of (3). With the mixed bound one gets $\alpha(E)\le\alpha(F)$, so failure of that containment forces some $d\in F\setminus E$ to fail the star condition. See `T/PlaneConditionSolvability` 160–172. When all stars hold, (3) and equivariance give equality and the normalizer conclusion of `T/SolvableLocalQuotientAlpha` 15–52 and `T/TwoPlaneCriterion` 41–72.

There are three distinct uses.

1. `R/Sec11/Item116R1Assembly` 37, 44, 54 uses `Item116Holes` 67–81 and `Item116TwoStar` 18–44 with the plane $\langle c,d\rangle$ of order nine. The two-star test and nontriviality of the indicated $\alpha$ give a nontrivial 2-group whose normalizer contains the required core, hence $A\in\mathcal T$. The narrow route `Item11CloseNarrow` 122–185, 333–361 takes the resulting 11.6 through 11.7 and the 9.1 exclusion to 11.34 for $E_{27}$.
2. At `R/Sec13/OmegaNonempty` 92–122, absence of an offending line yields all the soluble-core stars. If the common plane subgroup is trivial then $A\in\mathcal S$, impossible. Otherwise its solubility, $3'$ order and normalizer inclusion give 6.2 and contradict $A\notin\mathcal T$. This supplies `R/Sec12/Item128Bar` 203–215 and `R/Sec13/Item131bProofOmega` 197. The other call at `Item128Bar` 286–307 works by the same theorem but is unnecessary for the displayed 12.10 route.
3. `R/Sec15/Item1510Proof` 254–295, 339–342 uses a plane bound at the offending lines and stars elsewhere. The mixed bound is thus available on all pairs. For $D=A\cap L$ of order nine the soluble completion gives solubility and $3'$ order of $\alpha(D)$. The comparison separately takes **ordered pairs** of planes to get the witness in the second plane outside the first when inclusion fails. This time there is no assumption that all stars hold. Lines 295–339 obtain the normalizer condition for this particular $\alpha(D)$ before using 6.2. See `Item1510StepsProofPGL` 186–189, `Gagen1510Holds` 12–21 and `Gagen155R1L3Leaf` 48 in this directory.

## 5. T23. The general line family in 14.6

Use `R/Sec14/Notation` 74–102 and `Item1446` 31–46, 62–78. Keep $A$ of order 27 and a single function $LB$. For each plane $B$ set
$$
 U_B=O_{3'}(C_G(B))\vee O_{3'}(C_G(A))\vee LB(B).
$$
Let $\mathcal Q$ consist of $A$-invariant $3'$-groups $Q$ such that $C_Q(B)\le U_B$ for every plane $B$. The class is closed under taking $A$-invariant subgroups by direct inclusion. Write $\delta(Z)$ for the join of its members contained in $Z$. Item 14.4.3, from 14.2 and 14.3, says that for a family in $\mathcal Q$ contained in $C_G(a)$, $a\in A^\#$, the join belongs to that same collection **if** the join is an invariant $3'$-group. It has no unrestricted closure consequence for joins of $3'$-groups. The family is a mask on the subgroup list and its join and order are tested first.

Fix an invariant $3'$-group $Y=\delta(Y)$ and set $K_L=\delta(C_Y(L))$ on each line. The join defining $K_L$ is invariant, contained in $Y$, and centralizes a chosen generator of $L$. Hence 14.4.3 gives $K_L\in\mathcal Q$. For another line $L'$ the group $C_{K_L}(L')$ is an invariant subgroup of $K_L$ lying in $C_Y(L')$, hence in $K_{L'}$. This proves balance. Each $K_L$ is proper since $27\mid |G|$ and $K_L\le Y$. Apply §1 on **each** of these values. The $K_L$ may be indexed by $L$ or by its two generators since the centralizers coincide. This accounts for every premise of `R/Sec14/Item146General` 76–121.

Certainly $W\le Y$. For each $Q\in\mathcal Q$ inside $Y$, fixed groups $C_Q(L)$ belong to $\mathcal Q$ and hence lie in $K_L$. Coprime generation gives $Q\le W$, exactly the greatestness inference at 122–128. Thus $W=Y$, and exactness gives $C_Y(a)=K_{\langle a\rangle}\in\mathcal Q$ at 129–133. Knowing $W\le Y$ already gives coprimality but does not give this equality. `Item1446` 161–210 has a separate solubility premise for $Y$. The retained theorem `Item146General` 135–156 has no such premise.

For the next use at `Item147` 235–260 take any invariant $3'$-group $Z$. Now $D=\delta(Z)$ is invariant of $3'$ order and $D=\delta(D)$ since every generator subgroup is contained in $D$. For each plane $B$ choose $b\in B^\#$. Apply 14.6 to $D$ to get $C_D(b)\in\mathcal Q$. Its plane bound gives $C_D(B)\le U_B$, proving $D\in\mathcal Q$. This is a consequence of completion, so using general closure of $\mathcal Q$ to prove balance would reverse the implication. For explicit uses of the general form see `R/Sec15/Gagen148FourKHolds` 27–54, `Lempken155L3Cover` 37–42, `R/Sec17/RouteProvers` 20–21, 32–35, 77–80.

## 6. T25. The two families on planes

The calls agree with [T25, Signalizers](../T25/Signalizers.md). Use $A=B$ of order $p^m$ as marked there. For every plane $D\le B$ take
$$
 K_D=\bigcap_{d\in D^\#} O_{p'}(C_G(d)),\qquad
 O=O_{p'}(C_G(B)),\qquad K_D^*=K_D O.
$$
Each $K_D$ is normalized by $C_G(D)$, which contains $O$ and $B$. Hence the product is a subgroup of $p'$ order. Both families centralize their indexing planes, are $B$-invariant and consist of proper subgroups since $p\mid |G|$. In the enlarged case it is the entire product whose simple sections must be supplied. `S/CaseOne` 60–69 and `S/AlphaEngine` 40–49 use precisely the transport of §1. `S/Frontier` 15–28 and `HardMathSupport/Dickson/Sec6/Reduction` 106–116 supply the theorem of `S/SignalizerFunctorInstance` 10–14. Specialize its arguments to the indicated groups and families.

* **Ordinary balance.** For every $b\in B^\#$ the inclusion $C_{K_D}(b)\le O_{p'}(C_G(b))$ gives balance by intersecting over a second plane. Apply completion on $B$ with $k=2$. For $Q\le B$ of rank at least three, $K_D$ is generated by its fixed groups on the hyperplanes of $Q$. Each lies in $K_F$ for a plane $F$ of that hyperplane. Thus $W$ equals the join over planes in $Q$ and $N_G(Q)$ normalizes $W$. In Case I, `S/CaseOne` 70–94, the even value makes the normal subgroup $W$ of $N_G(W)$ even. Its $p'$ order places $W$ in $O_{p'}(N_G(W))$, giving the required even core.
* **Weak balance.** Replace the ordinary left side by $[C_{K_D}(b),B]$. This gives (1) for the original family. For planes $D,F$ let $Y=C_{K_D^*}(F)=C_{K_D}(F)O$, since $O$ centralizes $B$. Thus $[Y,B]\le K_F$ by (1), since $O$ normalizes $C_{K_D}(F)$ and centralizes $B$. Also $C_Y(B)\le O$, as $K_D\cap C_G(B)$ is normal of $p'$ order in $C_G(B)$. Coprime factorization gives $Y\le K_F^*$. This proves ordinary balance for the enlarged family at `S/WeakBalance` 175–304.

  Complete on **all planes of $B$**. For a triple $E\le B$, $\Delta(E)$ in §2 equals the intersection over all $e\in E^\#$ of the relative cores, because every nonidentity element lies in a plane. Thus $\alpha(E)$ of §2 is exactly `S/Defs` 38–39, contained in the ordinary join and hence in the enlarged join. By `S/WeakBalance` 312–335 it has $p'$ order. The separate ordinary balance at rank three gives $C_{\Delta(E)}(F)\le\Delta(F)$ for any other triple $F$, so §2 gives independence and the normalizer assertion of `S/AlphaFunctor` 76–173, 212–241. For the evenness step, if $[K_D,B]$ is even for some plane $D$, it lies in the common $\alpha(E)$ since each element of $B$ belongs to some triple $F$ and $[K_D,F]\le\alpha(F)$ by §2. In either route an even $\alpha(E)$ gives an even $p'$-core of its own normalizer by normality.

`S/Prop42` 59–110 invokes Case I for arbitrary eligible odd $p$, and the enlarged construction in Case II at $3,5$ with $m\ge5$. Case III at $5,m=4$ uses its own input at line 110. Case IV at $3,m=4$ uses `HardMathSupport/Solomon/UniquenessMaximal/Sec6OutFinal` 24–36, `Sec6Final` 110–130 and `Sec6A63` 16–26, with evenness at the marked triple and the same `S/AlphaEngine` 50–71. This is exactly the lower bound $m=k+2$. No completion with plane indices on a triple, or with triple indices at rank four, occurs. For the normalizer argument (2) applies before any assertion about the order of the join. Only the order conclusion of completion enters either route.

## 7. Order of use

T21 calls the negative branch of T23 at its 20.12 configuration, and T22 and T25 use a number of the same local and catalogue results. These uses of the signalizer arguments have no reciprocal classification premise. At 8.2 the quotient numerator lies in the strict local $H$. At 14.6 and in Theorem One every original value is proper by coprimality before any conclusion about the join. All other completion inputs above are soluble. Invoking the completion theorem in ambient order $n$ uses the independent finite inductions of §1. A comparison of an embedded subgroup with another subgroup of the same order transports the given marking by its actual map. Such a comparison never supplies a classification of the ambient simple group. This check finds no same-order return to classification or to a proper-section assertion on the current table at these inferences.
