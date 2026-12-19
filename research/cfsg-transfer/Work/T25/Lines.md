# A line centralizer outside a weak core

Let $p$ be odd, $P\in\operatorname{Syl}_p(G)$ with elementary rank at least four, and $A=A(P)$ the weak core of [Signals](Signals.md). Assume every plane in $P$ extends to a triple in $P$, as proved at three in [Planes P3](Planes.md). No characteristic-two condition or catalogue input is needed in this note.

For $L\le P$ of order $p$ write
$$
     X=C_G(L),\quad K=O_{p'}(X),\quad Y=X/K,\quad
     F=O_p(Y),\quad D=C_Y(F),\quad B=X\cap A.
$$
Bars denote projection to $Y$.

**Theorem.** Either $X\le A$, or all the following conditions hold.

1. $K\le B$, $F$ is cyclic and $Y/F$ is almost simple with a nonabelian simple socle of order divisible by $p$. There is a normal quasisimple $V\le D$ mapping onto that socle and $C_Y(V)=F$.
2. Its canonical $p$-component $J\le X$ is normal in $X$, and **every $p$-subgroup of $C_G(J)$ is cyclic**.
3. If $L$ lies in an elementary group $E\le P$ realizing the maximum local rank $e_p(G)$ in a 2-local, then $E,x,J$ with any generator $x$ of $L$ satisfy the [$\widehat S$ predicate](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Assembly/GL83LocalCore.lean#L98-L118). The action of $E$ on the simple quotient of $V$ has kernel $L$. If $J\cap K\le Z(J)$, then $J$ is an actual component and the same data satisfy $S^*$.

In particular if every line is constrained as in [Constrained](Constrained.md), then $A=G$ or $A$ is strongly $p$-embedded. The same conclusion follows whenever all the $X$ are contained in $A$.

## L1. Normalizers containing a plane

For every $p$-subgroup $T\le A$ with $r_p(T)\ge2$,
$$
                              N_G(T)\le A.                              \tag{1}
$$
Indeed conjugate $T$ into $P$ by an element of $A$ and use [Planes P4](Planes.md). Every line of $P$ lies in a plane. If a central order-$p$ subgroup is different from the line, use their product. Otherwise the line itself is central and any other subgroup of order $p$ works. Thus $L$ lies in a triple $T=L\times U$ for an elementary plane $U\le C_P(L)$. The group $K$ is $U$-invariant of order prime to $p$. For each line $I\le U$, $C_K(I)\le C_G(LI)\le A$ by (1). Generation by these fixed groups gives $K\le B$.

Moreover $B$ contains a Sylow $p$-subgroup of $X$, by taking one of $B$ through $T$. If it were not Sylow in $X$, normalizer growth inside a larger $p$-group in $X$ would violate (1). In $Y$ we therefore have
$$
      \bar B\text{ contains a Sylow }p\text{-subgroup of }Y,\qquad
        N_Y(W)\le\bar B\quad(W\le\bar B\text{ a }p\text{-group},
                                               \ r_p(W)\ge2).           \tag{2}
$$
To verify the last claim take a Sylow lift of $W$ through $K$, inside $B$. Its normalizer in $X$ surjects onto $N_Y(W)$ by Sylow conjugacy in the inverse image of $W$. Apply (1).

Suppose henceforth $X\nleq A$, so $\bar B<Y$. No normal subgroup of $Y$ having $p$-rank at least two can be contained in $\bar B$, by (2) on its Sylow subgroup and the Frattini argument. Thus $F$, which contains the central $\bar L$, is cyclic by [Overgroups §2](../../B7/Overgroups.md). The image of $Y$ in $\operatorname{Aut}(F)$ fixes $\bar L$ and is a $p$-group, since units modulo $p^d=|F|$ congruent to one modulo $p$ form a $p$-group. If $D=F$, then $Y$ is a $p$-group and hence cyclic, contradicting the triple above.

## L2. Only one simple factor

Use [Selection V1](Selection.md) at $L$. The socle of $D/F$ has nonabelian simple factors of order divisible by $p$, and their commuting quasisimple lifts $V_i$ in $D$ form a nonempty family permuted by $Y$. In each $V_i$ choose an element $u_i$ of order $p$ outside its center. This is possible by Cauchy if the center is trivial, and by the transfer and odd-$p$ argument of [Permutation P4](Permutation.md) otherwise, since $Z(V_i)\le F$ is cyclic. The commuting elements $u_i$ and $\bar L$ lie in a common Sylow subgroup of $Y$. Conjugate them simultaneously into $\bar B$, permitting a reindexing of the factors. For each $i$, the subgroup $\bar L\langle u_i\rangle$ is a plane. If there were two or more factors, each $V_j$ would centralize one of these planes, using $i\ne j$, and so be in $\bar B$ by (2). The product of the $V_j$ would be normal in $Y$ with $p$-rank at least two and contained in $\bar B$, impossible.

Write $V$ for the unique lift. It is normal in $Y$, and $C_D(V)=F$ by triviality of the socle centralizer in $D/F$. As $Y/D$ is a $p$-group, $C_Y(V)$ is a normal $p$-group, hence $C_Y(V)=F$. Any automorphism of $V$ acting trivially on $V/Z(V)$ is trivial by perfection, since its central discrepancies define a homomorphism. Therefore conjugation gives
$$
                  V/Z(V)\ \le\ Y/F\ \le\ \operatorname{Aut}(V/Z(V)).
$$
The inner subgroup is the full socle, since any distinct minimal normal subgroup would centralize it.

## L3. The two markings

In fact L3 applies whenever $F$ is cyclic and $D/F$ has a unique simple socle factor, without an escaping centralizer or the plane-extension hypothesis. The last paragraph of L2 applies under those two conditions.

Take $J$ generated by the $p$-elements in the preimage of $V$, the canonical $p$-component from Selection V1. It is normal in $X$, and $O_{p'}(J)=J\cap K$. Every $p$-subgroup of $C_X(J)$ embeds in $C_Y(V)=F$, hence is cyclic. Since $L\le C_G(J)$, take a Sylow $p$-subgroup of this last group containing $L$. If noncyclic it has a plane by the odd-$p$ lemma in Overgroups §2, and the central-line argument of L1 inside this Sylow gives a plane **through $L$**. Such a plane lies in $C_X(J)$, impossible. Sylow conjugacy proves the global cyclicity assertion.

Every $E$ as in the theorem normalizes $J$, and
$$
     \{b\in E:[J,b]\le O_{p'}(J)\}
                =\{b\in E:\bar b\in C_Y(V)\}=L .
$$
Here $\bar E$ meets the cyclic $F$ precisely in $\bar L$. This proves the kernel test of $\widehat S$ and, by perfection of $V$, also the kernel assertion on $V/Z(V)$. If $J\cap K$ is central in $J$, then $J$ is perfect. Indeed $J'$ already surjects onto $V$, is normal in $X$, and the minimality of the $p$-component in Selection V1 forces $J'=J$. The full preimage in $J$ of $Z(V)$ is central by the same homomorphism argument on this perfect group. Hence $J$ is quasisimple and an actual component of $X$, proving $S^*$.

## L4. From lines to strong embedding

If $C_G(L)\le A$ for every line of $P$, then $N_G(L)\le A$ as well. Take a Sylow subgroup of $C_G(L)$ containing a triple through $L$ and use (1) on it. The Frattini argument in $N_G(L)$ gives the containment. For a nonidentity cyclic subgroup of $P$ its line is characteristic, so (1) now holds for every nontrivial $p$-subgroup of $A$.

For completeness if $A<G$ and $A\cap A^g$ contains a nontrivial $p$-group for some $g\notin A$, take $D_0$ Sylow in that intersection and maximize its order over such $g$. If $D_0$ is Sylow in $G$, the equality up to conjugation of Sylows in $A$ puts $g$ in $A$ using the Sylow normalizer, impossible. Otherwise normalizer growth inside $A^g$ gives a $p$-subgroup of its normalizer of $D_0$ strictly larger than $D_0$. This lies in $A$, again impossible. Thus $A$ is strongly $p$-embedded.

## L5. Bounds and scope

The masks, quotient lifts and graph computations of [Signals S5](Signals.md) and [Selection V5](Selection.md) suffice. The only additional choice is a list of order-$p$ elements, one from each of at most $n$ factors in a table of size at most $n$. Testing all lists takes at most $n^n$ trials. The constructions therefore have bounded traces in $I\Sigma_1$. The elementary strong-embedding implication is over the original group table. In the alternative $Y/F$ is a section of the proper $C_G(L)$ on the B8 domain. The existence of a realizing elementary group through an escaping line, centrality of its $p'$-kernel and all the additional Lie-type clauses remain separate requirements.
