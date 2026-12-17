# One PL assertion in first-order Peano arithmetic

**PL-P · R33 · v1.29.0 · 17 December 2026 UTC**

For each natural $d$ let $C_d(K,w)$ and $M_d(K,r)$ be the finite tests of [§1](../../releases/v1.29.0/pl-spheres.tex#L158-L246). The scope includes malformed inputs, the case $d=0$, links with the empty face, arbitrary vertex names, bijective relabelings and the empty trace. For $d>0$ a pure finite complex is given with link traces and paired integral chain bases. The inputs from dimension two on have a rooted spanning tree and reductions for its nontree edge loops. The target is the boundary of a $(d+1)$-simplex.

Give one paper proof in PA of

$$
\forall d\,\left(\left[\forall K,w\,(C_d(K,w)\ \Rightarrow\ \exists r\, M_d(K,r))\right]\ \longleftrightarrow\ d\ne 4\right).
$$

There is no bound imposed on trace length, intermediate size or witness size. In dimensions one and two also prove the bounds of Proposition 3.1 apart from relabeling. In dimension four use the [previous PA construction](../../verification/pl4.md) at its stated predicates. No implication from a smooth nonrecognition problem or an experiment with a move cutoff is allowed. In dimension five distinguish fixed external calculations from the numerical argument on variable input. Give the proof from six onward with free dimension variable.

The article and its dependencies are project paper arguments. The two external sources used for fixed ordinary calculations, their published versions and the exact applications are [F4 S1–S2](high/five-work/VERIFICATION.md). No new axiom, computer verification of a geometry statement or unresolved condition is intended. The scope does not include a formal proof term, a uniform geometric Poincaré statement in a second-order language, or a classification of smooth structures.

The [joined TeX](../../releases/v1.29.0/pl-spheres.tex) and [PDF](../../releases/v1.29.0/pl-spheres.pdf) accompany the [application ledger](../../verification/pl-spheres.md), [findings](FINDINGS.md), [working history](RESEARCH.md) and [reproduction record](../../verification/r33/README.md) under the [repository brief](../../PROJECT.md). The original review applies to the named edition.

