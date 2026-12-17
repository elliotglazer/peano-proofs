# The three-exponential abc handoff

**T3H · [abc-three-handoff-20261217](public/revisions.md#entry-abc-three-han) · 17 December 2026 UTC · research supplement.** [Overview](../research/abc-three/followup/README.md) · [Proof and parameters](../research/abc-three/followup/RESEARCH.md) · [First test](../research/abc-three/followup/TESTS.md) · [Limitations](../research/abc-three/followup/LIMITS.md) · [Validation](../research/abc-three/followup/CHECKS.md)

For $c=a+b$ with $a,b$ coprime positive integers and $N\ge2$, use the integer inequality and tower convention in [T3H-01](../research/abc-three/followup/PROJECT.md). The uniform PA result here is still $K(N)=T_4(168N+590)$. The stronger target $T_3(2100N+4000)$ is open in this project.

| Edition | Scope of this supplement |
|---|---|
| [v1.25.0](public/revisions.md#edition-v1-25-0) | The [five-exponential paper](../releases/v1.25.0/abc.tex) and [its ledger](abc.md) give the earlier choice of parameters. |
| [v1.28.0](public/revisions.md#edition-v1-28-0) | The [four-exponential paper](../releases/v1.28.0/abc4.tex), [its ledger](four-level.md), [original handoff](../research/abc-three/RESEARCH.md) and [working-source correction](r32/changes/abc4.patch) distinguish the theorem and the two conditional investigations. |
| [v1.34.0](public/revisions.md#entry-8337e92e7b579) | The handoff uses this archive as its source snapshot. The [direct source list](../research/abc-three/followup/checks/sources.sha256) contains 56 entries. The earlier 175-file manifest and all these direct inputs remain unchanged. |

**T3H-A.** The [single-center](../research/abc-three/attempt/arrays/checks/partial.tex#L598-L668) and [column-block](../research/abc-three/attempt/arrays/branch/target.tex) reductions have distinct hypotheses. Neither is discharged here. The price comparison needs a common characteristic-zero construction at the specified height before passing to the certificate primes. Individually small ranks can still have a zero intersection of kernels. See T3H-04–10 for the quantitative obligations and T3H-11–16 for restrictions on each attempted shortcut. The outside lifting criterion is recorded for comparison only.

**T3H-B.** For $\alpha^3=2$ the simple root $3$ modulo $5$ lifts to $53$ modulo $125$. The difference $\alpha-3$ has valuation two at that place. The two factors $5$ and $(\alpha-3)/5$ supply the required local shift. Conjugation of the grid gives central coefficient $-j/5$ on $\alpha$, so exactly the multiples of five survive in this lattice. Changing to steps of five makes the initial shift a unit in the new coordinates. This is a counterexample to the proposed matching shortcut only. It places no lower bound on the tower height of a possible proof.

**T3H-C.** The [validation ledger](../research/abc-three/followup/CHECKS.md) records the review, earlier drafts, printed numbers and corrections. The [handoff replay](../scripts/check_three_handoff.py) binds all 19 files in the [new manifest](../research/abc-three/followup/SHA256SUMS), repeats the diagnostics and compares the four-level output with [the original record](evidence/v1.28.0.json). See [the supplementary checks](abc-handoff/README.md). This is a Protocol_A research handoff. No claim about the status of either PA theorem at the earlier tags is changed.
