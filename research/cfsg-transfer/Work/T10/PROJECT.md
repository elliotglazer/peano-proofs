# T10 · Central covers in the field-involution test

This is mathematical work for [T10](../../PLAN-30.md) at starting revision `a353e318d13a88a08780c78c7e65853d8389bec6`. The consumers are T09, T11, T12, T29 and T30. The deliverables here are a proof, source and checking records, and any fixed tests needed for that proof. The release owner handles assembly.

## Domain and target

In the B5 hypotheses take an involution $t$ as in [32](../../HighRank/projective/32-field.md) with $q=r^2$, $r$ an odd prime power and $m=(q-1)_2/2\ge8$. Work at a **single** supporting component $K$ in $X_c=C_G(c)/O(C_G(c))$ in [39 §§1–3](../../HighRank/projective/39-support.md). Put $Z=Z(K)$, $J=K/Z$ and let $x$ denote the action of $t$ on $J$. Track the four $U$, central displacements of lifts of $C_J(x)$, squares and commutators of involution lifts, and possible effects of $Z$ on the prescribed fusion. Include the corresponding section argument of [34](../../HighRank/projective/34-descent.md) where applicable.

For each literal tag-3 index $19,20,24,25$ supplied on $J$ by the proper-section hypothesis, seek an exclusion or a precise sufficient bound using T11. The order argument may assume maximality of the simple component quotient order $|\operatorname{PSL}_2(r^2)|$ in all $X_a$. Separate conclusions requiring that maximum from the local statements. No splitting of odd kernels, class labels from an abstract name, general multiplier theorem or classification hypothesis beyond the proper-section hypothesis is assumed.

The proof must be arithmetically uniform over finite tables in $I\Sigma_1$. Supplied input certificates and fixed presentation results have separate uses, as in [Fixed](../../HighRank/transfer/Fixed.md), [45](../../HighRank/projective/45-orders.md) and [48](../../HighRank/projective/48-diagrams.md). Any remaining outside premise is to be identified at the actual location used.

## Extensions of scope in this checkpoint

The rank argument now applies to every involution centralizer under 32 (1) with $m\ge8$. It includes the proper-section input required for single support. T13 additionally uses the fixed-rank conclusion at 19 and 20. T29 uses the exact output direction at 20 and the marked residuals for 18. The [proof ledger](README.md), [paper](paper.tex), [replays](Checks.md) and [research handoff](RESEARCH.md) cover this development. The optional existence comparison at 24 requires either a noncyclic assignment at 25 or the indicated fixed statement from Ivanov. No result about a named sporadic group is used as a premise in the exclusion. This is a working private checkpoint for the assembly lead, with no independent publication or tag.
