# A maximal kernel for the moving group

Use [Selection V4](Selection.md). Thus $E$ has no elementary extension and passes the stated parity tests. For a moved hyperplane $U$ take the $E$-invariant 2-group $R\le C_Q(U)$ of that result. Write
$$
                  \mathcal V=\{1\ne B\le U:R\nleq K_B\}.
$$
Every plane of $U$ contains a line in $\mathcal V$. This family is closed under nontrivial subgroups, since $C_{K_L}(B)\le K_B$ when $L\le B$. In this note all $K_B$ are the actual centralizer cores.

## K1. A maximal member

Let $B$ be any maximal member of $\mathcal V$. In $Y=Y_B$, write bars for images from $X_B$. The image $\bar R$ is nontrivial, centralizes $\bar U$, is $E$-invariant and satisfies $\bar R=[\bar R,\bar E]$. It lies in $D_B$ by [Constrained C3](Constrained.md). By [Orbits F1–F2](Orbits.md) it fixes each simple socle factor $S_i$ of $D_B/Z_B$ as a set. That proof uses just maximality of $E$, the action on $R$ and the indicated centralizer conditions, all valid here at $B$ of arbitrary rank. It acts nontrivially on at least one $S_i$. Call such a factor active.

For $x\in U\setminus B$ one has
$$
                      \bar R\le O_{p'}(C_Y(\bar x)).                  \tag{1}
$$
Indeed by maximality $R\le K_{\langle B,x\rangle}$, and the latter projects to the indicated core because $X_{\langle B,x\rangle}\to C_Y(\bar x)$ is onto by the fixed-coset argument. In particular (1) holds without assuming that $\langle B,x\rangle$ is constrained.

## K2. Exact kernel at every active factor

Each active $S_i$ is stabilized by $U$, and
$$
       \{e\in E:e\text{ stabilizes }S_i\text{ and acts trivially on }S_i\}
                                 = B .                               \tag{2}
$$
The $E$-orbit of this factor has length one or $p$.

For $x\in U\setminus B$, take the product of the centralized lifted factors and the length-$p$ diagonals for $\bar x$ as in [Maximal M1](Maximal.md). It is normal in $C_Y(\bar x)$, with no nontrivial normal $p'$-subgroup. Thus it commutes with the right side of (1). Since $\bar R$ fixes the factors separately, commuting with a diagonal implies centralization on every factor of its support, by projection there. Hence $\bar x$ can neither move an active factor nor centralize it. This proves (2) on $U$ since $B$ acts trivially.

If $e\in E\setminus U$ stabilized an active factor and acted trivially on it, the action there of $[\bar R,\bar e]$ would be trivial. But $[\bar R,\bar e]=\bar R$, since $E=\langle U,e\rangle$ and $U$ centralizes $R$. Thus (2) holds. The orbit assertion follows from $[E:U]=p$.

Let $J_i$ be the canonical $p$-component upstairs in $X_B$ for this factor. Its normalizer in $E$ equals the stabilizer of $S_i$, since the construction in Selection V1 commutes with conjugation, and ordinary conjugation of $J_i$ determines conjugation of the factor. Hence
$$
            \{e\in E\cap N_G(J_i):[J_i,e]\le O_{p'}(J_i)\}=B           \tag{3}
$$
by perfection of its quotient $V_i$, as in [Lines L3](Lines.md). If $B$ is a line then (3) gives exactly $\widehat S$ for any generator of $B$, even if $E$ permutes the component. The stronger $S^*$ and Lie marking do not follow merely from this kernel test.

## K3. Rank retained

Put $d=m-r_p(B)$, and let $t$ measure the maximum elementary rank in $V_i$ modulo its center as in [Orbits F3](Orbits.md). Then $t\ge1$ by the normal-complement argument of Maximal M3. If $E$ moves an active factor, then
$$
              (p-1)t\le d,\qquad
              r_p(\operatorname{im}(U\to\operatorname{Aut}(S_i)))=d-1.
$$
Indeed in Orbits F3 the stabilizer is $U$ with action kernel $B$. In particular if $d<p-1$ every active factor is $E$-invariant, with induced elementary automorphism group of rank exactly $d$. This applies when $m=4$ and $p\ge5$, whatever the central kernels. Without the inequality one can also apply [Permutation](Permutation.md) when those kernels are cyclic.

If $B$ has higher rank than one, the data are still in a section of the proper centralizer $X_B$. Equation (3) has kernel $B$, which cannot be replaced by a line without a further argument. The maximization is over at most $2^n$ subgroups, and the products and orbit tests have the bounds of [Selection V5](Selection.md) and Orbits F4, giving bounded finite traces in $I\Sigma_1$.
