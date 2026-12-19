# T25 · A local prime at rank at least four

This is mathematical work for [B8](../../PLAN-30.md) at project revision `a353e318d13a88a08780c78c7e65853d8389bec6`. No release or new verification verdict is made here.

Use the finite multiplication table $G$ of order $n$ in [IV, Corollary 22.5](../../FinalRank/22-catalogue.tex#L426), a nonabelian simple group of elementary 2-rank at least three with connected involution graph and no strongly embedded subgroup at two. Assume $K_C(G)$ for nonabelian simple quotients $U/V$ with $U<G$. Each full 2-local $H=N_G(R)$, $R$ a nonidentity 2-group, satisfies $C_H(O_2(H))\le O_2(H)$. For odd primes put $e_p=\max_H r_p(H)$, $\beta_j=\{p:e_p\ge j\}$, and suppose $\beta_4$ nonempty. All ranks are elementary abelian. Every argument is to work in $I\Sigma_1$ on these tables.

The target is an exhaustive reduction to one of the following inputs in this same $G$.

* **T26.** A maximal 2-local $M$ strongly $p$-embedded with $r_p(M)=e_p\ge4$ and $H\le M$ whenever $H$ is a 2-local with $r_p(H\cap M)\ge2$. Choose $p=3$ if possible in $\beta_4$, else $p\ge5$ with $e_3\le3$.
* **T27.** At $p=3$, $e_p=m\ge4$, a maximal 2-local of $p$-rank $m$ whose 2-core has all characteristic abelian subgroups cyclic. The [T27 theorem](../T27/README.md) accepts this without the $\Delta_0(3)$ assumption of the historical selection route.
* **T28.** At $e_p=m\ge4$ with $\Delta_0(p)$, a full marked standard configuration, including $S^*$ on the same data as the standard-type conditions.

Use [SourceRoute §§1–2, 4](../../B8/SourceRoute.md), [Graph](../../B7/Graph.md) and [UniqueThree](../../HighRank/large/UniqueThree.md) as starting points. The historical GL implications A, B, C and the exceptional-line exclusion remain inputs wherever used without proof. Seek replacements. The rank-reduction exit may change the chosen prime. Preserve $W(q)$ for $e_q>m$ and record the initial failing prime separately. Catalogue recognition and transport of the resulting $C(G)$ are downstream. Subgroups, paths, normalizers, and actions will be represented by masks and finite lists with bounds in $n$.

The proof, review, source ledger and any test material belong in this directory. See the local README for status and unresolved hypotheses. No external communication, publication or changes to existing releases are part of this work.
