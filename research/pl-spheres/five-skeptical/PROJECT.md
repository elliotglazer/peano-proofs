# Adversarial review of the five-dimensional proof

This is a mathematical review supplement dated 17 December 2026 under Protocol A, framework edition 2 with the 16 December handoff amendment. The protocol text used has SHA-256 `5171835b01149870c4e49cb547d0f95fb69ad8f4418fd6ff67e971b426f98b75`. It concerns the [H3](../high/SHA256SUMS) and [F4](../high/five-work/SHA256SUMS) manuscripts. The [higher-dimensional assembly](../high/five-work/higher.tex) is the reviewed joining text. Use its section numbers and the line numbers of its individual input files. All finite PL data use the rational convention. A recorded trace includes each successive complex and may use relabelings.

The target of that assembly is
\[
  \mathsf{PA}\vdash \forall d\geq 5\ \forall K,w\,
       (C_d(K,w)\longrightarrow \exists r\,M_d(K,r)).
\]
Here [the finite predicates](../high/common/statement.tex) certify a pure closed triangulation by vertex links, a rooted system of edge reductions, and integral bases. The target of the trace is the simplex boundary in the indicated dimension. The main questions for this review are whether the critical dimension really follows from the six-dimensional handle proof and the proposed construction of a filling, whether the joins require more than the linked arithmetic theorems supply, and whether this is compatible with the number counterexample in dimension four.

For the latter question the only comparison is at the exact certificate and trace interface of [Peano proofs v1.27.0](../../../releases/v1.27.0/pl4.tex) and [the dimension-four argument](../low/drafts/a4/four.tex). The proof of nonstandardness by Khovanov homology is a prior linked project argument. This review does not attempt to prove it again. The other low-dimensional arguments are outside this scope.

This supplement has no separate public release, theorem claim, conjectural assumption or visibility change. It contains original review arguments, source and input checks, diagnostic programs and results. The programs serve only as finite stress tests. No computational premise or formal PA derivation is asserted. See [the cumulative guide](RESEARCH.md) for the scope of the findings and how to continue the investigation.
