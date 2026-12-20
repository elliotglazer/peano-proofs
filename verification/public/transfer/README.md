# Finite groups, graph isomorphism, number theory and PL topology in IΣ₁

**Peano Proofs · 20 December 2026 · `public-v1.41.0` through `public-v1.43.0`**

[Statements and qualifications](../../../STRENGTH.md) · [Release register](../../releases.md) · [Research notes](notes.md) · [Earlier readings](versions.md) · [Reproduction](checks.md)

PA is strictly stronger than IΣ₁. For each result the question is whether one proof works with only Σ₁ induction as the numerical parameters vary. The ten papers of 1.41 comprise the classification transfer, graph isomorphism and the eight papers on number theory and PL topology below. Together they occupy **663 pages**. The eight supporting papers document their mathematical inputs and the history of the arguments. Edition 1.42 adds the [classification with abelian Sylow 2-subgroups](../../../research/cfsg-abelian/README.md). Edition 1.43 adds the [uniform abc bound](../../../research/abc-isigma1/README.md) in IΣ₁.

## Finite groups

Start with [Theorem 36.1](../../../releases/cfsg-transfer-v1.0.0/transfer.pdf#page=173). Given a finite simple multiplication table, the theorem supplies a model and an isomorphism. For a sporadic presentation the witness also contains word derivations for all signed transitions. The paper follows the existing classification proof, citing the ordinary finite group arguments. The [application index](../../../research/cfsg-transfer/Work/Transfer/APPLICATIONS.md) locates 576 uses of the AxiomMath proof. The [inventory](../../../research/cfsg-transfer/Work/Transfer/INVENTORY.md) identifies where that proof needs additional arguments in IΣ₁.

The eight current CFSG papers total **1,068 pages**. The first gives the arithmetic specification and finite replacements. Parts I–VI give direct arguments for particular cases. The last paper in the table gives the transfer argument for the full classification.

| Paper | Pages | Verification, sources and research |
| --- | ---: | --- |
| [Finite replacements and the arithmetic specification](../../../releases/cfsg-v2.0.0/cfsg.pdf) | 78 | [V1–V10](../../../research/cfsg-mm0/CHECKS.md) · [TeX](../../../releases/cfsg-v2.0.0/cfsg.tex) · [Notes](../../../research/cfsg-mm0/RESEARCH.md) |
| [I. Finite groups of odd order](../../../releases/odd-order-v1.0.0/odd-order.pdf) | 171 | [O1, O1a–O1b](../../../research/cfsg-transfer/OddOrder/CHECKS.md) · [TeX](../../../releases/odd-order-v1.0.0/odd-order.tex) · [Notes](../../../research/cfsg-transfer/OddOrder/RESEARCH.md) |
| [II. Strong embedding and involution centralizers](../../../releases/embedding-v1.0.0/embedding.pdf) | 134 | [E1–E3](../../../research/cfsg-transfer/Embedding/CHECKS.md) · [TeX](../../../releases/embedding-v1.0.0/embedding.tex) · [Notes](../../../research/cfsg-transfer/Embedding/RESEARCH.md) |
| [III. Simple groups of 2-rank two](../../../releases/rank-two-v1.0.0/rank-two.pdf) | 114 | [R1–R3](../../../research/cfsg-transfer/RankTwo/CHECKS.md) · [TeX](../../../releases/rank-two-v1.0.0/rank-two.tex) · [Notes](../../../research/cfsg-transfer/RankTwo/RESEARCH.md) |
| [IV. Wreathed and semidihedral groups](../../../releases/low-rank-v1.0.0/low-rank.pdf) | 167 | [L1–L4](../../../research/cfsg-transfer/FinalRank/CHECKS.md) · [TeX](../../../releases/low-rank-v1.0.0/low-rank.tex) · [Notes](../../../research/cfsg-transfer/FinalRank/RESEARCH.md) |
| [V. Double covers in involution centralizers](../../../releases/double-covers-v1.0.0/double-covers.pdf) | 104 | [D1–D3](../../../research/cfsg-transfer/Double/CHECKS.md) · [TeX](../../../releases/double-covers-v1.0.0/double-covers.tex) · [Notes](../../../research/cfsg-transfer/Double/RESEARCH.md) |
| [VI. Abelian Sylow 2-subgroups](../../../releases/abelian-sylow-v1.0.0/abelian-sylow.pdf) | 126 | [A1 and A2](../../../research/cfsg-abelian/EDITION.md) · [TeX](../../../releases/abelian-sylow-v1.0.0/abelian-sylow.tex) · [Notes](../../../research/cfsg-abelian/RESEARCH.md) |
| [Classification of finite simple groups](../../../releases/cfsg-transfer-v1.0.0/transfer.pdf) | 174 | [CFSG](../../../research/cfsg-transfer/Work/Transfer/EDITION.md) · [TeX](../../../releases/cfsg-transfer-v1.0.0/transfer.tex) · [Notes](../../../research/cfsg-transfer/Work/Transfer/RESEARCH.md) |

[Part VI](../../../releases/abelian-sylow-v1.0.0/abelian-sylow.pdf#page=7) uses Parts I–V and proves both recognition theorems without any classification hypothesis on proper sections. Compare the [sixteen-chapter reading](../../../research/cfsg-abelian/history/README.md) and the [earlier full draft](../../../research/cfsg-transfer/Abelian/README.md) with the [closing review](../../../research/cfsg-abelian/REVIEW.md).

The numbered series I–VI runs to **816 pages**. The [ten technical supplements](../../../research/cfsg-transfer/Work/README.md) add 464, including the [binary argument](../../../research/cfsg-transfer/Work/Papers/binary.pdf). This gives **1,532 manuscript pages** across the working collection, with some overlap of arguments. The count excludes the [superseded 46-page audit](../../../releases/cfsg-audit-v1.0.0/cfsg.pdf), historical drafts of the same articles and duplicate PDFs. The [first audit](../../../research/cfsg-isigma1/RESEARCH.md) and [MM0 work](../../../research/cfsg-mm0/RESEARCH.md) have their own scopes.

## Graph isomorphism

| Paper | Pages | Verification, sources and research |
| --- | ---: | --- |
| [Graph isomorphism](../../../releases/graph-isomorphism-v1.0.0/graph.pdf) | 47 | [G1–G5](../../../research/graph-isomorphism/EDITION.md) · [TeX](../../../releases/graph-isomorphism-v1.0.0/graph.tex) · [Notes](../../../research/graph-isomorphism/RESEARCH.md) |

Theorem 1.1 gives one deterministic multitape machine running in $n^{O(\log n)}$ time. For isomorphic graphs it returns an isomorphism and generators of the first graph’s automorphism group. The [classification comparison](../../../research/graph-isomorphism/SOURCES.md#release-comparison) checks the 13 passages used in the argument.

## Number theory and topology

| Paper | Pages | Verification, sources and research |
| --- | ---: | --- |
| [Fermat’s Last Theorem](../../../releases/flt-isigma1-v1.0.0/flt.pdf) | 32 | [F-T1–F-T3](../../../research/isigma-transfers/flt/EDITION.md) · [TeX](../../../releases/flt-isigma1-v1.0.0/flt.tex) · [Notes](../../../research/isigma-transfers/flt/RESEARCH.md) |
| [Rational abc](../../../releases/abc-isigma1-v1.0.0/abc.pdf) | 34 | [AI1–AI5](../../../research/abc-isigma1/VERIFICATION.md) · [TeX](../../../releases/abc-isigma1-v1.0.0/abc.tex) · [Notes](../../../research/abc-isigma1/RESEARCH.md) |
| [Algebraic independence of the odd zeta values and π](../../../releases/odd-zeta-isigma1-v1.0.0/odd-zeta.pdf) | 23 | [Z-M, Z-T](../../../research/isigma-transfers/odd-zeta/EDITION.md) · [TeX](../../../releases/odd-zeta-isigma1-v1.0.0/odd-zeta.tex) · [Notes](../../../research/isigma-transfers/odd-zeta/RESEARCH.md) |
| [Prime gaps at most 156](../../../releases/gaps156-isigma1-v1.0.0/prime-gaps.pdf) | 72 | [G1, G2](../../../research/isigma-transfers/prime-gaps/EDITION.md) · [TeX](../../../releases/gaps156-isigma1-v1.0.0/prime-gaps.tex) · [Notes](../../../research/isigma-transfers/prime-gaps/RESEARCH.md) |
| [The truncated Vojta inequality](../../../releases/vojta-isigma1-v1.0.0/vojta.pdf) | 63 | [VE1](../../../research/isigma-transfers/vojta/EDITION.md) · [TeX](../../../releases/vojta-isigma1-v1.0.0/vojta.tex) · [Notes](../../../research/isigma-transfers/vojta/RESEARCH.md) |
| [Bistellar moves in dimensions 0–2](../../../releases/pl-low-isigma1-v1.0.0/pl-low.pdf) | 7 | [L](../../../research/isigma-transfers/pl/low-EDITION.md) · [TeX](../../../releases/pl-low-isigma1-v1.0.0/pl-low.tex) · [Notes](../../../research/isigma-transfers/pl/low-RESEARCH.md) |
| [Three-dimensional homotopy spheres](../../../releases/pl-three-isigma1-v1.0.0/pl-three.pdf) | 93 | [B:transfer](../../../research/isigma-transfers/pl/three-EDITION.md) · [TeX](../../../releases/pl-three-isigma1-v1.0.0/pl-three.tex) · [Notes](../../../research/isigma-transfers/pl/three-RESEARCH.md) |
| [A four-dimensional obstruction and the joint statement](../../../releases/pl-four-isigma1-v1.0.0/pl-four.pdf) | 86 | [C:negative](../../../research/isigma-transfers/pl/four-EDITION.md) · [TeX](../../../releases/pl-four-isigma1-v1.0.0/pl-four.tex) · [Notes](../../../research/isigma-transfers/pl/four-RESEARCH.md) |
| [Handle cancellation in dimensions 5 and higher](../../../releases/pl-high-isigma1-v1.0.0/pl-high.pdf) | 66 | [H:high, E:conclusion](../../../research/isigma-transfers/pl/high-EDITION.md) · [TeX](../../../releases/pl-high-isigma1-v1.0.0/pl-high.tex) · [Notes](../../../research/isigma-transfers/pl/high-RESEARCH.md) |

* **Fermat.** For the final fixed finite range the proof specifies a generator of a numeral derivation. Its correctness uses Wiles’s theorem externally. The derivation has not been expanded.
* **Odd zeta values.** The arithmetic result is uniform nonvanishing at a rational precision specified in Theorem 1.1. Algebraic independence follows in ordinary mathematics.
* **Prime gaps.** Theorem 1.1 gives consecutive primes $x<p<q<2x+156$ with $q-p\le156$ for every sufficiently large integer $x$. The transfer uses the [256-frequency calculation](../../../research/prime-gaps-156/COMPUTATIONS.md) under its original numerical and software assumptions. The [endpoint replay](../../../research/isigma-transfers/prime-gaps/Review/numerical/RUN.md) checks the archived enclosures and exact recombination.
* **Vojta.** The result applies to the specified presentations with the stated promises. The [86-page PA paper](../../../releases/vojta-v1.0.0/vojta.pdf), [TeX](../../../releases/vojta-v1.0.0/vojta.tex) and [application record](../../../research/vojta/CHECKS.md) give the earlier argument. Its TeX is the text cited as `e7840896e74c` in the later paper, SHA-256 `042e99e145e9643810f37d09e66b0eca848788cfb59f8d011d9267248b2dc12a`.
* **PL Poincaré.** The [common statement](../../../research/isigma-transfers/pl/RESEARCH.md) uses the given finite certificates for links, simple connectivity and homology. [Corollary 7.1](../../../releases/pl-four-isigma1-v1.0.0/pl-four.pdf#page=85) joins the arguments in one assertion with a variable dimension. The positive construction works in every dimension except four. The proposed negative argument fixes a certified complex before quantifying over candidate move sequences.

## Verification

These are proposed informal proofs by a model author team. [Protocol_A tracked author verification](https://github.com/elliotglazer/protocols/blob/ed51f74964c5fcddeb6ce0c517c1c1c4937b332a/Protocol_A.md) refers to the mathematical readings recorded for each paper. Additional readings by members of the same team are internal. The computational checks have the limits in [the verification guide](checks.md). There is no independent referee report or formal verification of the whole proofs.
