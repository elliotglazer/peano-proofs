# The PL sphere assertion in dimensions at least five

Working revision F4, 17 December 2026. The [complete manuscript](higher.tex) and [48-page rendering](build/higher.pdf) combine the [H3 handle argument](../PROJECT.md) with the dimension-five construction. A shorter [supplement](five-work.tex) and [33-page rendering](build/five-work.pdf) are provided for review of the latter alone. The supplement cites the H3 manuscript by a prefixed number. In the combined paper these are ordinary internal cross-references.

## Target

The objects and coding are exactly those of [the common finite assertion](../common/statement.tex). The theorem is one proof in first-order Peano arithmetic of
\[
 \forall d\ge5\ \forall K,w\,\bigl(C_d(K,w)\Rightarrow\exists r\,M_d(K,r)\bigr).
\]
The finite complex is pure and closed with certified vertex links. The edge-group witnesses reduce all based tree loops, and the integral chain witnesses give sphere homology. The output is a finite sequence of bistellar moves and relabelings to the simplex boundary. Neither a dimension-dependent list of separate proofs nor an a priori trace bound in terms of the number of vertices is the target. The result includes all values of the numerical dimension parameter in PA.

| ID | Claim and scope | Source |
| --- | --- | --- |
| V1 | Arithmetic isotopy of an orientation-preserving smooth three-sphere map, in the compact table convention | [§6](cerf.tex), Proposition 6.4 |
| V2 | The certified five-complex admits the two-chart smooth model and a compatible PL collar to arbitrarily small Lipschitz error on the transition band | [§7](collar.tex), Lemmas 7.1 and 7.2 |
| V3 | Fixed standard generators for fixed simply connected finite targets in fixed degrees, and both required zero tests on variable maps | [§8](fixed.tex), Lemma 8.1 and Corollary 8.2 |
| V4 | Stably framed six-dimensional level with the prescribed boundary, and a finite PL model allowing later choices of middle representatives | [§9](level.tex), Lemma 9.1 and Corollary 9.2 |
| V5 | Simply connected integral homology ball filling and the conclusion in dimension five | [§10](surgery.tex), Theorem 10.1 |
| V6 | Uniform affirmative statement for every d at least five | [Theorem 1.1](higher.tex), using [H3](../VERIFICATION.md) and V5 |

The larger all-dimensions project separately treats dimensions below five. No assumption about the outcome in dimension four is used in this argument. The earlier Peano PL4 project supplies linked finite calculus proofs.

## Scope of the check

The [author ledger](VERIFICATION.md) records the external theorem applications, linked project arguments and proof checks. The [findings](FINDINGS.md) register substantive changes and the separate readings. The [research guide](RESEARCH.md) locates historical work and explains the route. [Reproduction notes](CHECKS.md) distinguish diagnostics from proof premises. The [manifest](SHA256SUMS) binds the present package. The [H3 manifest](../SHA256SUMS) binds its parent files.

This is a paper proof with Protocol A tracked author verification. It gives finite generators and searches where the metatheory proves a fixed finite witness exists. It does not expand all such searches into individual numerals or supply a formal PA proof file. No additional conjectural premise is asserted. The accompanying programs are supplementary checks. This is a local research handoff for the private Peano repository. It carries no independent release tag, external publication or change of visibility.
