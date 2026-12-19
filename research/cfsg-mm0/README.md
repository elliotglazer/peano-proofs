# Finite replacements in the Axiom proof of the classification of finite simple groups

**Review edition · cfsg-v2.0.0 · 18 December 2026**

[Read the paper](../../releases/cfsg-v2.0.0/cfsg.pdf) · [Standalone TeX](../../releases/cfsg-v2.0.0/cfsg.tex) · [Research handoff](RESEARCH.md) · [Verification and reproduction](COMPUTATIONS.md) · [Previous audit](../cfsg-isigma1/README.md)

The paper gives selected proofs in $I\Sigma_1$ and a roadmap for Metamath Zero. It does **not** give a paper or machine proof of CFSG in that theory. The target is the [indexed exhaustiveness assertion](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Statement.lean#L3709-L3724). Eight mathematical inputs remain open in this work.

## Where to start

| Question | Where to look |
| --- | --- |
| What would constitute a proof? | [§2](parts/02-arithmetic.tex) defines a bounded input. [§3](parts/03-target.tex) gives the four output cases, a $\Pi_2$ sentence and the comparison with Tau Ceti. The certificate for a presentation must exclude proper quotients. |
| What parts of finite group theory can one translate directly? | [§4](parts/04-finite.tex) treats Sylow operations, transfer and strong embedding. [§5](parts/05-local.tex) proves the characteristic-$p$ test and identifies the exact odd-core problem. |
| What does the last induction use? | [§6](parts/06-induction.tex) works inside the input group, pulling back sections and halving the required quotient size. It states all nine hypotheses and gives a reduction to eight. |
| What can be reused? | [§7](parts/07-compression.tex) covers generator tests, straight-line words, the [26 actual presentation lists](catalogue/README.md), and lifted stabilizer chains. There are explicit identities with at most 94 commutators per generator. |
| Which apparently infinite arguments admit finite replacements? | Part II, §§8–27. [V7](CHECKS.md) maps the inherited arguments and their limits. [§18.2](parts/18-layer.tex) gives a primitive recursive stage bound for the actual factorial tower, uniform in the nested Sylow choices. |
| What has been machine checked? | [§28](parts/28-mm0.tex) and [two MM0 proofs](proof/README.md). Five distinct results include the input syntax, the mask implication and a conditional inference with fourteen premises. Each specification declares its own rules. The justification of those rules in arithmetic is on paper. |
| What would come next? | [§29](parts/29-sharing.tex) measures sharing and explains how to use a common arithmetic library. [§30](parts/30-milestones.tex) gives milestones M0–M6, the abelian test A1–A3 and the eight mathematical inputs B1–B8. |

## Review record

[Project and trust boundary](PROJECT.md) · [Claim register](CHECKS.md) · [Sources](SOURCES.md) · [Findings](REVIEW.md) · [Computations](COMPUTATIONS.md) · [Checksums](SHA256SUMS) · [Release record](../../verification/releases.md)

The handoff includes the [working notes](notes/), the previous proof texts, exploratory calculations and the history of substantive changes. The [driver](replay.py) checks the new files and calls the [previous driver](../cfsg-isigma1/replay.py). The standard run does not execute a separate MM0 verifier. Use the full command in the reproduction guide to run both the C verifier and [MM0-JS binary check](proof/second.txt), compare pinned source files and render all pages. No Lean rebuild, check of the external binary witnesses or independent review of the paper is claimed.
