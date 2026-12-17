# PL Poincaré in arithmetic, dimensions zero through four

## PL-L00. Scope

The project target is a proof in first-order Peano arithmetic of the **single number sentence**
\[
  \forall d\in\mathbb N\ \big[P_d\longleftrightarrow d\ne 4\big],
  \qquad P_d\equiv\forall K,w\big(C_d(K,w)\to\exists r\,M_d(K,r)\big).
\]
The present modules treat \(0\le d\le4\). A companion project treats the unbounded tail. The tests, defined in [statement.tex](statement.tex), are the finite simplicial formulation. For \(d\ge2\) the input has three parts, vertex-link traces to the standard sphere, rooted reductions of the fundamental edge loops, and integral chain bases and inverses for sphere homology. At \(d=1\) omit the rooted loop condition. At \(d=0\) demand exactly two vertices. The conclusion is a list of bistellar moves and bijective relabelings to the boundary of the \((d+1)\)-simplex. No bound on lengths or vertex counts of traces is imposed.

Neither a homotopy given by real-valued maps nor a smoothing is part of the code. An equivalence over PA to an alternative definition would need its own proof. A proof of a topological assertion in ordinary mathematics alone does not establish the PA conclusion. The arithmetic and uniformity requirement applies to dimension three as well.

## Status and files

- The specification is fixed in [statement.tex](statement.tex). [easy.tex](easy.tex) treats dimensions zero, one and two by explicit moves. [four.tex](four.tex) makes the reduction at dimension four to the exact arithmetic result of [Peano proofs v1.27.0](../../../../../verification/public/revisions.md#edition-v1-27-0), a linked paper proof in this project line.
- The main unresolved task at opening is an arithmetic proof of the three-dimensional case. Current claims, limitations and any additional premises will be stated explicitly. A working draft is not a completion claim.
- [VERIFICATION.md](VERIFICATION.md) identifies arguments, applications and scope by stable numbers. [FINDINGS.md](FINDINGS.md) tracks issues, with [RESEARCH.md](RESEARCH.md) guiding the cumulative handoff.
- The author standard is [Protocol_A](https://github.com/elliotglazer/protocols/blob/ed51f74964c5fcddeb6ce0c517c1c1c4937b332a/Protocol_A.md) as supplemented by the tracked verification framework of 16 December 2026 (SHA-256 `5171835b01149870c4e49cb547d0f95fb69ad8f4418fd6ff67e971b426f98b75`). This working directory is for local draft and review only. The release location and version are unset. Do not infer publication from the availability of drafts.

