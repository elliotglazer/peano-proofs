# Part VI · Findings and changes

This records author findings, responses to reviews and the effect on statements used here. Earlier reviews retain their original scope, including the hashes then reviewed. Chapter versions and further checks appear in the linked readings. The research inventory binds the working files. All resolution in this record is by the authors of the project.

## VI-R1 · The fixed group in the odd core

**Withdrawn argument.** Section 3 of [the original balance argument](../../HighRank/outer/EightBalanced.md), SHA-256 `2c8357f9624ef214397c4778e4da4f090c2dbc86a1fc2e45e5831f8874d45dc7`, uses a quotient by $U_t=C_O(t)$. That equality does not show normality in $O$. Inversion in the asserted quotient and its application to the subgroup there were unjustified.

**Repair.** Use the [corrected version](../../HighRank/outer/EightBalancedCorrected.md) and [response](../../HighRank/outer/EightBalancedReview.md). In the image of $C_O(j)$ in $H_j/U_j$ every fixed class for $t$ lifts through an odd fiber. Its representative is in $C_{U_t}(j)$, so the image is trivial under balance. The displacement map is bijective on this image group. The proof of 3.2 in [Chapter 3](../../Abelian/03-balance.tex) uses that image throughout. It includes the small torus at five. The [first reading](01-03.md) and [normalizer check](04-06.md) verify the implication and its use by contraposition. [Chapters 7–10](07-10.md) use only the resulting statement at an eight. The original note remains historical.

## VI-R2 · A valuation at a prime outside the divisor

**Withdrawn inference.** In the earlier [columns (14)](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/verification/public/transfer/earlier/R091/research/cfsg-transfer/HighRank/projective/02-columns.md) and [short-torus consequence of (3)](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/verification/public/transfer/earlier/R091/research/cfsg-transfer/HighRank/projective/03-short.md), the claim $v_\ell(r)=2(v_\ell(n)-v_\ell(Z))$ for all $\ell\mid n$ overlooked $X(2Z+\Delta)$ when $\ell\nmid Z$. For example take $A=-11,n=5,\Delta=-3,Z=-3,X=-35$. Formula (13) gives $r=28875=3\cdot 5^3\cdot7\cdot11$, so $v_5(r)=3$. This is a counterexample to the numerical inference from (13) alone. It supplies no group satisfying the seven-row alternative. The [earlier review](../../HighRank/projective/21-review.md) records the previous assessment at SHA-256 prefixes `64459642318e6f6e` and `db856a54a61f9f75`.

**Repair.** In [columns](../../HighRank/projective/02-columns.md) retain that equality only at primes dividing both $n$ and $Z$. Otherwise for $\ell\mid n$ add $v_\ell(X)+v_\ell(2Z+\Delta)$. In [the matching argument](../../HighRank/projective/03-short.md) withdraw the second equality and the exclusion at three in the paragraph after (3). Its lower bound in (3) is proved by the common subgroup and the axis rotation, independently of any valuation of $Z$.

**Consumers.** The [reading of Chapters 11–13](11-13.md) rechecks (11.17) only at primes of $Z$, giving $Z\mid qnd$. The [indicator argument](../../HighRank/projective/04-seven.md) needs exactly this divisibility and the order equation. It rules out the seven principal positions uniformly without any conclusion from the withdrawn paragraph. The order calculation at five uses only the independent index bound 12.5. In the remaining projective arguments the matching is used via the opposite transvections, the triangle and its common centralizer, and the no-edge conclusion. None needs the withdrawn inference. The earlier five published manuscripts do not call it.

## VI-R3 · Extra comparisons made explicit

In [Chapter 8](../../Abelian/08-components.tex) the identification over a pair needs agreement on triples. The [earlier passage](earlier/08-components.tex) gave less justification. Comparing odd cores by inclusion would be unjustified. The current version takes the terminal derived subgroup over the common simple factor of the triple, which maps to the actual factors on each side because every extra direct coordinate is soluble. Thus these representatives also realize each pair comparison. See [the check of 8–10](07-10.md) for use in the maps on odd kernels.

The [first versions of 4–6](04-06.md) are also retained. The present 4.4 separates the characteristic subgroup argument from its application in 6. The Sylow subgroup above a given subgroup can move. Only the stated characteristic subgroup must be preserved.
