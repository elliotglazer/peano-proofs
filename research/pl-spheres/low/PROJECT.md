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

- The specification is fixed in [statement.tex](statement.tex). [easy.tex](easy.tex) treats dimensions zero, one and two by explicit moves. [four.tex](four.tex) makes the reduction at dimension four to the exact arithmetic result of [Peano proofs v1.27.0](../../../verification/public/revisions.md#edition-v1-27-0), a linked paper proof in this project line.
- The opening brief is preserved at [L0](drafts/l0/PROJECT.md). It left dimension three open. The [A4 manuscript](drafts/a4/three.pdf), from [three.tex](three.tex), now gives the argument through dimension four. It uses the [common analytic and geometric chapters](../core/drafts/04/SHA256SUMS) and the [move lemma](../high/history/01/moves.tex). The dimension-three proof uses one rounded cap template and a finite history of compact evolutions. Its proof of existence of the required number witness gives no stated bound on the trace in terms of the input size.
- The result of these modules is \(\mathsf{PA}\vdash\forall d\le4\,(P_d\leftrightarrow d\ne4)\). The remaining uniformly quantified implication for \(d\ge5\) belongs to the higher-dimensional argument. The previous four-dimensional paper is used as a linked project proof with its recorded limitations. No other unproved or deliberately conditional hypothesis is added. All other external literature here supplies methods or comparisons. [SOURCES.md](SOURCES.md) describes the editions and access limitations. The [three optional diagnostics](checks/TESTS.md) are not premises of any result.
- [VERIFICATION.md](VERIFICATION.md) identifies arguments, applications and scope by stable numbers. [FINDINGS.md](FINDINGS.md) tracks issues, with [RESEARCH.md](RESEARCH.md) guiding the cumulative handoff.
- The author standard is [Protocol_A](https://github.com/elliotglazer/protocols/blob/ed51f74964c5fcddeb6ce0c517c1c1c4937b332a/Protocol_A.md) with the 16 December 2026 handoff amendment (SHA-256 `5171835b01149870c4e49cb547d0f95fb69ad8f4418fd6ff67e971b426f98b75`). The intended research destination is `research/pl-poincare/low/` in Peano proofs, with the two companion contributions in sibling directories. This is a local author package for integration. The combined release controls the final paper version, tag, visibility and checks. No separate release, upload or formal machine verification is implied.

