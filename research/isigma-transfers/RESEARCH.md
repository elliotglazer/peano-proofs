# Research on the five induction questions

**First working revision, 19 December 2026.** This guide starts with the feasibility studies. All five originals are included in full, with the mathematical alternatives, failed reductions and estimates of effort. File names were standardized to `FEASIBILITY.md` in the corresponding folders. [Hashes](SHA256SUMS) bind the copies. These studies have no release tag. The [inventory](INVENTORY.md) identifies the exact editions they examine and the [findings](FINDINGS.md) record which ideas still require proof.

## First reductions

* [F. Fermat's Last Theorem](flt/FEASIBILITY.md) starts from the finite proof generator and chooses the radical inequality with four exponentiations at $N=3$. It separates the closed calculation from the uniform derivation of a cutoff. The costing of one auxiliary prime is the first variable-input test.
* [Z. Algebraic independence](odd-zeta/FEASIBILITY.md) retains the dimension as an input and tests the comparison theorem from the Schanuel argument on words. The note derives the required bounds on a packet of words and explains the additional requirement on marked loops.
* [G. Prime gaps](prime-gaps/FEASIBILITY.md) works backwards from the fixed numerical margin through the sieve to the needed family of correlations. It includes both the obstruction to a generic elimination argument and proposed replacements for the particular curves, cochains, weights and calculations of the paper.
* [V. Vojta](vojta/FEASIBILITY.md) tests the search principle on an explicit unrelated computation before isolating a weaker rule. The first field calculation and three proposals for choosing a rank drop concern a single uniform arithmetic proof. They do not show that the full sequence of drops works.
* [P. PL Poincaré](pl/FEASIBILITY.md) records which dimensions could share a uniform construction. The three-dimensional proof requires an additional quantitative argument about limits. No transfer manuscript is being claimed for this study.

## Continuing the argument

For F and Z the next documents are the proofs using the earlier internal comparisons. For G the finite-field and sieve arguments must meet at a precise distribution statement. For V the extraction, rank and geometry arguments must use exactly the same lists of axioms and input codes. For P the useful first computation would bound the high-dimensional witness lists. Keep the five original assessments as records of the first approaches, including inaccurate estimates if later work changes them.

The provenance here covers these five studies from their inception. No original study is missing, redacted or reconstructed. The [earlier portfolio](../../RESEARCH.md) has its own scope and dates. Private conversations and machine-specific information are outside this handoff.

## First mathematical drafts, 19 December 2026

These are developing arguments. Read the [original questions](FINDINGS.md) alongside them. Statements of intended results in a fragment describe the objectives even where the proof of an intermediate step is still being written. The computational record of the PA paper on prime gaps is distinct from the endpoint arithmetic in the present study.

| Problem | Original working mathematics | Manuscript and point of contact |
| --- | --- | --- |
| F | [Fermat calculations](flt/F-notes.md) | [F](flt/F.tex) fixes the cutoff problem and the cost of the changes of coordinates. |
| Z | [Loop markings and comparison](odd-zeta/Z-notes.md) | [Z](odd-zeta/Z.tex) studies the word cover, the embeddings and the specialization of the earlier comparison. |
| G | [Geometric calculations](prime-gaps/G1-notes.md) | [G1](prime-gaps/G1.tex) develops the tensor estimates and finite presentations for the correlation calculation. |
| G | [Sieve calculations](prime-gaps/G2-notes.md) | [G2](prime-gaps/G2.tex) examines the distribution estimates at small conductors, with an alternative using the cyclotomic comparison. |
| V | [Ranks and logarithmic derivatives](vojta/V1-notes.md) | [V1](vojta/V1.tex) replaces an iterated choice of generic points by a minimization on finite histories. |
| V | [Extraction and conservation](vojta/V2-notes.md) | [V2](vojta/V2.tex) develops the logical framework needed by the other two arguments. |
| V | [Arithmetic and projection](vojta/V3-notes.md) | [V3](vojta/V3.tex) compares the local bounds at a joint selection of places in the point field. |

The first archive of these fragments preserves all mathematical content. Links to sections and review records still being written were rendered as plain text where needed, and the duplicate link to the unchanged Z study points to the common copy. The later records supply the final references. Earlier work remains accessible at its original revision.

## First reading copies and changes of scope

The [four PDFs](README.md) assemble the sections introduced above, including the [geometric argument](vojta/V3-geometry.tex) after the rank calculation and the [search](vojta/V2-search.tex) after the geometry. The [initial studies and fragments](https://github.com/elliotglazer/peano-proofs/tree/public-v1.41.0/research/isigma-transfers) remain available in their original order. F applies a comparison at four sites. The four exponentiations in the height bound refer to its size. There are three positive integers in the radical assertion.

The [PL project](pl/PROJECT.md) was extended on 19 December to include the negative assertion in dimension four. The earlier five studies retain their original scope.

## Second reading, 19 December 2026

The first assembled versions of F, G, Z and V remain at [0edd90f](https://github.com/elliotglazer/peano-proofs/tree/public-v1.41.0/research/isigma-transfers). The current [F guide](flt/RESEARCH.md), [low-dimensional guide](pl/low-RESEARCH.md) and [application register](INVENTORY.md) lead to the underlying arguments. The reviews include original computations and alternatives, some stronger than the printed bounds. The revised papers incorporate the repairs in the [findings](FINDINGS.md). In the PL project we preserve the [original high-dimensional reading](pl/H/initial.tex), recovered by reversing the six edits and checking the pre-edit digest as described in the [H notes](pl/H-notes.md). The developing arguments are [compact limits](pl/A-notes.md), [extinction and surgery](pl/B-notes.md), [the fixed complex](pl/C-notes.md), [its obstruction](pl/D-notes.md) and [construction of a filling](pl/E-notes.md). References to records still being written appear as text in this snapshot. The [manifest](SHA256SUMS) fixes the actual files of this revision.

## The joint arguments

[Fermat](flt/RESEARCH.md) · [Odd zeta values](odd-zeta/RESEARCH.md) · [Prime gaps](prime-gaps/RESEARCH.md) · [Vojta](vojta/RESEARCH.md) · [Low-dimensional certificates](pl/low-RESEARCH.md)

The PL drafts include the [first complete neighbourhood argument](pl/A/initial.tex), [surgery argument](pl/B/initial.tex), [marked complex](pl/C/initial.tex) and [first filling construction](pl/E/initial.tex). The first, third and fourth are copies made before further edits. The second is the original section recovered verbatim from the assembled TeX and matched to its SHA-256 beginning `61a6bf11`. The [review directory](pl/Review) includes proposed alternatives as well as arguments incorporated in the manuscripts. The three-dimensional [choice of parameters](pl/Review/parameters-three.md) and five-dimensional [parametrizations](pl/Review/parameters.md) are distinct notes. The former was restored by its author from the working draft after a filename collision. The mathematical arguments of both are preserved.

## The dimension variable

The [PL handoff](pl/RESEARCH.md) joins the positive proofs and the negative one. See [Corollary 7.1](pl/four.pdf#page=85) for the uniform assertion, the common trace selector on certified inputs outside dimension four, and a single certified counterexample there.

## Supplements to the original handoffs

[PL supplement 1](pl/Handoff-1/README.md) recovers the early L.F3 text with the exact recorded digest. The earlier L.F2 remains missing. For [odd zeta](odd-zeta/RESEARCH.md) the early `Z.tex` at [d8b5db9](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/verification/public/transfer/earlier/R102/research/isigma-transfers/odd-zeta/Z.tex) stops before the conclusion. Appending the later conclusion from [0edd90f](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/verification/public/transfer/earlier/R103/research/isigma-transfers/odd-zeta/Z.tex) did not reproduce the intermediate digest `46342251…`. The draft remains unidentified. The retained earlier and later sources and the claims at the tags are unchanged.

## Editions of 19 December 2026

This handoff covers the versions in the following table. Follow the notes for the chronological work on each problem, including superseded arguments, recovery of early texts and any gaps. The [initial assemblies](https://github.com/elliotglazer/peano-proofs/tree/public-v1.41.0/research/isigma-transfers) are independent of later edits.

| Paper | Scope | Edition and evidence |
| --- | --- | --- |
| [Fermat’s Last Theorem](../../releases/flt-isigma1-v1.0.0/flt.pdf) | All exponents $m\ge3$ and positive bases, with an explicit radical inequality | [TeX](../../releases/flt-isigma1-v1.0.0/flt.tex) · [Record](../../releases/flt-isigma1-v1.0.0/README.md) · [Notes](flt/RESEARCH.md) |
| [Odd zeta values and $\pi$](../../releases/odd-zeta-isigma1-v1.0.0/odd-zeta.pdf) | Uniform rational nonvanishing and its algebraic independence consequence | [TeX](../../releases/odd-zeta-isigma1-v1.0.0/odd-zeta.tex) · [Record](../../releases/odd-zeta-isigma1-v1.0.0/README.md) · [Notes](odd-zeta/RESEARCH.md) |
| [Gaps between primes](../../releases/gaps156-isigma1-v1.0.0/prime-gaps.pdf) | Consecutive primes at distance at most 156 in every sufficiently large interval $(x,2x+156)$ | [TeX](../../releases/gaps156-isigma1-v1.0.0/prime-gaps.tex) · [Record](../../releases/gaps156-isigma1-v1.0.0/README.md) · [Notes](prime-gaps/RESEARCH.md) |
| [Truncated Vojta inequality](../../releases/vojta-isigma1-v1.0.0/vojta.pdf) | Uniform search on the specified presentations, with a prescribed constant in positive dimension | [TeX](../../releases/vojta-isigma1-v1.0.0/vojta.tex) · [Record](../../releases/vojta-isigma1-v1.0.0/README.md) · [Notes](vojta/RESEARCH.md) |
| [PL Poincaré in dimensions 0–2](../../releases/pl-low-isigma1-v1.0.0/pl-low.pdf) | Recognition, certificates and explicit move bounds from the input complex | [TeX](../../releases/pl-low-isigma1-v1.0.0/pl-low.tex) · [Record](../../releases/pl-low-isigma1-v1.0.0/README.md) · [Notes](pl/low-RESEARCH.md) |
| [PL Poincaré in dimension 3](../../releases/pl-three-isigma1-v1.0.0/pl-three.pdf) | Uniform existence of a trace from the link, loop and homology data | [TeX](../../releases/pl-three-isigma1-v1.0.0/pl-three.tex) · [Record](../../releases/pl-three-isigma1-v1.0.0/README.md) · [Notes](pl/three-RESEARCH.md) |
| [PL Poincaré in dimension 4](../../releases/pl-four-isigma1-v1.0.0/pl-four.pdf) | Negative case. A fixed certified complex with no trace to the simplex boundary | [TeX](../../releases/pl-four-isigma1-v1.0.0/pl-four.tex) · [Record](../../releases/pl-four-isigma1-v1.0.0/README.md) · [Notes](pl/four-RESEARCH.md) |
| [PL Poincaré in dimensions 5 and higher](../../releases/pl-high-isigma1-v1.0.0/pl-high.pdf) | One construction uniform in the dimension, including a filling in dimension five | [TeX](../../releases/pl-high-isigma1-v1.0.0/pl-high.tex) · [Record](../../releases/pl-high-isigma1-v1.0.0/README.md) · [Notes](pl/high-RESEARCH.md) |
