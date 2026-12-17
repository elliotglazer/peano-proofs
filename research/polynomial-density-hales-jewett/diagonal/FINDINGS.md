# Findings and changes

17 December 2026. [Versions](LEDGER.md). Findings refer to DG-V1 and DG-V2, which have identical mathematical files. The review is by the author except for the specific peer checks below. There has been no separate review of the entire manuscript in this folder.

## DG-F1. Incorrect auxiliary prediction about conjugation

The first [small example checker](drafts/check-01/finite.py), SHA-256 `c7c90b3fd7e98b172222381819445ee3f3ca9a2cffefc0ea304d39e916903f35`, predicted the conjugation sign would be determined by the position of the original letter in the finished string. The first run failed with [this diagnostic](drafts/check-01/failure.log), replayed with the local directory stripped. For $m=3$ the two descendants $(0,2,1,2)$ and $(0,2,2,1)$ have the same original-letter position but opposite signs. Under each duplication **every** second copy is conjugated. The exponent modulo two is the number of reversed insertions $(a_t,u)$ in the whole substitution tree, including insertions off the path to 0. Reading this tree backwards gives the new diagnostic DG-C1. The failure is confined to the auxiliary test. The original paper at `dg:repeat` lines 423–462 explicitly conjugates every second copy. The two applications to transport use the same conjugation for all functions and operators at a given assignment, independently of the earlier vertex. Neither uses the rejected sign prediction. The later matched-cube arm at the root uses the stronger rectangular fact only in branch $i$, where the unique occurrence of $i$ is first. Other branches use proper cuts.

## DG-F2. Independence, conditioning and scope

The example DG-C3 rules out using conditional proper independence to diagonalize an arbitrary isolated law. The paper keeps ordered stationarity, matching defaults and the two-sided free reservoir in the general diagonalization. The trial stage of the application needs enumeration of **perfect** tuples for laws with no such stationarity. The actual-partner projection at `dg:perfect` solves that problem. In the probe application earlier axes can be fixed in the observations but kept free in the environments. This scope is stated in `dg:disjoint` and `dg:probejoined` and was checked before DG-V1. See [applications](checks/applications.md). No issue remains in these applications.

## DG-F3. Choice and multiplicity

A nonuniform maximal-family selection, or a generic perturbation of a compact sum with a tacit measurable choice, would require further justification in PA. The finite corners in DG-N1 use simultaneous numerical tests, allowing multiple eigenvalues and minimizing only on finite matrix boxes. Different cyclic spaces obtained in this way need not be orthogonal. Orthogonality of the listed cyclic **vectors** and the rank test on a simultaneous eigenprojection give the two facts actually used. See [proof checks](checks/proof.md). No omitted multiplicity convention is needed.

## DG-F4. Reader and scope reviews

The first partial reader used an unnumbered heading as a stub for the input on the environment. The revised reader numbers this as an explicit input and uses ragged page bottoms. Both component proofs are byte-identical. The revised 18-page reader compiled with no unresolved references or box diagnostics. A separate review on the transport side checked the movement, leaf, transverse, duplication, phase and enumeration interfaces at DG-V1. A separate review on the trial side checked the coinitial reserve, successive insertions of distinct types, phase and perfect tuple arguments, including the absence of commutativity in the perfect-tuple test. Neither raised a substantive objection at this scope. These reports supplement the author checks DG-A and give no verdict on later unrelated arguments.

