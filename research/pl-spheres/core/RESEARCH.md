# Smooth calculations in the arithmetic PL argument

These are the original chapters and working versions of the analytic and smooth-to-PL part of the arithmetic sphere argument, first presented with the uniform manuscript. Read [the scope](PROJECT.md), [the checks](VERIFICATION.md), [objections and corrections](FINDINGS.md) and [the cut and gluing note](notes/transfer.md) together. The numbered versions are author drafts. The [integration guide](../join/RESEARCH.md) identifies where they enter the article and records differences between the drafts and the combined text.

## Version history

The files in each row, including the working PDF, are the archived versions. SHA-256 identifies each linked list. Run the checks from the named directory. In particular the earlier versions are preserved, including statements later qualified. Their `core.tex` files are local drivers.

| Version | Digest of list | Mathematical content |
| --- | --- | --- |
| [01](drafts/01/SHA256SUMS) | `be9e9789f29aa81f7a9bb810789c477e83a6ebe7c730659866281a89f101a361` | First version through pointed limits. Local operations with effective names, weak comparison, short loops and a common gauge. It did not yet explain how to collect independent definable inputs for compactness across examples. |
| [02](drafts/02/SHA256SUMS) | `d7b6b4ff2a9eddfcf828c7eb8cd0a5df79a9797ad563b0b1a8a9dcf8106b96a7` | Added the independent selection argument at the start, fan smoothing, comparison of smooth triangulations, cutting, capping and a PL sphere argument. |
| [03](drafts/03/SHA256SUMS) | `4619e2f0b9295d5809716f276e3e4b688400b479e70436ab09c6172d22b81797` | Clarified local agreement of distances and the dimensions of the binary incidence spaces. The pointed result concerns base distances on a partial ball. |
| [04](drafts/04/SHA256SUMS) | `a28bf8850a5f7bb0fa932fc3f906ec9a2ca1fe1b6ef0beddfc5d0a4367083bf8` | Replaced square by diamond for the saddle prism. This is the source used by the [A4 assembly](../low/drafts/a4/CORE.sha256) and the input to the [joint revisions](../join/revisions.py). |

The top-level TeX files are the same as 04. In particular [coding](coding.tex), [evolution](evolution.tex), [distance](comparison.tex), [derivative estimates](estimates.tex), [pointed convergence](limits.tex), [smoothing](smoothing.tex) and [transfer](transfer.tex) are the full working texts. See the [second reading](../core-second/RESEARCH.md), [logic review](../logic-audit/README.md), [flow review](../low-ricci/RESEARCH.md), [topology review](../low-topology/RESEARCH.md) and [lower-dimensional applications](../low/checks/core.md). Their version labels belong to their own records.

## How the approach developed

Two operations on smooth families require different kinds of information. The next short regular evolution after a cut must use a name that can be computed from the current numerical record. Accordingly the regularization is placed on *both* sides of the second order expression. This gives an energy estimate uniform in the radius and then a residual bound with a rate. Constructing a solution by compact subsequences alone would leave the induction on the number of cuts unjustified. A limit used for a single contradiction, by contrast, may require a new definable table. The first substantive revision addressed the selection of a single sequence of examples for that use.

Distance estimates have to work on products of a time interval with an inner ball, with no assumption that a remote point remains available at earlier times. The loop argument works in a pullback disk. An infinite-order assumption on short deck transformations would impose spurious topology. The finite orbit is ruled out by its own center, while a sufficiently long list of distinct lifts violates a volume bound. For the pointed statements, keeping the distances in addition to the metric jets fixes the domain and the amount covered by the embeddings. The whole-product clause and the equal-dimension qualification in the integrated version are essential to its scope.

The PL interface avoids smoothing by arbitrary global choice. Use a fan at each vertex, interpolate along edges and fill the remaining face transitions. The cut runs along the zero wall of a rational approximation to its signed coordinate, carried exactly onto the smooth seam by an ambient change. A ball argument for the embedded sphere on a standard side requires a separate justification. Multiple saddles can be resolved relative to the column boundary by counting the two colors and checking all attaching disks. The last change to the frozen series made the endpoint tracks stay off the corners. The [additional working note](notes/transfer.md) explains why intersections of two smooth triangulations or an appeal to unknotting of arbitrary disks would leave a gap.

## Reproduction and further checks

A PDF can be regenerated from each version with `tectonic core.tex` in that directory and an appropriate TeX bundle. The [rational controls](checks/margins.py) have [expected output](checks/margins.txt). PL-C09 in the checks describes their scope. For application work start from the [joined source map](../join/drafts/02/pl-spheres.tsv) and the final version identified in the integration guide. No Euclidean sample, numerical solver, computer algebra package or external preprint supplies a mathematical premise of these seven chapters. A future formalization should make the presentation indices for the stop and restart records and the arithmetical quantifiers of the pointed tests explicit first.
