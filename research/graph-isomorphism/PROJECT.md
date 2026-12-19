# Graph isomorphism with $\Sigma_1$ induction

**Project, 19 December 2026.** The target is a single proof in $I\Sigma_1$ of the following assertion. There exist a fixed deterministic multitape Turing machine and an absolute positive integer $c$ such that, for every $n\ge0$ and every two simple graphs on $[n]$, the machine produces a correct answer in at most $2^{c L(n)^2}$ steps, where $L(n)$ is the least integer $j$ with $n+2\le2^j$. This is the $n^{O(\log n)}$ bound for unrestricted graphs.

Use two consecutive row-major adjacency matrices and the [binary success and failure convention](https://github.com/mahdi-jfri/GraphIsomorphismLog2/blob/e8619b6f6d1ec3be87b79aa1de09359e856e51aa/Workspace/Statement/Turing.lean#L55-L117). A positive answer gives one isomorphism and generators for the automorphism group of the first graph. Empty and singleton domains are included. [G5](Sections/G5.tex) describes the conversion and the treatment of invalid inputs. There is no bounded-degree refinement in the claim.

## Mathematical inputs

Use the [internal classification theorem](../cfsg-transfer/Work/Papers/transfer.tex) on finite tables. Interpret the general graph algorithm and the primitive order argument at the revisions in the [inventory](INVENTORY.md). Keep the effects of the change of catalogue, the use of soluble quotients, analytic bounds, choices, recursion and bit cost explicit. A formal program, unexamined specification, unproved preprint assertion or general soundness principle cannot serve as a theorem here.

## Deliverables

The manuscript *Graph isomorphism in $I\Sigma_1$* is assembled from the [paper sections](Sections/). Each revision archives [research notes](RESEARCH.md), [objections](FINDINGS.md), [application checks](INVENTORY.md) and [computation records](CHECKS.md). A release requires a complete TeX and PDF paper, final author review and a new version tag in this repository. The working files and their SHA-256 manifest are retained between editions. The [verification standard](https://github.com/elliotglazer/protocols/blob/ed51f74964c5fcddeb6ce0c517c1c1c4937b332a/Protocol_A.md) applies throughout.

## Edition

The 19 December 2026 edition `graph-isomorphism-v1.0.0` uses `cfsg-transfer-v1.0.0`. The intended quantifiers and encoding above are unchanged. [Theorem 1.1](graph.tex#L47-L82) specifies the two outputs and the $n^4$ bound on the length of the positive list. [The final reading](EDITION.md) and [the current classification comparison](SOURCES.md#release-comparison) delimit the checks.
