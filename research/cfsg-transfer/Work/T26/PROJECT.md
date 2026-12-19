# T26 · Strong embedding at high odd local rank

**Target.** In the last case of [IV, Corollary 22.5](../../FinalRank/22-catalogue.tex#L426), assume T25 supplies a maximal 2-local $H$ and an odd prime $p$ with

* $r_p(H)=e_p(G)\ge 4$,
* $H$ strongly $p$-embedded, meaning $p\nmid |H\cap H^g|$ for every $g\notin H$,
* $D\le H$ whenever $D$ is the full normalizer of a nontrivial 2-subgroup and $r_p(D\cap H)\ge2$,
* $p=3$ if $e_3(G)\ge4$.

Seek a contradiction in $I\Sigma_1$ or an indexed answer on the given simple group table. The local hypothesis on all full normalizers is $C_D(O_2(D))\le O_2(D)$. Proper-section data $K_C(G)$ give answers only for nonabelian simple $U/V$ with $V\triangleleft U<G$. The involution graph is connected, $r_2(G)\ge3$, and there is no strong embedding at two.

**Inputs and consumers.** See [PLAN-30](../../PLAN-30.md), [source comparison](../../B8/SourceRoute.md), [the exceptional-line reduction](../../HighRank/large/ExceptionalClosure.md) and [the plane normalizer](../../HighRank/large/PlaneNormalizer.md). Distinguish the two choices of prime, the layer of $H/O_{p'}(H)$, and strict versus equality in local binary displacement. Results go to T25 and T30. Baseline commit `a353e318d13a88a08780c78c7e65853d8389bec6`. All work here is a mathematical handoff, with no change to a release.
