# Which fixed recognition arguments transfer?

References are to the [paper](../transfer.tex) at `e784089` and the mathematical source at `a41915e0`. The fixed-order arguments below suffice on the stated domains. There is one useful missing order calculation in the Tits row.

## 1. A version allowing negative tests and arbitrary input labels

Write $I=I\Sigma_1$. Suppose an input $x$ satisfying $A(x)$ gives in $I$ an index $i<B$ passing a primitive recursive test $P$, where $B$ is standard. Keep the maps used to recode $x$. Let $R_j(i,w)$ and $Q(i,v)$ be primitive recursive for a fixed finite list of $j$. Suppose ordinary mathematics proves on these indices

\[
 P(i)\ \land\ \bigwedge_j\neg\exists w\,R_j(i,w)
 \quad\Longrightarrow\quad \exists v\,Q(i,v).
\]

Then $I$ proves the same assertion. Indeed move the negated tests to the right, tag the alternatives and apply [§2, lines 466–479](../transfer.tex) to this one positive verifier. For each passing index enumerate the tagged witnesses until the first success. Ordinary truth guarantees that **each of these finitely many searches** terminates. The resulting finite accepting computations suffice for the proof. No effective decision of the negative premises by ordinary classification is required. To use this at $x$, transport each $R_j$ witness back to the corresponding excluded alternative at $x$, and each $Q$ witness to the desired answer at $x$.

The direction for positive input hypotheses is different. They must imply the finite test in $I$, and the ordinary theorem must apply to **every** passing record. A proposed unbounded positive premise cannot simply be kept because the underlying table is fixed. For example, even on one table the implication from existence of an $I$-proof of contradiction to falsehood would assert consistency of $I$.

In [T16, lines 205–225](../T16/section.tex) take `LocalAnalysis/OddStandard/HigherRank/Leaves`, lines 27–43. One may move the catalogue, small-field, line, Ree and alternating model exclusions to the right by this rule. The Harris–Solomon–Fritz test on $L/O(L)$ is already a finite subgroup test. Keep the centre and multiplier condition on the left. For positive proper-section data, on $A/D$ use the explicit certified tables of [T29](../T29/section.tex) and the comparisons of [T30](../T30/section.tex). Retain the parameters, characteristic restrictions and maps for the specified witness. A surjection is recoded through its actual kernel. The reverse ordinary implication on these marks is needed for the catalogue premise. Neither the raw lengths of presentation derivations nor an arbitrary value of the existential parameter $b$ of §2 enters the list. See also [the individual bounds in T08–T16](../T11/Bounds.md).

## 2. The sectional theorem and odd cores

At [T10, lines 35–46, 107–141, 164–218, 294–303](section.tex) the only call to the final ordinary sectional theorem on a fixed list occurs in condition 3 under restricted even type. Let $s$ be the maximum order of the **simple quotients** of the eleven groups at lines 178–180, $b=s!$ and $c=b\max(48,4b^2)$. Take the original standard $L$, the unique involution $t$ of the indicated Sylow subgroup of $C_G(L)$, and $H=C_G(t)$. The normalizer condition gives $L\triangleleft H$. The first conclusion of `GH74/E2/Components`, lines 17–28, bounds $|\operatorname{Aut}(L/Z(L))|$ by $b$, and $O(H)=1$. Thus [T15, lines 13–18](../T15/section.tex) gives $|H|\le 2b^3$ in the cyclic case and T10, line 228, gives $|H|\le c$ in the quaternion case. Both yield $|G|\le (c^2)!$.

Now discard **all** auxiliary restrictions. Use every table up to this bound passing simplicity, noncommutativity, elementary rank at least three and generation of every $2$-subgroup by at most four elements. Exactly these predicates suffice in `Milestones/CL_LIT_GH74_sectional_two_rank_four`, lines 1311–1315. The verifier records the selected row of lines 1316–1332, its genuine field parameters including congruences, and a model bijection. The ordinary proof at lines 1333–1341 uses quasithin results. Its sole function here is to give finite successful searches as in §1. No arithmetic transfer of the weak quasithin call at `GH74/FinalAssemblyG`, lines 77–82, is involved.

The smaller-order assertion instead uses previous catalogue answers and the filter. On the current table, restricted even type precludes condition 1 by $O(H)=1$ and condition 2 by the generator bound for the two doubles. In condition 4 the faithful coprime action gives $2e(G)\le4$. This uses characteristic two on **all** $2$-locals. The remaining full characteristic-two alternatives conflict with the given odd core or component. Thus no answer for the current table is assumed.

In particular [T07, lines 145–148 and 187–211](../T07/section.tex) needs the variable-order argument. At degree eleven and $3\mid |O(D_u)|$ use the smaller-order filter or condition 1 on the actual terminal simple group. Only after the odd core has vanished does $|D_u|=n!\le11!$ justify the fixed recognition. The earlier double-cover comparison bounds $D_u/O(D_u)$ alone. Likewise the order $322560$ at [T06, lines 280–290](../T06/section.tex) is for $J/O(J)$ alone. The path argument and terminal exclusion remain necessary.

## 3. Distinguishing a vertex, an amalgam and an ambient group

In [T19, lines 273–285](../T19/section.tex) bound the two vertices and edge with its two injections. In `Quasithin/Recognition/GoldschmidtFan86` with the indicated suffixes, use `Hyp`, lines 13–30, as the finite implication. The cited `PresTree`, lines 77–80, is conditional on tree results. `AsmFinal2`, lines 14–16, supplies them and `TreeMain`, lines 62–94, transports to the actual amalgam via the isomorphism with a stabilizer pair. Only the ordinary proof uses that universal tree at this step. For uniqueness use the Cartesian square of this list with matching edge orders, and test three compatible bijections. The same stabilizer bound applies to both records. To identify the ambient group use independently $C_G(z)\le M_1$ in the triality case or $H=C_G(z)$ in the small-index cases, as in [M4–M5](../T19/Models.md). Keep the two maps on vertices and the common edge map. For the last row keep $N_G(J(T))\le Y\vee T$ for fusion.

Here is a justification of the exact entry $20$ at line 297. In `Quasithin/EmptyFaithful/S1422Elim`, lines 16–20, `CaseTits` allows both a dihedral quotient of order ten and $Sz(2)$. Put $L=Y\vee T$. The second radical has order $2^{10}$ and the quotient is $L_2(2)\simeq S_3$ (`S1421L2Two`, line 160), so $|L|_2=2^{11}$. By `S1422Setting`, lines 59–67, $T$ is Sylow in both $L$ and $H$. Since $|O_2(H)|=2^9$, the quotient of $H$ must have $2$-part four. This excludes the dihedral alternative. The other quotient has order twenty by `S1422Sz`, line 223. An upper bound of twenty alone would also suffice.

At [T20, lines 200–224](../T20/section.tex) the two maps in `Quasithin/H13/J4TypeDefs`, lines 19–37, are finite marks. The map from the index-two centralizer with kernel of order three already gives $|C_Y(z)|=2^{13}\cdot6\cdot443520=21799895040$. Keep the second map, conjugation compatibility and moving conjugate. `Quasithin/Vol2/Ch8InputsB`, lines 13–21, requires no extra Sylow containment from `IsTypeJ4Centralizer`. The ordinary proof supplies AS91 to the Smith width-six row (`GF2Type/Smith1979CharTwoKPHolds`, lines 16–20). Independently the three rows at [T27, lines 78–110](../T27/section.tex) have $|C_G(z)|\le2^{157}$ and the finite proper-section tests of §1. Only lines 19–31 of `GF2Type/Smith1979CharTwoKP` are needed. The later quantification over additional quotient models can be dropped.

## 4. A fixed involution centralizer with unbounded ambient orders

The split at [T27, lines 333–345](../T27/section.tex) is essential. Given any local group $D$ with central involution $z$ satisfying the tests on $D$ in `RankThree/GF2n/Tim79aCitedInvol`, lines 142–158, take the induced module
\[
 V=\operatorname{Ind}_{\langle z\rangle}^D(\mathbf F_3^-)
\]
from the nontrivial character. Since $z$ is central it acts by $-1$ on every coset summand. For every $m\ge1$, set $Y_m=V^{\oplus m}\rtimes D$. Then $C_{Y_m}(z)=D$ with every local test unchanged, while $Y_m=O_{2'}(Y_m)D$ and the orders are unbounded. This works even though $z$ belongs to the derived group of the local radical.

Such a $D$ can be constructed independently of involution recognition. On $W=\mathbf F_4^4$ use the standard Hermitian form $h$, a generator $\omega$ of $\mathbf F_4^\times$ and
\[
 f(x,y)=\operatorname{Tr}_{4/2}(\omega h(x,y)),\qquad q(x)=h(x,x).
\]
On $E=W\times\mathbf F_2$ add coordinates with the additional term $f(x,y)$ in the second coordinate. Bilinearity gives associativity. The commutator form is $\operatorname{Tr}_{4/2}h$, nondegenerate since $h(x,-)$ is onto for $x\ne0$. The square is $q(x)$. Thus $E$ is extraspecial of order $2^9$ with central involution $z=(0,1)$. The group $M=\mathrm{SU}_4(2)$ acts on $E$, and $\tau(x,a)=(\bar x,a+q(x))$ is an automorphism of order two normalizing $M$, since
\[
 f(\bar x,\bar y)+f(x,y)=q(x+y)+q(x)+q(y).
\]
Coordinate conjugation acts outerly on $M$. Its inversion of the determinant-one diagonal subgroup cannot be induced by a linear matrix, since none of the four coordinate characters is the inverse of any coordinate character.

Here $M\simeq\mathrm{PSp}_4(3)$ by [T30, lines 151–169](../T30/section.tex), as $Z(M)=1$. To check that $\langle M,\tau\rangle$ gives the full automorphism group, consider the symplectic model. Each element of order three lifts uniquely with that order to $1+N$ in $\mathrm{Sp}_4(3)$. Then $N^3=0$ and $N^*=-N+N^2$ for the symplectic adjoint. Hence $N^2$ is self-adjoint of rank at most one and so zero, since its associated bilinear form is alternating. Rank-one elements are transvections, each in a class of size $40$ by transitivity on nonzero vectors and the identification of opposite vectors. Rank two gives a Lagrangian image, with $40$ choices by counting flags. At each image its stabilizer gives more than one conjugate since $\mathrm{GL}_2(3)$ fixes no nonsingular symmetric matrix under congruence. Indeed in a symplectic basis the only nonzero block of $N$ is such a matrix, and invariance under sign changes and shears forces zero.

Thus automorphisms permute the transvection subgroups, indexed by projective points. This action is faithful because the inner group acts faithfully and has trivial centralizer in its automorphism group. Commutation is perpendicularity, so hyperplanes are preserved. For clarity, normalize by a projectivity fixing the images back to the four coordinate points and their sum. Each partial sum is then fixed by intersecting the corresponding coordinate space with the span of the sum and the complementary coordinate points. Each difference of two nonempty disjoint partial sums is the fourth point on their line, hence fixed. This exhausts the points over $\mathbf F_3$. The inducing linear map is a similitude since two nondegenerate forms with the same perpendicularity are proportional (the ratio fixes every point). The multiplier therefore gives at most twice the inner group. This proves the claim. Set
\[
 J=C_2\times E,\qquad D=J\rtimes\langle M,\tau\rangle
\]
with trivial action on $C_2$. The quotient has trivial $2$-core since it contains the normal nonabelian simple $M$ with trivial centralizer. It acts faithfully on $J/Z(J)$, so $O_2(D)=J$, $C_D(J)\le J$ and $J'=\langle z\rangle$, as required.

In the second alternative of `Tim79aCitedInvol`, lines 160–166 one obtains $|Y|=4|\mathrm{PSU}_6(2)|$ **after** producing the index-two subgroup and the order-two central kernel. The first and second reductions therefore have to be proved on the variable table. In the last alternative `Parrott/Section5Simple`, lines 145–167, derives simplicity before identification. In the auxiliary A1 calculation `Parrott/A1AschbacherSmith`, lines 427–432, does the same for its own table. The distinct centralizer bounds are given in [T27, §4](../T27/GF2n.md).

There is a different way to handle a nonsimple input at [the HS comparison](../T06/Small.md). The commuting counts give $|X|\le64\cdot120\cdot82\cdot193=121543680<122411520=276\cdot443520$. Thus the marked subgroup of order $443520$ has index $100$ by the index dichotomy. This permits fixed recognition at order $44352000$ with the marked action, without a simplicity premise.
