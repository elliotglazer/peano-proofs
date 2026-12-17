# Rational abc in PA with three exponentiations

**Open in this project, 17 December 2026.** The [released result](../../../releases/v1.28.0/abc4.tex#L204-L220) gives four exponentiations. Two arithmetic constructions in the archive reduce the proposed three-level bound to two different **unproved** impossibility statements. The missing step in that line of attack is to move the labels simultaneously at controlled height and rank. The supplementary tests close several shortcuts under explicit hypotheses. None rules out a new proof.

For every pair of coprime positive integers $a,b$, put $c=a+b$ and let $R_c$ be the product of the distinct primes dividing $abc$. Write $T_0(x)=x$ and $T_{j+1}(x)=2^{T_j(x)}$. The desired statement is one PA proof, uniform in $a,b$ and $N\ge2$, of

$$
 c^{N-1}\le \max\{K(N)^{N-1}, R_c^N\}.
$$

| Status | $K(N)$ | Starting text |
|---|---|---|
| Earlier PA theorem R29 | $T_5(10^7N)$ | [v1.25.0](../../../releases/v1.25.0/abc.tex) |
| Current PA theorem R32 | $T_4(168N+590)$ | [v1.28.0 paper](../../../releases/v1.28.0/abc4.pdf) and [verification](../../../verification/four-level.md) |
| Conditional, one center | $T_3(2100N+4000)$ | [Assumption](../attempt/arrays/checks/partial.tex#L598-L668) and [conclusion](../attempt/arrays/checks/partial.tex#L1707-L1732) |
| Conditional, simultaneous column blocks | $T_3(2100N+4000)$ | [Branch assumption](../attempt/arrays/branch/target.tex) and [conclusion](../attempt/arrays/checks/branch.tex#L1736-L1764) |

The outside result reported in the [Alpöge–Anonymous–Claude comparison](../../abc/notes/alpoge-criterion.md) has the smaller scale $T_3(12(N-2)+90)$ at loss $1/(N-1)$. Its implementation uses a different simultaneous prime criterion, which has not been proved in PA here. The table records what this PA project supplies.

## Where to resume

1. Read [the argument and parameters](RESEARCH.md). The payoff from capping channel weights is already in R32. The outstanding expense is the number of channels needed to describe large integers by small labels.
2. Try [the two-step transport test](TESTS.md) before optimizing constants. It exhibits a displacement with a correct local factorization whose first required offset lies outside the proposed common grid. The same file specifies what a successful construction would have to deliver at full size.
3. Check [the limits and alternatives](LIMITS.md) before reusing a suggestion. In particular, one may extract an entire triangular diagonal **after** subtracting terms with unequal positions. That fact does not control the height of the coefficients inserted **before** the test.
4. Use [scope and provenance](PROJECT.md) and [the verification ledger](CHECKS.md) to distinguish the released proof, its working text, later conditional arguments, and the illustrative calculations here. The earlier [guide](../RESEARCH.md), [arithmetic notes](../attempt/arrays-next/HANDOFF.md) and [price notes](../attempt/price/checks/three-route.md) remain the primary records.

This is a reader's handoff for the existing research collection. It changes no claim or release.
