# Research guide to the graph isomorphism argument

**First working revision, 19 December 2026.** The [target](PROJECT.md) concerns the unrestricted problem and one bit machine. The [inventory](INVENTORY.md) pins the original algorithm, the proof of the primitive order theorem and the internal classification. The [findings](FINDINGS.md) retain unsuccessful approaches, including those corrected before assembly. No graph isomorphism release precedes these notes.

## Development

1. [Simple groups and permutation quotients](Notes/G1.md) compares the two catalogues and derives the group estimates consumed by the [first section](Sections/G1.tex). The original comparison of model definitions is at the end of the note. It is also available as [a script](Checks/models.py).
2. [Primitive groups](Notes/G2.md) works out the two order tests, family estimates and the use of the alternating kernel in [the primitive quotient argument](Sections/G2.tex). Confusing the tests would allow an exit without the coordinates needed for the next computation.
3. [Transporters and intervals](Notes/G3.md) describes the recursion, its coset orientation, row lifts and three finite examples. The [paper section](Sections/G3.tex) retains the actual restriction data needed to address the counterexamples to rounding.
4. [Integer estimates](Notes/G4.md) gives the counterexamples, repairs and numerical checks for [the recursion bound](Sections/G4.tex). The [separate calculation](Notes/ResourceCheck.md) examines the cost of visible quotients and the size of a phase. Its alternative constants do not replace those of the paper.
5. [Permutation algorithms and simulation](Notes/G5.md) explains the special intersection problem, coordinate reconstruction and the check on finite tables of executions. The [machine section](Sections/G5.tex) includes the output convention.

All six mathematical notes and the five corresponding TeX sections are original files. [Computations](CHECKS.md) gives the commands and scope of the examples. The survey was written for this project and the three finite tests accompany the original notes. The [file manifest](SHA256SUMS) identifies the archived contents. No missing original note, reconstruction or redaction is known for these five contributions. Earlier work on [classification](../cfsg-transfer/Work/Transfer/RESEARCH.md) has its own handoff.

## Further work

The remaining work on the first revision is the soluble-image transporter, the control of integral linear algebra, the arithmetic assembly and the review of their consumers. In continuing this work, preserve the hypotheses on the kernel, the exact integral thresholds and the choice of output coset. The [checks](CHECKS.md) describe what can be replayed before a complete edition is available.

## The first assembled proof, 19 December 2026

[Manuscript](graph.pdf) · [TeX](graph.tex) · [Original notes on integral bases and affine transporters](Notes/Primitives.md) · [Computations](COMPUTATIONS.md)

The initial sections at `d9c04ab4e22ee38140fdea03252b543096704bb0` left two algorithms to be supplied. The [new proofs](Sections/Primitives.tex) solve the normal form and affine problems, including a permutation kernel which need not be soluble. The [affine review](Notes/AffineAudit.md) contains a [stronger optional estimate](Notes/AffineAudit.tex). We keep the original polynomial bound in the paper. The integer comparison in the final proof now fixes the time constant before the input.

The application reviews examine [classification](Notes/Review1.md), [primitive groups](Notes/Review2.md), [transporter equality](Notes/Review3.md), [integer descent](Notes/Review4.md) and [actual machine execution](Notes/Review5.md). The [phase calculation](Notes/PhaseAudit.md) explains why the column rule must be checked on actual children. The [first G3 assembly](Notes/First/G3.tex) predates the correction to the common palette in the [current section](Sections/G3.tex). Both versions retain the same class relation. The earlier description of class numbers could exceed the refinement input range. The proof now makes the missing-class convention explicit. These files are original working arguments and reviews, with LF line endings. The [manifest](SHA256SUMS) identifies the present versions. The earlier review targets remain separately identified in each record. The next check concerns the entire proof after the correction, including the uniform group-theoretic input.

The [source applications](SOURCES.md) and [additional integer proof](Notes/IntegerAudit.md) document the subsequent check of the corrected assembly. The [findings](FINDINGS.md) distinguish the historical monotonicity comment from the proof actually used.

## Edition `graph-isomorphism-v1.0.0`

The [mathematical reading](EDITION.md) covers the five arguments, the integral and affine subroutines, the common palette and both output branches. The [initial paper](https://github.com/elliotglazer/peano-proofs/tree/public-v1.41.0/research/graph-isomorphism) and [first readings](https://github.com/elliotglazer/peano-proofs/tree/public-v1.41.0/research/graph-isomorphism) precede the last change to the internal classification proof. [Selection and bounds](Notes/Classification.md), [the unitary estimate and the two sporadic uses](Notes/Applications.md) and [the source comparison](SOURCES.md#release-comparison) contain the subsequent mathematical checks. These are original internal arguments. The latter comparison is the edition editor’s account of the change of source.

The question was whether the unrestricted algorithm fits in first-order arithmetic with $\Sigma_1$ induction. The proof uses the graph and primitive group sources as mathematical arguments, the bounded application of the published primitive group theorem and [the classification on tables](../cfsg-transfer/Work/Transfer/RESEARCH.md). The problems listed under “Further work” in the initial study were addressed in the paper. The next questions would be to extract an executable implementation and to consider a degree-sensitive time bound. Either would require revisiting the actual data structures of [the machine proof](Sections/G5.tex). They are outside Theorem 1.1. The [computations](COMPUTATIONS.md) and [commands](CHECKS.md) allow the local tests to be repeated without implementing the whole graph algorithm.
