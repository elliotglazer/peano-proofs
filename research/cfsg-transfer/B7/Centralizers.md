# Plane centralizers and numerical obstructions to a local core

Use the notation of [Graph.md](Graph.md). Fix an elementary abelian $p$-subgroup $E$ of rank $k\ge3$ and a Sylow $P$ through $E$. Let $H=A(P)$ and $Q=O_2(H)$. All triples of $E$ belong to one component $\Delta$. Put
$$
 D_U=O_2(C_G(U)),\qquad
 J_E=\langle D_U:U<E,\ [E:U]=p\rangle,\qquad
 L_E=\langle C_G(U):U<E,\ [E:U]=p\rangle .
$$
Every hyperplane $U$ contains a plane extending inside $E$. Thus $C_G(U)\le H$. Also $N_G(E)\le H$ since its elements preserve $\Delta$.

## 1. Exact intersections

For each hyperplane,
$$
                 C_Q(U)=Q\cap D_U .
$$
Indeed $C_Q(U)$ is normal in $C_G(U)$. Generation by hyperplane centralizers [Graph.md, (1)](Graph.md) now gives
$$
 Q\le J_E\le L_E\le H.
$$
For $Y_E=J_E$ or $L_E$ it follows that
$$
            Q=\bigcap_{h\in H} O_2(Y_{E^h}) .                         \tag{1}
$$
The right side is an $H$-normal 2-group and contains $Q$ by the inclusions just proved. One can replace the orbit by all rank-$k$ elementary groups having triples in $\Delta$, since these too contain $Q$ in the indicated 2-cores. Under $\mathsf T(G)$, if $Q\ne1$ then every $Y$ with $Q\le Y\le H$ is of characteristic two. Indeed $Q\le O_2(Y)$ and $C_G(Q)\le Q$ by Graph.md. This applies in particular to $J_E,L_E$.

For $k=3$ there is a useful sufficient hypothesis to avoid all conjugate intersections for $L_E$.

> For every plane $U\le E$, the triples through $U$ are transitive under $C_G(U)$.

Under this hypothesis
$$
 H=L_E N_G(E),\qquad Q=O_2(L_E).                                      \tag{2}
$$
In fact $L_E$ is normalized by $N_G(E)$. The neighbors of $E$ are conjugate to $E$ under $L_E$. The same holds at every $L_E$-translate, so the orbit is the entire component. This proves the product formula. As $Q\le L_E\triangleleft H$, equality of the two 2-cores follows.

The sufficient hypothesis holds if every Sylow $p$-subgroup has just one triple. For $E,F$ through $U$, take Sylows of $C_G(U)$ containing them and conjugate one Sylow to the other in $C_G(U)$. The common Sylow lies in a Sylow of $G$, so the aligned triples coincide. In particular (2) holds for abelian Sylows of rank three. More generally transitivity is needed only at $E$, and the claim can be checked inside the individual plane centralizers.

If $G$ is nonabelian simple, $k=3$, the transitivity hypothesis holds and $\Gamma_p$ is connected, then $L_E=G$. Indeed $H=G$ and $L_E$ is normal there and contains $E$. This gives a generation test used in [Recognition.md](Recognition.md).

## 2. Counting the required characters

Assume $\mathsf T(G)$ and $Q>1$. Take $V=Q/\Phi$ with $\Phi=Q^2[Q,Q]$, an elementary abelian 2-group. The action of $E$ on $V$ is faithful. To see this, suppose $1\ne e\in E$ acts trivially. Each coset of $\Phi$ is $e$-stable and has size prime to $p$, so has an $e$-fixed representative. This gives $Q=C_Q(e)\Phi$. Every maximal proper subgroup of a finite 2-group is normal of index two by the normalizer condition and Cauchy's theorem, so contains $\Phi$. Thus $C_Q(e)=Q$, contrary to $C_G(Q)\le Q$.

Over a splitting field for $X^p-1$ in characteristic two choose a primitive $p$-th root $\zeta$. Identify the characters of $E$ with its dual $E^*$ over $\mathbf F_p$ using $\lambda\mapsto\zeta^\lambda$. Denote by $\Lambda$ the **set** of nonzero characters on $V$ and by $a_\lambda>0$ their multiplicities. The set spans $E^*$ by faithfulness. The set and multiplicities are invariant under
$$
 B=\langle 2I,\ N_G(E)/C_G(E)\rangle\ \le\mathrm{GL}(E^*),
$$
where the normalizer acts by the dual action. Indeed conjugation preserves $Q,\Phi$ and the squaring map on the splitting field preserves the matrices over $\mathbf F_2$. The orbits of $2I$ on nonzero characters all have size $d=\operatorname{ord}_p(2)$.

For each $U$ and for the full group the following bounds hold, with $v_2$ the 2-adic valuation:
$$
 \begin{aligned}
 \sum_{\lambda\in\Lambda,\ \ker\lambda=U}a_\lambda
   &\le v_2([D_U:C_{D_U}(E)]),\\
 \sum_{\lambda\in\Lambda}a_\lambda
   &\le v_2([G:N_G(E)]).                                              \tag{3}
 \end{aligned}
$$
For the first, $C_Q(U)$ maps onto $C_V(U)$ by the same fixed-coset argument. The ratio $|C_V(U)|/|C_V(E)|$ is two to the indicated sum, by simultaneous diagonalization and invariance of ranks under field extension. It is at most $[C_Q(U):C_Q(E)]$ and hence at most $[D_U:C_{D_U}(E)]$ by $C_Q(U)\le D_U$. For the second, $N_G(E)\cap Q=C_Q(E)$ since commutators lie in $E\cap Q$. Now $Q N_G(E)$ is a subgroup of $H$ and $[Q:C_Q(E)]\ge[V:C_V(E)]$. This proves (3).

Consequently one can discard all nonzero characters whose kernel $U$ has $[D_U:C_{D_U}(E)]<2^d$. Among those remaining there must be a union of $B$-orbits spanning $E^*$, subject to both budgets in (3) even with multiplicities all set to one. Failure of this finite test at **any** $E$ of rank at least three proves $Q=1$ at that prime. In particular the hyperplanes with $[D_U,E]\ne1$ must have trivial intersection, and
$$
                          v_2([G:N_G(E)])\ge k d.
$$
If the normalizer is transitive on hyperplanes, every hyperplane must contribute and the lower bound becomes $d(p^k-1)/(p-1)$. If the group $B$ above is transitive on nonzero characters it becomes $p^k-1$.

These tests use the **2-core** of the relevant centralizer. The presence of a large Sylow 2-subgroup in a centralizer does not suffice to pass the test.

## 3. Implications for B7 and bounds

At any selected prime where a local core is claimed, $r_p(G)=3$ by $P\le H$ and $e(G)=3$. A single triple suffices to apply (3). For example a possible local core at 5 requires $2^{12}$ dividing the index of its triple normalizer. At 7 it requires $2^9$. In the projected linear and symplectic configurations of [Split.md](Split.md) all $D_U$ vanish, excluding a local core there before identification of the full group. Formula (1) also supplies an exact fallback when (3) passes.

Take $n=|G|$. Each group $D_U$ can be computed by listing the normal 2-subgroups of $C_G(U)$ and multiplying them. This uses at most $2^n$ masks per centralizer. Alternatively, to refute $Q>1$ by (3), upper bounds on these orders can come from any verified structural description of the centralizers. The dual list has size $p^k=|E|\le n$. Each orbit is computed by closure on that list. One may enumerate all subsets for the two budgets, then test span by row reduction. The simultaneous eigenspace argument uses the finite splitting construction in Graph.md. All these arrays and tests have primitive recursive bounds. This is a paper proof in the manuscript's $I\Sigma_1$ interpretation.
