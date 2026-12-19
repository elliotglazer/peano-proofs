# The classification of finite simple groups with $\Sigma_1$ induction

## Objective 2

The [paper](../Papers/transfer.pdf) asks for one proof of exhaustiveness in first-order $I\Sigma_1$. We follow the [AxiomMath classification proof](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Statement.lean#L3709-L3724), as mathematical text. Ordinary arguments in finite group theory are cited. We check how the arguments are used, justify the inductions and choices, and give separate proofs of steps that do not transfer directly. The earlier [independent reconstructions](../README.md) supply some of those proofs. Completing each of those reconstructions is a separate question.

### C. Exhaustiveness

For each integer $m>0$ and each simple group table $X$ of order $m$, there are $t,i,w$ such that $\operatorname{Hit}(X,t,i,w)$ holds. The input includes the multiplication array on $m$ labels. Simplicity includes nontriviality. One may move the identity to the first label and then undo that change. The [arithmetic specification](../../../../releases/cfsg-v2.0.0/cfsg.tex#L446-L590) and [§1](transfer.tex#L90) explain the additional ranking array in the numerical coding.

* For a prime cyclic group, an alternating group of degree at least five or one of the seventeen Lie families with the stated small-parameter conventions, give the index and a bijection respecting multiplication. Field sizes, coordinates and the order of forming fixed points, derived groups and central quotients are part of the comparison.
* For a sporadic presentation give the generator images, representatives for **every** element, and word derivations for right multiplication by **each signed letter**, starting at the empty representative of the identity. An order, an abstract name or a homomorphic image alone will not pass this test.

The assertion does not classify arbitrary infinite groups, assert uniqueness of indices, or require every entry to be simple. The proof is uniform in the input order and includes the bounds on the alternating degree, Lie ranks and field parameters. It gives no efficiency claim.

### T. The transfer

[Finite data](../../Transfer/General.md) are interpreted by lists, arrays and primitive recursive tests. The statement about any fixed derivation is metamathematical. All size inductions, including those passing to different groups, must have a formula of the right arithmetical complexity. Section 1 fixes one parameter before all these inductions. Section 3 permits **all** smaller simple tables and controls the top order. The four implications use this same hypothesis. They are combined in Theorem 36.1. See the [claim inventory](INVENTORY.md) and the [check at the final application](T30/RootReview.md).

### Evidence and limits

The ordinary group proofs at the specified revisions and their fixed calculations are retained by reference. Their hypotheses and the consequences needed in arithmetic are part of this investigation. We make no inference from the soundness of a proof assistant. The paper does not give a translation of an arbitrary Lean term, a formal derivation in arithmetic, a complete kernel replay or an independent proof of the cited finite group results. In particular finite calculability by itself is no evidence that a proposed numerical answer is correct.

The [numerical replays](Checks/README.md) check specific inputs. The [source index](APPLICATIONS.md), [changes to printed arguments](DEPARTURES.md), [findings](FINDINGS.md) and [research handoff](RESEARCH.md) document the scope of the examination. Earlier project verdicts apply to their tagged statements. The [assembled review](CHECKS.md) records the mathematical checks on this research edition. The assembled review predates public distribution. This edition preserves the reviewed TeX and PDF.

### Reading and building

The [single-file source](../Papers/transfer.tex) includes all thirty sections written separately in this directory. The [master source](transfer.tex) includes them by filename. Run XeLaTeX on either source with the corresponding directory as the working directory, repeating until the references settle. The PDF here was built with Tectonic using XeTeX and Latin Modern Math. To locate a supplement in the master source, use the number in the paper. Supplement 15, *Projection*, for example, is [this argument](T15/Projection.md). The [manifest](../SHA256SUMS) records the exact files, including the assembled PDF and source.

### Research edition

The version for this objective is `cfsg-transfer-v1.0.0`. It comprises the 174-page paper, exact single-file TeX, [all thirty supplementary arguments](RESEARCH.md), [the checked applications](EDITION.md) and [replay materials](Checks/EDITION.md). The [register](../../../../verification/releases.md) gives the versioned destination, scope and individual documents. The [current classification comparison](../../../graph-isomorphism/SOURCES.md#release-comparison) states what the graph isomorphism argument uses.
