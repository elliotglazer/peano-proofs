# A replacement for the unique-fixed-point step

All groups here are finite. Put $x^g=g^{-1}xg$. The involution graph has vertices the elements of order two, with edges between distinct commuting elements. Paths may repeat vertices in proofs, and consecutive duplicates may be deleted. A $2$-central involution belongs to the center of some Sylow $2$-subgroup.

## N1. A class graph

Suppose the involution graph of $G$ is connected and for every involution $t$,

$$
 H_t=C_G(t),\qquad Q_t=O_2(H_t),\qquad C_{H_t}(Q_t)\le Q_t.
 \tag{1}
$$

Fix **one conjugacy class** $\mathcal Z$ of $2$-central involutions. Its induced graph is connected. In fact $\mathcal Z\cap H_t$ is nonempty with diameter at most three for each $t$.

**Proof.** Every Sylow $2$-subgroup $S$ of $G$ has $Z(S)\cap\mathcal Z\ne\varnothing$ by Sylow conjugacy. For each $T\in\operatorname{Syl}_2(H_t)$ extend $T$ to such an $S$ and take $z_T\in Z(S)\cap\mathcal Z$. Both $t$ and $Q_t$ lie in $T$, since a normal $2$-subgroup multiplied by $T$ gives a $2$-subgroup. Consequently $z_T$ commutes with $t$ and centralizes $Q_t$, so

$$
                  z_T\in C_{H_t}(Q_t)=Z(Q_t).
$$

Any $z\in\mathcal Z\cap H_t$ belongs to some $T$ as above and commutes with $z_T$. Two choices $z,w$ can thus be joined by $z,z_T,z_{T'},w$, since the middle two lie in the same abelian group. This argument does not assume that an arbitrary Sylow subgroup of $G$ containing $t$ contains $Q_t$.

If $t$ and $u$ commute, extend $\langle t,u\rangle$ to a Sylow $2$-subgroup of $G$. Its center meets $\mathcal Z$ inside $H_t\cap H_u$. The preceding connected subgraphs therefore overlap along every edge of the full graph. They cover $\mathcal Z$ by taking $t=z$ at a vertex $z\in\mathcal Z$. This proves the assertion. $\square$

## N2. The proper normalizer

Under (1) and connectivity, let $N\le G$. Suppose some involution $z$ fixes just one point of the transitive left action of $G$ on $G/N$, and belongs to the center of a Sylow $2$-subgroup of the stabilizer of that point. Then $N=G$.

**Proof.** The other points occur in pairs under $z$, so $[G:N]$ is odd. The Sylow subgroup in the hypothesis is Sylow in $G$ as well. Set $\mathcal Z=z^G$. Every element of $\mathcal Z$ has a unique fixed point by conjugacy. If two of them commute, each preserves the singleton fixed set of the other. Their fixed points coincide. By N1 all the points so obtained coincide. The unique common point is $G$-invariant since conjugation preserves $\mathcal Z$, and transitivity forces degree one. $\square$

In particular, assume the B8 domain of [IV, Corollary 22.5](../../FinalRank/22-catalogue.tex#L426). Condition (1) holds because $H_t=N_G(\langle t\rangle)$ is a full $2$-local. For **any** nontrivial $G_0\le G$ let $N=N_G(G_0)$. The alternative

* $N=G$, or
* $N<G$ and an involution $z\in N$ central in a Sylow $2$-subgroup of $N$ fixes only $N$ on $G/N$

forces $G_0=G$ by N2 and simplicity. Also $Z(G_0)=1$ since the group is nonabelian simple. Hence an isomorphism $\theta:G_0/Z(G_0)\to Y$ to an admissible indexed matrix table gives the required list $g\mapsto\theta(gZ(G_0))$ on the original labels. This proves the whole deduction from the displayed alternative, bypassing both Holt and the ensuing classification of its two exits. No $K_C$ premise enters this deduction. It does **not** yet establish the displayed alternative for an arbitrary constructed $G_0$.

## N3. Tests that suffice before proving a coset assertion

Suppose again that $G$ is nonabelian simple, satisfies (1) and has connected involution graph. Fix $S\in\operatorname{Syl}_2(G)$ and $z\in Z(S)$ of order two. For $N\le G$ any one of the following conditions suffices for $N=G$.

1. $C_G(z)\le N$ and $z^G\cap S\subseteq z^N$.
2. $C_G(s)\le N$ for every $s\in z^G\cap S$.
3. $C_G(z)\le N$ and $z^G\cap C_G(z)\subseteq N$, with $C_G(u)\le N$ for every $u\in z^G\cap C_G(z)$.

In (3) the first two requirements follow from the last. In each test $S\le N$. For (1), every $N$-involution is $N$-conjugate into $S$, since $S$ is Sylow in $N$. Thus $z^G\cap N=z^N$. A fixed coset $gN$ satisfies $z^g=z^n$ for some $n\in N$, so $gn^{-1}\in C_G(z)\le N$ and $gN=N$. This is the second alternative of N2 if $N$ is proper. Equivalently, uniqueness of this coset implies $C_G(z)\le N$ and $z^G\cap N=z^N$ by the same fixed-coset test. Thus (1) is an exact reformulation.

For (2), Sylow conjugacy inside $N$ yields $C_G(u)\le N$ for every $u\in z^G\cap N$. Each neighbor of such $u$ in the class graph is then in $N$. N1 propagates membership to the whole class. Its generated group is nontrivial normal in $G$ and hence all of $G$. Finally (3) implies (2) because $S\le C_G(z)$. These tests allow several $N$-classes in (2), and require no centralizer comparison for involutions of other $G$-classes.

### A test using only orders and one centralizer

If $z$ is central in a Sylow $2$-subgroup of $N$ and $C_G(z)\le N$, that Sylow subgroup need not yet be Sylow in $G$. It suffices to prove that $z^G\cap N=z^N$, or even to show for each involution $u\in N$ outside $z^N$ that $|C_N(u)|$ fails to divide $|C_N(z)|$. In the latter case conjugacy of $u$ to $z$ in $G$ would give

$$
                     |C_N(u)|\mid |C_G(u)|=|C_G(z)|=|C_N(z)| .
$$

Once $z^G\cap N=z^N$, the fixed-coset proof of (1) gives uniqueness directly, and N2 proves $N=G$. Conversely, for **any** proper $N$ and such $z$ with $C_G(z)\le N$, some $u\in N$ is $G$-conjugate but not $N$-conjugate to $z$, and $|C_N(u)|\mid |C_N(z)|$. This conclusion can be used with local invariants finer than orders.

## N4. Uniformity and dependency checks

The only group operations used above are conjugation, cosets and orbits, products of normalizing subgroups, generated subgroups and the Sylow operations. See [v2, the reusable operations and Sylow proof](../../../../releases/cfsg-v2.0.0/cfsg.tex#L700-L779). In particular the existence argument there counts subsets of the full table, and gives containment and conjugacy by the action on cosets of odd cardinality. For $n=|G|$ subgroup and core tests use masks below $2^n$. The core can be found by multiplying all normal $2$-subgroups successively. A class is enumerated by $n$ conjugations. Each reachability test needs at most $n$ passes adding all neighbors. In N1 an explicit connecting path can use at most $n$ subgraphs of diameter three along a simple path in the full graph, then repeated vertices may be removed. Cosets use least representatives, at most $n$ in number. All lists and outward transports use bounded scans with primitive recursive bounds. In particular the path and fixed-point inductions run on lists, without quantification over arbitrary paths in arithmetic. These arguments thus hold internally in $I\Sigma_1$ by the trace convention of [v2, §2](../../../../releases/cfsg-v2.0.0/cfsg.tex).

The source target is the [proper-normalizer deduction, lines 247–319](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/StandardType/GGCharTwoClosing.lean#L247-L319). Our additional connectivity premise is available in IV. The argument makes no use of the source's stronger requirement of an answer specifically in the characteristic-two Lie catalogue.
