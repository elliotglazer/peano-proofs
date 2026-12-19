# Review of completion at operator rank at least four

I checked [Soluble](../T25/Soluble.md) and [Weight](../T25-review/Weight.md) independently of the rank-three argument. I found no unresolved mathematical gap in either proof. This review concerns the theorem on a single marked elementary abelian operator group. Transport between different marked groups requires its own hypotheses.

Reviewed SHA-256 values after replacing CRLF by LF are

```
1defdd267378c64a113ce92e4fc99a33e72173c00edbb8eca357a81ee9b7e2dd  Work/T25/Soluble.md
ab4384730b824c38f40d201e14164b67f58c16d26b1d30a07ee9bd7ca41da086  Work/T25-review/Weight.md
```

## 1. Scope, generation and conjugacy

The action of $E$ of order $p^m$ is external. The initial $X$ may have order divisible by $p$. The line values are soluble, invariant, of order prime to $p$, fixed by the indexing line and satisfy $C_{K_L}(J)\le K_J$. Write $K_B=\bigcap_{L\le B}K_L$ over lines and $C=K_E$. For any nontrivial $B$, the line inclusions give $K_B=C_{K_L}(B)$ once $L\le B$. Admissibility of $Y$ requires invariance, order prime to $p$ and $C_Y(L)\le K_L$ for all $L$. This suffices for $C_Y(B)=Y\cap K_B$, without assuming solubility or the reverse line inclusions. For an admissible product which is a subgroup, fixed decompositions exist by the orbit count on $|Y\cap Z|$ decompositions. This requires neither factor to normalize the other.

The fixed-generation proof in Soluble §1 counts the coefficient of the identity as
$(p^m-1)/(p-1)-(p^{m-1}-1)/(p-1)=p^{m-1}$.
All other coefficients vanish. The scalar is invertible on a Sylow $s$-subgroup's elementary Frattini quotient, since $s\ne p$. A fixed vector there has a fixed lift by the coprime fiber count. Invariant Sylows suffice for the general group, since a subgroup containing one Sylow at each prime has full order. Equivalently apply [I.2.14(i) and I.2.16](../../OddOrder/02-solvable.tex#L599-L769) as in Weight §1. The operator is soluble even for nonsoluble target groups. Consequences used later are that each admissible group lies in the generated group and its prime support is contained in the support of the line values. Also the $K_H$ over hyperplanes generate the join of the line values, by applying generation to $E/L$ on $K_L$.

In the transitivity comparison of $S,T$ with largest intersection $D$ among distinct $C$-orbits, the two Sylow extensions occur inside $N_{K_L}(D)=K_L\cap N_X(D)$. The argument does not require $D\le K_L$. Its invariant normalizers in $S,T$ have fixed groups outside $D$ on two hyperplanes which meet in at least a line. Alignment in $N_{K_L}(D)$ uses a conjugator in $C\cap N_X(D)$. The aligned Sylow times $D$ is an admissible $s$-group, with larger intersections on both sides, proving the contradiction even when $D=1$. The consequent Sylow-intersection rule applies to admissible groups **containing $C$**.

## 2. Induction and Hall intersections

Both measures work. Soluble §7 bounds the ambient order by the original $n$ and considers $|X|+|\pi|\le2n$, where $\pi$ is the union of the prime sets of the line groups. Weight §7 bounds the same ambient order and minimizes $\sum_L|K_L|\le n|E|$ on generated tables. The latter restriction matters when passing to a normalizer. A proper normalizer cannot contain all the generating $K_L$. At least one value strictly decreases. In a quotient by a nonidentity soluble admissible normal subgroup $D$, at least one $D\cap K_L$ is nontrivial by fixed generation on $D$. A fixed coset in the projected value lifts inside the original value by counting the $|D\cap K_L|$ lifts. After completing the quotient the original group is soluble of order prime to $p$ by extension. The discrepancy between an $L$-fixed element and its representative in $K_L$ belongs to $C_D(L)\le K_L$.

For a nonidentity soluble admissible $U$, the completion $B(U)$ inside $N_X(U)$ contains every admissible subgroup normalizing $U$, by generation. Thus $B(U)=M$ if $U$ is invariant and normal in a maximal soluble admissible $M$. There is no need for the full ambient normalizer to be admissible.

The prime-removal step intersects all $E$-invariant Hall $s'$-subgroups in each **soluble line value**. The ambient group needs no Hall subgroup. The extension and conjugacy assertions follow from I.2.14(ii), or from the elementary Hall proof in Soluble §2. In the latter proof the extension in $K_L\rtimes E$ is valid because $p\ne s$, and intersecting with $K_L$ preserves the prime-power index. The two displayed averaging identities are obtained by summing over the last variable, with the inverse of the quotient order modulo the kernel prime. The $C$-conjugacy of the invariant choices places any $E,C$-invariant $s'$-subgroup in their intersection. Each fixed group of the intersection on a second line is such a subgroup there. This gives balanced values with a strictly smaller support and weight even if they generate the original table. Their completion $B_s$ is $s'$ by the prime-support observation on the **new** values. It contains every $C$-invariant admissible $s'$-subgroup, with no normality claim for $B_s$.

## 3. Plane vanishing

In the soluble-group test
$\bigcap_{L\le V}O_{s'}(C_Y(L))\le O_{s'}(Y)$,
one uses surjectivity of fixed projection on each line modulo $O_{s'}(Y)$. In the quotient each projected normal $s'$-group centralizes the normal $s$-group fixed on the corresponding line inside $P=O_s(\bar Y)$. Generation gives centralization of $P$, and [I.2.9](../../OddOrder/02-solvable.tex#L362) makes $P$ self-centralizing. This is where solubility of $Y$ enters.

For $T_s(U)=\bigcap_{L\le U} O_{s'}(K_L)$ and a line $J$, an element of $C_{T_s(U)}(J)$ is fixed by all of $UJ$. For each line $I\le UJ$ outside $U$ and every $L\le U$, it lies in the normal $s'$-subgroup
$O_{s'}(K_L)\cap C_{K_L}(I)$ of $C_{K_L}(I)=C_{K_I}(L)$.
The preceding test on $K_I$ with operators $U$ proves $C_{T_s(U)}(J)=T_s(UJ)$ whenever $U$ has rank at least two. Since $U$ fixes the whole of $T_s(U)$, generation under $E/U$ puts $T_s(U)$ in $R=\langle T_s(H):H\text{ a hyperplane}\rangle$ for every proper such $U$, with the codimension-one case immediate.

For hyperplanes $H,J$, the intersection has rank at least two. Thus $[T_s(H),K_J]\le T_s(H\cap J)\le R$. This proves normality of the **join** $R$, using hyperplane generation of $X$. Since $R$ is invariant inside $B_s$, it is soluble admissible. The normal-subgroup exclusion gives $R=1$, hence plane vanishing. This use of rank at least four is independent of the last triple intersection.

## 4. Characteristic prime in the normalizers

For the commuting action test in Soluble §4 and Weight §5 the left-coset count is valid even if $T=C_S(b)$ is not normal. A second fixed coset gives $x^a=xt_a$ with $b$ fixing $t_a$, hence $x^b x^{-1}$ is fixed by the whole acting $s$-group and thus by $b$. Iterating forces that difference to have order prime to $s$, which makes it trivial. The test proves $O_{s'}(N_Y(P))\le O_{s'}(Y)$ as stated. Alternatively, $O_{s'}(N_Y(P))$ centralizes $P$ by the coprime normal subgroup argument. It is then normal in $C_Y(P)$, so [I.4, Balance in solvable groups](../../OddOrder/04-uniqueness.tex#L485-L513) gives the inclusion directly.

For $P$ fixed on a hyperplane $H$, the identity $C_{B(P)}(L)=N_{K_L}(P)$ for $L\le H$ gives the normal-core inclusion on each such line. On each hyperplane $J$ the fixed group of $O_{s'}(B(P))$ belongs to $T_s(H\cap J)=1$ since the intersection contains a plane. Thus $B(P)$ has characteristic $s$.

In the mixed Fitting case set $Q=O_s(M)$, $V=O_t(M)$, $P=C_{Z(Q)}(H)\ne1$, and $S=O_s(B(P))$. Both $Q,V$ centralize $P$. The required subgroup of $S$ in $M$ is precisely $C_S(Q)$, admissible and normalizing $Q$, hence in $B(Q)=M$. It normalizes $V$, which in turn normalizes it by centralizing $Q$ and normalizing $S$. Coprime orders give commutation, and the commuting action test forces $V$ to centralize $S$. This contradicts characteristic $s$ without needing $S\le M$.

## 5. The final choice of three hyperplanes

For each prime $s$, $Z=C_{Z(S_s)}(H_s)\ne1$ misses $O_s(K_L)$ for some line of $H_s$, by plane vanishing at a different prime. The Sylow-intersection rule makes $Z$ centralize $O_s(K_L)$. It moves some $O_u(K_L)$ with $u\ne s$ by self-centralization. Thus $[Z,W]\ne1$ for $W=C_{O_u(K_L)}(J_s)$ on a hyperplane $J_s$. For any maximal soluble admissible $M$ containing $K_{J_s}$ with sole Fitting prime $s$, we have $O_s(M)\le S_s$. The admissible group $Z$ centralizes this core, so lies in $B(O_s(M))=M$ and only then in $O_s(M)$ by self-centralization. The commutator would lie in both an $s$-group and a $u$-group. This establishes the exclusion on $J_s$.

A nontrivial normal $t$-core of a soluble line value ensures $B_s\ne1$ for $s\in\pi$ different from $t$. Choose any $q$ with $A=O_q(B_s)\ne1$ and $H$ with $C_A(H)\ne1$. For $M$ through $K_H$, if its sole Fitting prime is $v\notin\{s,q\}$, then $O_v(M)$ is normalized by $C$ and hence lies in $B_s$. This gives $[C_A(H),O_v(M)]\le A\cap O_v(M)=1$ by the two normalities in different groups. The Fitting centralizer in $M$ excludes $v$. The hyperplanes $H,J_s,J_q$ share a line and yield the contradiction. Distinctness of the three hyperplanes and equality $q=t$ are both unnecessary.

## 6. Arithmetic conclusion

The action retains the same $E$ through all restrictions, quotients and new line values. Replacing it by the image in an automorphism group could lose the rank inequalities. With the original size bound $n$ and $a=|E|$, tables of size $d\le n$ and all arrays and masks use at most $d^{d^2}d^{da}2^{da}$ candidates per size before subgroup tests. Normalizers, fixed groups, order comparisons, the derived series and joins are bounded operations on these tables. The separate Hall proof if used has size bound $na$ on the semidirect product. I.2.14 already supplies its invariant conclusion. These are bounded inductions in the sense of [I.1](../../OddOrder/01-arithmetic.tex). Neither rank-four argument depends on an induction over all unbounded group orders, a rank-three theorem or a simple-section hypothesis.
