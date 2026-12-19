# From the earlier primitive calculations to a module inequality

Use the local notation of [N](Normalizer.md). This note states the internal inputs used in T26 more narrowly than a general classification of primitive group actions. The reductions below are conditional on the indicated catalogue calculations in the earlier working papers. In particular the full agreement of their sporadic inputs with the literal catalogue is a dependency for an assembled application.

## M1. Lower bound

For a binary representation $V$ of $X/R$ whose kernel is contained in $C/R$, and every elementary $B\le W=T/R$,

$$
d_V(B)=\dim V-\dim C_V(B)\ge r_2(B).
\tag{1}
$$

Here it suffices to assume $r_3(X)\le3$ with the proper-section certificates for $F$ from N. The prime $p$ and the group $H$ have no role beyond the escape conditions. No Sylow normalizer of $T$ at another prime is assumed.

For clarity, here is the derivation from the earlier calculations. Suppose $0<j=r_2(B)$ and $d_V(B)\le j$. The core argument in N embeds $W$ in $Y_*=X/C$ and faithfully in the image on $V$. Every proper overgroup of $W$ in $Y_*$ is in $M/C$, which has trivial core.

* If $Y_*$ has an abelian minimal normal subgroup, use [StrongSolvable §§1–2](../../HighRank/large/StrongSolvable.md) from the paragraph after its (3). This uses a single $B$ satisfying the inequality, the kernel in $C/R$, the oddness of $C/R$ and the unique maximal over $T$. The $j$ dual sign generators act nontrivially on the respective spaces fixed by all the other generators. Those spaces are independent modulo their common fixed space, giving $d_V(B)\ge j$ already. The rest of §2 identifies the moving binary planes and the signed action. This argument does not use its (2).
* Otherwise [VisibleKernel §§1–3](../../HighRank/large/VisibleKernel.md) uses precisely this same inequality to obtain the primitive socle $\prod N_i$ and its commuting perfect odd central lifts **in the image on $V$**. The choice of $V=\Omega_1 Z(R)$ in that paper was to supply the hypothesis. In its proofs $V$ enters through the kernel and individual fixed codimensions. Thus the arguments apply before specialization to the center. The overgroup test of [StrongEven §1](../../HighRank/large/StrongEven.md) is a calculation in $Y_*$, and the odd rank tests of VisibleKernel §§4–6 first take lifts to $X/R$ and then to $X$. In particular no rank bound on arbitrary quotients is inserted here.

The following are the precise catalogue inputs to this deduction. Each $N_i$ is the quotient of its preimage in $X$ by $C$, so $K_C(G)$ applies since $X\le F<G$. The first two tags mean cyclic of prime order and alternating respectively. The former is impossible. Under tag 2 the object is the derived subgroup of the specified fixed matrix group modulo the center of that derived subgroup. Under tag 3 it is the literal presentation with the supplied transition derivations. Use the [index and witness tests](../../../../releases/cfsg-v2.0.0/cfsg.tex#L446-L590) and [IV, Chapter 22](../../FinalRank/22-catalogue.tex#L464) for transport, and transport a single $N_i$-witness to the other factors by $W$-conjugacy.

| Family in this calculation | Part used |
| --- | --- |
| Alternating | [StrongAlternating §§1–5](../../HighRank/large/StrongAlternating.md) through the orbit bound on the deleted nine-letter module. In §§3–4 only one $B$ with $d_V(B)\le j$ is needed. The last orbit bound gives $d_V(B)\ge j$. Degrees five and six pass to the line calculations. |
| Tag 2, even characteristic | [StrongEven §§1–4](../../HighRank/large/StrongEven.md). Keep the line factors, including the degree-five coincidence, and assign the order-168 overlap to the odd line. For all products of even lines [StrongLine §1](../../HighRank/large/StrongLine.md) gives (1) directly, before any analysis of largest subgroups. |
| Tag 2, odd characteristic | [StrongOddLine](../../HighRank/large/StrongOddLine.md) for projective lines other than the five-letter case, [StrongOddA](../../HighRank/large/StrongOddA.md) in the other linear and unitary dimensions, [StrongOddForms](../../HighRank/large/StrongOddForms.md) at rows 2–5, and [StrongOddExceptional](../../HighRank/large/StrongOddExceptional.md) in the remaining rows. In particular the abstract occurrence of $\mathrm{PSL}_2(5)$ is retained as an even line, independently of the omission of the odd index. |
| Tag 3 | [StrongSporadic](../../HighRank/large/StrongSporadic.md) with its stated presentation, order, automorphism and central-lift checks for all 26 positions. |

The cost test used for the odd and sporadic exclusions is [StrongCosts §§1–4](../../HighRank/large/StrongCosts.md). The exclusions above, other than the two retained families, are the parts using an arbitrary $B$ as in (1) of StrongEven, after obtaining the visible lifts. In particular they are upstream of the argument involving transport by a group in $N_H(T)$. This proves the deduction of (1) at the stated input boundary.

For an arbitrary binary $X$-module $V$ and elementary $L\le T$ with $j=r_2(LR/R)$ the same bound $j$ holds **per nontrivial simple factor**. Indeed each such factor satisfies the kernel condition by N. Intersect $C_V(L)$ with a composition series to bound fixed codimensions from below by the sum on the factors.

## M2. What equality gives on the center

Let $V=\Omega_1 Z(R)$, assume $C_X(V)\le M$, and suppose some elementary abelian subgroup of maximum order in $T$ lies outside $R$. We call such maximum-order subgroups largest. Put $J=J(T)$, generated by all largest subgroups. For each largest $B$ comparison with $(B\cap R)V$ gives

$$
d_V(B)\le\log_2|B:B\cap R|.
$$

By M1 equality holds for every $B$, including the ones inside $R$. The retained conclusions of the same calculations give the following data, with $L=\langle J^X\rangle$ and $X=LT$ by the core and uniqueness over $T$.

1. There are $X$-invariant $V_0\le V_1\le V$ with $V_1/V_0$ the direct sum of $n$ planes over a binary field $k$ of order $q=2^f$, acted on faithfully by $W$. The image of $J$ is the full product of independent shears $(a_i,b_i)\mapsto(a_i+t_i b_i,b_i)$. Every largest subgroup maps to a subproduct of the full shear groups. On the quotient $W$ acts by semilinear maps and permutations of the planes, transitively on the planes.
2. The planes lift to subgroups $V_i^*\le V_1$ generating $V_1$. On $V_i^*$ the action of $J$ depends only on $t_i$. Every nonzero $t_i$ has as fixed space precisely the preimage of the first line. Put $D_i=[V_i^*,J]$. Then $D_i\le\Omega_1 Z(J)$ and projects onto the first line at $i$. For $b$ in a largest subgroup, $[V,b]\le V_1$, its projection lies in the sum of first lines, and $[V,b]\cap V_0=1$. Some $g\in X$ moves this sum to a disjoint space.
3. The number $n$ is at most four, and at most one for $r_3(X)\le1$ **except** for the possible five-letter action. If $n>1$, $C_X(D_i)\not\le M$ at each coordinate.

Here are the checks on this extraction. For the solvable image, [StrongSolvable §§2–3](../../HighRank/large/StrongSolvable.md) gives the independent binary planes, with no need for §§4–5. An independent rotation by three on each summand moves the corresponding fixed line. The signed space on the odd Frattini quotient has its independent signs, so $n\le r_3(X)$ by [VisibleKernel §4](../../HighRank/large/VisibleKernel.md) and lifting over $R$. As $n$ is a power of two this gives $n\le2$. For multiple coordinates each rotation on a **different** plane has lift outside $M$ by the primitive affine description, and centralizes $D_i$.

For even projective lines use [StrongLine §§2–3](../../HighRank/large/StrongLine.md) before the invocation of OneTransport. There are at most two factors and only one if $r_3(X)\le1$, by VisibleKernel §4 using an inverted three. A natural factor uses one plane, a deleted five-letter factor uses two. In the natural case $V_0$ may be nontrivial. With two natural factors the other one centralizes the first factor's full moving group. It cannot be contained in the image of $M$, since transitivity would put the entire socle there. Lift any escaping element through the actual action kernel in $M$.

For the deleted five-letter cases the symmetric groups act independently as in StrongLine §2. For the nine-letter case use [StrongAlternating §5](../../HighRank/large/StrongAlternating.md), giving four binary planes. The nine-letter factor is impossible at $r_3(X)\le1$, already by two independently inverted threes as in StrongAlternating §1. In either deleted action, an element on a different pair and the last letter centralizes the pair sum $D_i$. If the full symmetric group on each such complementary triple lay in the image of $M$, its $W$-translates would supply the transpositions from every active letter to the last within every summand, hence all the symmetric groups. This is impossible since their product together with $W$ gives the whole action image. It suffices to assume the triple group lies in $M$ at one pair since the pairs are permuted transitively by $W$. This proves the last condition.

Only these conclusions are needed in [the transport argument](Transport.md). In particular no assertion about the action on the rest of $R$, including the disappearance of an invisible odd kernel, is needed there.
