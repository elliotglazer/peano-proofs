# Solubility of a factored admissible group

This is the last solubility test needed in [the completion argument](Completion.md). We give a proof in $I\Sigma_1$. Compare [Kurzweil and Stellmacher, §§11.2.4–5](https://homes.psd.uchicago.edu/~sethi/Teaching/P342-W2017/Kurzweil-Stellmacher_Theory%20of%20finite%20groups.pdf#page=327). The proof below uses the fixed factorization of a centralizer, decomposition separately on each line and an elementary conjugacy argument inside a normalizer. In particular it needs no simple-group classification, automorphism description or theorem on primitive pairs.

## Statement and first consequences

Let $E$ be elementary abelian of order $p^3$ acting coprimely on $X$. Write $C=C_X(E)$ and $C_D=C_X(D)$ for $1\ne D\le E$. Assume the following conditions.

1. Every $C_L$ for $L$ a line is soluble. Every proper $E$-invariant subgroup of $X$ is soluble. There is no nontrivial soluble $E$-invariant normal subgroup of $X$.
2. For each prime $r$ of $X$ there exists a soluble $E,C$-invariant $r'$-subgroup $B_r$ containing every $E,C$-invariant $r'$-subgroup of $X$. Here $E,C$-invariance means invariance under both the operators $E$ and conjugation by $C$.
3. For some prime $q$ of $X$ there is a factorization $X=BQ$ with $B=B_q$ and $Q$ an $E$-invariant abelian $q$-group.

**These conditions are inconsistent.** In particular the claimed factorization cannot persist in a minimal failure of soluble completion. We use right conjugation and $D^Y$ for the family of conjugates by $Y$ when placed inside generation brackets.

The factorization makes $Q$ Sylow in $X$ and $B$ a Hall $q'$-subgroup. The group $X$ is nonsoluble by (1) and (3), so it has at least three distinct prime divisors. Indeed [I.11](../../OddOrder/11-conclusion.tex) gives solubility at odd order and [II.5, Two primes including two](../../Embedding/05-frobenius.tex#L129-L146) covers two prime divisors including two.

No nontrivial $q'$-subgroup of $X$ is normalized by $Q$. For such a subgroup choose a nontrivial $Q$-invariant Sylow subgroup $U$ of it, by counting the Sylows. Every Sylow subgroup of $X$ away from $q$ lies in a conjugate of $B$, and every such conjugate is $B^x$ for some $x\in Q$ by $X=BQ$. Hence $U$ lies in $B$ and in all these conjugates by $Q$-invariance. Their intersection is an $E$-invariant soluble normal subgroup, impossible.

Set $M=N_X(Q)$. If a soluble subgroup $Y$ contains $Q$, then $F(Y)\le Q$ by the preceding paragraph. Since $Q$ is abelian, self-centralization of $F(Y)$ forces
$$
                       Q=F(Y),\qquad Y\le M.                   \tag{1}
$$
In particular for $1\ne U\le Q$ invariant under $E$, $N_X(U)$ is proper by hypothesis, soluble and contained in $M$. If $Y$ is any $E$-invariant subgroup with $Q\cap Y\ne1$, then
$$
                         Q\cap Y\in\operatorname{Syl}_q(Y).    \tag{2}
$$
Otherwise the normalizer of $Q\cap Y$ in $Y$ contains a larger $q$-subgroup. This normalizer is contained in $M$, where every $q$-subgroup lies in $Q$, a contradiction.

For $1\ne D\le E$ put $Q_D=C_Q(D)$, a Sylow subgroup of $C_D$ by [the invariant Sylow theorem](../../OddOrder/02-solvable.tex#L599-L613). Since $C_D$ is soluble and $Q_D$ abelian, with $U_D=O_{q'}(C_D)$ we have
$$
             U_DQ_D\triangleleft C_D,\qquad
             C_D=U_D(C_D\cap M).                              \tag{3}
$$
Indeed modulo $U_D$ the Fitting subgroup is a $q$-group centralized by the abelian Sylow, hence equals that Sylow. This proves the first assertion. For $Q_D\ne1$ use Sylow conjugacy in $U_DQ_D$ and $N_X(Q_D)\le M$. For $Q_D=1$, $C_D=U_D$. Each $U_D$ lies in $B$ by $E,C$-invariance.

## A short contradiction when a second Hall complement is present

Choose $u$ with $T=O_u(B)\ne1$ and then $r\in\pi(B)-\{u\}$. These choices exist by solubility of $B$ and the prime count. Put $A=O_{r'}(B)\ge T$. We have
$$
                             Q\nleq B_r .                       \tag{4}
$$
Otherwise $B_r\le M$ by (1). Also $A\le B_r$ by $E,C$-invariance. As $A\triangleleft B$ and $X=QB$, $A$ lies in every conjugate of $M$, contradicting the triviality of the core of the proper $E$-invariant soluble $M$.

In particular $C$ cannot normalize $Q$, since that would put $Q$ in $B_r$. If some $B_j$ for $j\ne q$ has order divisible by the full $q$-part of $|X|$, it contains an $E$-invariant Sylow $q$-subgroup of $X$. All such Sylows are conjugate by $C$, so $Q\le B_j$. Equation (1) gives $Q=F(B_j)$, so $C$ normalizes $Q$, a contradiction. This proves the test immediately whenever two different primes give factorizations as in (3) of the hypotheses. In particular this shorter argument suffices at $p=3$ if the completion step supplies a factorization for every prime at least five. The remaining proof needs only one such factorization.

## Producing a nontrivial displacement on each plane

We first show $r\mid [C:C\cap M]$. Otherwise take any plane $F$ of $E$ with $Q_F\ne1$. Choose an $E$-invariant Hall $r'$-subgroup $H$ of $C_F$ containing $Q_F$ by [the invariant Hall theorem](../../OddOrder/02-solvable.tex#L599-L613). Then $H\cap C$ is Hall $r'$ in $C$. To see this, extend a Hall $r'$-subgroup of $C$ to another $E$-invariant Hall choice in $C_F$ and use conjugacy under $C$. Since $C\cap M$ has index prime to $r$, the subgroup indices $[C:H\cap C]$ and $[C:C\cap M]$ are coprime, so
$$
                         C=(C\cap M)(C\cap H).
$$
Indeed the order of their set product is a common multiple of both orders and at most $|C|$. The first factor normalizes $Q_F$, since it normalizes $Q$ and commutes with $E$. Thus $\langle Q_F^C\rangle\le H$ is an $E,C$-invariant $r'$-group, giving $Q_F\le B_r$. These $Q_F$ generate $Q$ by [hyperplane generation](../../OddOrder/02-solvable.tex#L748-L772), contradicting (4).

Fix such a plane $F$. The soluble operator group generated by $E,Q_F$ acts coprimely on $U_F$. Choose a Sylow $r$-subgroup $V$ of $U_F$ invariant under both. Then
$$
                               W=[V,Q_F]\ne1.                   \tag{5}
$$
In fact if $[V,Q_F]=1$, then $V\le N_X(Q_F)\le M$. Take $E$-fixed subgroups in (3) at $D=F$. Every fixed element of the product has a fixed decomposition since its number of decompositions is prime to $p$, giving
$$
                            C=C_{U_F}(E)(C\cap M).
$$
Now $C_V(E)$ is Sylow at $r$ in $C_{U_F}(E)$ by the invariant Sylow theorem. If $V\le M$ the displayed index $[C:C\cap M]$ is prime to $r$, contradicting the preceding paragraph. This argument needs no equality between the $E$-fixed points of a normal $q'$-core and the normal $q'$-core of the $E$-fixed points.

The group $W$ is $E,Q_F$-invariant, is an $r$-group fixed by $F$ and satisfies $[W,Q_F]=W$ by [coprime displacement](../../OddOrder/02-solvable.tex#L696-L708). For every line $L\le F$, $V\le C_L$ and $Q_F\le Q_L$. In $C_L/U_L$ the image of $Q_L$ is normal by (3). Thus $[V,Q_F]\le U_L Q_L$. Being an $r$-group with $r\ne q$, $W$ lies in $U_L$.

## A normal subgroup of the complement inside several conjugates

Write
$$
                       D_F=\bigcap_{x\in Q_F} B^x .
$$
It contains $U_L$ for every line $L\le F$, since $Q_F\le C_L$ normalizes $U_L\le B$. We prove $A\le D_F$. For each such line put $P=C_A(L)$. This is a group of order prime to $r$, normalized by $W$ since $W\le B$ centralizes $L$. Coprime displacement gives $P=[P,W]C_P(W)$, and $[P,W]\le U_L$ by normality of $U_L$ in $C_L$.

Let $Y=C_{C_L}(W)$, an $E,Q_F$-invariant subgroup. If $Q\cap Y\ne1$, then $W\le N_X(Q\cap Y)\le M$, so
$$
             W=[W,Q_F]\le U_L\cap Q=1,
$$
contradicting (5). Thus $Q\cap Y=1$. Applying (2) to $YQ_F$ gives $Q_F=Q\cap(YQ_F)\in\operatorname{Syl}_q(YQ_F)$, so $Y$ is a $q'$-group. Since $Q_F\le Q_L$ and $U_LQ_L$ is normal in $C_L$, we obtain $[Y,Q_F]\le Y\cap U_LQ_L\le U_L$. In particular for $y\in C_P(W)\le B\cap Y$ every conjugate by $Q_F$ stays in $B$, proving $C_P(W)\le D_F$. This proves $P\le D_F$. Generation over the lines of this plane gives $A\le D_F$.

Recall $1\ne T=O_u(B)\le A$. Since $T\triangleleft B$ it is normal in $D_F$. As $Q_F$ normalizes $D_F$, we have proved for every plane with $Q_F\ne1$
$$
                         \langle T^{Q_F}\rangle
                           \le O_u(D_F).                        \tag{6}
$$

## Closing the argument by Sylow conjugacy

For a subgroup $Y$ let $w(Y)=\langle T^g:g\in X,\ T^g\le Y\rangle$. It is normalized by $N_X(Y)$ and preserved by operators normalizing $Y$ and $T$.

Fix a plane $F$ with $Q_F\ne1$. Choose an $E,Q_F$-invariant $u$-group $R$ of largest order containing $T$ and generated by $X$-conjugates of $T$. There is at least one by (6). Put $J=N_X(R)$ and $Q_0=J\cap Q\ge Q_F$. Then $J$ is soluble by (1) of the hypotheses, and $Q_0$ is Sylow at $q$ in $J$ by (2).

We claim
$$
                          w(J)\le D=O_{q'}(J).                 \tag{7}
$$
Every $X$-conjugate of $T$ can be written $T^x$ with $x\in Q$, by $X=BQ$ and normality in $B$. If $T^x\le J$, then
$$
                  \langle (T^x)^{Q_0}\rangle
                     =\langle T^{Q_0}\rangle^x\le R^x
$$
since $Q$ is abelian and $Q_0$ normalizes $R$. The left side is consequently a $u$-subgroup of $J$ normalized by $Q_0$. Every such subgroup lies in $D$. In $J/D$ the normal $q$-core is the full Fitting subgroup and is contained in the image of $Q_0$. It normalizes that $u$-subgroup's image and is normalized by it, so centralizes it. Self-centralization of the Fitting subgroup proves the assertion and (7). This direct application to each conjugate uses the abelian factor of $X$.

The group $R$ lies in $D$ by (7). Choose an $E,Q_F$-invariant Sylow $u$-subgroup $V_0$ of $D$ containing $R$, by coprime action. Extend it to an $E$-invariant Sylow $u$-subgroup $P$ of $J$. Then $P\cap D=V_0$. By (7),
$$
                   w(P)=w(V_0)\ \ge R .
$$
This group is invariant under $E,Q_F$, since $V_0$ is and the family of $X$-conjugates is stable under both. Maximality of $R$ gives $w(P)=R$. Therefore $N_X(P)\le J$. This forces $P$ to be Sylow in $X$, by normalizer growth if $P$ were a proper subgroup of a larger $u$-group.

We have proved that for each indicated $F$ there exists an $E$-invariant Sylow $u$-subgroup $P$ of $X$ with $T\le P$ and $Q_F\le N_X(w(P))$. Keep one choice $P,J,Q_0$ fixed. For another plane $F'$ with $Q_{F'}\ne1$ take its corresponding $P'$. There exists $c\in C$ with $(P')^c=P$, hence $Q_{F'}^c\le J$. This is an $E$-invariant $q$-subgroup of $J$. By invariant Sylow extension and conjugacy in $J$, there is $c'\in C\cap J$ with $Q_{F'}^{cc'}\le Q_0$. As $cc'$ commutes with $E$, we have
$$
                        Q_{F'}^{cc'}\le C_Q(F')=Q_{F'} .
$$
The orders agree, proving $Q_{F'}\le J$. All these fixed groups generate $Q$. Thus $Q$ normalizes $1\ne R$, a $q'$-group, contradicting the first consequence of the factorization. This proves the test.

## Bounds

All subgroup choices, including $R$ and the groups $w(Y)$, are tested on the at most $2^{|X|}$ masks, using the given automorphisms and at most $|X|$ conjugating labels for any one subgroup. A generated mask needs at most $|X|$ strict enlargements. The mixed coprime operator group can be represented as a semidirect product of order at most $|E||X|$ and is soluble as an extension of soluble groups. Its action on each indicated $q'$-subgroup is coprime because the entire group $X$ has order prime to $p$. The invariant Hall and Sylow results used above are those for the finite tables in [I.2](../../OddOrder/02-solvable.tex), and the only solubility results used on unrestricted orders before establishing the factorization contradiction are the fixed two-prime and odd-order implications cited at the outset.
