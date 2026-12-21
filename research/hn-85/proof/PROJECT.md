# Five-colourings of planar point sets with few unit distances

## Statement and scope

The [complete manuscript](manuscript.tex) concerns every finite set $P$ of distinct real points of the Euclidean plane. Its graph has all pairs at distance exactly one as edges. If the chromatic number is at least six, $P$ has at least **85 vertices** and determines at least **458 unit pairs**. Every unit-distance subgraph on at most 84 vertices is therefore five-colourable. The edge bound counts every unit pair in the closure on the given points. A subgraph that omits unit pairs inherits the vertex conclusion.

No algebraicity, measurability or regularity assumption on $P$ is used. No six-chromatic example is constructed or presumed, and the proof does not establish whether one exists on 85 points. This is an ordinary mathematical argument with finite exact calculations. No claim of a formal proof or of priority is made.

## Proof and evidence

The article gives the entire argument, including the two recolouring lemmas, both equilateral exclusions, the integral over midpoint positions, the angular inequality for each parity, the interval estimates and the sampled circle construction. The sole substantive external theorem is the published crossing inequality at S01 in the [inventory](INVENTORY.md), for which either published version suffices. No lower bound from a preceding manuscript is a premise.

The [checks](CHECKS.md) give the executable specifications and outputs. The inputs are the files next to this page. They use only the Python standard library. The [findings](NOTES.md) record the correction and its consequences. The [research guide](RESEARCH.md) links the original mathematical records, superseded drafts and exploratory computations. The [manifest](SHA256SUMS) binds these to this source package.

## Version and review

H85, 21 December 2026, standalone replacement for the H84 mathematical argument in Peano Proofs, public version 1.44.0. H85 is the revision identifier of the research, not a repository tag. This package is intended for a new public Peano Proofs release with the TeX article and its matching typeset PDF. The collection release record supplies the version, release date, tag and final typesetting checks.

Review scope is **Protocol_A tracked author verification** for the mathematics and the exact computations. This records the author's checks. It carries no claim of independent peer review. The working standards are Protocol A edition 2 of 13 November 2026, SHA-256 `9c68dc7758b5198ba5c7188414329f63f7f7a1c41e1cee9c9a6bda36f482dc7f`, and the research handoff amendment of 16 December 2026, SHA-256 `dc7a202c83769358e839de6b1eb0e5d58aa19e190443b5f614937cec74e2bd70`. Earlier tags and earlier verification records retain their original scope.
