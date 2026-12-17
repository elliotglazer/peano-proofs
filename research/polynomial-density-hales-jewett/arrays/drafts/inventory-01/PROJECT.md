# Binary square recurrence, finite phase route

17 December 2026, active research supplement under Protocol A. The [handoff](../README.md) is at Peano revision 897c9959a3fdffb66454ccc2cbd3407b4e7d266d, SHA-256 1f71230835c7db9be394f950942be04d974b85b10a9fefe43767a1b58bdb5fbc. The research handoff amendment is dated 16 December 2026, SHA-256 5171835b01149870c4e49cb547d0f95fb69ad8f4418fd6ff67e971b426f98b75. No release or verification verdict for the main conjecture is asserted. This directory is intended to be a linked supplement in research/polynomial-density-hales-jewett/arrays/.

## Goal HJ-A00

For each positive rational $\delta$ find $N$ such that every family in $\{0,1\}^{[N]^2}$ of density at least $\delta$ contains two arrays agreeing at all cells outside $B^2$, with respective all-zero and all-one fillings on $B^2$, for some nonempty $B\subseteq[N]$. A uniform proof in PA is sought. The binary goal has two endpoints. The full quadratic formulation with an independent degree-one letter has additional endpoints. We do not claim the latter. Reducing the former to symmetric binary matrices with an independent loop at every vertex is possible by random restriction, preserving the common exterior.

One approach to HJ-A00 is a finite inverse with dimension-independent degree and correlation for ordinary rational torus polynomials. Our alternative is to combine a common-exterior second-moment decomposition with a balanced selection of patches on which a related witness has smaller spectral order. Support in the span of a rank-bounded dictionary does not alone imply a lower bound on any individual phase coefficient. The unresolved portions are listed in the [research guide](RESEARCH.md). 

## Sources and trust boundary

* HJ-H. Ryan Alweiss, submitting contributor, [Polynomial density Hales–Jewett](https://hexagonmath.org/pdf/2612.02600v1), proposed preprint v1, 13 December 2026, SHA-256 218e4f3b1e3e2061108791120321b50e82fab0000ef7cfe90ff3c32fd45db8f6. PDF pages are numbered from 1, so printed page 2 is PDF page 25. The working inputs are the statements and proofs cited in the notes. In particular HJ-H 1.6 and Chapter 25 suggest the structuring step, Chapter 17 the full shared-exterior measurement and Chapter 50 the finite Weyl argument.
* HJ-O. Ryan Alweiss, submitting contributor, [Ordered clique differences in dense families of graphs](https://hexagonmath.org/pdf/2612.02213v1), proposed preprint v1, 12 December 2026, SHA-256 165af09f94497bec6973e55b19886e70dec97743d304b54d88d8a9c96c6baa6e. Compare especially §§4–6, Appendices C and G. This paper's graph variables omit the loops. Its clique theorem by itself leaves the extra requirements of HJ-A00 open.
* Both are preprints. We use them as leads, with separate statements, derivations and dependencies for the results claimed here. We have not checked either entire argument. Neither proposed theorem is taken as an established input. Finite group calculations, norms and averaging must be uniform in the ambient window. No set or choice principle is presumed to supply variable-length recursion inside PA.
* The original PDFs and local text extractions are excluded from redistribution. The optional search aid [extract.py](extract.py) converts a user-obtained HJ-H source/hexagon.pdf with Poppler pdftotext -layout. Its output is for navigation only. Citation hashes refer to PDFs. The handwritten derivations do not depend on extraction or floating-point software.

## Deliverables and records

See [RESEARCH.md](RESEARCH.md), [LEDGER.md](LEDGER.md) and [FINDINGS.md](FINDINGS.md) for the linked records. The notes are original mathematical work from this investigation unless a source is identified. Active drafts remain distinct from checked claims.
