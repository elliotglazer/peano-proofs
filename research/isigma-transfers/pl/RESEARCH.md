# A single assertion about bistellar moves in all dimensions

**19 December 2026.** This guide joins four editions. The [project](PROJECT.md) specifies the coding, the [original study](FEASIBILITY.md) explains where the argument in PA used stronger induction, and [Corollary 7.1](four.pdf#page=85) states the result with a free dimension variable. Here and below the terms *homotopy sphere* and *trace* refer to the finite tests of [PL spheres v1.29.0, §1](https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/releases/v1.29.0/pl-spheres.tex#L158-L258).

| Range | Paper and principal result | Research edition | Working proofs and checks |
| --- | --- | --- | --- |
| $0\le d\le2$ | [Recognition and construction, Theorem 1.1](low.pdf) | `pl-low-isigma1-v1.0.0` | [L and its tests](low-RESEARCH.md) · [Record](low-EDITION.md) |
| $d=3$ | [Existence of a trace, Theorem 14.2](three.pdf#page=91) | `pl-three-isigma1-v1.0.0` | [A and B](three-RESEARCH.md) · [Record](three-EDITION.md) |
| $d=4$ | [Exclusion of every trace, Theorem 5.3](four.pdf#page=30) | `pl-four-isigma1-v1.0.0` | [C and D](four-RESEARCH.md) · [Record](four-EDITION.md) |
| $d=5$ and $d\ge6$ | [Theorems 11.3 and 5.2](high.pdf) | `pl-high-isigma1-v1.0.0` | [E and H](high-RESEARCH.md) · [Record](high-EDITION.md) |

## Joining the four arguments

Write $C_d(K,w)$ for the certificate test and $M_d(K,r)$ for the test of a proposed sequence, including all intermediate complexes. Put $P_d=\forall K,w\,(C_d(K,w)\to\exists r\,M_d(K,r))$. Our informal proof in $I\Sigma_1$ gives
$$
 \forall d\ (P_d\leftrightarrow d\ne4).
$$

Here is the additional argument used for the [final section](four.tex). The trace alphabets in the four proofs all allow relabelling. Copy the positions of each simplex, each matrix entry and each successive state, preserving signs, names and the order of the states. A face, link or adjacency test is unchanged, by bounded search over the same positions. Induction along the copying record gives preservation for a trace of any supplied length. Check the boundary cases before forming the disjunction. Zero requires exactly two vertices. In dimension one the loop part is absent. In positive dimension the input includes the traces for vertex links. In particular, a dimension-five application never invokes a four-dimensional positive theorem.

For the positive assertion use the numerical matrix
$$
 (d=4)\ \lor\ \neg C_d(K,w)\ \lor\ M_d(K,r).
$$
On the first two alternatives put $r=0$. The remaining cases have witnesses by the cited theorems. It matters that H is one proof with a free variable. A separate proof for each standard $d$ would not license the last case. The [conservation and witnessing arguments](Review/conservation.md) use [the truncated Vojta paper, §2](../vojta/vojta.pdf) only for its logic. They give a single provably correct primitive recursive choice $r=f(d,K,w)$. In particular this assertion does not remove $w$ from the input. Only the low dimensional theorem supplies a recognition procedure here.

A tempting argument for four would conserve the entire sentence $\exists K,w\, (C_4(K,w)\land\forall r\,\neg M_4(K,r))$ using a theorem about universal-existential formulas. Its quantifiers are in the wrong order. Instead take the positive construction history $u$ in [Proposition 5.2](four.pdf#page=27). The numerical existence assertion for $G(K,w,u)$ admits a dummy universal variable. Evaluation of its provably correct witness at zero fixes three closed terms. For these terms the certificate assertion and the universal exclusion of a trace follow from the two implications checked in [the negative case](Review/negative.md). Thus $K_*,w_*$ precede *every* candidate $r$. Choosing new terms after seeing each candidate would not prove the theorem. The article specifies the construction by its proof and finite data. The resulting large terms have not been expanded.

## Development and reproduction

The first study considered the positive cases. Adding the four-dimensional counterexample required a separate construction and the preceding quantifier check. The [earlier wrapper](D/pre-join.tex) predates Corollary 7.1. Its component checks are retained, and [the later reading](four-EDITION.md) covers the change. The detailed guides above lead to the original working notes and substantive revisions, including rejected approaches. In particular see [history logic](Review/history-logic.md), [the order of choices](Review/order.md), [four-dimensional pairs](Review/free-pairs.md), [six-dimensional fillings](Review/fillings.md) and [variable dimension](Review/dimension.md).

The available first component files for [A](A/initial.tex), [B](B/initial.tex), [C](C/initial.tex) and [E](E/initial.tex) and the [recovered H](H/initial.tex) have their individual provenance in the guides. H was reconstructed by reversing six documented changes and checking the recorded digest. The low-dimensional guide records the gap in the early drafts. The present note is a new account of the final combination. All these files are bound by the [research manifest](../SHA256SUMS). The original PA articles, findings and checks remain at the pinned revisions identified in the four records.

Consult the [release register](../../../verification/releases.md) for complete single-file sources, production instructions and version limits. These are informal proofs with tracked author verification. An executable implementation of the high-dimensional selector, a practical estimate for it and a formal verification of the transfer would require further work. The low-dimensional tests and their controls are reproducible from the first guide.

## Handoff supplement 1

The [later recovery](Handoff-1/README.md) supplies the L.F3 proof text as a checked reconstruction. The first low-dimensional edition had recorded its hash without a separate copy. L.F2 remains unavailable. This supersedes only the account of historical availability above.
