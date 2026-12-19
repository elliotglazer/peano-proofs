# A unitary index bound and the revised classification input

19 December 2026. This supplements [M1d–e](../SOURCES.md#L55-L59) and [the unitary row](Review2.md#L56-L60). The SHA-256 of [G2](../Sections/G2.tex) is `7802e452bf793c5efd49376277d64f2ae31e5f1e00bfc6d39fed182984de82f5`.

## The factor two for every field

Here is an alternative proof of [M, Unitary/Heisenberg, 606–729](https://github.com/mahdi-jfri/MarotiOrdersOfPrimitiveGroups/blob/024b9e6b063e6f74f60025cf52f70a0578f1eca0/Maroti/Unitary/Heisenberg.lean#L606-L729), including residual dimensions one and two. Let $q=p^f$, $m=t-2\ge1$, $(t,q)\ne(3,2)$. Every proper subgroup of the simple $\mathrm{PSU}_t(q)$ has index at least $2p q^m$.

Use [the triangular matrices](Classification.md#L107) on a hyperbolic pair and a Hermitian space $W$ of dimension $m$ over $K=\mathbb F_{q^2}$. Write $h$ linear in the second entry and $\bar a=a^q$. Their group $U$ survives the scalar quotient, with trace-zero centre $Z$ and $U/Z=W$. Lifts of $v,w$ commute exactly when $h(v,w)\in\mathbb F_q$. The coset action is faithful. Each $U$-orbit moved by $Z$ has size at least $p q^m$ by [G2, 105–115](../Sections/G2.tex#L105-L115), since $[U:Z]=q^{2m}$.

Suppose just one such orbit occurs. Its stabilizer in $U$ at a point has intersection $D$ with $Z$ and image $A$ in $W$, both constant on the orbit. Hence both are invariant under
$$
\operatorname{diag}(a,B,\bar a^{-1}),\qquad
a\in K^\times,\quad B\in\mathrm U(W),\quad \det B=\bar a/a.
$$
These act on $Z,W$ by $a\bar a,\bar a B$ respectively. Every $a$ works by scaling one orthonormal coordinate of $B$. Norms cover $\mathbb F_q^\times$ by the root bound for $X^{q+1}-1$. Thus $D=0$ and $h(A,A)\subseteq\mathbb F_q$.

Take $0\ne v\in A$. If $m=1$, invariance forces $\bar a^2/a\in\mathbb F_q$ for every $a$, hence $a^{3(q-1)}=1$, impossible since $q>2$. If $m\ge2$, choose an isotropic $u$ with $h(u,v)\ne0$. In each orthonormal coordinate pair the vectors $(1,b)$ of norm zero span the pair since $b\bar b=-1$ has $q+1$ solutions. For $0\ne c$ of trace zero the determinant-one isometry $w\mapsto w+cu h(u,w)$ gives $cu h(u,v)\in A$ by subtraction. Complete $u$ to a hyperbolic pair by adjusting a partner using the surjective trace. Take $B$ diagonal on that pair with factors $\bar a,a^{-1}$, identity elsewhere. Pairing the resulting vector with $v$ gives
$$
\bar a^2 c\,h(v,u)h(u,v)\in\mathbb F_q \qquad(a\ne0).
$$
Dividing by the value at one forces $a^{2(q-1)}=1$ for every $a$, impossible even at $q=2$. Thus $A=0$. The sole orbit then has size $|U|=q^{2m+1}\ge2p q^m$. Two moved orbits already give the bound. The choices require only field and vector lists.

## Where the new section argument applies

In [C](../../cfsg-transfer/Work/Papers/transfer.tex), TeX SHA-256 `2d82a1d3e6cac34cc496b194e369164213c1e7088871a306f512ea63f635feac`, [§30](../../cfsg-transfer/Work/Transfer/T22/section.tex#L94-L185) uses $\mathrm{PSU}_6(2)\le{}^2E_6(2)$ for a different purpose. The five-space is in the simple quotient $(D/R)/(C/R)$ of the perfect $D/R$ with odd nilpotent kernel, exactly [the source hypotheses at $m=3$](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/RankThree/Coprime/HighTwoRankOddKernel.lean#L242-L266). The unitary subgroup is pulled back after centrality. In both uses (lines 11706–11716 and 11895–11908, 11958–11960) the two large sporadics would be sections of the original $X<G$. Indeed, lift a component or simple subgroup through the quotient map, then factor its centre as needed. For $1\ne R\le X$ a $2$-group, $N_X(R)\le N_G(R)$ gives $e(X)\le e(G)$. No such inequality for general quotients is required. The rank-three case is discharged at lines 13976–13998 before [G1](../Sections/G1.tex#L9-L71) takes the table theorem and the first assertion of Proposition 15.1.
