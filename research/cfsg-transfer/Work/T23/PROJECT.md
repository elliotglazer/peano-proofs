# T23. Strong embedding at three with abelian Sylow image

Work from [the plan](../../PLAN-30.md), [B7 §§1,4](../../B7/B7.md)
and [Cyclic](../../HighRank/three/Cyclic.md) at
`a353e318d13a88a08780c78c7e65853d8389bec6`. This directory contains
mathematical work for the assembler. It changes no release or tag.

For every finite nonabelian simple table $G$ of order $n$, assume
$r_2(G)\ge3$, characteristic two type for full 2-locals, the indexed
proper-section condition $K_C(G)$, $e(G)=3$ and $\{3\}$ as the set of
odd primes attaining that **local** rank. Assume $H$ a maximal full
2-local, strongly 3-embedded, containing a Sylow 3-subgroup of $G$.
Assume every full 2-local $X$ with $r_3(X\cap H)\ge2$ is contained
in $H$. Consequently $r_3(G)=3$. Put
$$
K=O_{3'}(H),\quad D=H/K,\quad R=O_3(D),\quad C=C_D(R),
\quad \Sigma\in\operatorname{Syl}_2(D).
$$

The target in $I\Sigma_1$ is to exclude abelian $\Sigma$, for both
parities of $|C|$, or give an indexed output where exclusion fails.
No assumption of a complement to $K$, of $T\in\operatorname{Syl}_2(G)$
for $T\in\operatorname{Syl}_2(H)$, or of liftability of involutions
is built in. Treat simple factor separation, extraspecial sections,
fusion and class counts on the actual tables. The expected proofs
use subgroup lists and maps bounded by primitive recursive functions
of $n$, with any larger auxiliary constructions bounded separately.
Keep conditional inputs explicit, including applications of working
notes and catalogue properties.

T21 supplies the stated local containment and strong embedding only
conditionally. T22 treats nonabelian $\Sigma$ and other selected
primes. T24 and T30 need any unexcluded case with these exact
hypotheses. No result here proves the production of $H$.
